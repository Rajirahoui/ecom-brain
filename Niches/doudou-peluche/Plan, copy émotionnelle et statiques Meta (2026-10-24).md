---
type: plan
niche: doudou-peluche
date: 2026-10-24
---

# Copy émotionnelle des fiches et statiques Meta : plan d'exécution

> **Pour l'agent :** exécuter avec `superpowers:executing-plans`, tâche par tâche, cases `- [ ]`.

**But :** les puces et les cartes « Pourquoi » des 105 pages produit vendent une émotion au lieu de décrire l'objet ; trois statiques Meta testent les trois angles.

**Architecture :** la copy vit dans les gabarits Python (`donnees/fiches_couleurs.py`, `fiches_nouvelles.py`, `fiches_bebe.py`, `fiches_peluches.py`) et arrive sur Shopify dans les métachamps `cal.benefices` et `cal.pourquoi`, rendus par `theme/sections/cl-produit.liquid`. Un nouveau publieur n'écrit **que ces deux métachamps** : `poser_fiche` est interdit ici, il supprime les médias absents de `f["photos"]` (les carrousels maison) et repose `statut: DRAFT` sur des fiches que Raji a mises en ligne le 24/10.

**Pile :** Python 3 stdlib, Admin API GraphQL via `boutique.graphql`, tests `python3 tests/tous.py`, tout dans `Niches/doudou-peluche/build-theme/`.

**Spec :** décisions de Raji du 24/10 dans cette session : analyse validée, trois angles retenus, ton validé au 3e essai, méthode des trois pourquoi.

## Contraintes globales

- **Méthode des trois pourquoi (Raji, 24/10)** : pour chaque puce, demander « pourquoi ? » trois fois et écrire la réponse au 3e. Exemple : longs bras → câlin autour du cou → l'enfant se sent tenu → le parent voit son cadeau devenir un refuge.
- **Ton validé (3e essai)** : on parle au parent qui offre et on montre la scène qu'il va vivre. Modèles validés : singe rouge « Vous verrez ses yeux briller dès le papier déchiré », « Ses bras autour du cou, et votre loulou ne le lâche plus », « Son jumeau chez mamie : son meilleur ami n'est jamais loin » ; doudou plat lapin « Doudou oublié, soirée de larmes ? Son jumeau l'attend à la maison », « Son odeur, sa douceur : c'est là qu'il se sent chez lui », « Le tout premier ami, celui qu'on garde toute une vie ». Ces modèles dépassent 38 caractères : les resserrer sans perdre la scène.
- **Puce ≤ 38 caractères** (une ligne à 390 px, test existant `test_fiches_peluches_23_copy_et_coefficient`). 3 puces, 3 cartes.
- **Aucune spec dans une puce ni dans un titre de carte** : pas de chiffre en tête, pas de `cm`, `%`, « coloris », « imprimés », « au choix ». Les specs restent dans `details` (accordéon Détails) ; un fait retiré d'une puce doit déjà y figurer, sinon il y est ajouté.
- **Angles par type** : peluches = le cadeau adopté en tête, rituel du soir et double en soutien ; doudous plats et oie au prénom = en double en tête, cadeau en soutien ; couverture, plaid, lange = cadeau de naissance seul.
- **« En double » (jumeau, jumelle, 5 € de moins) seulement dans le périmètre de la remise 1 + 1** : collections doudou et peluche (`theme/snippets/cl-formule.liquid` l. 14). Jamais sur couverture, plaid, lange.
- **Bébé** (formats doudou-plat, perso, lange, plaid, couverture) : jamais `lit|berceau|nuit|dormir|dodo|endormir|soir` (règle de couchage, test existant `tests/test_bebe.py` l. 318).
- Zéro tiret cadratin ; zéro âge (`\d+ mois|ans`, `3+`) ; zéro « certific », « EN 71 », « norme », « dès la naissance », « sécurité » ; aucun superlatif chiffré, aucun avis, aucune promesse que le produit ne tient pas.
- Une page déclinée ne parle que de sa couleur ou de son animal : jamais « quatre coloris », « sept coloris ».

