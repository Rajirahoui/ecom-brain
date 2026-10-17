---
type: livrable
title: "SEO : teardown concurrents et trous de collection"
niche: arbre-a-chat
etape: 7a
releve: 2026-10-13
outil_reference: ubersuggest
locId: 2250
tags: [ecom, seo, teardown, concurrents, collections, catalogue, arbre-a-chat]
---

# SEO : teardown concurrents et trous de collection

> Ce que les concurrents rankent sur Google FR et que Chateliers n'a pas, ou a mal.
> Sert à choisir 5 nouveaux produits et à restructurer les collections. Lecture seule : rien n'a été touché sur la boutique.
> Ne refait pas `SEO — Carte mots-clés.md` (§ 1, § 9, § 11) ni `Best-sellers des concurrents FR.md` : il les met à jour et les prolonge.

## 0. Sources et méthode

- Ubersuggest FR, locId 2250, langue fr, graphie sans accents, relevé du 2026-10-13 : 14 `serp_analysis`, 6 `domain_keywords`, 18 `keyword_overview`, 1 `domain_overview` (39 rapports sur 100).
- Les SERP Ubersuggest sont servies en cache : la date de chaque SERP est indiquée là où elle sert (`updated_at`).
- Catalogues : `/collections.json`, `/products.json` et `/collections/<handle>/products.json` sur chaque boutique Shopify, relevés le 2026-10-13.
- Best-sellers : `/collections/all?sort_by=best-selling`, classement en unités, pas en chiffre d'affaires.
- Longueur de texte de collection : nombre de mots du champ `description` de `/collections.json`, H1 et title lus sur la page servie.
- Un volume repris de la carte porte sa date ; tout le reste est du 2026-10-13. « non relevé » quand la donnée manque.
- Chateliers au 2026-10-13 : autorité 11, 49 domaines référents, 12 mots-clés classés, trafic estimé 1 (`domain_overview`).

## 1. Les concurrents

Autorité = `domainAuthority` Ubersuggest lu dans les SERP. Produits = total de `/products.json`.

| Domaine | Type | Autorité | Produits | Collections principales (nb produits) | Best-sellers repérés (unités) |
|---|---|---|---|---|---|
| `arbresauxchats.com` | spécialiste arbre, DTC | 16 | 459 | arbre-a-chat 278 · bois 129 · petits 136 · maine-coon 110 · design 85 · grand-et-xl 74 · griffoir 62 · mural 52 · avec-litiere 43 · hamac 24 · panier 23 · sol-au-plafond 15 · cactus 12 · fenetre 8 · plafond 7 · roue 4 · exterieur 2 | carte-cadeau 25 € · gant anti-poils 19 € · mural NidMurale 30 € · XXL sol-plafond bois 299 € · mural AcroChat 38 € · arbre 130 cm 140 € · maison climatisée 53 € · maine coon 110 € |
| `catium.fr` | meuble pour chat, DTC | non relevé | 221 | arbre-a-chat 145 · accessoires-chat 75 · petit 53 · grand 45 · fontaine 43 · design 30 · bois 26 · griffoir 25 · geant 21 · xxl 19 · osier 11 · mural 10 · litiere 9 · exterieur 9 · hamac 9 · bois-flotte 6 · maine-coon 4 · cactus 2 | arbre panier osier 196,90 € · arbre beige 104 cm 128,90 € · fontaine inox 96,90 € · maison extérieure bois 191,90 € · maison arbre extérieure 116 cm 279,90 € · arbre gris 186 cm 166,90 € |
| `griffedamour.com` | accessoires chat, DTC | 25 | 404 | arbre-a-chat 64 · panier-chat 35 · griffoir-chat 27 · bac-litiere 24 · hamac 6 | carte-cadeau 45 € · tondeuse 39,90 € · fontaine céramique 65,90 € · arbre sol-plafond CatVera 179 € · sac avion 24,90 € |
| `pourtoimonchat.com` | généraliste chat, DTC | 22 | 653 | couchage 106 · arbre-chat-griffoirs 68 · niche 49 · lit 42 · griffoir 41 · coussin 38 · cabane 37 · arbre-chat-bois 32 · design 17 · petit 17 · parcours-mural 16 · hamac 11 · panier 8 · roue 3 · escalier 3 | fontaine sans électricité 24,90 € · balle 34,90 € · bac litière 84,90 € · sac transport 99,90 € · griffoir boule 49,90 € (n°14) |
| `homycat.com` | griffoirs carton made in France, DTC | 29 | 241 | griffoirs rechargeables 108 · griffoirs grands chats 43 · parcours mural 36 · SAV pièces détachées 33 · paniers 26 · recharges carton 19 · hamac mural magnétique 12 · maisons de toilette 10 · arbres design 8 | non relevé (classement rendu en JavaScript, 2 produits lisibles seulement) |
| `amaccas.com` | spécialiste hamac, DTC | 28 | 290 | hamac-pour-chat 48 · hamac-chat-fenetre 24 · hamac-radiateur-chat 5 (le reste : hamacs humains) | premier article chat au n°10 : hamac chat vitre 39,90 € |
| `cat-on.fr` | griffoirs design carton, hors Shopify | 21 | non relevé | griffoirs-meubles · griffoirs-muraux · planches-a-griffer · griffoirs-en-carton · escalier-pour-chat · arbre-a-chat | non relevé |
| `wanimo.com` | enseigne en ligne (Shopify) | 59 | 1 000 et plus | arbre-a-chat-griffoir 78 · griffoir-chat 51 · griffoir-chat-carton 24 · corbeille-panier-chat 15 · arbres-a-chat-en-bois 8 · hamac-chat 5 | non relevé (429 sur la page de tri) |
| Enseignes et marketplaces | gifi 64 · maxizoo 50 · animalis 52 · zooplus 56 · leroymerlin 82 · amazon 93 | | | collections génériques « arbres à chat et griffoirs », « couchage », « niches » | hors périmètre Shopify |

