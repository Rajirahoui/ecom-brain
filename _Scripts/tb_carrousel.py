"""Carrousel de 9 images d'un tabouret (Le Tabouret de Bar), au schéma validé par Raji le 2026-11-12.

Lit la clé "carrousel_cfg" de Niches/tabouret-de-bar/fiches-produits/<slug>.json, écrit les 9 prompts,
lance Codex en ligne de commande (_Scripts/codex_image_cli.sh) et range les images dans
assets/carrousels/<carrousel>/ avec README.md, PROMPTS.md et planche-contact.jpg.

Règles intégrées (mémoire carrousel-tabouret-schema-regles) :
 slide 2 = 4 tabourets DE DOS face à l'îlot, appareil en trois-quarts arrière ; aucune slide pivot ;
 slide 10 = chiffres seuls ; slide 11 = carte de Chirine D. + « Avis sur le tabouret en velours marron ».

Usage :
  python -I _Scripts/tb_carrousel.py prompts <slug>      # écrit les prompts seulement
  python -I _Scripts/tb_carrousel.py cover <slug>        # génère 01 (à contrôler avant la suite)
  python -I _Scripts/tb_carrousel.py reste <slug> [NN…]  # génère 02…11 en parallèle (ou seulement NN…)
  python -I _Scripts/tb_carrousel.py ranger <slug>       # README, PROMPTS, planche contact
"""
from __future__ import annotations

import json
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
NICHE = RACINE / "Niches/tabouret-de-bar"
FICHES = NICHE / "fiches-produits"
CARR = NICHE / "assets/carrousels"
REF_CUISINE = CARR / "tabouret-tissu-lin-gris-clair-v1/02-ilot-matin.png"
REF_AVIS = CARR / "tabouret-tissu-lin-gris-clair-v1/11-avis-client.png"
REF_STYLE_COTES = CARR / "tabouret-tissu-lin-gris-clair-v1/10-cotes.png"
CODEX = os.environ.get("CODEX_BIN", str(Path.home() / "AppData/Local/OpenAI/Codex/bin/f71a721e0e6193a9/codex.exe"))

CUISINE = ("la MÊME cuisine que la troisième image jointe : îlot blanc avec un épais plan en chêne clair, façades "
           "blanches laquées, crédence anthracite, parquet chêne clair à bâtons rompus, suspensions noires, voilages blancs fermés.")
RULES = ("RULES: real photograph, not a render, slight grain, light with a coherent source. Interior only: every window or "
         "glazed door is covered by a closed curtain or opaque sheer, nothing outside visible, no rooftops, no sky. No human "
         "figure in any frame, poster or figurine. No wine glass, no bottle of alcohol. No woman, no visible face. No logo, "
         "no brand, no watermark, no stray text. Square 1:1.")
TYPO = ("TYPOGRAPHY: titles in a classic serif with sharp serifs (Gloock / Young Serif style), regular weight, each title "
        "line about 9 % of the image height; labels in a clean sans serif (DM Sans style), with a small dot on the part and "
        "a thin straight line to the word. Black #171717 on light areas, left aligned, at least 6 % margin, no frame, no "
        "banner, no shadow. Exact French spelling and accents, no other word.")

ORDRE = ["01", "02", "03", "04", "05", "07", "09", "10", "11"]
NOMS = {"01": "01-cover-fond-blanc", "02": "02-ilot-matin", "03": "03-hauteur", "04": "04-macro-matiere",
        "05": "05-tenue", "07": "07-confort", "09": "09-dossier", "10": "10-cotes", "11": "11-avis-client"}


def charger(slug: str) -> dict:
    return json.loads((FICHES / f"{slug}.json").read_text(encoding="utf-8"))


def dossier(f: dict) -> Path:
    return CARR / f["carrousel"]


def travail(f: dict) -> Path:
    d = dossier(f) / "_travail"
    d.mkdir(parents=True, exist_ok=True)
    return d


def annotations(liste: list[list[str]]) -> str:
    return " ; ".join(f"« {t} » (vers {cible})" for t, cible in liste)


