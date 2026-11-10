#!/usr/bin/env python3
"""Monte les templates, l'image du popup et les 3 flows d'Estrora dans Klaviyo, en brouillon.

Tout passe par `_Scripts/klaviyo-api.sh estrora …` (le wrapper teste). Chaque etape cherche
avant de creer : relancer le script ne duplique rien. Les identifiants obtenus vont dans
`klaviyo-ids.json`, a cote de ce fichier.

Recette : 05_CERVEAU_META_ADS/Recette montage flows email Klaviyo.md §3.7-3.8.
Reglages et textes : Niches/luminaires/Flows email.md.

Usage :
    python3 Niches/luminaires/emails/klaviyo_montage.py templates
    python3 Niches/luminaires/emails/klaviyo_montage.py maj-templates
    python3 Niches/luminaires/emails/klaviyo_montage.py image <url_publique_de_l_image>
    python3 Niches/luminaires/emails/klaviyo_montage.py flows [suffixe]
"""
import json
import pathlib
import subprocess
import sys
import tempfile
import urllib.parse

ICI = pathlib.Path(__file__).resolve().parent
RACINE = ICI.parents[2]
IDS = ICI / "klaviyo-ids.json"
WRAPPER = RACINE / "_Scripts" / "klaviyo-api.sh"

LISTE = "RdKb97"  # « Email List » retenue pour le popup (opt-in simple), voir Flows email.md §7
EXPEDITEUR = {"from_email": "contact@estrora.com", "from_label": "Estrora", "reply_to_email": "contact@estrora.com"}


def api(methode, chemin, corps=None):
    fichier = None
    if corps is not None:
        fichier = tempfile.NamedTemporaryFile("w", suffix=".json", delete=False, encoding="utf-8")
        json.dump(corps, fichier, ensure_ascii=False)
        fichier.close()
    args = ["sh", str(WRAPPER), "estrora", methode, chemin] + ([fichier.name] if fichier else [])
    sortie = subprocess.run(args, capture_output=True, text=True, check=True).stdout
    if fichier:
        pathlib.Path(fichier.name).unlink()
    rep = json.loads(sortie) if sortie.strip() else {}
    if "errors" in rep:
        sys.exit("%s %s : %s" % (methode, chemin, json.dumps(rep["errors"], ensure_ascii=False)[:800]))
    return rep


def ids():
    return json.loads(IDS.read_text(encoding="utf-8")) if IDS.exists() else {}


def garder(cle, valeur):
    d = ids()
    d[cle] = valeur
    IDS.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")


def filtre_nom(nom):
    return urllib.parse.quote('equals(name,"%s")' % nom)


def templates():
    index = json.loads((ICI / "index.json").read_text(encoding="utf-8"))
    faits = {}
    for m in index:
        nom = "estrora-" + m["slug"]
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
        print("cree    %-12s %s" % (m["slug"], tid))
    garder("templates", faits)


def maj_templates():
    """Remplace le HTML et le texte des templates de la bibliotheque (PATCH). Les copies deja clonees
    dans un flow ne bougent pas : il faut recreer le flow (recette, piege 2)."""
    t = ids()["templates"]
    for m in json.loads((ICI / "index.json").read_text(encoding="utf-8")):
        corps = {"data": {"type": "template", "id": t[m["slug"]], "attributes": {
            "html": (ICI / (m["slug"] + ".html")).read_text(encoding="utf-8"),
            "text": (ICI / (m["slug"] + ".txt")).read_text(encoding="utf-8")}}}
        api("PATCH", "/api/templates/%s/" % t[m["slug"]], corps)
        print("maj     %-12s %s" % (m["slug"], t[m["slug"]]))


def image(url):
    existant = api("GET", "/api/images/?filter=" + filtre_nom("estrora-popup-salon-lyon"))["data"]
    if existant:
        img = existant[0]
    else:
        img = api("POST", "/api/images/", {"data": {"type": "image", "attributes": {
            "name": "estrora-popup-salon-lyon", "import_from_url": url, "hidden": False}}})["data"]
    garder("image_popup", {"id": img["id"], "url": img["attributes"].get("image_url")})
    print(img["id"], img["attributes"].get("image_url"))


def metrique(nom):
    for m in api("GET", "/api/metrics/")["data"]:
        integ = (m["attributes"].get("integration") or {}).get("name", "")
        if m["attributes"]["name"] == nom and integ == "Shopify":
            return m["id"]
    sys.exit("Metrique Shopify introuvable : %s" % nom)


def aucun_depuis_entree(metric_id):
    """Condition : 0 fois la metrique depuis l'entree dans le flow."""
    return {"conditions": [{
        "type": "profile-metric", "metric_id": metric_id, "measurement": "count",
        "measurement_filter": {"type": "numeric", "operator": "equals", "value": 0},
        "timeframe_filter": {"type": "date", "operator": "flow-start"}, "metric_filters": None}]}


