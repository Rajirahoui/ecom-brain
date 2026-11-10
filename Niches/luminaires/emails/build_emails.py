#!/usr/bin/env python3
"""Genere les 9 templates Klaviyo d'Estrora a partir de `Niches/luminaires/Flows email.md` §3.

Le texte des mails n'existe qu'a un endroit : le fichier de montage. Ce script le lit,
section par section, et ecrit pour chaque mail un HTML (tables, styles en ligne) et un
texte brut, plus `index.json` (objet, preheader, fichiers) que lit la creation des flows.

Usage :
    python3 Niches/luminaires/emails/build_emails.py
"""
import html
import json
import pathlib
import re

ICI = pathlib.Path(__file__).resolve().parent
SOURCE = ICI.parent / "Flows email.md"

# Charte lue dans le theme (assets/estrora.css), jamais inventee.
ENCRE, CREME, FOND, LAITON, LAITON_FONCE = "#241F19", "#FAF6EF", "#E9E3D8", "#8A6220", "#5E4214"
SANS = "'Helvetica Neue',Helvetica,Arial,sans-serif"
SERIF = "Georgia,'Times New Roman',serif"
# Logo transparent a halo creme : identique au site sur la carte creme, et lisible quand l'app
# de mail passe le message en sombre (l'ancien logo sur creme opaque y faisait un pave clair).
LOGO = "https://d3k81ch9hvuctc.cloudfront.net/company/RKxHmY/images/840e7194-ea07-4b3c-9b66-ec001a7f5577.png"
LOGO_LOCAL = "estrora-logo-mail-600-halo.png"

# Mode sombre. Apple Mail respecte `color-scheme: light only` et garde la charte telle quelle.
# L'app Gmail sur iPhone l'ignore et inverse tout : fonds clairs en sombre, texte sombre en clair,
# bouton sombre en clair. On la laisse inverser le mail, mais le bouton garde sa couleur : son fond
# est un degrade (jamais inverse) et son texte passe par deux couches de fusion, qui rendent le
# texte clair intact. Les classes ne s'appliquent que dans Gmail : `u + .body` n'existe que dans son
# rendu. Choix de Raji le 2026-09-27, sur test reel ; la variante qui forcait le creme a ete ecartee.
STYLE_TETE = (
    '<meta name="color-scheme" content="light only">'
    '<meta name="supported-color-schemes" content="light only">'
    '<style>:root{color-scheme:light only;supported-color-schemes:light only;}'
    'u + .body .gm-screen{background:#000;mix-blend-mode:screen;}'
    'u + .body .gm-difference{background:#000;mix-blend-mode:difference;}'
    '</style>')

LIENS = {
    # Lien de reduction Shopify : pose le code dans le navigateur, puis ouvre la fiche de la table,
    # seul produit en vente depuis le 2026-10-21.
    "Utiliser mon code": "https://estrora.com/discount/BIENVENUE10?redirect=/products/table-basse-relevable-extensible-rangement",
    "Reprendre ma commande": "{{ event.extra.checkout_url }}",
    "page Livraison": "https://estrora.com/policies/shipping-policy",
    "nous écrire": "mailto:contact@estrora.com",
}

# Titre de section du fichier de montage -> nom du template dans la bibliotheque Klaviyo.
SLUGS = {
    "Bienvenue 1": "welcome-1", "Bienvenue 2": "welcome-2", "Bienvenue 3": "welcome-3",
    "Abandon 1": "checkout-1", "Abandon 2": "checkout-2", "Abandon 3": "checkout-3",
    "Post-achat 1": "postachat-1", "Post-achat 2": "postachat-2", "Post-achat 3": "postachat-3",
}


def fines(texte):
    """Espaces insecables du francais : avant « : ? ! ; % » et apres « (texte client, Raji 2026-10-04)."""
    t = re.sub(r" ([:?!;%»])", "\u00a0\\1", texte)
    return t.replace("« ", "«\u00a0")