**Ce qui a bougé depuis le relevé du 24/08 (`Best-sellers des concurrents FR.md`).**
- catium : les trois griffoirs muraux à 46,90 € ne sont plus dans le top 10, remplacés par quatre fontaines et deux maisons d'extérieur en bois.
- catium : 221 produits contre 180 au 24/08, 32 collections dont `arbre-a-chat-exterieur`, `hamac-pour-chat`, `arbre-chat-bois-flotte`.
- griffedamour : un arbre sol-plafond à 179 € entre au n°4, seul meuble du top.

**Ce que chacun gagne vraiment en SEO** (`domain_keywords` du jour, position entre parenthèses).
- arbresauxchats : une collection par attribut, chacune en tête de sa requête : `arbre a chat mural` (1), `arbre à chat en bois` (1), `arbre a chat geant` (1), `etagere pour chat` (1), `perchoir chat` (1), `arbre a chat hamac` (1), `arbre a chat litiere` (1), `parcours chat mural` (1), `arbre a chat cactus` (2), `roue à chat` (3).
- griffedamour : `arbre a chat` (3) et `arbre a chat design` (2) avec sa collection générique, `panier chaton` (3), `lit pour chat` (1), `arbre a chat pour gros chat` (1).
- pourtoimonchat : `griffoir chat` (2, SERP du 07/08), `niche à chat` (3), `cabane chat` (2), `sac à dos pour chat` (1).
- homycat : `griffoir à chat` (2), `griffoir carton chat` (1), `griffoir pour chat design` (1), `hamac mural chat` (2).
- cat-on : `griffoir carton chat` (1), `arbre a chat design` (7).
- catium : rien dans le top 10 sur une tête de catégorie ; son meilleur est `arbre a chat avec litiere` (3) par un article de blog.

## 2. Les trous, classés par priorité

Priorité 1 = volume réel, SERP où une boutique faible tient déjà une place, produit compatible avec la mission du BRIEF § 0. Priorité 2 = un de ces critères manque. Priorité 3 = gros volume mais SERP tenue par les enseignes.

