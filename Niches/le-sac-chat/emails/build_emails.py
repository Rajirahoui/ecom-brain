#!/usr/bin/env python3
"""Génère les 7 templates Klaviyo de le-sac-chat à partir de `Niches/le-sac-chat/Flows email.md` §3.

Le texte des mails n'existe qu'à un endroit : le fichier de montage. Ce script le lit section
par section et écrit pour chaque mail un HTML (tables, styles en ligne), un texte brut et
`index.json` (objet, préheader), que lit la création des flows. Reprise de l'outil d'Estrora
(Niches/luminaires/emails/build_emails.py), mêmes parades pour le mode sombre.

Usage :
    python3 Niches/le-sac-chat/emails/build_emails.py
"""
import html
import json
import pathlib
import re

ICI = pathlib.Path(__file__).resolve().parent
SOURCE = ICI.parent / "Flows email.md"

# Charte lue dans le thème (bouton d'ajout au panier #F7888A, texte et cadres du bloc « Kit »), jamais inventée.
ENCRE, GRIS, CORAIL, ROSE, FOND, BORD = "#2A2320", "#6E625D", "#F7888A", "#FFF1EF", "#FAEDEB", "#E4C9C4"
BLANC = "#FFFFFF"
SANS = "'Helvetica Neue',Helvetica,Arial,sans-serif"
# Logo transparent à halo blanc : identique au site sur la carte blanche, lisible en mode sombre.
LOGO = "https://cdn.klaviyomail.com/company/VWbHT8/images/47b1b27e-7c7d-4ae4-ae22-71ad824475f3.png"
COUPON = "CARTE20"
ADRESSE = "Le Sac Chat · Rue des Eburons 66, 4000 Liège, Belgique"
CONTACT = "chatsacofficiel@gmail.com"

STYLE_TETE = (
    '<meta name="color-scheme" content="light only">'
    '<meta name="supported-color-schemes" content="light only">'
    '<style>:root{color-scheme:light only;supported-color-schemes:light only;}'
    'u + .body .gm-screen{background:#000;mix-blend-mode:screen;}'
    'u + .body .gm-difference{background:#000;mix-blend-mode:difference;}'
    '</style>')

LIENS = {
    "Reprendre ma commande": "{{ event.extra.checkout_url }}",
    "page Livraison": "https://le-sac-chat.com/policies/shipping-policy",
    "Télécharger mon ebook": "https://le-sac-chat.com/ebook-offert",
    "lire le guide": "https://le-sac-chat.com/ebook-offert",
}

SLUGS = {
    "Abandon 1": "panier-1", "Abandon 2": "panier-2", "Abandon 3": "panier-3",
    "Post-achat 1": "postachat-1", "Post-achat 2": "postachat-2", "Post-achat 3": "postachat-3",
    "Cadeaux": "cadeaux",
}
BALISE = re.compile(r"(\{%.*?%\}|\{\{.*?\}\})")


def fines(texte):
    """Espaces insécables du français avant « : ? ! ; % » et après « (texte client, Raji 2026-10-04).
    Les balises Klaviyo ({% %}, {{ }}) ne sont pas touchées."""
    morceaux = BALISE.split(texte)
    for i in range(0, len(morceaux), 2):
        t = re.sub(r" ([:?!;%»])", " \\1", morceaux[i])
        morceaux[i] = t.replace("« ", "« ")
    return "".join(morceaux)


def echapper(texte):
    """Échappe le HTML sans abîmer les balises Klaviyo."""
    morceaux = BALISE.split(texte)
    return "".join(m if i % 2 else html.escape(m, quote=False) for i, m in enumerate(morceaux))


def enligne(texte):
    t = echapper(fines(texte))
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"\[([^\]]+)\]", lambda m: '<a href="%s" style="color:%s;">%s</a>' % (LIENS[m.group(1)], ENCRE, m.group(1)), t)
    return t


def brut(texte):
    t = re.sub(r"\*\*(.+?)\*\*", r"\1", fines(texte))
    return re.sub(r"\[([^\]]+)\]", lambda m: "%s (%s)" % (m.group(1), LIENS[m.group(1)]), t)


def bouton(libelle):
    # Fond en dégradé : Gmail ne l'inverse pas. Texte clair dans les deux couches de fusion.
    fond = "background:%s;background-image:linear-gradient(%s,%s);border-radius:10px;" % (CORAIL, CORAIL, CORAIL)
    texte = ('<span class="gm-screen" style="display:inline-block;"><span class="gm-difference" '
             'style="display:inline-block;">%s</span></span>' % html.escape(libelle))
    return ('<table role="presentation" cellpadding="0" cellspacing="0" style="margin:6px 0 24px;"><tr>'
            '<td style="%s"><a href="%s" style="display:inline-block;padding:15px 30px;font-family:%s;'
            'font-size:15px;font-weight:bold;color:%s;text-decoration:none;">%s</a></td></tr></table>'
            % (fond, LIENS[libelle], SANS, BLANC, texte))


