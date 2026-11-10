#!/usr/bin/env python3
"""Page d'apercu des 9 mails et du popup d'Estrora, pour relecture avant activation.

Lit les templates generes par build_emails.py et le tableau du popup dans
`Niches/luminaires/Flows email.md` §4 : aucun texte n'est recopie ici.
Le logo est integre en data URI, car la page publiee bloque les images externes.

Usage :
    python3 Niches/luminaires/emails/apercu.py <fichier_sortie.html>
"""
import base64
import html
import json
import pathlib
import re
import sys

ICI = pathlib.Path(__file__).resolve().parent
MONTAGE = ICI.parent / "Flows email.md"

FLOWS = [
    ("Bienvenue", "Déclencheur : inscription via le popup (liste Email List). Sortie : dès qu'une commande est passée ou qu'un paiement démarre.",
     [("welcome-1", "Immédiat"), ("welcome-2", "J+2"), ("welcome-3", "J+5")]),
    ("Abandon de checkout", "Déclencheur : paiement démarré sans commande. Sortie : commande passée. Aucune remise avant J+3, et le code seulement pour les non-inscrits.",
     [("checkout-1", "H+1"), ("checkout-2", "J+1"), ("checkout-3", "J+3 · non-inscrits")]),
    ("Post-achat", "Déclencheur : commande passée. Aucun bouton d'achat : la personne a déjà payé.",
     [("postachat-1", "H+1"), ("postachat-2", "J+1"), ("postachat-3", "J+14")]),
]


def popup():
    """Le tableau du §4, ligne par ligne : {reglage: valeur}."""
    partie = MONTAGE.read_text(encoding="utf-8").split("## 4. Le popup", 1)[1].split("\n## ", 1)[0]
    lignes = {}
    for l in partie.splitlines():
        cellules = [c.strip() for c in l.strip().strip("|").split("|")]
        if len(cellules) == 2 and cellules[0] not in ("Réglage", "---"):
            lignes[cellules[0]] = cellules[1]
    return lignes


def sans_guillemets(t):
    return t.strip().strip("«»").strip()


