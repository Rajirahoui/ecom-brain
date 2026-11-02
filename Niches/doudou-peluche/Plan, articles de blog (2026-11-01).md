---
type: plan
niche: doudou-peluche
marque: Calinuage
etape: 7a
date: 2026-11-01
statut: exécuté le 2026-11-01 ; resserré et programmé le soir même
cible: 6 articles de /blogs/conseils à la norme La Meute
---

# Plan, articles de blog Calinuage (2026-11-01)

Lié : [[BRIEF NICHE]]

Norme transverse : `01_CERVEAU_INTENTION_ET_VEILLE/Referencement_Semantique/Recette article de blog (norme La Meute)`.
Carte des requêtes : `SEO menu et collections`. Gabarit de référence (autre store) : `Niches/arbre-a-chat/Gabarit — article de blog (base 2026-09-09)`.

## État relevé le 2026-11-01

| Fait | Mesure |
|---|---|
| Articles dans `conseils` | 6 : 1 publié, 5 en brouillon |
| `choisir-premier-doudou` (publié) | 153 mots, et il interdit les modèles marqués « ne convient pas aux moins de 3 ans » : contredit le pivot du 20/10 (catalogue de peluches marquées 3+) |
| 5 brouillons | `<p>Article en cours de rédaction.</p>`, 37 octets |
| `cl-article.liquid` | 45 lignes : ni sommaire, ni encarts, ni FAQPage, ni date de mise à jour. Auteur rendu nulle part, et il vaut « L'équipe Calinuage » (règle 4 de la norme : prénom + nom) |
| Métachamps d'article | aucun. `cl-meta` lit `page_description`, donc les champs SEO Shopify suffisent, rien à patcher côté meta |
| Thème MAIN | `Calinuage v3 · pages variantes` (210815746379) |
| Catalogue mobilisable | 80 produits ACTIVE : peluches 19,90 à 44,90 €, couvertures doudou 76 x 76 cm, doudou plat gaze de coton, lange mousseline, plaids tricotés, doudous oie personnalisés brodés |

## Décisions de Raji (2026-11-01)

1. **Lot : les 6 existants.** Les 5 brouillons sont remplis, le publié est réécrit à la norme avec le pivot du 20/10 appliqué.
2. **Le gabarit est patché** : sommaire auto, encarts, FAQPage, auteur « Raji R. », date de mise à jour.
3. **PAA récoltées à la vraie SERP** par `_Scripts/paa_google.py`, sortie `_donnees/paa/paa-2026-11-01.json`. Les questions entrent verbatim.

Publication : directe derrière le gate automatique, Raji relit en ligne (règle du 28/10). Un article ne part que si le gate passe.

## Phase 1 : gabarit (étape bloquante)

Fichiers : `build-theme/theme/sections/cl-article.liquid`, `assets/calinuage.css`, `assets/calinuage.js`. Relire le fichier **en ligne** avant de patcher (un thème recopié perd les fichiers ajoutés après, et une session parallèle peut avoir poussé).

| Ajout | Détail |
|---|---|
| Signature | « Par {{ article.author }} · Publié le … · Mis à jour le … · N min de lecture ». « Mis à jour » n'apparaît que si le jour diffère |
| Sommaire | `<div class="cl-toc">` vide dans le corps, rempli en JS depuis les `h2` de `.cl-texte-seo` (ancres `#s1`…). Aucun Hn dans l'encart |
| Encarts | `.cl-rep` (réponse rapide), `.cl-ret` (à retenir), `.cl-enc` (point isolé) : fond `#EAF3FA`, filet `#3D6A8E`, titre 13 px capitales 800. Palette existante, aucun jeton nouveau |
| Tableaux et figures | tableau enveloppé en JS dans `.cl-tab` qui glisse sur mobile ; `figure figcaption` 15 px italique |
| FAQPage | JSON-LD depuis `article.metafields.cal.faq` (json, liste `{q,a}`). Jamais parsé depuis le corps |
| Auteur du JSON-LD | `Person` avec `article.author`, plus `publisher` Organization |

Contrôle : `curl` de l'article de test, compter 1 `application/ld+json` Article + 1 FAQPage, et vérifier que le sommaire rend au moins deux entrées.

## Phase 2 : les 6 articles

Longueur 2 000 mots minimum chacun. Ordre du corps : intro 3 temps → réponse rapide → à retenir → sommaire → 6 à 8 H2 (2 à 4 H3 chacun, un H3 jamais seul) → 1 figure légendée → tableau récap → « Pour qui est ce guide » → H2 PAA verbatim → En résumé → H2 commerciale.

