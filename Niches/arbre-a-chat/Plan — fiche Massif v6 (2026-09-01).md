---
type: plan
title: Fiche Le Massif, portage de la maquette v6
niche: arbre-a-chat
etape: 6 (build Shopify)
created: 2026-09-01
tags: [ecom, build, shopify, fiche, arbre-a-chat]
---

# Fiche Le Massif : portage de la maquette v6

> **Pour l'agent qui exécute :** SKILL REQUIS : `superpowers:subagent-driven-development` (recommandé) ou `superpowers:executing-plans`, tâche par tâche. Les étapes sont en cases à cocher.

**But :** porter la maquette v6 validée sur la section `ch-fiche.liquid` du store Chateliers, par chirurgie ciblée, dans un thème d'aperçu, sans toucher au thème en ligne avant GO de Raji.

**Architecture :** on ne régénère rien. `build_fiche.py` est hors service (il importe depuis le scratchpad d'une session morte et vise le canvas `70276f14`, deux générations avant la v6). Le fichier local `sections/ch-fiche.liquid` a été vérifié **byte-identique** au thème en ligne le 2026-09-01, il sert donc de base sûre. On applique 17 écarts mesurés, on pousse vers un thème dupliqué, on contrôle, on publie sur GO.

**Pile :** Liquid, Admin API Shopify 2025-07 (`themeDuplicate`, `themeFilesUpsert`), Python 3 stdlib, `_Scripts/cdp_headless.py` pour la mesure mobile.

**Design de référence :** canvas `https://claude.ai/code/artifact/c127a708-a053-402b-b2af-def509338590`, copie source dans `Niches/arbre-a-chat/build-theme/maquette-v6/`.

**Décisions prises par Raji le 2026-09-01 :** chirurgie ciblée · thème d'aperçu d'abord · relogement de `arbre a chat solide` dans le H2 Matières · JSON-LD aligné sur la page (30 jours, retour gratuit).

## Contraintes globales

- **Zéro tiret cadratin** dans tout texte écrit, dans le store comme dans le vault.
- **Gate HALAL :** aucun chiffre, avis ou délai inventé. Tout chiffre non constaté garde son astérisque et la légende de pied de page.
- **Aucune écriture sur le thème MAIN** (`gid://shopify/OnlineStoreTheme/199308607871`) avant GO explicite de Raji.
- **Le prix ne s'écrit jamais en dur.** Il reste `{{ product.selected_or_first_available_variant.price | money_without_currency }} €`.
- **Palette :** encre `#2B1F14`, corps `#5C4B3A`, terre cuite `#B4532A`, crème `#FDFBF7`, sable `#EDE4D3`, beige `#F5EFE6`, filet `#E2D7C3`, gris `#8A7860`, vert `#2B7A3F`.
- **Échelle v6 :** h1 27 px · prix 24 px desktop et 22 px mobile · h2 26 px · kicker 11 px capitales 0,14 em · bandes 112 px desktop et 72 px mobile.
- **Ordre des bandes :** étages (sable) · matières (crème) · comparatif (sable) · FAQ (crème).
- Chaque tâche se termine par un commit sur la branche `fiche-produit-socle`.

---

### Tâche 1 : thème d'aperçu et harnais de vérification

**Fichiers :**
- Créer : `Niches/arbre-a-chat/build-theme/verif_fiche.py`
- Modifier : `Niches/arbre-a-chat/build-theme/push_sections.py`

**Interfaces :**
- Produit : `verif_fiche.py` expose `checks()` qui renvoie une liste `(nom, bool, message)` et sort en code 1 si un check échoue. Les tâches suivantes y ajoutent des checks.
- Produit : `push_sections.py --theme <gid>` pousse vers un thème nommé au lieu du thème MAIN.

- [ ] **Étape 1 : créer le thème d'aperçu**

```bash
cd "Niches/arbre-a-chat/build-theme"
python3 - <<'PY'
import sys; sys.path.insert(0,'.')
from shopify import gql
r = gql("""mutation($id:ID!,$name:String!){
  themeDuplicate(id:$id, name:$name){ newTheme{ id name role } userErrors{ field message } } }""",
  {"id":"gid://shopify/OnlineStoreTheme/199308607871","name":"Apercu fiche v6 2026-09-01"})
print(r)
PY
```

Attendu : `userErrors` vide et un `newTheme.id`. Le champ s'appelle `newTheme`, pas `theme`. Noter ce gid, toutes les tâches suivantes poussent dessus. `themeDuplicate` est asynchrone : réinterroger `{ themes(first:10){ nodes{ id name role } } }` jusqu'à voir le thème apparaître.

- [ ] **Étape 2 : ajouter l'option `--theme` au pousseur**

Dans `push_sections.py`, remplacer l'appel à `theme_principal()` dans `main()` par :

```python
    cible = None
    for a in sys.argv[1:]:
        if a.startswith("--theme="):
            cible = a.split("=", 1)[1]
    tid = cible or theme_principal()
```

et retirer `--theme=...` de la liste `args` :

```python
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
```

reste inchangé, le filtre `--` couvre déjà `--theme=`.

- [ ] **Étape 3 : écrire le harnais de vérification, vide de checks**

Créer `verif_fiche.py` :

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Verifie que sections/ch-fiche.liquid porte l'etat cible de la maquette v6.

Usage : python3 verif_fiche.py
Sortie : une ligne par check, code 1 si au moins un echoue.
"""
import re
import sys
from pathlib import Path

SRC = Path(__file__).parent / "sections" / "ch-fiche.liquid"
S = SRC.read_text(encoding="utf-8")
COUPE = S.index('<div class="ch-mob"')
DESK, MOB = S[:COUPE], S[COUPE:]

CHECKS = []


def check(nom):
    def deco(f):
        CHECKS.append((nom, f))
        return f
    return deco


def main():
    rate = 0
    for nom, f in CHECKS:
        try:
            f()
            print(f"  ok    {nom}")
        except AssertionError as e:
            rate += 1
            print(f"  RATE  {nom} : {e}")
    print(f"{len(CHECKS) - rate}/{len(CHECKS)} checks passes")
    return 1 if rate else 0


if __name__ == "__main__":
    sys.exit(main())
```

- [ ] **Étape 4 : lancer le harnais**

Run : `cd "Niches/arbre-a-chat/build-theme" && python3 verif_fiche.py`
Attendu : `0/0 checks passes`, code 0.

- [ ] **Étape 5 : commit**

```bash
git add "Niches/arbre-a-chat/build-theme/verif_fiche.py" "Niches/arbre-a-chat/build-theme/push_sections.py"
git commit -m "build(arbre-a-chat): harnais de verification de la fiche et push vers un theme nomme"
```

---

### Tâche 2 : buybox, titre et prix

**Fichiers :**
- Modifier : `Niches/arbre-a-chat/build-theme/sections/ch-fiche.liquid` (h1 ligne 77, accroche lignes 82 et 593)
- Modifier : `Niches/arbre-a-chat/build-theme/verif_fiche.py`

**Interfaces :**
- Consomme : `check()` de la tâche 1.
- Produit : rien que les tâches suivantes consomment.

- [ ] **Étape 1 : écrire les checks qui échouent**

Ajouter dans `verif_fiche.py`, avant `def main()` :

```python
@check("h1 a 27 px")
def _h1():
    t = re.findall(r"<h1 style=\"[^\"]*font-size: ([\d.]+)px", DESK)
    assert t == ["27"], f"tailles h1 trouvees : {t}"


@check("titre mobile a 27 px")
def _h1_mob():
    t = re.findall(r"role=\"heading\" aria-level=\"1\"[^>]*font-size: ([\d.]+)px", MOB)
    assert t == ["27"], f"tailles titre mobile : {t}"


@check("accroche Du bois retiree des deux branches")
def _accroche():
    assert "Du bois, pas du carton" not in S, "l'accroche est encore la"


@check("prix a 24 px desktop et 22 px mobile")
def _prix():
    d = re.findall(r"font-size: ([\d.]+)px; font-weight: 700;[^\"]*\">\{\{ product\.selected", DESK)
    m = re.findall(r"font-size: ([\d.]+)px; font-weight: 700;[^\"]*\">\{\{ product\.selected", MOB)
    assert d == ["24"], f"prix desktop : {d}"
    assert m == ["22"], f"prix mobile : {m}"


@check("mention En stock sur la ligne du prix, deux branches")
def _stock():
    assert DESK.count("En stock") == 1, "En stock absent ou double en desktop"
    assert MOB.count("En stock") == 1, "En stock absent ou double en mobile"
```

- [ ] **Étape 2 : lancer, vérifier que ça échoue**

Run : `python3 verif_fiche.py`
Attendu : les 5 checks en `RATE`, code 1.

- [ ] **Étape 3 : appliquer les modifications**

Dans `sections/ch-fiche.liquid` :

1. Ligne 77, remplacer `font-size: 46px; line-height: 1.05;` par `font-size: 27px; line-height: 1.12;` dans la balise `<h1 ...>`.
2. Faire la même chose sur le titre mobile (`role="heading" aria-level="1"`, même valeur 46 px).
3. Supprimer les deux `<div>` d'accroche entiers (lignes 82 en desktop, 593 en mobile), ceux qui ouvrent par `<strong>Du bois, pas du carton.</strong>`.
4. Prix desktop : remplacer `font-size: 34px` par `font-size: 24px` sur le span qui rend `{{ product.selected_or_first_available_variant.price | money_without_currency }} €`.
5. Prix mobile : remplacer `font-size: 36px` par `font-size: 22px` sur le span équivalent.
6. Ajouter la disponibilité juste après le `<span>TTC</span>` de chaque branche :

```liquid
<span style="font-size: 13px; color: #2B7A3F; font-weight: 600;">· {% if product.selected_or_first_available_variant.available %}En stock{% else %}Bientôt de retour{% endif %}, livraison offerte en France</span>
```

En mobile, mêmes balises avec `font-size: 12.5px` et le texte raccourci `, livraison offerte`.

- [ ] **Étape 4 : lancer, vérifier que ça passe**

Run : `python3 verif_fiche.py`
Attendu : `5/5 checks passes`, code 0.

- [ ] **Étape 5 : pousser sur l'aperçu et regarder**

```bash
python3 push_sections.py --theme=<gid de la tache 1> sections/ch-fiche.liquid
curl -s "https://chateliers.com/products/le-massif?preview_theme_id=<id numerique>" | grep -c "Du bois, pas du carton"
```

Attendu : `0`.

- [ ] **Étape 6 : commit**

```bash
git add "Niches/arbre-a-chat/build-theme/sections/ch-fiche.liquid" "Niches/arbre-a-chat/build-theme/verif_fiche.py"
git commit -m "feat(arbre-a-chat): buybox v6, titre a 27 px, prix a 24 px, accroche retiree"
```

---

### Tâche 3 : suppression des deux sections et déplacement du comparatif

**Fichiers :**
- Modifier : `Niches/arbre-a-chat/build-theme/sections/ch-fiche.liquid`
- Modifier : `Niches/arbre-a-chat/build-theme/verif_fiche.py`

**Interfaces :**
- Consomme : `check()`, `DESK`, `MOB` de la tâche 1.
- Produit : l'ordre des quatre bandes, sur lequel la tâche 4 pose les fonds.

Aucune ancre interne ne pointe vers `#ch-sisal` ni `#ch-dimension` : vérifié par `grep -rn '#ch-sisal\|#ch-dimension' sections/ snippets/ templates/`, zéro résultat. La suppression ne casse aucun lien.

- [ ] **Étape 1 : écrire les checks qui échouent**

```python
TITRES = [
    "à chaque étage son usage",
    "bois, sisal et finitions",
    "Où Chateliers gagne",
    "Questions fréquentes sur cet arbre à chat",
]


@check("longevite et dimensions supprimees des deux branches")
def _supprimees():
    for mort in ("id=\"ch-sisal\"", "id=\"ch-dimension\"", "SOUS LE SISAL",
                 "La longévité", "Les dimensions vraies"):
        assert mort not in S, f"{mort} est encore la"


@check("quatre sections, dans l'ordre, en desktop")
def _ordre_desk():
    pos = [DESK.find(t) for t in TITRES]
    assert all(p > 0 for p in pos), f"titre introuvable : {list(zip(TITRES, pos))}"
    assert pos == sorted(pos), f"ordre desktop casse : {pos}"


@check("quatre sections, dans l'ordre, en mobile")
def _ordre_mob():
    pos = [MOB.find(t) for t in TITRES]
    assert all(p > 0 for p in pos), f"titre introuvable : {list(zip(TITRES, pos))}"
    assert pos == sorted(pos), f"ordre mobile casse : {pos}"
```

- [ ] **Étape 2 : lancer, vérifier que ça échoue**

Run : `python3 verif_fiche.py`
Attendu : les 3 nouveaux checks en `RATE`. Le comparatif est aujourd'hui en première position, donc `_ordre_desk` et `_ordre_mob` échouent aussi.

- [ ] **Étape 3 : supprimer les deux sections**

Supprimer, dans les deux branches, les blocs `<div>` entiers ouverts par `<div id="ch-sisal"` et par `<div id="ch-dimension"`, plus leurs équivalents mobiles (repérés par les kickers `SOUS LE SISAL` et `CE QU'ON AFFICHE SE MESURE`). Compter les balises pour fermer juste : chaque bande est un `<div>` de premier niveau qui contient un `<div>` de largeur maximale.

**Avant de supprimer la bande dimensions, garder de côté son chapô**, il sert à la tâche 5 :

```
Le marché vend du « XXL » qui ne l'est pas. Ici, les chiffres sont en clair sur chaque fiche, et le guide par race conseille sans que le catalogue revendique.
```

- [ ] **Étape 4 : déplacer le comparatif**

La bande comparatif ouvre ligne 241 en desktop et ligne 754 en mobile, par `<div style="background: #FDFBF7; padding: 64px 20px;">` suivi d'un `<div style="max-width: 1080px;`. La déplacer entière pour qu'elle se place **entre la section matières et la FAQ**, dans les deux branches.

Passer son titre de `h3` à `h2` et sa taille de 32 px à 26 px :

```liquid
<h2 style="font-family: 'Young Serif', Georgia, serif; font-size: 26px; line-height: 1.16; color: #2B1F14; margin: 0; font-weight: 400;">Où Chateliers gagne</h2>
```

- [ ] **Étape 5 : lancer, vérifier que ça passe**

Run : `python3 verif_fiche.py`
Attendu : `8/8 checks passes`, code 0.

- [ ] **Étape 6 : pousser et contrôler le rendu**

```bash
python3 push_sections.py --theme=<gid> sections/ch-fiche.liquid
curl -s "https://chateliers.com/products/le-massif?preview_theme_id=<id>" \
  | grep -oE '<h[12][^>]*>[^<]{5,60}' | sed 's/<[^>]*>//'
```

Attendu : un h1 puis quatre h2, dans l'ordre étages, matières, comparatif, FAQ. Zéro erreur Liquid dans la page.

- [ ] **Étape 7 : commit**

```bash
git add "Niches/arbre-a-chat/build-theme/sections/ch-fiche.liquid" "Niches/arbre-a-chat/build-theme/verif_fiche.py"
git commit -m "feat(arbre-a-chat): quatre sections sur la fiche, comparatif remonte avant la FAQ"
```

---

### Tâche 4 : échelles et alternance des fonds

**Fichiers :**
- Modifier : `Niches/arbre-a-chat/build-theme/sections/ch-fiche.liquid`
- Modifier : `Niches/arbre-a-chat/build-theme/verif_fiche.py`

**Interfaces :**
- Consomme : l'ordre des quatre bandes posé en tâche 3.

- [ ] **Étape 1 : écrire les checks qui échouent**

```python
def bandes(t):
    """Renvoie [(fond, padding)] des bandes de section, dans l'ordre du document."""
    return re.findall(r"<div[^>]*background: (#[A-F0-9]{6}); padding: (\d+px \d+px);", t)


@check("h2 de section a 26 px partout")
def _h2():
    t = set(re.findall(r"<h2[^>]*font-size: ([\d.]+)px", S))
    assert t == {"26"}, f"tailles h2 : {sorted(t)}"


@check("kickers a 11 px")
def _kickers():
    t = set(re.findall(r"font-size: ([\d.]+)px; font-weight: 600; letter-spacing: 0\.14em", S))
    assert t == {"11"}, f"tailles kicker : {sorted(t)}"
    assert "font-weight: 700; letter-spacing: 0.14em" not in S, "un kicker est reste en 700"


@check("bandes desktop : 112 px et alternance sable creme")
def _bandes_desk():
    b = [x for x in bandes(DESK) if x[1].startswith(("88px", "92px", "112px"))]
    assert [x[1] for x in b] == ["112px 120px"] * 4, f"paddings desktop : {b}"
    assert [x[0] for x in b] == ["#EDE4D3", "#FDFBF7", "#EDE4D3", "#FDFBF7"], f"fonds desktop : {b}"


@check("bandes mobile : 72 px et alternance sable creme")
def _bandes_mob():
    b = [x for x in bandes(MOB) if x[1].startswith(("48px", "72px"))]
    assert [x[1] for x in b] == ["72px 20px"] * 4, f"paddings mobile : {b}"
    assert [x[0] for x in b] == ["#EDE4D3", "#FDFBF7", "#EDE4D3", "#FDFBF7"], f"fonds mobile : {b}"
```

- [ ] **Étape 2 : lancer, vérifier que ça échoue**

Run : `python3 verif_fiche.py`
Attendu : les 4 nouveaux checks en `RATE`.

- [ ] **Étape 3 : appliquer les échelles**

1. Tous les `<h2 ...>` de section : `font-size: 36px` et `font-size: 42px` deviennent `font-size: 26px`, avec `line-height: 1.16`.
2. Tous les kickers : `font-size: 12px; font-weight: 700; letter-spacing: 0.14em` et la variante `12.5px` deviennent `font-size: 11px; font-weight: 600; letter-spacing: 0.14em`. Uniformiser aussi leur couleur en `#B4532A` (celui de la section matières est en `#8A7860`).
3. Bandes desktop : `padding: 88px 32px` et `padding: 92px 32px` deviennent `padding: 112px 120px`. Le conteneur intérieur passe de `max-width: 1080px` à `max-width: 1200px`.
4. Bandes mobile : `padding: 48px 16px` devient `padding: 72px 20px`.
5. Fonds, dans les deux branches, dans l'ordre du document : étages `#EDE4D3`, matières `#FDFBF7`, comparatif `#EDE4D3`, FAQ `#FDFBF7`.
6. Conséquence du point 5, à ne pas oublier : le comparatif vit maintenant sur sable, donc son conteneur de tableau reste `#FDFBF7` et ses cellules d'en-tête neutres restent `#F5EFE6`. La carte de la FAQ, elle, passe de `#FDFBF7` à `#F5EFE6`, sinon elle se confond avec son fond crème.

- [ ] **Étape 4 : lancer, vérifier que ça passe**

Run : `python3 verif_fiche.py`
Attendu : `12/12 checks passes`, code 0.

- [ ] **Étape 5 : pousser et mesurer au navigateur**

```bash
python3 push_sections.py --theme=<gid> sections/ch-fiche.liquid
python3 "../../../_Scripts/cdp_headless.py" \
  --url "https://chateliers.com/products/le-massif?preview_theme_id=<id>" \
  --viewport 390x844 --shot "/tmp/fiche-mobile.png"
```

Attendu : une seule navigation par viewport (Shopify étrangle les rechargements en headless et sert une page de 8 Ko sans erreur). Contrôler à l'œil que les quatre bandes alternent et qu'aucune ne touche sa voisine avec le même fond.

- [ ] **Étape 6 : commit**

```bash
git add "Niches/arbre-a-chat/build-theme/sections/ch-fiche.liquid" "Niches/arbre-a-chat/build-theme/verif_fiche.py"
git commit -m "feat(arbre-a-chat): echelle v6 et alternance des fonds sur la fiche"
```

---

### Tâche 5 : section matières, chapô, mot-clé et tableau des cotes

**Fichiers :**
- Modifier : `Niches/arbre-a-chat/build-theme/sections/ch-fiche.liquid`
- Modifier : `Niches/arbre-a-chat/build-theme/verif_fiche.py`

**Interfaces :**
- Consomme : le chapô mis de côté en tâche 3 étape 3.

Ce H2 reloge `arbre a chat solide`, 590 recherches par mois, difficulté 26, que la suppression de la section longévité avait fait perdre. Contrat écrit dans `Niches/arbre-a-chat/SEO — Carte mots-clés.md` ligne 139.

- [ ] **Étape 1 : écrire les checks qui échouent**

```python
COTES = [("Hauteur", "réglable, 144 à 180 cm*"),
         ("Niche", "53 × 30 cm, à reconfirmer*"),
         ("Colis", "88,5 × 47 × 29 cm, 22,2 kg*"),
         ("Structure", "bois, essence à constater*"),
         ("Expédition", "depuis la France*")]


@check("le H2 matieres porte arbre a chat solide")
def _motcle():
    assert DESK.count("Un arbre à chat solide : bois, sisal et finitions") == 1, "H2 desktop non reloge"
    assert MOB.count("Un arbre à chat solide : bois, sisal et finitions") == 1, "H2 mobile non reloge"
    assert "Le Massif de plus près" not in S, "l'ancien H2 subsiste"


@check("chapo anti XXL en tete de la section matieres, deux branches")
def _chapo():
    for lbl, t in (("desktop", DESK), ("mobile", MOB)):
        i = t.find("Un arbre à chat solide : bois, sisal et finitions")
        j = t.find("Le marché vend du « XXL »")
        assert j > i, f"chapo absent ou mal place en {lbl}"
        assert j - i < 900, f"chapo trop loin du titre en {lbl}"


@check("cotes en tableau dans l'accordeon Details et dimensions")
def _cotes():
    assert "Hauteur : réglable de 144 à 180 cm* · Niche" not in S, "la ligne a puces subsiste"
    for cle, val in COTES:
        assert S.count(f">{cle}</span>") >= 2, f"ligne {cle} absente d'une branche"
        assert val in S, f"valeur manquante : {val}"
```

- [ ] **Étape 2 : lancer, vérifier que ça échoue**

Run : `python3 verif_fiche.py`
Attendu : les 3 nouveaux checks en `RATE`.

- [ ] **Étape 3 : reloger le mot-clé et poser le chapô**

Dans les deux branches, remplacer le texte du H2 de la section matières par `Un arbre à chat solide : bois, sisal et finitions`, puis insérer le chapô juste après le H2, dans le même conteneur `.head` :

```html
<p style="font-size: 16px; line-height: 1.6; color: #5C4B3A; max-width: 640px; margin: 0;">Le marché vend du « XXL » qui ne l'est pas. Ici, les chiffres sont en clair sur chaque fiche, et le guide par race conseille sans que le catalogue revendique.</p>
```

En mobile, `font-size: 15px` et sans `max-width`.

- [ ] **Étape 4 : remplacer la ligne à puces par le tableau**

Dans l'accordéon `Détails et dimensions` **de la section matières uniquement** (celui de la buybox garde sa forme courte, la colonne est trop étroite pour un tableau), remplacer le paragraphe par :

```html
<div style="display: flex; flex-direction: column; padding-top: 10px;">
  <div style="display: flex; justify-content: space-between; gap: 24px; padding: 9px 0; border-bottom: 1px solid #E2D7C3;"><span style="font-size: 14px; color: #8A7860;">Hauteur</span><span style="font-size: 14px; font-weight: 600; color: #2B1F14; text-align: right;">réglable, 144 à 180 cm*</span></div>
  <div style="display: flex; justify-content: space-between; gap: 24px; padding: 9px 0; border-bottom: 1px solid #E2D7C3;"><span style="font-size: 14px; color: #8A7860;">Niche</span><span style="font-size: 14px; font-weight: 600; color: #2B1F14; text-align: right;">53 × 30 cm, à reconfirmer*</span></div>
  <div style="display: flex; justify-content: space-between; gap: 24px; padding: 9px 0; border-bottom: 1px solid #E2D7C3;"><span style="font-size: 14px; color: #8A7860;">Colis</span><span style="font-size: 14px; font-weight: 600; color: #2B1F14; text-align: right;">88,5 × 47 × 29 cm, 22,2 kg*</span></div>
  <div style="display: flex; justify-content: space-between; gap: 24px; padding: 9px 0; border-bottom: 1px solid #E2D7C3;"><span style="font-size: 14px; color: #8A7860;">Structure</span><span style="font-size: 14px; font-weight: 600; color: #2B1F14; text-align: right;">bois, essence à constater*</span></div>
  <div style="display: flex; justify-content: space-between; gap: 24px; padding: 9px 0;"><span style="font-size: 14px; color: #8A7860;">Expédition</span><span style="font-size: 14px; font-weight: 600; color: #2B1F14; text-align: right;">depuis la France*</span></div>
</div>
```

Le même bloc dans la branche mobile.

- [ ] **Étape 5 : lancer, vérifier que ça passe**

Run : `python3 verif_fiche.py`
Attendu : `15/15 checks passes`, code 0.

- [ ] **Étape 6 : contrôler le contrat de mots-clés**

```bash
python3 seo_audit.py --check motscles --url "https://chateliers.com/products/le-massif?preview_theme_id=<id>"
```

Attendu : pas d'échec. La fiche porte quatre H2, dont deux portent une requête (`arbre a chat en hauteur` sur étages, `arbre a chat solide` sur matières).

- [ ] **Étape 7 : commit**

```bash
git add "Niches/arbre-a-chat/build-theme/sections/ch-fiche.liquid" "Niches/arbre-a-chat/build-theme/verif_fiche.py"
git commit -m "feat(arbre-a-chat): H2 matieres porte arbre a chat solide, chapo XXL et cotes en tableau"
```

---

### Tâche 6 : légende d'astérisque, contact et carte de la FAQ

**Fichiers :**
- Modifier : `Niches/arbre-a-chat/build-theme/sections/ch-fiche.liquid`
- Modifier : `Niches/arbre-a-chat/build-theme/verif_fiche.py`

La fiche compte 14 astérisques et n'a aujourd'hui aucune légende. Une mention non explicitée est un motif de refus Merchant Center.

- [ ] **Étape 1 : écrire les checks qui échouent**

```python
LEGENDE = "* Donnée issue de la fiche technique du fournisseur, réf. AMT0279BG"


@check("legende d'asterisque presente dans les deux branches")
def _legende():
    assert DESK.count(LEGENDE) == 1, "legende absente ou double en desktop"
    assert MOB.count(LEGENDE) == 1, "legende absente ou double en mobile"


@check("contact marchand joignable depuis la fiche")
def _contact():
    assert S.count("mailto:contact@chateliers.com") == 2, "un mailto par branche attendu"
    assert S.count("Livraison, retours et contact") == 2, "accordeon non renomme"


@check("carte de la FAQ en beige, pas en creme")
def _faq():
    i = DESK.index("Questions fréquentes")
    seg = DESK[i:i + 1200]
    assert "background: #F5EFE6" in seg, "la carte FAQ desktop se confond avec son fond"
    j = MOB.index("Questions fréquentes")
    assert "background: #F5EFE6" in MOB[j:j + 1200], "idem en mobile"
```

- [ ] **Étape 2 : lancer, vérifier que ça échoue**

Run : `python3 verif_fiche.py`
Attendu : les 3 nouveaux checks en `RATE`.

- [ ] **Étape 3 : poser la légende**

Dans chaque branche, juste avant la bande newsletter :

```html
<div style="background: #FDFBF7; padding: 0 120px 72px 120px;">
  <p style="max-width: 900px; margin: 0 auto; font-size: 11px; line-height: 1.7; color: #8A7860;">* Donnée issue de la fiche technique du fournisseur, réf. AMT0279BG, non encore constatée par nos soins. Chaque chiffre marqué d'un astérisque est remplacé par la valeur mesurée dès qu'elle l'est. Les délais de livraison sont publiés sur la page Livraison à partir de la première commande réelle.</p>
</div>
```

En mobile, `padding: 0 20px 48px 20px` et pas de `max-width`.

- [ ] **Étape 4 : renommer le dernier accordéon et y mettre le contact**

Dans la buybox des deux branches, le 4e accordéon devient `Livraison, retours et contact`, et son corps se termine par :

```html
Une question avant d'acheter : <a href="mailto:contact@chateliers.com" style="color: #B4532A;">contact@chateliers.com</a>.
```

- [ ] **Étape 5 : passer la carte de la FAQ en beige**

Dans les deux branches, sur le conteneur qui enveloppe les cinq `<details>` de la FAQ, remplacer `background: #FDFBF7` par `background: #F5EFE6`.

- [ ] **Étape 6 : lancer, vérifier que ça passe**

Run : `python3 verif_fiche.py`
Attendu : `18/18 checks passes`, code 0.

- [ ] **Étape 7 : commit**

```bash
git add "Niches/arbre-a-chat/build-theme/sections/ch-fiche.liquid" "Niches/arbre-a-chat/build-theme/verif_fiche.py"
git commit -m "feat(arbre-a-chat): legende d'asterisque, contact marchand et carte FAQ contrastee"
```

---

### Tâche 7 : données structurées, retours et livraison

**Fichiers :**
- Modifier : `Niches/arbre-a-chat/build-theme/snippets/ch-schema.liquid:106-112`
- Créer : `Niches/arbre-a-chat/build-theme/verif_schema.py`

Le JSON-LD déclare aujourd'hui 14 jours de retour à la charge du client, alors que la page promet trente jours port compris. Merchant Center compare les deux et refuse la contradiction. Décision de Raji : aligner le schéma sur la page.

- [ ] **Étape 1 : écrire les checks qui échouent**

Créer `verif_schema.py` :

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Verifie le JSON-LD Produit de la fiche."""
import sys
from pathlib import Path

S = (Path(__file__).parent / "snippets" / "ch-schema.liquid").read_text(encoding="utf-8")
ATTENDU = [
    ('"merchantReturnDays": 30', "la fenetre de retour doit dire 30 jours, comme la page"),
    ("schema.org/FreeReturn", "le retour est annonce port compris sur la page"),
    ('"@type": "OfferShippingDetails"', "shippingDetails manque, Merchant Center le demande"),
    ('"priceValidUntil"', "priceValidUntil manque"),
]
INTERDIT = [
    ('"merchantReturnDays": 14', "contradiction avec les 30 jours de la page"),
    ("ReturnFeesCustomerResponsibility", "contradiction avec le port compris de la page"),
]


def main():
    rate = 0
    for aiguille, pourquoi in ATTENDU:
        if aiguille not in S:
            rate += 1
            print(f"  RATE  attendu absent : {aiguille} ({pourquoi})")
        else:
            print(f"  ok    {aiguille}")
    for aiguille, pourquoi in INTERDIT:
        if aiguille in S:
            rate += 1
            print(f"  RATE  interdit present : {aiguille} ({pourquoi})")
        else:
            print(f"  ok    absent : {aiguille}")
    return 1 if rate else 0


if __name__ == "__main__":
    sys.exit(main())
```

- [ ] **Étape 2 : lancer, vérifier que ça échoue**

Run : `python3 verif_schema.py`
Attendu : 4 attendus absents et 2 interdits présents, code 1.

- [ ] **Étape 3 : réécrire le bloc `hasMerchantReturnPolicy` et ajouter la livraison**

Dans `snippets/ch-schema.liquid`, remplacer le bloc `hasMerchantReturnPolicy` par :

```liquid
    "hasMerchantReturnPolicy": {
      "@type": "MerchantReturnPolicy",
      "applicableCountry": "FR",
      "returnPolicyCategory": "https://schema.org/MerchantReturnFiniteReturnWindow",
      "merchantReturnDays": 30,
      "returnMethod": "https://schema.org/ReturnByMail",
      "returnFees": "https://schema.org/FreeReturn"
    },
    "shippingDetails": {
      "@type": "OfferShippingDetails",
      "shippingRate": { "@type": "MonetaryAmount", "value": "0", "currency": {{ devise | json }} },
      "shippingDestination": { "@type": "DefinedRegion", "addressCountry": "FR" }
    },
    "priceValidUntil": "{{ 'now' | date: '%Y' | plus: 1 }}-12-31"
```

Ne rien écrire sur les délais de traitement ni de transit : ils ne sont pas constatés, et un `deliveryTime` inventé casserait le gate HALAL autant que le flux.

- [ ] **Étape 4 : lancer, vérifier que ça passe**

Run : `python3 verif_schema.py`
Attendu : les 6 lignes en `ok`, code 0.

- [ ] **Étape 5 : pousser et valider le JSON**

```bash
python3 push_sections.py --theme=<gid> snippets/ch-schema.liquid
curl -s "https://chateliers.com/products/le-massif?preview_theme_id=<id>" \
  | python3 -c "import sys,re,json; [json.loads(m) for m in re.findall(r'<script type=\"application/ld\+json\">(.*?)</script>', sys.stdin.read(), re.S)]; print('JSON-LD valide')"
python3 seo_audit.py --check schema --url "https://chateliers.com/products/le-massif?preview_theme_id=<id>"
```

Attendu : `JSON-LD valide` et l'audit sans échec.

- [ ] **Étape 6 : commit**

```bash
git add "Niches/arbre-a-chat/build-theme/snippets/ch-schema.liquid" "Niches/arbre-a-chat/build-theme/verif_schema.py"
git commit -m "fix(arbre-a-chat): le JSON-LD annoncait 14 jours quand la page en promet 30"
```

---

### Tâche 8 : contrôle complet et remise à Raji

**Fichiers :**
- Modifier : `Niches/arbre-a-chat/_index.md` (frontmatter)
- Modifier : `Niches/arbre-a-chat/Build — reste manuel.md`

- [ ] **Étape 1 : passer tout le harnais**

```bash
cd "Niches/arbre-a-chat/build-theme"
python3 verif_fiche.py && python3 verif_schema.py
python3 seo_audit.py --check all --url "https://chateliers.com/products/le-massif?preview_theme_id=<id>"
```

Attendu : `18/18 checks passes`, `verif_schema` en code 0, audit SEO sans échec.

- [ ] **Étape 2 : contrôler les boutons au clic réel**

Le `.click()` ment quand un élément est recouvert. Utiliser le test de position :

```bash
python3 "../../../_Scripts/cdp_headless.py" \
  --url "https://chateliers.com/products/le-massif?preview_theme_id=<id>" \
  --viewport 390x844 --hit-test "Ajouter au panier"
```

Attendu : le point visé renvoie bien le bouton d'achat, pas le bandeau de consentement.

- [ ] **Étape 3 : capturer les deux vues**

```bash
python3 "../../../_Scripts/cdp_headless.py" --url "<apercu>" --viewport 1440x900 --shot "/tmp/fiche-desktop.png"
python3 "../../../_Scripts/cdp_headless.py" --url "<apercu>" --viewport 390x844 --shot "/tmp/fiche-mobile.png"
```

Une seule navigation par viewport.

- [ ] **Étape 4 : mettre le vault à jour**

Dans `Niches/arbre-a-chat/_index.md`, passer `etape_suivante` à : `Fiche Le Massif portée en v6 dans le thème d'aperçu « Apercu fiche v6 2026-09-01 ». Attend le GO de Raji pour publier, puis portage sur les 6 gabarits génériques.` et `updated` à `2026-09-01`.

Dans `Build — reste manuel.md`, ajouter sous « Ce qui est construit » une ligne datée qui dit ce qui a changé sur la fiche et que `build_fiche.py` reste hors service.

- [ ] **Étape 5 : commit**

```bash
git add "Niches/arbre-a-chat/_index.md" "Niches/arbre-a-chat/Build — reste manuel.md"
git commit -m "docs(arbre-a-chat): fiche Massif en v6 dans le theme d'apercu, en attente de GO"
```

- [ ] **Étape 6 : remettre à Raji, et s'arrêter là**

Donner le lien d'aperçu et les deux captures. **Ne pas publier le thème.** La publication est un `themePublish` d'une ligne, elle se fait sur GO explicite, et le SHIP GATE 5/5 reste dû avant tout lancement réel.

---

## Ce que ce plan ne fait pas

- **Les 6 gabarits génériques** (`ch-fiche-produit`, `-griffoir`, `-mural`, `-piece`, `-bundle`, `-socle`) : passe suivante, une fois la fiche Massif validée en aperçu. Ils héritent des mêmes échelles et de la même buybox, sans le comparatif qui est propre au Massif.
- **L'accueil et les collections** : hors périmètre, décidé au cadrage.
- **Le second bouton d'achat** en fin de comparatif et **la source des fourchettes de prix** : retirés par Raji sur la maquette, donc absents du portage. Le tableau annonce toujours 30 à 90 € et 150 à 250 € pour des concurrents anonymes sans dire d'où ça vient, ce que le comparatif publicitaire français demande de rendre vérifiable.
- **Le poids supporté et le diamètre de poteau**, que le BRIEF § 0 exige en clair sur chaque fiche : ils manquent toujours, faute de mesure. Ils se poseront dans le tableau de l'accordéon dès que la commande test les aura donnés.
