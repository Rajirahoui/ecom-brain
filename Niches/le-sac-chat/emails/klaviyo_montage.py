#!/usr/bin/env python3
"""Monte les 7 templates et les 3 flows de le-sac-chat dans Klaviyo, en brouillon.

Repris de Niches/luminaires/emails/klaviyo_montage.py (Estrora). Chaque étape cherche avant de créer :
relancer ne duplique rien. Les identifiants vont dans `klaviyo-ids.json`.
Recette : 05_CERVEAU_META_ADS/Recette montage flows email Klaviyo.md. Textes : Niches/le-sac-chat/Flows email.md.

Usage :
    python3 Niches/le-sac-chat/emails/klaviyo_montage.py templates
    python3 Niches/le-sac-chat/emails/klaviyo_montage.py maj-templates
    python3 Niches/le-sac-chat/emails/klaviyo_montage.py flows [suffixe]
"""
import json
import pathlib
import sys
import urllib.parse

ICI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(ICI))
from klaviyo_api import api  # noqa: E402

IDS = ICI / "klaviyo-ids.json"
EXPEDITEUR = {"from_email": "contact@le-sac-chat.com", "from_label": "Le Sac Chat",
              "reply_to_email": "chatsacofficiel@gmail.com"}
# Un sac commandé = une ligne qui appartient à l'une de ces collections (toutes des collections de sacs ;
# le spray et le harnais n'en ont aucune). Klaviyo compare le nom exact de la collection.
COLLECTIONS_SACS = [
    "Sac à dos pour chat", "Tous nos sacs", "Sac de transport avion pour chat", "Sac de transport pour 2 chats",
    "Toutes les tailles", "Sac de transport pour chaton", "Sac de transport pour chat XXL",
    "Sac transport chat extensible", "Toutes les capacités", "Sac de transport pour chat 7 kg",
    "Sac de transport pour chat 10 kg", "Caisse de transport pour chat", "Panier transport chat",
]


def ids():
    return json.loads(IDS.read_text(encoding="utf-8")) if IDS.exists() else {}


def garder(cle, valeur):
    d = ids()
    d[cle] = valeur
    IDS.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")


def filtre_nom(nom):
    return urllib.parse.quote('equals(name,"%s")' % nom)


def index():
    return json.loads((ICI / "index.json").read_text(encoding="utf-8"))


def templates():
    faits = {}
    for m in index():
        nom = "le-sac-chat-" + m["slug"]
        existant = api("GET", "/api/templates/?filter=" + filtre_nom(nom))["data"]
        if existant:
            faits[m["slug"]] = existant[0]["id"]
            print("existe  %-12s %s" % (m["slug"], existant[0]["id"]))
            continue
        corps = {"data": {"type": "template", "attributes": {
            "name": nom, "editor_type": "CODE",
            "html": (ICI / (m["slug"] + ".html")).read_text(encoding="utf-8"),
            "text": (ICI / (m["slug"] + ".txt")).read_text(encoding="utf-8")}}}
        tid = api("POST", "/api/templates/", corps)["data"]["id"]
        faits[m["slug"]] = tid
        print("créé    %-12s %s" % (m["slug"], tid))
    garder("templates", faits)


def maj_templates():
    """PATCH du HTML et du texte dans la bibliothèque. Les copies déjà clonées dans un flow ne bougent
    pas : recréer le flow (recette, piège 2)."""
    t = ids()["templates"]
    for m in index():
        corps = {"data": {"type": "template", "id": t[m["slug"]], "attributes": {
            "html": (ICI / (m["slug"] + ".html")).read_text(encoding="utf-8"),
            "text": (ICI / (m["slug"] + ".txt")).read_text(encoding="utf-8")}}}
        api("PATCH", "/api/templates/%s/" % t[m["slug"]], corps)
        print("maj     %-12s %s" % (m["slug"], t[m["slug"]]))


