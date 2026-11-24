---
type: methode
title: Google Merchant Center — le goulot d'étranglement de toute l'acquisition Google
cerveau: INTENTION
updated: 2026-08-29
tags: [merchant-center, gmc, flux-produit, shopping, conformite, dropshipping]
---

# 🛒 Google Merchant Center

> **Mission.** Obtenir puis **garder** un compte Merchant Center actif avec des produits approuvés. Sans ça, aucune annonce Shopping ne diffuse, aucune fiche gratuite n'apparaît, et tout le travail d'acquisition Google est à l'arrêt.
> **Entrées** : store Shopify complet (pages légales, livraison, retour), catalogue avec délais **constatés**, `BRIEF NICHE` § 0 (promesse de délai décomposée).
> **Sortie** : compte vérifié, domaine revendiqué, flux synchronisé, produits en statut approuvé — prêt pour [[01_CERVEAU_INTENTION_ET_VEILLE/Google_Ads_Search_PMax/Structures_Campagnes_Google]].
> **Hub du cerveau** : [[01_CERVEAU_INTENTION_ET_VEILLE/00_Cerveau INTENTION]].

---

## 1. Pourquoi ce fichier existe séparément

Merchant Center n'est pas un réglage de campagne, c'est une **condition d'existence**. La séquence de dépendance est brutale et strictement ordonnée :

```
pages légales complètes  →  compte GMC vérifié  →  domaine revendiqué
      →  flux synchronisé  →  produits approuvés  →  campagne Shopping
```

Chaque flèche est bloquante. Un store dont la page « Livraison » est vague ne fait pas échouer sa campagne : il fait **suspendre son compte**, et lever une suspension est long et incertain. C'est le seul endroit du pipeline où une erreur de rédaction sur une page annexe coûte des semaines.

> [!danger] Une suspension se paie cher
> Deux heures de vérification avant la première soumission valent mieux que trois semaines de compte bloqué. Et une pratique trompeuse ne se « corrige » pas en la déguisant : elle se supprime.

## 2. Ordre de mise en place

À exécuter dans cet ordre, jamais en parallèle — chaque étape révèle les manques de la précédente.

| # | Étape | Ce qui bloque si c'est bâclé |
|---|---|---|
| 1 | **Pages légales publiées et complètes** sur le store : mentions légales, CGV, politique de retour, politique de livraison, politique de confidentialité, contact réel | « informations professionnelles insuffisantes » — motif de refus le plus fréquent au premier passage |
| 2 | **Création du compte GMC** avec l'identité de l'éditeur (`00_CERVEAU_MERE/01_Constantes_Operateur` §1) | identité incohérente entre le compte et le site = signal de fraude |
| 3 | **Vérification et revendication du domaine** | sans revendication, aucun produit ne diffuse |
| 4 | **Paramètres de livraison et de retour** déclarés dans GMC, **identiques au site** | tout écart site/GMC est un motif de refus |
| 5 | **Connexion du flux** (Shopify natif ou application tierce) | — |
| 6 | **Première synchronisation, puis attente d'approbation** | les produits partent en attente, pas en diffusion. **Chemin critique du rétroplanning** : ~3 h en régime courant, **48 à 72 h au premier envoi** — c'est la borne haute qu'on planifie |
| 7 | **Contrôle des refus, correction, re-soumission** | tant qu'un refus traîne, il n'y a rien à diffuser — et chaque re-soumission repart pour un délai d'approbation |
| 8 | **Liaison GMC ↔ Google Ads** | campagne Shopping impossible à créer sans lien actif |

