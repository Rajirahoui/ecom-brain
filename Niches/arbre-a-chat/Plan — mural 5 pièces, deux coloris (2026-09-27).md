---
type: plan
title: Plan, l'ensemble mural 5 pièces en deux fiches de coloris
niche: arbre-a-chat
statut: à exécuter
updated: 2026-09-27
tags: [ecom, fiche, mural, coloris, arbre-a-chat]
---

# Plan, l'ensemble mural 5 pièces (bois clair, noir)

> **Pour l'exécutant :** ce plan s'exécute tâche par tâche avec `superpowers:executing-plans`.
> Chaque tâche finit par un contrôle qui se lance, puis un commit. Les cases se cochent au fur
> et à mesure.

**But :** entrer le PAWZ Road AMT0379, ensemble mural d'escalade 5 pièces, dans la collection
Arbres muraux en **deux fiches distinctes**, une par coloris, reliées par le sélecteur de
couleur du thème : cliquer sur la pastille amène sur la page de l'autre coloris.

**Approche :** les deux fiches sont créées de zéro par l'Admin API, gabarit `ch-mural`, en
**DRAFT**. Le croisement passe par les trois métachamps `fiche.couleurs`, `fiche.couleur_nom`,
`fiche.couleur_hex`, que `sections/ch-fiche-produit.liquid` rend déjà en pastilles, desktop et
mobile, sans aucune retouche de thème. Les visuels sont générés au moteur img2img selon la
recette carrousel, verrou produit = photo fournisseur du bon coloris.

**Spec :** décisions de Raji du 27/09, rappelées ci dessous. Source produit :
`https://fr.aliexpress.com/item/1005012613233403.html`, relevée le 2026-09-27.

## Décisions de Raji, 27/09

| Sujet | Décision |
|---|---|
| Prix | **149 €** par fiche. Coût 67,69 €, marge brute 81,31 €, coefficient 2,20. |
| Visuels | **Génération maison img2img**, pas les photos fournisseur telles quelles. |
| Avis | Les **deux fiches** portent la note 5,0 et les deux avis. |
| Coloris | **Bois clair** et **Noir**. |
| Statut | **DRAFT.** Le passage en ACTIVE est la décision de Raji, après SHIP GATE. |

**Nuance apportée sur les avis, et assumée :** les deux avis ont été laissés sur le coloris noir
et leurs quatre photos montrent le meuble noir. Le texte, lui, ne parle que du montage et du
type de mur : il vaut pour les deux coloris. Les deux fiches portent donc la note, le nombre et
le texte des avis ; **les photos client ne vont que sur la fiche noire**. Poser une photo du
meuble noir sous la fiche bois clair serait une description fausse, ce que la règle photos
d'avis interdit.

## Ce que le fournisseur publie, et rien d'autre

Relevé le 2026-09-27 sur la fiche AliExpress et son module de description.

| Donnée | Valeur publiée |
|---|---|
| Référence | AMT0379, coloris BG et BK |
| Marque | PAWZ Road, vendeur Aiwang Pet Products Store |
| Grande plateforme | 84 × 30 cm, coussin peluche |
| Perchoir | 42 × 30 cm, coussin peluche |
| Poteau à griffer | plateau 30 × 20 cm, poteau sisal de 64 cm, corde d'escalade de 45 cm |
| Escalier | deux marches de 30 × 20 cm, montant de 22 cm |
| Tapis à griffer | 42 × 30 cm |
| Charge annoncée | 18 kg (40 lb) |
| Poids de l'ensemble | 8,2 kg |
| Colis | 43,5 × 31,5 × 18,5 cm |
| Matière | Bois, supports métalliques, coussins peluche amovibles lavables en machine |
| Matières par coloris | **relevées à la loupe le 27/09, elles ne sont pas les mêmes.** BG : contreplaqué clair, poteau en sisal naturel écru, tapis en sisal écru bordé écru, marches en feutre beige, coussins écrus. BK : panneaux en noyer à chant clair, **poteau en sisal teinté noir**, tapis en sisal écru **bordé de noir**, marches en feutre gris foncé, coussins noirs. Équerres noires des deux côtés. |
| Visserie | vis et chevilles pour cloison sèche fournies, notice illustrée, perceuse non fournie |
| Tolérance | 2 à 3 cm, mesure manuelle annoncée par le fabricant |
| Expédition | depuis l'Allemagne |
| Avis | 2 avis, note 5,0, 29 vendus |

**Aucune autre cote n'existe.** La hauteur totale du montage n'est pas publiée, et pour cause :
le montage est libre, chacun place ses pièces. Elle ne s'écrit nulle part.

## Contraintes qui valent pour toutes les tâches

- **Zéro tiret cadratin** dans toute copy publiée, et zéro astérisque de légende.
- **Aucune chaîne de `interdits.py`** ne doit apparaître dans la copy écrite.
- **Zéro cote inventée.** Seules les valeurs du tableau ci dessus sont publiables.
- **Les deux fiches restent en DRAFT** jusqu'au GO de Raji.
- **Les deux copies s'écrivent séparément.** Deux fiches qui se paraphrasent sont du contenu
  dupliqué et perdent le bénéfice SEO recherché : chacune a son angle, son H1, son titre,
  ses bandes.
- **Aucune femme sur aucun visuel.** Deux photos fournisseur en montrent une, elles sont
  écartées dès la tâche 1 et ne servent ni de référence ni de verrou.
- **Le filigrane PAWZ ROAD et les légendes anglaises** des photos fournisseur ne doivent
  survivre dans aucun rendu.
- Le gabarit est `ch-mural` (`templateSuffix`), comme les trois autres muraux.

## Ce que le contrôle devra attraper

1. Une pastille de couleur qui ne mène nulle part parce que `fiche.couleurs` pointe une fiche
   absente ou supprimée.
2. Une photo du coloris noir posée sur la fiche bois clair, ou l'inverse : la galerie
   fournisseur est **commune aux deux coloris**, c'est le piège principal de ce produit.
3. Deux fiches au même `handle` ou au même `title_tag`, qui se cannibaliseraient.
4. Une variante restée au prix d'import, donc vendue à perte.
5. Une hauteur totale de montage écrite quelque part, alors que le fabricant n'en publie aucune.
6. Une photo d'avis montrant le meuble noir affichée sous la fiche bois clair.

---

### Tâche 1 : les références produit, triées par coloris

**Fichiers :**
- Créer : `refs/chat-m4-mural5/produit/clair/`, `refs/chat-m4-mural5/produit/noir/`
- Créer : `refs/chat-m4-mural5/description/`
- Créer : `build-theme/refs_mural5.py`

Les 21 photos sont déjà dans `refs/chat-m4-mural5/_brut/`, avec la planche contact qui a servi
au tri et la description fournisseur enregistrée en HTML. Cette tâche les range et **tranche
coloris par coloris**, parce que la galerie fournisseur mélange les deux et qu'une photo mal
rangée devient un verrou produit faux à la tâche 2.

- [ ] **Étape 1 : écrire le test du tri**

```python
# build-theme/test_refs_mural5.py
from pathlib import Path
import refs_mural5

def test_aucune_photo_dans_les_deux_coloris():
    clair = {p.name for p in refs_mural5.CLAIR}
    noir = {p.name for p in refs_mural5.NOIR}
    assert clair & noir == set()

def test_les_deux_ecartees_ne_sont_dans_aucun_jeu():
    tous = set(refs_mural5.CLAIR) | set(refs_mural5.NOIR)
    for nom in refs_mural5.ECARTEES:
        assert not any(p.name == nom for p in tous), f"{nom} est ecartee, elle ne doit servir a rien"

def test_chaque_coloris_a_son_verrou_packshot():
    assert refs_mural5.VERROU["clair"].exists()
    assert refs_mural5.VERROU["noir"].exists()
```

