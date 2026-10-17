---
type: livrable
title: Fiches produit, cinq nouveaux produits du 13/10 (hamacs, cabane, perchoir, arbre cactus)
niche: arbre-a-chat
etape: 6
statut: cinq fiches ACTIVE et en ligne (hamacs, cabane, perchoir activés le 15/10 ; cactus par Raji)
updated: 2026-10-15
tags: [ecom, fiche, seo, arbre-a-chat, sourcing-2026-10-13]
---

# Cinq nouveaux produits, en DRAFT

> GO de Raji le 13/10 : création en **DRAFT uniquement**, jamais ACTIVE, publiés sur aucun canal.
> Specs : `Niches/arbre-a-chat/Sourcing — 5 nouveaux produits (2026-10-13).md`, § 1 à 4 et § 6.
> Scripts : `build-theme/fiches_nouveaux.py` (`--plan`, `--ecrire`, `--verifier`, `--medias`), copy dans `build-theme/nouveaux_contenu.json`, garde `build-theme/test_fiches_nouveaux.py` (24 tests verts).
> Le livrable devait couvrir quatre produits ; l'arbre à chat cactus a été ajouté le même soir, mêmes règles.

## Les cinq fiches

| | Hamac de radiateur | Hamac de fenêtre | Cabane | Perchoir mural | Arbre à chat cactus |
|---|---|---|---|---|---|
| Id | `16012423692671` | `16012423790975` | `16012424053119` | `16012424151423` | `16012424413567` |
| Handle | `hamac-radiateur-chat-beige` | `hamac-fenetre-chat-ventouses` | `cabane-chat-bois-toit-sisal` | `perchoir-mural-chat-incurve` | `arbre-a-chat-cactus-143-cm` |
| Titre | Hamac de radiateur pour chat, beige, jusqu'à 5 kg | Hamac de fenêtre pour chat à ventouses, ovale 50 × 36 cm | Cabane pour chat en bois, toit en sisal, 50 × 40 × 40 cm | Perchoir mural incurvé pour chat, 50 cm, vendu seul | Arbre à chat cactus 143 cm, niche, hamac et perchoir |
| seo.title | Hamac radiateur pour chat, peluche beige, jusqu'à 5 kg | Hamac fenêtre pour chat, 4 ventouses, ovale 50 × 36 cm | Cabane pour chat en bois, toit en sisal à griffer | Perchoir chat mural incurvé en bois, coussin gris | Arbre à chat cactus 143 cm avec niche, hamac et perchoir |
| Requête visée | `hamac chat radiateur` (1 900) | `hamac chat fenetre` (1 900) | `cabane chat bois` (longue traîne de `cabane chat` 3 600) | `perchoir chat` (480) | `arbre a chat cactus` (590) |
| Prix | 20,90 € | 34,90 € | 57,90 € | 42,90 € | 103,90 € |
| Coût d'achat | 16,79 € | 27,39 € | 39,56 € | 33,79 € | 67,69 € |
| Marge nette | 2,31 € | 4,97 € | 14,84 € | 6,13 € | 30,62 € |
| Coefficient | ×1,24 | ×1,27 | ×1,46 | ×1,27 | ×1,53 |
| SKU | `CHAT-N1-HAMAC-RAD` | `CHAT-N2-HAMAC-FEN` | `CHAT-N3-CABANE` | `CHAT-N4-PERCHOIR` | `CHAT-N5-ARBRE-CACTUS` |
| Template | `ch-produit` | `ch-produit` | `ch-produit` | `ch-mural` | `ch-produit` |
| Type | Hamac | Hamac | Cabane | Arbre à chat mural | Arbre à chat |
| Taxonomie Shopify | Pet Beds | Cat Window Beds & Perches | Cat Condos & Houses | Cat Perches & Shelves | Cat Trees & Towers |
| Catégorie Google | 4433 Cat Beds | 4433 Cat Beds | 4997 Cat Furniture | 4997 Cat Furniture | 4997 Cat Furniture |
| Collection | aucune (proposée : `hamac-chat`) | aucune (proposée : `hamac-chat`) | aucune (proposée : `niche-pour-chat`) | `arbres-muraux` | `arbres-a-chat` |
| Offerts | guide | guide | guide | guide | guide, visserie |

Marge nette : `marge_nette(prix, coût, 8)` de `build-theme/google_ads_catalogue.py` (paiement 1,5 % + 0,25 €, provision retours 5 % de coût + 8 €). Aucun des cinq prix n'atteint 120 € : aucune remise de la rotation ne mord dessus.