| Prio | Collection ou type absent chez Chateliers | Mot-clé principal | Volume | Qui ranke | Prix concurrents observés | Exemple d'URL produit concurrent |
|---|---|---|---|---|---|---|
| 1 | Hamacs (collection) | `hamac chat` | 5 400 (SD 17) | amazon 1, amaccas 2 (autorité 28, collection), animalis 3, zooplus 4, maxizoo 6 · SERP du 22/07 | 34,90 à 89,90 € | `https://amaccas.com/products/hamac-ventouse-fenetre-chat` |
| 1 | Hamac de radiateur | `hamac chat radiateur` | 1 900 (SD 17), pic 3 600 de novembre à janvier | zooplus 1, amazon 2, centrakor 8, idealo 9, aucune boutique spécialisée · SERP du 10/09 | 34,90 à 59,90 € (catium 43,90 · pourtoimonchat 49,90 · amaccas 34,90 à 59,90) | `https://catium.fr/products/hamac-radiateur-gris-pour-chat` |
| 1 | Hamac de fenêtre à ventouses | `hamac chat fenetre` | 1 900 (SD 16, relevé carte du 03/09) | amaccas (collection 24 produits), SERP non relevée | 39,90 à 89,90 € (amaccas médiane 49,90 · arbresauxchats 49 · griffedamour 34,99 à 54,99) | `https://arbresauxchats.com/products/cat-window-hammock-foldable-cat-window-perch-cordless-with-4-strong-suction-cups-windowsill-cat-beds-seat-for-indoor-cats-inside` |
| 1 | Niche et cabane d'intérieur | `niche pour chat` | 3 600 (SD 18), pic 6 600 de septembre à novembre ; `cabane chat` 3 600 (SD 17) ; `maison pour chat` 5 400 (SD 17) | maxizoo 1, chatounette 3 (autorité 18), animalis 4, zoomalia 9, castorama 10 ; pourtoimonchat 3 sur `niche à chat` · SERP du 04/10 | niche 26,90 à 284,90 € (médiane 66,90) · cabane 29,90 à 284,90 € (médiane 87,40), pourtoimonchat | `https://pourtoimonchat.com/products/lit-igloo-chat-abri-coussin-anti-stress-et-relaxant` |
| 1 | Maison et arbre à chat d'extérieur en bois | `arbre a chat exterieur` | 1 600 (SD 20), pic 2 400 en mars et avril | bitiba 1 (autorité 37), leroymerlin 3, cielterre 4 (autorité 22), gammvert 7 ; catium 16 sur la graphie accentuée · SERP du 05/10 | 191,90 à 595,90 € chez catium (deux de ses six meilleures ventes) | `https://catium.fr/products/maison-chat-exterieur-bois-avec-terrasse-et-echelle` |
| 1 | Arbre à chat bois flotté | `arbre a chat bois flotte` | 1 900 (SD 16), stable sur 13 mois | manomano 2, terengetbois 3 (autorité 4), boissovage 7 (autorité 8), one-pets-top 8, nidocat 10 (autorité 4), namare 11 · SERP du 13/10 | 249 € (nidocat) · 260 à 380 € (terengetbois) ; la collection catium du même nom (149,90 à 362,90 €) range de l'osier, pas du bois flotté | `https://nidocat.com/products/arbre-a-chat-bois-flotte-scandinave` |
| 2 | Étagères, perchoirs et marches murales | `etagere pour chat` | 480 (SD 18) ; `perchoir chat` 480 (SD 20) ; `etagere murale chat` 390 (SD 19) | arbresauxchats 1 sur les trois, avec sa collection murale | 35,90 à 56,90 € (pourtoimonchat) · 40 à 159 € (arbresauxchats) | `https://pourtoimonchat.com/products/escalier-chat-fixer-contre-mur` |
| 2 | Roue d'exercice | `roue pour chat` | 2 900 (SD 24) | leboncoin 1, bestlifeforpets 6 (autorité 13), arbresauxchats 8, reddit 10 · SERP du 30/08, intention mêlée | 79,90 à 198 € (pourtoimonchat 79,90 · griffedamour 144 · arbresauxchats bois 198) | `https://griffedamour.com/products/grande-roue-exercice-chat` |
| 2 | Griffoir carton (design, rechargeable) | `griffoir chat carton` | 1 300 (SD 20) ; `griffoir carton chat` 390 (SD 15) | amazon 1, leroymerlin 4, mr-bricolage 7, cdiscount 9 ; homycat et cat-on 1 sur `griffoir carton chat` · SERP du 03/10 | 27 à 135 € chez homycat (médiane 45) · 19,90 à 26,90 € pourtoimonchat · 8,10 à 10,61 € wanimo | `https://homycat.com/products/recharge-en-carton-griffoir-esperluette` |
| 2 | Arbre à chat cactus | `arbre a chat cactus` | 590 (SD 18) | arbresauxchats 2 (collection 12 produits), catium 37 | 80 à 190 € (arbresauxchats, médiane 120) · 101,90 à 141,90 € (catium) | `https://arbresauxchats.com/products/arbre-a-chat-cactus-vert-purrcactus` |
| 2 | Tapis griffoir | `tapis griffoir chat` | 590 (SD 21) | SERP non relevée | 19 à 46,90 € (arbresauxchats 19 · griffedamour 29,90 · pourtoimonchat 29,90 à 44,90 · catium 46,90) | `https://griffedamour.com/products/tapis-griffoir-chat` |
| 2 | Arbre à chat osier ou rotin | `arbre a chat osier` | 480 (SD 19) | catium 20 (son n°1 des ventes est cet arbre), SERP non relevée | 125,90 à 362,90 € (catium) · 115,30 à 205,13 € (arbresauxchats) | `https://catium.fr/products/arbre-a-chat-avec-panier-osier` |
| 3 | Panier pour chat | `panier chat` | 12 100 (SD 19, intention navigationnelle) | maxizoo 1, amazon 2, lacompagniedesanimaux 3, griffedamour 7, maisonsdumonde 8, truffaut 9 · SERP du 08/08 | 29,90 à 79,90 € (griffedamour 35,90 à 47,90 · homycat 33,75 à 45 · pourtoimonchat 29,90 à 79,90) | `https://griffedamour.com/products/panier-chat-hiver-chaud` |

