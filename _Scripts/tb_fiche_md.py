"""Rend fiches-produits/<slug>.json en fiche lisible <slug>.md (SEO, puces, description, FAQ, à valider),
et tient à jour fiches-produits/README.md (index de toutes les fiches).

Usage : python -I _Scripts/tb_fiche_md.py [slug ...]   (sans argument : toutes)
"""
from __future__ import annotations

import html
import json
import re
import sys
from pathlib import Path

FICHES = Path(__file__).resolve().parent.parent / "Niches/tabouret-de-bar/fiches-produits"


def html_vers_md(h: str) -> str:
    h = re.sub(r"<h2>(.*?)</h2>", r"\n\n### \1\n\n", h)
    h = re.sub(r"<strong>(.*?)</strong>", r"**\1**", h)
    h = re.sub(r"<li>(.*?)</li>", r"\n- \1", h)
    h = re.sub(r"</?(ul|p)>", "\n", h)
    h = re.sub(r"<[^>]+>", "", h)
    return re.sub(r"\n{3,}", "\n\n", html.unescape(h)).strip()


def rendre(f: dict) -> str:
    puces = "\n".join(f"- **{p.split('|')[0]}**{p.split('|')[1]}" for p in f["puces"])
    carac = "\n".join(f"| {c.split('|')[0]} | {c.split('|')[1]} |" for c in f["caracteristiques"])
    faq = "\n".join(f"| {q.split('|')[0]} | {q.split('|')[1]} |" for q in f["faq"])
    alts = "\n".join(f"{i}. {a}" for i, a in enumerate(f["alts"], 1))
    lot = int(f.get("lot", 2))
    cond = "l'unité" if lot == 1 else f"le lot de {lot}"
    propres = "".join(f"\n- [ ] {x}" for x in f.get("a_valider", []))
    return f"""---
type: fiche-produit
niche: "Tabouret de bar"
produit: "{f['titre']}"
fournisseur: "Temu {f['temu']}"
carrousel: "assets/carrousels/{f['carrousel']}/"
statut: brouillon (produit DRAFT sur Shopify, prix provisoire)
source_donnees: "{f['slug']}.json"
---

# Fiche produit — {f['titre']}

> Données boutique (source de l'envoi Shopify par `_Scripts/tb_produits.py`) : `{f['slug']}.json`. Cette page en est le rendu lisible (`_Scripts/tb_fiche_md.py`).
> Chiffres = fournisseur (`refs/temu-{f['temu']}/`), non mesurés. Pivot jamais mis en avant sans l'accord de Raji.

## SEO

| Champ | Valeur |
|---|---|
| Titre (H1) | {f['titre']} |
| Titre SEO ({len(f['seo_titre'])} car.) | {f['seo_titre']} |
| Meta description ({len(f['seo_description'])} car.) | {f['seo_description']} |
| URL | `/products/{f['handle']}` |
| Collections (tags) | {', '.join(f['tags'])} |

## Prix

Provisoire : **{f['prix_provisoire']:.2f} €** {cond} (fournisseur {f['prix_fournisseur']:.2f} € × 2,5, arrondi à ,90). Tag `prix-provisoire`. Le vrai prix se fixe à l'étape 3.

## Puces

{puces}

## Description

{html_vers_md(f['description_html'])}

## Caractéristiques

| | |
|---|---|
{carac}

## FAQ

| Question | Réponse |
|---|---|
{faq}

## Textes alternatifs des images (ordre du carrousel)

{alts}

## À valider avant la mise en ligne

- [ ] Prix réel (étape 3).
- [ ] Délai de livraison et frais de retour.
- [ ] Cotes et charge mesurées sur un échantillon.
- [ ] Provenance de l'avis de la slide 11 (Chirine D., tabouret velours) déclarée sur la fiche.{propres}
"""


def index() -> None:
    lignes = []
    for p in sorted(FICHES.glob("*.json")):
        f = json.loads(p.read_text(encoding="utf-8"))
        lignes.append(f"| [{f['titre']}]({f['slug']}.md) | Temu {f['temu']} | {f['prix_provisoire']:.2f} € | `{f['handle']}` |")
    (FICHES / "README.md").write_text(
        "# Fiches produits — Le Tabouret de Bar\n\n"
        "Une fiche = un carrousel (`assets/carrousels/`) + une description SEO. Source de données : `<slug>.json`, envoyé sur Shopify en DRAFT par `_Scripts/tb_produits.py`.\n\n"
        "| Produit | Fournisseur | Prix provisoire | URL |\n|---|---|---|---|\n" + "\n".join(lignes) + "\n", encoding="utf-8")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    slugs = sys.argv[1:] or [p.stem for p in FICHES.glob("*.json")]
    for s in slugs:
        f = json.loads((FICHES / f"{s}.json").read_text(encoding="utf-8"))
        cible = FICHES / f"{s}.md"
        if cible.exists() and "source_donnees:" not in cible.read_text(encoding="utf-8"):
            cible = FICHES / f"{s}.seo.md"  # ne pas écraser une fiche écrite à la main
        cible.write_text(rendre(f), encoding="utf-8")
        print("écrit", cible.name)
    index()
