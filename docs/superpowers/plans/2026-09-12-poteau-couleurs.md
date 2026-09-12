# Déclinaison couleur du poteau de rechange, plan d'implémentation

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** décliner la fiche `poteau-sisal-de-rechange` en trois fiches couleur supplémentaires (vert, brun, jute) sur le store Chateliers, avec copy différenciée, visuels refaits et sélecteur de pastilles reliant les quatre fiches.

**Architecture:** aucune section de thème n'est dupliquée. Le socle `ch-fiche-produit.liquid` habille déjà toutes les fiches à partir de l'objet `product` et des métachamps `fiche.*` ; une couleur est donc un produit Shopify de plus, plus ses métachamps. La seule modification de thème est un bloc de pastilles, lui aussi piloté par métachamp, donc valable pour toute couleur ajoutée plus tard sans nouvelle retouche.

**Tech Stack:** Shopify Admin GraphQL 2025-07 (`productSet`, `metafieldsSet`, `productReorderMedia`, `themeFilesUpsert`), Python 3 stdlib plus Pillow, Liquid, Chrome DevTools Protocol pour la génération d'images.

**Spec:** ce plan. Le design a été présenté et validé en session le 2026-09-12 ; sa substance est reprise dans « Design retenu » ci-dessous, il n'y a pas de fichier de spec séparé (chemin borné).

---

## Design retenu

Quatre fiches au total, une par matière de gaine réellement vendue par le fournisseur `1005006319086043` :

| Couleur | Valeur fournisseur | Statut | Handle |
|---|---|---|---|
| Écru | `Sisal column` | existe, ACTIVE | `poteau-sisal-de-rechange` |
| Vert | `Green sisal column` | à créer, DRAFT | `poteau-sisal-de-rechange-vert` |
| Brun | `Brown sisal column` | à créer, DRAFT | `poteau-sisal-de-rechange-brun` |
| Jute | `Jute column` | à créer, DRAFT | `poteau-jute-de-rechange` |

Le fournisseur expose huit pastilles, qui sont quatre matières fois deux fixations (`column` posé, `Hang` suspendu). La fixation n'est pas une couleur : elle ne donne pas de page.

## Global Constraints

Ces règles s'appliquent à **toutes** les tâches. Un manquement invalide la tâche, même si le test passe.

- **Zéro tiret cadratin** dans tout ce qui est écrit : copy, métachamps, commentaires, messages de commit, notes de vault. Séparer avec deux points, virgule ou parenthèses.
- **Zéro astérisque** dans la copy publique. La légende n'existe plus depuis le 2026-08-31.
- **Blocs bannis à vie** dans toute description produit : « Ce qu'il a » et « Ce que nous ne savons pas encore ». `build_fiches_categories.py:74` porte déjà le garde-fou, le reprendre.
- **Aucun chiffre inventé.** Les seules cotes publiables sont celles du fabricant déjà en ligne sur la fiche écrue : diamètre 6,5 cm, insert fileté M8 à chaque extrémité, vis M8 de 3,5 cm, tige double filetage de 7 cm. La longueur n'est annoncée nulle part et ne le devient pas ici.
- **Le jute n'est pas du sisal.** Le fournisseur range « jute » parmi les couleurs, c'est une autre fibre, visiblement plus grosse et plus torsadée sur ses propres photos. La fiche jute dit jute dans son titre, sa description, `specs.matieres` et ses bandes. Écrire « sisal jute » est une description fausse, donc un manquement au gate HALAL.
- **Zéro personne dans le cadre** des visuels générés, ni homme ni femme. Les slides ne montrent que le produit et le chat.
- **Prix identiques sur les quatre couleurs** : 14,90 à l'unité, 27,90 le lot de 2, 49,90 le lot de 4. Le coût source est le même (5,39 euros).
- **Les trois nouveaux produits restent en DRAFT.** Aucune bascule ACTIVE dans ce plan.
- **Une seule boutique** : `vzfbgt-k0.myshopify.com`. Vérifier `{ shop { myshopifyDomain } }` avant la première écriture.
- **Thème MAIN au 2026-09-12** : `gid://shopify/OnlineStoreTheme/199887847807` (« Chantiers fiche 2026-09-12 »). Aucun push direct dessus avant la Task 9.

### Identifiants figés

```
Produit écru        gid://shopify/Product/15867957969279
Collection pièces   gid://shopify/Collection/703664521599
Publication Online  gid://shopify/Publication/350565990783
Thème MAIN          gid://shopify/OnlineStoreTheme/199887847807
Réf fournisseur     1005006319086043
```

### Avertissement de dérive, à lire avant tout push de thème

`sections/ch-fiche-socle.liquid` **diverge déjà du live** : le thème MAIN porte `width="2400" height="880"` là où la copie locale porte `width="1600" height="587"`. Une autre session a poussé ce correctif sans le rapatrier. Ce plan ne touche pas à ce fichier, mais tout push de dossier l'écraserait. Task 9 ne pousse que `sections/ch-fiche-produit.liquid`, fichier par fichier, jamais `sections/` en entier.

## File Structure

**À créer :**
- `Niches/arbre-a-chat/build-theme/couleurs_contenu.json` : toute la copy par couleur, seule source de vérité du texte.
- `Niches/arbre-a-chat/build-theme/couleurs_poteau.py` : dérivations pures plus écritures Shopify (produits, métachamps, médias).
- `Niches/arbre-a-chat/build-theme/test_couleurs_poteau.py` : tests des dérivations et des règles de copy, sans réseau.
- `_Scripts/chatgpt_img2img.py` : pilote CDP de ChatGPT pour la génération img2img.

**À modifier :**
- `Niches/arbre-a-chat/build-theme/sections/ch-fiche-produit.liquid` : bloc pastilles, desktop et mobile.
- `Niches/arbre-a-chat/build-theme/check_fiches.py:28` : contrat d'ordre de la buybox.
- `Niches/arbre-a-chat/build-theme/images_sections.py:80` : entrées de bandes par couleur.
- `Niches/arbre-a-chat/Sourcing — tableau produits.md` et `Niches/arbre-a-chat/Build — reste manuel.md` : consignation.

**Déjà en place, ne pas recréer :**
- `Niches/arbre-a-chat/refs/chat-p1-poteau/couleurs/{ecru,vert,brun,jute}.jpg` : packshots fournisseur 800 x 800, téléchargés et rangés.
- `Niches/arbre-a-chat/build-theme/shopify.py` : helper `gql(query, variables)`.
- `televerser_images.py` : `televerser(chemin, alt)` rend `(url_cdn, file_id)`, idempotent par nom de fichier.
- `traiter_images.py` : recadrage au gabarit et conversion WebP sous 250 Ko.

## Décompte des visuels

Cinq générations par couleur, quinze au total. Le design annonçait quatre par couleur ; la cinquième est l'image de bande « Ce que vous recevez », qui montre la corde à plat et trahirait la couleur si elle restait écrue.

| Rang | Fichier | Sort | Raison |
|---|---|---|---|
| 0 | `01-packshot.png` | refait | l'objet vendu |
| 1 | `06-chat.png` | refait | la corde remplit le cadre |
| 2 | `02-cinq-minutes.png` | repris | montage, geste identique |
| 3 | `sources/02a-use.png` | repris | corde mangée, hors sujet couleur |
| 4 | `sources/02b-neuf.png` | refait | la corde neuve est le sujet |
| 5 | `03-insert.png` | repris | macro métal |
| 6 | `04-sisal.png` | refait | macro matière |
| 7 | `05-cotes.png` | **composé** | infographie : ChatGPT refuse, on remplace l'encart photo |
| bande | `ch-p1-contenu-<couleur>.webp` | refait | corde à plat |

L'ordre des médias est contractuel : `fiche.bandes` pointe ses images par indice (`image: 2`, `image: 5`, `image: 6`). Task 7 le rétablit explicitement.

---

### Task 1: Données de couleur et dérivations pures

**Files:**
- Create: `Niches/arbre-a-chat/build-theme/couleurs_contenu.json`
- Create: `Niches/arbre-a-chat/build-theme/couleurs_poteau.py`
- Test: `Niches/arbre-a-chat/build-theme/test_couleurs_poteau.py`

**Interfaces:**
- Consumes: rien.
- Produces: `COULEURS` (dict), `handle_de(cle) -> str`, `sku_de(cle, lot) -> str`, `titre_de(cle) -> str`, `verifie_copy(texte, ou) -> str`. Tasks 4 à 8 les importent.

- [ ] **Step 1: Write the failing test**

```python
# test_couleurs_poteau.py
import json
from pathlib import Path
import couleurs_poteau as cp

def test_handles():
    assert cp.handle_de("vert") == "poteau-sisal-de-rechange-vert"
    assert cp.handle_de("brun") == "poteau-sisal-de-rechange-brun"
    assert cp.handle_de("jute") == "poteau-jute-de-rechange"
    assert cp.handle_de("ecru") == "poteau-sisal-de-rechange"

def test_skus():
    assert cp.sku_de("vert", 1) == "CHAT-P1-POTEAU-VERT"
    assert cp.sku_de("vert", 2) == "CHAT-P1-POTEAU-VERT-X2"
    assert cp.sku_de("jute", 4) == "CHAT-P1-POTEAU-JUTE-X4"

def test_le_jute_ne_se_vend_jamais_pour_du_sisal():
    """Le jute PEUT se comparer au sisal, il ne peut jamais se presenter comme du sisal."""
    c = json.loads(Path("couleurs_contenu.json").read_text(encoding="utf-8"))["jute"]
    assert c["fibre"] == "jute"
    assert "sisal" not in c["gaine"].lower()
    assert "sisal" not in c["matieres"].split(".")[0].lower()
    for champ in ("titre", "h1", "seo_titre"):
        assert "sisal" not in c[champ].lower()

def test_les_autres_couleurs_disent_sisal():
    contenu = json.loads(Path("couleurs_contenu.json").read_text(encoding="utf-8"))
    for cle in ("vert", "brun"):
        assert contenu[cle]["fibre"] == "sisal"
        assert "sisal" in contenu[cle]["titre"].lower()

def test_copy_sans_tiret_cadratin_ni_asterisque():
    contenu = Path("couleurs_contenu.json").read_text(encoding="utf-8")
    assert "—" not in contenu
    assert "*" not in contenu

def test_copy_sans_blocs_bannis():
    contenu = Path("couleurs_contenu.json").read_text(encoding="utf-8").lower()
    assert "ce qu'il a" not in contenu
    assert "ce que nous ne savons pas encore" not in contenu

def test_verifie_copy_leve_sur_bloc_banni():
    import pytest
    with pytest.raises(SystemExit):
        cp.verifie_copy("<p>Ce qu'il a de mieux</p>", "test")

def test_trois_couleurs_a_creer():
    assert sorted(cp.A_CREER) == ["brun", "jute", "vert"]
```

