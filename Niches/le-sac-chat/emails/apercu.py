#!/usr/bin/env python3
"""Page de relecture des 7 mails (rendus comme dans Klaviyo, avec des valeurs d'exemple) : apercu.html."""
import base64
import html
import json
import pathlib
import re

ICI = pathlib.Path(__file__).resolve().parent
LOGO_URL = "https://cdn.klaviyomail.com/company/VWbHT8/images/47b1b27e-7c7d-4ae4-ae22-71ad824475f3.png"
LOGO = ICI / "le-sac-chat-logo-mail-600-halo.png"
FLOWS = [("Abandon de panier", "Déclenché quand un client commence le paiement sans commander. S'arrête dès qu'il commande.",
          [("panier-1", "1 h après"), ("panier-2", "1 jour après"), ("panier-3", "2 jours après")]),
         ("Vos cadeaux", "5 minutes après une commande qui contient un sac. Chaque client reçoit un code unique.",
          [("cadeaux", "5 min après la commande")]),
         ("Post-achat", "Après chaque commande.",
          [("postachat-1", "1 h après"), ("postachat-2", "2 jours après"), ("postachat-3", "21 jours après")])]


def exemple(h, logo):
    h = h.replace(LOGO_URL, logo)
    h = h.replace("Bonjour{% if first_name %} {{ first_name }}{% endif %},", "Bonjour Léa,")
    h = h.replace("{% coupon_code 'CARTE20' %}", "LSCABCD2345EFGH6")
    h = h.replace("{{ event.extra.checkout_url }}", "#")
    h = re.sub(r"\{% unsubscribe '([^']+)' %\}", r'<a href="#" style="color:#6E625D;">\1</a>', h)
    return h


def main():
    idx = {m["slug"]: m for m in json.loads((ICI / "index.json").read_text(encoding="utf-8"))}
    logo = "data:image/png;base64," + base64.b64encode(LOGO.read_bytes()).decode()
    blocs = []
    for nom, quand, mails in FLOWS:
        cartes = []
        for slug, delai in mails:
            m = idx[slug]
            corps = exemple((ICI / (slug + ".html")).read_text(encoding="utf-8"), logo)
            # le corps du mail est posé tel quel dans la page (pas d'iframe : certains lecteurs les bloquent)
            corps = corps.split("<body", 1)[1].split(">", 1)[1].rsplit("</body>", 1)[0]
            corps = re.sub(r'<div style="display:none;max-height:0;overflow:hidden;opacity:0;">.*?</div>', "", corps, count=1)
            cartes.append(
                '<figure class="mail"><figcaption><span class="delai">%s</span><strong>%s</strong><em>%s</em></figcaption>'
                '<div class="corps">%s</div></figure>'
                % (html.escape(delai), html.escape(m["objet"]), html.escape(m["preheader"]), corps))
        blocs.append('<section><h2>%s</h2><p class="quand">%s</p><div class="rang">%s</div></section>'
                     % (html.escape(nom), html.escape(quand), "".join(cartes)))
    page = """<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Le Sac Chat · aperçu des 7 e-mails</title><style>
body{margin:0;background:#FAEDEB;font-family:-apple-system,'Helvetica Neue',Arial,sans-serif;color:#2A2320}
header{padding:28px 20px 6px;max-width:1200px;margin:0 auto}h1{font-size:24px;margin:0 0 8px}header p{margin:0;color:#6E625D;line-height:1.5}
section{max-width:1200px;margin:0 auto;padding:18px 20px}h2{font-size:19px;margin:18px 0 4px}.quand{margin:0 0 14px;color:#6E625D}
.rang{display:grid;grid-template-columns:repeat(auto-fill,minmax(340px,1fr));gap:18px}
.mail{margin:0;background:#fff;border:1.5px solid #E4C9C4;border-radius:14px;overflow:hidden}
figcaption{padding:12px 14px;border-bottom:1px solid #EEDCD8;display:flex;flex-direction:column;gap:3px;font-size:14px}
figcaption em{color:#6E625D;font-style:normal;font-size:13px}.delai{font-size:11px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:#E8606A}
.corps{background:#FAEDEB}
</style></head><body><header><h1>Le Sac Chat · les 7 e-mails, en brouillon</h1>
<p>Valeurs d'exemple : prénom « Léa », code « LSCABCD2345EFGH6 ». Dans les vrais mails, chaque client reçoit sa propre carte cadeau de 20 €, et le bouton « Reprendre ma commande » rouvre son panier.</p></header>
@@BLOCS@@</body></html>""".replace("@@BLOCS@@", "".join(blocs))
    (ICI / "apercu.html").write_text(page, encoding="utf-8")
    print("apercu.html", len(page) // 1024, "Ko")


if __name__ == "__main__":
    main()