def enligne(texte):
    """Gras, liens [libelle] et adresse mail, en HTML."""
    t = html.escape(fines(texte), quote=False)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"\[([^\]]+)\]", lambda m: '<a href="%s" style="color:%s;">%s</a>' % (
        LIENS[m.group(1)], ENCRE, m.group(1)), t)
    return t.replace("contact@estrora.com", '<a href="mailto:contact@estrora.com" style="color:%s;">contact@estrora.com</a>' % ENCRE) \
        if "mailto:contact@estrora.com" not in t else t


def brut(texte):
    t = re.sub(r"\*\*(.+?)\*\*", r"\1", fines(texte))
    return re.sub(r"\[([^\]]+)\]", lambda m: "%s (%s)" % (m.group(1), LIENS[m.group(1)]), t)


def bouton(libelle):
    # Fond en degrade : Gmail ne l'inverse pas. Texte dans les deux couches de fusion.
    fond = "background:%s;background-image:linear-gradient(%s,%s);" % (ENCRE, ENCRE, ENCRE)
    texte = ('<span class="gm-screen" style="display:inline-block;"><span class="gm-difference" '
             'style="display:inline-block;">%s</span></span>' % html.escape(libelle))
    return ('<table role="presentation" cellpadding="0" cellspacing="0" style="margin:10px 0 26px;"><tr>'
            '<td style="%s"><a href="%s" style="display:inline-block;padding:15px 30px;font-family:%s;'
            'font-size:14px;letter-spacing:.06em;color:%s;text-decoration:none;">%s</a></td></tr></table>'
            % (fond, LIENS[libelle], SANS, CREME, texte))


def encadre_code(sous_titre):
    ligne = ('<div style="font-family:%s;font-size:13px;letter-spacing:0;color:%s;margin-top:6px;">%s</div>'
             % (SANS, LAITON_FONCE, html.escape(fines(sous_titre)))) if sous_titre else ""
    return ('<table role="presentation" width="100%%" cellpadding="0" cellspacing="0" style="margin:4px 0 20px;"><tr>'
            '<td style="border:1px solid %s;background:%s;padding:18px;text-align:center;font-family:%s;'
            'font-size:24px;letter-spacing:.14em;color:%s;">BIENVENUE10%s</td></tr></table>'
            % (LAITON, FOND, SERIF, ENCRE, ligne))


def lire_mails():
    texte = SOURCE.read_text(encoding="utf-8")
    partie = texte.split("## 3. Les 9 mails", 1)[1].split("\n## 4.", 1)[0]
    mails = []
    for bloc in re.split(r"\n### ", partie)[1:]:
        titre = bloc.split("\n", 1)[0]
        nom = titre.split(" — ", 1)[0].strip()
        corps = bloc.split("\n", 1)[1]
        objet = re.search(r"\*\*Objet\*\* : (.+)", corps).group(1).strip()
        preheader = re.search(r"\*\*Préheader\*\* : (.+)", corps).group(1).strip()
        apres = corps.split(preheader, 1)[1]
        lignes = [l.rstrip() for l in apres.split("\n")]
        lignes = [l for l in lignes if not l.startswith(">")]  # notes de montage, pas du mail
        mails.append({"nom": nom, "slug": SLUGS[nom], "objet": objet, "preheader": preheader, "lignes": lignes})
    return mails