## Points de vigilance

1. Page déclinée qui hérite d'une puce de famille (« Quatre coloris rigolos » sur le singe rouge) : le test de la tâche 2 la refuse.
2. Gabarit qui interpole la valeur (`f"Imprimé {a}"`) : la valeur ne doit pas réintroduire une spec ni dépasser 38 caractères (« Arc-en-ciel gris »).
3. Handle introuvable au moment de publier : le publieur s'arrête, il ne crée rien.
4. Statut ou nombre de médias qui bouge pendant la publication : relevé avant/après, toute différence arrête la tâche.
5. Statique dont l'image de base montre une femme, ou le visage d'un garçon trop proche d'un vrai enfant identifiable : relire chaque visuel à l'œil.

---

### Tâche 1 : méthode et BRIEF

**Fichiers :** `Niches/doudou-peluche/BRIEF NICHE.md` § 1, § 3, § 8 ; `02_CERVEAU_CREATION_ET_CONVERSION/Copywriting_Usine/Page produit (template).md` (encart règle Raji du 28/08) ; mémoire `feedback` neuve.

- [ ] § 1 : ajouter en tête le persona du pivot du 20/10 (les proches qui offrent à un enfant de 3 à 12 ans), garder l'ancien pour la ligne bébé.
- [ ] § 3 : remplacer l'angle mort (« prouvé sûr ») par les trois angles et la table de répartition ci-dessus.
- [ ] § 8 et gabarit Page produit : règle des trois pourquoi, avec l'exemple du singe.
- [ ] Mémoire `copy-trois-pourquoi.md` + ligne dans `MEMORY.md`.
- [ ] Commit `docs(calinuage): angles du 24/10 et methode des trois pourquoi`.

### Tâche 2 : test de copy sur les 105 pages

**Fichiers :** `tests/test_donnees.py`.

**Produit :** `pages_publiees() -> list[tuple[str, str, dict]]` dans `donnees/fiches_couleurs.py` : `(handle, format, fiche)` pour chaque page en ligne, soit les familles de `fc.FAMILLES` (36), `fn.FAMILLES_NOUV` (22), `fb.FAMILLES_BEBE` (37) via `fiche(fam, v, familles)`, plus les 10 fiches seules (`lapin-grognon`, `westie-42`, `requin`, `loup-17`, `girafe`, `tortue`, `herisson`, `avocat`, `ours-coeur`, `lange-oursons`) lues dans leur catalogue. Le format vient de `familles[fam].get("format", "peluche")` ou `f.get("format", "peluche")`.

- [ ] Test `test_copy_emotionnelle_toutes_pages` : `len(pages_publiees()) == 105`, handles uniques ; pour chaque page : 3 puces ≤ 38 caractères, 3 cartes ; aucune puce ni titre de carte ne matche `^\d|\d\s*cm|%|coloris|imprimés|au choix` ; aucune puce ne matche `\b(quatre|cinq|sept|onze|seize|\d+)\s+(coloris|couleurs|animaux|imprimés|dinosaures)` ; format bébé → aucun `lit|berceau|nuit|dormir|dodo|endormir|soir` dans puces et cartes ; format `lange`, `plaid`, `couverture` → aucun `double|jumeau|jumelle|5 €` ; contraintes globales de vocabulaire sur tout le texte.
- [ ] Lancer `python3 tests/tous.py` : ce test échoue (copy actuelle), les autres restent verts.
- [ ] Commit `test(calinuage): copy emotionnelle exigee sur les 105 pages`.

### Tâche 3 : réécriture peluches

**Fichiers :** gabarits de `donnees/fiches_couleurs.py` (8 familles), `donnees/fiches_nouvelles.py` (5 familles + girafe, tortue, hérisson, avocat, ours cœur), `donnees/fiches_peluches.py` (lapin-grognon, westie-42, requin, loup-17).