**Trous écartés, avec raison (ne pas reproposer sans donnée nouvelle).**
- `maison de toilette chat` 3 600 (SD 17) et `arbre a chat avec litiere` 210 : hors mission, BRIEF § 0 exclut la litière ; question déjà posée à Raji dans `Sourcing — tableau produits.md`.
- `arbre a chat geant` 880 et `arbre a chat xxl` 2 400 : description fausse tant que le sourcing lourd n'existe pas (carte § 2).
- Fontaines (`fontaine a eau chat` 27 100), GPS, harnais, sacs : ce sont les best-sellers de griffedamour, catium et pourtoimonchat, mais hors mission (accessoire, pas mobilier).
- `griffoir canape chat` 70 : volume trop faible pour une page.

## 3. Collections Chateliers à renforcer

Constat commun aux cinq : les descriptions font 21 à 46 mots, et les seuls H2 de la page sont les titres des cartes produit. Les concurrents qui rankent écrivent 439 à 3 190 mots, avec des H2 en questions.

Nuance : catium écrit le plus (878 à 3 190 mots) et ne tient aucune tête de catégorie ; arbresauxchats écrit 439 à 895 mots et tient la position 1 avec une autorité de 16. Le texte est nécessaire, il ne suffit pas.

### `/collections/arbres-a-chat` (10 produits, GSC ~42)

