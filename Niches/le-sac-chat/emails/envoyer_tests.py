#!/usr/bin/env python3
"""Envoie à Raji un exemplaire de chacun des 7 mails, par des campagnes Klaviyo vers la liste « Tests internes ».

Recette §3.10 : une liste qui ne contient que son adresse, une campagne par mail, smart sending coupé
(sinon seul le premier part), puis un job d'envoi. Le mail « Vos cadeaux » lui attribue un vrai code de 20 €
(un des 300). Dans une campagne, le bouton « Reprendre ma commande » n'a pas de panier : son lien est vide.

Usage : python3 Niches/le-sac-chat/emails/envoyer_tests.py <adresse>
"""
import json
import os
import pathlib
import subprocess
import sys
import tempfile
import time

ICI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(ICI))
from klaviyo_api import api  # noqa: E402
from klaviyo_montage import EXPEDITEUR, filtre_nom, ids, index  # noqa: E402

REVISION_CAMPAGNES = "2025-07-15"  # format « campaign-messages » ; la révision du compte attend un autre schéma


def api_campagnes(methode, chemin, corps):
    """Même hôte et même clé que le wrapper, avec une révision antérieure pour les campagnes."""
    env = {}
    for ligne in open(os.path.expanduser("~/.claude/le-sac-chat-klaviyo.env"), encoding="utf-8"):
        if "=" in ligne:
            k, v = ligne.strip().split("=", 1)
            env[k] = v
    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False, encoding="utf-8") as f:
        json.dump(corps, f, ensure_ascii=False)
    sortie = subprocess.run(["curl", "-sS", "-X", methode, "https://a.klaviyo.com" + chemin,
                             "-H", "Authorization: Klaviyo-API-Key " + env["KLAVIYO_PRIVATE_KEY"],
                             "-H", "accept: application/vnd.api+json", "-H", "revision: " + REVISION_CAMPAGNES,
                             "-H", "content-type: application/vnd.api+json", "-d", "@" + f.name],
                            capture_output=True, text=True, check=True).stdout
    pathlib.Path(f.name).unlink()
    rep = json.loads(sortie) if sortie.strip() else {}
    if "errors" in rep:
        sys.exit("%s %s : %s" % (methode, chemin, json.dumps(rep["errors"], ensure_ascii=False)[:800]))
    return rep


def liste_tests(adresse):
    existant = api("GET", "/api/lists/?filter=" + filtre_nom("Tests internes"))["data"]
    lid = existant[0]["id"] if existant else api("POST", "/api/lists/", {"data": {"type": "list", "attributes": {"name": "Tests internes"}}})["data"]["id"]
    # Une liste créée par l'API part en double confirmation : elle resterait vide (envois annulés « No Recipients »).
    api("PATCH", "/api/lists/%s/" % lid, {"data": {"type": "list", "id": lid, "attributes": {"opt_in_process": "single_opt_in"}}})
    pid = api("POST", "/api/profile-import/", {"data": {"type": "profile", "attributes": {"email": adresse, "first_name": "Raji"}}})["data"]["id"]
    api("POST", "/api/lists/%s/relationships/profiles/" % lid, {"data": [{"type": "profile", "id": pid}]})
    api("POST", "/api/profile-subscription-bulk-create-jobs/", {"data": {"type": "profile-subscription-bulk-create-job", "attributes": {
        "custom_source": "Tests internes (Raji)",
        "profiles": {"data": [{"type": "profile", "attributes": {"email": adresse, "subscriptions": {"email": {"marketing": {"consent": "SUBSCRIBED"}}}}}]}},
        "relationships": {"list": {"data": {"type": "list", "id": lid}}}}})
    return lid


def main(adresse):
    lid = liste_tests(adresse)
    for _ in range(12):  # attendre que l'adresse soit bien dans la liste
        if api("GET", "/api/lists/%s/profiles/" % lid)["data"]:
            break
        time.sleep(5)
    else:
        sys.exit("La liste « Tests internes » est toujours vide : rien n'est envoyé.")
    t = ids()["templates"]
    for m in index():
        nom = "TEST · %s · %s" % (m["slug"], time.strftime("%Y-%m-%d %H:%M"))
        rep = api_campagnes("POST", "/api/campaigns/", {"data": {"type": "campaign", "attributes": {
            "name": nom, "audiences": {"included": [lid], "excluded": []},
            "send_strategy": {"method": "immediate"}, "send_options": {"use_smart_sending": False},
            "campaign-messages": {"data": [{"type": "campaign-message", "attributes": {"definition": {
                "channel": "email", "label": m["slug"],
                "content": {"subject": "[TEST] " + m["objet"], "preview_text": m["preheader"],
                            "from_email": EXPEDITEUR["from_email"], "from_label": EXPEDITEUR["from_label"],
                            "reply_to_email": EXPEDITEUR["reply_to_email"]}}}}]}}}})
        cid = rep["data"]["id"]
        mid = rep["data"]["relationships"]["campaign-messages"]["data"][0]["id"]
        api_campagnes("POST", "/api/campaign-message-assign-template/", {"data": {"type": "campaign-message", "id": mid,
            "relationships": {"template": {"data": {"type": "template", "id": t[m["slug"]]}}}}})
        api_campagnes("POST", "/api/campaign-send-jobs/", {"data": {"type": "campaign-send-job", "id": cid}})
        print("envoyé  %-12s %s" % (m["slug"], cid))
        time.sleep(1)


if __name__ == "__main__":
    if len(sys.argv) != 2 or "@" not in sys.argv[1]:
        sys.exit(__doc__)
    main(sys.argv[1])