def main():
    sortie = pathlib.Path(sys.argv[1])
    index = {m["slug"]: m for m in json.loads((ICI / "index.json").read_text(encoding="utf-8"))}
    logo_url = re.search(r'^LOGO = "(.+)"$', (ICI / "build_emails.py").read_text(encoding="utf-8"), re.M).group(1)
    logo_fichier = ICI / re.search(r'^LOGO_LOCAL = "(.+)"$', (ICI / "build_emails.py").read_text(encoding="utf-8"), re.M).group(1)
    logo = "data:image/png;base64," + base64.b64encode(logo_fichier.read_bytes()).decode()

    def corps(slug):
        h = (ICI / (slug + ".html")).read_text(encoding="utf-8")
        b = re.search(r"<body[^>]*>(.*)</body>", h, re.S).group(1)
        b = b.replace(logo_url, logo).replace("{{ event.extra.checkout_url }}", "#reprise-du-panier")
        return b.replace("{% unsubscribe 'Se désinscrire' %}", '<a href="#desinscription" style="color:#5E4214;">Se désinscrire</a>')

    sections = []
    for nom, desc, mails in FLOWS:
        cartes = "".join(
            '<article class="mail"><header class="mail__tete"><span class="puce">%s</span>'
            '<p class="mail__objet">%s</p><p class="mail__pre">%s</p></header>'
            '<div class="mail__rendu">%s</div></article>'
            % (html.escape(delai), html.escape(index[slug]["objet"]), html.escape(index[slug]["preheader"]), corps(slug))
            for slug, delai in mails)
        sections.append('<section class="flow"><div class="flow__tete"><h2>%s</h2><p>%s</p></div>'
                        '<div class="mails">%s</div></section>' % (html.escape(nom), html.escape(desc), cartes))

    p = popup()
    champ, bouton = [sans_guillemets(x) for x in p["Champ / bouton"].split(" / ", 1)]
    mention = next(v for k, v in p.items() if k.startswith("Mention"))
    image_fichier = ICI.parent.parent.parent / re.search(r"`([^`]+)`", p["Image"]).group(1)
    image = "data:image/jpeg;base64," + base64.b64encode(image_fichier.read_bytes()).decode()
    sous_titre = p.get("Sous-titre", "")
    sous_titre_html = "" if sous_titre.startswith("aucun") else "<p>%s</p>" % html.escape(sous_titre)
    reglages = "".join("<li><strong>%s</strong> %s</li>" % (html.escape(k), html.escape(v.replace("**", ""))) for k, v in p.items()
                       if k in ("Étape 2", "Déclenchement", "Fréquence", "Exclusions", "Objectif"))

    page = GABARIT.format(
        sections="".join(sections), titre=html.escape(p["Titre"]), sous_titre=sous_titre_html,
        champ=html.escape(champ), bouton=html.escape(bouton), mention=html.escape(mention), reglages=reglages, image=image)
    sortie.write_text(page, encoding="utf-8")
    print(sortie, len(page) // 1024, "Ko")


GABARIT = """<title>Mails Estrora</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Marcellus&family=Jost:wght@300;400;500&display=swap">
<style>
:root{{--fond:#E9E3D8;--carte:#FAF6EF;--encre:#241F19;--doux:#5E4214;--laiton:#8A6220;--trait:rgba(36,31,25,.16);--puce-fond:#241F19;--puce-texte:#FAF6EF;
  --serif:Marcellus,Georgia,'Times New Roman',serif;--sans:Jost,'Helvetica Neue',Arial,sans-serif}}
@media (prefers-color-scheme:dark){{:root:not([data-theme="light"]){{color-scheme:dark;--fond:#1B1712;--carte:#26211A;--encre:#EFE7DA;--doux:#CDB48A;--laiton:#C49A52;--trait:rgba(239,231,218,.16);--puce-fond:#EFE7DA;--puce-texte:#1B1712}}}}
:root[data-theme="dark"]{{color-scheme:dark;--fond:#1B1712;--carte:#26211A;--encre:#EFE7DA;--doux:#CDB48A;--laiton:#C49A52;--trait:rgba(239,231,218,.16);--puce-fond:#EFE7DA;--puce-texte:#1B1712}}
body{{background:var(--fond);color:var(--encre);font-family:var(--sans);font-weight:300;font-size:15px;line-height:1.6;padding-inline:clamp(16px,4vw,48px);padding-block:36px 64px}}
.cadre{{max-width:1240px;margin:0 auto;display:grid;gap:48px}}
h1,h2{{font-family:var(--serif);font-weight:400;text-wrap:balance;margin:0}}
h1{{font-size:clamp(30px,4vw,44px);letter-spacing:.02em}}
h2{{font-size:26px}}
.intro{{display:grid;gap:14px;max-width:70ch}}
.intro p{{margin:0}}
.flow{{display:grid;gap:22px}}
.flow__tete{{display:grid;gap:6px;max-width:75ch}}
.flow__tete p{{margin:0;color:var(--doux)}}
.mails{{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,380px),1fr));gap:22px;align-items:start}}
.mail{{background:var(--carte);border:1px solid var(--trait);display:grid}}
.mail__tete{{padding:16px 18px 14px;display:grid;gap:4px;border-bottom:1px solid var(--trait)}}
.puce{{justify-self:start;background:var(--puce-fond);color:var(--puce-texte);font-size:11.5px;letter-spacing:.1em;text-transform:uppercase;padding:3px 9px;font-weight:500}}
.mail__objet{{margin:6px 0 0;font-family:var(--serif);font-size:18px;line-height:1.3}}
.mail__pre{{margin:0;font-size:13.5px;color:var(--doux)}}
.mail__rendu{{overflow-x:auto;background:#E9E3D8}}
.mail__rendu table{{max-width:100%}}
.popup{{display:grid;grid-template-columns:minmax(0,2fr) minmax(0,1fr);gap:28px;align-items:start}}
.popup .reglages{{grid-column:1/-1}}
@media (max-width:820px){{.popup{{grid-template-columns:1fr}}}}
.ecran{{margin:0;display:grid;gap:8px}}
.ecran figcaption{{font-size:12px;letter-spacing:.1em;text-transform:uppercase;color:var(--doux)}}
.ecran--mobile .maquette{{max-width:340px}}
.maquette.maquette--large{{grid-template-columns:minmax(0,1fr) minmax(0,1.1fr);padding:0;max-width:720px;gap:0}}
.maquette.maquette--large img{{width:100%;height:100%;min-height:100%;object-fit:cover;display:block;max-width:100%}}
.maquette.maquette--large .maquette__form{{padding:34px 30px;align-content:center}}
.maquette__form{{display:grid;gap:14px}}
@media (max-width:520px){{.maquette.maquette--large{{grid-template-columns:1fr}}.maquette.maquette--large img{{aspect-ratio:3/2}}}}
.maquette{{background:#FAF6EF;color:#241F19;border:1px solid rgba(36,31,25,.16);padding:30px 28px;display:grid;gap:14px}}
.maquette h3{{font-family:var(--serif);font-weight:400;font-size:26px;margin:0}}
.maquette p{{margin:0;font-size:14px}}
.maquette .champ{{border:1px solid rgba(36,31,25,.35);padding:12px;font-size:14px;color:#6b6258}}
.maquette .btn{{background:#241F19;color:#FAF6EF;text-align:center;padding:13px;font-size:14px;letter-spacing:.06em}}
.maquette small{{font-size:11.5px;color:#5E4214;line-height:1.5}}
.reglages{{display:grid;gap:8px;margin:0;padding:0;list-style:none}}
.reglages li{{border-bottom:1px solid var(--trait);padding-bottom:8px}}
.reglages strong{{font-weight:500;margin-right:6px}}
</style>
<div class="cadre">
  <div class="intro">
    <h1>Les mails d'Estrora</h1>
    <p>Neuf mails en trois flows, écrits pour la table basse relevable à partir des faits lus sur estrora.com le 22 octobre 2026, et le popup qui alimente la liste.</p>
  </div>
  {sections}
  <section class="flow">
    <div class="flow__tete"><h2>Le popup</h2><p>La mention sous le bouton reste : le RGPD impose d'informer au moment où l'adresse est collectée.</p></div>
    <div class="popup">
      <figure class="ecran">
        <figcaption>Sur ordinateur</figcaption>
        <div class="maquette maquette--large" aria-label="Maquette du popup sur ordinateur">
          <img src="{image}" alt="Table basse relevable Estrora dépliée et dressée pour quatre devant un canapé" width="720" height="960">
          <div class="maquette__form">
            <h3>{titre}</h3>
            {sous_titre}
            <div class="champ">{champ}</div>
            <div class="btn">{bouton}</div>
            <small>{mention}</small>
          </div>
        </div>
      </figure>
      <figure class="ecran ecran--mobile">
        <figcaption>Sur mobile, sans image</figcaption>
        <div class="maquette" aria-label="Maquette du popup sur mobile">
          <div class="maquette__form">
            <h3>{titre}</h3>
            {sous_titre}
            <div class="champ">{champ}</div>
            <div class="btn">{bouton}</div>
            <small>{mention}</small>
          </div>
        </div>
      </figure>
      <ul class="reglages">{reglages}</ul>
    </div>
  </section>
</div>"""

if __name__ == "__main__":
    main()