> [!check] Décision du 2026-08-15 — la liaison des deux comptes passe après le contrôle des refus, et le rétroplanning se cale sur 48-72 h
> Les étapes 7 et 8 sont **inversées** : on traite les refus, on re-soumet, on obtient des produits approuvés, **puis** on lie le compte marchand à celui de la régie. Le motif retenu est le plus simple et le seul démontrable : **aucune campagne Shopping ne se crée avant l'approbation des produits, donc la liaison faite plus tôt ne débloque rien** — elle occupe une case du plan de bataille sans rien produire, et elle donne l'impression d'avancer alors que le chemin critique est ailleurs. Le motif que le vault **écarte explicitement** : l'idée qu'un compte marchand en difficulté contaminerait le compte publicitaire lié. Elle est avancée par une source sans démonstration, aucune documentation de plateforme ne la confirme, et une inversion d'ordre ne se justifie pas par un mécanisme qu'on ne sait pas établir. L'élément que le cerveau ignorait et qui change son rétroplanning : l'approbation prend de l'ordre de **3 heures en régime courant, mais 48 à 72 heures au premier envoi** — c'est la borne haute qui se planifie, et elle tombe pendant les étapes 6-7 du pipeline, pas à l'étape 9. Une re-soumission après refus recommence ce délai : c'est ce qui rend le contrôle des refus bloquant plutôt qu'accessoire. La consigne d'exécution stricte du § 2 est maintenue, seul l'ordre change. Sources et divergences : `wiki/entities/Google Merchant Center`.

> [!check] Décision du 2026-08-22 — le facteur temps entre les étapes est lui-même un facteur de suspension
> Le § 2 ordonnait les étapes sans dater les attentes entre elles. Le corpus EcomBoss (module 4) apporte quatre bornes, toutes `asserted` par un formateur, retenues parce qu'elles ne coûtent que du calendrier et couvrent un risque que rien d'autre ne couvre :
> **Un — incubation SEO d'environ 14 jours avant l'étape 2.** Le GMC ne se connecte pas à un site publié de la veille : on attend que la Search Console remonte des requêtes et que des pages entrent dans l'index. **Deux — le compte Google Ads ne se crée pas avant l'approbation des produits.** Plus strict que l'inversion 7↔8 déjà actée : ce n'est pas seulement la *liaison* qui attend, c'est la *création* du compte. **Trois — 48 h après l'approbation avant de créer le compte Ads, puis 24 h après création et liaison avant la première campagne** — le temps que les deux systèmes se synchronisent. **Quatre — dernière passe avant l'étape 5 : le check-up d'incohérences par IA.** Donner le sitemap produits (`/sitemap.xml`) à un modèle avec pour consigne de visiter chaque URL et relever ce qui bloquerait le GMC : matière de fiche contredite par les caractéristiques, référence à une marque ou un artiste dans les titres et balises alt (produit à masquer des canaux de vente), politique annonçant une livraison gratuite que le checkout facture, horaires différents entre footer et page contact, pays des politiques ≠ pays configurés. La démonstration de la source attrape une « livraison gratuite » fantôme qualifiée par l'auteur de blocage immédiat. Sources : `wiki/sources/2026-08-20-ecom-boss-module-04-d-timeline-pour-passer-en-shopping`, `wiki/sources/2026-08-16-ecom-boss-module-04-le-check-up-final-avant-de-lancer-le-gmc`.

## 3. La règle du délai décomposé — le piège n°1 du dropshipping

C'est la contrainte la plus mal comprise et celle qui coûte le plus cher en modèle dropshipping.

Merchant Center exige que les délais affichés **sur le site** soient identiques et **décomposés** comme ceux déclarés dans le compte :

```
délai de traitement    2-4 jours ouvrés
délai d'acheminement   7-10 jours ouvrés
────────────────────────────────────────
délai total annoncé    9-14 jours ouvrés
```

| Formulation | Verdict |
|---|---|
| « traitement 2-4 j ouvrés + acheminement 7-10 j ouvrés = 9-14 j ouvrés » | conforme |
| « 9-14 jours ouvrés » (total seul, sans le détail) | expose au blocage |
| « environ 15 jours en moyenne » | expose au blocage |
| « livraison rapide » | expose au blocage |