Les deux templates `ch-produit` et `ch-mural` montent les mêmes sections (`ch-fiche-produit` puis `ch-fiche-socle`) : ce qui change d'une famille à l'autre vient de la collection (fil d'Ariane, garantie, libellé du bump), pas du template.

## Ce qui a été écrit, et ce qui ne l'a pas été

**Écrit sur chaque fiche** : titre, handle, description, statut DRAFT, template, type, vendeur Chateliers, taxonomie, tags `sourcing-2026-10-13` et `sourcing-N1` à `N5`, une variante au prix décidé, SKU, `inventoryPolicy` CONTINUE, coût sur l'article d'inventaire, bloc seo complet (title et description ensemble).
Métachamps : `custom.h1`, `fiche.benefices`, `fiche.offerts`, `fiche.bandes` (cinq bandes : colonnes, cotes, image et texte, FAQ, signature), `fiche.paliers` (palier « seul »), `specs.dimensions`, `specs.matieres`, `sourcing.aliexpress_ref`, `mm-google-shopping.*`.
Arbre cactus en plus, comme les arbres `ch-produit` existants : `fiche.source_prix` (bénéfice canapé) et la grille Caractéristiques (`specs.dimensions_grille`, `matiere`, `nb_chats`, `profil_chat`, `entretien_grille`, `montage`, `grille_note`).

**Pas écrit, volontairement** :
- aucun avis : `fiche.note`, `fiche.avis_n`, `fiche.avis` absents, aucun relevé importable ;
- aucun barré, aucune promo, aucune urgence, aucun délai de livraison en dur (le site les gère en jeton), aucune origine d'expédition ;
- aucun poids : aucun des cinq n'est publié par le fournisseur AliExpress ;
- aucune image : les carrousels sont en contrôle qualité. Les bandes pointent l'indice de la future galerie ; tant qu'elle est vide, chaque bande s'affiche sans image.

**Contrôlé par l'API après écriture** (`fiches_nouveaux.py --verifier`, 5 sur 5 OK) : statut DRAFT, `publishedAt` nul, `onlineStoreUrl` nul, `resourcePublicationsV2(onlyPublished:false)` vide (rattaché à aucun canal, même non publié), prix, aucun `compareAtPrice`, coût, SKU, template, seo title et description, chaque métachamp identique à ce qui a été envoyé, aucun métachamp d'avis, collection. Relance de `--ecrire` sur le perchoir : « mis à jour », même id, un seul produit sous ce handle.

## D'où vient chaque valeur affichée

Toutes les valeurs viennent du relevé fournisseur du 13/10 (note de sourcing). Rien d'autre ne s'affiche.

| Fiche | Valeur affichée | Source dans la note de sourcing |
|---|---|---|
| Hamac radiateur | 46 × 30 × 25 cm | § 1, visuel coté du vendeur |
| | crochets de 6 et 8 cm | § 1, cotes du cadre |
| | charge 5 kg | § 1, fiche : « chats et petits animaux jusqu'à 5 kg » |
| | peluche beige, cadre en acier antirouille | § 1, fiche (« tissu de corail ») et description |
| | housse amovible, lavable en machine | § 1, entretien |
| | garde-corps et cadre de porte comme appuis | § 1, fixation citée par la fiche |
| Hamac fenêtre | ovale 50 × 36 cm | § 2, libellé de la variante |
| | quatre ventouses de 85 mm | § 2, fixation |
| | 13,6 kg (30 livres) | § 2, description, avec test de charge |
| | tissu épais, résistant aux UV ; supports nylon et fibre | § 2, description |
| | verre, marbre, métal, acrylique, carrelage, panneau peint | § 2, surfaces citées |
| | coussin à bord boudiné, crème | § 2, photos de la variante ovale |
| Cabane | 50 × 40 × 40 cm, tapis de 35 cm | § 3, titre fournisseur et visuel coté |
| | bois massif (dans les specs seulement, « selon le fabricant »), sisal | § 3, description |
| | liste des pièces, sachet de vis, à assembler | § 3, contenu du colis et montage |
| | toit en sisal, entrée à rideaux, bois clair | § 3, packshot coté `galerie-01` |
| Perchoir | 50 × 25 × 17 cm | § 4, packshot coté |
| | bois, coussin gris, deux pattes métalliques noires | § 4, fiche et packshot |
| | vendu seul | § 4, variante `platform a`, un élément à l'unité |
| Arbre cactus | 143 cm, base 55 × 45 cm | § 6, visuel coté `AMT0110GN` |
| | perchoir 45 × 30 cm, rebord de 10 cm, coussin amovible lavable | § 6, description |
| | niche 30 × 30 × 25 cm, deux ouvertures | § 6, visuel coté |
| | hamac 51 × 41 cm, cadre métallique | § 6, visuel coté |
| | plateforme ronde de 25 cm | § 6, visuel coté |
| | panneau de particules, fausse fourrure, sisal | § 6, description |
| | notice et outils fournis (offert « visserie ») | § 6, description : « équipé de tout le matériel et des outils », notice fournie |
| | même vert que les griffoirs cactus | § 6, même fournisseur et même vert que `AMT0066GN` |
| | « Un canapé neuf ? 249 € minimum » | `fiche.source_prix`, relevé IKEA du 01/09, comme les autres arbres |

**Ce qui n'est pas repris de la note, et pourquoi.**
- Arbre cactus : le hamac « jusqu'à 10 kg », le poids de 12,35 kg, « 6 niveaux » et « 4 poteaux » viennent d'Amazon FR, pas de la fiche AliExpress. Le « 2-3 cats, 25-40 lbs » du visuel coté n'est pas une charge totale en kg. Aucune charge n'est écrite. Le mot « bois » n'apparaît pas (test dédié), ni PAWZ Road, ni Petepela. Le nombre de chats et le profil de la grille sont notre conseil, et la ligne de source le dit.
- Hamac radiateur : les cotes du cadre seul (45 × 30 × 24,5 cm) ne sont pas affichées, pour ne pas laisser deux jeux de cotes sur la même fiche.
- Perchoir : la charge et la visserie ne sont pas publiées ; la fiche conseille d'adapter les chevilles au mur sans dire si des vis sont fournies.

## Feuille DSERS

À mapper dans DSERS sur chaque SKU, puis recompter les produits ACTIVE (DSERS repasse parfois les fiches en DRAFT, et l'inverse doit aussi se vérifier ici).

| SKU | Fiche Shopify | Réf AliExpress | Variante exacte à mapper | Vendeur | Note |
|---|---|---|---|---|---|
| `CHAT-N1-HAMAC-RAD` | `hamac-radiateur-chat-beige` | `1005002046249626` | Couleur **Beige** | PetNewLife Store | 4 couleurs au même prix : ne pas prendre Gris ni Blanc |
| `CHAT-N2-HAMAC-FEN` | `hamac-fenetre-chat-ventouses` | `1005010759643078` | Forme **Ovale 50x36cm** | Stone's Store (Choice) | pas le Carré 52x36 (34,79 €) ni le Carré 60x36 (épuisé) |
| `CHAT-N3-CABANE` | `cabane-chat-bois-toit-sisal` | `1005013106813432` | variante unique | VidaSimple Store | Backup Supplier : `1005013090712674` (TWX Store, même tente) |
| `CHAT-N4-PERCHOIR` | `perchoir-mural-chat-incurve` | `1005009545492920` | **platform a** | Qlfyuu Official Store | pas `Corner lookout`, `Large jump`, `Wall mounted nest` ni `cat face platform` |
| `CHAT-N5-ARBRE-CACTUS` | `arbre-a-chat-cactus-143-cm` | `1005008034289800` | **AMT0110GN** (143 cm) | Aiwang Pet Products Store | **pas** `AMT0110GN-M` (116 cm, 56,69 €) |

Avant la première expédition de chaque référence : message au vendeur pour un colis neutre (procédure du 24/09, chat vendeur, pas le formulaire AliExpress).

## Collections (mises à jour le 15/10)

> Le 15/10 : `hamac-chat` publiée (Online Store, Google & YouTube, Pinterest) avec ses trois hamacs ; `niche-pour-chat` créée (titre « Niches pour chat », gabarit `ch-collection`, seo et `custom.h1`), cabane dedans, publiée sur les mêmes canaux. `ch-fiche-produit.liquid` porte deux familles secondaires `hamac` et `niche` (fil, garantie, bump), prioritaires seulement sans collection principale : le hamac mural reste « Arbres à chat muraux ». `ch-header.liquid` affiche « Hamacs » (desktop) et la famille du tiroir mobile dès que `hamac-chat` compte 2 produits en ligne. Le menu ne montre pas la niche (un seul produit).

### Ce qui était proposé le 13/10

1. **`hamac-chat`** : hamac mural + hamac de radiateur + hamac de fenêtre. Trois produits, grappe de 9 200 recherches (`hamac chat` 5 400, radiateur 1 900, fenêtre 1 900), pic du radiateur de novembre à janvier. C'est le changement n°1 du teardown du 13/10. Les hamacs n'ont pas été mis dans `accessoires` : le teardown l'écarte, ils portent leur propre requête.
2. **`niche-pour-chat`** : la cabane seule aujourd'hui. `niche pour chat` 3 600 et `cabane chat` 3 600 restent pour cette collection ; la fiche ne prend que `cabane chat bois`. La règle des trois produits n'est pas tenue avec une seule cabane : à ouvrir quand deux autres références seront sourcées.

**À faire en même temps que ces collections** : `sections/ch-fiche-produit.liquid` déduit la famille (fil d'Ariane, garantie, libellé du bump) de cinq handles de collection. Une fiche sans l'un d'eux retombe sur « Arbres à chat ». Il faudra ajouter `hamac-chat` et `niche-pour-chat` au `case`, sinon les hamacs et la cabane afficheront « Accueil / Arbres à chat » une fois en ligne.

## Lien entre l'arbre cactus et les deux griffoirs cactus

Le thème n'a pas de bloc « produits liés » piloté par métachamp. Deux mécanismes existent, aucun ne convient tel quel :
- `fiche.couleurs` relie des fiches qui sont **le même produit dans un autre coloris** (pastilles). L'arbre et le griffoir ne sont pas le même produit : l'utiliser serait une description fausse.
- `fiche.paliers` accepte un palier à plusieurs composants (l'arbre + un griffoir, comme « Le coin fenêtre » du hamac mural). C'est une offre : prix du lot et barré relèvent d'une décision de Raji.

**Proposition** : un palier « essentiel » sur l'arbre cactus, arbre + griffoir cactus base verte (103,90 + 69,90 = 173,80 € au détail), au prix que Raji fixera, écrit dans `paliers.py` pour que `ecrire_paliers.py` le maintienne. En attendant, la FAQ de l'arbre cite les griffoirs cactus en texte.

## Points d'attention

- **Marges sous 10 €.** La note de sourcing (§ 6) rejette sous 10 € de marge nette. Trois prix décidés par Raji passent dessous : hamac radiateur 2,31 €, hamac fenêtre 4,97 €, perchoir 6,13 €. Aucun budget de pub ne tient sur ces trois-là ; ils vivent du SEO et du panier moyen.
- **Prix et paliers.** `aligner_paliers_mural5.py` couvre maintenant ces cinq handles : après toute passe de prix, le lancer avec `--appliquer`, sinon « Votre formule » afficherait l'ancien prix.
- **Images.** `--medias` attend six fichiers par dossier (`01-packshot.png` à `06-cotes.png`) et refuse une fiche qui porte déjà des médias. Au 13/10 au soir : 5 sur 6 pour le radiateur, 2 sur 6 pour la fenêtre, 0 pour les trois autres. Le carrousel de l'arbre cactus n'est pas encore décrit dans `carrousel_nouveaux.py` ; les noms prévus sont dans `MEDIAS["arbre-cactus"]` (`02-salon`, `03-perchoir`, `04-niche`, `05-sisal`), à garder alignés.
- **Galeries posées.** Les 30 images sont sur les fiches depuis le 14/10 vers 1 h 40 (6 par fiche, ordre de `MEDIAS`). Le 14/10, la slide 02 du cactus disait « Six niveaux », un chiffre qui vient d'Amazon FR et que la fiche écarte : texte effacé et réécrit « Il grimpe jusqu'à 143 cm. » (Georgia, même encre), média remplacé à sa place (`ch-n5-02-salon-v2.png`), texte aligné dans `carrousel_nouveaux.py`.
- **Prix de la cabane.** En ligne 67,90 €, script 57,90 € : changé hors de ce script, `--verifier` sort ECART sur le prix. Ne pas relancer `--ecrire cabane` sans trancher, il reposerait 57,90 €.
- **SHIP GATE 5/5** et GO de Raji avant tout passage en ACTIVE, puis publication sur le canal Online Store et contrôle de `onlineStoreUrl`.