| # | handle | Requête visée | Titre | Tags (kicker = 1er alphabétique) | Maillage |
|---|---|---|---|---|---|
| 1 | `choisir-premier-doudou` | comment choisir un doudou | Comment choisir le premier doudou de bébé | `bien choisir, confort, premier doudou` | `/collections/doudou`, couverture doudou lapin gris, doudou plat lapin |
| 2 | `doudou-endormissement` | doudou endormissement | Le doudou et l'endormissement, ce qui aide vraiment | `endormissement, rituel, sommeil` | `/collections/doudou-plat`, peluche lapin allongée 35 cm, couverture doudou ours bleu |
| 3 | `laver-un-doudou` | laver un doudou | Laver un doudou sans l'abîmer | `entretien, lavage, matières` | `/collections/doudou`, lange bébé mousseline, doudou plat lapin |
| 4 | `cadeau-naissance-filleule` | cadeau naissance filleule (5 400) | Cadeau de naissance pour une filleule : nos idées tout douces | `cadeau, filleule, naissance` | `/collections/cadeau-naissance`, doudou oie personnalisé crème, couverture doudou agneau blanc |
| 5 | `cadeau-naissance-original` | cadeau naissance original (1 300) | Un cadeau de naissance original, qui sert vraiment | `cadeau, original, personnalisé` | `/collections/doudou-personnalise`, doudou oie personnalisé, plaid bébé tricoté crème |
| 6 | `doudou-plat-ou-peluche` | doudou plat ou peluche | Doudou plat ou peluche : lequel pour bébé ? | `comparatif, doudou plat, peluche` | `/collections/doudou-plat`, `/collections/peluche`, couverture doudou éléphant taupe |

Champs par article : `author` = `Raji R.` ; `summary` 140 à 160 caractères, phrase complète ; champs SEO Shopify `title_tag` 50 à 60 et `description_tag` 140 à 155 ; `cal.faq` = les PAA de sa requête, verbatim, avec réponse de 2 à 4 lignes ; image à la une = un visuel de `visuels/ambiance/` recadré en paysage 1600 x 900, sujet au centre, alt en une phrase.

Matière autorisée dans le corps : les données du catalogue (`cal.matiere`, `cal.dimensions`, `cal.format`, prix), ce que montre un visuel, et la méthode. **Aucun chiffre inventé** : pas de température de lavage attribuée à nos articles sans étiquette fournisseur, pas de statistique de sommeil, pas d'avis. Pivot du 20/10 appliqué : aucune mention de certificat, de norme EN 71 ni de « dès la naissance ».

## Phase 3 : gate puis publication

`build-theme/outils/gate_articles.py`, à passer avant tout envoi. Refus bloquant sur :

1. moins de 2 000 mots ; un H3 seul sous son H2 ; un `<h1>` dans le corps ;
2. tiret cadratin ; puce de plus d'une ligne ; moins de 2 ou plus de 6 `<strong>` ; un `<strong>` dans un Hn ;
3. mot banni du BRIEF § 0 (révolutionnaire, incroyable, n°1, fait main, made in France, bio, hypoallergénique, « le meilleur doudou ») ;
4. mention interdite par le pivot : certificat, EN 71, CE, « dès la naissance », « ne convient pas aux moins de » ;
5. `title_tag` hors 50-60, `description_tag` hors 140-155, `summary` hors 140-160 ;
6. auteur différent de `Raji R.` ; moins de 3 tags ; kicker attendu ≠ premier tag par ordre alphabétique ; image à la une absente ;
7. `cal.faq` absent, mal formé, ou question absente du `paa-2026-11-01.json` (verbatim) ;
8. lien interne vers une collection ou un produit qui n'existe pas, ou qui n'est pas ACTIVE.

Puis publication par `articleUpdate`, et relecture à l'œil en ligne : kicker lisible, image non coupée, sommaire ≥ 2 entrées, réponse rapide ≠ à retenir, « À lire aussi » sans l'article lui-même.

## Fait le 2026-11-01

| Phase | Résultat |
|---|---|
| 1 gabarit | `cl-article.liquid`, `calinuage.css` et `calinuage.js` poussés sur le thème MAIN `210815746379` : signature avec auteur et date de mise à jour, sommaire construit en JS depuis les H2, encarts `.cl-rep` `.cl-ret` `.cl-enc`, tableaux qui glissent, FAQPage depuis `cal.faq`, auteur du JSON-LD en `Person` |
| 2 corps | 6 articles de 2 019 à 2 099 mots, FAQ tirées de `_donnees/paa/paa-2026-11-01.json` et `paa-endormissement-2026-11-01.json` (7 requêtes récoltées) |
| 3 gate et envoi | `outils/gate_articles.py` 0 refus, contrôle négatif 11 refus sur un article piégé ; `outils/envoyer_articles.py --publier` : image à la une 1600 x 900, résumé, tags, métachamps, publication |
| contrôle en ligne | `calinuage.com/blogs/conseils/laver-un-doudou` : title et meta issus des métachamps, 15 entrées de sommaire, 1 FAQPage, 1 `Person`, signature « Par Raji R. », 0 débordement horizontal à 390 px |

Images à la une : recadrées en 1600 x 900 depuis `visuels/ambiance/`, aucune génération.

## Révision du 2026-11-01 au soir (demande de Raji)

« Sans trop de texte, que du texte pertinent », et publication d'un article par jour.