- Mot-clé porté selon la carte : `arbre a chat bois` 6 600. Ni le title (« Arbre à chat : la collection Chateliers ») ni le H1 (« Nos arbres à chat, construits comme des meubles ») ne contiennent « bois ».
- Cause : l'allégation bois a été retirée le 17/09 (`_index.md`). La collection vise donc une requête qu'elle ne peut plus revendiquer.
- arbresauxchats `/collections/bois` : title « Arbre a chat｜Bois », H1 « Arbre a chat Bois », 600 mots, 110 produits, position 1 sur `arbre à chat en bois` (3 600).
- catium `/collections/arbre-a-chat-bois` : title « Arbre à Chat Bois | Mobilier Félin Naturel & Durable », H1 « Arbres à Chat Bois : Mobilier Félin Naturel, Stable & Durable », 3 117 mots, 6 H2 en questions.
- griffedamour `/collections/arbre-a-chat` : title et H1 « Arbre à chat - Stable, esthétique et facile à monter », 60 mots de description, position 3 sur `arbre a chat` et 1 sur `arbre a chat pour gros chat` (390).
- Sous-collections chez eux : petits, grand et XL, Maine Coon, design, sol au plafond, plafond, hamac, cactus, osier, couleurs (beige, gris, vert, noir, rose).
- Ce que Chateliers peut ouvrir sans sourcer : **sol-plafond**, 4 produits déjà en ligne (252 brun, 252 vert, 256 beige, 5 niveaux), sur `arbre a chat plafond` 720 (SD 22) et `arbre a chat sol plafond` 260. arbresauxchats n'y est que 5e.
- Maine Coon : la SERP du 04/10 n'est plus tenue par arbresauxchats mais par amazon, leroymerlin et rakuten. La carte (§ 9.2) l'avait passée en candidate maquette le 03/09 ; aucun fait nouveau ne lève le gate XXL.

### `/collections/arbres-muraux` (5 produits, GSC ~79)

- Title « Arbre à chat mural : parcours et hamac – Chateliers », H1 « Arbres à chat muraux : la hauteur sans le sol », 23 mots.
- Volume du jour : `arbre a chat mural` 3 600 dans `domain_keywords`, contre 4 400 dans la carte au 30/08.
- arbresauxchats `/collections/arbre-a-chat-mural` : title « Arbre a chat｜Mural », H1 « Arbre a chat mural », 591 mots, 52 produits de 20 à 320 € (médiane 49). Position 1 sur la tête et sur neuf variantes (étagère, perchoir, parcours, jeu mural).
- catium `/collections/arbre-a-chat-mural` : H1 « Arbres à Chat Mural : Parcours Vertical Design & Gain de Place pour Chat », 878 mots, H2 « Quel arbre à chat mural choisir ? », « Comment dimensionner un parcours mural », « Fixation et sécurité », « Questions fréquentes ».
- pourtoimonchat `/collections/parcours-mural-chat` : 1 269 mots, 16 produits ; plus une collection `escalier-pour-chat`.
- homycat `/collections/parcours-mural-chat` : H1 « Grimper », 36 produits.
- Sous-collections chez eux : fenêtre (arbresauxchats, 8), escalier (pourtoimonchat, 3), hamac mural (homycat, 12). Le trou côté Chateliers : étagères et perchoirs seuls, que la description de la collection annonce déjà sans les vendre.

### `/collections/griffoirs` (6 produits, GSC ~62)

- Title « Griffoirs – Chateliers » : le mot « chat » manque dans la balise qui porte `griffoir chat` (14 800).
- H1 « Griffoirs pour chat, sisal et fixation murale », 31 mots.
- pourtoimonchat `/collections/griffoir-chat` : title « Griffoir Chat », H1 « Griffoir Chat », 1 215 mots, 41 produits, position 2 sur la tête.
- homycat : title « Griffoirs pour chats design, personnalisés et recyclables », H1 « Griffer », 108 produits, position 2 sur `griffoir à chat`.
- catium `/collections/griffoir-a-chat` : title « Griffoir à Chat | Sisal, Design Fleur & Meubles Protégés », 1 195 mots, 25 produits de 35,90 à 213,90 €.
- arbresauxchats `/collections/griffoir-pour-chat` : 439 mots, 59 produits.
- Sous-collections chez eux : carton (wanimo 24, cat-on, homycat), grands chats (homycat 43), horizontaux et verticaux (homycat), muraux et planches (cat-on), protection de meubles (arbresauxchats 6).

### `/collections/pieces-de-rechange` (4 produits, positions 47 et 48 sur `piece detachee arbre a chat`)