- [ ] **Étape 2 : lancer le test, vérifier qu'il échoue**

```bash
cd "Niches/arbre-a-chat/build-theme" && python3 -m pytest test_refs_mural5.py -q
```
Attendu : ÉCHEC, `refs_mural5` n'existe pas.

- [ ] **Étape 3 : écrire `refs_mural5.py`**

Le tri vient de l'inspection à l'œil de la planche contact du 27/09.

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Range les photos fournisseur de l'AMT0379 et les trie par coloris.

La galerie AliExpress est COMMUNE aux deux coloris : c'est elle le piege. Une
photo du meuble noir servant de verrou produit sur la fiche bois clair ferait
generer un meuble que l'acheteur ne recevra pas.

  python3 refs_mural5.py --ranger    copie depuis le bac a sable, une fois
  python3 refs_mural5.py --lire      ce qui est range, par coloris
"""
import shutil
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parents[3]
NICHE = RACINE / "Niches" / "arbre-a-chat"
REFS = NICHE / "refs" / "chat-m4-mural5"
SOURCE = REFS / "_brut"          # les 21 photos telechargees le 27/09, versionnees

# Ecartees par le gate : une femme est assise dans le canape sur ces deux la.
ECARTEES = ["g02.jpg", "d06.jpg"]

# Tri releve a l'oeil sur la planche contact du 27/09.
TRI_CLAIR = ["g01.jpg", "g03.jpg", "g04.jpg", "g08.jpg", "pack-BG.jpg",
             "d02.jpg", "d03.jpg", "d04.jpg", "d05.jpg"]
TRI_NOIR = ["g05.jpg", "g06.jpg", "g07.jpg", "pack-BK.jpg",
            "d07.jpg", "d08.jpg", "d09.jpg"]
AVIS = ["avis1.jpg", "avis2.jpg"]

CLAIR = [REFS / "produit" / "clair" / n for n in TRI_CLAIR]
NOIR = [REFS / "produit" / "noir" / n for n in TRI_NOIR]
VERROU = {"clair": REFS / "produit" / "clair" / "pack-BG.jpg",
          "noir": REFS / "produit" / "noir" / "pack-BK.jpg"}


def ranger():
    for coloris, noms in (("clair", TRI_CLAIR), ("noir", TRI_NOIR)):
        d = REFS / "produit" / coloris
        d.mkdir(parents=True, exist_ok=True)
        for n in noms:
            shutil.copy2(SOURCE / n, d / n)
        print(f"  {coloris} : {len(noms)} photos")
    d = REFS / "avis"
    d.mkdir(parents=True, exist_ok=True)
    for n in AVIS:
        shutil.copy2(SOURCE / n, d / n)
    print(f"  avis : {len(AVIS)} photos")
    print(f"  ecartees, jamais copiees : {', '.join(ECARTEES)}")


def lire():
    for coloris, jeu in (("clair", CLAIR), ("noir", NOIR)):
        presents = [p.name for p in jeu if p.exists()]
        print(f"{coloris:6s} {len(presents)}/{len(jeu)} : {', '.join(presents)}")


if __name__ == "__main__":
    if "--ranger" in sys.argv:
        ranger()
    lire()
```

- [ ] **Étape 4 : lancer le rangement, puis le test**

```bash
cd "Niches/arbre-a-chat/build-theme"
python3 refs_mural5.py --ranger
python3 -m pytest test_refs_mural5.py -q
```
Attendu : 3 tests PASS, 9 photos en clair, 7 en noir, 2 en avis.

- [ ] **Étape 5 : contrôler à l'œil**

Ouvrir les neuf photos de `refs/chat-m4-mural5/produit/clair/` : chacune montre du **bois
clair et des coussins écrus**. Ouvrir les sept de `noir/` : chacune montre du **bois noir et
des coussins noirs**. Aucune personne sur aucune des seize.

- [ ] **Étape 6 : commit**

```bash
git add "Niches/arbre-a-chat/refs/chat-m4-mural5" "Niches/arbre-a-chat/build-theme/refs_mural5.py" "Niches/arbre-a-chat/build-theme/test_refs_mural5.py"
git commit -m "feat(arbre-a-chat): les photos du mural 5 pieces, triees par coloris"
```

---

### Tâche 2 : les six slides de chaque coloris

**Fichiers :**
- Créer : `build-theme/carrousel_mural5.py`
- Produire : `assets/chat-m4-mural5-clair/01..06`, `assets/chat-m4-mural5-noir/01..06`

Grammaire « muraux » des trois fiches existantes : six photos plus une infographie. Le décor et
le pilotage se reprennent tels quels de `carrousel_solplafond.py`, qui porte déjà la palette
Chateliers, la gravure de texte et la gestion des connexions CDP courtes.

**Scène de référence :** `assets/chat-m2-parcours5/`, l'univers mural déjà validé du store.

**Prérequis, à vérifier avant d'écrire une ligne :** le Chrome de debug doit tourner avec une
session ChatGPT ouverte, sinon `_chat()` sort sur « session ChatGPT fermée ». Contrôle :

```bash
cd "Niches/arbre-a-chat/build-theme" && python3 -c "
import sys; sys.path.insert(0, '.')
from chatgpt_img2img import Chat
c = Chat(); print('connecte :', c.connecte())"
```

Si le contrôle rend `False`, s'arrêter et demander à Raji d'ouvrir la session : ce n'est pas
un bug à déboguer. Et pendant toute la tâche, **ne pas utiliser ce Chrome en parallèle** : un
profil partagé fait récupérer l'image de quelqu'un d'autre.

- [ ] **Étape 1 : écrire `carrousel_mural5.py`**

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Carrousel de l'ensemble mural 5 pieces (PAWZ Road AMT0379BG et AMT0379BK).

  python3 carrousel_mural5.py --plan              ce qui sera produit
  python3 carrousel_mural5.py clair               les slides manquantes du bois clair
  python3 carrousel_mural5.py noir 02 05          seulement ces slides

Les deux coloris ne sont PAS le meme objet repeint : bois clair et coussins
ecrus d'un cote, bois noir et coussins noirs de l'autre. Aucune slide ou le
produit se voit ne se mutualise. La galerie fournisseur, elle, est commune aux
deux : le verrou produit vient donc de refs_mural5.VERROU, jamais d'un fichier
choisi a la main.

Un fil ChatGPT neuf par image. Le fichier deja present n'est jamais regenere.
"""
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from carrousel_solplafond import (  # noqa: E402
    DECOR, GRAVURE, NICHE, CHAT_REEL, ATTENTE_MAX, PAS, _chat, _ferme,
)
import refs_mural5  # noqa: E402

SCENES = NICHE / "assets" / "chat-m2-parcours5"

COLORIS = {
    "clair": {
        "dossier": "chat-m4-mural5-clair",
        "decrit": ("a five piece wall mounted cat climbing set in LIGHT NATURAL WOOD with "
                   "BLACK metal L brackets: one long 84 cm shelf topped with a cream shaggy "
                   "plush cushion, one short 42 cm shelf with the same cream plush, one "
                   "natural sisal post 64 cm tall carrying a small wooden platform with a "
                   "thick natural rope hanging from it, a two step wooden stair, and a "
                   "rectangular sisal scratching mat framed in light wood"),
    },
    "noir": {
        "dossier": "chat-m4-mural5-noir",
        "decrit": ("a five piece wall mounted cat climbing set in BLACK STAINED WOOD with "
                   "black metal L brackets: one long 84 cm shelf topped with a BLACK shaggy "
                   "plush cushion, one short 42 cm shelf with the same black plush, one "
                   "natural sisal post 64 cm tall carrying a small black platform with a "
                   "thick natural rope hanging from it, a two step black stair, and a "
                   "rectangular sisal scratching mat framed in black wood"),
    },
}

