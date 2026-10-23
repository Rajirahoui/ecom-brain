---
type: plan
niche: doudou-peluche
date: 2026-10-23
---

# Pages par variante, méga menu, revue du site : plan d'exécution

> **Pour l'agent :** exécuter avec `superpowers:executing-plans`, tâche par tâche, cases `- [ ]`.

**But :** 27 pages produit (11 imprimés du doudou plat, 16 coloris de l'oie), un méga menu qui montre doudous et bébé, un thème dupliqué revu page par page, puis une bascule unique.

**Architecture :** `donnees/fiches_couleurs.poser_famille` est coupé en deux temps : création des pages neuves en DRAFT, puis bascule (page d'origine, fratrie, publication). Le menu neuf vit dans un menu Shopify séparé (`menu-v2`) que seul le thème dupliqué lit : rien ne bouge en ligne avant la publication.

**Pile :** Python 3 stdlib, Admin API GraphQL 2026-10 (`boutique.graphql`), tests `python3 tests/tous.py`, contrôle navigateur par CDP (`_Scripts/cdp_headless.py`, Chrome de debug port 9222).

**Spec :** `Niches/doudou-peluche/Design, pages par variante, méga menu et revue du site (2026-10-23).md`

## Contraintes globales

- Thème en ligne MAIN 210737529163 : aucune écriture avant la tâche 6. Toute modification de thème va sur le duplicata.
- Avant chaque `themeFilesUpsert` : relire le fichier sur le thème cible et refuser s'il a changé depuis la lecture.
- Zéro tiret cadratin, zéro âge (`\d+ mois|ans`, `3+`, `0-3`), zéro « certific », « EN 71 », « norme », « dès la naissance », zéro « lit, berceau, nuit, dormir, dodo, endormir » sur les fiches bébé.
- SEO : `seo_titre` ≤ 60 caractères, `seo_desc` 120 à 160 ; H1 = titre, mot-clé en tête (« Doudou plat lapin… », « Doudou oie… »).
- Remise 1 + 1 limitée aux collections `doudou` et `peluche` : couvertures, plaids et langes n'y entrent pas (coefficient du 2e sous ×2,5).
- Après toute écriture produit : recompter les ACTIVE (mémoire DSERS).

## Review Focus

1. Page d'origine modifiée avant la bascule (handle renommé, variantes supprimées) : le site en ligne perd 10 imprimés et 15 coloris sans page de remplacement. Test tâche 1.
2. Fratrie posée avant la bascule : pastilles en ligne vers des brouillons, 404. Test tâche 1.
3. Slide de famille montrant un autre imprimé sur une page (Têtes d'ours sur la page Léopard) : description fausse. Test tâche 2.
4. Page oie sans champ prénom : commande impossible à honorer. Test tâche 2 (`templateSuffix == "perso"`).
5. Aperçu du thème servi sans cookie : on audite le thème en ligne en croyant auditer le duplicata. Contrôle `Shopify.theme.id` tâche 5.

---

### Tâche 1 : poser_famille en deux temps

**Fichiers :** modifier `build-theme/donnees/fiches_couleurs.py` ; test `build-theme/tests/test_bebe.py`.

**Interfaces :**
- Produit : `creer_famille(env, famille, transport=None, familles=None, valeurs=None) -> dict[str, str]` (valeur -> id produit, l'origine pour la vedette) ; ne fait aucune mutation sur le produit d'origine et ne pose aucune fratrie.
- Produit : `basculer_famille(env, famille, membres, transport=None, familles=None) -> None` : productUpdate de la vedette, suppression des variantes parties, détachement de leurs photos, fratrie sur tous les membres, nouvelles pages `ACTIVE` + publication boutique en ligne.
- `poser_famille(...)` garde sa signature et son comportement : `basculer_famille(creer_famille(...))` quand `conf["statut"] == "ACTIVE"`, sinon `creer_famille` seul.

- [ ] Test `test_creer_famille_ne_touche_pas_l_origine` : transport factice ; aucun appel ne contient `productUpdate` avec l'id d'origine, ni `productVariantsBulkDelete`, ni `metafieldsSet` ; les `productSet` portent `status: DRAFT`.
- [ ] Test `test_basculer_famille_pose_fratrie_apres_activation` : l'ordre des appels contient `productVariantsBulkDelete` puis `metafieldsSet` (fratrie) puis `publishablePublish` ; chaque nouvelle page reçoit `status: ACTIVE`.
- [ ] Lancer, voir l'échec. Implémenter en déplaçant le code existant, sans réécrire la logique. `python3 tests/tous.py` vert (kawaii, plaids inchangés).
- [ ] Commit `refactor(calinuage): poser_famille en deux temps, creation puis bascule`.

### Tâche 2 : familles doudou plat et oie

**Fichiers :** modifier `build-theme/donnees/fiches_bebe.py` (`doudou_plat(v)`, `oie(v)`, entrées dans `FAMILLES_BEBE` et `VALEURS_BEBE`) ; script `build-theme/donnees/pages_variantes.py` (`--creer`, `--basculer`) ; test `build-theme/tests/test_bebe.py`.

**Interfaces :**
- Consomme : `creer_famille`, `basculer_famille` (tâche 1).
- `FAMILLES_BEBE["doudou-plat-lapin"] = dict(option="Imprimé", vedette="Têtes d'ours", pastilles="Imprimé", gabarit=doudou_plat, slides=[...], fiches=FICHES_BEBE, statut="DRAFT", type="Doudou", format="plat")`.
- `FAMILLES_BEBE["doudou-oie-prenom"] = dict(option="Coloris", vedette="Crème", pastilles="Coloris", gabarit=oie, slides=[...], ..., gabarit_theme="perso")` ; `creer_famille` et `basculer_famille` posent `templateSuffix` quand `gabarit_theme` est présent, origine comprise.
- Slides de famille : seulement celles qui ne montrent aucun imprimé ou coloris précis (à choisir à l'œil dans le carrousel de chaque fiche ; aucune si aucune ne passe).
- Gabarits : titre « Doudou plat lapin {imprimé}, gaze de coton » et « Doudou oie personnalisé {coloris}, prénom brodé » ; seo_titre, seo_desc, accroche, puces et histoire nomment la valeur ; matière et dimensions du relevé `_donnees/bebe-2026-10-23.json` seulement.

- [ ] Test `test_familles_doudou_plat_et_oie_conformes` : 11 et 16 valeurs, handles uniques, règles de copy des contraintes globales, H1 commence par « Doudou plat lapin » ou « Doudou oie », la valeur figure dans titre, seo_titre et accroche.
- [ ] Test `test_oie_gabarit_perso` : `FAMILLES_BEBE["doudou-oie-prenom"]["gabarit_theme"] == "perso"`.
- [ ] Implémenter, tests verts.
- [ ] `python3 donnees/pages_variantes.py --creer` : 10 + 15 produits DRAFT ; relire par l'API : photo maison en première image, aucune photo AliExpress, statut DRAFT, origine inchangée (11 et 16 variantes).
- [ ] Tableau des 25 produits à relier ajouté à `DSERS, fiches du 23-10 à relier.md`. Commit.

### Tâche 3 : collections bébé et menu-v2

**Fichiers :** modifier `build-theme/donnees/catalogue.py` (trois collections) et `build-theme/donnees/navigation.py` (`menu-v2`) ; test `build-theme/tests/test_donnees.py`.

**Interfaces :**
- Collections automatiques `couverture-doudou` (type = Couverture), `plaid-bebe` (type = Plaid), `lange-bebe` (type = Lange) ; titre, `seo`, `cl.intro` écrits après relevé Ubersuggest (FR, sans accents).
- Menu `menu-v2` : Peluches (colonnes actuelles sans collections vides) ; Doudous : Doudou plat, Doudou oie personnalisé, Couverture doudou, Doudou personnalisé, puis « Par animal » sans collections vides ; Bébé : Plaid bébé, Lange, Coffret naissance ; Cadeau de naissance ; Conseils.
- Une collection à 0 produit publié n'entre jamais dans `menu-v2`.

- [ ] Test `test_menu_v2_sans_collection_vide` : sur une table de comptes factice, aucune entrée à 0.
- [ ] Test `test_menu_v2_colonne_bebe` : la colonne Bébé contient plaid-bebe et lange-bebe ; Doudous contient doudou-plat, couverture-doudou.
- [ ] Implémenter, poser (collections + `menu-v2`), relire. `main-menu` intact. Commit.

### Tâche 4 : thème dupliqué

- [ ] `themeDuplicate` de 210737529163 nommé « Calinuage v3 · pages variantes » ; attendre la fin de la copie (mémoire : asynchrone) et comparer la LISTE des fichiers avec MAIN.
- [ ] Écrire l'id dans `build-theme/theme/.theme_id` (corrige le pointeur périmé).
- [ ] Sur le duplicata : `sections/header-group.json` lit `menu-v2` ; colonne Bébé rendue par le méga menu (adapter `snippets/cl-mega-menu.liquid` seulement si trois colonnes ne passent pas) ; bloc « À découvrir aussi » corrigé (doublon et flèches, cause cherchée dans `cl-collection.liquid`).
- [ ] Commit des fichiers recopiés du duplicata.

### Tâche 5 : revue complète du site sur le duplicata

- [ ] Harnais CDP : cookie d'aperçu posé, `Shopify.theme.id` contrôlé sur chaque page.
- [ ] Pages : accueil, `/collections/peluche`, une collection animal, `/collections/doudou`, `doudou-personnalise`, `plaid-bebe`, `cadeau-naissance`, `coffret-naissance`, une fiche peluche avec fratrie, une fiche à tailles, le doudou plat, l'oie, une couverture, un plaid, le trio, panier, recherche, `/blogs/conseils`, un article, une page légale, 404, menu ouvert ; à 390 px et 1440 px.
- [ ] Par page : débordement horizontal (`scrollWidth > clientWidth`), éléments superposés aux CTA (hit-test), images cassées, liens en 404, texte tronqué ; capture et lecture à l'œil.
- [ ] Défauts corrigés sur le duplicata, page recontrôlée. Liste des défauts et corrections tenue dans ce fichier.

### Tâche 6 : bascule

- [ ] `python3 donnees/pages_variantes.py --basculer`.
- [ ] `themePublish` du duplicata ; ancienne MAIN gardée en retour arrière.
- [ ] Contrôle : ACTIVE recomptés (66 + 25 = 91), zéro photo AliExpress, les 27 pages en 200 au navigateur, pastilles et 1 + 1 sur deux pages sœurs, champ prénom présent sur l'oie, menu Bébé visible.
- [ ] Revue au navigateur des pages neuves (390 et 1440). Ligne au `📜 Journal sessions.md` et à `_index.md`. Commit.