Source : `wiki/sources/2025-01-16-guide-complet-google-ads-2025-comment-lancer-des-publicites` @00:22:31, label `asserted`. Concept : `wiki/concepts/Délai de livraison annoncé`. Catalogue du wiki : `wiki/index`.

> [!warning] Convergence gate HALAL × plateforme
> L'exigence Google (délai exact, décomposé, tenu) dit **exactement la même chose** que le gate religieux : annoncer un délai vrai et tenable, ≤ 30 jours. Contrainte commerciale et contrainte religieuse convergent ici. Il n'y a donc aucun arbitrage à faire — et aucune excuse à ne pas la respecter.

> [!important] L'identité littérale vaut à l'intérieur d'un store, pas d'un store à l'autre
> La règle ci-dessus exige que la formulation du délai soit **recopiée au mot près** entre la page Livraison, le paramétrage du compte marchand et le champ du flux. Elle ne dit rien de ce qui se passe entre deux stores du vault, et la formule standard du modèle sur-commande est précisément le genre de phrase qui les relie tous. Les deux exigences sont compatibles et la règle est écrite dans [[01_CERVEAU_INTENTION_ET_VEILLE/Referencement_Semantique/Netlinking_et_Autorite|Netlinking & autorité]] § 4 : **identité littérale dans un store, formulation propre à chaque store.** Chacun rédige la sienne à partir de ses propres délais constatés — la décomposition reste obligatoire, le total nu et l'approximation restent refusés.

**Conséquence opérationnelle en dropshipping** : le délai déclaré vient d'une **commande test réellement passée et reçue**, jamais du délai annoncé par le fournisseur. Un produit dont le délai n'est pas `vérifié` au sens de `00_CERVEAU_MERE/02_Catalogue_Produits` ne part pas au flux. Pas de commande test → pas de produit dans GMC.

## 4. Pages exigées par Merchant Center

GMC ne lit pas seulement le flux : il **crawle le store**. Ces pages sont contrôlées.

| Page | Ce qui doit y figurer | Erreur qui suspend |
|---|---|---|
| Mentions légales | identité de l'éditeur, forme juridique, SIREN, TVA, adresse, directeur de publication, hébergeur | page absente ou générique copiée d'un modèle |
| Contact | moyen de contact **réel** et répondant : email au minimum, plus téléphone et **horaires du service client** | formulaire seul, adresse morte, horaires différents du pied de page |
| CGV | conditions de vente, paiement, exécution de la commande | absentes |
| Politique de livraison | zones, délais **décomposés**, frais, transporteur, **heure limite de préparation** avec son fuseau | délai vague ou incohérent avec GMC, cutoff absent |
| Politique de retour | délai (≥ 14 j), procédure, qui paie le retour **sans condition de prix**, **formulaire de rétractation** en annexe des CGV, délai de remboursement | « nous contacter » sans procédure, retour gratuit conditionné à un montant |
| Confidentialité / RGPD | données collectées, finalité, droits, cookies | bannière non conforme |
| Transparence dropshipping | fonctionnement expliqué avant achat | dissimulation — refus du gate **et** signal de tromperie côté Google |

> [!check] Ajout du 2026-08-29 — trois exigences que la table ne portait pas, relevées sur un pack de gabarits FR
> **Un, les frais de retour n'admettent aucune condition de prix.** La table disait « qui paie le retour » : il faut lire une seule option, à la charge du client ou gratuits, jamais « gratuit au dessus de X € ». Un seuil rend la politique refusable, alors même qu'elle est plus généreuse que la loi. **Deux, la page de livraison porte une heure limite de préparation de commande, avec son fuseau explicite.** C'est le cutoff des paramètres de livraison du compte marchand, et il décale le premier jour ouvré de toute la décomposition du § 3. Une page qui annonce un délai de traitement sans dire à partir de quand il court est incomplète. **Trois, la procédure de retour se matérialise par un formulaire de rétractation en annexe des CGV.** Le § 4 exigeait une « procédure » sans nommer la pièce, ce qui laissait passer un paragraphe descriptif. Le formulaire est ce qui rend la procédure opposable et vérifiable par un crawl. S'ajoute la page contact, qui porte désormais les **horaires du service client** : ils sont l'un des points que le check-up d'incohérences du § 2 compare entre le pied de page et la page contact. Gabarits corrigés et prêts à remplir : `03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Configuration_Shopify/Pages légales (gabarits FR)`. Source et divergences : `wiki/sources/2026-08-29-pack-pages-legales-fr-gmc`.