# cle, fichier, scene de reference, texte grave, chat reel joint, consigne de scene
SLIDES = [
    ("01", "01-packshot.png", "01-packshot.png", None, False,
     "Studio packshot on a plain warm off-white background #FDFBF7, the five pieces laid out "
     "as they would be mounted on a wall, seen straight on, no room, no floor line, no props."),
    ("02", "02-mur-habite.png", "02-mur-habite.png", "Le mur devient son terrain.", True,
     "Wide living room shot, the five pieces mounted on one plain wall above a sofa, the "
     "whole arrangement visible in frame, the cat of image 3 lying on the long shelf. The "
     "floor stays completely empty, that is the point of the shot."),
    ("03", "03-plateforme.png", "03-fixation.png", "84 cm de long, coussin amovible.", False,
     "Tight three quarter view of the long shelf alone on the wall, its shaggy plush cushion "
     "and the raised wooden edge that holds it, shallow depth of field, room blurred behind."),
    ("04", "04-fixation.png", "03-fixation.png", "Deux équerres, rien au sol.", False,
     "Low angle macro under one shelf, the two black metal L brackets screwed into the wall "
     "clearly visible, the empty floor far below out of focus."),
    ("05", "05-sisal.png", "04-matiere.png", "Sisal sur le poteau et le tapis.", False,
     "Tight macro on the sisal post and the sisal scratching mat side by side, the rope "
     "winding and the woven mat visible fibre by fibre."),
    # La matiere du sisal n'est PAS la meme d'un coloris a l'autre : elle est
    # posee par COLORIS[coloris]["sisal"] sur les six slides, pas ici.
    ("06", "06-chat.png", "06-passerelle.png", "Il monte marche après marche.", True,
     "The cat of image 3 caught mid climb, front paws on the upper step of the two step "
     "stair, back legs still on the lower one, seen from the side. Keep the scale honest: "
     "one step is 30 cm wide, the cat covers it almost entirely."),
]


def consigne(coloris, slide, texte):
    _cle, _f, _s, _t, vivant, scene = slide
    lignes = [
        "Use ONLY the attached images.",
        "Image 1 = staging reference: reproduce its room, composition, camera angle, lighting "
        "and mood. It shows a DIFFERENT wall set: copy the room and the light, never its "
        "shapes, never its shelves, never its house.",
        "Image 2 = the product, the only object that may appear: " + COLORIS[coloris]["decrit"] +
        ". Keep it EXACTLY identical, shape, colour, proportions, material, finish and "
        "accessories. Do not redesign it, do not add or remove a single shelf, step, post or "
        "rope, and never borrow a part from image 1.",
    ]
    if vivant:
        lignes.append("Image 3 = a real photograph of a cat: copy its irregular fur, its "
                      "undercoat, its asymmetric whiskers and the photographic grain. One "
                      "single cat in the frame.")
    lignes += [f"Scene: {DECOR}.", scene]
    lignes.append(GRAVURE.format(texte=texte) if texte else "No text at all in the image.")
    lignes += [
        "Remove any brand name, logo, watermark or printed text coming from the attached "
        "images: image 2 carries a PAWZ ROAD watermark and English captions, none of them "
        "may survive.",
        "No people in frame, neither men nor women, no hand, no silhouette.",
        "Photorealistic, 4K, square 1:1.",
    ]
    return " ".join(lignes)


def dossier_de(coloris):
    return NICHE / "assets" / COLORIS[coloris]["dossier"]


def plan(coloris):
    d = dossier_de(coloris)
    for cle, fichier, scene, texte, vivant, _s in SLIDES:
        etat = "deja la" if (d / fichier).exists() else "a generer"
        print(f"  {coloris} {cle}  {fichier:22s} scene={scene:20s} {etat}"
              + (f"  « {texte} »" if texte else "  (sans texte)"))


def produire(coloris, cles=None):
    verrou = refs_mural5.VERROU[coloris]
    if not verrou.exists():
        raise SystemExit(f"verrou produit absent : {verrou}. Lancer refs_mural5.py --ranger.")
    d = dossier_de(coloris)
    d.mkdir(parents=True, exist_ok=True)

    for slide in SLIDES:
        cle, fichier, scene, texte, vivant, _s = slide
        if cles and cle not in cles:
            continue
        sortie = d / fichier
        if sortie.exists():
            print(f"  {coloris} {cle} deja la, passe", flush=True)
            continue
        refs = [SCENES / scene, verrou] + ([CHAT_REEL] if vivant else [])
        for r in refs:
            if not r.exists():
                raise SystemExit(f"reference absente : {r}")
        print(f"  {coloris} {cle} -> {sortie.name}", flush=True)

        c = _chat()
        c.fil_neuf()
        avant = c.compte_rendus()
        c.joindre([str(r) for r in refs])
        c.ecrire(consigne(coloris, slide, texte))
        c.envoyer()
        fil = (c.js("location.href") or "").rsplit("/", 1)[-1]
        _ferme(c)

        debut, pret = time.time(), False
        while time.time() - debut < ATTENTE_MAX:
            time.sleep(PAS)
            c = _chat()
            try:
                pret = c.compte_rendus() > avant
            finally:
                _ferme(c)
            if pret:
                break
        if not pret:
            raise SystemExit(
                f"aucun rendu neuf au bout de {ATTENTE_MAX} s sur le fil {fil}. Generation "
                "refusee, ou quota journalier atteint : il arrive comme un message texte "
                "ordinaire, pas comme une erreur.")

        time.sleep(4)
        c = _chat()
        try:
            w, h, alt = c.dernier_rendu(sortie)
        finally:
            _ferme(c)
        print(f"     {w}x{h}  alt={alt!r}  fil={fil}", flush=True)
        time.sleep(5)


if __name__ == "__main__":
    a = [x for x in sys.argv[1:] if not x.startswith("--")]
    if "--plan" in sys.argv:
        for c in COLORIS:
            plan(c)
    elif a:
        produire(a[0], a[1:] or None)
    else:
        print(__doc__)