- [ ] Réécrire `benefices` et `pourquoi` (titre + 3 cartes) de chaque gabarit selon les contraintes globales ; `accroche`, `histoire`, `details` intacts sauf fait à rapatrier dans `details`.
- [ ] Les tests de copy des peluches passent (le test de la tâche 2 reste rouge sur le bébé seulement).
- [ ] Tableau avant/après des 23 gabarits peluche montré à Raji, une question (AskUserQuestion) : GO ou phrases à corriger. Rien n'est publié avant.
- [ ] Commit `feat(calinuage): copy emotionnelle des peluches`.

### Tâche 4 : réécriture bébé

**Fichiers :** `donnees/fiches_bebe.py` (gabarits couverture, plaid, doudou_plat, oie ; fiche lange-oursons ; entrées vedettes de `FICHES_BEBE`).

- [ ] Même travail, angles bébé ; `python3 tests/tous.py` entièrement vert.
- [ ] Tableau avant/après des 5 gabarits bébé montré à Raji, une question.
- [ ] Commit `feat(calinuage): copy emotionnelle des fiches bebe`.

### Tâche 5 : publieur de copy et publication

**Fichiers :** créer `outils/poser_copy.py` ; test dans `tests/test_donnees.py`.

**Produit :** `entrees(pid: str, f: dict) -> list[dict]` (deux `MetafieldsSetInput` : `cal.benefices` en `list.single_line_text_field`, `cal.pourquoi` en `json`, valeurs comme `fiches_couleurs.metachamps`) ; `poser_copy(env, transport=None, ecrire=False)` : résout chaque handle de `pages_publiees()` par `productByIdentifier`, relève statut et nombre de médias, envoie `metafieldsSet` par lots de 25 seulement si `ecrire`, relit et compare. Ligne de commande : sans argument = à blanc (liste les pages et les puces), `--ecrire` = publie.

- [ ] Test `test_poser_copy_ne_touche_que_deux_metachamps` : transport factice qui enregistre les requêtes ; après `poser_copy(..., ecrire=True)` sur deux pages factices, aucune requête ne contient `productUpdate`, `fileDelete`, `fileUpdate`, `status` ni `productSet` ; les seules clés écrites sont `benefices` et `pourquoi`. Second cas : handle introuvable → `SystemExit` avant toute écriture.
- [ ] Rouge, puis implémentation, puis vert.
- [ ] À blanc sur la vraie boutique : 105 pages résolues, zéro introuvable.
- [ ] `--ecrire` ; relecture : les 105 pages portent les nouvelles puces, statuts et nombres de médias identiques au relevé d'avant, nombre de produits ACTIVE inchangé.
- [ ] Contrôle visuel d'une page de chaque type à 390 px (puces sur une ligne) par `_Scripts/cdp_headless.py`.
- [ ] Commit `feat(calinuage): publieur de copy limite aux metachamps, 105 pages publiees`.

### Tâche 6 : trois statiques Meta

**Fichiers :** créer `Niches/doudou-peluche/statiques/` (images de base, rendus 1080 × 1350, `README.md` avec le texte de chaque pub).

- [ ] « Ses yeux. Ce moment. » (cadeau) sur une image enfant existante (`assets/*/02-enfant.png`) ; « Bonne nuit, loulou. » (rituel) sur `assets/westie-42/06-nuit.png` ; « Jamais sans lui. » (double) : une image neuve de deux doudous plats lapin identiques, générée par `carrousel_peluches.py` avec une référence du site (mémoire « toujours avec une référence »), sans texte.
- [ ] Texte posé par code, jamais par le modèle : titre seul de 2 à 3 mots, gros, pas de logo, pas de remise, pas d'urgence.
- [ ] Contrôle à l'œil des trois : aucune femme, produit fidèle, texte exact.
- [ ] Montrer les trois à Raji. Aucune pub n'est créée ni lancée.
- [ ] Commit `feat(calinuage): trois statiques Meta, une par angle`.

### Fin

- [ ] `python3 tests/tous.py` vert.
- [ ] Ligne au `📜 Journal sessions.md` et `etape_suivante` de `Niches/doudou-peluche/_index.md`.