## 5. Le flux produit

Le flux est la pièce la plus fragile : une erreur de prix suspend la diffusion.

| Champ | Attendu | Piège FR/EU |
|---|---|---|
| `id` | identifiant stable et unique | le changer casse l'historique du produit |
| `title` | produit + attributs distinctifs, mot-clé tôt, ~150 caractères max | texte promotionnel ou MAJUSCULES : refus |
| `description` | factuelle et complète | HTML, liens, mentions promotionnelles |
| `link` | URL canonique en https | redirection, 404, page nécessitant un compte |
| `image_link` | image produit propre, produit seul, fond net | filigrane, texte incrusté, bandeau promo : refus |
| `availability` | `in stock` / `out of stock` — **réelle** | disponibilité mensongère : suspension |
| `price` | prix **TTC en EUR**, identique au centime à celui de la page | écart flux/page : cause de refus la plus fréquente |
| `sale_price` + `sale_price_effective_date` | uniquement si le prix de référence a **réellement** été pratiqué | prix de référence fictif : pratique trompeuse et refus |
| `brand`, `gtin` / `mpn` | identifiants réels ; `identifier_exists: false` si aucun GTIN | inventer un GTIN : jamais |
| `condition` | `new` / `used` / `refurbished`, exact | — |
| `shipping` | frais et délais réels par zone, décomposés | délai qui ne peut être tenu |
| `google_product_category`, `product_type` | catégorisation correcte et précise | mauvaise catégorie = requêtes hors sujet et budget perdu |

> [!note] Le titre du flux n'est pas le titre commercial
> Sur Shopping, l'annonceur ne choisit pas ses mots-clés : Google se nourrit du **titre et de la description du flux**. Un nom commercial opaque (« Plantina XV2 ») ne capte rien — c'est le titre SEO qu'il faut envoyer (« plante verte sur pied »). Voir `wiki/concepts/Flux produit` et [[01_CERVEAU_INTENTION_ET_VEILLE/Referencement_Semantique/Mots_Cles_SEO_GEO]].

> [!check] Décision du 2026-08-15 — le titre SEO est une couche de traduction, pas un renommage, et il se construit depuis le libellé réellement tapé
> Le fichier affirmait qu'il fallait envoyer autre chose que le nom commercial sans jamais dire par quel moyen, ce qui laissait le choix entre saboter le branding et ne rien capter. Le moyen existe et il est natif : les champs **titre et description SEO** de la boutique servent de couche de traduction — ils envoient à la régie marchande un libellé bâti sur les termes que les gens tapent réellement, **sans toucher à la fiche que le client voit**. Le branding reste sur la page, le référencement part au flux, et l'arbitrage Brand-avant-SEO du SHIP GATE n'a plus à être tranché ici parce qu'il n'y a plus de conflit. Méthode de construction, dans cet ordre : partir du libellé le plus recherché **qui décrit réellement le produit** — repris de la carte de mots-clés, jamais inventé au flux — puis bâtir le titre autour, en plaçant ce libellé en tête, parce que la vignette tronque le titre bien avant la longueur admise par le champ. La borne de troncature qui circule dans le corpus — de l'ordre de soixante-dix caractères — est une **valeur de passage** : elle est relevée sur une interface à une date donnée, sans mesure publiée, et elle bouge avec l'affichage. On la vérifie sur l'aperçu réel au moment du build plutôt que de la réciter. Cela referme la boucle entre [[01_CERVEAU_INTENTION_ET_VEILLE/Referencement_Semantique/Mots_Cles_SEO_GEO|Mots-clés SEO & GEO]] et ce fichier, qui n'étaient reliés que par un renvoi : le titre de flux devient une **ligne du tableau de mapping**, pas une décision prise au moment de brancher l'application. Sources et divergences : `wiki/concepts/Flux produit`.