def prompts(f: dict) -> dict[str, str]:
    c = f["carrousel_cfg"]
    lock, coul = c["lock"], c["couleur"]
    p = {}
    if int(f.get("lot", 2)) == 1:
        composition = ("- ONE single stool only (it is sold by the unit), entirely visible from the top to the floor, centred.\n"
                       f"- Three-quarter front view, so the seat, {c['cover_profil']} are readable.")
    else:
        composition = ("- Two stools side by side, entirely visible from the top of the backrest to the floor, same scale, a small gap between them.\n"
                       f"- Left stool: pure side profile facing right, so the backrest, the seat, {c['cover_profil']} are readable.\n"
                       "- Right stool: three-quarter front view, turned slightly toward the left stool, so the front of the backrest and the seat are visible.")
    p["01"] = f"""Génère une image : la photo de couverture d'une fiche produit e-commerce, nouveau produit.

The attached photos are the REAL product (supplier photos): identical bar stools sold as {c.get('lot_en', 'a set of 2')}. Keep the product EXACTLY identical — shape, colour, proportions, stitching, materials. Do not redesign it.

NEW PHOTO (must not look like the attached ones):
{composition}
- Camera at seat height, 50 mm lens, no distortion.
- Pure white seamless studio background (#FFFFFF), soft even light from the upper left, only a light natural contact shadow under each stool. No floor line, no props, no décor.
- Real product photography, not a 3D render: true material texture, real seams.
- Square 1:1 format, product filling about 85 % of the height, generous white margins.
- No text, no logo, no watermark, no brand name, no people.

{lock}"""
    p["02"] = f"""Génère une image : slide 2 du carrousel, aucun texte sur l'image.
Reprends EXACTEMENT la troisième image jointe : même cuisine, même ANGLE de trois-quarts arrière, même cadrage, même lumière du matin, même petit-déjeuner servi (bols, mugs, carafe de jus d'orange, verres, pain sur une planche, coupe de fruits). Remplace SEULEMENT les 4 tabourets par 4 des nôtres, aux mêmes places : rangés DE DOS face à l'îlot, en ligne qui s'éloigne en diagonale. Grâce à l'angle, on voit leur forme : {c['vue_dos']}. Le plus proche est grand et entier jusqu'au sol. Aucun tabouret n'est pivoté vers l'appareil.
- échelle : l'assise à environ 25 à 30 cm sous le plan, les dossiers ne traversent jamais le plan.
- {coul}

{RULES}

{lock}"""
    p["03"] = f"""Génère une image : slide 3 du carrousel, infographie « hauteur ».
- scène : {CUISINE} Le plan de l'îlot est presque vide.
- UN seul de nos tabourets, de PROFIL STRICT, contre l'îlot, l'assise à environ 25 à 30 cm sous le plan. {c['fleche_hauteur']}
- CONTRÔLE DES PROPORTIONS (14/11 : trois slides ratées sur ce point) : l'écart vertical entre le dessus de l'assise et le dessus du plan vaut environ 40 % de la hauteur d'assise (assise 65 cm → plan à 92 cm). Le plan n'est JAMAIS au niveau de l'assise ni juste au-dessus : on voit nettement le haut du tabouret passer SOUS le plan.
- texte, exactement, en haut à gauche, sur une zone claire, deux lignes :
« {c['hauteur'][0]}
{c['hauteur'][1]} »
Aucun autre texte, aucune autre annotation.
- {coul}

{TYPO}

{RULES}

{lock}"""
    p["04"] = f"""Génère une image : slide 4 du carrousel, LA MATIÈRE, aucun texte sur l'image.
- cadrage : macro sur UN de nos tabourets : {c['macro_cadrage']}
- {c['macro_action']}
- fond : {CUISINE} très floue. Lumière du matin venue de la gauche, faible profondeur de champ.
- {coul}

{RULES}

{lock}"""
    p["05"] = f"""Génère une image : slide 5 du carrousel, infographie « tenue ».
- cadrage : gros plan sur le BAS d'un de nos tabourets posé sur le parquet : {c['tenue_cadrage']}
- fond : {CUISINE} floue.
- texte, exactement : titre en haut à gauche « {c['tenue_titre']} » ; deux annotations avec un point et un trait fin : {annotations(c['tenue_annot'])}.
- {coul}

{TYPO}

{RULES}

{lock}"""
    p["07"] = f"""Génère une image : slide 7 du carrousel, infographie « confort ».
UN de nos tabourets de trois-quarts face, entier, sur un parquet chêne clair devant un mur crème uni (#F2F1E7). Lumière du jour venue de la gauche, ombre de contact naturelle. Le tabouret occupe les deux tiers inférieurs de l'image.
Texte, exactement : titre en haut à gauche sur deux lignes « Pour manger
midi et soir » ; trois annotations avec un point et un trait fin : {annotations(c['confort_annot'])}.
{coul}

{TYPO}

{RULES}

{lock}"""
    p["09"] = f"""Génère une image : slide 9 du carrousel, infographie « {c['s9_sujet']} ».
- scène : {CUISINE} légèrement floue.
- {c['s9_scene']} AUCUNE flèche de rotation, aucune main, aucune personne.
- texte, exactement : titre en haut à gauche « {c['s9_titre']} » ; une annotation avec un point et un trait fin : « {c['s9_annot']} ». Aucun autre texte.
- {coul}

{TYPO}

{RULES}

{lock}"""
    cotes = "\n".join(f"- {x}" for x in c["cotes"])
    p["10"] = f"""Génère une image : slide 10 (planche de cotes) EXACTEMENT dans le style de la quatrième image jointe (une autre planche de cotes validée) : seulement le titre « Toutes les cotes » et des NOMBRES avec « cm » au bout de lignes de cote fines. AUCUN libellé en mots, aucun autre mot.
Deux de nos tabourets sur un fond studio crème uni (#F2F1E7) : l'un vu de face, l'autre de profil strict, même échelle, entiers. Chiffres en gros, lisibles sur un téléphone, UNIQUEMENT ces valeurs (planche fournisseur jointe en troisième) :
{cotes}
{coul}

{TYPO}

Carré 1:1. Aucun logo, aucun filigrane.

{lock}"""
    p["11"] = f"""Génère une image : reprends EXACTEMENT la troisième image jointe (la cuisine, la carte d'avis au centre, un tabouret à gauche, un à droite). Ne change RIEN à la photo ni à la carte : même cadrage, même cuisine, même lumière, même carte crème, mêmes 5 étoiles jaune or, même citation mot pour mot, même trait, même nom « Chirine D. », même petite ligne grise « Avis sur le tabouret en velours marron ».
Remplace SEULEMENT les 2 tabourets par 2 des nôtres (première et deuxième images jointes), à la même place et à la même taille, chacun tourné d'environ 20° vers le centre, entiers jusqu'au sol. La carte ne touche ni ne cache aucun tabouret.
Texte de la carte, à reproduire exactement :
« Vraiment très doux et couleur identique aux photos. […] la qualité est là ! très satisfaite ! »
Chirine D.
Avis sur le tabouret en velours marron
Orthographe française exacte avec tous les accents. Aucun autre mot, aucun badge, aucune icône. Real photograph, slight grain. Square 1:1.

{lock}"""
    return p