- Title « Pièce détachée arbre à chat : poteau sisal – Chateliers », H1 « Pièces détachées pour arbre à chat », 23 mots.
- Aucun concurrent arbre n'a de collection pièces ; homycat a `sav-pieces-detachees` (33) et `recharges carton` (19), catium vend des tissus d'arbre dans `accessoires-chat`.
- `tissus pour arbre a chat` 90 et `accessoire pour arbre a chat` 110 : catium 16 et 26, place libre pour une housse si elle est un jour sourcée.

### `/collections/accessoires` (2 produits)

- Title « Herbe à chat et accessoires pour arbre à chat – Chateliers », H1 « Herbe à chat et compléments », 25 mots.
- catium range griffoirs et hamacs dans `accessoires-chat` (75 produits) ; arbresauxchats a 154 accessoires.
- Les hamacs du § 2 ne doivent pas tomber ici : ils portent leur propre requête de 5 400.

## 4. Recommandation : 8 candidats, 5 à retenir

| # | Produit | Mot-clé | Volume | Prix concurrent | Pourquoi |
|---|---|---|---|---|---|
| 1 | Hamac de radiateur | `hamac chat radiateur` | 1 900, pic 3 600 nov. à janv. | 34,90 à 59,90 € | Aucune boutique spécialisée dans la SERP ; la saison commence dans trois semaines. |
| 2 | Hamac de fenêtre à ventouses | `hamac chat fenetre` | 1 900 (03/09) | 39,90 à 89,90 € | Verbatim du persona (BRIEF, cross-sell) ; ouvre la collection Hamacs avec le hamac mural. |
| 3 | Niche ou cabane d'intérieur en bois | `niche pour chat` + `cabane chat` | 3 600 + 3 600 | 26,90 à 284,90 € (médiane 66,90) | Plus gros volume accessible du relevé, SERP où une boutique à autorité 18 est 3e. |
| 4 | Maison ou arbre d'extérieur en bois | `arbre a chat exterieur` | 1 600, pic 2 400 mars-avril | 191,90 à 595,90 € | Deux des six meilleures ventes de catium, panier premium ; sourcer cet hiver pour le pic de printemps. |
| 5 | Étagères et perchoirs muraux | `etagere pour chat` + `perchoir chat` + `etagere murale chat` | 480 + 480 + 390 | 35,90 à 159 € | Renforce `arbres-muraux` sur des requêtes que seul arbresauxchats (autorité 16) tient. |
| 6 | Arbre à chat bois flotté | `arbre a chat bois flotte` | 1 900 (SD 16) | 249 à 380 € | SERP la plus faible du relevé (autorités 4 à 20) ; sourcing non vérifié, probablement artisanal. |
| 7 | Roue d'exercice en bois | `roue pour chat` | 2 900 (SD 24) | 79,90 à 198 € | Gros ticket, mais SERP mêlée (leboncoin, reddit, vidéos). |
| 8 | Arbre à chat cactus | `arbre a chat cactus` | 590 (SD 18) | 80 à 190 € | Avec les deux griffoirs cactus déjà en ligne, il ferait une collection cactus à 3 produits. |

> [!check] À retenir : 1, 2, 3, 4, 5
> Les deux hamacs passent en premier : avec le hamac mural, ils remplissent une collection de 3 produits sur une grappe de 9 200 recherches (`hamac chat` 5 400 + radiateur 1 900 + fenêtre 1 900), et le radiateur arrive en pleine saison.
> La niche apporte le plus gros volume accessible.
> L'extérieur est le seul trou où un concurrent premium vend en volume au-dessus de 190 €.
> Les étagères comblent un trou que la description d'`arbres-muraux` annonce déjà.
> 6, 7 et 8 restent en réserve : sourcing incertain (bois flotté), SERP non marchande (roue), volume faible (cactus).
> En sixième réserve : le griffoir carton design (1 300). Il ouvrirait la sous-collection carton, mais la SERP est tenue par amazon et leroymerlin.

## 5. Les trois changements de collection les plus rentables

