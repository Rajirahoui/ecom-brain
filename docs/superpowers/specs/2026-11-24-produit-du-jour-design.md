---
type: design
niche: "Tabouret de bar"
etape: "6 build + 7a passe SEO (publication quotidienne)"
created: 2026-11-24
statut: "approuvé par Raji le 2026-11-24"
---

# Design — un produit par jour après l'article du robot blog

## Intention

Raji (2026-11-24) : chaque jour, juste après l'article du robot blog, le robot met en ligne **un** produit en brouillon dont le carrousel est déjà fait. Avant de le publier, il vérifie que le SEO et la description sont bons, que le produit va dans la bonne collection, et il refait le maillage interne selon l'endroit où le produit arrive. S'il n'y a aucun brouillon prêt, il ne fait rien. Un seul produit par jour.

Les brouillons forment la file : Raji y met les produits qu'il veut voir publiés.

Son message vaut feu vert permanent pour passer un brouillon par jour en ACTIF. Sans ce feu vert, l'invariant Shopify « ACTIVE après SHIP GATE et GO de Raji » s'appliquerait à chaque produit.

## Constat du 2026-11-24

- 30 brouillons sur Shopify, tous avec 12 images (B1 à B10, N1 à N20 de `assets/carrousels/_production-v2.md`), soit 30 jours de file.
- 20 sur 30 ratent `tb_descriptions_seo.controler` : 135 à 217 mots (220 minimum), 3 `<strong>` (4 minimum), sémantique de la collection absente.
- 5 brouillons gardent 2 ou 3 tags de collection sur Shopify. Publiés tels quels, ils apparaîtraient dans plusieurs collections, contre la règle « une fiche = une collection » (15/11).
- `/collections/<h>/products.json` répond 429 à notre IP depuis le 22-11. La page HTML `/collections/<h>` répond 200 à curl sans faux User-Agent.

## Objectifs

- Un produit par jour au plus, publié après l'article du jour. Aucun rattrapage d'un jour manqué.
- Pour chaque produit publié :
  - la description passe le contrôle SEO, avec ou sans la phrase du produit suivant ;
  - le produit est rangé dans une seule collection, celle que porte son titre ;
  - la chaîne de liens de cette collection est à jour.
- Aucun brouillon prêt : rien n'est publié et le robot le note.

## Hors périmètre

- Les copies de la fiche dans d'autres collections (règle du 14/11, 2 à 3 copies par produit). Pas demandé : à faire plus tard, à la demande.
- Un lien vers le nouveau produit depuis l'article du jour.
- Changer le prix provisoire : tous les produits actifs le portent déjà.

## Anti-objectifs

- Publier un produit dont la description rate le contrôle.
- Publier un produit qui se retrouve dans deux collections.
- Toucher aux puces d'une fiche (règle du 18/11).
- Publier deux produits le même jour.

## Approches

1. **Retenue : étape 12 de la recette et script orchestrateur.** `_Scripts/tb_produit_du_jour.py` fait la partie mécanique : choix, contrôle, tags, activation, maillage, vérification, registre. La session Claude du robot réécrit la description quand le contrôle échoue.
2. Script seul, sans réécriture : il ne sait pas écrire de copy, donc 20 brouillons sur 30 ne partiraient jamais. Écartée.
3. Réécrire tout de suite les 20 descriptions, puis un script seul : chaque brouillon ajouté plus tard devrait quand même être contrôlé et corrigé. Écartée comme solution unique. Rien n'empêche de réécrire plus tôt.

## Décisions de Raji

- **Ordre de publication : A** (2026-11-24). On publie d'abord le brouillon dont la collection a le moins de produits actifs. À égalité, on suit l'ordre du registre `_production-v2.md` (B1 → B10, puis N1 → N20, puis la suite).
- Le robot vérifie la collection. Il ne la change pas : elle est fixée par le titre (règle du 15/11).

## Déroulé (étape 12 de `Niches/tabouret-de-bar/blog/Recette robot blog.md`)

1. **Garde-fou** : `tb_produit_du_jour.py etat` lit `Niches/tabouret-de-bar/blog/produits-du-jour.json`. Si une ligne existe à la date du jour, le robot s'arrête.
2. **Choix** : `tb_produit_du_jour.py choisir`. Un brouillon est éligible s'il réunit toutes ces conditions :
   - statut DRAFT sur Shopify ;
   - 12 médias ou plus ;
   - une fiche `fiches-produits/<slug>.json` dont le `carrousel` finit par `-v2` ;
   - une collection mère (1er tag) présente dans le menu ;
   - un titre qui porte le mot de cette collection.
   Le robot affiche le brouillon choisi et ses erreurs de contrôle. S'il n'y a aucun éligible, le registre reçoit une ligne « rien » et le robot s'arrête.
3. **Description** : en cas d'erreurs, Claude réécrit `description_html` dans la fiche JSON.
   - Base : persona, verbatims, sémantique de la collection, skill `copywriting`.
   - Puces intactes. Le repère du produit suivant est conservé.
   - Contrôles : `copy-qa-voice` (0 signal), jeu des devinettes, puis `choisir` ou `controler <slug>` jusqu'à 0 erreur.
4. **Publication** : `tb_produit_du_jour.py publier <slug>`.
   - Refuse si une publication existe déjà aujourd'hui ou si le contrôle échoue.
   - `tb_produits.traiter` réaligne les tags (une seule collection) et la description, en gardant le statut DRAFT.
   - Puis : ACTIVE et publication sur la boutique en ligne.
5. **Maillage** : ordre réel de la collection lu dans la page HTML `/collections/<h>`, puis envoi de la description rendue de chaque produit de cette collection. Chacun lie son suivant ; le dernier ne lie que la collection.
6. **Vérification** :
   - la fiche répond 200 ;
   - son seul tag de collection est sa mère ;
   - la page de la collection la contient ;
   - chaque description de la collection a ses liens attendus.
7. **Trace** : une ligne dans `produits-du-jour.json`, dans `📜 Journal sessions` et dans le `_index.md` de la niche.

## Laissé au constructeur

- La lecture HTML de l'ordre doit gérer la pagination de la collection (`?page=N`) et ignorer les liens produit hors grille (en-tête, recommandations).
- Si l'ordre lu par la page HTML diverge de l'ancien lecteur `products.json` quand celui-ci répondra de nouveau, c'est la grille affichée qui fait foi.
- Le rendez-vous quotidien du robot vit dans une session Claude du PC (cron de session). Son texte doit mener jusqu'à l'étape 12.