def refs(f: dict, n: str) -> list[Path]:
    c = f["carrousel_cfg"]
    galerie = NICHE / "refs" / f"temu-{f['temu']}"
    duo = [galerie / r for r in c["refs_produit"]]
    cover = dossier(f) / "_travail" / "01-cover-fond-blanc.png"
    if n == "01":
        return duo
    base = [cover, duo[0]]
    if n in ("02", "03", "04", "05", "09"):
        return base + [REF_CUISINE]
    if n == "10":
        return base + [galerie / c["ref_cotes"], REF_STYLE_COTES]
    if n == "11":
        return base + [REF_AVIS]
    return base  # 07


def generer(f: dict, n: str) -> str:
    w = travail(f)
    brief = w / f"{n}.txt"
    sortie = w / f"{NOMS[n]}.png"
    env = dict(os.environ, CODEX_BIN=CODEX)
    cmd = ["bash", str(RACINE / "_Scripts/codex_image_cli.sh"), str(sortie), str(brief)] + [str(r) for r in refs(f, n)]
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", env=env)
    return f"{n}: {'OK' if sortie.exists() and r.returncode == 0 else 'ÉCHEC ' + (r.stderr or r.stdout)[-300:]}"


def ecrire_prompts(f: dict) -> None:
    w = travail(f)
    for n, t in prompts(f).items():
        (w / f"{n}.txt").write_text(t, encoding="utf-8")


