---
type: journal-boutique
niche: le-sac-chat
date: 2026-11-01
source: "ordre de Raji du 2026-11-01, après la vidéo SEO du formateur (collection sac-a-dos-pour-chat)"
tags: [offre, collections, seo, webp, alt]
---

# Modifications de la boutique le-sac-chat.com, 2026-11-01

Ordre de Raji : changer l'offre d'été, mélanger les produits de chaque collection, replier les textes du bas des collections sans les retirer, supprimer les photos du bas des collections, passer toutes les images en WebP et remplir tous les textes alternatifs.

Les outils sont dans `outils-boutique/`. Toutes les sauvegardes sont dans `outils-boutique/sauvegardes-2026-11-01/`.

## 1. Offre d'automne

- **Prix barrés retirés** sur les 83 variantes qui en avaient. Les prix de vente n'ont pas bougé. Le prix barré valait toujours le prix × 1,25 : c'était un prix jamais pratiqué (GATE HALAL, et décision 1 de [[Concurrents et nouvelle offre 2026-10-29]]).
- **Bannière** : « TOUT À -20% CET ÉTÉ · LIVRAISON GRATUITE » devient « LIVRAISON GRATUITE · RETOURS GRATUITS ». Les deux sont vrais : le tarif de livraison est à 0 € pour les cinq pays, et la politique de retour fournit l'étiquette.
- Retour arrière : `prix-barres-avant.json` (variante, prix, ancien prix barré) et `header-group.json.avant`.
- **Annulé par Raji le 2026-11-02** (« remets le header et le prix barré comme avant ») : les 83 prix barrés sont remis depuis `prix-barres-avant.json` (83/83). La bannière dit « TOUT À -20% CET AUTOMNE · LIVRAISON GRATUITE ». Vérifié sur la vitrine.

## 2. Collections mélangées

- `melanger_collections.py` passe les 13 collections en tri manuel. Les sacs déjà vendus restent en tête. Deux coloris du même sac ne sont jamais côte à côte, et la case du dessous est évitée aussi (2 colonnes sur mobile, 4 sur ordinateur).
- Les modèles sont dans `modeles-sacs.json` : 78 fiches, 13 modèles, relevés à l'œil et recoupés avec les SKU. **Toute nouvelle fiche doit y être ajoutée.**
- Trois collections ne peuvent pas éviter tout voisinage, faute de modèles différents : `sac-de-transport-pour-chaton` (5 « Hello Cat » sur 8), `sac-de-transport-pour-chat-7-kg` (4 sur 5) et `sac-de-transport-pour-chat-10-kg` (2 fiches du même sac).
- À relancer après chaque ajout de fiche : `python3 melanger_collections.py` pour l'aperçu, puis `--ecrire`.
- Retour arrière : `ordre-collections-avant.json`.

## 3. Textes du bas des collections repliés, photos retirées