### L'image du flux : dimensions et ratio

Le § 4 dit ce que l'image ne doit pas contenir. Il ne disait pas quelle taille elle doit faire, et c'est la question qui se pose au moment de produire les visuels.

**Merchant Center n'impose aucun ratio.** Il impose une taille et un poids :

| Contrainte | Valeur |
|---|---|
| Côté minimum, hors vêtement | 100 × 100 px |
| Côté minimum, vêtement | 250 × 250 px |
| Recommandé par Google | 800 × 800 px au moins |
| Plafond | 64 mégapixels, fichier ≤ 16 Mo |
| Formats | JPEG (préféré), PNG, GIF non animé, BMP, TIFF, WebP |
| Occupation du cadre | produit sur 75 à 90 % de l'image |

**Le carré n'est pas exigé, il reste le bon choix.** Les emplacements Shopping (grille de résultats, onglet Shopping, fiches gratuites) affichent la vignette dans un conteneur carré. Une image 4:3 ou 16:9 y entre avec des bandes vides, et le produit paraît plus petit que celui du concurrent affiché à côté. C'est une perte de CTR, **pas un motif de refus** : ne jamais présenter le 1:1 comme une règle de conformité, la confusion ferait retoucher des images conformes pendant qu'un vrai motif de refus passe inaperçu.

**Le 1:1 devient une exigence ailleurs : Performance Max.** Les visuels d'un asset group ne sont pas les images du flux, et eux ont des ratios imposés :

| Ratio | À produire | Statut |
|---|---|---|
| 1:1 carré | 1200 × 1200 | obligatoire |
| 1.91:1 paysage | 1200 × 628 | obligatoire |
| 4:5 portrait | 960 × 1200 | recommandé (Discover, mobile) |
| Logo 1:1 | 1200 × 1200 | obligatoire |
| Logo 4:1 | 1200 × 300 | recommandé |

**Consigne de production.** Générer un master en 2000 × 2000, fond neutre, produit sur environ 85 % du cadre : il sert le flux et le carré PMax. Les ratios paysage et portrait se dérivent en **étendant le fond**, jamais en recadrant, parce qu'un recadrage coupe le produit et fait retomber sous le seuil des 75 %. La recette img2img sait étendre un décor, c'est le geste à demander.

**Piège du produit vertical.** Un arbre à chat de 165 cm laisse beaucoup de vide latéral dans un carré. Le 4:5 le sert mieux à l'écran, mais le flux reste carré : deux jeux d'images, pas un. Le constat vaut pour toute niche à produit haut et étroit.

Règles de contenu inchangées, elles priment sur tout réglage de taille : produit seul, aucun visage d'homme, aucune femme, aucun filigrane ni texte incrusté (§ 4 et `00_CERVEAU_MERE/04_Conformité HALAL`).

### Source du flux : natif ou application

| Option | Ce qu'elle couvre | Quand la retenir |
|---|---|---|
| **Shopify → Google & YouTube (natif)** | synchronisation de base, gratuite | catalogue simple, peu de variantes, pas de réglage fin |
| **Application tierce** (`wiki/entities/Simprosys`, `wiki/entities/Nabu` pour le seul pixel) | mapping champ par champ, gestion des variantes, titres/descriptions SEO, UTM, suivi de conversion | dès que le titre du flux doit différer du titre de la fiche, ou que les variantes comptent |

Arbitrage variantes : **toutes les variantes** quand la couleur ou la taille est le critère d'achat (une requête « plante rouge » ne doit pas renvoyer la verte) ; **première variante seulement** quand les déclinaisons sont secondaires. Le critère est « le client tape-t-il l'attribut ? », relevé sur la carte de mots-clés — jamais le confort d'administration du catalogue.