1. **Créer `/collections/hamac-chat`** dès que les deux hamacs sont en ligne : grappe de 9 200 recherches, règle des 3 produits tenue avec le hamac mural, pic de radiateur de novembre à janvier.
2. **Créer `/collections/arbre-a-chat-sol-plafond`** avec les 4 arbres déjà en ligne : `arbre a chat plafond` 720 (SD 22) et `sol plafond` 260, zéro sourcing, et le leader n'y est que 5e. La même passe doit trancher ce que porte `arbres-a-chat` maintenant que « bois » ne peut plus y figurer.
3. **Réécrire les 5 descriptions de collection** de 21-46 mots vers 450-900 mots avec des H2 en questions (choisir, dimensionner, fixer, FAQ), et corriger le title « Griffoirs – Chateliers » pour y faire entrer `griffoir chat`. Aucun sourcing ; c'est l'écart on-page le plus net mesuré.

## 6. Definition of done

- [x] 8 concurrents SEO identifiés depuis la SERP et `domain_keywords`, enseignes séparées des DTC.
- [x] Arborescence, nombre de produits et best-sellers relevés sur les 7 boutiques Shopify lisibles.
- [x] Volumes sans accents, locId 2250, datés ; la date de cache de chaque SERP est notée.
- [x] Chaque prix vient d'un `/products.json` du 2026-10-13, avec une URL d'exemple.
- [x] Trous écartés consignés avec leur raison (mission § 0, gate XXL).
- [ ] Sourcing des 5 retenus : prix d'achat, délai et coefficient à mesurer avant toute ouverture de collection (cerveau 04).
- [ ] SERP de `hamac chat fenetre`, `tapis griffoir chat` et `arbre a chat osier` à relever si l'un passe en candidat ferme.

## Ajout : chezneko.com (signalé par Raji le 13/10)

Relevé Ubersuggest FR (locId 2250) et `/products.json` / `/collections.json` du 13/10.

- Boutique Shopify lancée en juillet 2026 : DA 8, 39 domaines référents, 134 mots-clés, environ 61 visites organiques par mois estimées en septembre.
- Catalogue : 168 produits (158 arbres à chat, environ 30 fontaines), prix médian 119 €, de 39 à 334 €.
- 18 collections, toutes par attribut : beige, bois, bois flotté, design, extérieur, fleur, maine coon, mural, plafond, xxl, petit arbre à chat, plus 5 collections fontaines.
- **Aucun texte de collection** (0 mot sur les 18) : leur levier n'est pas le contenu.

### Leur méthode : un produit = une requête de longue traîne

- Chaque titre produit est un mot-clé d'attribut suivi d'un prénom japonais : « Arbre à chat branche bois, Take », « Arbre à chat blanc et bois, Kori », « Arbre à chat design scandinave, Suzu », « Arbre à chat angle xxl, Kawa ».
- Le handle reprend la requête mot pour mot (`/products/arbre-a-chat-branche-bois`).
- Leurs meilleures positions sont des fiches sur des requêtes à 90-390 recherches : `arbre a chat branche` 6e (110), `arbre a chat blanc` 9e (390), `arbre chat blanc` 5e (90), `arbre a chat scandinave` 17e (590), `arbre a chat d'angle` 17e (260).
- Collections : `arbre-a-chat-plafond` 19e à 32e (`arbre a chat plafond` 720), `arbre-a-chat-exterieur` 19e à 27e avec seulement 3 produits (`arbre a chat exterieur` 590, `arbre a chat balcon` 90).
- Sur les têtes, ils sont absents : `arbre a chat mural` 81e, `arbre a chat xxl` 64e, `arbre a chat design` 112e, `arbre a chat maine coon` 41e.

### Ce qu'on en retient pour Chateliers

- Nos titres produit sont des fiches techniques (« Arbre à chat 184 cm avec hamac, 7 poteaux sisal, 2 niches ») : ils ne visent aucune requête d'attribut. Le `seo.title` de chaque fiche peut viser un attribut vrai (couleur, forme, usage) sans toucher au handle.
- La collection extérieur tient le top 30 avec 3 produits : confirme le candidat n°5.
- La collection plafond confirme `arbre-a-chat-sol-plafond`, créée le 13/10.
- Leur absence de texte laisse la place : un texte de collection de 450 à 650 mots est un avantage direct sur eux.