- **Longueur cible : 1 200 à 1 700 mots**, en fourchette (plancher ET plafond) dans le gate, au lieu des 2 000 minimum de la norme La Meute. Décision de Raji, elle prime sur la norme.
- Coupes : sections de remplissage ajoutées pour atteindre l'ancien seuil, doublons entre guides, PAA ramenées de 7 ou 8 à **5 par article**, les plus proches de la requête.
- Ajout : un lien vers un autre guide dans chaque article, pour que les six se tiennent entre eux.
- **Calendrier, 9 h Paris (08:00Z), un par jour**, dans `articles/manifeste.json` sous `publier_le` :

| Date | Article | Requête |
|---|---|---|
| en ligne | `choisir-premier-doudou` | comment choisir un doudou |
| en ligne | `doudou-endormissement` | doudou endormissement |
| 02/11 | `cadeau-naissance-filleule` | cadeau naissance filleule, 5 400 |
| 03/11 | `laver-un-doudou` | laver un doudou |
| 04/11 | `doudou-plat-ou-peluche` | doudou plat ou peluche |
| 05/11 | `cadeau-naissance-original` | cadeau naissance original, 1 300 |

Programmation par `isPublished: false` **avec** `publishDate` futur ; l'inverse est refusé par Shopify. Un article programmé rend 404 jusqu'à sa bascule, son rendu ne se contrôle qu'après.

## Gabarit complet, repris de Chateliers (2026-11-01, nuit)

Demande de Raji : « même blog que Chateliers, avec photos Pexels, mais adapté ». Ce qui a été ajouté au gabarit d'article, aux couleurs et aux polices de Calinuage :

| Bloc | Source | Détail |
|---|---|---|
| Carte produit | `snippets/cl-encart-produit.liquid` | le corps porte `[[PRODUIT]]`, la section le remplace. Handle dans `cal.produit_encart`, titre, prix et 3 bénéfices lus sur la fiche : aucun prix en dur dans un article. Le produit mis en carte n'est plus lié en texte ailleurs |
| Résumer ce guide avec | `snippets/cl-resume-ia.liquid` | ChatGPT, Claude, Perplexity, Grok. Logos SVG dessinés dans la page, zéro requête. Rendu après le corps, remonté avant le sommaire par le script |
| Partage | `sections/cl-article.liquid` | WhatsApp, Facebook, e-mail, copier le lien |
| Maillage descendant | `cal.collection` | « À voir dans la boutique » : la collection plus ses deux premiers produits avec leur prix |
| Encadré auteur | `snippets/cl-auteur.liquid` | monogramme, « Fondateur de Calinuage », bio. Le même nom part en `Person` dans le JSON-LD |
| Barre de progression | `calinuage.js` | part du premier mot du corps, finit au dernier |

**Photos.** Une figure par guide, source Pexels (libre), recadrée en 1400 x 788 côté Pexels, convertie en PNG (le CDN Shopify ne négocie pas le webp), téléversée dans Files par `outils/televerser_figures.py`. Chaque photo a été regardée en planche de contact avant usage : les six ne montrent aucune personne. Alt et légende dans `articles/legendes.json`, jamais générés depuis le titre.

Gate étendu en conséquence : un seul `[[PRODUIT]]` par article, au moins une figure, figure avec alt, légende et dimensions, `produit_encart` et `collection` présents, produit en carte absent des liens du corps.

## Passe d'exactitude (2026-11-01, nuit)

| Contrôle | Résultat |
|---|---|
| Prix cités contre le catalogue | 2 faux : gamme des peluches (19,90 à 44,90 alors que le maximum réel est 209,90) et un total de 39,80 qui n'est le prix d'aucune fiche. Corrigés, puis passés au gate |
| Produits oubliés | le **trio naissance à 59,90 euros** n'était cité nulle part : ajouté aux deux guides cadeau, avec ses trois colis séparés annoncés |
| Liens entre guides | 3 ancres vers des guides encore programmés, donc 404 : désancrées par `outils/reposer_liens.py`, à reposer après chaque bascule |
| Rendu d'un article programmé | copié en article publié dans le blog Actualités, lu, puis supprimé : tous les blocs rendent, 0 débordement à 390 px et à 1440 |

Gate à 0 refus avec deux contrôles de plus : prix présent au catalogue, et lien vers un guide publié avant celui qui le cite.

**À relancer après chaque bascule (02, 03, 04, 05/11) :**

```bash
cd Niches/doudou-peluche/build-theme
python3 outils/reposer_liens.py        # réancre les guides désormais en ligne
python3 outils/envoyer_articles.py --brouillon
```

## Ce que ce lot ne fait pas

- **Pas de capture d'e-mail ni d'avis étoiles** en bas d'article : la capture demande un formulaire et un tag, les avis une application.
- **Pas de nouvel article hors des 6 existants** (sos doudou, peluche musicale, quelle peluche offrir restent à faire).
- **Pas d'image générée** : les visuels d'ambiance existants suffisent pour six images à la une.
- **Pas d'indexation manuelle** : les 6 URL restent à soumettre dans la Search Console.