- [ ] **Step 2: Run test to verify it fails**

Run: `cd "Niches/arbre-a-chat/build-theme" && python3 -m pytest test_couleurs_poteau.py -v`
Expected: FAIL avec `ModuleNotFoundError: No module named 'couleurs_poteau'`

- [ ] **Step 3: Write `couleurs_contenu.json`**

Copy complète des trois couleurs. Le bloc `ecru` ne porte que ce qui sert au sélecteur, sa fiche existe déjà.

```json
{
  "ecru": {
    "nom": "Écru",
    "hex": "#E4D9C3",
    "fibre": "sisal",
    "handle": "poteau-sisal-de-rechange"
  },
  "vert": {
    "nom": "Vert",
    "hex": "#7B9A4B",
    "fibre": "sisal",
    "valeur_fournisseur": "Green sisal column",
    "titre": "Poteau pour arbre à chat, sisal vert de rechange",
    "h1": "Poteau de rechange en sisal vert",
    "seo_titre": "Poteau sisal vert de rechange pour arbre à chat",
    "seo_description": "Le poteau de rechange en sisal vert : mêmes cotes, même insert M8, une corde qui se voit. Deux vis, cinq minutes, et l'arbre repart pour un tour.",
    "accroche": "Le <strong>sisal vert</strong> ne se cache pas. Là où la corde écrue disparaît dans le meuble, celle-ci marque la zone à griffer, et le chat la trouve tout de suite.",
    "benefices": [
      "La corde se voit, le chat la repère",
      "L'arbre reste, la pièce change",
      "À l'unité, par 2 ou par 4",
      "Un canapé neuf ? 249 € minimum"
    ],
    "matieres": "Corde de sisal teintée vert, enroulée serré sur toute la longueur. Compatibilité établie pour Le Massif uniquement.",
    "bande_titre": "Une pièce d'usure qu'on voit, et qui se remplace.",
    "bande_chapo": "Un poteau discret se fait oublier, y compris par le chat. Le sisal vert marque le point de griffade au milieu d'un arbre en bois clair, sans repeindre quoi que ce soit.",
    "gaine": "corde de sisal teintée vert"
  },
  "brun": {
    "nom": "Brun",
    "hex": "#7A6A4A",
    "fibre": "sisal",
    "valeur_fournisseur": "Brown sisal column",
    "titre": "Poteau pour arbre à chat, sisal brun de rechange",
    "h1": "Poteau de rechange en sisal brun",
    "seo_titre": "Poteau sisal brun de rechange pour arbre à chat",
    "seo_description": "Le poteau de rechange en sisal brun : mêmes cotes, même insert M8, une corde qui se fond dans un arbre foncé. Deux vis, cinq minutes.",
    "accroche": "Le <strong>sisal brun</strong> se fond dans un arbre en bois foncé. La pièce neuve ne tranche pas avec le reste du meuble, elle reprend sa place sans se remarquer.",
    "benefices": [
      "La teinte foncée ne tranche pas",
      "L'arbre reste, la pièce change",
      "À l'unité, par 2 ou par 4",
      "Un canapé neuf ? 249 € minimum"
    ],
    "matieres": "Corde de sisal teintée brun, enroulée serré sur toute la longueur. Compatibilité établie pour Le Massif uniquement.",
    "bande_titre": "Remplacer une pièce sans que ça se voie.",
    "bande_chapo": "Sur un arbre en bois foncé, une corde écrue neuve saute aux yeux à côté des poteaux patinés. Le brun règle ça sans qu'on ait à changer les autres poteaux le même jour.",
    "gaine": "corde de sisal teintée brun"
  },
  "jute": {
    "nom": "Jute",
    "hex": "#C2A878",
    "fibre": "jute",
    "valeur_fournisseur": "Jute column",
    "titre": "Poteau pour arbre à chat, jute de rechange",
    "h1": "Poteau de rechange en corde de jute",
    "seo_titre": "Poteau de rechange en jute pour arbre à chat",
    "seo_description": "Le poteau de rechange en corde de jute : un toron plus gros que le sisal, mêmes cotes, même insert M8. Deux vis, cinq minutes.",
    "accroche": "La <strong>corde de jute</strong> est une autre fibre que le sisal : le toron est plus gros, la surface plus souple sous la griffe. Mêmes cotes, même fixation.",
    "benefices": [
      "Fibre de jute, toron plus gros",
      "L'arbre reste, la pièce change",
      "À l'unité, par 2 ou par 4",
      "Un canapé neuf ? 249 € minimum"
    ],
    "matieres": "Corde de jute enroulée serré sur toute la longueur. Le jute est une fibre distincte du sisal, au toron plus gros. Compatibilité établie pour Le Massif uniquement.",
    "bande_titre": "Du jute, pas du sisal, et la différence se sent.",
    "bande_chapo": "Le fournisseur range le jute parmi ses couleurs. C'est en réalité une autre fibre : toron plus gros, surface plus souple. Nous préférons le dire plutôt que de le vendre pour du sisal teinté.",
    "gaine": "corde de jute"
  }
}
```

- [ ] **Step 4: Write `couleurs_poteau.py`, dérivations seules**

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Declinaison couleur du poteau de rechange : derivations pures et ecritures Shopify.

  python3 couleurs_poteau.py --produits    cree les 3 produits DRAFT (idempotent)
  python3 couleurs_poteau.py --metachamps  ecrit fiche.*, specs.*, seo et le croisement couleur
  python3 couleurs_poteau.py --medias      televerse et attache les visuels, dans l'ordre
  python3 couleurs_poteau.py --lire        relit l'etat des 4 fiches
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

RACINE = Path(__file__).parent
CONTENU = RACINE / "couleurs_contenu.json"

A_CREER = ["vert", "brun", "jute"]
TOUTES = ["ecru", "vert", "brun", "jute"]

PRIX = {1: "14.90", 2: "27.90", 4: "49.90"}
FORMULES = {1: "À l'unité", 2: "Lot de 2", 4: "Lot de 4"}

PRODUIT_ECRU = "gid://shopify/Product/15867957969279"
COLLECTION_PIECES = "gid://shopify/Collection/703664521599"
PUBLICATION_ONLINE = "gid://shopify/Publication/350565990783"
REF_FOURNISSEUR = "1005006319086043"
SOURCE_PRIX = ("Prix canapé relevé chez IKEA France le 1er septembre 2026 : "
               "22 canapés trois places, de 249 à 1 149 €.")

# Regle Raji du 2026-08-31, reprise de build_fiches_categories.py:74.
BLOCS_INTERDITS = ("Ce que nous ne savons pas encore", "Ce qu'il a")


def COULEURS():
    return json.loads(CONTENU.read_text(encoding="utf-8"))


def handle_de(cle):
    if cle == "ecru":
        return "poteau-sisal-de-rechange"
    if cle == "jute":
        return "poteau-jute-de-rechange"
    return f"poteau-sisal-de-rechange-{cle}"


def sku_de(cle, lot):
    base = f"CHAT-P1-POTEAU-{cle.upper()}"
    return base if lot == 1 else f"{base}-X{lot}"


def titre_de(cle):
    return COULEURS()[cle]["titre"]


def verifie_copy(texte, ou=""):
    for bloc in BLOCS_INTERDITS:
        if bloc.lower() in texte.lower():
            raise SystemExit(f"REFUS : bloc interdit « {bloc} » dans {ou}")
    if "—" in texte:
        raise SystemExit(f"REFUS : tiret cadratin dans {ou}")
    if "*" in texte:
        raise SystemExit(f"REFUS : asterisque dans {ou}")
    return texte
```

- [ ] **Step 5: Run tests to verify they pass**

Run: `cd "Niches/arbre-a-chat/build-theme" && python3 -m pytest test_couleurs_poteau.py -v`
Expected: PASS, 8 tests

- [ ] **Step 6: Commit**

```bash
git add "Niches/arbre-a-chat/build-theme/couleurs_contenu.json" \
        "Niches/arbre-a-chat/build-theme/couleurs_poteau.py" \
        "Niches/arbre-a-chat/build-theme/test_couleurs_poteau.py" \
        "Niches/arbre-a-chat/refs/chat-p1-poteau/couleurs/"
git commit -m "feat(arbre-a-chat): copy et derivations des trois couleurs de poteau, le jute dit jute

Co-Authored-By: Claude Opus 5 (1M context) <noreply@anthropic.com>"
```

---

### Task 2: Sélecteur de pastilles dans le socle

**Files:**
- Modify: `Niches/arbre-a-chat/build-theme/sections/ch-fiche-produit.liquid` (desktop et mobile)
- Modify: `Niches/arbre-a-chat/build-theme/check_fiches.py:28`

**Interfaces:**
- Consumes: rien de Task 1.
- Produces: le bloc `data-ch-bloc="couleurs"`, lu par `check_fiches.py`. Les métachamps `fiche.couleurs`, `fiche.couleur_nom`, `fiche.couleur_hex` qu'il consomme sont écrits en Task 6.

Le bloc ne rend une pastille que si le produit visé est disponible sur le storefront, exactement comme le sélecteur de formules le fait déjà pour les bundles. Les trois couleurs étant DRAFT, la rangée reste invisible jusqu'à leur bascule, sans nouvelle retouche de thème.

- [ ] **Step 1: Étendre le contrat de lint**

Dans `check_fiches.py`, remplacer les deux lignes de `PLACE` :

```python
PLACE = {"carton": ("benefices", "garantie"), "formules": ("garantie", "bump"),
         "bump": ("garantie", "achat")}