Dans une application tierce, deux réglages commandent tout le reste et se posent en premier : **titre par défaut ou titre SEO** — c'est le point d'entrée de la couche de traduction ci-dessus, et l'oublier annule tout le travail de mots-clés — et le **traitement des variantes** ci-dessus. Le reste (mapping des autres champs, UTM, pose du pixel) suit sans arbitrage. Une même application peut couvrir le flux **et** le suivi de conversion, là où ce cerveau les traite dans deux fichiers ; c'est aussi une différence de coût, puisqu'une alternative limitée au seul pixel impose un second abonnement pour le flux.

> [!warning] Aucune de ces applications n'est évaluée
> Les outils cités sont des **pointeurs**, pas des recommandations : la source du corpus les conseille sans comparaison, sans test publié et sans critère de choix, et le vault ne dispose d'aucune mesure propre. Toute adoption suppose une comparaison menée séparément — fonctionnalités réellement utilisées, tarif vérifié à la date du choix, et vérification que le titre SEO part bien au flux.

## 6. Refus et suspensions

| Motif | Déclencheur concret | Correction |
|---|---|---|
| Écart de prix ou de disponibilité | flux non synchronisé avec le store | resynchroniser, vérifier devise et TTC, recontrôler après mise à jour |
| Informations professionnelles insuffisantes | mentions légales, coordonnées ou politique de retour absentes ou incomplètes | publier des pages complètes et spécifiques, pas un modèle générique |
| Politique de retour manquante ou vague | page absente ou générique | page dédiée : délai, procédure, qui paie, délai de remboursement |
| Délai de livraison incohérent | site et GMC ne disent pas la même chose, ou total sans décomposition | aligner au mot près, décomposer traitement + acheminement |
| Représentation trompeuse | promesse invérifiable, prix barré fictif, avis fabriqués | supprimer la pratique, refondre la page, demander un réexamen — jamais contourner |
| Image non conforme | filigrane, texte promo incrusté, visuel générique | image produit propre (produit seul, plan objet, mains ; aucun visage) |
| Produit interdit ou restreint | catégorie sensible, allégation santé | vérifier la politique en vigueur **avant** de lister |
| Site incomplet | checkout cassé, page produit inaccessible, frais de port non annoncés | corriger avant re-soumission |

### 6 bis. Lever une suspension — les deux motifs et leurs trames (2026-08-22)

La table ci-dessus diagnostique ; cette section lève. Deux motifs couvrent l'essentiel des suspensions, ils ne tombent jamais ensemble, et leurs voies de sortie diffèrent. Source : corpus EcomBoss module 4, tout `asserted` (formateur, aucune mesure publiée).

