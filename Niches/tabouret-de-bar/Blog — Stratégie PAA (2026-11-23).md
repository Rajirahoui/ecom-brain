---
type: seo
niche: "Tabouret de bar"
etape: "9 lancement (organique Google)"
page: "Blog « Actualités » (/blogs/actualites)"
created: 2026-11-23
updated: 2026-11-23
statut: "stratégie à valider par Raji — aucun article écrit"
tags: [tabouret-de-bar, seo, blog, paa]
---

# Blog — stratégie PAA (Google France)

> **Ce que c'est** : la liste des articles du blog, tirée des « Autres questions » (PAA) que Google France affiche sur nos sujets, avec leur ordre de publication et la page de la boutique vers laquelle chacun envoie.
>
> **État de la boutique au 2026-11-23** : vitrine ouverte, 131 produits actifs, 59 collections, blog « Actualités » créé et vide (0 article). Aucun risque de doublon entre articles pour l'instant.
>
> **Données** : `blog/_donnees-paa-2026-11-23/` (relevé brut `paa.json`, liste triée `questions.csv`, scripts).

## 1. La méthode

Source : formation La Meute, module Blogs, leçons 4 (« Trouver des sujets d'article ») et 9 (« Les PAA, une technique sous-cotée »).

- **Une PAA = un article.** Les questions viennent des données de Google : elles sont réellement tapées, et Google les juge liées au sujet.
- **L'entonnoir** : d'abord les PAA. Quand elles sont toutes traitées, les suggestions Google, puis les questions SEMrush, puis les idées d'IA. Ce document couvre la première marche.
- **Le but** : prendre la place du site qui répond aujourd'hui dans le bloc PAA. On note donc qui tient chaque question (colonne « Tient la place »).
- **Le relais vers la vente** : chaque article met en avant 1 ou 2 vrais produits et envoie vers une collection. Le trafic et le temps passé sur l'article renforcent la page liée.

### Comment le relevé a été fait

- Google France (`google.fr`, `hl=fr`, `gl=fr`), Chrome dédié, le 2026-11-23.
- **Sur « tabouret de bar » seul, Google France n'affiche pas de bloc PAA** : seulement Shopping et l'aperçu IA. On est donc parti de 46 requêtes en forme de question (hauteur, choix, matières, entretien, déco, usage, prix).
- Sur chaque page, les questions ont été cliquées une à une pour en faire apparaître d'autres, 14 clics par page : c'est la « technique de l'infini » de la leçon 9.
- Le relevé du 2026-11-11 (`04_CERVEAU_NICHE_ET_SOURCING/Recherches/_donnees-semantique-tabouret-2026-11-11/google_paa.json`) n'a pas été repris. Il mélangeait les vraies PAA avec des questions lues dans les extraits de résultats (peinture, linge, canapé…).

### Le tri

1. **Hors sujet retiré** : une question qui ne parle ni de tabouret, ni de chaise de bar, ni de bar, d'îlot ou de comptoir.
2. **Doublons fusionnés** : même question, autre tournure (« bar de 90cm » et « bar de 90 cm »). Pour les hauteurs, une question par hauteur de plan, parce que la réponse change (65 cm d'assise sous un plan de 90 cm, 75 à 80 cm sous un bar de 105 à 110 cm).
3. **Déjà en titre sur une collection** : 406 questions sont déjà posées en H2, H3 ou FAQ sur les 58 collections et l'accueil. Si une PAA y figure, l'article va plus loin que la section de la collection et envoie vers elle. Il ne la répète pas.
4. **Ordre de priorité** : d'abord les questions que Google affiche sur le plus de recherches, puis celles qui ont un volume SEMrush connu (onglet Blog du tableur du 2026-11-02), puis celles tenues aujourd'hui par de petits sites plutôt que par Leroy Merlin ou IKEA.

## 2. Le format d'un article

Le format déjà en place sur Le Sac Chat (`Personal-AI-Wiki/07-AI-Prompts-and-Workflows/Blog-SEO-Creation-Workflow.md` et `Personal-AI-Wiki/04-Content-and-SEO/Le-Sac-Chat-Blog-Editorial-Spec.md`), avec les règles du store tabouret :

- **H1 = la question PAA**, reformulée seulement si elle ne porte pas le mot-clé.
- **« tabouret de bar » dans chaque Hn, du H1 au H4**, accordé ou coupé (« tabourets de bar », « tabouret haut de bar »), sans commencer tous les H2 par le mot-clé suivi de deux-points.
- **Intro de 80 mots au plus**, qui donne la réponse dès la première phrase. Environ 6 H2 centrés sur la question du H1. FAQ finale de 5 vraies questions d'acheteurs (on peut y mettre les PAA voisines trop proches pour mériter leur propre article).
- **1 ou 2 vrais produits** de la boutique, placés juste après l'intro : image, alt, bénéfice court, bouton.
- **3 liens cliquables au plus**, boutons produits compris. Le lien principal est dans l'intro, vers la collection la plus proche de la question (colonne « Lien »).
- **`<strong>`** utiles au SEO : 2 ou 3 par grande section, bien répartis.
- Aucune section « Sources » visible, pas de tiret long, pas de lien TikTok.
- Couleurs de la boutique (celles de Maison Pavane depuis le 17/11) : liens et encadrés « Conseil » en `#281C12`, fond des encadrés `#F3EFEB`.
- **Image principale** générée pour l'article, sans visage visible, avec un tabouret qui ressemble au vrai produit mis en avant.
- **Jeu des devinettes** passé sur chaque texte avant publication (mot-clé « tabouret de bar » caché sous toutes ses coupures).
- Publication directe sur le blog « Actualités », sans date programmée. Indexation demandée dans la Search Console le jour même.

## 3. Les articles, par famille

_(liste en cours de remplissage à partir du relevé)_

## 4. Ordre de publication et rythme

_(à remplir)_

## 5. Suivi

| Délai | Geste |
|---|---|
| J+0 à J+3 | Vérifier l'indexation, la demander dans la Search Console |
| J+7 à J+14 | Attendre les premières impressions, ne rien modifier |
| J+30 | Première lecture Search Console : la question apparaît-elle, à quelle position ? |
| J+60 à J+90 | Décider : enrichir, fusionner ou laisser |