```

par :

```python
PLACE = {"carton": ("benefices", "garantie"), "couleurs": ("garantie", "formules"),
         "formules": ("garantie", "bump"), "bump": ("garantie", "achat")}
```

- [ ] **Step 2: Run lint to verify it fails**

Run: `cd "Niches/arbre-a-chat/build-theme" && python3 check_fiches.py --lint`
Expected: FAIL avec `ECHEC ch-fiche-produit.liquid : bloc absent de la source : couleurs`

- [ ] **Step 3: Insérer le bloc desktop**

Dans `sections/ch-fiche-produit.liquid`, insérer juste avant la ligne
`      {%- assign formules = product.metafields.fiche.formules.value -%}` :

```liquid
      {%- assign ch_couleurs = product.metafields.fiche.couleurs.value -%}
      {%- assign ch_coul_n = 0 -%}
      {%- if ch_couleurs -%}{%- for c in ch_couleurs -%}{%- if c.handle == product.handle or c.available -%}{%- assign ch_coul_n = ch_coul_n | plus: 1 -%}{%- endif -%}{%- endfor -%}{%- endif -%}
      {%- if ch_coul_n > 1 -%}
      <div data-ch-bloc="couleurs" style="display: flex; flex-direction: column; gap: 10px;">
        <div style="font-size: 13px; font-weight: 700; letter-spacing: 0.08em; color: #8A7860;">LA COULEUR DE LA CORDE</div>
        <div style="display: flex; gap: 10px; flex-wrap: wrap;">
          {%- for c in ch_couleurs -%}
          {%- assign ch_ici = false -%}{%- if c.handle == product.handle -%}{%- assign ch_ici = true -%}{%- endif -%}
          {%- if ch_ici or c.available -%}
          <a href="{{ c.url }}"{% if ch_ici %} aria-current="page"{% endif %} style="text-decoration: none; color: inherit; border: {% if ch_ici %}2px solid #B4532A{% else %}1px solid #E2D7C3{% endif %}; background: {% if ch_ici %}#FFF9F1{% else %}#FDFBF7{% endif %}; border-radius: 12px; padding: 9px 13px; display: flex; align-items: center; gap: 9px;">
            <span style="width: 18px; height: 18px; border-radius: 50%; background: {{ c.metafields.fiche.couleur_hex.value | default: '#E4D9C3' }}; border: 1px solid rgba(43,31,20,0.18); flex-shrink: 0;"></span>
            <span style="font-size: 14px; font-weight: {% if ch_ici %}700{% else %}600{% endif %};">{{ c.metafields.fiche.couleur_nom.value | default: c.title | escape }}</span>
          </a>
          {%- endif -%}
          {%- endfor -%}
        </div>
      </div>
      {%- endif -%}
```

- [ ] **Step 4: Insérer le bloc mobile**

Même bloc, indenté de 4 espaces au lieu de 6 et variables suffixées `_mob`, inséré juste avant
`    {%- assign formules_mob = product.metafields.fiche.formules.value -%}` :

```liquid
    {%- assign ch_couleurs_mob = product.metafields.fiche.couleurs.value -%}
    {%- assign ch_coul_n_mob = 0 -%}
    {%- if ch_couleurs_mob -%}{%- for c in ch_couleurs_mob -%}{%- if c.handle == product.handle or c.available -%}{%- assign ch_coul_n_mob = ch_coul_n_mob | plus: 1 -%}{%- endif -%}{%- endfor -%}{%- endif -%}
    {%- if ch_coul_n_mob > 1 -%}
    <div data-ch-bloc="couleurs" style="display: flex; flex-direction: column; gap: 10px;">
      <div style="font-size: 13px; font-weight: 700; letter-spacing: 0.08em; color: #5C4B3A;">LA COULEUR DE LA CORDE</div>
      <div style="display: flex; gap: 10px; flex-wrap: wrap;">
        {%- for c in ch_couleurs_mob -%}
        {%- assign ch_ici_mob = false -%}{%- if c.handle == product.handle -%}{%- assign ch_ici_mob = true -%}{%- endif -%}
        {%- if ch_ici_mob or c.available -%}
        <a href="{{ c.url }}"{% if ch_ici_mob %} aria-current="page"{% endif %} style="text-decoration: none; color: inherit; border: {% if ch_ici_mob %}2px solid #B4532A{% else %}1px solid #E2D7C3{% endif %}; background: {% if ch_ici_mob %}#FFF9F1{% else %}#FDFBF7{% endif %}; border-radius: 12px; padding: 11px 14px; display: flex; align-items: center; gap: 9px;">
          <span style="width: 20px; height: 20px; border-radius: 50%; background: {{ c.metafields.fiche.couleur_hex.value | default: '#E4D9C3' }}; border: 1px solid rgba(43,31,20,0.18); flex-shrink: 0;"></span>
          <span style="font-size: 15px; font-weight: {% if ch_ici_mob %}700{% else %}600{% endif %};">{{ c.metafields.fiche.couleur_nom.value | default: c.title | escape }}</span>
        </a>
        {%- endif -%}
        {%- endfor -%}
      </div>
    </div>
    {%- endif -%}
```

- [ ] **Step 5: Run lint to verify it passes**

Run: `cd "Niches/arbre-a-chat/build-theme" && python3 check_fiches.py --lint`
Expected: PASS, divs équilibrés, aucun échec. Le compte de divs doit avoir augmenté de 6 ouvrants et 6 fermants.

- [ ] **Step 6: Commit**

```bash
git add "Niches/arbre-a-chat/build-theme/sections/ch-fiche-produit.liquid" \
        "Niches/arbre-a-chat/build-theme/check_fiches.py"
git commit -m "feat(arbre-a-chat): rangee de pastilles couleur dans la buybox, pilotee par metachamp

Co-Authored-By: Claude Opus 5 (1M context) <noreply@anthropic.com>"
```

---

### Task 3: Définitions des métachamps couleur

**Files:**
- Modify: `Niches/arbre-a-chat/build-theme/couleurs_poteau.py`

**Interfaces:**
- Consumes: `gql` de `shopify.py`.
- Produces: les définitions `fiche.couleurs`, `fiche.couleur_nom`, `fiche.couleur_hex`, consommées par Task 2 et écrites en Task 6.

- [ ] **Step 1: Ajouter les définitions**

```python
from shopify import gql  # noqa: E402

DEFINITIONS = [
    ("couleurs", "Couleurs disponibles", "list.product_reference",
     "Les fiches de la meme piece dans les autres couleurs, soi-meme inclus, dans l'ordre d'affichage."),
    ("couleur_nom", "Nom de la couleur", "single_line_text_field",
     "Libelle de la pastille : Ecru, Vert, Brun, Jute."),
    ("couleur_hex", "Teinte de la pastille", "single_line_text_field",
     "Couleur du rond affiche dans le selecteur, en hexadecimal."),
]

M_DEF = """
mutation($d: MetafieldDefinitionInput!) {
  metafieldDefinitionCreate(definition: $d) {
    createdDefinition { id key }
    userErrors { field message code }
  }
}"""


def definitions():
    for key, nom, typ, desc in DEFINITIONS:
        r = gql(M_DEF, {"d": {"name": nom, "namespace": "fiche", "key": key,
                              "description": desc, "type": typ, "ownerType": "PRODUCT"}})
        d = r["data"]["metafieldDefinitionCreate"]
        errs = [e for e in d["userErrors"] if e.get("code") != "TAKEN"]
        if errs:
            print(f"  ERREUR {key} : {errs}")
        else:
            print(f"  ok {key}")
```

Ajouter au bloc `__main__` : `if "--definitions" in a: definitions()`

- [ ] **Step 2: Renouveler le jeton et vérifier la boutique**

```bash
bash _Scripts/shopify_token.sh
cd "Niches/arbre-a-chat/build-theme" && echo '{ shop { name myshopifyDomain } }' | python3 shopify.py -
```
Expected: `"myshopifyDomain": "vzfbgt-k0.myshopify.com"`

- [ ] **Step 3: Créer les définitions**

Run: `cd "Niches/arbre-a-chat/build-theme" && python3 couleurs_poteau.py --definitions`
Expected: `ok couleurs`, `ok couleur_nom`, `ok couleur_hex`

- [ ] **Step 4: Relancer pour prouver l'idempotence**

Run: la même commande
Expected: les trois `ok` de nouveau, aucun `ERREUR` (le code `TAKEN` est filtré)

- [ ] **Step 5: Commit**

```bash
git add "Niches/arbre-a-chat/build-theme/couleurs_poteau.py"
git commit -m "feat(arbre-a-chat): definitions des metachamps de selecteur couleur

Co-Authored-By: Claude Opus 5 (1M context) <noreply@anthropic.com>"
```

---

### Task 4: Création des trois produits DRAFT

**Files:**
- Modify: `Niches/arbre-a-chat/build-theme/couleurs_poteau.py`

**Interfaces:**
- Consumes: `handle_de`, `sku_de`, `verifie_copy`, `COULEURS` de Task 1.
- Produces: trois produits Shopify, leurs `gid`, rendus par `ids_par_handle()` aux Tasks 6 et 7.

- [ ] **Step 1: Écrire la fonction de création**

```python
PSET = """mutation($input: ProductSetInput!) {
  productSet(input: $input) { product { id handle } userErrors { field message } }
}"""

PPUB = """mutation($id: ID!, $input: [PublicationInput!]!) {
  publishablePublish(id: $id, input: $input) { userErrors { field message } }
}"""