**Misrepresentation (déclaration trompeuse)** — le motif n°1. Il sanctionne le mensonge **et** l'absence, l'incohérence ou l'opacité d'information ; il bloque toute diffusion Shopping et PMax. Trame de levée, dans l'ordre : lire le reproche exact → coordonnées complètes (adresse physique, téléphone **réellement joignable** — Google peut appeler —, email pro, page à propos sans rien de faux) → footer complet (CGV, confidentialité, retour, expédition, mentions légales, RGPD si UE) → cohérence flux ↔ site (prix, dispo, GTIN/MPN corrigés à la main) → délais identiques au mot près partout (§ 3) → zéro lien mort, zéro icône sociale sans lien, zéro page d'erreur → relecture par un tiers → **appel en révision manuelle**. Si l'appel échoue : supprimer le GMC et en recréer un **après 48 h** (le temps que Google délie l'administrateur), ou prestataire spécialisé Fiverr/Upwork (« GMC unblock », ~50-100 €, filtré au volume d'avis — déblocage annoncé 2 cas sur 3). Distinction maintenue avec l'anti-pattern 6 : un second compte **en parallèle** d'une suspension grille le domaine ; la voie ci-dessus est **séquentielle** — suppression, délai, recréation.

**Website Needs Improvement** — plus rare, bien plus facile : le site est conforme mais l'expérience jugée insuffisante. Spécificités : le **support Google est joignable** sur ce motif (impossible en Misrep) et dit ce qui bloque ; checklist propre : .com, zéro contenu par défaut, collections sectionnées, et pages contact **et** suivi de commande portant chacune les coordonnées complètes (nom, SIREN, téléphone, email, adresse).

> [!check] Décision du 2026-08-22 — la méthode Forcing est gardée, comme méthode de secours
> Après 2-3 échecs de la voie classique, la source propose de **provoquer volontairement** la première Misrepresentation au jour 1 : lancer les campagnes sans respecter les 48 h du § 2, encaisser les trois erreurs qui tombent (validation d'identité Ads, Misrep GMC, validation d'identité GMC), valider l'identité côté Ads, **délier** les comptes, valider côté GMC, faire appel. Prémisse du formateur : ~90 % des GMC prennent au moins une Misrep — autant la purger dans des conditions contrôlées. **Arbitrage Raji** : le « jamais contourner » de la table § 6 vise la tromperie de l'acheteur, pas le séquencement de la procédure Google ; le Forcing ne ment à aucun client et reste dans le périmètre — zone grise ToS assumée, réservée au cas d'échec répété, jamais méthode par défaut. Sources : `wiki/sources/2026-08-16-ecom-boss-module-04-m-methode-2-forcing`, `wiki/sources/2026-08-20-ecom-boss-module-04-g-suspension-gmc-misrepresentation`, `wiki/sources/2026-08-20-ecom-boss-module-04-h-suspension-gmc-website-needs-improvement`. Ce que le gate rejette dans la même source : « un petit peu faux mais pas trop » (rejeté le 2026-08-22 — pas de mensonge, quel que soit le dosage).

## 7. Fiches gratuites — ce qu'on oublie de faire

Un compte GMC approuvé rend le catalogue éligible aux **fiches produit gratuites** de l'onglet Shopping, sans aucune dépense publicitaire. C'est le seul trafic Google qui ne coûte rien et il ne demande qu'une chose : que le compte soit propre. À activer systématiquement, avant même la première campagne payante.

## 8. Anti-patterns

1. **Soumettre le flux avant d'avoir fini les pages légales** — le compte part au refus dès le premier crawl, et le dossier démarre avec un historique négatif.
2. **Déclarer le délai fournisseur au lieu du délai constaté** — défaut n°1 du dropshipping, sanctionné par la plateforme **et** par le gate.
3. **Annoncer le délai total sans le décomposer** — conforme en apparence, exposé au blocage en réalité.
4. **Inventer un GTIN** pour éviter un avertissement. Le champ `identifier_exists: false` existe exactement pour ce cas.
5. **Laisser le titre commercial partir au flux** quand il ne décrit pas le produit — l'annonce ne capte alors aucune requête.
6. **Contourner une suspension** en ouvrant un second compte. C'est détecté, et ça grille le domaine.
7. **Oublier les fiches gratuites** et payer pour du trafic qu'on aurait eu sans dépenser.
8. **Traiter GMC comme une étape d'ads** — c'est une étape de **build**, à préparer pendant les étapes 6-7 du pipeline, pas à découvrir à l'étape 9.
9. **Planifier sur 3 heures d'approbation** alors que le premier envoi peut demander deux à trois jours — et une re-soumission autant.
10. **Lier les comptes avant d'avoir traité les refus** : ça ne débloque rien et ça masque le vrai chemin critique.
11. **Recopier la phrase de délai d'un store précédent** parce qu'elle avait passé le contrôle : identité dans le store, variation entre stores (§3).
12. **Décider le titre du flux au moment de brancher l'application** au lieu de le sortir de la carte de mots-clés.

## 9. Definition of done

- [ ] Les 7 pages du §4 publiées, complètes et spécifiques au store — aucune copiée d'un modèle générique.
- [ ] Compte GMC créé avec l'identité exacte de l'éditeur, domaine vérifié et revendiqué.
- [ ] Délais **décomposés**, identiques au mot près entre la page Livraison, le paramétrage GMC et le champ `shipping` du flux.
- [ ] Chaque produit du flux a un délai issu d'une **commande test reçue**, pas d'une annonce fournisseur.
- [ ] Prix TTC identiques au centime entre flux et pages produit ; disponibilité réelle.
- [ ] Images conformes : produit seul, aucun visage d'homme, aucune femme, aucun filigrane ni texte incrusté.
- [ ] Images au format : carrées, 800 × 800 px minimum, produit sur 75 à 90 % du cadre.
- [ ] Aucun `sale_price` sans prix de référence réellement pratiqué, avec sa période.
- [ ] Titre de flux issu de la carte de mots-clés, envoyé par le champ SEO, libellé recherché placé en tête et longueur vérifiée sur l'aperçu réel — la fiche visible par le client n'a pas été modifiée pour autant.
- [ ] Délai de l'approbation planifié sur sa **borne haute** (48-72 h au premier envoi), pendant les étapes 6-7 du pipeline.
- [ ] Produits en statut approuvé, zéro refus non traité — **avant** toute liaison de comptes.
- [ ] Fiches gratuites activées.
- [ ] Liaison GMC ↔ Google Ads faite **en dernier**, une fois les produits approuvés — passage de relais à [[01_CERVEAU_INTENTION_ET_VEILLE/Google_Ads_Search_PMax/Structures_Campagnes_Google]].

---

## Recette métiers Google (Assistant) : lire les motifs de refus

Métier Mac `merchant_motifs` (Cortex : chantier Suivi Google). L'Assistant lit, il n'écrit jamais dans Merchant Center.

**Gestes**
- Surface « fiches gratuites » : URL directe avec `marketingMethod=1`. Surface « annonces » : `marketingMethod=16`.
- Motifs détaillés : `/mc/products/diagnostics/accountissues` (liste des problèmes de compte et de produits, avec le nombre de produits touchés).
- Le compte Google se choisit par l'e-mail du compte : `authuser=<email>` dans l'URL, jamais en cliquant sur le sélecteur de comptes.
- Tout clic dans l'interface (hors lecture d'une URL directe) demande d'abord l'accord de Raji.
- Relever pour chaque motif : libellé exact, nombre de produits, jusqu'à 3 exemples (titre et id), lien d'aide https s'il existe. Relever aussi si une vérification d'identité est demandée et son texte.
- Comparer ensuite avec le total de refusés lu par l'API Merchant, par surface.

**Interdits**
- Ne jamais cliquer « Demander un examen », « Contester », ni cocher une attestation ou une déclaration.
- Ne jamais toucher aux sitemaps, aux liaisons de comptes ni aux règles du flux.

**Livrable** : `Niches/<niche>/merchant-motifs-<jour>.json`, vérifié par `python3 _Scripts/verifier_metier.py merchant_motifs Niches/<niche> --handle <jour>` (écrit `verif-merchant_motifs-<jour>.json`).

```json
{ "jour": "AAAA-MM-JJ", "compte": "<id>",
  "surfaces": [{ "surface": "gratuit|annonces",
                 "motifs": [{ "libelle": "str", "produits": 0, "exemples": [{ "titre": "str", "id": "str" }], "aide": "https://... ou null" }] }],
  "identite": { "requise": false, "texte": null },
  "merchant_api": { "gratuit": { "refuses": 0 }, "annonces": null } }
```

Fautes : forme, motif sans surface ou sans nombre, plus de 3 exemples. Avertissement « l'interface et l'API divergent » quand la somme des produits d'une surface s'écarte de `merchant_api.<surface>.refuses` de plus de 10 % : jamais une faute, on le dit à Raji.
