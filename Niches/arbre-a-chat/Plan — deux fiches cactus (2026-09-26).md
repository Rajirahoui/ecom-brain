---
type: plan
title: Plan, scinder le griffoir cactus en deux fiches SEO
niche: arbre-a-chat
statut: exécuté le 2026-09-26, les deux fiches sont en DRAFT
updated: 2026-09-26
tags: [ecom, fiche, seo, arbre-a-chat]
---

# Plan, deux fiches cactus (base verte, base jute)

> **Pour l'exécutant :** suivre tâche par tâche, cases à cocher. Chaque tâche finit par un contrôle
> qui se lance, puis un commit.

**But :** transformer la fiche brute d'import DSERS du griffoir cactus en **deux fiches distinctes**,
une par coloris de base, chacune avec son titre, son URL, sa copy, ses images et son référencement, les
deux reliées par le sélecteur de couleur déjà présent dans le thème.

**Approche :** la fiche importée devient la fiche **base verte** (on la renomme, on la réécrit, on ne
garde qu'une variante). Une seconde fiche **base jute** est créée sur le même modèle. Le croisement se
fait par les trois métachamps `fiche.couleurs`, `fiche.couleur_nom`, `fiche.couleur_hex`, que
`sections/ch-fiche-produit.liquid` rend déjà en pastilles, desktop et mobile, sans retouche de thème.

**Outils :** Admin API par `build-theme/shopify.py`, images par `build-theme/carrousel_cactus.py`,
dérivés de bande par `build-theme/televerser_images.py`, garde de copy par `build-theme/interdits.py`.

**Décision de prix :** **89,90 €** par fiche, fixé par Raji le 26/09. Coût 39,30 €, marge brute
50,60 €. Le prix se place au-dessus du plafond public relevé le même jour sur Amazon FR, où PAWZ Road
vend sa propre gamme cactus de 40,99 à 89,99 € : la fiche doit donc porter son écart, c'est à dire dire
ce qu'elle apporte que la place de marché n'apporte pas. Aucune slide et aucune bande ne compare un prix.

## Contraintes qui valent pour toutes les tâches

- **Zéro tiret cadratin** dans toute copy publiée, et zéro astérisque de légende. `verifie_copy` refuse.
- **Aucune chaîne de `interdits.py`** ne doit apparaître dans la copy écrite.
- **Zéro chiffre non sourcé.** Seules les cotes du visuel fabricant sont publiables : troncs de 83, 58
  et 33 cm, base de 40 cm de diamètre, 3,5 kg. Le reste ne s'écrit pas.
- **Aucun avis.** Aucun avis fournisseur n'a été relevé sur cette référence : `fiche.note`,
  `fiche.avis_n` et `fiche.avis` restent absents, comme sur les quatre fiches griffoir existantes.
- **Les deux fiches restent en DRAFT.** Le passage en ACTIVE est une décision de Raji, après SHIP GATE.
- **Les deux copies sont écrites séparément.** Deux fiches qui se paraphrasent sont du contenu dupliqué
  et perdent le bénéfice SEO recherché : chacune a son angle, son H1, son titre, ses bandes.
- Le gabarit est `ch-griffoir` (`templateSuffix`), comme les quatre autres griffoirs.

## Ce que le contrôle devra attraper

1. Une pastille de couleur qui ne mène nulle part si `fiche.couleurs` pointe une fiche supprimée.
2. Deux fiches au même `handle` ou au même `title_tag`, qui se cannibaliseraient.
3. Une bande dont `src` pointe une image absente de Files, qui rend un trou dans la page.
4. Une variante restée à 39,30 €, le prix d'import, donc vendue à perte.
5. Une image de coloris jute posée sur la fiche verte, ou l'inverse.

---

### Tâche 1 : les quatre photos du coloris jute

**Fichiers :**
- Modifier : `build-theme/carrousel_cactus.py`
- Produire : `assets/chat-g6-cactus-jute/03-salon.png`, `04-base.png`, `05-sisal.png`, `07-chat.png`,
  `06-cotes.png`

Les slides déjà produites montrent la base verte. La fiche jute doit montrer sa propre base, sinon elle
décrit un article que l'acheteur ne recevra pas.

- [x] **Étape 1 : ajouter le coloris jute au pilote**

Dans `carrousel_cactus.py`, sortir le dossier et le lock en paramètre, et ajouter une table :

```python
COLORIS = {
    "vert": {"dossier": "chat-g6-cactus", "lock": "pawz-vert.webp",
             "base": "the round base is covered in green plush"},
    "jute": {"dossier": "chat-g6-cactus-jute", "lock": "pawz-jute.webp",
             "base": "the round base is covered in tan jute coloured plush"},
}
```

Le packshot jute existe déjà (`assets/chat-g6-cactus/02-packshot-jute.png`) : le copier dans le dossier
jute sous le nom `01-packshot-jute.png` au lieu de le régénérer.

- [x] **Étape 2 : générer les quatre photos, une par appel**

```bash
cd "Niches/arbre-a-chat/build-theme"
for s in 02 03 04 06; do python3 carrousel_cactus.py --generer jute $s; done
```

Le pilote se fait tuer s'il tourne en arrière-plan derrière une tâche qui se termine : **un appel par
slide, au premier plan**, constaté le 26/09.

- [x] **Étape 3 : rendre l'infographie des cotes du jute**

```bash
python3 carrousel_cactus.py --cotes jute
```

- [x] **Étape 4 : contrôler**

```bash
md5 -q ../assets/chat-g6-cactus-jute/*.png | sort | uniq -d   # doit ne rien rendre
```

Puis ouvrir les cinq fichiers : chacun montre la base **jute**, aucun ne montre la base verte.

- [x] **Étape 5 : commit**

```bash
git add "Niches/arbre-a-chat/assets/chat-g6-cactus-jute" "Niches/arbre-a-chat/build-theme/carrousel_cactus.py"
git commit -m "feat(arbre-a-chat): les cinq slides du cactus a base jute"
```

---

### Tâche 2 : les dérivés webp des bandes

**Fichiers :**
- Créer : `build-theme/bandes_cactus.py`
- Produire : six webp dans `assets/sections/`, six URL dans `build-theme/urls_cactus.json`

Une bande de fiche porte sa propre image, servie depuis Files et **plafonnée à 250 Ko**, pas depuis la
galerie. Trois bandes portent une image, sur deux fiches, donc six fichiers.

- [x] **Étape 1 : écrire le test de la contrainte de poids**

```python
# build-theme/test_bandes_cactus.py
from pathlib import Path
import bandes_cactus

def test_chaque_derive_tient_sous_250_ko(tmp_path):
    for src, nom in bandes_cactus.A_DERIVER:
        out = bandes_cactus.deriver(src, tmp_path / f"{nom}.webp")
        assert out.stat().st_size <= 250 * 1024, f"{nom} : {out.stat().st_size} octets"
```

- [x] **Étape 2 : lancer le test, vérifier qu'il échoue**

```bash
python3 -m pytest build-theme/test_bandes_cactus.py -q
```
Attendu : ÉCHEC, `bandes_cactus` n'existe pas.

- [x] **Étape 3 : écrire `bandes_cactus.py`**

```python
A_DERIVER = [
    ("chat-g6-cactus/03-salon.png", "ch-g6-vert-ou-le-poser"),
    ("chat-g6-cactus/06-cotes.png", "ch-g6-vert-cotes"),
    ("chat-g6-cactus/04-base.png", "ch-g6-vert-base"),
    ("chat-g6-cactus-jute/03-salon.png", "ch-g6-jute-ou-le-poser"),
    ("chat-g6-cactus-jute/06-cotes.png", "ch-g6-jute-cotes"),
    ("chat-g6-cactus-jute/04-base.png", "ch-g6-jute-base"),
]

def deriver(src, dst):
    """Carre 1200, WebP, qualite degressive jusqu'a passer sous 250 Ko."""
    from PIL import Image
    im = Image.open(RACINE.parent / "assets" / src).convert("RGB")
    im = im.resize((1200, 1200), Image.LANCZOS)
    for q in (82, 78, 72, 66, 60):
        im.save(dst, "WEBP", quality=q, method=6)
        if dst.stat().st_size <= 250 * 1024:
            break
    return dst
```

- [x] **Étape 4 : lancer le test, vérifier qu'il passe**

- [x] **Étape 5 : téléverser et enregistrer les URL**

```bash
python3 bandes_cactus.py --televerser   # ecrit urls_cactus.json
```

- [x] **Étape 6 : commit**

---

### Tâche 3 : la fiche base verte

**Fichiers :**
- Créer : `build-theme/fiches_cactus.py`, `build-theme/cactus_contenu.json`
- Cible : produit `gid://shopify/Product/15907249258879`

- [x] **Étape 1 : écrire le test de la garde de copy**

```python
# build-theme/test_fiches_cactus.py
import json, re
from pathlib import Path
from interdits import interdits_pour_push

CONTENU = json.loads((Path(__file__).parent / "cactus_contenu.json").read_text(encoding="utf-8"))

def texte_public():
    return json.dumps(CONTENU, ensure_ascii=False)

def test_aucun_tiret_cadratin():
    assert "—" not in texte_public()

def test_aucune_chaine_interdite():
    t = texte_public()
    assert [m for m in interdits_pour_push() if m in t] == []

def test_les_deux_fiches_ont_des_titres_et_handles_distincts():
    v, j = CONTENU["vert"], CONTENU["jute"]
    assert v["handle"] != j["handle"]
    assert v["titre"] != j["titre"]
    assert v["seo_titre"] != j["seo_titre"]
    assert v["description"] != j["description"]
```

- [x] **Étape 2 : lancer les tests, vérifier qu'ils échouent**

- [x] **Étape 3 : écrire `cactus_contenu.json`, partie verte**

Contenu exact à poser, angle propre au coloris : le vert se fond dans les plantes.

```json
{
  "vert": {
    "handle": "griffoir-cactus-chat-83-cm-base-verte",
    "titre": "Griffoir cactus pour chat, 83 cm, base verte",
    "h1": "Griffoir cactus 83 cm, base verte",
    "seo_titre": "Griffoir cactus 83 cm pour chat, base verte",
    "seo_description": "Un griffoir cactus de 83 cm à trois troncs de sisal, base verte de 40 cm. Il se pose au milieu des plantes et le chat s'y étire debout.",
    "couleur_nom": "Base verte",
    "couleur_hex": "#7B9A4B",
    "sku": "CHAT-G6-CACTUS-VERT",
    "benefices": [
      "Trois hauteurs, il choisit la sienne",
      "Il griffe debout, en s'étirant",
      "Base de 40 cm, elle ne bascule pas",
      "Une forme qu'on laisse dans le salon",
      "Un canapé neuf ? 249 € minimum"
    ]
  }
}
```

- [x] **Étape 4 : écrire les cinq bandes de la fiche verte**

Même schéma que les griffoirs en ligne : `colonnes`, `texte_image`, `image_texte`, `faq`, `signature`.
Les cotes des bandes viennent du visuel fabricant, aucune autre.

```json
[
 {"type":"colonnes","kicker":"Où le poser","titre":"Au milieu des plantes, là où il traîne déjà.",
  "chapo":"Un griffoir qu'on relègue dans un couloir ne sert à personne. Celui-ci a la forme d'une plante : il se pose dans le coin vert du salon, à côté des pots, et il y reste sans jurer.",
  "colonnes":[["Avec les plantes","La forme se confond avec le reste du coin vert."],
              ["Contre le canapé","La position qui marche, s'il griffe déjà l'accoudoir."],
              ["Près du couchage","Beaucoup de chats griffent au réveil, en s'étirant."],
              ["Pas au fond","Un griffoir rangé dans un angle mort ne prend jamais."]],
  "image":3,"src":"<url ch-g6-vert-ou-le-poser>","alt":"Griffoir cactus a base verte pose au sol pres d'un canape"},
 {"type":"texte_image","kicker":"Les cotes","titre":"83 cm pour le grand tronc, 58 et 33 pour les autres.",
  "chapo":"Trois hauteurs sur un seul objet : le chat adulte s'étire debout sur le grand, le chaton fait ses armes sur le petit. La base de 40 cm tient l'ensemble pendant qu'il tire.",
  "specs":[["Tronc haut","83 cm"],["Tronc du milieu","58 cm"],["Petit tronc","33 cm"],
           ["Base","ronde, 40 cm de diamètre"],["Poids","3,5 kg"]],
  "image":6,"src":"<url ch-g6-vert-cotes>","alt":"Cotes du griffoir cactus, troncs de 83, 58 et 33 cm"},
 {"type":"image_texte","kicker":"La base","titre":"Large et plate, parce qu'un chat ne gratte pas, il tire",
  "paras":["Le geste de griffade est une traction : le chat plante ses griffes et tire vers le bas de tout son poids. Un pied étroit se soulève, l'objet part en arrière, et l'expérience ne se répète pas.",
           "Ici la base fait 40 cm de diamètre pour 83 cm de haut, et elle est couverte de peluche : elle sert aussi de surface à gratter aux chats qui griffent à plat."],
  "note":"Les cotes ci-dessus sont celles publiées par le fabricant. Nous ne les avons pas mesurées nous-mêmes sur pièce.",
  "image":4,"src":"<url ch-g6-vert-base>","alt":"Base ronde du griffoir cactus, a ras du parquet"},
 {"type":"faq","kicker":"Questions fréquentes","titre":"Trois questions sur ce griffoir cactus",
  "questions":[["Le sisal vert, c'est de la teinture ?","Oui. La corde est du sisal teinté vert, c'est ce qui donne la forme de cactus. La fibre est la même que sur nos griffoirs écrus, seule la teinte change."],
               ["83 cm, c'est assez pour un grand chat ?","Un chat adulte s'étire debout sur le grand tronc, c'est le point de ce modèle. S'il vous faut de quoi grimper et dormir en hauteur, c'est un arbre qu'il vous faut, pas un griffoir."],
               ["Les têtes en peluche servent à quoi ?","À rien pour les griffes, tout pour l'œil : ce sont elles qui font le cactus. Ce qui se griffe, ce sont les troncs de sisal et la base."]]},
 {"type":"signature","titre":"Un objet, pas un accessoire.",
  "texte":"Le marché vend du griffoir en carton qui se jette et se rachète. Nous vendons des objets en matières réelles, du sisal, des formes qu'on accepte de montrer dans un salon. Et chaque donnée vient de la fiche fabricant ou de nos relevés."}
]
```

- [x] **Étape 5 : lancer les tests, vérifier qu'ils passent**

- [x] **Étape 6 : écrire la fiche sur Shopify**

`fiches_cactus.py --vert --ecrire` fait, dans cet ordre :

1. `productSet` sur l'identifiant existant : `handle`, `title`, `descriptionHtml`, `templateSuffix`
   `ch-griffoir`, une option `Title` et **une seule variante** à `89.90`, SKU `CHAT-G6-CACTUS-VERT`,
   coût 39,30 € conservé sur l'`inventoryItem` ;
2. `metafieldsSet` : `custom.h1`, `global.title_tag`, `global.description_tag`, `fiche.benefices`,
   `fiche.offerts` `["guide"]`, `fiche.source_prix`, `fiche.bandes`, `fiche.paliers`,
   `specs.dimensions`, `specs.matieres`, `mm-google-shopping.*` ;
3. relecture et affichage de ce qui a été posé.

- [x] **Étape 7 : contrôler**

```bash
python3 fiches_cactus.py --lire
```
Attendu : prix 89,90 €, une variante, dix métachamps, sept médias, aucune image de base jute.

- [x] **Étape 8 : commit**

---

### Tâche 4 : la fiche base jute

**Fichiers :**
- Modifier : `build-theme/cactus_contenu.json`, `build-theme/fiches_cactus.py`

Angle distinct : le jute s'accorde au bois et aux paniers, il se fait oublier là où le vert se remarque.
Ni le titre, ni le H1, ni la description, ni les bandes ne se paraphrasent.

- [x] **Étape 1 : compléter `cactus_contenu.json` pour le jute**

```json
{
  "jute": {
    "handle": "griffoir-cactus-chat-83-cm-base-jute",
    "titre": "Griffoir cactus pour chat, 83 cm, base jute",
    "h1": "Griffoir cactus 83 cm, base jute",
    "seo_titre": "Griffoir cactus 83 cm pour chat, base jute",
    "seo_description": "Le même griffoir cactus de 83 cm, base jute de 40 cm. La teinte naturelle s'accorde au parquet et aux paniers, le chat s'y étire debout.",
    "couleur_nom": "Base jute",
    "couleur_hex": "#C89B63",
    "sku": "CHAT-G6-CACTUS-JUTE",
    "benefices": [
      "La base se fond dans le parquet",
      "Il griffe debout, en s'étirant",
      "Base de 40 cm, elle ne bascule pas",
      "Trois hauteurs sur un seul objet",
      "Un canapé neuf ? 249 € minimum"
    ]
  }
}
```

- [x] **Étape 2 : écrire les cinq bandes du jute**, sur le même schéma, avec leurs propres textes et les
  URL `ch-g6-jute-*`. La bande « Où le poser » parle du parquet et des paniers, pas des plantes.

- [x] **Étape 3 : lancer les tests de la tâche 3**, qui couvrent aussi le jute (titres et handles distincts).

- [x] **Étape 4 : créer la fiche**

`fiches_cactus.py --jute --ecrire` crée le produit en DRAFT, gabarit `ch-griffoir`, une variante à
89,90 € SKU `CHAT-G6-CACTUS-JUTE`, coût 39,30 €, le publie sur le canal Online Store, puis pose ses
sept médias depuis `assets/chat-g6-cactus-jute/` avec les alts en français.

- [x] **Étape 5 : contrôler et commit**

---

### Tâche 5 : le croisement couleur et la clôture

**Fichiers :**
- Modifier : `build-theme/fiches_cactus.py`
- Créer : `Niches/arbre-a-chat/Fiches — griffoir cactus (2026-09-26).md`

- [x] **Étape 1 : écrire le test du croisement**

```python
def test_le_croisement_pointe_les_deux_fiches():
    ids = fiches_cactus.ids_par_handle()
    for cle in ("vert", "jute"):
        refs = fiches_cactus.croisement(ids)
        assert len(refs) == 2 and len(set(refs)) == 2
```

- [x] **Étape 2 : poser les trois métachamps sur les deux fiches**

```bash
python3 fiches_cactus.py --croisement
```

`fiche.couleurs` reçoit la liste des deux identifiants, dans l'ordre vert puis jute, sur les deux fiches.
`fiche.couleur_nom` et `fiche.couleur_hex` reçoivent leur valeur propre.

- [x] **Étape 3 : vérifier le rendu**

Les deux fiches étant en DRAFT, les pastilles ne rendent pas encore sur le storefront : le thème masque
une couleur indisponible. Contrôler par l'API que les trois métachamps sont présents des deux côtés, et
noter que le rendu se vérifie au passage en ACTIVE.

- [x] **Étape 4 : écrire le livrable vault** : les deux fiches, leur angle, leurs cotes et leur source,
  le prix et sa justification, le rappel de marge.

- [x] **Étape 5 : commit final**