def encadre_code(sous_titre):
    ligne = ('<div style="font-family:%s;font-size:13px;font-weight:normal;letter-spacing:0;color:%s;margin-top:8px;">%s</div>'
             % (SANS, GRIS, html.escape(fines(sous_titre)))) if sous_titre else ""
    return ('<table role="presentation" width="100%%" cellpadding="0" cellspacing="0" style="margin:4px 0 18px;"><tr>'
            '<td style="border:1.5px dashed %s;background:%s;border-radius:12px;padding:18px;text-align:center;'
            'font-family:%s;font-size:24px;font-weight:bold;letter-spacing:.08em;color:%s;">'
            "{%% coupon_code '%s' %%}%s</td></tr></table>" % (CORAIL, ROSE, SANS, ENCRE, COUPON, ligne))


def lire_mails():
    texte = SOURCE.read_text(encoding="utf-8")
    partie = texte.split("## 3. Les 7 mails", 1)[1].split("\n## 4.", 1)[0]
    mails = []
    for bloc in re.split(r"\n### ", partie)[1:]:
        titre = bloc.split("\n", 1)[0]
        nom = titre.split(" — ", 1)[0].strip()
        corps = bloc.split("\n", 1)[1]
        objet = re.search(r"\*\*Objet\*\* : (.+)", corps).group(1).strip()
        preheader = re.search(r"\*\*Préheader\*\* : (.+)", corps).group(1).strip()
        apres = corps.split(preheader, 1)[1]
        lignes = [l.rstrip() for l in apres.split("\n") if not l.startswith(">")]
        mails.append({"nom": nom, "slug": SLUGS[nom], "objet": objet, "preheader": preheader, "lignes": lignes})
    return mails


def rendre(mail):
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
        elif premier.startswith("**CODE**"):
            sous = premier.replace("**CODE**", "").strip()
            h.append(encadre_code(sous))
            t.append("Votre code : {%% coupon_code '%s' %%}\n%s" % (COUPON, fines(sous)))
        elif all(x.startswith("- ") for x in b):
            h.append('<ul style="margin:0 0 18px;padding-left:20px;">%s</ul>' % "".join(
                '<li style="margin:0 0 8px;">%s</li>' % enligne(x[2:]) for x in b))
            t.append("\n".join("- " + brut(x[2:]) for x in b))
        else:
            h.append('<p style="margin:0 0 16px;">%s</p>' % "<br>".join(enligne(x) for x in b))
            t.append("\n".join(brut(x) for x in b))
    pied_h = ('%s · <a href="mailto:%s" style="color:%s;">%s</a><br>'
              "{%% unsubscribe 'Se désinscrire' %%}" % (html.escape(ADRESSE), CONTACT, GRIS, CONTACT))
    contenu = (
        '<tr><td style="padding:10px 34px 8px;font-family:%s;font-size:16px;line-height:1.6;color:%s;">%s</td></tr>'
        '<tr><td style="padding:18px 34px 28px;border-top:1px solid %s;font-family:%s;font-size:12px;'
        'line-height:1.6;color:%s;">%s</td></tr>' % (SANS, ENCRE, "".join(h), BORD, SANS, GRIS, pied_h))
    corps_html = (
        '<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width,initial-scale=1">%s<title>%s</title></head>'
        '<body class="body" style="margin:0;padding:0;background:%s;">'
        '<div style="display:none;max-height:0;overflow:hidden;opacity:0;">%s</div>'
        '<table role="presentation" width="100%%" cellpadding="0" cellspacing="0" style="background:%s;"><tr>'
        '<td align="center" style="padding:28px 12px;">'
        '<table role="presentation" width="100%%" cellpadding="0" cellspacing="0" style="max-width:560px;background:%s;'
        'border:1.5px solid %s;border-radius:16px;">'
        '<tr><td align="center" style="padding:30px 30px 12px;"><a href="https://le-sac-chat.com">'
        '<img src="%s" width="200" alt="Le Sac Chat" style="display:block;border:0;width:200px;height:auto;"></a></td></tr>'
        '%s</table></td></tr></table></body></html>'
        % (STYLE_TETE, html.escape(mail["objet"]), FOND, html.escape(mail["preheader"]), FOND, BLANC, BORD, LOGO, contenu))
    corps_texte = "\n\n".join(t) + "\n\n--\n%s · %s\n{%% unsubscribe %%}\n" % (ADRESSE, CONTACT)
    return corps_html, corps_texte


def main():
    index = []
    for mail in lire_mails():
        h, t = rendre(mail)
        assert "—" not in h and "—" not in t, mail["slug"]  # aucun tiret long dans un mail client
        (ICI / (mail["slug"] + ".html")).write_text(h, encoding="utf-8")
        (ICI / (mail["slug"] + ".txt")).write_text(t, encoding="utf-8")
        index.append({"slug": mail["slug"], "nom": mail["nom"], "objet": mail["objet"], "preheader": mail["preheader"]})
        print("%-12s %s" % (mail["slug"], mail["objet"]))
    (ICI / "index.json").write_text(json.dumps(index, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