def description_de(cle, c):
    """Description HTML : accroche differenciee, puis le tronc commun de la piece."""
    fibre = c["fibre"]
    gaine = c["gaine"]
    return (
        f"<p>{c['accroche']}</p>"
        "<h3>Ce que vous recevez</h3><ul>\n"
        f"<li>{gaine[0].upper()}{gaine[1:]} enroulée serré sur toute la longueur</li>\n"
        "<li>Un insert fileté M8 à chaque extrémité</li>\n"
        "<li>Vis fournies : une M8 de 3,5 cm et une tige double filetage de 7 cm</li>\n"
        "<li>6,5 cm de diamètre</li>\n"
        "<li>Disponible à l'unité, par 2 ou par 4</li>\n"
        "</ul>"
        "<h3>Pourquoi cette pièce existe</h3>"
        "<p>Un arbre qu'on jette quand la corde est mangée est un meuble jetable. "
        "Les pièces d'usure vendues à l'unité, c'est la différence entre un achat et un abonnement déguisé.</p>"
        "<h3>Avant de commander</h3>"
        "<p>Cette pièce est prévue pour Le Massif. Sur un autre arbre, mesurez le diamètre du poteau "
        "et son entraxe, puis écrivez-nous à "
        "<a href=\"mailto:contact@chateliers.com\">contact@chateliers.com</a> : "
        "nous préférons ne pas vendre plutôt que mal vendre.</p>"
        f"<h2>La pièce d'usure de votre arbre à chat, en {fibre}</h2>"
        f"<p>{gaine[0].upper()}{gaine[1:]}, insert fileté M8 à chaque extrémité, vis fournies, "
        "6,5 cm de diamètre : le poteau de rechange se change en deux vis et cinq minutes. "
        "Disponible à l'unité, par 2 ou par 4.</p>"
        "<h3>Prévu pour Le Massif, vérifiable ailleurs</h3>"
        "<p>Sur un autre arbre, mesurez le diamètre du poteau et son entraxe avant de commander, "
        "puis écrivez-nous : nous préférons ne pas vendre plutôt que mal vendre.</p>"
    )


Q_PAR_HANDLE = """query($h: String!) {
  productByIdentifier(identifier: {handle: $h}) { id }
}"""


def id_par_handle(handle):
    """L'identifiant d'un produit, ou None. Par le handle, jamais par la recherche.

    `products(query: "...")` s'appuie sur un index qui met plusieurs minutes a voir
    un produit neuf : une fiche creee a l'instant en est absente, ce qui ferait
    croire a un echec. `productByIdentifier` lit la donnee, pas l'index.
    """
    n = gql(Q_PAR_HANDLE, {"h": handle})["data"]["productByIdentifier"]
    return n["id"] if n else None


def ids_par_handle():
    return {h: i for h in (handle_de(k) for k in TOUTES) if (i := id_par_handle(h))}


def produits():
    contenu = COULEURS()
    for cle in A_CREER:
        c = contenu[cle]
        html = verifie_copy(description_de(cle, c), f"description {cle}")
        entree = {
            "title": verifie_copy(c["titre"], f"titre {cle}"),
            "handle": handle_de(cle),
            "descriptionHtml": html,
            "vendor": "Chateliers",
            "productType": "Pièce de rechange",
            "status": "DRAFT",
            "templateSuffix": "ch-piece",
            "collections": [COLLECTION_PIECES],
            "seo": {"title": c["seo_titre"], "description": c["seo_description"]},
            "productOptions": [{"name": "Formule", "values": [
                {"name": FORMULES[1]}, {"name": FORMULES[2]}, {"name": FORMULES[4]}]}],
            "variants": [
                {"optionValues": [{"optionName": "Formule", "name": FORMULES[lot]}],
                 "price": PRIX[lot], "sku": sku_de(cle, lot)}
                for lot in (1, 2, 4)
            ],
        }
        # productSet CREE par defaut : sans `id`, une relance echoue sur
        # « Handle already in use ». On resout donc le produit existant d'abord,
        # ce qui transforme la relance en mise a jour.
        existant = id_par_handle(entree["handle"])
        if existant:
            entree["id"] = existant
        d = gql(PSET, {"input": entree})["data"]["productSet"]
        if d["userErrors"]:
            sys.exit(f"[{cle}] productSet : {d['userErrors']}")
        pid = d["product"]["id"]
        print(f"  ok {cle} : {d['product']['handle']}  {pid}")
        rp = gql(PPUB, {"id": pid, "input": [{"publicationId": PUBLICATION_ONLINE}]})
        errs = rp["data"]["publishablePublish"]["userErrors"]
        if errs:
            sys.exit(f"[{cle}] publication : {errs}")
```

Ajouter au `__main__` : `if "--produits" in a: produits()`

- [ ] **Step 2: Créer les produits**

Run: `cd "Niches/arbre-a-chat/build-theme" && python3 couleurs_poteau.py --produits`
Expected: trois lignes `ok`, avec les handles `poteau-sisal-de-rechange-vert`, `poteau-sisal-de-rechange-brun`, `poteau-jute-de-rechange`

- [ ] **Step 3: Vérifier l'état créé**

```bash
cd "Niches/arbre-a-chat/build-theme" && echo '{ products(first:10, query:"poteau") { nodes { handle status templateSuffix productType
  variants(first:5){ nodes { title sku price } }
  collections(first:3){ nodes { handle } } } } }' | python3 shopify.py -
```
Expected: quatre produits poteau, les trois nouveaux en `DRAFT`, `templateSuffix: "ch-piece"`, collection `pieces-de-rechange`, trois variantes chacun aux prix 14.90 / 27.90 / 49.90

- [ ] **Step 4: Relancer pour prouver l'idempotence**

Run: `python3 couleurs_poteau.py --produits`
Expected: trois `ok` de nouveau, et le contrôle du Step 3 rend toujours quatre produits, pas sept.

> **Corrigé le 2026-09-12 à l'exécution.** `productSet` n'est PAS idempotent sur le handle : sans `id`, la relance meurt sur `Handle 'poteau-sisal-de-rechange-vert' already in use`. C'est `id_par_handle()` qui rend la relance possible, en la transformant en mise à jour. Au passage, `products(query: "poteau")` ne voyait pas les fiches créées à l'instant : son index a plusieurs minutes de retard, tout contrôle passe donc par `productByIdentifier`.

- [ ] **Step 5: Commit**

```bash
git add "Niches/arbre-a-chat/build-theme/couleurs_poteau.py"
git commit -m "feat(arbre-a-chat): trois fiches couleur de poteau creees en DRAFT

