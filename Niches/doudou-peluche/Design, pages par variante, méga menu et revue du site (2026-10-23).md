---
type: design
niche: doudou-peluche
date: 2026-10-23
---

# Pages par variante, méga menu, revue du site : design

## Pourquoi

Le SEO. Une page par imprimé ou coloris se classe sur sa propre requête (« doudou lapin léopard », « doudou oie vert sapin ») ; onze imprimés sur une seule page n'en classent aucun. Les doudous et les plaids doivent aussi se voir depuis le menu, au lieu d'être cachés derrière des collections vides. Raji a relevé des défauts de mise en page (bloc « À découvrir aussi » : deux fois « Cadeau de naissance garçon », flèches mal placées) : on passe tout le site au peigne fin avant publication.

## Décisions de Raji (23/10)

1. **Découpage** : doudou plat lapin (11 imprimés) et doudou oie personnalisé (16 coloris), une page par valeur. Les tailles restent un choix sur la page.
2. **Bascule** : les nouvelles pages sont créées en brouillon. Elles passent en ligne, et les variantes quittent la page d'origine, au moment où le thème dupliqué est publié.
3. **Méga menu** : colonne Doudous (Doudou plat, Doudou oie personnalisé, Couverture doudou, Doudou personnalisé) et nouvelle colonne Bébé (Plaid bébé, Lange). Les collections manquantes sont créées, les collections vides sortent du menu.
4. **Publication** : Claude publie le thème dupliqué lui-même quand le scroll complet, ordinateur et téléphone, ne montre plus aucun défaut.

## Ce qu'on construit

**Pages par variante** : la machine existante `donnees/fiches_couleurs.py` (`poser_famille`), déjà utilisée pour les kawaii et les plaids. La page d'origine garde la valeur vedette (Têtes d'ours, Crème), son URL et son mapping DSERS ; chaque autre valeur devient un produit neuf. Par page :
- titre et H1 avec le mot-clé en tête et la valeur (« Doudou plat lapin léopard, gaze de coton ») ;
- titre SEO et méta description propres à la valeur ;
- photo maison de la variante en première image (générée aujourd'hui), puis seulement les slides de famille qui ne montrent pas un autre imprimé ;
- accroche, puces et texte qui nomment l'imprimé ou le coloris ;
- pastilles vers les pages sœurs (métachamp `cal.fratrie`), et 1 + 1 sur les sœurs.

**Méga menu** : collections `couverture-doudou`, `plaid-bebe`, `lange-bebe` créées si absentes, en automatique sur le type produit. Mots-clés vérifiés à Ubersuggest avant de figer titres et intro.

**Thème dupliqué** : copie de MAIN 210737529163. Les corrections de mise en page s'y font, jamais sur MAIN.

**Revue du site** : chaque type de page (accueil, collections, fiches peluche, doudou, perso, bébé, trio, panier, blog, pages légales, recherche, 404) à 390 px et 1440 px, dans un vrai navigateur, sur l'aperçu du thème dupliqué. Défauts relevés, corrigés, recontrôlés.

## Bascule (dans l'ordre)

1. Nouvelles pages ACTIVE et publiées sur la boutique en ligne.
2. Variantes retirées de la page d'origine, fratrie posée.
3. Thème dupliqué publié.
4. Contrôle : nombre de produits ACTIVE, zéro photo AliExpress, pages sœurs en 200.

## Non-objectifs

- Pas de page par taille.
- Pas de nouvelle génération d'images au-delà des 25 déjà faites, sauf slide de famille manquante.
- Pas de refonte graphique : on corrige la disposition, on ne redessine pas.

## Ce qui reste à faire par Raji

Relier les 25 nouveaux produits dans DSERS (même produit fournisseur, variante = l'imprimé ou le coloris). Le tableau sera ajouté à `DSERS, fiches du 23-10 à relier.md`.