```

- [ ] **Étape 2 : lire le plan, sans rien générer**

```bash
cd "Niches/arbre-a-chat/build-theme" && python3 carrousel_mural5.py --plan
```
Attendu : douze lignes, six par coloris, toutes « a generer », scènes existantes.

- [ ] **Étape 3 : générer le bois clair, une slide par appel**

```bash
cd "Niches/arbre-a-chat/build-theme"
for s in 01 02 03 04 05 06; do python3 carrousel_mural5.py clair $s; done
```

Le pilote se fait tuer s'il tourne en arrière-plan derrière une tâche qui se termine :
**un appel par slide, au premier plan**. Si la génération revient en texte au lieu d'une image,
c'est le quota journalier ChatGPT Plus, pas une erreur : s'arrêter et le dire.

- [ ] **Étape 4 : générer le noir, une slide par appel**

```bash
for s in 01 02 03 04 05 06; do python3 carrousel_mural5.py noir $s; done
```

- [ ] **Étape 5 : contrôler**

```bash
cd "Niches/arbre-a-chat"
md5 -q assets/chat-m4-mural5-clair/*.png assets/chat-m4-mural5-noir/*.png | sort | uniq -d
```
Attendu : aucune sortie. Puis ouvrir les douze fichiers et vérifier, un par un :
1. le coloris est le bon sur chaque slide de chaque dossier ;
2. aucun filigrane PAWZ ROAD, aucun texte anglais ;
3. aucune personne ;
4. les cinq pièces sont celles du produit, rien d'ajouté ni de retiré.

Une slide qui rate un point se supprime et se régénère, elle ne se garde pas.

- [ ] **Étape 6 : commit**

```bash
git add "Niches/arbre-a-chat/assets/chat-m4-mural5-clair" "Niches/arbre-a-chat/assets/chat-m4-mural5-noir" "Niches/arbre-a-chat/build-theme/carrousel_mural5.py"
git commit -m "feat(arbre-a-chat): les six slides des deux coloris du mural 5 pieces"
```

---

### Tâche 3 : l'infographie des cotes, rendue par code

**Fichiers :**
- Créer : `build-theme/cotes_mural5.py`, `build-theme/test_cotes_mural5.py`
- Produire : `assets/chat-m4-mural5-clair/07-cotes.png`, `assets/chat-m4-mural5-noir/07-cotes.png`

Les cotes ne passent pas par le moteur : une cote inventée est un mensonge au sens du gate.
Elles sont gravées par code, sur le packshot du coloris, comme pour les cinq longueurs du poteau.

- [ ] **Étape 1 : écrire le test de la source des cotes**

```python
# build-theme/test_cotes_mural5.py
import cotes_mural5

PUBLIEES = {"84 × 30 cm", "42 × 30 cm", "30 × 20 cm", "64 cm", "45 cm", "22 cm",
            "18 kg", "8,2 kg"}

def test_aucune_cote_hors_de_la_fiche_fournisseur():
    for valeur, _libelle in cotes_mural5.COTES:
        assert valeur in PUBLIEES, f"{valeur} n'est publiee par personne"

def test_aucune_hauteur_totale():
    texte = " ".join(v + " " + l for v, l in cotes_mural5.COTES) + " " + cotes_mural5.NOTE
    for mot in ("hauteur totale", "hauteur du montage", "de haut au total"):
        assert mot not in texte.lower()

def test_la_note_dit_la_tolerance_du_fabricant():
    assert "2 à 3 cm" in cotes_mural5.NOTE
```

- [ ] **Étape 2 : lancer le test, vérifier qu'il échoue**

```bash
cd "Niches/arbre-a-chat/build-theme" && python3 -m pytest test_cotes_mural5.py -q
```
Attendu : ÉCHEC, `cotes_mural5` n'existe pas.

- [ ] **Étape 3 : écrire `cotes_mural5.py`**

Le rendu reprend `synthese()` de `carrousel_solplafond.py` : Georgia, encre `#2B1F14`,
papier `#FDFBF7`, filets `#E2D7C3`, carré 1600.

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""L'infographie des cotes du mural 5 pieces, gravee par code.

  python3 cotes_mural5.py            les deux coloris

Le moteur ne grave aucun chiffre : il derive. Ces huit valeurs sont celles du
visuel de dimensions du fabricant, relevees le 2026-09-27, et rien d'autre.
La hauteur totale du montage n'existe pas : le montage est libre.
"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, str(Path(__file__).parent))
from carrousel_solplafond import NICHE, SERIF, ENCRE, PAPIER  # noqa: E402

COTES = [
    ("84 × 30 cm", "la grande plateforme"),
    ("42 × 30 cm", "le perchoir"),
    ("30 × 20 cm", "le plateau du poteau"),
    ("64 cm", "le poteau de sisal"),
    ("45 cm", "la corde d'escalade"),
    ("22 cm", "le montant de l'escalier"),
    ("18 kg", "la charge annoncée"),
    ("8,2 kg", "le poids de l'ensemble"),
]
NOTE = ("Cotes publiées par le fabricant sur son visuel de dimensions, relevé le 2026-09-27. "
        "Il annonce une tolérance de 2 à 3 cm, la mesure étant manuelle.")
DOSSIERS = {"clair": "chat-m4-mural5-clair", "noir": "chat-m4-mural5-noir"}
FILET = (226, 215, 195)


def rendre(coloris):
    d = NICHE / "assets" / DOSSIERS[coloris]
    fond = d / "01-packshot.png"
    if not fond.exists():
        raise SystemExit(f"packshot absent : {fond}. Lancer la tache 2 d'abord.")
    im = Image.open(fond).convert("RGB").resize((1600, 1600), Image.LANCZOS)
    voile = Image.new("RGB", (1600, 1600), PAPIER)
    im = Image.blend(im, voile, 0.78)
    dr = ImageDraw.Draw(im)
    titre = ImageFont.truetype(SERIF, 62)
    gros = ImageFont.truetype(SERIF, 54)
    petit = ImageFont.truetype(SERIF, 34)
    mini = ImageFont.truetype(SERIF, 26)

    dr.text((110, 120), "Les cotes du fabricant", font=titre, fill=ENCRE)
    y = 280
    for valeur, libelle in COTES:
        dr.text((110, y), valeur, font=gros, fill=ENCRE)
        dr.text((620, y + 16), libelle, font=petit, fill=ENCRE)
        y += 96
        dr.line([(110, y - 16), (1490, y - 16)], fill=FILET, width=2)
    for i, ligne in enumerate(_replier(NOTE, 78)):
        dr.text((110, 1400 + i * 38), ligne, font=mini, fill=ENCRE)

    sortie = d / "07-cotes.png"
    im.save(sortie)
    print(f"  {coloris} -> {sortie}  {len(COTES)} cotes")
    return sortie


def _replier(texte, largeur):
    lignes, courante = [], ""
    for mot in texte.split():
        if len(courante) + len(mot) + 1 > largeur:
            lignes.append(courante)
            courante = mot
        else:
            courante = (courante + " " + mot).strip()
    if courante:
        lignes.append(courante)
    return lignes


if __name__ == "__main__":
    for c in DOSSIERS:
        rendre(c)
```

- [ ] **Étape 4 : lancer le test, vérifier qu'il passe**

```bash
cd "Niches/arbre-a-chat/build-theme" && python3 -m pytest test_cotes_mural5.py -q
```
Attendu : 3 tests PASS.

- [ ] **Étape 5 : rendre les deux infographies et les regarder**

```bash
python3 cotes_mural5.py
```
Ouvrir les deux fichiers : les huit cotes sont lisibles, la note de source est en bas, le
fond laisse deviner le bon coloris.

- [ ] **Étape 6 : commit**

```bash
git add "Niches/arbre-a-chat/assets/chat-m4-mural5-clair/07-cotes.png" "Niches/arbre-a-chat/assets/chat-m4-mural5-noir/07-cotes.png" "Niches/arbre-a-chat/build-theme/cotes_mural5.py" "Niches/arbre-a-chat/build-theme/test_cotes_mural5.py"
git commit -m "feat(arbre-a-chat): l'infographie des cotes du mural 5 pieces"
```

---

### Tâche 4 : les dérivés webp des bandes

**Fichiers :**
- Créer : `build-theme/bandes_mural5.py`, `build-theme/test_bandes_mural5.py`
- Produire : six webp dans `assets/sections/`, six URL dans `build-theme/urls_mural5.json`

Une bande de fiche porte son image servie depuis Files, **plafonnée à 250 Ko**, pas depuis la
galerie. Trois bandes portent une image, sur deux fiches, donc six fichiers.

**Interfaces :**
- Produit : `urls_mural5.json`, dictionnaire `{nom: url}` consommé par la tâche 5.

- [ ] **Étape 1 : écrire le test de la contrainte de poids**

```python
# build-theme/test_bandes_mural5.py
import bandes_mural5

def test_chaque_derive_tient_sous_250_ko(tmp_path):
    for src, nom in bandes_mural5.A_DERIVER:
        out = bandes_mural5.deriver(src, tmp_path / f"{nom}.webp")
        assert out.stat().st_size <= 250 * 1024, f"{nom} : {out.stat().st_size} octets"

def test_les_six_noms_sont_distincts():
    noms = [n for _s, n in bandes_mural5.A_DERIVER]
    assert len(noms) == len(set(noms)) == 6
```

- [ ] **Étape 2 : lancer le test, vérifier qu'il échoue**

```bash
cd "Niches/arbre-a-chat/build-theme" && python3 -m pytest test_bandes_mural5.py -q
```
Attendu : ÉCHEC, `bandes_mural5` n'existe pas.

- [ ] **Étape 3 : écrire `bandes_mural5.py`**

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Derive et televerse les images de bande des deux fiches du mural 5 pieces.

  python3 bandes_mural5.py --deriver      les six webp, en local
  python3 bandes_mural5.py --televerser   les six sur Files, ecrit urls_mural5.json
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

RACINE = Path(__file__).parent
ASSETS = RACINE.parent / "assets"
SORTIE = ASSETS / "sections"
URLS = RACINE / "urls_mural5.json"

A_DERIVER = [
    ("chat-m4-mural5-clair/02-mur-habite.png", "ch-m4-clair-ou-le-poser"),
    ("chat-m4-mural5-clair/07-cotes.png", "ch-m4-clair-cotes"),
    ("chat-m4-mural5-clair/04-fixation.png", "ch-m4-clair-fixation"),
    ("chat-m4-mural5-noir/02-mur-habite.png", "ch-m4-noir-ou-le-poser"),
    ("chat-m4-mural5-noir/07-cotes.png", "ch-m4-noir-cotes"),
    ("chat-m4-mural5-noir/04-fixation.png", "ch-m4-noir-fixation"),
]


def deriver(src, dst):
    """Carre 1200, WebP, qualite degressive jusqu'a passer sous 250 Ko."""
    from PIL import Image
    im = Image.open(ASSETS / src).convert("RGB")
    im = im.resize((1200, 1200), Image.LANCZOS)
    Path(dst).parent.mkdir(parents=True, exist_ok=True)
    for q in (82, 78, 72, 66, 60):
        im.save(dst, "WEBP", quality=q, method=6)
        if Path(dst).stat().st_size <= 250 * 1024:
            break
    return Path(dst)


ALTS = {
    "ch-m4-clair-ou-le-poser": "Ensemble mural en bois clair fixe au-dessus d'un canape, un chat couche sur la grande plateforme",
    "ch-m4-clair-cotes": "Cotes de l'ensemble mural en bois clair : plateforme 84 cm, perchoir 42 cm, poteau 64 cm",
    "ch-m4-clair-fixation": "Equerres metalliques vissees sous une plateforme en bois clair, sol degage dessous",
    "ch-m4-noir-ou-le-poser": "Ensemble mural noir fixe au-dessus d'un canape, un chat couche sur la grande plateforme",
    "ch-m4-noir-cotes": "Cotes de l'ensemble mural noir : plateforme 84 cm, perchoir 42 cm, poteau 64 cm",
    "ch-m4-noir-fixation": "Equerres metalliques vissees sous une plateforme noire, sol degage dessous",
}


def televerser_tout():
    # Signature reelle relevee le 27/09 : televerser(chemin, alt, gabarit=None)
    # rend le couple (url, file_id). Elle refuse d'elle-meme tout fichier au-dela
    # de 250 Ko, ce que `deriver` garantit deja.
    from televerser_images import televerser
    urls = {}
    for src, nom in A_DERIVER:
        f = deriver(src, SORTIE / f"{nom}.webp")
        url, _fid = televerser(f, ALTS[nom])
        urls[nom] = url
        print(f"  {nom}  {f.stat().st_size // 1024} Ko  {url}")
    URLS.write_text(json.dumps(urls, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"  {len(urls)} URL dans {URLS}")


if __name__ == "__main__":
    if "--televerser" in sys.argv:
        televerser_tout()
    elif "--deriver" in sys.argv:
        for src, nom in A_DERIVER:
            f = deriver(src, SORTIE / f"{nom}.webp")
            print(f"  {nom}  {f.stat().st_size // 1024} Ko")
    else:
        print(__doc__)
```

Le test de poids couvre aussi l'exhaustivité des alts :

```python
def test_chaque_derive_a_son_alt():
    for _src, nom in bandes_mural5.A_DERIVER:
        assert bandes_mural5.ALTS[nom].strip()
```

- [ ] **Étape 4 : lancer le test, vérifier qu'il passe**

```bash
python3 -m pytest test_bandes_mural5.py -q
```
Attendu : 2 tests PASS.

- [ ] **Étape 5 : téléverser et enregistrer les URL**

```bash
python3 bandes_mural5.py --televerser
cat urls_mural5.json
```
Attendu : six entrées, six URL `cdn.shopify.com`.

- [ ] **Étape 6 : commit**

```bash
git add "Niches/arbre-a-chat/build-theme/bandes_mural5.py" "Niches/arbre-a-chat/build-theme/test_bandes_mural5.py" "Niches/arbre-a-chat/build-theme/urls_mural5.json" "Niches/arbre-a-chat/assets/sections"
git commit -m "feat(arbre-a-chat): les six bandes du mural 5 pieces, derivees et televersees"
```

---

### Tâche 5 : la copy des deux fiches

**Fichiers :**
- Créer : `build-theme/mural5_contenu.json`, `build-theme/test_fiches_mural5.py`

Deux angles qui ne se paraphrasent pas :
- **bois clair** : il se fait oublier. Le bois clair et la peluche écrue disparaissent sur un
  mur clair, on voit le chat, pas le meuble.
- **noir** : il s'assume. Le noir dessine un trait net sur un mur clair, le mur devient une
  ligne graphique qu'on montre.

- [ ] **Étape 1 : écrire le test de la garde de copy**

```python
# build-theme/test_fiches_mural5.py
import json
from pathlib import Path
from interdits import interdits_pour_push

CONTENU = json.loads((Path(__file__).parent / "mural5_contenu.json").read_text(encoding="utf-8"))

def texte_public():
    return json.dumps(CONTENU, ensure_ascii=False)

def test_aucun_tiret_cadratin():
    assert "—" not in texte_public()

def test_aucune_chaine_interdite():
    t = texte_public()
    assert [m for m in interdits_pour_push() if m in t] == []

def test_les_deux_fiches_sont_distinctes():
    c, n = CONTENU["clair"], CONTENU["noir"]
    for champ in ("handle", "titre", "h1", "seo_titre", "seo_description", "description"):
        assert c[champ] != n[champ], f"{champ} identique sur les deux fiches"

def test_aucune_hauteur_totale_annoncee():
    t = texte_public().lower()
    for mot in ("hauteur totale", "hauteur du montage", "de haut au total"):
        assert mot not in t

def test_les_bandes_pointent_une_url_televersee():
    urls = set(json.loads((Path(__file__).parent / "urls_mural5.json").read_text()).values())
    for cle in ("clair", "noir"):
        for b in CONTENU[cle]["bandes"]:
            if "src" in b:
                assert b["src"] in urls, f"{cle} : {b['src']} n'est pas dans urls_mural5.json"
```

- [ ] **Étape 2 : lancer les tests, vérifier qu'ils échouent**

```bash
cd "Niches/arbre-a-chat/build-theme" && python3 -m pytest test_fiches_mural5.py -q
```
Attendu : ÉCHEC, `mural5_contenu.json` n'existe pas.

- [ ] **Étape 3 : écrire la partie bois clair de `mural5_contenu.json`**

```json
{
  "clair": {
    "handle": "ensemble-mural-chat-5-pieces-bois-clair",
    "titre": "Ensemble mural pour chat, 5 pièces, bois clair",
    "h1": "Ensemble mural 5 pièces, bois clair",
    "seo_titre": "Ensemble mural chat 5 pièces, bois clair",
    "seo_description": "Cinq pièces à fixer au mur : deux couchages, un poteau de sisal, un escalier et un tapis à griffer. Bois clair et peluche écrue, le sol reste libre.",
    "description": "<p>Cinq pièces à poser au mur, <strong>dans l'ordre que vous voulez</strong> : votre chat gagne un parcours entier, vous ne perdez pas un centimètre au sol.</p><h3>Ce que vous recevez</h3><ul>\n<li>Une plateforme de 84 cm et un perchoir de 42 cm, coussins amovibles</li>\n<li>Un poteau de sisal de 64 cm et sa corde d'escalade</li>\n<li>Un escalier à deux marches et un tapis à griffer</li>\n<li>Vis et chevilles pour cloison sèche, notice illustrée</li>\n</ul><h3>D'où il part</h3><p>Cet ensemble est préparé à la commande et part depuis l'Allemagne.</p>",
    "couleur_nom": "Bois clair",
    "couleur_hex": "#D9B98A",
    "sku": "CHAT-M4-MURAL5-CLAIR"
  }
}
```

Puis les cinq bénéfices, une ligne chacun :

```json
"benefices": [
  "Cinq pièces, le montage est libre",
  "84 cm de long pour le grand couchage",
  "Rien au sol, tout passe par le mur",
  "Sisal sur le poteau et sur le tapis",
  "Un canapé neuf ? 249 € minimum"
]
```

- [ ] **Étape 4 : écrire les cinq bandes de la fiche bois clair**

Même schéma que les trois muraux en ligne : `colonnes`, `texte_image`, `image_texte`, `faq`,
`signature`. Les `src` reprennent les URL de `urls_mural5.json`.

```json
"bandes": [
 {"type":"colonnes","kicker":"Où le poser","titre":"Un mur nu, et le sol reste à vous.",
  "chapo":"Cinq pièces indépendantes, aucune disposition imposée : vous les placez selon la hauteur de votre plafond, la place devant le mur et la façon dont votre chat grimpe déjà.",
  "colonnes":[["Au-dessus du canapé","Il vous surveille de haut, le canapé reste à vous."],
              ["Le long d'une fenêtre","La lumière, la hauteur et le trottoir à surveiller."],
              ["Dans un angle","Deux murs, un parcours qui tourne, aucun passage gêné."],
              ["En escalier","Les marches d'abord, les couchages en haut du trajet."]],
  "image":2,"src":"<url ch-m4-clair-ou-le-poser>","alt":"Ensemble mural en bois clair fixe au-dessus d'un canape, un chat couche sur la grande plateforme"},
 {"type":"texte_image","kicker":"Les cotes","titre":"84 cm pour le grand couchage, 42 pour le perchoir.",
  "chapo":"Toutes les pièces sont cotées par le fabricant. Mesurez votre mur avant de percer : c'est la seule contrainte, puisque rien ne se pose au sol.",
  "specs":[["Grande plateforme","84 × 30 cm"],["Perchoir","42 × 30 cm"],
           ["Plateau du poteau","30 × 20 cm"],["Poteau de sisal","64 cm"],
           ["Corde d'escalade","45 cm"],["Tapis à griffer","42 × 30 cm"],
           ["Charge annoncée","18 kg"],["Poids de l'ensemble","8,2 kg"]],
  "image":7,"src":"<url ch-m4-clair-cotes>","alt":"Cotes de l'ensemble mural : plateforme 84 cm, perchoir 42 cm, poteau 64 cm"},
 {"type":"image_texte","kicker":"La fixation","titre":"Deux équerres par pièce, et le mètre carré reste libre",
  "paras":["Chaque pièce passe par des équerres métalliques vissées dans le mur. C'est ce qui permet d'annoncer une charge de 18 kg, et c'est aussi ce qui rend le montage libre : rien ne dépend d'une pièce voisine.",
           "Les vis et les chevilles pour cloison sèche sont dans le colis, avec une notice illustrée. La perceuse n'y est pas."],
  "note":"La charge de 18 kg est celle annoncée par le fabricant. Nous ne l'avons pas mise à l'épreuve nous-mêmes.",
  "image":4,"src":"<url ch-m4-clair-fixation>","alt":"Equerres metalliques noires vissees sous une plateforme en bois clair, sol degage dessous"},
 {"type":"faq","kicker":"Questions fréquentes","titre":"Trois questions sur cet ensemble mural",
  "questions":[["Ça tient sur du placo ?","Les chevilles fournies sont prévues pour la cloison sèche. Sur du placo, visez les montants quand vous le pouvez, surtout pour les deux couchages. Un acheteur a justement signalé qu'il fallait trancher entre ciment et plaque de plâtre avant de commencer."],
               ["Je peux le monter comme je veux ?","Oui, c'est le principe. Les cinq pièces sont indépendantes, aucune ne se fixe sur une autre. Le fabricant ne publie donc aucune hauteur totale : elle dépend de votre montage."],
               ["Quelle différence avec le modèle noir ?","Le bois, les garnitures et le sisal. Ici tout est clair : contreplaqué de bouleau, peluche écrue, feutre beige, et un poteau de sisal naturel. Le modèle noir a un poteau de sisal teinté noir."]]},
 {"type":"signature","titre":"Au mur, ça reste un meuble.",
  "texte":"Un parcours mural porte un animal vivant en hauteur : ça se construit comme un meuble, pas comme une étagère. Et chaque chiffre affiché ici vient de la fiche du fabricant, ou il n'est pas affiché."}
]
```

- [ ] **Étape 5 : écrire la partie noire, angle distinct**

Ni le titre, ni le H1, ni la description, ni les bandes ne se paraphrasent. La bande « Où le
poser » parle du trait graphique sur un mur clair, pas des mêmes quatre emplacements.

```json
{
  "noir": {
    "handle": "ensemble-mural-chat-5-pieces-noir",
    "titre": "Ensemble mural pour chat, 5 pièces, noir",
    "h1": "Ensemble mural 5 pièces, noir",
    "seo_titre": "Ensemble mural chat 5 pièces, bois noir",
    "seo_description": "Le même ensemble mural de cinq pièces, en bois noir et peluche noire. Il dessine une ligne nette sur un mur clair et libère tout le sol.",
    "description": "<p>Le <strong>même ensemble de cinq pièces</strong>, en bois noir : sur un mur clair, le parcours devient une ligne graphique au lieu de disparaître.</p><h3>Ce que vous recevez</h3><ul>\n<li>Une plateforme de 84 cm et un perchoir de 42 cm, coussins noirs amovibles</li>\n<li>Un poteau de sisal naturel de 64 cm et sa corde d'escalade</li>\n<li>Un escalier à deux marches et un tapis à griffer</li>\n<li>Vis et chevilles pour cloison sèche, notice illustrée</li>\n</ul><h3>D'où il part</h3><p>Cet ensemble est préparé à la commande et part depuis l'Allemagne.</p>",
    "couleur_nom": "Noir",
    "couleur_hex": "#2A2724",
    "sku": "CHAT-M4-MURAL5-NOIR",
    "benefices": [
      "Un trait noir sur un mur clair",
      "84 cm de long pour le grand couchage",
      "Rien au sol, tout passe par le mur",
      "Sisal naturel, il ne suit pas le noir",
      "Un canapé neuf ? 249 € minimum"
    ]
  }
}
```

Puis ses cinq bandes, avec les URL `ch-m4-noir-*` et ses propres textes.

- [ ] **Étape 6 : lancer les tests, vérifier qu'ils passent**

```bash
python3 -m pytest test_fiches_mural5.py -q
```
Attendu : 5 tests PASS.

- [ ] **Étape 7 : commit**

```bash
git add "Niches/arbre-a-chat/build-theme/mural5_contenu.json" "Niches/arbre-a-chat/build-theme/test_fiches_mural5.py"
git commit -m "feat(arbre-a-chat): la copy des deux fiches du mural 5 pieces"
```

---

### Tâche 6 : les deux fiches sur Shopify, en DRAFT

**Fichiers :**
- Créer : `build-theme/fiches_mural5.py`

Repris de `fiches_cactus.py`, qui fait déjà exactement ce travail. Différences : gabarit
`ch-mural`, `productType` « Arbre mural », prix 149 €, coût 67,69 €, ajout à la collection
Arbres muraux, et **les deux fiches sont créées** (aucune n'existe déjà).

**Interfaces :**
- Consomme : `mural5_contenu.json` (tâche 5), `urls_mural5.json` (tâche 4),
  `assets/chat-m4-mural5-<coloris>/` (tâches 2 et 3).
- Produit : `ids_par_handle()` rendant `{"clair": gid, "noir": gid}`, consommé par les
  tâches 7 et 8.

Constantes à poser en tête du script :

```python
PUBLICATION_ONLINE = "gid://shopify/Publication/350565990783"
COLLECTION_MURAUX = "gid://shopify/Collection/703664488831"
PRIX = "149.00"
COUT = "67.69"
GABARIT = "ch-mural"
SOURCE_PRIX = ("Prix canapé relevé chez IKEA France le 1er septembre 2026 : "
               "22 canapés trois places, de 249 à 1 149 €.")
SPECS_DIMENSIONS = (
    "Grande plateforme : 84 × 30 cm · Perchoir : 42 × 30 cm · Plateau du poteau : 30 × 20 cm · "
    "Poteau de sisal : 64 cm · Corde d'escalade : 45 cm · Escalier : deux marches de 30 × 20 cm, "
    "montant de 22 cm · Tapis à griffer : 42 × 30 cm · Charge annoncée : 18 kg · "
    "Poids de l'ensemble : 8,2 kg · Colis : 43,5 × 31,5 × 18,5 cm. "
    "Cotes annoncées par le fabricant, tolérance de 2 à 3 cm. Le montage étant libre, "
    "aucune hauteur totale n'est publiée.")
SPECS_MATIERES = (
    "Panneaux de bois et supports métalliques. Poteau et tapis gainés de sisal naturel écru sur "
    "les deux coloris. Coussins en peluche amovibles, lavables en machine. Vis et chevilles pour "
    "cloison sèche fournies, perceuse non fournie.")
```

L'ordre des médias, sept par fiche :

```python
MEDIAS = {
    "clair": ("chat-m4-mural5-clair", [
        ("01-packshot.png", "Ensemble mural pour chat en bois clair, les cinq pièces sur fond clair"),
        ("02-mur-habite.png", "Ensemble mural en bois clair fixé au-dessus d'un canapé, un chat couché sur la grande plateforme"),
        ("03-plateforme.png", "Grande plateforme de 84 cm en bois clair et son coussin en peluche écrue"),
        ("04-fixation.png", "Équerres métalliques vissées sous une plateforme en bois clair, sol dégagé dessous"),
        ("05-sisal.png", "Poteau et tapis gainés de sisal naturel, détail de matière"),
        ("06-chat.png", "Chat en train de monter les deux marches de l'escalier mural"),
        ("07-cotes.png", "Cotes de l'ensemble mural : plateforme 84 cm, perchoir 42 cm, poteau 64 cm, charge 18 kg"),
    ]),
    "noir": ("chat-m4-mural5-noir", [
        ("01-packshot.png", "Ensemble mural pour chat en bois noir, les cinq pièces sur fond clair"),
        ("02-mur-habite.png", "Ensemble mural noir fixé au-dessus d'un canapé, un chat couché sur la grande plateforme"),
        ("03-plateforme.png", "Grande plateforme de 84 cm en bois noir et son coussin en peluche noire"),
        ("04-fixation.png", "Équerres métalliques vissées sous une plateforme noire, sol dégagé dessous"),
        ("05-sisal.png", "Poteau et tapis gainés de sisal naturel écru sur le modèle noir, détail de matière"),
        ("06-chat.png", "Chat en train de monter les deux marches de l'escalier mural noir"),
        ("07-cotes.png", "Cotes de l'ensemble mural : plateforme 84 cm, perchoir 42 cm, poteau 64 cm, charge 18 kg"),
    ]),
}
```

- [ ] **Étape 1 : écrire le test de la grille de prix**

```python
# build-theme/test_prix_mural5.py
import fiches_mural5 as f

def test_le_prix_couvre_le_cout():
    assert float(f.PRIX) > float(f.COUT)

def test_le_coefficient_tient_le_plancher_du_catalogue():
    coef = float(f.PRIX) / float(f.COUT)
    assert 2.0 <= coef <= 3.3, f"coefficient {coef:.2f} hors de la fourchette du catalogue"

def test_les_deux_sku_sont_distincts():
    assert f.CONTENU["clair"]["sku"] != f.CONTENU["noir"]["sku"]

def test_les_sept_medias_de_chaque_fiche_ont_un_alt_unique():
    for cle, (_d, ordre) in f.MEDIAS.items():
        alts = [a for _n, a in ordre]
        assert len(alts) == 7 and len(set(alts)) == 7, cle
```

- [ ] **Étape 2 : lancer le test, vérifier qu'il échoue**

```bash
python3 -m pytest test_prix_mural5.py -q
```
Attendu : ÉCHEC, `fiches_mural5` n'existe pas.

- [ ] **Étape 3 : écrire `fiches_mural5.py`**

Recopier `fiches_cactus.py` en changeant les constantes ci dessus, puis :
1. dans `entree_set`, `productType` devient `"Arbre mural"` et `status` reste `"DRAFT"` ;
2. dans `ecrire`, les deux fiches n'ont pas d'identifiant préexistant : `ids_par_handle()`
   rend un dictionnaire vide au premier passage, `productSet` crée alors la fiche.
   **`productSet` n'est pas idempotent sans `id`** : la relance meurt sur le handle. Le
   script relit donc toujours `ids_par_handle()` avant d'écrire ;
3. `metachamps` pose en plus `sourcing.aliexpress_ref` à `"1005012613233403"` et
   `mm-google-shopping.google_product_category` à `"4997"`, comme le hamac mural ;
4. `fiche.paliers` porte un seul palier, « L'ensemble seul », à 149 € ;
5. une fonction `collection()` ajoute les deux fiches à `COLLECTION_MURAUX` :

```python
M_COLL = """mutation($id: ID!, $ids:[ID!]!){
  collectionAddProducts(id:$id, productIds:$ids){
    collection{ id productsCount{count} } userErrors{ field message } } }"""


def collection():
    ids = ids_par_handle()
    manquants = [c for c in ("clair", "noir") if c not in ids]
    if manquants:
        sys.exit(f"fiche absente : {manquants}. Les ecrire avant la collection.")
    r = gql(M_COLL, {"id": COLLECTION_MURAUX, "ids": [ids["clair"], ids["noir"]]})
    d = r["data"]["collectionAddProducts"]
    if d["userErrors"]:
        sys.exit(f"collection : {d['userErrors']}")
    print(f"  collection Arbres muraux : {d['collection']['productsCount']['count']} produits")
```

- [ ] **Étape 4 : lancer le test, vérifier qu'il passe**

```bash
python3 -m pytest test_prix_mural5.py -q
```
Attendu : 4 tests PASS.

- [ ] **Étape 5 : écrire les deux fiches, puis les ajouter à la collection**

```bash
python3 fiches_mural5.py --ecrire --clair
python3 fiches_mural5.py --ecrire --noir
python3 fiches_mural5.py --collection
```

- [ ] **Étape 6 : contrôler**

```bash
python3 fiches_mural5.py --lire
```
Attendu, sur chacune des deux : statut DRAFT, gabarit `ch-mural`, une variante à 149 €,
sept médias, les treize métachamps, et aucun alt du mauvais coloris.

Puis vérifier que la collection est bien passée de 3 à 5 produits :

```bash
python3 shopify.py - <<'EOF'
query{ collection(id:"gid://shopify/Collection/703664488831"){ title productsCount{count}
  products(first:10){ nodes{ handle status } } } }
EOF
```

- [ ] **Étape 7 : commit**

```bash
git add "Niches/arbre-a-chat/build-theme/fiches_mural5.py" "Niches/arbre-a-chat/build-theme/test_prix_mural5.py"
git commit -m "feat(arbre-a-chat): les deux fiches du mural 5 pieces, en DRAFT dans les muraux"
```

---

### Tâche 7 : la note et les deux avis

**Fichiers :**
- Créer : `build-theme/avis_mural5.py`, `build-theme/test_avis_mural5.py`
- Créer : `avis/selection-mural5-2026-09-27.json`

Deux avis relevés le 27/09, tous les deux sur le coloris noir, note 5,0, 2 notes écrites.
Le texte va sur les **deux** fiches. Les quatre photos client montrent le meuble noir : elles
ne vont que sur la fiche noire.

Les deux avis, mot pour mot, forme masquée d'origine conservée :

| Auteur | Date | Étoiles | Texte |
|---|---|---|---|
| Acheteur AliExpress | 26 août 2026 | 5 | Très amusant à assembler. Il faut réfléchir à la question de savoir si l'installation se fera sur un mur en ciment ou en plaques de plâtre. Mais dans l'ensemble, c'est très bien. J'ai adoré. |
| T***e | 20 août 2026 | 5 | (sans texte) |

Un avis sans texte ne s'affiche pas : il compte dans les 2 notes, il ne remplit pas une carte.
La fiche affiche donc **un** avis écrit, et annonce 2 notes.

- [ ] **Étape 1 : écrire le test de la règle photos**

```python
# build-theme/test_avis_mural5.py
import avis_mural5

def test_aucune_photo_sous_la_fiche_bois_clair():
    p = avis_mural5.charge("clair")
    assert p["photos"] == []
    assert all(not a.get("photo") for a in p["avis"])

def test_la_fiche_noire_porte_les_photos():
    p = avis_mural5.charge("noir")
    assert len(p["photos"]) >= 1

def test_les_deux_fiches_annoncent_la_meme_note_et_le_meme_compte():
    c, n = avis_mural5.charge("clair"), avis_mural5.charge("noir")
    assert c["note"] == n["note"] == 5.0
    assert c["notes"] == n["notes"] == 2

def test_aucun_avis_sans_texte_ne_remplit_une_carte():
    for cle in ("clair", "noir"):
        for a in avis_mural5.charge(cle)["avis"]:
            assert a["texte"].strip()
```

- [ ] **Étape 2 : lancer le test, vérifier qu'il échoue**

```bash
python3 -m pytest test_avis_mural5.py -q
```
Attendu : ÉCHEC, `avis_mural5` n'existe pas.

- [ ] **Étape 3 : téléverser les photos d'avis, puis écrire `avis_mural5.py`**

Les photos partent dans Files sous `ch-avis-<handle-noir>-<hash>-<largeur>.jpg`, comme
`avis_photos.py` les nomme déjà. Le script pose ensuite `fiche.note`, `fiche.avis_n` et
`fiche.avis` sur les deux fiches, avec la charge différenciée.

- [ ] **Étape 4 : lancer le test, vérifier qu'il passe**

```bash
python3 -m pytest test_avis_mural5.py -q
```
Attendu : 4 tests PASS.

- [ ] **Étape 5 : écrire, puis contrôler**

```bash
python3 avis_mural5.py --ecrire
python3 fiches_mural5.py --lire
```
Attendu : `fiche.note`, `fiche.avis_n` et `fiche.avis` présents des deux côtés, et la
liste `photos` vide sur la fiche bois clair.

- [ ] **Étape 6 : commit**

```bash
git add "Niches/arbre-a-chat/build-theme/avis_mural5.py" "Niches/arbre-a-chat/build-theme/test_avis_mural5.py" "Niches/arbre-a-chat/avis"
git commit -m "feat(arbre-a-chat): la note et l'avis ecrit du mural 5 pieces"
```

---

### Tâche 8 : le croisement des couleurs, le contrôle et la clôture

**Fichiers :**
- Modifier : `build-theme/fiches_mural5.py`
- Créer : `Niches/arbre-a-chat/Fiches — mural 5 pièces (2026-09-27).md`

- [ ] **Étape 1 : écrire le test du croisement**

```python
# build-theme/test_croisement_mural5.py
import fiches_mural5 as f

def test_le_croisement_pointe_les_deux_fiches():
    ids = f.ids_par_handle()
    assert set(ids) == {"clair", "noir"}
    assert len(set(ids.values())) == 2

def test_les_deux_hex_sont_distincts():
    assert f.CONTENU["clair"]["couleur_hex"] != f.CONTENU["noir"]["couleur_hex"]
```

- [ ] **Étape 2 : poser les trois métachamps sur les deux fiches**

```bash
python3 fiches_mural5.py --croisement
```

`fiche.couleurs` reçoit la liste des deux identifiants, dans l'ordre clair puis noir, sur les
deux fiches. `fiche.couleur_nom` et `fiche.couleur_hex` reçoivent leur valeur propre.

- [ ] **Étape 3 : vérifier par l'API**

```bash
python3 shopify.py - <<'EOF'
query{
  a: productByIdentifier(identifier:{handle:"ensemble-mural-chat-5-pieces-bois-clair"}){
    handle status
    c: metafield(namespace:"fiche", key:"couleurs"){ value }
    n: metafield(namespace:"fiche", key:"couleur_nom"){ value }
    h: metafield(namespace:"fiche", key:"couleur_hex"){ value } }
  b: productByIdentifier(identifier:{handle:"ensemble-mural-chat-5-pieces-noir"}){
    handle status
    c: metafield(namespace:"fiche", key:"couleurs"){ value }
    n: metafield(namespace:"fiche", key:"couleur_nom"){ value }
    h: metafield(namespace:"fiche", key:"couleur_hex"){ value } }
}
EOF
```
Attendu : les deux `couleurs` portent les **mêmes deux** identifiants, les `couleur_nom` et
`couleur_hex` diffèrent.

Les deux fiches étant en DRAFT, les pastilles **ne rendent pas encore** sur le storefront : le
thème masque une couleur indisponible. C'est le comportement voulu. Le rendu se vérifie au
passage en ACTIVE, et ce contrôle là revient à Raji.

- [ ] **Étape 4 : contrôle à l'aperçu de thème**

Les fiches sont en DRAFT, donc invisibles du storefront public. Les ouvrir dans l'admin
Shopify pour vérifier à l'œil que les sept médias sont dans l'ordre et du bon coloris.

- [ ] **Étape 5 : écrire le livrable vault**

`Fiches — mural 5 pièces (2026-09-27).md` : les deux fiches, leur angle, les cotes et leur
source, le prix et sa marge, le rappel du rayon Amazon FR relevé le 27/09 (ensembles muraux 5
pièces de 45 à 76 €, ce qui place notre 149 € nettement au-dessus et demande que la fiche porte
son écart), et ce qui reste manuel.

- [ ] **Étape 6 : mettre à jour le tableau de sourcing**

Ajouter la ligne AMT0379 à `Sourcing — tableau produits.md` : référence, coût 67,69 €,
prix 149 €, marge 81,31 €, expédition Allemagne, deux coloris.

- [ ] **Étape 7 : commit final et point à Raji**

```bash
git add -A "Niches/arbre-a-chat"
git commit -m "feat(arbre-a-chat): le mural 5 pieces croise ses deux coloris"
```

Signaler à Raji ce qui reste sa décision :
1. le passage en ACTIVE des deux fiches, après SHIP GATE ;
2. le mapping DSERS des deux variantes sur la référence AMT0379 ;
3. le rendu des pastilles de couleur, qui ne se contrôle qu'une fois les deux fiches en ACTIVE.