- Nouvelle section du thème : `sections/collection-texte-replie.liquid`, nommée « Texte collection replié » dans l'éditeur. Elle lit la description de la collection. L'introduction reste visible, et chaque titre `<h2>` devient un bouton qui déplie sa partie. Elle reprend le style de la FAQ. Tout le texte et les `<h2>` restent dans la page.
- Dans les 15 gabarits de collection, cette section remplace la section « collection » (photo + texte) et la bannière qui montrait la photo de la collection. La photo de la collection reste seulement en image de partage (`og:image`).
- Vérifié de l'extérieur sur la page en ligne `sac-a-dos-pour-chat` : 6 boutons, 0 photo en bas, nouvelle bannière, aucun prix barré, nouvel ordre des fiches.
- Retour arrière : `theme-avant/` (les fichiers du thème avant modification).
- **Changé le 2026-11-03 à la demande de Raji** (« on dirait une 2e FAQ, c'est moche ») : la section affiche maintenant la description comme avant (titres, listes, gras), coupée après 9 lignes avec un fondu, et un bouton « Voir plus » qui déroule tout (« Voir moins » pour replier). Nom dans l'éditeur : « Texte SEO Voir plus ». Réglages : lignes visibles, taille du texte ordinateur et mobile. Sans JavaScript, le texte s'affiche en entier. Testé sur une copie du thème (mobile et ordinateur, avec et sans introduction), puis poussé en ligne et vérifié sur la vitrine : le HTML brut contient les 6 `<h2>` et tout le texte. Copie de test supprimée. Retour arrière : `outils-boutique/sauvegardes-2026-11-03/theme-avant-voir-plus/`.

## 4. Textes alternatifs

- **520 alts d'images produit corrigés.** 234 avaient un caractère cassé (« Sac � dos »), d'autres n'avaient plus leurs accents (« veterinaire », « integree »). Nouveau format : « Nom du sac : accroche de l'image » ou « Nom du sac, vue ». Avant/après : `alts-produits-avant-apres.json`.
- **16 images du thème** décrites en regardant chaque image : bannière d'accueil, blocs « bienfaits » des fiches, logo, gamelle, image du haut de la collection chaton.
- **14 gabarits de fiche** : le texte alternatif du bloc « bienfaits » valait partout « Image produit » ; il décrit maintenant l'image.
- **Icône cadeau du panier** (`snippets/cart-upsell-checkbox.liquid`) : elle n'avait pas d'attribut alt, ce que relevait l'outil du formateur sur toutes les pages ; elle prend l'alt du fichier.
- **2 images à la une d'articles** sans alt ; **4 alts d'images de collection** remis en forme.
- **Bloc Kit des 15 gabarits de fiche** : les vignettes du spray et de la gamelle, et l'image agrandie, avaient `alt=""` ; elles sont décrites.

## 5. WebP

- `convertir_webp.py` : chaque image PNG ou JPEG d'une fiche devient un nouveau fichier `.webp`, au même nom, à la même place, avec le même alt et la même variante. L'ancien est détaché de la fiche mais reste dans Contenu > Fichiers, donc aucun lien ne casse. Le journal de chaque remplacement est dans `webp-produits.jsonl`.
- `convertir_webp_articles.py` : même chose pour les images du blog (image à la une et images dans le texte). Journal dans `webp-articles.jsonl`, avec le texte de l'article avant modification.
- Le favicon reste en PNG exprès : c'est l'icône que Google affiche dans ses résultats. Les images Unsplash du blog sont déjà servies en WebP (`fm=webp`).

**Résultat, vérifié par l'Admin API le 2026-11-01 au soir :**
- Fiches : les 555 images sont en WebP. 385 ont été converties, sur 67 fiches, et leurs originaux passent de 878 Mo à 95 Mo (89 % de moins). L'ordre des images, leur nombre, les variantes et les alts sont identiques sur les 92 fiches.
- Blog : les 181 images à la une sont en WebP et toutes les images Shopify dans le texte le sont aussi (76 converties, 46 Mo à 20 Mo). Les 15 couvertures de 4 000 à 6 000 px ont été ramenées à 2 400 px : par exemple 2,5 Mo à 290 Ko.
- Thème : l'image du spray (15 gabarits de fiche) et l'ebook pointent vers leur version WebP. Il ne reste en PNG que le favicon et une section « Ils parlent de nous » qui n'est utilisée nulle part.
- Les anciens fichiers PNG et JPEG sont encore dans Contenu > Fichiers, détachés des fiches. Ils peuvent être supprimés dans quelques semaines si rien n'a bougé.

## 6. Bloc « Inclus avec votre sac », prêt mais pas en ligne

Demande de Raji (capture de la-fontaine-chat.com) : sous le choix du pack, sur toutes les fiches de sac, un bloc avec l'ebook (sa couverture), une carte cadeau de 20 € et la livraison offerte, adapté au mobile et à l'ordinateur.

- **Bloc** : `snippets/cadeaux-inclus.liquid`, appelé par un bloc `custom_liquid_cadeaux` placé juste après le pack dans les 14 gabarits des fiches de sac (75 fiches actives). Il ne s'affiche pas sur les accessoires (spray, harnais). Il n'a aucun prix barré : l'ebook et la carte ne sont pas vendus, et la livraison a toujours été gratuite. Testé sur une copie du thème, captures mobile et ordinateur relues.
- **Ebook** : le PDF de 17 pages fait le 2026-11-01 (`ebook-chat-calme-voyage/`) est dans Contenu > Fichiers, avec un lien court `le-sac-chat.com/ebook-offert` (redirection 301 vers le PDF). La couverture 3D du bloc est la nouvelle, sans « Meilleure vente » ni faux auteur. L'ancienne couverture, qui portait ces deux mentions, est encore en ligne sur la fiche bandoulière ; elle sera remplacée à la mise en ligne.
- **Envoi** : `envoyer_cadeaux.py` (6 tests). Pour chaque commande payée avec un sac, il crée une carte cadeau Shopify de 20 € valable 1 an, que Shopify envoie au client avec le lien de l'ebook, puis il étiquette la commande `cadeaux-envoyes`. Si la commande est annulée ou remboursée, il désactive la carte. Seules comptent les commandes passées depuis le 2026-11-01 à 23 h 48. Copie de travail et journal : `~/.claude/lesacchat/cadeaux/`.
- **Bloqué** : le mode auto de Claude Code a refusé d'installer la tâche launchd qui lance l'envoi toutes les 15 minutes (« Unauthorized Persistence »). Sans elle, la promesse ne serait pas tenue, donc le bloc n'est pas publié.
- **Mise en ligne, une fois l'envoi autorisé** : installer `~/Library/LaunchAgents/com.lesacchat.cadeaux.plist` (python3 `~/.claude/lesacchat/cadeaux/envoyer_cadeaux.py --ecrire`, toutes les 900 s), puis `python3 publier_cadeaux.py --ecrire`. Le script refuse de publier si l'envoi ne tourne pas ou si un gabarit a changé en ligne entre-temps. Les fichiers prêts sont dans `outils-boutique/cadeaux-a-publier/`.

**Mise à jour du 2026-11-02 : l'envoi passe par Klaviyo.** Raji a refusé la tâche sur le Mac (« non, utilise Klaviyo alors ») et a donné la clé du compte Klaviyo « Le Sac Chat » (VWbHT8, rangée dans `~/.claude/le-sac-chat-klaviyo.env`).
- Klaviyo ne crée pas de carte cadeau Shopify : le cadeau devient un **code de 20 € unique**. Remise Shopify « Code cadeau 20 € offert avec un sac » : 300 codes `MERCI-XXXXXXXX`, une utilisation chacun, sans minimum, sans date de fin. Ils sont chargés dans le coupon Klaviyo `CADEAU20` (alerte à 100 codes restants). Liste des codes : `~/.claude/lesacchat/cadeaux/cadeau20_codes.json`.
- Le bloc dit maintenant « Code cadeau 20 € · Pour votre prochaine commande », et « L'ebook et votre code cadeau vous sont envoyés par e‑mail juste après votre commande ».
- Trois flows en brouillon, textes dans [[Flows email]] : abandon de panier (3 mails), post-achat (3 mails), « Vos cadeaux » (5 min après une commande dont une ligne est dans une collection de sacs). La bandoulière a été ajoutée à « Tous nos sacs » pour que ses commandes comptent.
- `publier_cadeaux.py` refuse maintenant de publier tant que le flow « Vos cadeaux » n'est pas `live` dans Klaviyo. Le script `envoyer_cadeaux.py` et sa copie dans `~/.claude/lesacchat/cadeaux/` ne servent plus.
- Avant l'activation : domaine d'envoi `envoi.le-sac-chat.com` à poser chez GoDaddy, car le DMARC de le-sac-chat.com est en `p=quarantine`, et sans ce domaine les mails partiraient en indésirables.

**En ligne le 2026-11-02 vers 1 h.**
- Raji a posé le domaine d'envoi via Entri (Klaviyo → GoDaddy). Vérifié de l'extérieur : NS de `envoi` vers Klaviyo et TXT `klaviyo-site-verification=VWbHT8` présents ; site, `www` et DMARC inchangés.
- Raji a relu l'aperçu des 7 mails (artifact privé « Le Sac Chat · aperçu des 7 e-mails ») et a dit « go ».
- Le mode auto de Claude Code a refusé que je passe les flows en live par l'API. Raji les a donc activés dans l'interface : 3 flows et 7 mails `live`, relus par l'API.
- `publier_cadeaux.py --ecrire` a publié le snippet et les 14 gabarits (relus 14/14). Vérifié sur la vitrine : bloc présent sur une fiche sac à dos et sur la bandoulière (nouvelle couverture, l'ancienne a disparu), absent du spray. La copie de thème de test 207634137428 est supprimée.

## 7. Bundle « Choisissez votre pack » et vraie carte cadeau (2026-11-02)

**Bundle (en ligne, testé sur la vitrine en vrai panier) :**
- `snippets/pack-sac.liquid` remplace le bloc « Kit Premier Voyage » dans les 13 gabarits qui l'avaient. Le compte à rebours « Offre de bienvenue » et le bloc « Stock limité » sont retirés, comme proposé et accepté par Raji.
- 3 choix, sur le modèle de la-fontaine-chat.com :
  - le sac seul, avec le prix barré de la fiche ;
  - sac + harnais (+10 €) ;
  - kit voyage (+20 €, « Meilleure offre », coché par défaut).
  Les prix barrés des packs sont la somme des prix vendus séparément.
- Trois remises automatiques Shopify, qui demandent un sac dans le panier :
  - « Pack sac : harnais à 10 € avec un sac » (2366672372052) ;
  - « Pack sac : spray calmant à 10 € avec un sac » (2366672503124) ;
  - « Kit voyage : harnais et spray à 10 € chacun avec un sac » (2366672568660).
  Elles ne se cumulent pas : Shopify applique la meilleure. Paniers relevés : 69,99 / 79,99 / 89,99 €, et aucune remise sans sac.
- Piège : deux remises « achetez X, obtenez Y » ne peuvent pas utiliser le même sac. Le kit a donc sa propre remise sur 2 articles.
- Retour arrière : `sauvegardes-2026-11-01/theme-avant-bundle/`.
- La bandoulière garde son offre par lots (`custom_liquid_offre_lots`), à part.

**Vraie carte cadeau (prête, pas encore basculée) :**
- 150 cartes cadeaux Shopify de 20 € (solde réutilisable, sans date de fin), codes dans `~/.claude/lesacchat/cadeaux/cartes20.json`. Elles sont chargées dans le coupon Klaviyo `CARTE20`, qui alerte à 100 restantes.
- Mails réécrits (« carte cadeau », champ « Code de réduction ou carte-cadeau », le solde reste sur la carte). Deux flows v2 en brouillon : « Abandon de panier v2 » (UfQAwz) et « Vos cadeaux … v2 » (X4qNe8).
- Reste à faire : Raji passe les v2 en live et les anciens en brouillon dans Klaviyo, puis je publie `cadeaux-a-publier/snippets/cadeaux-inclus-carte.liquid` (texte « Carte cadeau 20 € · À utiliser sur tout le site »).
- La remise à codes `CADEAU20` (300 codes) ne servira plus.
- **Fait le 2026-11-02, avant la bascule des flows, à la demande de Raji** (« modifie la carte cadeau sur la fiche ») : l'ancien flow live puise dans le coupon `CADEAU20`. J'y ai chargé 20 vraies cartes cadeaux de plus (`cartes20_pont.json`) et retiré les 299 codes de réduction pas encore attribués. Il reste le code de test de Raji. Depuis, tous les mails « Vos cadeaux » envoient une vraie carte. Le bloc des fiches dit « Carte cadeau 20 € · À utiliser sur tout le site », vérifié en ligne. Les flows v2 n'apportent plus que le texte (« carte cadeau » au lieu de « code cadeau »).

**Piège rencontré :** quand on donne à un article une adresse d'image très grande (6 000 px) hébergée chez Shopify, l'article récupère du JPEG. Le CDN ne sert pas de WebP sans largeur au-delà d'une certaine taille. Il faut envoyer le fichier WebP lui-même, réduit à 2 400 px au plus.

## 8. Panier et page de paiement (2026-11-02)

Demandes de Raji : « dans le panier retire le truc avec le harnais », puis « met le nombre d'avis de tout le site comme ça je ment pas » sous le décompte. Ensuite, pour la page de paiement : « laisse le logo que j'ai donc retire l'ancien logo ».

**Panier (en ligne) :**
- La case « Ajoutez le harnais assorti » est coupée par le réglage du thème `enable_cart_upsell: false` (`config/settings_data.json`). Le pack de la fiche ajoute déjà le harnais. Le même réglage coupe le script du minuteur qui traitait le harnais comme un cadeau. Ce script le plafonnait à 1, et le retirait quand il était seul dans le panier : un harnais acheté seul disparaissait.
- Sous le minuteur, `snippets/cart-drawer.liquid` affiche « ★★★★★ Noté 4,9/5 sur 767 avis ». La note et le nombre sont lus en Liquid dans `shop.metafields.judgeme.all_reviews_rating` et `all_reviews_count`, et suivent donc Judge.me tout seuls.
- Le texte dit « avis », pas « clients satisfaits ». Judge.me ne compte que 2 acheteurs vérifiés sur les 767 avis. Les autres sont des avis importés.
- Testé sur une copie du thème (mobile et bureau, kit à 89,99 €), puis poussé en ligne. Retour arrière : `outils-boutique/sauvegardes-2026-11-02/theme-avant-panier/`.

**Page de paiement :**
- Elle affiche l'ancien logo (le sac dessiné, `Logo_Sac_a_Dos_Chat_Bleu_2C3E50_Rose_D98C7B_-_Edited.png`). Le site affiche « Le Sac Chat » en écriture (`logo_du_site_le_sac_chat.webp`).
- La boutique est au forfait Basic. L'API de personnalisation du paiement (`checkoutBranding`) y est refusée : elle demande Plus. Le logo se change donc seulement dans l'éditeur, à la main.
- J'ai déposé dans Fichiers le logo du site recadré en PNG : `logo-le-sac-chat-paiement.png` (921 × 239). Raji le choisit dans Paramètres > Paiement > Personnaliser > pinceau > Logo.
- Une ligne d'avis en haut du paiement est impossible au forfait Basic. Les blocs dans les étapes Informations, Livraison et Paiement demandent Plus. Les images de fond d'en-tête ne sont plus permises depuis février 2026. Le Basic n'autorise des blocs que sur les pages « Merci » et « Statut de commande ».