def metrique(nom):
    for m in api("GET", "/api/metrics/")["data"]:
        if m["attributes"]["name"] == nom and (m["attributes"].get("integration") or {}).get("name") == "Shopify":
            return m["id"]
    sys.exit("Métrique Shopify introuvable : %s" % nom)


def aucun_depuis_entree(metric_id):
    return {"conditions": [{
        "type": "profile-metric", "metric_id": metric_id, "measurement": "count",
        "measurement_filter": {"type": "numeric", "operator": "equals", "value": 0},
        "timeframe_filter": {"type": "date", "operator": "flow-start"}, "metric_filters": None}]}


def mail(tid, slug, sujet, preheader, smart):
    message = dict(EXPEDITEUR, subject_line=sujet, preview_text=preheader, template_id=tid,
                   smart_sending_enabled=smart, transactional=False, add_tracking_params=True, name=slug)
    return {"temporary_id": slug, "type": "send-email", "data": {"message": message, "status": "draft"}}


def delai(tid, valeur, unite):
    return {"temporary_id": tid, "type": "time-delay", "data": {"unit": unite, "value": valeur}}


def enchainer(actions):
    for a, suivant in zip(actions, actions[1:]):
        a["links"] = {"next": suivant["temporary_id"]}
    return actions


def flows(suffixe=""):
    t = ids()["templates"]
    idx = {m["slug"]: m for m in index()}
    placed, started = metrique("Placed Order"), metrique("Checkout Started")
    garder("metriques", {"Placed Order": placed, "Checkout Started": started})

    def m(slug, smart):
        return mail(t[slug], slug, idx[slug]["objet"], idx[slug]["preheader"], smart)

    sac_commande = {"condition_groups": [{"conditions": [
        {"type": "metric-property", "metric_id": placed, "field": "Collections",
         "filter": {"type": "list", "operator": "contains", "value": nom}} for nom in COLLECTIONS_SACS]}]}

    definitions = {
        "Le Sac Chat · Abandon de panier": {
            "triggers": [{"type": "metric", "id": started}],
            "profile_filter": {"condition_groups": [aucun_depuis_entree(placed)]},
            "actions": enchainer([delai("d-a0", 1, "hours"), m("panier-1", True), delai("d-a1", 1, "days"),
                                  m("panier-2", True), delai("d-a2", 2, "days"), m("panier-3", True)])},
        "Le Sac Chat · Post-achat": {
            "triggers": [{"type": "metric", "id": placed}],
            "profile_filter": None,
            "actions": enchainer([delai("d-p0", 1, "hours"), m("postachat-1", False), delai("d-p1", 2, "days"),
                                  m("postachat-2", False), delai("d-p2", 19, "days"), m("postachat-3", False)])},
        "Le Sac Chat · Vos cadeaux (ebook + code 20 €)": {
            "triggers": [{"type": "metric", "id": placed, "trigger_filter": sac_commande}],
            "profile_filter": None,
            "actions": enchainer([delai("d-c0", 5, "minutes"), m("cadeaux", False)])},
    }
    faits = ids().get("flows", {})
    for nom, d in definitions.items():
        nom = nom + suffixe
        existant = api("GET", "/api/flows/?filter=" + filtre_nom(nom))["data"]
        if existant:
            faits[nom] = existant[0]["id"]
            print("existe  %s %s" % (nom, existant[0]["id"]))
            continue
        d["entry_action_id"] = d["actions"][0]["temporary_id"]
        rep = api("POST", "/api/flows/", {"data": {"type": "flow", "attributes": {"name": nom, "definition": d}}})
        faits[nom] = rep["data"]["id"]
        print("créé    %s %s (%s)" % (nom, rep["data"]["id"], rep["data"]["attributes"].get("status")))
    garder("flows", faits)


if __name__ == "__main__":
    etape = sys.argv[1] if len(sys.argv) > 1 else ""
    if etape == "templates":
        templates()
    elif etape == "maj-templates":
        maj_templates()
    elif etape == "flows":
        flows(sys.argv[2] if len(sys.argv) > 2 else "")
    else:
        sys.exit(__doc__)