def mail(tid, slug, sujet, preheader, smart, filtres=None):
    message = dict(EXPEDITEUR, subject_line=sujet, preview_text=preheader, template_id=tid,
                   smart_sending_enabled=smart, transactional=False, add_tracking_params=True,
                   name=slug)
    if filtres:
        message["additional_filters"] = filtres
    return {"temporary_id": slug, "type": "send-email", "data": {"message": message, "status": "draft"}}


def delai(tid, valeur, unite):
    return {"temporary_id": tid, "type": "time-delay", "data": {"unit": unite, "value": valeur}}


def enchainer(actions):
    for a, suivant in zip(actions, actions[1:]):
        a["links"] = {"next": suivant["temporary_id"]}
    return actions


def flows(suffixe=""):
    """Cree les 3 flows. `suffixe` sert a recreer une version sans toucher l'ancienne, qu'on ne peut ni modifier
    ni (sans accord) supprimer : on bascule ensuite les statuts."""
    t = ids()["templates"]
    idx = {m["slug"]: m for m in json.loads((ICI / "index.json").read_text(encoding="utf-8"))}
    placed, started = metrique("Placed Order"), metrique("Checkout Started")
    garder("metriques", {"Placed Order": placed, "Checkout Started": started})

    def m(slug, smart, filtres=None):
        return mail(t[slug], slug, idx[slug]["objet"], idx[slug]["preheader"], smart, filtres)

    non_inscrit = {"condition_groups": [{"conditions": [
        {"type": "profile-group-membership", "is_member": False, "group_ids": [LISTE]}]}]}

    definitions = {
        "Estrora — Bienvenue (10 %)": {
            "triggers": [{"type": "list", "id": LISTE}],
            "profile_filter": {"condition_groups": [aucun_depuis_entree(placed), aucun_depuis_entree(started)]},
            "actions": enchainer([m("welcome-1", False), delai("d-w1", 2, "days"), m("welcome-2", True),
                                  delai("d-w2", 3, "days"), m("welcome-3", True)])},
        "Estrora — Abandon de checkout": {
            "triggers": [{"type": "metric", "id": started}],
            "profile_filter": {"condition_groups": [aucun_depuis_entree(placed)]},
            "actions": enchainer([delai("d-c0", 1, "hours"), m("checkout-1", True), delai("d-c1", 1, "days"),
                                  m("checkout-2", True), delai("d-c2", 2, "days"), m("checkout-3", True, non_inscrit)])},
        "Estrora — Post-achat": {
            "triggers": [{"type": "metric", "id": placed}],
            "profile_filter": None,
            # Table basse (2026-10-22) : livraison en 2 a 6 jours. Le guide de montage part a J+1, avant
            # l'arrivee possible a J+2 ; l'entretien a J+14, une semaine apres la livraison la plus tardive.
            "actions": enchainer([delai("d-p0", 1, "hours"), m("postachat-1", False), delai("d-p1", 1, "days"),
                                  m("postachat-2", False), delai("d-p2", 13, "days"), m("postachat-3", False)])},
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
        print("cree    %s %s (%s)" % (nom, rep["data"]["id"], rep["data"]["attributes"].get("status")))
    garder("flows", faits)


def popup_textes():
    """Le tableau du popup, §4 de Flows email.md : {reglage: valeur}."""
    texte = (ICI.parent / "Flows email.md").read_text(encoding="utf-8")
    partie = texte.split("## 4. Le popup", 1)[1].split("\n## ", 1)[0]
    lignes = {}
    for l in partie.splitlines():
        cellules = [c.strip() for c in l.strip().strip("|").split("|")]
        if len(cellules) == 2 and cellules[0] not in ("Réglage", "---"):
            lignes[cellules[0]] = cellules[1]
    return lignes


def form():
    # v2 du 2026-09-27 : bouton sans double cadre, popup plus large sur ordinateur, plus court sur mobile.
    # 2026-10-04 : plus de delai ni de defilement. Le theme ouvre le popup 20 s apres le choix des
    # cookies (snippets/estrora-popup-klaviyo.liquid) : a 10 s ou 35 % de defilement, il arrivait juste
    # apres le bandeau, deux panneaux d'affilee (Raji). L'API accepte `custom_javascript` puis le jette
    # sans erreur (essai RnnYSV, supprime) : « Only show on custom trigger » se regle dans l'interface.
    nom = "Estrora — Popup bienvenue 10 % (v2)"
    existant = api("GET", "/api/forms/?filter=" + filtre_nom(nom))["data"]
    if existant:
        garder("popup", existant[0]["id"])
        print("existe  %s %s" % (nom, existant[0]["id"]))
        return
    p = popup_textes()
    champ, bouton = [x.strip().strip("«»").strip() for x in p["Champ / bouton"].split(" / ", 1)]
    mention = next(v for k, v in p.items() if k.startswith("Mention")).replace(
        "Politique de confidentialité.",
        '<a href="https://estrora.com/policies/privacy-policy" style="color:#5E4214;">Politique de confidentialité</a>.')
    etape2 = p["Étape 2"].strip().strip("«»").strip()
    code, suite = etape2.split(" — ", 1)
    suite = suite[:1].upper() + suite[1:]  # nouvelle phrase, nouveau paragraphe
    img = ids()["image_popup"]
    serif, sans = "Georgia, 'Times New Roman', serif", "'Helvetica Neue', Helvetica, Arial, sans-serif"

    def html_block(contenu, appareil=None):
        props = {"content": contenu}
        if appareil:
            props["display_device"] = [appareil]
        return {"type": "html_text", "properties": props}

    def titre(texte):
        """Deux blocs : 30 px sur ordinateur (deux lignes dans 720 px), 22 px sur mobile (le popup reste court)."""
        style = '<h2 style="font-family:%s;font-weight:400;font-size:%dpx;line-height:1.2;color:#241F19;margin:0;">%s</h2>'
        return [{"blocks": [html_block(style % (serif, 30, texte), "desktop")]},
                {"blocks": [html_block(style % (serif, 22, texte), "mobile")]}]

    colonne_image = {"styles": {"background_image": {
        "styles": {"position": "cover", "horizontal_alignment": "center", "vertical_alignment": "center"},
        "properties": {"src": img["url"], "alt_text": "Table basse relevable Estrora dépliée et dressée pour quatre devant un canapé", "id": int(img["id"])}}},
        "rows": []}

    # `color` est l'aplat du bouton ; `background_color` colore le cadre du bloc autour : il reste vide,
    # sinon le bouton apparait dans une deuxieme boite (v1).
    bouton_styles = {"color": "#241F19", "background_color": None, "hover_background_color": "#3E362B",
                     "hover_text_color": "#FAF6EF", "width": "fill", "height": 48,
                     "border_styles": {"radius": 0},
                     "text_styles": {"font_family": sans, "font_size": 15, "font_weight": 400,
                                     "text_color": "#FAF6EF", "character_spacing": 1}}

    capture = {"name": "Capture", "columns": [dict(colonne_image), {"rows": titre(p["Titre"]) + [
        {"blocks": [{"type": "email", "properties": {"placeholder": champ, "show_label": False, "required": True, "property_name": "$email"}}]},
        {"blocks": [{"type": "button", "properties": {"label": bouton}, "styles": bouton_styles,
                     "action": {"type": "next_step", "submit": True, "properties": {"list_id": LISTE}}}]},
        {"blocks": [html_block('<p style="font-family:%s;font-size:11px;line-height:1.5;color:#5E4214;margin:0;">%s</p>' % (sans, mention))]},
    ]}]}
    confirmation = {"name": "Confirmation", "columns": [dict(colonne_image), {"rows": titre(code) + [
        {"blocks": [html_block('<p style="font-family:%s;font-size:15px;line-height:1.6;color:#241F19;margin:0;">%s</p>' % (sans, suite))]},
    ]}]}
    version = {
        "name": "Version A", "type": "popup", "status": "draft", "ab_test": False, "channel": "WEB",
        "properties": {"side_image_settings": {"size": "medium", "alignment": "left", "device_type": ["desktop"]},
                       "click_outside_to_close": ["both"], "rule_based_trigger_evaluation": "any",
                       "record_utm_params_on_submit": True, "show_close_button": True,
                       "accessible_name": p["Titre"]},
        "styles": {"width": "custom", "custom_width": 720, "background_color": "#FAF6EF",
                   "padding": {"left": 24, "right": 24, "top": 24, "bottom": 20},
                   "border_styles": {"radius": 0, "color": "#D8CFC0", "style": "solid", "thickness": 1},
                   "input_styles": {"text_color": "#241F19", "placeholder_color": "#6B6258", "background_color": "#FFFFFF",
                                    "border_color": "#B9AE9C", "border_focus_color": "#241F19", "corner_radius": 0, "field_height": 46}},
        "triggers": [
            {"type": "custom_javascript"},  # _klOnsite.push(['openForm', id]) depuis le theme
            {"type": "after_close_or_submit_timeout", "properties": {"timeout_days": 30}},
            {"type": "url_patterns", "properties": {"deny_list": ["/cart", "/checkout", "/checkouts"]}},
            {"type": "lists_and_segments", "properties": {"allow_list": [], "deny_list": [LISTE]}},  # allow_list [] obligatoire, sinon 500
        ],
        "steps": [capture, confirmation],
    }
    rep = api("POST", "/api/forms/", {"data": {"type": "form", "attributes": {
        "name": nom, "status": "draft", "ab_test": False, "definition": {"versions": [version]}}}})
    garder("popup", rep["data"]["id"])
    print("cree    %s %s (%s)" % (nom, rep["data"]["id"], rep["data"]["attributes"].get("status")))


if __name__ == "__main__":
    etape = sys.argv[1] if len(sys.argv) > 1 else ""
    if etape == "templates":
        templates()
    elif etape == "maj-templates":
        maj_templates()
    elif etape == "image" and len(sys.argv) > 2:
        image(sys.argv[2])
    elif etape == "flows":
        flows(sys.argv[2] if len(sys.argv) > 2 else "")
    elif etape == "form":
        form()
    else:
        sys.exit(__doc__)