def rendre(mail):
    """Rend (html, texte) d'un mail a partir de ses lignes markdown."""
    blocs, courant = [], []
    for l in mail["lignes"] + [""]:
        if l.strip():
            courant.append(l)
        elif courant:
            blocs.append(courant)
            courant = []
    h, t = [], []
    for b in blocs:
        premier = b[0].strip()
        if premier.startswith("→ **["):
            libelle = re.search(r"\[(.+?)\]", premier).group(1)
            h.append(bouton(libelle))
            t.append("%s : %s" % (libelle, LIENS[libelle]))
        elif premier.startswith("**BIENVENUE10**"):
            sous = premier.replace("**BIENVENUE10**", "").strip(" —:")  # aucun tiret long dans un mail
            h.append(encadre_code(sous))
            t.append("BIENVENUE10" + ("\n" + fines(sous) if sous else ""))
        elif premier.startswith("Liens texte"):
            liens = re.findall(r"\[([^\]]+)\]", premier)
            h.append('<p style="margin:0 0 18px;font-size:14px;">%s</p>' % " · ".join(
                '<a href="%s" style="color:%s;">%s</a>' % (LIENS[x], ENCRE, x) for x in liens))
            t.append(" · ".join("%s (%s)" % (x, LIENS[x]) for x in liens))
        elif all(x.startswith("- ") for x in b):
            h.append('<ul style="margin:0 0 18px;padding-left:20px;">%s</ul>' % "".join(
                '<li style="margin:0 0 8px;">%s</li>' % enligne(x[2:]) for x in b))
            t.append("\n".join("- " + brut(x[2:]) for x in b))
        else:
            h.append('<p style="margin:0 0 16px;">%s</p>' % "<br>".join(enligne(x) for x in b))
            t.append("\n".join(brut(x) for x in b))
    pied_h = ('Estrora · Rue des Eburons, 4000 Liège, Belgique · '
              '<a href="mailto:contact@estrora.com" style="color:%s;">contact@estrora.com</a><br>'
              "{%% unsubscribe 'Se désinscrire' %%}" % LAITON_FONCE)
    lignes_contenu = (
        '<tr><td style="padding:14px 36px 10px;font-family:%s;font-size:16px;line-height:1.65;color:%s;">%s</td></tr>'
        '<tr><td style="padding:18px 36px 30px;border-top:1px solid rgba(36,31,25,.18);font-family:%s;font-size:12px;'
        'line-height:1.6;color:%s;">%s</td></tr>' % (SANS, ENCRE, "".join(h), SANS, LAITON_FONCE, pied_h))
    fond_page, fond_carte = "background:%s;" % FOND, "background:%s;" % CREME
    corps_html = (
        '<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width,initial-scale=1">%s<title>%s</title></head>'
        '<body class="body" style="margin:0;padding:0;%s">'
        '<div style="display:none;max-height:0;overflow:hidden;opacity:0;">%s</div>'
        '<table role="presentation" width="100%%" cellpadding="0" cellspacing="0" style="%s"><tr>'
        '<td align="center" style="padding:32px 12px;">'
        '<table role="presentation" width="100%%" cellpadding="0" cellspacing="0" style="max-width:560px;%s">'
        '<tr><td align="center" style="padding:36px 32px 14px;"><a href="https://estrora.com">'
        '<img src="%s" width="180" alt="Estrora" style="display:block;border:0;width:180px;height:auto;"></a></td></tr>'
        '%s</table></td></tr></table></body></html>'
        % (STYLE_TETE, html.escape(mail["objet"]), fond_page, html.escape(mail["preheader"]), fond_page,
           fond_carte, LOGO, lignes_contenu))
    corps_texte = "\n\n".join(t) + "\n\n--\nEstrora · Rue des Eburons, 4000 Liège, Belgique · contact@estrora.com\n{% unsubscribe %}\n"
    return corps_html, corps_texte


def main():
    index = []
    for mail in lire_mails():
        h, t = rendre(mail)
        (ICI / (mail["slug"] + ".html")).write_text(h, encoding="utf-8")
        (ICI / (mail["slug"] + ".txt")).write_text(t, encoding="utf-8")
        index.append({"slug": mail["slug"], "nom": mail["nom"], "objet": mail["objet"], "preheader": mail["preheader"]})
        print("%-12s %s" % (mail["slug"], mail["objet"]))
    (ICI / "index.json").write_text(json.dumps(index, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
