---
type: plan
title: Plan — bloc formules v2, 3 cartes et rangée de cadeaux inclus
niche: arbre-a-chat
etape: 4 (blueprint design) puis 6 (build)
created: 2026-11-02
tags: [ecom, offre, design, fiche, bundle, arbre-a-chat]
---

# Bloc formules v2, plan d'implémentation

> **Pour les exécutants :** sous-skill requis, `superpowers:subagent-driven-development` ou
> `superpowers:executing-plans`. Les étapes sont des cases à cocher.

**But :** remplacer l'accordéon des formules par trois cartes côte à côte et une rangée de quatre
cadeaux inclus, sur les 20 fiches, sans qu'aucun prix affiché diffère du prix encaissé.

**Architecture :** rien de neuf côté données. Les paliers restent le JSON
`product.metafields.fiche.paliers` calculé par `paliers.py` et écrit par `ecrire_paliers.py` ; on
ajoute un troisième palier au modèle `FICHES` et quatre clés de cadeau au champ `offerts`. Tout le
reste est du rendu : `snippets/ch-formules.liquid` perd l'accordéon et les lignes de composants,
gagne trois cartes à bandeau et une rangée de tuiles.

**Stack :** Python 3 (`shopify.py` pour l'Admin API), Liquid, `pousser_sections.py` pour les pushes,
harnais `verif_*.py`, tests `pytest` dans `build-theme/test_*.py`.

**Spec :** la maquette validée par Raji le 2026-11-02, https://claude.ai/artifact/UazsHWV1jaUotv1gYbKmMT
(source : `Niches/arbre-a-chat/maquette-offre-fiche/formules-3-cartes.html`), plus la section
« Décisions actées » ci-dessous. La spec du bloc v1 reste valable pour tout ce que ce plan ne
contredit pas : `Spec — bloc formules (2026-09-13)`.

---

## Décisions actées (2026-11-02, avec Raji)

1. **Trois cartes côte à côte**, sur une ligne y compris à 390 px. Pas cinq paliers : la rangée de
   cadeaux porte l'escalier, le catalogue n'a que deux compléments crédibles par famille.
2. **Titre de carte = le nombre de pièces** (1, 2, 3), contenu réel en italique dessous. La
   référence vend des jours de cure, un arbre n'en vend pas.
3. **Le détail des composants disparaît.** Il est remplacé, sous chaque barré, par la ligne
   « 189,00 + 68,90 achetés séparément ». C'est elle qui rend le barré licite.
4. **Bandeau plein cadre** en haut des deux packs, « Le plus choisi » et « Meilleure offre ». La
   carte sans bandeau en garde la hauteur, pour que les trois prix restent alignés.
5. **Palier du milieu pré-sélectionné.** Renverse la décision n°4 du 13/09 (« produit seul
   pré-sélectionné jusqu'à validation GMC »), donc re-vérification GMC obligatoire.
6. **Quatre cadeaux, sur une seule ligne, tous inclus quel que soit le palier** : guide, carte
   cadeau 20 €, jouet à mâcher, livraison offerte. Plus de cadenas, plus d'escalier par palier.
7. **Guide et livraison sans montant barré.** Le guide n'est pas vendu, la livraison est offerte
   pour tout le monde : leur attribuer un prix barré serait un chiffre inventé. Bon de 20,00 € et
   jouet en portent un, ce sont de vrais prix pratiqués. Le montant du jouet se lit au catalogue
   (9,90 € au 2026-11-02, et non 4,90 € comme l'écrivaient la spec du 13/09 et la maquette), jamais
   en dur.
8. **La livraison garde sa tuile** sous l'intitulé « INCLUS AVEC VOTRE ARBRE », jamais « à
   débloquer » : elle est incluse, elle n'est pas déverrouillée par un palier.
9. **L'herbe à chat reste achetable seule sur sa fiche**, un seul palier, sans rangée de cadeaux,
   comme aujourd'hui (décision n°9 du 13/09, les accessoires n'ont pas de pack).
10. **Escalier cumulatif** : palier 3 = palier 2 + une pièce de plus, l'herbe à chat. **`le-massif`
    est la seule exception** : il garde son palier `durable` (griffoir + poteau de rechange), son
    angle « le sisal se remplace, l'arbre reste » et son sélecteur fibre plus lot. Aucune de ses
    trois cartes ne change.
11. **La troisième pièce part au plein tarif.** Shopify consomme la ligne déclencheuse pour la
    première règle qui la réclame : une seconde règle visant l'herbe avec le même déclencheur ne
    trouve plus rien. C'est la leçon du palier Durable du 13/09, où le poteau est déjà facturé plein
    pot. Palier 3 = palier 2 plus le prix de l'herbe, économie inchangée.
12. **La carte cadeau est un code de réduction de 20 € sur la commande suivante**, envoyé par
    e-mail. Mécanisme natif Shopify, aucun passif de trésorerie tant qu'il n'est pas utilisé. La
    tuile dit « 20 € sur votre prochaine commande ».
13. **Le flux Merchant Center garde le prix du produit seul**, et la carte « 1 pièce » l'affiche en
    clair. Google voit le même chiffre que l'internaute à l'arrivée, même si la carte cochée à
    l'ouverture est celle du milieu.

---

## Global Constraints

- **Zéro tiret cadratin** dans tout fichier écrit, code, copy, vault et messages. `grep -c '—'`
  doit rendre 0 sur chaque fichier touché. Seule exception, la convention de nommage du vault :
  les noms de fichiers du vault portent un tiret cadratin, et une citation de nom de fichier dans
  un document en porte donc un aussi. Jamais dans une phrase, jamais dans du code.
- **Gate HALAL, veto absolu** : aucun chiffre inventé. Un barré n'existe que s'il est la somme de
  composants réellement achetables aujourd'hui, et la ligne de justification doit l'afficher. Aucun
  cadeau ne porte un montant que la boutique ne pratique pas.
- **Plancher de marge 1,75** après remise, sur le coût réel (`PLANCHER` dans `paliers.py`, abaissé
  de 2,0 le 2026-10-09). Un palier sous le plancher ne s'affiche pas, il ne se force pas.
- **Aucun prix affiché ne diffère du prix encaissé.** Toute composition dont la remise n'a pas été
  prouvée par une épreuve de panier réel s'affiche au plein tarif.
- **Cible de tous les pushes : le thème dupliqué**, jamais MAIN, jusqu'au go explicite de Raji.
- **Ne jamais régénérer une section par un générateur** (`build_*.py`) : ils effacent les patchs
  directs posés depuis le 2026-09-11. On patche le fichier tiré du thème.
- `garde_gmc.py` refuse les pushes de sections complètes, il tourne dans `pousser_sections.py`.
- `theme.files` plafonne à 250, toute lecture de thème pagine.
- **Les harnais `verif_*.py` ne prennent aucun drapeau.** Ils lisent `SHOPIFY_SHOP` et
  `SHOPIFY_ACCESS_TOKEN`, et sautent leurs contrôles live en silence si l'un manque (un harnais vert
  sur un environnement vide ne prouve rien). La cible se pose par `SHOPIFY_THEME_ID` ; seul
  `pousser_sections.py` accepte aussi `--theme`. Jeton par `shopify_token.sh arbre-a-chat`.
- Si un push ne se voit pas sur le storefront, **repousser le même fichier** : la première écriture
  reste invisible jusqu'au second push.
- **Mobile d'abord, 390 px.** 80 % du trafic. Toute mesure se prend sur l'URL réelle du thème
  d'aperçu, jamais sur un harnais local sans les polices.
- Images : **PNG, jamais webp** à l'upload (le CDN ne négocie pas le webp). Zéro visage d'homme
  visible, aucune femme.

## Review Focus

Cinq cas que la spec implique et qu'aucune tâche n'exerce spontanément.

1. **Le JSON `paliers` ne porte que deux paliers** sur une fiche où le troisième est tombé sous le
   plancher. Le rendu doit afficher deux cartes alignées, pas une colonne vide ni un trou de
   grille. Test dans la tâche 3.
2. **Un palier dont `barre` est nul** (le palier « seul »). La ligne de justification et le barré
   doivent être absents, pas rendus vides avec leur marge. Test dans la tâche 3.
3. **Une fiche sans la clé `guide` dans `offerts`.** La rangée doit se rendre à trois tuiles sans
   casser la grille, et le compte de colonnes doit suivre. Test dans la tâche 4.
4. **Le métachamp `fiche.paliers` est absent ou vide.** La fiche se rend sans bloc formules, sans
   erreur Liquid, et le bouton d'achat natif reste présent. Test dans la tâche 3.
5. **Une fiche à variantes réelles** (les 4 fibres de poteau, lot et longueur). Le menu déroulant du
   produit principal doit survivre à la disparition des lignes de composants, sinon ces fiches
   perdent tout moyen de choisir leur lot, régression déjà vécue le 13/09. Test dans la tâche 3.

---

### Task 1 : les chiffres réels et le troisième palier

**Files:**
- Modify: `build-theme/paliers.py` (table `FICHES`, lignes 130 et suivantes)
- Test: `build-theme/test_paliers_v2.py` (créer)

**Interfaces:**
- Consomme : `paliers.calculer(handle, cat)`, `paliers.catalogue()` via `verif_paliers`.
- Produit : la table `FICHES` à trois entrées par fiche, et un JSON de relevé
  `build-theme/snapshot-paliers-2026-11-02.json` que les tâches 3 et 7 lisent comme référence.

- [ ] **Step 1 : relever les prix et coûts réels des 20 fiches**

Run: `python3 -c "import json, paliers, verif_paliers; cat = verif_paliers.catalogue(); print(json.dumps({h: paliers.calculer(h, cat) for h in paliers.FICHES}, ensure_ascii=False, indent=1))" > snapshot-paliers-2026-11-02.json`
Attendu : le relevé contient, pour chaque fiche, prix et `unitCost` de la fiche et de ses
compléments. Les chiffres du 13/09 sont périmés depuis la baisse du 2026-10-09 : `le-massif` est à
229,00 et non 249,00. Aucun chiffre de ce plan ne se recopie sans être relu dans ce relevé.

- [ ] **Step 2 : écrire le test du troisième palier**

```python
def test_palier_trois_ajoute_l_herbe_au_plein_tarif():
    cat = catalogue()
    paliers = calculer("arbre-a-chat-170-cm-multi-niveaux", cat)
    assert [p["cle"] for p in paliers] == ["seul", "essentiel", "complet"]
    p2, p3 = paliers[1], paliers[2]
    # L'herbe s'ajoute des deux cotes : aucune remise de plus, donc economie identique.
    assert p3["economie"] == p2["economie"]
    assert round(p3["barre"] - p2["barre"], 2) == round(p3["prix"] - p2["prix"], 2)
    assert p3["marge"] >= PLANCHER
```

- [ ] **Step 3 : lancer le test et le voir échouer**

Run: `python3 -m pytest test_paliers_v2.py -v`
Attendu : FAIL, la clé `complet` n'existe pas.

- [ ] **Step 4 : ajouter le palier `complet` à `FICHES`**

Un troisième tuple `("complet", "<nom>", "<sous-titre>", [...])` par fiche, dont les composants sont
ceux du palier `essentiel` plus l'herbe. Compléments par famille, conformes à la décision n°10 :
arbres `[(GRIFFOIR, None), (HERBE, None)]`, griffoirs `[(<mural de la fiche>, None), (HERBE, None)]`,
muraux `[(HAMAC, None), (HERBE, None)]`, pièces `[(POTEAU, VARIANTE_BUNDLE), (HERBE, None)]`.

**`le-massif` ne change pas** : ses trois paliers (`seul`, `essentiel`, `durable`) restent tels
quels, décision n°10. Les accessoires (`HERBE`, jouet) restent dans `SANS_PACK`, intouchés.

- [ ] **Step 5 : lancer le test et le voir passer**

Run: `python3 -m pytest test_paliers_v2.py -v`
Attendu : PASS sur les 20 fiches. Tout palier `complet` sous 1,75 disparaît sans erreur, c'est le
comportement attendu : noter dans le relevé combien de fiches n'ont que deux cartes.

- [ ] **Step 6 : vérifier que `le-massif` n'a pas bougé**

```python
def test_le_massif_garde_son_durable():
    cles = [p["cle"] for p in calculer("le-massif", catalogue())]
    assert cles == ["seul", "essentiel", "durable"]
```

Run: `python3 -m pytest test_paliers_v2.py::test_le_massif_garde_son_durable -v`
Attendu : PASS. Si la clé `complet` apparaît sur cette fiche, la table a été modifiée à tort.

- [ ] **Step 7 : commit**

```bash
git add build-theme/paliers.py build-theme/test_paliers_v2.py build-theme/snapshot-paliers-2026-11-02.json
git commit -m "feat(formules): troisieme palier et releve des prix reels"
```

---

### Task 2 : l'épreuve de panier du troisième palier

**Files:**
- Modify: `build-theme/verif_panier_storefront.py` (ajout du cas `complet`)
- Test: `build-theme/test_panier_formules.py` (étendre)

**Interfaces:**
- Consomme : le JSON `paliers` de la tâche 1, `remise_du_panier()` de `paliers.py`.
- Produit : la preuve que le prix affiché du palier `complet` est celui que Shopify encaisse.

**Pourquoi cette tâche existe :** Shopify consomme la ligne déclencheuse pour la première règle qui
la réclame. Une seconde règle qui viserait l'herbe avec le même déclencheur ne trouverait plus rien
et ne s'appliquerait pas. C'est exactement ce qui est arrivé au palier Durable le 13/09. Le palier
`complet` part donc au plein tarif sur sa troisième pièce, et cette tâche le prouve au lieu de le
supposer.

- [ ] **Step 1 : écrire le test de panier réel**

```python
def test_panier_complet_encaisse_le_prix_affiche():
    # Trois lignes reelles au panier, remise automatique appliquee par Shopify.
    total = panier_storefront(["arbre-a-chat-170-cm-multi-niveaux", GRIFFOIR, HERBE])
    affiche = [p for p in calculer("arbre-a-chat-170-cm-multi-niveaux", catalogue())
               if p["cle"] == "complet"][0]["prix"]
    assert abs(total - affiche) < 0.005
```

- [ ] **Step 2 : lancer et observer**

Run: `python3 -m pytest test_panier_formules.py::test_panier_complet_encaisse_le_prix_affiche -v`
Attendu : PASS si le palier a bien été calculé au plein tarif sur la troisième pièce. Un FAIL
signifie que `remise_du_panier()` a compté une remise que Shopify n'applique pas : corriger le
calcul, jamais l'affichage.

- [ ] **Step 3 : commit**

```bash
git add build-theme/verif_panier_storefront.py build-theme/test_panier_formules.py
git commit -m "test(formules): epreuve de panier du palier complet"
```

---

### Task 3 : les trois cartes

**Files:**
- Modify: `build-theme/snippets/ch-formules.liquid` (réécriture du rendu, le bloc de commentaire
  d'en-tête est mis à jour, pas supprimé)
- Test: `build-theme/verif_formules.py` (étendre), `build-theme/test_verif_formules.py` (créer)

**Interfaces:**
- Consomme : `product.metafields.fiche.paliers` (clés `cle`, `nom`, `sous_titre`, `composants`,
  `barre`, `prix`, `economie`, `marge`, `offerts`), le réglage de section `pre_selection`.
- Produit : le markup que les tâches 4 et 7 mesurent. Classes :
  `.ch-formules`, `.ch-formule-carte`, `.ch-formule-bandeau`, `.ch-formule-corps`,
  `.ch-formule-titre`, `.ch-formule-sous`, `.ch-formule-prix`, `.ch-formule-barre`,
  `.ch-formule-just`, `.ch-formule-eco`.

- [ ] **Step 1 : écrire les contrôles de rendu**

Cinq contrôles, un par ligne de Review Focus, sur le HTML servi par le thème d'aperçu :
deux paliers rendent deux cartes alignées sans colonne vide ; un palier sans `barre` ne rend ni
barré ni ligne de justification ; un métachamp absent ne rend aucun bloc et laisse le bouton natif ;
une fiche à variantes réelles garde son menu déroulant ; le titre de carte porte le nombre de pièces
égal à `composants.size`.

- [ ] **Step 2 : lancer et voir échouer**

Run: `SHOPIFY_THEME_ID=<id aperçu> python3 verif_formules.py`
Attendu : FAIL, l'accordéon est encore en place.

- [ ] **Step 3 : réécrire le rendu**

Trois cartes en grille `repeat(3, 1fr)`, 7 px de gouttière, radios dans un `<form>` à
`display: contents` (le garde-fou du 13/09 contre la collision des groupes desktop et mobile reste
indispensable). Le bandeau est plein cadre, la carte sans bandeau porte un bandeau invisible de même
hauteur. La ligne de justification est la somme des `composants[].prix` séparés par ` + `, suivie de
« achetés séparément ». Les lignes de composants, l'accordéon et sa transition `max-height`
disparaissent : plus rien ne change de hauteur au changement de palier, donc le bouton ne fuit plus
sous le doigt. Le menu déroulant des variantes du produit principal, lui, reste rendu sur la carte
sélectionnée.

- [ ] **Step 4 : lancer et voir passer**

Run: `SHOPIFY_THEME_ID=<id aperçu> python3 verif_formules.py` puis `python3 -m pytest test_verif_formules.py -v`
Attendu : PASS sur les deux.

- [ ] **Step 5 : commit**

```bash
git add build-theme/snippets/ch-formules.liquid build-theme/verif_formules.py build-theme/test_verif_formules.py
git commit -m "feat(formules): rendu en trois cartes, accordeon retire"
```

---

### Task 4 : la rangée « Inclus avec votre arbre »

**Files:**
- Modify: `build-theme/snippets/ch-formules.liquid` (rangée ajoutée sous les cartes)
- Modify: `build-theme/paliers.py` (clés de cadeau dans `offerts`)
- Create: `build-theme/cadeaux.py` (table des quatre cadeaux : clé, libellé, montant barré ou
  `None`, canal de remise)
- Test: `build-theme/test_cadeaux.py`

**Interfaces:**
- Consomme : `offerts` du JSON paliers, qui porte aujourd'hui huit clés (`guide`, `visserie`,
  `tenons`, `chevilles`, `boucle`, `sangle`, `deux-planches`, `jouet`).
- Produit : `cadeaux.TUILES`, liste ordonnée de dicts `{cle, libelle, barre, canal}` que le snippet
  rend en quatre tuiles.

- [ ] **Step 1 : écrire le test de la table des cadeaux**

```python
def test_guide_et_livraison_sans_montant():
    par_cle = {t["cle"]: t for t in TUILES}
    assert par_cle["guide"]["barre"] is None        # jamais vendu
    assert par_cle["livraison"]["barre"] is None    # offerte pour tout le monde
    assert par_cle["carte_cadeau"]["barre"] == 20.00
    assert par_cle["jouet"]["barre"] == catalogue()[JOUET]["prix"]

def test_pieces_du_carton_restent_citees():
    # Les six pieces materielles quittent les tuiles mais pas la fiche.
    assert set(PIECES_CARTON) == {"visserie", "tenons", "chevilles", "boucle",
                                  "sangle", "deux-planches"}
```

- [ ] **Step 2 : lancer et voir échouer**

Run: `python3 -m pytest test_cadeaux.py -v`
Attendu : FAIL, `cadeaux.py` n'existe pas.

- [ ] **Step 3 : écrire `cadeaux.py` puis la rangée**

Quatre tuiles sur une ligne à toutes les largeurs : grille `repeat(4, 1fr)`, tuile carrée en
`aspect-ratio`, pastille OFFERT en corps 9 à 390 px et 11 sur bureau, badge `x1`, libellé sur deux
lignes. Le montant du jouet se lit au catalogue (`all_products`), jamais en dur.

**Les six pièces matérielles ne disparaissent pas de la fiche :** elles quittent les tuiles et
passent dans la note sous la rangée, en texte simple, à la suite de la mention des canaux. Appel de
l'exécutant si Raji ne tranche pas : « Guide et carte cadeau envoyés par e-mail, jouet dans votre
colis, visserie et tenons fournis. »

- [ ] **Step 4 : produire les deux visuels manquants**

Guide et jouet ont déjà leur image sur le CDN. Carte cadeau et colis sont à produire via
`03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Design_et_UX/Recette carrousel produit (img2img ChatGPT)`,
fond de tuile `#EFEAE1`, cadrage carré, **PNG** à l'upload. Aucune personne sur l'image.

- [ ] **Step 5 : lancer et voir passer**

Run: `python3 -m pytest test_cadeaux.py -v` puis `SHOPIFY_THEME_ID=<id aperçu> python3 verif_offerts.py`
Attendu : PASS, et quatre tuiles servies sur chacune des 20 fiches.

- [ ] **Step 6 : commit**

```bash
git add build-theme/cadeaux.py build-theme/test_cadeaux.py build-theme/paliers.py build-theme/snippets/ch-formules.liquid
git commit -m "feat(formules): rangee des quatre cadeaux inclus"
```

---

### Task 5 : les 20 € sur la commande suivante

**Files:**
- Create: `build-theme/code_cadeau.py` (création de la règle de réduction par l'Admin API)
- Modify: `build-theme/coherence_legal.py` (mention dans les CGV et la page Aide)
- Test: `build-theme/test_code_cadeau.py`

**Interfaces:**
- Produit : le code et son seuil, consommés par `cadeaux.py` pour le libellé de la tuile.

**Ce que cette tâche règle :** décision n°12, un code de réduction de 20 € sur la commande suivante,
envoyé par e-mail après la commande. Aucune carte cadeau n'est créée, aucun passif n'est engagé tant
que le code n'est pas utilisé. Deux pièges à désamorcer, et c'est tout le travail de la tâche :

1. **Le seuil.** 20 € sur une commande de 62 € sort du plancher de marge. Le code porte donc un
   montant minimal de commande, qui se calcule et ne s'invente pas.
2. **La collision.** Le moteur d'offres tournantes porte déjà « 20 € dès 200 € » en créneau du
   jour 2 (`Plan — moteur d'offres (2026-09-30)`, décision n°3). Deux remises de 20 € qui se
   cumulent sur un même panier doublent la perte : le code doit être non cumulable avec la rotation,
   et son seuil doit différer de 200 € pour que les deux ne se confondent pas à l'écran.

- [ ] **Step 1 : écrire le test du seuil**

```python
def test_le_seuil_du_code_tient_le_plancher():
    # Le code s'applique a la commande SUIVANTE : le pire cas est la commande
    # la moins chere qui peut l'absorber. Le seuil est le plus petit montant
    # pour lequel chaque palier affiche encore une marge >= PLANCHER a -20 EUR.
    cat = catalogue()
    pires = [p for h in paliers.FICHES for p in calculer(h, cat)
             if p["prix"] >= SEUIL_CODE]
    assert pires, "aucun palier n'atteint le seuil, le code ne sert a rien"
    for p in pires:
        cout = p["prix"] / p["marge"]
        assert (p["prix"] - 20.00) / cout >= PLANCHER, p

def test_le_seuil_ne_vaut_pas_celui_de_la_rotation():
    assert SEUIL_CODE != 200.00
```

- [ ] **Step 2 : lancer et voir échouer**

Run: `python3 -m pytest test_code_cadeau.py -v`
Attendu : FAIL, `SEUIL_CODE` n'existe pas.

- [ ] **Step 3 : poser le seuil, créer la règle, écrire la mention**

`SEUIL_CODE` dans `code_cadeau.py`, calculé depuis le relevé de la tâche 1 et non choisi à la main.
La règle de réduction est créée non cumulable avec les remises automatiques de la rotation. Les CGV
et la page Aide disent le seuil, la durée de validité et la non-cumulativité : sans ces trois
lignes, la tuile promet sans cadre.

- [ ] **Step 4 : lancer et voir passer**

Run: `python3 -m pytest test_code_cadeau.py -v` puis `python3 verif_pages_legales.py`
Attendu : PASS sur les deux.

- [ ] **Step 5 : commit**

```bash
git add build-theme/code_cadeau.py build-theme/test_code_cadeau.py build-theme/coherence_legal.py
git commit -m "feat(formules): code de 20 euros sur la commande suivante, seuil et mention legale"
```

---

### Task 6 : pré-sélection au palier du milieu et re-vérification GMC

**Files:**
- Modify: `build-theme/sections/ch-fiche.liquid`, `build-theme/sections/ch-fiche-produit.liquid`
  (défaut du réglage `pre_selection`)
- Test: `build-theme/verif_gmc.py`, `build-theme/test_garde_gmc.py`

**Interfaces:**
- Consomme : le réglage `pre_selection` déjà présent dans le schéma de section.

**Pourquoi :** la décision n°4 du 13/09 pré-sélectionnait le produit seul « jusqu'à validation
GMC », parce qu'un pack pré-coché fait diverger le prix de la fiche du prix du flux. La décision
n°5 du 2026-11-02 renverse ce choix : le prix servi sur la page n'est plus celui du flux Merchant
Center.

- [ ] **Step 1 : écrire le contrôle du prix servi contre le flux**

Le contrôle compare le prix rendu sur la fiche au prix du flux pour les 20 fiches, et exige qu'ils
soient égaux ou que l'écart soit celui d'un pack déclaré.

- [ ] **Step 2 : lancer et voir échouer**

Run: `SHOPIFY_THEME_ID=<id aperçu> python3 verif_gmc.py`
Attendu : FAIL, écart entre le prix de la fiche et le prix du flux.

- [ ] **Step 3 : basculer le défaut, garder le prix du flux**

Décision n°13 : le flux garde le prix du produit seul. Le réglage `pre_selection` passe à `reco`
par défaut, et la carte « 1 pièce » affiche ce prix en clair, non tronqué, pour que l'internaute
venu de Shopping retrouve le chiffre qu'il a cliqué. Le contrôle de la tâche n'exige donc pas
l'égalité avec le prix coché, mais la présence du prix du flux sur la page.

- [ ] **Step 4 : lancer et voir passer**

Run: `SHOPIFY_THEME_ID=<id aperçu> python3 verif_gmc.py` puis `python3 -m pytest test_garde_gmc.py -v`

- [ ] **Step 5 : commit**

```bash
git add build-theme/sections/ch-fiche.liquid build-theme/sections/ch-fiche-produit.liquid build-theme/verif_gmc.py
git commit -m "feat(formules): pre-selection au palier du milieu, flux GMC aligne"
```

---

### Task 7 : mesure mobile et non-régression

**Files:**
- Modify: `build-theme/mesurer_bloc_mobile.py`, `build-theme/verif_poids_mobile.seuils.json`
- Test: `build-theme/test_mesure_formules.py`

- [ ] **Step 1 : écrire le test de mesure**

```python
def test_le_bloc_ne_change_plus_de_hauteur_au_changement_de_palier():
    # L'accordeon faisait descendre le bouton de 49 a 200 px selon la fiche.
    # Sans lignes de composants, l'ecart doit etre nul.
    for fiche in CINQ_FAMILLES:
        avant = hauteur_bloc(fiche, palier="essentiel")
        apres = hauteur_bloc(fiche, palier="complet")
        assert abs(avant - apres) <= 2
```

- [ ] **Step 2 : mesurer sur l'URL réelle du thème d'aperçu**

Run: `SHOPIFY_THEME_ID=<id aperçu> python3 mesurer_bloc_mobile.py`
Attendu : hauteur stable, aucun débordement horizontal, tuile de cadeau à 78 px de côté, libellé sur
deux lignes au plus. Mesure sur l'URL servie, jamais sur un fichier local : un harnais sans les
polices a déjà inventé un débordement de 58 px.

- [ ] **Step 3 : lancer la batterie complète**

Run: `python3 -m pytest test_*.py -q` puis `SHOPIFY_THEME_ID=<id aperçu> python3 verif_fiche.py`
Attendu : PASS partout. Les harnais existants (`verif_prix_formules.py`, `verif_paliers.py`,
`verif_tiroir_lignes.py`, `verif_ajout_panier.py`) doivent passer sans assouplissement : si l'un
d'eux rétrécit pour passer, c'est un harnais qui ne contrôle plus rien.

- [ ] **Step 4 : commit**

```bash
git add build-theme/mesurer_bloc_mobile.py build-theme/test_mesure_formules.py build-theme/verif_poids_mobile.seuils.json
git commit -m "test(formules): mesure mobile 390 et non-regression"
```

---

### Task 8 : push d'aperçu, contrôle, bascule

**Files:**
- Modify: aucun. Cette tâche pousse et contrôle.

- [ ] **Step 1 : pousser sur le thème dupliqué**

Run: `python3 pousser_sections.py --theme <id aperçu> --fichiers snippets/ch-formules.liquid`
Attendu : push accepté par `garde_gmc.py`. Si le changement ne se voit pas, repousser le même
fichier.

- [ ] **Step 2 : contrôler la page servie, pas le fichier poussé**

Run: `SHOPIFY_THEME_ID=<id aperçu> python3 verif_formules.py` puis
`SHOPIFY_THEME_ID=<id aperçu> python3 verif_prix_formules.py`
Attendu : trois cartes et quatre tuiles sur chaque fiche éligible, aucun barré sans sa ligne de
justification, aucun montant sur le guide ni sur la livraison. Contrôle sur la page servie avec le
cookie d'aperçu : `preview_theme_id` en URL laisse lire le thème EN LIGNE, pas celui-là.

- [ ] **Step 3 : faire valider l'aperçu par Raji sur son téléphone**

Aucune bascule avant son GO explicite.

- [ ] **Step 4 : basculer et re-contrôler**

Run: `python3 publier_theme.py --theme <id aperçu>` puis `python3 verif_formules.py` sans
`SHOPIFY_THEME_ID` (donc sur MAIN)
Attendu : la liste des fichiers du thème publié contient tout ce que l'aperçu contenait. Un thème
recopié perd les fichiers ajoutés après sa création : comparer les listes, pas les contenus.

- [ ] **Step 5 : commit**

```bash
git commit --allow-empty -m "chore(formules): bascule du bloc formules v2 apres GO"
```

---

## Ce que ce plan laisse ouvert

Rien qui bloque. Les trois décisions ouvertes à la rédaction ont été tranchées par Raji le
2026-11-02 et sont passées en décisions n°10, 12 et 13.

Deux points restent à surveiller pendant l'exécution, sans arbitrage à demander :

- Le nombre de fiches qui perdent leur troisième carte sous le plancher de 1,75. Le relevé de la
  tâche 1 le dit ; une fiche à deux cartes est un résultat normal, pas un échec à corriger.
- Le libellé exact de la tuile du code (« 20 € sur votre prochaine commande » plus son seuil). Il
  dépend du seuil calculé en tâche 5 et se répercute dans `cadeaux.py`, donc tâche 4 avant tâche 5
  pour le markup, tâche 5 pour le texte final.