Co-Authored-By: Claude Opus 5 (1M context) <noreply@anthropic.com>"
```

---

### Task 5: Pilote ChatGPT et génération des quinze visuels

**Files:**
- Create: `_Scripts/chatgpt_img2img.py`
- Create: `Niches/arbre-a-chat/assets/chat-p1-poteau-{vert,brun,jute}/*.png`

**Interfaces:**
- Consumes: les références de `Niches/arbre-a-chat/refs/chat-p1-poteau/couleurs/<couleur>.jpg` et les huit visuels écrus de `Niches/arbre-a-chat/assets/chat-p1-poteau/`.
- Produces: cinq PNG par couleur, nommés comme leur source écrue, consommés par Task 7.

**Dépendance humaine :** Chrome doit tourner en mode debug sur un profil dédié, session ChatGPT connectée. `playwright-core` n'est pas installé et le playwright Python non plus ; le pilote parle CDP en stdlib, comme `_Scripts/cdp_headless.py`.

- [ ] **Step 1: Lancer Chrome en debug**

```bash
mkdir -p ~/.chrome-debug-claude
nohup "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" \
  --remote-debugging-port=9222 --user-data-dir="$HOME/.chrome-debug-claude" \
  --no-first-run --no-default-browser-check "https://chatgpt.com/" >/dev/null 2>&1 &
sleep 5 && curl -sS http://127.0.0.1:9222/json/version
```
Expected: un JSON avec `Browser` et `webSocketDebuggerUrl`. Si la session ChatGPT n'est pas connectée sur ce profil, se connecter à la main avant de continuer.

> Profil dédié obligatoire : piloter le profil par défaut fait récupérer les images que Raji génère en parallèle, et Chrome 136 et plus refuse de toute façon le port de debug dessus.

- [ ] **Step 2: Écrire le pilote**

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Pilote ChatGPT en img2img par CDP, sans playwright.

  python3 _Scripts/chatgpt_img2img.py <ref_mise_en_scene> <ref_produit> <sortie.png> "<consigne>"

Un produit = un chat. Ouvrir un chat neuf entre deux couleurs, jamais melanger.
Selecteurs releves le 2026-08-30 : #prompt-textarea, #upload-photos,
[data-testid="stop-button"] present pendant la generation.
"""
import base64
import json
import sys
import time
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from cdp_headless import WS  # noqa: E402

PORT = 9222
ATTENTE_MAX = 420


def onglet_chatgpt(port=PORT):
    tabs = json.load(urllib.request.urlopen(f"http://127.0.0.1:{port}/json/list"))
    for t in tabs:
        if t["type"] == "page" and "chatgpt.com" in t.get("url", ""):
            return t
    raise SystemExit("aucun onglet chatgpt.com : ouvrir https://chatgpt.com/ dans le Chrome de debug")


class Chat:
    def __init__(self, port=PORT):
        self.ws = WS(onglet_chatgpt(port)["webSocketDebuggerUrl"])
        self.id = 0
        self.cmd("DOM.enable")
        self.cmd("Runtime.enable")

    def cmd(self, method, **params):
        self.id += 1
        self.ws.send(json.dumps({"id": self.id, "method": method, "params": params}))
        while True:
            msg = json.loads(self.ws.recv())
            if msg.get("id") == self.id:
                if "error" in msg:
                    raise RuntimeError(f"{method} : {msg['error']}")
                return msg.get("result", {})

    def js(self, expr):
        r = self.cmd("Runtime.evaluate", expression=expr,
                     returnByValue=True, awaitPromise=True)
        return r.get("result", {}).get("value")

    def joindre(self, chemins):
        doc = self.cmd("DOM.getDocument")["root"]["nodeId"]
        noeud = self.cmd("DOM.querySelector", nodeId=doc, selector="#upload-photos")["nodeId"]
        if not noeud:
            raise SystemExit("champ #upload-photos introuvable : selecteur a recapturer")
        self.cmd("DOM.setFileInputFiles", nodeId=noeud,
                 files=[str(Path(p).resolve()) for p in chemins])
        time.sleep(6)

    def envoyer(self, texte):
        self.js("document.querySelector('#prompt-textarea').focus()")
        self.cmd("Input.insertText", text=texte)
        time.sleep(1)
        self.cmd("Input.dispatchKeyEvent", type="keyDown", key="Enter",
                 code="Enter", windowsVirtualKeyCode=13, nativeVirtualKeyCode=13)
        self.cmd("Input.dispatchKeyEvent", type="keyUp", key="Enter",
                 code="Enter", windowsVirtualKeyCode=13, nativeVirtualKeyCode=13)

    def attendre(self):
        time.sleep(8)
        debut = time.time()
        while time.time() - debut < ATTENTE_MAX:
            if not self.js("!!document.querySelector('[data-testid=\"stop-button\"]')"):
                time.sleep(4)
                return True
            time.sleep(4)
        raise SystemExit("generation toujours en cours au bout de 7 minutes")

    def dernier_rendu(self, sortie):
        """Recupere la derniere image du fil, en base64, par le canvas."""
        data = self.js("""
          (() => {
            const imgs = [...document.querySelectorAll('img')]
              .filter(i => i.naturalWidth >= 512 && i.naturalHeight >= 512);
            if (!imgs.length) return null;
            const im = imgs[imgs.length - 1];
            const c = document.createElement('canvas');
            c.width = im.naturalWidth; c.height = im.naturalHeight;
            c.getContext('2d').drawImage(im, 0, 0);
            return c.toDataURL('image/png').split(',')[1];
          })()
        """)
        if not data:
            raise SystemExit("aucune image assez grande dans le fil : quota atteint ou generation refusee")
        Path(sortie).write_bytes(base64.b64decode(data))
        return sortie


CONSIGNE = """Use ONLY the two images I just attached.
Image 1 = staging reference: reproduce its composition, camera angle, lighting, mood and background exactly.
Image 2 = the product: keep it EXACTLY identical, shape, rope colour, fibre texture, proportions, material, finish. Do not redesign it. The rope colour and fibre of image 2 are what must appear.
Replace the product of image 1 by the product of image 2.
Remove any brand name, logo, watermark or text coming from either image.
No people in frame, neither men nor women.
Photorealistic, 4K, square 1:1.
{extra}"""


def main():
    ref_scene, ref_produit, sortie = sys.argv[1], sys.argv[2], sys.argv[3]
    extra = sys.argv[4] if len(sys.argv) > 4 else ""
    chat = Chat()
    chat.joindre([ref_scene, ref_produit])
    chat.envoyer(CONSIGNE.format(extra=extra))
    chat.attendre()
    print(chat.dernier_rendu(sortie))


if __name__ == "__main__":
    main()
```

- [ ] **Step 3: Générer la première image et la regarder**

```bash
mkdir -p "Niches/arbre-a-chat/assets/chat-p1-poteau-vert"
python3 _Scripts/chatgpt_img2img.py \
  "Niches/arbre-a-chat/assets/chat-p1-poteau/01-packshot.png" \
  "Niches/arbre-a-chat/refs/chat-p1-poteau/couleurs/vert.jpg" \
  "Niches/arbre-a-chat/assets/chat-p1-poteau-vert/01-packshot.png"
```
Expected: un PNG écrit. **Puis l'ouvrir et le comparer à `refs/chat-p1-poteau/couleurs/vert.jpg`.** Un `.click()` ou un fichier non vide ne prouve rien : la corde doit être verte, du sisal, aux mêmes proportions, et la mise en scène doit être celle du packshot écru.

> Si le rendu ne ressemble pas au produit, régénérer avec la même paire. Si ChatGPT répond du texte au lieu d'une image, c'est le quota journalier (environ 90 images) : il arrive comme un message normal, pas comme une erreur. Arrêter la tâche et reprendre le lendemain.

- [ ] **Step 4: Générer les quatre autres visuels du vert**

```bash
for s in 06-chat 04-sisal 05-cotes; do
  python3 _Scripts/chatgpt_img2img.py \
    "Niches/arbre-a-chat/assets/chat-p1-poteau/${s}.png" \
    "Niches/arbre-a-chat/refs/chat-p1-poteau/couleurs/vert.jpg" \
    "Niches/arbre-a-chat/assets/chat-p1-poteau-vert/${s}.png"
  sleep 20
done
# le poteau neuf vit dans sources/, pas a la racine du dossier
python3 _Scripts/chatgpt_img2img.py \
  "Niches/arbre-a-chat/assets/chat-p1-poteau/sources/02b-neuf.png" \
  "Niches/arbre-a-chat/refs/chat-p1-poteau/couleurs/vert.jpg" \
  "Niches/arbre-a-chat/assets/chat-p1-poteau-vert/02b-neuf.png"
```
Expected: quatre PNG. Contrôler chacun à l'oeil.

> **Corrigé le 2026-09-12 à l'exécution.** `05-cotes` ne se génère pas du tout. Ce n'est pas une photo mais une **infographie de marque** : titre « Les cotes. », trois chiffres, filets, note de bas de bloc. Demandé deux fois à ChatGPT, dont une dans un fil neuf avec 900 s d'attente : **aucune réponse, ni image ni texte**. Il laisse tomber en silence les demandes de reproduction d'une maquette portant du texte.
>
> Le repli devient la route par défaut, et il est meilleur : `build-theme/cotes_couleur.py` détecte l'encart photo (un carré de 529 px, retrouvé par différence au fond crème, pas codé en dur), y colle le packshot de la couleur, et **prouve que rien n'a bougé hors de l'encart**. Les chiffres publiés restent ceux du fabricant au pixel près, et aucun ne transite par le modèle, ce que le gate HALAL demande de toute façon.
>
> Conséquence : **quatre générations par couleur**, pas cinq. `python3 cotes_couleur.py vert brun jute` fait le reste.

- [ ] **Step 5: Ouvrir un chat neuf et refaire pour le brun, puis pour le jute**

Un produit égale un chat : ouvrir un nouveau fil ChatGPT entre deux couleurs, sinon la couleur précédente contamine le contexte. Répéter les Steps 3 et 4 avec `brun` puis `jute`, dossiers `chat-p1-poteau-brun` et `chat-p1-poteau-jute`.

Pour le jute, ajouter la consigne en 4e argument : `"The fibre is jute, not sisal: thicker strands, looser twist, visible hairiness. Keep it exactly as in image 2."`

- [ ] **Step 6: Vérifier le compte et le gate**

```bash
for c in vert brun jute; do echo -n "$c : "; ls "Niches/arbre-a-chat/assets/chat-p1-poteau-$c"/*.png | wc -l; done
```
Expected: 5 fichiers par couleur. Contrôle halal sur chacun : aucune personne, aucun logo ou texte de marque, aucun chiffre inventé.

- [ ] **Step 7: Commit**

```bash
git add "_Scripts/chatgpt_img2img.py" "Niches/arbre-a-chat/assets/chat-p1-poteau-vert" \
        "Niches/arbre-a-chat/assets/chat-p1-poteau-brun" "Niches/arbre-a-chat/assets/chat-p1-poteau-jute"
git commit -m "feat(arbre-a-chat): pilote img2img par CDP et quinze visuels des trois couleurs

Co-Authored-By: Claude Opus 5 (1M context) <noreply@anthropic.com>"
```

---

### Task 6: Métachamps de fiche et croisement des couleurs

**Files:**
- Modify: `Niches/arbre-a-chat/build-theme/couleurs_poteau.py`

**Interfaces:**
- Consumes: `ids_par_handle()` de Task 4, les définitions de Task 3, le contenu de Task 1.
- Produces: sur les quatre produits, `fiche.couleurs`, `fiche.couleur_nom`, `fiche.couleur_hex` ; sur les trois nouveaux, `fiche.benefices`, `fiche.offerts`, `fiche.source_prix`, `fiche.bandes`, `specs.dimensions`, `specs.matieres`, `custom.h1`, `sourcing.aliexpress_ref`, `mm-google-shopping.*`.

La fiche écrue reçoit elle aussi les trois métachamps de couleur : c'est ce qui fait apparaître la rangée sur la page déjà en ligne dès la bascule des trois autres.

- [ ] **Step 1: Écrire la fonction de recoloration des bandes**

```python
M_SET = """
mutation($m: [MetafieldsSetInput!]!) {
  metafieldsSet(metafields: $m) { metafields { key namespace } userErrors { field message } }
}"""

def bandes_de(cle, c, bandes_ecru, url_contenu):
    """Reprend les 5 bandes de la fiche ecrue et n'en change que ce que la couleur change."""
    import copy
    b = copy.deepcopy(bandes_ecru)
    gaine = c["gaine"]
    # bande 0, colonnes : titre et chapo differencies pour le referencement
    b[0]["titre"] = c["bande_titre"]
    b[0]["chapo"] = c["bande_chapo"]
    b[0]["colonnes"][1][1] = f"La {gaine}. C'est elle qui prend les griffes, donc elle qui part."
    # bande 1, ce que vous recevez : la gaine et l'image dediee
    b[1]["titre"] = f"Un poteau gainé de {c['fibre']}, ses inserts et sa visserie"
    b[1]["chapo"] = (f"La {gaine} est enroulée serré sur toute la longueur. "
                     "Aux deux extrémités, un insert fileté M8 reçoit soit la vis courte, "
                     "soit la tige à double filetage, selon la position du poteau sur l'arbre.")
    for ligne in b[1]["specs"]:
        if ligne[0] == "Gaine":
            ligne[1] = gaine
    b[1]["src"] = url_contenu
    b[1]["alt"] = f"Poteau gaine de {c['fibre']} {c['nom'].lower()}, ses inserts et sa visserie, poses a plat"
    # bande 3, faq : la premiere reponse nomme la fibre
    b[3]["titre"] = f"Trois questions sur ce poteau de rechange en {c['fibre']}"
    # bande 4, signature
    b[4]["titre"] = f"La {gaine} s'use, l'arbre reste."
    return b
```

- [ ] **Step 2: Écrire la fonction d'écriture**

```python
def lire_bandes_ecru():
    q = """{ productByIdentifier(identifier:{handle:"poteau-sisal-de-rechange"}) {
      metafield(namespace:"fiche", key:"bandes"){ value } } }"""
    return json.loads(gql(q)["data"]["productByIdentifier"]["metafield"]["value"])


def metachamps(urls_contenu):
    """urls_contenu : {cle_couleur: url_cdn de l'image de bande 'ce que vous recevez'}"""
    contenu = COULEURS()
    ids = ids_par_handle()
    bandes_ecru = lire_bandes_ecru()
    refs = [ids[handle_de(k)] for k in TOUTES if handle_de(k) in ids]
    lot = []
    # les 4 fiches recoivent le croisement
    for cle in TOUTES:
        h = handle_de(cle)
        if h not in ids:
            print(f"  ABSENT {h}")
            continue
        oid = ids[h]
        lot += [
            {"ownerId": oid, "namespace": "fiche", "key": "couleurs",
             "type": "list.product_reference", "value": json.dumps(refs)},
            {"ownerId": oid, "namespace": "fiche", "key": "couleur_nom",
             "type": "single_line_text_field", "value": contenu[cle]["nom"]},
            {"ownerId": oid, "namespace": "fiche", "key": "couleur_hex",
             "type": "single_line_text_field", "value": contenu[cle]["hex"]},
        ]
    # les 3 nouvelles recoivent le reste
    for cle in A_CREER:
        c = contenu[cle]
        oid = ids[handle_de(cle)]
        bandes = bandes_de(cle, c, bandes_ecru, urls_contenu[cle])
        verifie_copy(json.dumps(bandes, ensure_ascii=False), f"bandes {cle}")
        lot += [
            {"ownerId": oid, "namespace": "fiche", "key": "benefices",
             "type": "multi_line_text_field", "value": "\n".join(c["benefices"])},
            {"ownerId": oid, "namespace": "fiche", "key": "offerts",
             "type": "list.single_line_text_field", "value": json.dumps(["guide"])},
            {"ownerId": oid, "namespace": "fiche", "key": "source_prix",
             "type": "single_line_text_field", "value": SOURCE_PRIX},
            {"ownerId": oid, "namespace": "fiche", "key": "bandes",
             "type": "json", "value": json.dumps(bandes, ensure_ascii=False)},
            {"ownerId": oid, "namespace": "specs", "key": "dimensions",
             "type": "multi_line_text_field",
             "value": ("Diamètre : 6,5 cm · Insert fileté M8 à chaque extrémité · "
                       "Visserie fournie : une vis M8 de 3,5 cm et une tige double filetage de 7 cm. "
                       "Cotes annoncées par le fabricant.")},
            {"ownerId": oid, "namespace": "specs", "key": "matieres",
             "type": "multi_line_text_field", "value": c["matieres"]},
            {"ownerId": oid, "namespace": "custom", "key": "h1",
             "type": "single_line_text_field", "value": c["h1"]},
            {"ownerId": oid, "namespace": "sourcing", "key": "aliexpress_ref",
             "type": "single_line_text_field", "value": REF_FOURNISSEUR},
            {"ownerId": oid, "namespace": "mm-google-shopping", "key": "google_product_category",
             "type": "single_line_text_field", "value": "500059"},
            {"ownerId": oid, "namespace": "mm-google-shopping", "key": "condition",
             "type": "single_line_text_field", "value": "new"},
            {"ownerId": oid, "namespace": "mm-google-shopping", "key": "custom_product",
             "type": "boolean", "value": "true"},
        ]
    for i in range(0, len(lot), 25):
        d = gql(M_SET, {"m": lot[i:i + 25]})["data"]["metafieldsSet"]
        if d["userErrors"]:
            sys.exit(f"  ERREURS {d['userErrors']}")
        print(f"  {len(d['metafields'])} metachamp(s) ecrit(s)")
```

Ajouter au `__main__` : `if "--metachamps" in a: metachamps(json.loads(Path("urls_contenu.json").read_text()))`

- [ ] **Step 3: Écrire les métachamps**

Cette étape s'exécute **après** Task 7, qui produit `urls_contenu.json`. Dans l'ordre d'exécution réel : Task 7 d'abord pour les images, puis ce step.

Run: `cd "Niches/arbre-a-chat/build-theme" && python3 couleurs_poteau.py --metachamps`
Expected: plusieurs lignes `N metachamp(s) ecrit(s)`, total 45 (12 de couleur plus 33 de fiche)

- [ ] **Step 4: Vérifier que le jute ne dit jamais sisal en ligne**

```bash
cd "Niches/arbre-a-chat/build-theme" && echo '{ productByIdentifier(identifier:{handle:"poteau-jute-de-rechange"}) {
  title seo { title }
  h1: metafield(namespace:"custom", key:"h1"){ value }
  mat: metafield(namespace:"specs", key:"matieres"){ value } } }' | python3 shopify.py -
```
Expected: ni le titre, ni le titre SEO, ni le H1 ne contiennent « sisal », et `specs.matieres` ouvre sur « Corde de jute ». La fibre peut être **comparée** au sisal plus loin dans la page, elle ne doit jamais être **nommée** sisal.

- [ ] **Step 5: Commit**

```bash
git add "Niches/arbre-a-chat/build-theme/couleurs_poteau.py"
git commit -m "feat(arbre-a-chat): metachamps de fiche par couleur et croisement des quatre pastilles

Co-Authored-By: Claude Opus 5 (1M context) <noreply@anthropic.com>"
```

---

### Task 7: Traitement, téléversement et ordre des médias

**Files:**
- Modify: `Niches/arbre-a-chat/build-theme/couleurs_poteau.py`
- Modify: `Niches/arbre-a-chat/build-theme/images_sections.py:80`
- Create: `Niches/arbre-a-chat/build-theme/urls_contenu.json`

**Interfaces:**
- Consumes: les PNG de Task 5, les produits de Task 4, `televerser()` de `televerser_images.py`.
- Produits: huit médias par produit dans l'ordre contractuel, et `urls_contenu.json` consommé par Task 6.

L'ordre compte : `fiche.bandes` pointe ses images par indice, `image: 2`, `image: 5` et `image: 6` dans la fiche écrue. Les cinq visuels neufs et les trois repris doivent se ranger exactement comme sur l'écrue.

- [ ] **Step 1: Ajouter les entrées de bande par couleur**

Dans `images_sections.py`, après la ligne 80, ajouter :

```python
    ("p1-vert", 1): ("ch-p1-contenu-vert.webp", "carre", "Poteau gaine de sisal vert, ses inserts et sa visserie, poses a plat"),
    ("p1-brun", 1): ("ch-p1-contenu-brun.webp", "carre", "Poteau gaine de sisal brun, ses inserts et sa visserie, poses a plat"),
    ("p1-jute", 1): ("ch-p1-contenu-jute.webp", "carre", "Poteau gaine de jute, ses inserts et sa visserie, poses a plat"),
```

- [ ] **Step 2: Écrire l'attachement des médias**

```python
# (nom du fichier, origine, gabarit d'alt). L'origine dit ou lire :
#   "neuf" -> assets/chat-p1-poteau-<couleur>/<nom>
#   "ecru" -> assets/chat-p1-poteau/<nom>, le chemin peut porter un sous-dossier
ORDRE_MEDIAS = [
    ("01-packshot.png", "neuf", "Poteau de rechange {en} et sa visserie, vue d'ensemble sur fond neutre"),
    ("06-chat.png", "neuf", "Chat qui griffe le poteau de rechange {en} remonté sur son arbre"),
    ("02-cinq-minutes.png", "ecru", "Le poteau usé se dévisse, le poteau neuf prend sa place"),
    ("sources/02a-use.png", "ecru", "Corde effilochée du poteau usé, dévissée au tournevis par son insert du haut"),
    ("02b-neuf.png", "neuf", "Le poteau neuf {en}, corde enroulée serré, vissé à la place de l'ancien"),
    ("03-insert.png", "ecru", "Insert fileté M8 à l'extrémité du poteau et sa tige en acier"),
    ("04-sisal.png", "neuf", "Corde {de} enroulée serré sur le poteau, détail de matière"),
    ("05-cotes.png", "neuf", "Cotes du poteau de rechange : 6,5 cm de diamètre, insert M8, vis fournies"),
]

M_MEDIA = """mutation($id: ID!, $media: [CreateMediaInput!]!) {
  productUpdate(product: {id: $id}, media: $media) {
    product { id media(first: 20) { nodes { id alt } } }
    userErrors { field message }
  }
}"""

M_REORDER = """mutation($id: ID!, $moves: [MoveInput!]!) {
  productReorderMedia(id: $id, moves: $moves) { userErrors { field message } }
}"""


M_STAGED = """
mutation($input: [StagedUploadInput!]!) {
  stagedUploadsCreate(input: $input) {
    stagedTargets { url resourceUrl parameters { name value } }
    userErrors { field message }
  }
}"""


def stager(chemin, nom_distant):
    """Depose un fichier sur le stockage temporaire Shopify et rend son resourceUrl.

    On NE PASSE PAS par televerser_images.televerser : celui-ci vise Files et
    refuse tout fichier au-dela de 250 Ko (regle des images de section). Un
    packshot produit pese 1,5 a 2,4 Mo, il serait rejete des le premier envoi.
    """
    from televerser_images import _multipart
    octets = Path(chemin).read_bytes()
    r = gql(M_STAGED, {"input": [{"filename": nom_distant, "mimeType": "image/png",
                                  "resource": "IMAGE", "httpMethod": "POST"}]})
    d = r["data"]["stagedUploadsCreate"]
    if d["userErrors"]:
        sys.exit(f"stagedUploadsCreate {nom_distant} : {d['userErrors']}")
    cible = d["stagedTargets"][0]
    _multipart(cible["url"], [(p["name"], p["value"]) for p in cible["parameters"]],
               nom_distant, octets, "image/png")
    return cible["resourceUrl"]


def medias():
    contenu = COULEURS()
    ids = ids_par_handle()
    urls_contenu = {}
    for cle in A_CREER:
        c = contenu[cle]
        oid = ids[handle_de(cle)]
        dossier_neuf = RACINE.parent / "assets" / f"chat-p1-poteau-{cle}"
        dossier_ecru = RACINE.parent / "assets" / "chat-p1-poteau"
        media = []
        for nom, origine, gabarit_alt in ORDRE_MEDIAS:
            src = (dossier_neuf if origine == "neuf" else dossier_ecru) / nom
            if not src.exists():
                sys.exit(f"absent : {src}")
            alt = gabarit_alt.format(en=f"en {c['fibre']} {c['nom'].lower()}",
                                     de=f"de {c['fibre']} {c['nom'].lower()}")
            # Path(nom).stem, pas nom.replace : « sources/02a-use.png » porte un
            # separateur qui ferait un nom de fichier distant invalide.
            nom_distant = f"ch-p1-{cle}-{Path(nom).stem}.png"
            media.append({"originalSource": stager(src, nom_distant),
                          "mediaContentType": "IMAGE", "alt": alt})
        d = gql(M_MEDIA, {"id": oid, "media": media})["data"]["productUpdate"]
        if d["userErrors"]:
            sys.exit(f"[{cle}] medias : {d['userErrors']}")
        noeuds = d["product"]["media"]["nodes"]
        print(f"  {cle} : {len(noeuds)} medias")
        # l'ordre rendu par Shopify n'est pas garanti : on le force
        attendu = [m["alt"] for m in media]
        par_alt = {n["alt"]: n["id"] for n in noeuds}
        moves = [{"id": par_alt[a], "newPosition": str(i)} for i, a in enumerate(attendu) if a in par_alt]
        r = gql(M_REORDER, {"id": oid, "moves": moves})["data"]["productReorderMedia"]
        if r["userErrors"]:
            sys.exit(f"[{cle}] ordre : {r['userErrors']}")
        # image de bande, en WebP sous 250 Ko
        urls_contenu[cle] = televerser_bande(cle, c)
    (RACINE / "urls_contenu.json").write_text(
        json.dumps(urls_contenu, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"  urls_contenu.json ecrit : {list(urls_contenu)}")


def televerser_bande(cle, c):
    """L'image 'ce que vous recevez' de la bande, recadree carre et convertie en WebP."""
    from PIL import Image
    from televerser_images import televerser
    src = RACINE.parent / "assets" / f"chat-p1-poteau-{cle}" / "01-packshot.png"
    out = RACINE.parent / "assets" / "sections" / f"ch-p1-contenu-{cle}.webp"
    out.parent.mkdir(parents=True, exist_ok=True)
    im = Image.open(src).convert("RGB")
    cote = min(im.width, im.height)
    x, y = (im.width - cote) // 2, (im.height - cote) // 2
    im = im.crop((x, y, x + cote, y + cote)).resize((1200, 1200), Image.LANCZOS)
    for q in (82, 78, 72, 66):
        im.save(out, "WEBP", quality=q, method=6)
        if out.stat().st_size <= 250 * 1024:
            break
    alt = f"Poteau gaine de {c['fibre']} {c['nom'].lower()}, ses inserts et sa visserie, poses a plat"
    url, _ = televerser(out, alt)
    return url
```

Ajouter au `__main__` : `if "--medias" in a: medias()`

- [ ] **Step 3: Attacher les médias**

Run: `cd "Niches/arbre-a-chat/build-theme" && python3 couleurs_poteau.py --medias`
Expected: `vert : 8 medias`, `brun : 8 medias`, `jute : 8 medias`, puis `urls_contenu.json ecrit`

- [ ] **Step 4: Vérifier l'ordre en ligne**

```bash
cd "Niches/arbre-a-chat/build-theme" && echo '{ products(first:5, query:"poteau") { nodes { handle
  media(first:10){ nodes { ... on MediaImage { alt image { url width height } } } } } } }' | python3 shopify.py -
```
Expected: pour chaque nouvelle couleur, 8 médias, le packshot en position 0, et les alt qui nomment la bonne fibre et la bonne teinte.

- [ ] **Step 5: Lancer Task 6 Step 3, maintenant que les URL existent**

Run: `python3 couleurs_poteau.py --metachamps`
Expected: 45 métachamps écrits

- [ ] **Step 6: Commit**

```bash
git add "Niches/arbre-a-chat/build-theme/couleurs_poteau.py" \
        "Niches/arbre-a-chat/build-theme/images_sections.py" \
        "Niches/arbre-a-chat/build-theme/urls_contenu.json" \
        "Niches/arbre-a-chat/assets/sections/ch-p1-contenu-"*.webp
git commit -m "feat(arbre-a-chat): huit medias par couleur, ordre contractuel force, image de bande dediee

Co-Authored-By: Claude Opus 5 (1M context) <noreply@anthropic.com>"
```

---

### Task 8: Push du thème sur un aperçu et vérification au navigateur

**Files:**
- Modify: aucun. Déploiement seul.

**Interfaces:**
- Consumes: la section de Task 2, les produits et métachamps des Tasks 4, 6, 7.
- Produces: la preuve que la rangée de pastilles rend correctement avant de toucher au thème en ligne.

- [ ] **Step 1: Rapatrier la dérive de `ch-fiche-socle.liquid` avant tout push**

```bash
cd "Niches/arbre-a-chat/build-theme" && python3 - <<'PY'
import json, sys
from pathlib import Path
sys.path.insert(0, ".")
from shopify import gql
Q = """query($id:ID!,$f:[String!]){ theme(id:$id){ files(filenames:$f, first:5){ nodes {
  filename body { ... on OnlineStoreThemeFileBodyText { content } } } } } }"""
d = gql(Q, {"id": "gid://shopify/OnlineStoreTheme/199887847807",
            "f": ["sections/ch-fiche-socle.liquid"]})
c = d["data"]["theme"]["files"]["nodes"][0]["body"]["content"]
Path("sections/ch-fiche-socle.liquid").write_text(c, encoding="utf-8")
print("socle rapatrie depuis MAIN :", len(c), "octets")
PY
git add sections/ch-fiche-socle.liquid && git commit -m "chore(arbre-a-chat): rapatriement du socle depuis le theme en ligne, correctif d'une autre session

Co-Authored-By: Claude Opus 5 (1M context) <noreply@anthropic.com>"
```

- [ ] **Step 2: Dupliquer le thème MAIN en aperçu**

```bash
cd "Niches/arbre-a-chat/build-theme" && python3 - <<'PY'
import sys, time, json
sys.path.insert(0, ".")
from shopify import gql
from pathlib import Path
M = """mutation($id: ID!, $nom: String!) {
  themeDuplicate(id: $id, name: $nom) { theme { id name } userErrors { field message } } }"""
d = gql(M, {"id": "gid://shopify/OnlineStoreTheme/199887847807",
            "nom": "Apercu couleurs poteau 2026-09-12"})["data"]["themeDuplicate"]
if d["userErrors"]:
    sys.exit(str(d["userErrors"]))
tid = d["theme"]["id"]
# themeDuplicate est ASYNCHRONE : pousser pendant la copie ecrase ses fichiers en silence.
for _ in range(40):
    r = gql("query($id:ID!){ theme(id:$id){ files(first:1){ nodes { filename } } } }", {"id": tid})
    if (r.get("data") or {}).get("theme", {}).get("files", {}).get("nodes"):
        break
    time.sleep(5)
time.sleep(30)
Path("/tmp/apercu_couleurs.txt").write_text(tid)
print("apercu pret :", tid)
PY
```
Expected: `apercu pret : gid://shopify/OnlineStoreTheme/...`, identifiant écrit dans `/tmp/apercu_couleurs.txt` pour les steps suivants.

- [ ] **Step 3: Pousser la seule section modifiée**

```bash
cd "Niches/arbre-a-chat/build-theme" && python3 push_sections.py \
  --theme=$(cat /tmp/apercu_couleurs.txt) sections/ch-fiche-produit.liquid
```
Expected: `upsertedThemeFiles` contenant `sections/ch-fiche-produit.liquid`. Ne jamais pousser `sections/` en entier : cela écraserait le socle et d'autres fichiers d'autres sessions.

- [ ] **Step 4: Basculer temporairement une couleur en ACTIVE pour voir la rangée**

La rangée ne rend qu'à partir de deux couleurs disponibles. Pour la vérifier sans publier, basculer le vert en ACTIVE le temps du contrôle :

```bash
cd "Niches/arbre-a-chat/build-theme" && python3 - <<'PY'
import sys; sys.path.insert(0, ".")
from shopify import gql
import couleurs_poteau as cp
gid = cp.ids_par_handle()["poteau-sisal-de-rechange-vert"]
open("/tmp/gid_vert.txt", "w").write(gid)
M = """mutation($id: ID!, $s: ProductStatus!) {
  productUpdate(product: {id: $id, status: $s}) { product { status } userErrors { message } } }"""
print(gql(M, {"id": gid, "s": "ACTIVE"})["data"]["productUpdate"])
PY
```
Expected: `{'product': {'status': 'ACTIVE'}, 'userErrors': []}`

- [ ] **Step 5: Contrôler au navigateur, desktop et mobile**

Prendre deux captures de la fiche écrue sur le thème d'aperçu, en 1440 et en 390 de large, et les regarder :

```bash
python3 - <<'PY'
import sys
sys.path.insert(0, "_Scripts")
from cdp_headless import Chrome
tid = open("/tmp/apercu_couleurs.txt").read().strip().split("/")[-1]
url = f"https://chateliers.com/products/poteau-sisal-de-rechange?preview_theme_id={tid}"
for w, h, nom in ((1440, 1000, "desk"), (390, 900, "mob")):
    c = Chrome()
    c.emulate(w, h, dpr=2, mobile=(w < 768))
    c.goto(url, wait=6)
    c.js("document.querySelectorAll('#PBarNextFrame,#PBarNextFrameWrapper').forEach(e=>e.remove());"
         "document.documentElement.style.overflow='auto'")
    c.shot(f"/tmp/couleurs-{nom}.png", full=False)
    print(nom, c.js("document.querySelectorAll('[data-ch-bloc=\"couleurs\"] a').length"), "pastilles")
    c.close()
PY
```
Expected: 2 pastilles par viewport (écru courant plus vert), et sur les captures : le rond de la bonne teinte, le libellé lisible, la pastille courante encadrée en terracotta.

> La barre d'aperçu Shopify (`PBarNextFrame` **et** son enveloppe `PBarNextFrameWrapper`) recouvre la page et pose `overflow: hidden` : les deux sont retirées ci-dessus avant toute mesure.

- [ ] **Step 6: Vérifier que la pastille est vraiment cliquable**

```bash
python3 - <<'PY'
import sys
sys.path.insert(0, "_Scripts")
from cdp_headless import Chrome
tid = open("/tmp/apercu_couleurs.txt").read().strip().split("/")[-1]
c = Chrome(); c.emulate(390, 900, dpr=2, mobile=True)
c.goto(f"https://chateliers.com/products/poteau-sisal-de-rechange?preview_theme_id={tid}", wait=6)
c.js("document.querySelectorAll('#PBarNextFrame,#PBarNextFrameWrapper').forEach(e=>e.remove())")
print(c.js("""(() => {
  const a = [...document.querySelectorAll('[data-ch-bloc="couleurs"] a')].pop();
  const r = a.getBoundingClientRect();
  const el = document.elementFromPoint(r.left + r.width/2, r.top + r.height/2);
  return (el === a || a.contains(el)) ? 'LIBRE ' + a.getAttribute('href') : 'RECOUVERT par ' + el.tagName + '.' + el.className;
})()"""))
c.close()
PY
```
Expected: `LIBRE /products/poteau-sisal-de-rechange-vert`. Un `RECOUVERT` signale le bandeau de consentement ou la barre d'achat : corriger avant d'aller plus loin.

- [ ] **Step 7: Remettre le vert en DRAFT**

```bash
cd "Niches/arbre-a-chat/build-theme" && python3 - <<'PY'
import sys; sys.path.insert(0, ".")
from shopify import gql
M = """mutation($id: ID!, $s: ProductStatus!) {
  productUpdate(product: {id: $id, status: $s}) { product { status } userErrors { message } } }"""
gid = open("/tmp/gid_vert.txt").read().strip()
print(gql(M, {"id": gid, "s": "DRAFT"})["data"]["productUpdate"])
PY
```
Expected: `{'product': {'status': 'DRAFT'}, 'userErrors': []}`. Aucune couleur ne reste publiée à l'issue de ce plan.

---

### Task 9: Push sur le thème en ligne et contrôle final

**Files:**
- Modify: le thème MAIN, un seul fichier.

- [ ] **Step 1: Vérifier qu'aucune autre session n'a touché la section entre temps**

```bash
cd "Niches/arbre-a-chat/build-theme" && python3 - <<'PY'
import sys; sys.path.insert(0, ".")
from shopify import gql
from pathlib import Path
Q = """query($id:ID!,$f:[String!]){ theme(id:$id){ name files(filenames:$f, first:5){ nodes {
  filename body { ... on OnlineStoreThemeFileBodyText { content } } } } } }"""
d = gql(Q, {"id": "gid://shopify/OnlineStoreTheme/199887847807", "f": ["sections/ch-fiche-produit.liquid"]})
live = d["data"]["theme"]["files"]["nodes"][0]["body"]["content"]
local = Path("sections/ch-fiche-produit.liquid").read_text(encoding="utf-8")
sans_bloc = live.replace('data-ch-bloc="couleurs"', "")
print("live", len(live), "octets | local", len(local), "octets")
print("bloc couleurs deja en ligne :", 'data-ch-bloc="couleurs"' in live)
# Le local doit etre le live PLUS le bloc couleurs, rien d'autre.
ecart = len(local) - len(live)
print("ecart de taille :", ecart, "(doit etre positif et valoir la taille des deux blocs ajoutes)")
PY
```
Expected: `bloc couleurs deja en ligne : False`, et un écart positif. Si le bloc est déjà en ligne, une autre session a poussé pendant ce chantier : relire le live et refondre dessus, ne pas écraser.

- [ ] **Step 2: Pousser sur MAIN**

```bash
python3 push_sections.py sections/ch-fiche-produit.liquid
```
Expected: `theme : Chantiers fiche 2026-09-12` puis `upsertedThemeFiles`

- [ ] **Step 3: Contrôle live complet**

Run: `cd "Niches/arbre-a-chat/build-theme" && python3 check_fiches.py`
Expected: LINT sans échec, LIVE sans échec sur les treize fiches ACTIVE. La rangée couleur étant masquée tant que les trois couleurs sont DRAFT, aucune fiche en ligne ne doit changer de rendu.

- [ ] **Step 4: Vérifier qu'aucune fiche ACTIVE n'a bougé**

```bash
curl -s -o /dev/null -w "%{http_code}\n" https://chateliers.com/products/poteau-sisal-de-rechange
curl -s https://chateliers.com/products/poteau-sisal-de-rechange | grep -c 'data-ch-bloc="couleurs"'
```
Expected: `200`, puis `0` (le bloc existe dans la source mais ne rend pas, une seule couleur étant disponible)

- [ ] **Step 5: Commit**

```bash
git add -A "Niches/arbre-a-chat/build-theme"
git commit -m "feat(arbre-a-chat): selecteur couleur en ligne, masque jusqu'a la bascule des trois fiches

Co-Authored-By: Claude Opus 5 (1M context) <noreply@anthropic.com>"
```

---

### Task 10: Consignation dans le vault

**Files:**
- Modify: `Niches/arbre-a-chat/Sourcing — tableau produits.md`
- Modify: `Niches/arbre-a-chat/Build — reste manuel.md`
- Modify: `📜 Journal sessions.md`

- [ ] **Step 1: Consigner le relevé fournisseur**

Ajouter une section à `Sourcing — tableau produits.md` : les 8 pastilles du fournisseur, les 4 matières retenues, les 5 longueurs vendues, le prix source réel de 5,39 euros (et non 7,79 relevé le 2026-08-30), et le fait que le jute est une fibre distincte que le fournisseur range à tort parmi les couleurs.

- [ ] **Step 2: Consigner ce qui reste à la main de Raji**

Ajouter à `Build — reste manuel.md`, section « Urgent » :

```markdown
- [ ] **Basculer les 3 couleurs de poteau en ACTIVE** : `poteau-sisal-de-rechange-vert`,
  `poteau-sisal-de-rechange-brun`, `poteau-jute-de-rechange` sont en DRAFT. La rangée de
  pastilles couleur de la fiche est déjà en ligne mais reste masquée tant qu'il n'y a pas
  deux couleurs disponibles : la bascule suffit à la faire apparaître, zéro edit de thème.
- [ ] **Trancher la longueur** : le fournisseur vend le poteau en 10, 20, 30, 40 et 50 cm.
  Les 4 fiches n'annoncent aucune longueur et disent « prévu pour Le Massif ». La commande
  test doit donner la longueur réellement montée sur Le Massif, seule façon de lever le flou
  sans inventer une cote.
```

- [ ] **Step 3: Dater la session**

Ajouter au `📜 Journal sessions.md` une entrée du 2026-09-12 : trois fiches couleur créées en DRAFT, quinze visuels générés, sélecteur de pastilles posé, jute distingué du sisal.

- [ ] **Step 4: Vérifier la discipline de liens**

Run: `python3 _Scripts/graph_audit.py`
Expected: aucune régression. Les fichiers modifiés sont des fichiers de niche et de racine : ils ne doivent lier que des hubs, et citer `📖 PLAYBOOK` ou `🗂️ DASHBOARD` en chemin simple, jamais en wikilink.

- [ ] **Step 5: Commit**

```bash
git add "Niches/arbre-a-chat/Sourcing — tableau produits.md" \
        "Niches/arbre-a-chat/Build — reste manuel.md" "📜 Journal sessions.md"
git commit -m "docs(arbre-a-chat): releve couleur du fournisseur, bascule et longueur laissees a Raji

Co-Authored-By: Claude Opus 5 (1M context) <noreply@anthropic.com>"
```

---

## Ordre d'exécution réel

Les tâches ne s'exécutent pas dans l'ordre des numéros : Task 6 dépend des URL produites par Task 7.

```
1 → 2 → 3 → 4 → 5 → 7 → 6 → 8 → 9 → 10
```

## Ce que ce plan ne fait pas, volontairement

- **Aucune bascule ACTIVE.** Les trois fiches restent en DRAFT, la décision de publication est celle de Raji.
- **Aucune longueur annoncée.** Le fournisseur en vend cinq, la fiche écrue n'en annonce aucune depuis le début. Le flou est consigné, pas comblé par une valeur devinée.
- **Aucune variante `Hang`.** La fixation suspendue n'est pas une couleur et ne donne pas de page.
- **Aucun retrait du repli des logos de paiement.** Le manquement est connu, antérieur, et reste à l'arbitrage de Raji.