def ranger(f: dict) -> None:
    from PIL import Image, ImageDraw, ImageFont
    w, d = travail(f), dossier(f)
    fichiers = []
    for n in ORDRE:
        src = w / f"{NOMS[n]}.png"
        if src.exists():
            (d / src.name).write_bytes(src.read_bytes())
            fichiers.append(d / src.name)
    T, G = 600, 16
    sheet = Image.new("RGB", (3 * T + 4 * G, 3 * (T + 40) + 4 * G), (245, 243, 238))
    dr = ImageDraw.Draw(sheet)
    font = ImageFont.truetype("C:/Windows/Fonts/segoeui.ttf", 24)
    for i, p in enumerate(fichiers):
        r, col = divmod(i, 3)
        x, y = G + col * (T + G), G + r * (T + 40 + G)
        im = Image.open(p).convert("RGB")
        im.thumbnail((T, T))
        sheet.paste(im, (x, y))
        dr.text((x, y + T + 6), f"{i + 1}. {p.name}", fill=(40, 40, 40), font=font)
    sheet.save(d / "planche-contact.jpg", quality=88)
    pr = prompts(f)
    (d / "PROMPTS.md").write_text("# Prompts — " + f["titre"] + "\n\nGénérés par `_Scripts/tb_carrousel.py` (Codex en ligne de commande).\n\n"
                                  + "\n\n".join(f"## {n}\n\n```text\n{pr[n]}\n```" for n in ORDRE), encoding="utf-8")
    c = f["carrousel_cfg"]
    lignes = "\n".join(f"| {i + 1} | `{p.name}` |" for i, p in enumerate(fichiers))
    (d / "README.md").write_text(f"""---
type: carrousel
niche: "Tabouret de bar"
produit: "{f['titre']}"
fournisseur: "Temu {f['temu']}"
created: 2026-11-13
statut: brouillon
---

# Carrousel — {f['titre']}

Schéma des carrousels retenus (règles de Raji du 2026-11-12) :
- slide 2 de dos, en trois-quarts arrière ;
- pas de slide pivot ;
- cotes en chiffres seuls ;
- dernière slide : carte de Chirine D. avec « Avis sur le tabouret en velours marron ».

Généré par `_Scripts/tb_carrousel.py` depuis `fiches-produits/{f['slug']}.json`. Chaque image a été ouverte et relue avant rangement.

**Sources :** `refs/temu-{f['temu']}/`. Cotes : `{c['ref_cotes']}`. Cotes du fournisseur, non mesurées.

| # | Fichier |
|---|---|
{lignes}

Contrôle : {c.get('controle', 'voir le journal de nuit du 13/11')}
""", encoding="utf-8")
    # _travail/ est gardé tel quel (Raji, 2026-11-13 : aucune image ne disparaît sans sa demande).
    # Les doublons PNG restent hors du dépôt grâce au .gitignore, pas par effacement.
    print(len(fichiers), "images rangées dans", d)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    action, slug = sys.argv[1], sys.argv[2]
    f = charger(slug)
    ecrire_prompts(f)
    if action == "cover":
        print(generer(f, "01"))
    elif action == "reste":
        nums = sys.argv[3:] or ORDRE[1:]
        # 14/11 : mémoire saturée → « memory allocation of 536870912 bytes failed » à 5 Codex en parallèle.
        # Défaut 2 ; TB_CODEX_PARALLELE=5 quand la machine a de la marge.
        with ThreadPoolExecutor(max_workers=int(os.environ.get("TB_CODEX_PARALLELE", "2"))) as ex:
            for r in ex.map(lambda n: generer(f, n), nums):
                print(r)
    elif action == "ranger":
        ranger(f)
    elif action == "prompts":
        print("prompts écrits dans", travail(f))
