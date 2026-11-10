---
type: methode
title: Recette carrousel produit — img2img ChatGPT (réf concurrent + produit réel)
updated: 2026-09-09
tags: [ecom, images, carousel, img2img, chatgpt]
---

# 🖼️ Recette carrousel produit (img2img ChatGPT)

> Produire la galerie produit Shopify en régénérant la **mise en scène des meilleurs concurrents** avec **notre produit gardé 1:1**. Méthode adaptée du système Vinted (`/Users/rajirahoui/Documents/Vinted/Obsidian Vinted/_Ressources/MÉTHODE - Carousel img2img (pipeline complet).md`) — décision du 2026-08-22.
> Amont : le teardown fournit les carrousels décomposés slide par slide → [[03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Teardown concurrents (recette)]] + [[03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Grille teardown (gabarit)]]. La direction visuelle vient du [[02_CERVEAU_CREATION_ET_CONVERSION/BRIEF NICHE (template)|BRIEF NICHE]] §direction_art. Hub : [[TECHNIQUE]].

> [!important] Partage des moteurs image (amende la constante CLAUDE.md du 2026-08-22)
> **Carrousels produit = cette recette (ChatGPT img2img via Playwright).** Le double-attachement de références et la fidélité produit img2img sont le cœur de la méthode.
> **Tout le reste** (bannières, visuels de sections, créas ads) = `mcp nanobanana`, comme avant.

## 0. Règle d'or (héritée Vinted, non négociable)

Le **produit reste identique** : jamais déformer, jamais inventer une couleur, forme, logo, matière, taille. Ce que l'acheteur reçoit = ce qu'il voit. On ne change QUE le décor, la lumière, la mise en scène. Un imprimé/logo complexe dérive à la génération → le garder hors champ ou en macro réelle (vraie photo), pas en génération.

## 1. Sourcing des références (GATE avant toute génération)

1. **Réfs concurrent** : télécharger le carrousel du concurrent retenu au teardown → `_Scripts/dl_gallery.sh <url_produit> Niches/<niche>/refs/<produit>/`. Les stores Shopify exposent `…/products/<handle>.json` (galerie complète propre) ; sinon le script parse le HTML ; sinon Playwright à la main.
2. **Vraies photos produit** : galerie fournisseur → `node _Scripts/dl_product_images.mjs <url_produit> Niches/<niche>/refs/<ae|temu>-<id>/`, qui sort `galerie/`, `variantes/`, `description/` **et** `fiche.json` / `fiche.md` avec les specs. Sur AliExpress et Temu, `dl_gallery.sh` ne ramène qu'une image — voir [[03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Design_et_UX/Recette fiche fournisseur (Chrome CDP)]]. Les **vraies** caractéristiques (dimensions, matière, couleurs réelles, contenu du colis) sont dans `fiche.json` : fiche fournisseur = seule source des specs affichables.
3. ❗ Pas de génération sans les deux jeux de photos réels et vérifiés.

> [!danger] Statut légal des réfs concurrent
> Les photos concurrent servent à **analyser et référencer la mise en scène**, point. Jamais publiées telles quelles (droit d'auteur), jamais recadrées-republiées, et **aucun logo, watermark, packaging ou texte concurrent** ne doit survivre dans un rendu. Un rendu où un élément de marque concurrent apparaît → poubelle, régénérer.

## 2. Génération — 1 produit = 1 chat ChatGPT

- **UN CHAT PAR CARROUSEL** (anti-throttle + anti-contamination). Terminer et valider un carrousel avant d'ouvrir le produit suivant ; aucune image d'un autre produit dans le contexte du chat.
- Chaque slide = **2 références attachées** dans le composer :
  1. la photo concurrent (la mise en scène à reproduire),
  2. la vraie photo de NOTRE produit (ce qui doit rester identique).
- Upload : Playwright `setFiles` d'abord ; si Chrome refuse → **glisser-déposer depuis le Finder** dans le composer (secours éprouvé côté Vinted), puis reprendre.
- **Prompt = double LOCK** (gabarit) :

```text
Use ONLY the two images I just attached.
Image 1 = staging reference: reproduce its composition, camera angle, lighting, mood and background.
Image 2 = the product: keep it EXACTLY identical — shape, color, proportions, logo, material, finish. Do not redesign it.
Replace the product in image 1 by the product of image 2.
Remove any brand name, logo, watermark or text coming from image 1.
No visible male face (crop at neck / from behind). No women in frame.
Photorealistic, 4K, square 1:1 [ou 4:5 selon le thème].
```

- **Direction visuelle stable** : en régime continu, la cover validée devient la référence d'environnement des slides suivantes (l'attacher en 3e image si dérive). En régime varié (§ 8), la photo fournisseur reste le verrou commun du produit et chaque décor change réellement ; la cohérence vient du niveau de gamme, du format et du traitement photographique.

## 3. Structure du carrousel (tout vient du TEARDOWN — nombre, ordre, types)

> [!important] Le nombre d'images EST figé : dix, toujours — décision de Raji du 2026-09-13, voir « Dix images, toujours » plus bas. Ce paragraphe ne vaut plus que pour l'**ordre** et les **types** de slides, jamais pour le compte.

Le carrousel se calque sur celui du concurrent gagnant : la décomposition slide par slide ([[03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Grille teardown (gabarit)]] §carousel) donne le **nombre de slides**, l'ordre, les types et leur dosage — adaptés à la niche et au produit. Si deux concurrents dominants structurent différemment, prendre celui dont le funnel matche notre angle (BRIEF §angle), pas un mélange.

Invariants quels que soient la niche et le concurrent :
- cover en 1er, **cover sans texte** ;
- pour un luminaire décoratif, la cover validée est un **packshot intégral sur fond blanc pur** : pavillon, câbles et luminaire visibles, sans meuble, décor, accessoire ni ombre lourde ;
- chaque slide justifiée par un champ du BRIEF (persona, objection, preuve) — une slide du concurrent qui ne répond à aucune objection de NOTRE persona saute ;
- toute valeur affichée (dimension, claim, contenu colis) = fiche fournisseur ou preuve réelle, sinon la slide n'existe pas ;
- texte autorisé sur slides dimensions/infographie, jamais sur la cover.

Briques disponibles (checklist, à doser selon le teardown) : packshot cover · lifestyle persona · usage/porté/en main (échelle réelle, faceless) · macro détail matière/mécanisme · dimensions cotées · infographie bénéfices · contenu du colis · avant/après réel · variantes réelles.

Adaptations vs Vinted : nombre d'images calqué sur le concurrent (pas la règle 7-12), pas de slides « défauts » (produit neuf) mais **transparence dropshipping/délai dans la fiche**.

## 4. QC puis gate (avant intégration au store)

Chaque slide comparée à :
1. **la vraie photo produit** — coupe, couleur, proportions, logo identiques ? infidèle → régénérer ;
2. **le régime visuel** — continu : même environnement, palette et lumière que la cover ; varié : décor réellement distinct, mais même niveau de gamme, format et qualité photographique. Une image refaite d'après une référence (angle d'un concurrent, par exemple) garde la lumière du carrousel, jamais celle de la référence : le 2026-10-19, l'image 3 de la table basse refaite « style Homary » est sortie en plein jour au milieu de neuf images du soir, et Raji l'a rejetée. Contrôle : la poser à côté de l'image 1, même pièce, même heure, même lampe ;
3. **la checklist de fidélité** — 0 élément de marque concurrent, 0 chiffre/claim inventé sur les infographies, dimensions = fiche fournisseur au mm.

Gate : carrousel complet (même nombre de slides que la structure décidée au teardown), direction visuelle continue, toute valeur affichée sourcée fiche fournisseur. Un critère rate → on n'intègre pas au store. Les visuels validés vont dans `Niches/<niche>/assets/` et sont branchés à l'étape 6 (voir `📖 PLAYBOOK`).

## 5. Scripts

| Script | Rôle | Statut |
|---|---|---|
| `_Scripts/dl_gallery.sh <url> <dossier>` | télécharge la galerie d'une page produit (Shopify `.json`, sinon parse HTML) | ✅ fonctionnel |
| `_Scripts/dl_product_images.mjs <url> <dossier>` | fiche fournisseur AliExpress/Temu complète : photos toutes catégories + specs, via Chrome CDP | ✅ fonctionnel |
| `_Scripts/carousel_samechat.sh` | pilote ChatGPT via Playwright : ouvrir le chat, attacher les 2 réfs, envoyer le prompt, récupérer le rendu | 🚧 squelette — sélecteurs à capturer au premier carrousel réel (convention Vinted : on cracke en live) |

Toute amélioration testée en live → recopier dans `_Scripts/` (versionné).

---

## 6. Grammaire du carrousel — arrêtée le 2026-08-29 (teardown sac-cabine + corpus)

> Le § 3 dit que la structure vient du teardown. Ce § dit **comment une slide est composée** une fois son rôle décidé. Valable toutes niches.

### Ce que le corpus impose

- **Jamais moins de 5 slides**, viser 10 à 15 (La Meute, live Google Ads du 05/02/26). « C'est très compliqué de convertir avec deux images. »
- **On contre les objections et on met en avant les bénéfices dès la SECONDE slide.** La première part dans Shopping : elle travaille le CTR Google, pas la conversion.
- Objectif visé mot pour mot : « vos images doivent faire le taf, il n'y aura même pas besoin de scroll ».
- **Aucun logo sur les images produit** (Qamar Ecom 051) : on est déjà sur le site.
- La slide 2 de référence chez Qamar est une **qualification de persona** (« ce produit est fait pour les personnes qui… ») : le client se cherche et se trouve.

### Les quatre ancrages, et rien d'autre

Le texte ne flotte jamais. Une slide porte **une seule idée**.

| Ancrage | Usage | Dose |
|---|---|---|
| **Bandeau bas**, 3 ou 4 entrées à icône | l'offre et la rassurance | packshot et slides de synthèse |
| **Titre haut**, 6 mots maximum | la promesse ou l'objection | produit sur les deux tiers bas |
| **Quatre coins**, une donnée par coin | la synthèse | **une seule fois** dans la galerie |
| **Annotation fléchée** : un point, un trait fin, 2 à 4 mots | le détail | format dominant, la flèche désigne la pièce sans ambiguïté |

**Rythme obligatoire** : après chaque slide chargée vient une slide nue. C'est ce qui empêche la saturation.

### Mise en page de la galerie (relevée sur svato.fr, 29/08)

Pas de carrousel qui tourne en desktop. **Une grande photo pleine largeur en 4:5, puis une grille à deux colonnes de 4:5**, gouttière 10 px, buybox collante à droite. Tout est visible, la page scrolle. Sous 900 px la galerie passe en colonne unique, ce qui donne le mobile gratuitement.

### Gate sur les avis

Reprendre des avis fournisseur **mot pour mot** est licite (cadre du 27/08). Mais l'habillage doit être aussi vrai que le texte : on garde la **forme masquée d'origine** (`N***a`, la date, la variante) et **aucune photo de profil**. Inventer un nom complet ou un visage serait de la fabrication.

### Le piège de génération à connaître

ChatGPT **reprend la composition de la slide précédente** quand deux demandes se ressemblent. Quand ça arrive, ne pas reformuler : dire explicitement « celle-ci a repris la composition précédente, refais complètement différemment » puis redécrire la scène. Vérifié le 29/08 sur la slide comparatif de hauteur.

Second piège, plus vicieux : le téléchargement peut **récupérer l'image de la demande précédente** si la nouvelle n'est pas encore rendue. Conséquence : les fichiers se décalent d'un cran sans aucune erreur visible. **Contrôle obligatoire : ouvrir les 12 fichiers et vérifier que chacun montre bien ce que son nom annonce**, avant toute intégration.

---

## 7. Les quatre verrous d'une série — arrêtés le 2026-08-29 au soir

Le § 6 dit comment une slide est composée. Ce § dit ce qu'il faut **joindre au chat** pour qu'une série de 12 tienne debout. Chaque verrou vient d'un défaut constaté en production.

### Verrou 1, le produit
Les vraies photos fournisseur en pièce jointe, rappelées à chaque prompt. **Elles ne servent QUE de verrou : aucune ne doit finir dans la galerie.** Remplir des emplacements avec des photos fournisseur brutes est une erreur, relevée par Raji le 29/08.

### Verrou 2, le vivant
**Une vraie photographie du chat et une vraie photographie de l'humain, jointes au chat, rappelées dans chaque prompt qui contient un être vivant.** Sans elles, les animaux sortent lisses, fourrure parfaite, pose figée, regard trop net : le rendu crie l'IA. Avec elles, on récupère le poil irrégulier, le sous-poil, les moustaches asymétriques et le grain photographique.

Sourcer les références sur une banque libre de droits commerciale (Pexels). L'animal ne pose aucun problème de droit. **L'humain, si** : reproduire les traits d'une personne réelle identifiable pour vendre relève du droit à l'image (article 9 du Code civil) et exige un contrat. On s'en sert donc comme référence de morphologie, de lumière et de texture de peau, et le visage produit est celui d'une personne qui n'existe pas. Pour un vrai mannequin, acheter une banque avec model release.

**Un seul chat et un seul humain par carrousel**, rappelés par « le chat de la photo A », « l'homme de la photo B ».

### Verrou 3, la typographie
Le texte est **gravé par le moteur**, pas posé en surcouche. Conséquence acceptée : la position varie. Ce qui ne varie pas, et qu'il faut réécrire dans chaque prompt :

- serif à empattements francs, style Young Serif, graisse regular
- **chaque ligne fait environ 9 % de la hauteur de l'image** — en dessous, le texte devient illisible en vignette mobile, défaut relevé par Raji le 29/08
- bloc entre 45 et 60 % de la largeur, deux lignes maximum
- brun d'encre sur zone claire, papier cassé sur zone sombre
- alignement à gauche, marge d'au moins 6 %, aucun cadre ni bandeau ni ombre
- apostrophe typographique, tous les accents
- **le moteur choisit l'emplacement**, dans la zone la plus calme de cette photo précise

### Verrou 4, le décor
Le teardown décide entre deux régimes :

- **concurrent à décor continu** → un seul lieu pour toute la série, décrit avec la palette de la marque en hexadécimal ;
- **concurrent à décors variés** → un univers distinct par slide lifestyle, choisi dans la bibliothèque du § 8, sans faux doublon obtenu par un simple changement d'heure ou de couleur.

Dans les deux cas, le moteur respecte mieux la continuité de gamme quand on donne les codes couleur. Le verrou porte sur le **niveau de gamme et le traitement photographique**, pas obligatoirement sur la répétition d'une pièce.

### Format
**Carré 1:1** décidé le 29/08. Le moteur rend 1254 × 1254. Le 4:5 donne un produit plus grand sur mobile, mais le carré est le format du flux Merchant Center et c'est celui de sac-cabine. **Ne jamais recadrer du 4:5 vers le carré** : on perd 20 % de hauteur et le texte gravé saute. On régénère.

### Ce qui casse encore, et qu'il faut surveiller
Le moteur **rejoue la composition précédente** quand deux demandes se ressemblent, et le téléchargement peut **rapporter l'image de la demande d'avant**. Les deux se combinent en un décalage silencieux de toute la série. Contrôle obligatoire avant intégration : ouvrir chaque fichier, vérifier qu'il montre ce que son nom annonce, et vérifier qu'aucun n'est un doublon (`md5 -q *.png | sort | uniq -d`).

---

## 8. Bibliothèque de décors premium pour luminaires

> Décision Raji du 2026-09-08, issue du carrousel Waveline noir. Quand le carrousel concurrent varie réellement ses intérieurs, **chaque slide lifestyle reprend un univers différent**. Changer seulement l'heure, la couleur du mur ou le cadrage d'une même pièce ne compte pas comme un nouveau décor.

### Les sept univers ancrés

| Décor | Architecture et matières | Lumière | À éviter |
|---|---|---|---|
| **Parisien quiet luxury** | travertin ivoire, noyer fumé, enduit chaud, arches haussmanniennes, bouclette crème, bronze patiné | fin d'après-midi chaude ou heure bleue | faux luxe doré, accumulation d'objets, mobilier générique |
| **Penthouse brutaliste** | béton coffré, pierre monolithique claire, cuir anthracite, vitrage toute hauteur, sculpture minérale | crépuscule urbain, ombres architecturales | loft industriel bon marché, briques rouges, tuyaux apparents |
| **Art déco contemporain** | panneaux bleu nuit, marbre Calacatta Viola, velours bordeaux, miroirs fumés, laiton limité au décor | soirée contrastée, lumière contenue | décor de casino, surcharge ornementale, or sur le produit |
| **Japandi premium** | chêne clair, enduit minéral, mobilier bas, corde tressée, céramique noire, branche ikebana | matin diffus, lumière neutre et calme | showroom scandinave générique, accessoires nombreux |
| **Villa méditerranéenne** | pierre calcaire, voûtes, lin écru, table minérale, olivier visible par une arche | soleil méditerranéen adouci, rebond naturel | clichés d'hôtel, bleu touristique, surexposition |
| **Classique parisien sombre** | boiseries anthracite, cheminée sculptée, parquet en chevrons, table en bois fumé, porcelaine blanche | soirée feutrée, points de lumière maîtrisés | palais surchargé, feu ou chandelles qui volent la vedette au luminaire |
| **Cuisine minérale contemporaine** | îlot en quartzite, façades sans poignées, crédence pierre sombre, tabourets en chêne noir | verrière diffuse, lignes nettes, LED neutre | cuisine blanche basique, électroménager ou marques visibles, désordre |

### Pack Nuage Signature — nom d'appel de la série

> Décision Raji du 2026-09-09. **Pack Nuage Signature** est le nom d'appel unique qui demande les quatre décors ci-dessous en une seule passe. Reprendre tout l'univers correspondant — architecture, matières, lumière et exclusions — en verrouillant le produit réel 1:1. Ne pas réduire les quatre univers à des variantes d'une même pièce beige.

| Nom à demander | Pièce et univers rappelés | Asset validé |
|---|---|---|
| **Salon Parisien Quiet Luxury** | salon haussmannien, moulures ivoire, parquet en chevrons, bouclette crème, noyer fumé, lumière chaude de fin d'après-midi | `Niches/luminaires/assets/carrousels/nuage-v2/01-salon-parisien-quiet-luxury.png` |
| **Cuisine Minérale Contemporaine** | cuisine architecturale, îlot en quartzite, façades en chêne fumé, crédence sombre, lumière naturelle nette | `Niches/luminaires/assets/carrousels/nuage-v2/02-cuisine-minerale-contemporaine.png` |
| **Chambre Japandi Premium** | chambre calme, lit bas en chêne clair, enduit minéral, lin naturel, céramique noire, matin diffus | `Niches/luminaires/assets/carrousels/nuage-v2/03-chambre-japandi.png` |
| **Salle à Manger Villa Méditerranéenne** | salle à manger voûtée, pierre calcaire, table minérale, lin écru, arche ouverte sur un olivier, soleil adouci | `Niches/luminaires/assets/carrousels/nuage-v2/04-salle-a-manger-mediterraneenne.png` |

Commande courte reconnue : `Fais le Pack Nuage Signature pour [PRODUIT]`. Cela signifie toujours : générer les quatre décors distincts de la table en une fois.

### Règle de dosage

- Une galerie peut utiliser plusieurs univers si le concurrent gagnant varie ses décors ; ne jamais forcer l'unité d'un même appartement dans ce cas.
- La cohérence vient alors du **produit verrouillé 1:1**, du niveau de gamme, du format, du traitement photographique et d'une colorimétrie maîtrisée, pas de la répétition du lieu.
- Deux ambiances lumineuses d'une même pièce, par exemple Paris de jour et Paris à l'heure bleue, restent **un seul décor**.
- Alterner les familles : clair / sombre, contemporain / patrimonial, organique / architectural. Éviter deux salles crème voisines dans l'ordre du carrousel.

### Deux prises de vue à conserver hors décompte des décors

- **Macro finition** : gros plan du ruban noir et du diffuseur LED, profondeur de champ courte. C'est un cadrage produit, pas un huitième décor.
- **Dimensions** : fond studio ivoire, produit noir de face, mesures sourcées et lisibles sur mobile. C'est une infographie, pas un décor lifestyle.

Exemple validé : `Niches/luminaires/assets/carrousels/waveline-noir-v1/`. La macro est `03-macro-finition.png` ; la planche cotée est `10-dimensions.png`.

### Structure finale validée pour un luminaire décoratif, 10 slides

| Position | Rôle | Règle |
|---|---|---|
| 1 | **Packshot cover** | fond blanc pur, produit noir complet de face, pavillon et câbles visibles, aucun texte |
| 2 | Lifestyle 1 | premier décor premium, produit entier et échelle lisible |
| 3 | **Macro finition** | gros plan matière + diffuseur LED, sans pièce technique inventée |
| 4 à 9 | Lifestyle 2 à 7 | six autres décors réellement distincts ; alterner clair/sombre et contemporain/patrimonial |
| 10 | **Dimensions** | produit de face sur fond studio clair ; valeurs fournisseur uniquement, français lisible sur mobile |

Cette structure conserve donc **sept décors lifestyle + une cover blanche + une macro + une planche dimensions**. Le modèle, la finition et la géométrie restent identiques sur les dix slides. Pour Waveline noir : largeur `100 cm`, pavillon `40 cm`, hauteur `réglable` sans plage chiffrée inventée.

Cover validée : `Niches/luminaires/assets/carrousels/waveline-noir-v1/01-cover-fond-blanc.png`. L'ancienne cover lifestyle est archivée dans `Niches/luminaires/assets/carrousels/waveline-noir-v1/archive/` et ne fait plus partie de l'ordre commercial.

### Cas Atelier 27 — produit multicolore et naturel perçu

> Retour direct de Raji, 2026-09-08, sur le carrousel de l’abat-jour Temu `601100366703821`.

- **Première image catalogue : fond blanc pur.** Pour ce produit multicolore, la cover en décor parisien a été refusée. La sélection finale ouvre sur exactement trois variantes réelles, grandes et lisibles, sans texte ni accessoire de décor, sur blanc pur. Le décor commence à la slide suivante.
- **Un grand titre peut casser le naturel d’une scène lifestyle.** La salle à manger Art déco avec « LA COULEUR, VERSION ARCHITECTURALE » a été refusée parce qu’elle lisait comme une publicité fabriquée. Quand le décor et les produits portent déjà l’idée, supprimer le texte au lieu de chercher une meilleure formule.
- **Montrer la palette dans un usage crédible.** La slide rejetée est remplacée par exactement trois exemplaires de couleurs différentes — rose, jaune et kaki — alignés dans une cuisine minérale premium, sans texte. Le contraste des coloris devient la démonstration.
- **Ne pas généraliser mécaniquement.** Le fond blanc en première image et le mélange de variantes répondent ici à un abat-jour vendu en neuf coloris. Pour un produit mono-finition, la cover et la règle d’homogénéité du teardown restent prioritaires.

Asset de référence : `Niches/luminaires/assets/carrousels/atelier-27-v1/`. Les versions refusées restent dans son sous-dossier `archive/` pour conserver la trace de décision.

### Série de rappel — Décors Atelier 27

> Alias opérateur enregistré sur demande de Raji le 2026-09-09.

La commande courte **« décors Atelier 27 »** — forme sans accent **« decors Atelier 27 »** acceptée — désigne exclusivement les quatre images de `Niches/luminaires/assets/carrousels/atelier-27-decors-v2/`, dans cet ordre :

1. `01-salon-organique-vert.png` — salon organique contemporain, abat-jour vert sauge ;
2. `02-cuisine-minerale-trois-coloris.png` — cuisine minérale, abat-jours jaune, rose et kaki ;
3. `03-chambre-quiet-luxury-rose.png` — chambre quiet luxury, abat-jour rose ;
4. `04-salle-manger-parisienne-blanc.png` — salle à manger parisienne contemporaine, deux abat-jours blancs.

Quand Raji demande « redonne-moi », « utilise » ou « mets les décors Atelier 27 », restituer ou intégrer cette série précise. Ne pas la remplacer, la régénérer ou modifier son ordre sans nouvelle demande explicite. Les inspirations, verrous produit et prompts reproductibles vivent dans le `PROMPTS.md` du même dossier.

---

## 9. Applique murale ronde — verrou physique et achat en série

> Décision Raji du 2026-09-08, issue du carrousel de l'applique modulaire AliExpress `1005005714841221`. Une applique ronde peut sembler correcte tout en lisant visuellement comme un spot orienté vers le bas. **Un cercle seul ne suffit pas** : l'ouverture, le diffuseur et les épaisseurs doivent aussi être concentriques.

### Verrou physique à écrire dans chaque prompt

- applique **murale fixe** uniquement, jamais plafonnier ni spot orientable ;
- platine arrière plaquée contre un mur vertical ; axe de la lampe horizontal et perpendiculaire au mur ;
- face circulaire verticale, parallèle au mur et au plan de l'image, dirigée droit vers l'appareil photo ;
- cercle extérieur, anneau intérieur et disque lumineux **parfaitement centrés et concentriques** ;
- épaisseur du verre identique sur 360° : aucune vue du dessous, aucun croissant inférieur, aucune cavité qui « descend » ;
- aucun pivot, inclinaison, rotation, articulation, bras, tige ou charnière.

Quand une référence fournisseur montre le produit comme un plafonnier ou en légère plongée, elle verrouille **seulement** la matière, la couleur et le dessin. Une image déjà validée de face doit servir de seconde référence d'orientation.

### Composition commerciale

- Dans les scènes lifestyle, montrer **exactement deux ou trois exemplaires du même modèle** : jamais une variante claire et une variante ambre dans le même décor.
- Les exemplaires d'une scène gardent la même taille, la même finition, la même lumière et la même orientation.
- Pour une pose en série, préférer une ligne horizontale, une colonne régulière ou une symétrie autour d'un miroir ou d'un lit.
- Terminer la galerie par **un packshot individuel sur fond blanc pour chaque variante réelle**.

### QC spécifique

Rejeter la slide si l'un de ces signes apparaît : intérieur de l'anneau décentré vers le bas, croissant de verre plus épais en bas, platine visible seulement au-dessus, face elliptique, dessous apparent, ou copies dont la teinte diffère. Ouvrir chaque fichier en grand : ces défauts disparaissent souvent en vignette.

Exemple validé : `Niches/luminaires/assets/carrousels/applique-modulaire-v1/` — 10 scènes en séries homogènes, 1 planche dimensions et 5 packshots de variantes.

---

## 10. Luminaire réservé à une pièce — verrou d'usage

> Décision Raji du 2026-09-08, issue du carrousel de l'applique miroir noire AliExpress `1005005775349612`. Quand le produit est réservé à une pièce, la variété vient des **univers décoratifs**, pas d'un changement d'usage.

### Verrou à écrire dans chaque prompt lifestyle

- nommer la pièce dans la première phrase et ajouter deux ancrages lisibles de cette pièce ; pour une salle de bain : miroir + vasque/robinetterie, ou miroir + baignoire ;
- chaque slide peut changer d'architecture, de matière, d'heure et d'angle, mais conserve l'usage réel du produit ;
- alterner clair/sombre, organique/architectural et contemporain/patrimonial pour obtenir de la variété sans dérive vers salon, chambre ou cuisine ;
- une scène qui pourrait être lue comme une autre pièce est rejetée, même si le produit y semble plausible.

### Verrou d'une applique miroir linéaire

Répéter à chaque génération : barre horizontale droite ultra-fine, diffuseur blanc continu, petit bras central projeté, base murale rectangulaire, finition et proportions identiques à la référence. Deux références se complètent bien : une vue d'ensemble pour la silhouette et une macro pour l'assemblage. Le miroir et la vasque donnent l'échelle ; le câble reste invisible.

### Structure validée — 10 slides

1. cover lifestyle sans texte ;
2. seconde salle de bain claire ;
3. macro barre / bras / base / diffuseur ;
4 à 9. six salles de bain de familles décoratives distinctes ;
10. planche tailles sur fond studio, chiffres fournisseur uniquement.

Exemple reproductible : `Niches/luminaires/assets/carrousels/applique-miroir-noire-v1/`. Le statut et le QC sont dans `README.md` ; les prompts complets sont dans `PROMPTS.md`.

---

## 11. Suspension compacte à lames — trois verrous, sept décors

> Décision Raji du 2026-09-08, issue du carrousel de la suspension Temu
> `601105434989785`, inspiré de la structure commerciale d’Aurelisa chez
> Luminaria Paris. Le produit sourcé mesure **32 × 19,5 cm** : les cotes
> fournisseur priment sur les variantes 33/43 cm du concurrent.

### Les trois verrous à joindre

1. **Silhouette** — une vraie vue frontale fournisseur verrouille les lames
   irrégulières, leurs chevauchements, la douille et le câble blancs.
2. **Échelle** — la planche fournisseur cotée verrouille le rapport
   largeur/hauteur et empêche le moteur de transformer cette petite suspension
   en lustre monumental.
3. **Gamme** — la cover approuvée verrouille le niveau de photographie, la
   lumière et la colorimétrie, sans imposer de répéter le même intérieur.

Répéter les trois rôles dans chaque prompt. Le verrou d’échelle doit donner les
deux valeurs ensemble : **32 cm de large × 19,5 cm de haut**.

### Structure validée — 10 slides

1. cover Parisienne quiet luxury, sans texte ;
2. salon Japandi premium ;
3. villa méditerranéenne ;
4. salon Art déco contemporain ;
5. penthouse brutaliste ;
6. chambre classique parisienne sombre ;
7. cuisine minérale contemporaine ;
8. macro des lames et de leur translucidité ;
9. packshot individuel éteint ;
10. planche cotée, avec seulement « 32 cm » et « 19,5 cm ».

La variété vient de sept familles architecturales réellement distinctes. Garder
un seul luminaire par lifestyle et alterner clair/sombre,
organique/architectural, patrimonial/contemporain. Le packshot éteint montre la
forme sans l’éblouissement ; la macro montre la construction sans nommer une
matière tant que la fiche fournisseur ne l’a pas tranchée.

### Critère de fin

Le cas est complet lorsque les dix fichiers sont carrés, uniques par hash,
ouverts un par un, sans personne ni marque, et que la dernière slide affiche
exactement les deux cotes fournisseur. Une silhouette devenue plus sphérique,
plus florale ou plus volumineuse que la référence remet la slide en génération.

Exemple canonique :
`Niches/luminaires/assets/carrousels/suspension-lames-blanches-v1/`. Le
sommaire et le QC sont dans `README.md` ; la matrice reproductible est dans
`PROMPTS.md`.

---

## 12. Raccourci — Pack 4 décors

> Décision Raji du 2026-09-09, issue des quatre scènes lifestyle de Nébuleuse
> 32. Phrase d'appel : **« pack 4 décors [nom du produit] »**.

Cette demande produit exactement quatre images lifestyle carrées, dans cet
ordre :

1. salon clair, organique et contemporain ;
2. salon sombre, architectural ou patrimonial ;
3. cuisine premium adaptée à l'usage réel du produit ;
4. chambre premium adaptée à l'usage réel du produit.

Les familles décoratives sont choisies pour contraster réellement. Le cas
Nébuleuse 32 utilise : Japandi clair, Art déco contemporain sombre, cuisine
minérale et chambre parisienne feutrée.

### Exécution obligatoire

- partir des photos fournisseur du produit nommé, jamais d'un produit voisin ;
- joindre séparément un verrou de silhouette, un verrou d'échelle et, si elle
  existe, une image validée comme verrou de gamme photographique ;
- lancer quatre générations distinctes, une par décor ;
- conserver exactement un produit par scène, sans texte, marque, watermark ni
  personnage ;
- appliquer le contrôle de fidélité aux quatre images ;
- ouvrir chaque rendu en grand et rejeter toute dérive de géométrie ou
  d'échelle, même si le décor est réussi ;
- enregistrer les quatre finales dans
  `Niches/<niche>/assets/carrousels/<produit>-vN/`, avec `README.md` et
  `PROMPTS.md`.

`image 3` n'est pas un alias de ce pack : dans la niche luminaires, ce raccourci
désigne déjà la troisième image de la série d'installation Waveline, consignée
dans `Niches/luminaires/Raccourcis images.md`.

---

## 13. Recherche de décors — on cherche la pièce, jamais le produit

> Décision Raji du 2026-09-13, constat fait sur les carrousels luminaires. **Cette règle remplace l'ancienne étape de recherche** qui demandait de taper le produit sur Google Images : elle est annulée pour tous les produits à venir.

### Le défaut constaté

Taper le produit (« lampadaire arc noir », « black arc floor lamp ») sur Google Images ne ramène pas des intérieurs réels : ça ramène les visuels des concurrents, et **ces visuels sont eux-mêmes générés par IA**. S'en inspirer, c'est générer de l'IA à partir d'IA. Le rendu hérite des défauts du modèle d'origine — perspectives molles, matières plastiques, lumière sans source — et le carrousel se voit.

### La règle

1. **La requête porte sur la pièce et le niveau de gamme, jamais sur le produit.** On demande d'abord : ce produit se pose où, dans la vraie vie ? Un lampadaire → salon, coin lecture, chambre, bureau. Une applique → couloir, tête de lit, salle de bain. On cherche ensuite ce lieu-là, haut de gamme : « salon luxueux », « salon haussmannien travertin », « luxury living room interior », « coin lecture noyer bouclette ». En français **et** en anglais.
2. **Les sources sont des sources de décoration, pas de e-commerce.** AD Magazine France, Elle Décoration, Côté Maison, Marie Claire Maison, Milk Decoration, Ideat, Houzz, Dezeen, Maison&Objet. Ce sont des photographies d'intérieurs réellement construits et réellement photographiés. Un résultat qui vient d'une fiche produit, d'une place de marché ou d'un site de luminaires est écarté, même s'il est beau.
3. **Le décor réel est la base, le produit est ajouté dedans.** La génération part de la photo d'intérieur réelle et y intègre le produit verrouillé sur les photos fournisseur. On ne redessine pas la pièce : on l'occupe. L'architecture, les matières, la lumière et ses sources restent celles de la photo de départ.
4. **On garde la trace.** `RECHERCHE-DECORS.md` liste pour chaque décor l'URL de la photo réelle retenue et ce qu'on lui prend — matériaux exacts, palette, type et heure de lumière, implantation du luminaire dans la pièce. Une ligne sans URL de photo d'intérieur réelle ne compte pas comme un décor.

### Ce qu'on écrit dans le `PROMPT-CODEX.md` d'un produit

Bloc à recopier tel quel à l'étape de recherche, en adaptant seulement la liste des pièces :

```
ÉTAPE 2 — RECHERCHE DÉCORS (le cœur de la tâche, ne la survole pas)
NE CHERCHE JAMAIS LE PRODUIT SUR GOOGLE IMAGES. Les visuels des concurrents
sont eux-mêmes générés par IA : s'en inspirer revient à générer de l'IA à
partir d'IA, et le rendu s'en ressent.

Cherche la PIÈCE, pas le produit. Ce produit se pose dans : <pièces réelles>.
Tape ces pièces en français et en anglais, au niveau de gamme visé — par
exemple « salon luxueux », « luxury living room interior », « coin lecture
noyer ». Sources : AD Magazine France, Elle Décoration, Côté Maison, Marie
Claire Maison, Milk Decoration, Ideat, Houzz, Dezeen, Maison&Objet. Écarte
tout résultat venant d'une fiche produit ou d'un site de luminaires.

Retiens des photographies d'intérieurs RÉELS, réellement construits et
photographiés. Pour chacune, relève des éléments vérifiables, pas des
adjectifs : matériaux exacts des murs, sols et mobilier ; palette précise ;
type, température et SOURCE de la lumière ; heure de la journée ;
emplacement où le produit viendrait naturellement se poser.

Sélectionne <N> décors distincts, tous crédibles dans un logement français.
Écris la recherche dans <dossier>/RECHERCHE-DECORS.md avec, pour chaque
décor, l'URL de la photo d'intérieur réelle retenue. Sans ces URLs, le reste
ne compte pas.

À la génération, le décor réel est la BASE : tu y intègres le produit
verrouillé sur les photos fournisseur. Tu n'inventes pas la pièce, tu
l'occupes. Architecture, matières, lumière et ses sources restent celles de
la photo de départ.

AVANT de chercher : ouvre raw/decors-reels/ et regarde les photos déjà en
banque, ainsi que wiki/concepts/decors-reels-generation-images-produit.md qui
dit où chercher et ce qui a déjà échoué. Une base déjà qualifiée épargne une
recherche — sans jamais resservir un décor déjà publié.

APRÈS avoir choisi : TÉLÉCHARGE chaque photo réelle retenue dans
raw/decors-reels/projection/ ou raw/decors-reels/vitrine/ selon le régime,
nommée <produit>--<slug>.jpg. Ce sont des sources : on les garde telles
quelles, on ne les édite pas, on ne les republie pas.

APRÈS la génération : ajoute à wiki/concepts/decors-reels-generation-images-produit.md
les sources nouvelles qui ont donné de bonnes bases, celles qui ont déçu, les
décors rejetés avec leur motif, et la ligne du produit dans le tableau des
passes. Sans ce versement, le produit suivant refait les mêmes erreurs.
```

### QC ajouté

À l'ouverture de chaque rendu, une question de plus : **d'où vient la lumière ?** Une pièce éclairée sans source visible ni cohérente est la signature d'un décor inventé par le moteur, pas d'un décor repris d'une photo réelle. On régénère en réattachant la photo d'intérieur.

### Le nombre d'exemplaires est une décision produit par produit

> Rappel de Raji du 2026-09-13, après une erreur : le nombre d'exemplaires **n'est jamais une règle générale**. Il dépend du produit, et **il se demande avant chaque lancement**. Ne jamais transformer la réponse d'un produit en règle pour les suivants.

Ce qui se constate, et qui sert seulement à **proposer** une valeur par défaut à Raji :

- **Applique murale** — souvent plusieurs : elle se pose en série, montée d'escalier, couloir rythmé, paire de tête de lit. Silex 30 a été tranché à 2 ou 3 par décor.
- **Plafonnier** — souvent un seul : deux plafonniers dans une chambre standard ne sont pas crédibles. Anneau et Cercle ont été tranchés à un seul par image.
- **Lampadaire** — un seul, à côté d'une assise. Colonne 183 a été tranché à un seul.
- **Barre linéaire d'extérieur** — plusieurs : deux barres encadrent une porte ou rythment une façade. Linéa a été tranché à 2 par décor.

Dans tous les cas : la proposition est faite à Raji **avec la planche de contact des photos fournisseur**, et c'est lui qui tranche. Tant qu'il n'a pas répondu, le brief porte `MULTI-EXEMPLAIRES : À DÉCIDER` et on ne génère pas.

Quand plusieurs exemplaires sont demandés : strictement identiques au verrou produit, même échelle, même hauteur, même axe, espacement crédible pour la pièce. La cover fond blanc et les slides de cotes montrent toujours un exemplaire unique.

### Dix images, toujours — règle de compte, non négociable

> Raji l'a redemandée deux fois le 2026-09-13, en demandant qu'elle soit gravée dans le cerveau et dans la mémoire.

Une galerie produit fait **exactement dix images**. Jamais neuf, jamais douze, sur tous les produits et toutes les niches.

Ordre de calcul, dans ce sens :
1. compter les **slides techniques** que le produit impose — une par taille sourcée (Palet 2, Anneau 3), ou une planche comparative de longueurs plus une coupe cotée (Linéa) ;
2. ajouter la **cover fond blanc**, toujours une ;
3. les **décors prennent tout le reste** — c'est la seule variable d'ajustement.

Le contrôle de fin le vérifie : `ls *.png | wc -l` doit rendre 10, et chaque fichier doit montrer ce que son nom annonce.

### Des décors neufs à chaque produit — jamais la liste du produit précédent

> Règle de Raji du 2026-09-13, posée sur un cas réel : Cercle avait reçu les décors de Silex 30 — escalier travertin, couloir cannelé, chambre duplex, salon haussmannien — simplement rebaptisés. Deux galeries différentes montraient le même appartement.

- **La recherche de décors se refait intégralement pour chaque produit.** On ne recopie pas le `RECHERCHE-DECORS.md` d'un autre produit, on ne le « réutilise en l'adaptant », on ne garde pas ses lieux. Nouvelles requêtes, nouvelles photos d'intérieurs réelles, nouvelles URLs.
- **Le motif n'est pas esthétique, il est commercial.** Un client qui parcourt la boutique voit les fiches les unes après les autres. Si les huit décors se répètent d'un produit à l'autre, le store se lit comme un montage, et le produit perd sa crédibilité.
- **Le nombre de décors dépend du produit**, comme le nombre d'exemplaires. Un produit qui se pose partout mérite beaucoup de décors variés ; un produit à usage étroit en mérite moins, mais mieux ciblés. Le total reste dix images : les slides techniques imposées par le produit fixent le nombre de décors restant.
- **Le décor se choisit pour CE produit** : là où il se pose vraiment, à la hauteur où on le voit, à l'heure où il sert. Une applique d'extérieur veut des façades à l'heure bleue, un plafonnier veut des plafonds bas vus d'en dessous, un lampadaire veut un coin d'assise.
- **Contrôle avant génération** : ouvrir le `RECHERCHE-DECORS.md` du produit précédent et vérifier qu'aucun lieu ne se retrouve dans le nouveau. Un lieu en commun, on le remplace.

### Des décors de vraie vie — le client doit se projeter, pas admirer

> Règle de Raji du 2026-09-13, posée après les décors de Linéa : maison en acier corten, villa avec piscine, Mirror House. Toutes réelles, toutes photographiées — et toutes inutiles. **Le but d'un décor n'est pas d'être beau, il est que le client se dise « c'est chez moi ».** Une villa d'architecte ne déclenche pas l'achat, elle déclenche l'admiration, et l'admiration n'achète rien.

**Le décor cible est le logement français ordinaire**, en plus soigné : appartement T2 ou T3, maison de lotissement, studio. Ce qu'on doit y voir, parce que c'est ce que le client a chez lui :

- murs peints unis, blanc cassé ou couleur simple, parfois un papier peint discret — pas de béton brut coffré, pas de pierre monolithique ;
- **plinthes, interrupteurs, prises de courant, radiateur** : ces détails-là sont ce qui rend une pièce crédible, leur absence est le premier signe d'une image « de magazine » ;
- parquet stratifié, carrelage ordinaire ou moquette courte — pas de marbre au sol, pas de résine coulée ;
- fenêtres standard avec leur encadrement, pas de baies vitrées toute hauteur ni de verrière d'atelier ;
- mobilier accessible, de grande surface d'ameublement, sans marque visible ; un objet du quotidien qui traîne — télécommande, livre corné, tasse, chargeur, panier de linge — au lieu du vase unique posé au centre ;
- pièces **de taille normale**, meublées et vivantes, jamais ces volumes vides où un seul fauteuil attend le photographe.

**Ce qui est refusé, même en photo réelle :** villa d'architecte, piscine à débordement, penthouse, loft de 200 m², maison de vacances, hôtel, showroom, escalier suspendu, double hauteur. Si la photo trouvée ressemble à une couverture d'AD, elle ne sert pas : on cherche plus bas de gamme et plus habité.

**Où chercher, du coup :** les sources de décoration restent bonnes pour la lumière et la composition, mais on privilégie ce qui montre de vrais logements — Houzz (projets de particuliers), Pinterest « petit appartement », « home tour », photos d'annonces immobilières meublées, comptes Instagram de rénovation d'appartement, Côté Maison « visite privée » plutôt que les pages villa. Le critère de sélection reste le même : **photo réelle, pas image générée**.

**Test avant de retenir un décor**, à écrire dans `RECHERCHE-DECORS.md` : « une famille française qui gagne le salaire médian vit-elle ici ? » Si la réponse est non, le décor saute.

### Deux régimes de décor : la vitrine et la projection

> Précision de Raji du 2026-09-13, sur la bannière d'accueil rendue en couloir d'immeuble ordinaire : **« je veux que la bannière soit luxueuse, donc le décor aussi »**. La règle des décors du quotidien ne s'applique donc pas partout.

| Surface | Régime | Pourquoi |
|---|---|---|
| **Bannière d'accueil**, images de collection, visuels de marque | **Décor luxueux** — appartement haussmannien, villa contemporaine, matières nobles, lumière travaillée | C'est la première image du site. Elle dit le niveau de la marque, pas le quotidien du client. On vend une promesse avant de vendre un objet. |
| **Carrousels produit**, images de fiches | **Décor du quotidien** — T2/T3, plinthes, prises, radiateur, mobilier de grande surface | Le client compare, il doit se projeter chez lui. Une villa fait admirer, pas acheter. |

Le produit reste verrouillé de la même façon dans les deux régimes : géométrie, finition, échelle. Ce qui change, c'est **le lieu et le niveau de gamme**, rien d'autre.

Test rapide : *est-ce que cette image doit faire rêver, ou faire se reconnaître ?* Rêver → vitrine. Se reconnaître → projection.

### La bibliothèque de décors vit au wiki, pas ici

> Décision de Raji du 2026-09-14 : chaque recherche de décors doit **améliorer la suivante**.

Cette recette dit **comment** générer. Ce qu'on a appris en générant — quelles sources donnent de bonnes bases, quels décors ont été rejetés et pourquoi, quels indices rendent une photo crédible — s'accumule dans une page du wiki : `wiki/concepts/decors-reels-generation-images-produit.md`.

Obligation de méthode, dans cet ordre :

1. **avant** d'écrire le bloc ÉTAPE 2 d'un nouveau produit, lire cette page — elle dit où chercher selon le régime, et ce qui a déjà échoué ;
2. **après** la génération, y verser les sources nouvelles qui ont donné de bonnes bases, celles qui ont déçu, les décors rejetés avec leur motif, et mettre à jour la ligne du produit.

Le `RECHERCHE-DECORS.md` du produit reste la trace détaillée de SA passe ; la page wiki porte ce qui sert à **toutes** les passes suivantes. Sans ce versement, chaque produit recommence à zéro et refait les mêmes erreurs.

### Vraie vie ne veut pas dire logement vide — la pièce doit être habillée

> Correction de Raji du 2026-09-14, sur la chambre double de Liseuse 30 : **« ne mets pas un lit sans drap, ça fait sale. Mets un lit avec des draps, des coussins »**.

C'est l'effet de bord de la meilleure source du régime projection : **les annonces immobilières photographient des logements vides, en cours de location ou en état des lieux**. Matelas nu, table sans rien, étagères vides, murs sans cadre. On garde le **lieu** — c'est lui qui donne les plinthes, les prises, les vraies proportions — et on **habille** la pièce à la génération.

Ce que la scène doit porter, par pièce :

| Pièce | Habillage minimum, sans lequel l'image est refusée |
|---|---|
| **Chambre** | Lit **fait** : drap housse tendu, couette ou dessus-de-lit retombant des deux côtés, **2 à 4 oreillers**, un plaid replié en pied de lit. Un livre ou une lampe sur le chevet. |
| **Salon** | Coussins sur le canapé, plaid jeté sur un accoudoir, tapis sous la table basse, un objet posé — tasse, télécommande, magazine ouvert. |
| **Cuisine** | Deux ou trois objets en place : planche, torchon, corbeille de fruits, bouilloire. Plan de travail ni vide ni encombré. |
| **Entrée, couloir** | Tapis de passage, patère avec un manteau, panier, paire de chaussures rangée. |
| **Salle à manger** | Nappe ou set, quelques pièces de vaisselle, un vase ou un bouquet simple. |
| **Bureau** | Carnet, stylo, tasse, une plante. Écran éteint accepté. |

La ligne de partage : **ordinaire oui, vide non.** Un T3 de banlieue avec un lit fait et des coussins se lit comme un foyer ; le même T3 avec un matelas nu se lit comme un appartement à louer, et le produit y paraît abandonné.

Le désordre reste dosé : **un** objet oublié fait vrai, cinq font négligé. On habille, on ne met pas en scène.

### Des décors jamais deux fois — et un contrôle qui le prouve

> Règle redemandée par Raji le 2026-09-14 : **« les décors ne doivent pas tout le temps être les mêmes pour chaque produit »**. Elle existait en prose depuis le 13/09 et elle n'était pas tenue : le jour même, la passe Anneau reprenait quatre photos déjà publiées sur Silex 30 et Liseuse 30, et Cercle en avait repris six à Silex. Une règle sans contrôle ne tient pas.

**La portée est le store entier, pas le carrousel.** Une photo de base est **brûlée pour toute la niche** dès qu'elle a servi une fois, où que ce soit : carrousel, « Le rendu chez vous », bannière, image de collection. Le client parcourt les fiches à la suite : deux produits dans le même salon se voient immédiatement, et le store se lit comme un montage.

Ce qui compte comme répétition, même sans réutiliser le fichier :
- la **même photo** de base, évidemment ;
- le **même logement** vu sous un autre angle — deux pièces de la même annonce, c'est le même appartement ;
- le **même motif décoratif** répété : trois chambres « parisien noyer et travertin » d'affilée sont trois fois la même image pour un client qui fait défiler.

**Le contrôle, avant de générer :**

```
python3 _Scripts/decors_utilises.py luminaires            # doublons + motifs trop repris
python3 _Scripts/decors_utilises.py luminaires --exclure  # liste à coller dans le brief
```

Le script lit tous les `RECHERCHE-DECORS.md` de la niche, sort les scènes et les URLs de photos réelles, signale toute photo servie deux fois et compte les motifs qui reviennent trop. **Il doit afficher zéro photo réutilisée avant qu'une image ne soit générée**, et la liste `--exclure` se colle dans le `PROMPT-CODEX.md` du produit en cours.

Au 2026-09-14, le premier passage a trouvé **10 photos réutilisées sur 58**, et les motifs « noyer » (17), « parisien » (15) et « chambre » (15) largement sur-représentés. C'est la mesure de départ ; elle doit baisser, pas monter.

## 13. Jamais d'extérieur — règle transverse du 2026-09-15

> Décision de Raji, valable sur **tous** les produits, toutes les niches, tous les régimes : *« ne montre pas le dehors, jamais le dehors, juste l'intérieur »*.

**Aucune fenêtre ouverte sur un extérieur. Aucune baie vitrée sur un paysage. Aucun balcon, aucune terrasse, aucun jardin, aucune vue de rue, aucune montagne, aucune mer, aucun ciel.** Une image qui laisse voir le dehors est rejetée, même réussie par ailleurs.

Pourquoi : le dehors date et localise la scène — saison, quartier, climat, niveau social du quartier. Il vole aussi le regard, qui part vers la lumière de la fenêtre au lieu de rester sur le luminaire. L'intérieur seul se projette partout.

### Comment tenir la règle sans étouffer l'image

- **Cadrer vers l'intérieur** : mur porteur, cloison, enfilade de pièces, angle, retour de couloir.
- Si une fenêtre entre dans le champ, elle est **occultée** — rideau tiré, voilage opaque, volet intérieur fermé, store baissé, verre dépoli ou cannelé — et **rien ne se distingue derrière**.
- La lumière du jour reste une **source hors champ** : flux rasant sur un mur, ombre portée, contre-jour doux. La source ne se montre pas.
- Les plantes sont **en pot, à l'intérieur**.
- **Aucun reflet** de fenêtre ou d'extérieur dans un miroir, une vitre ou une surface laquée.

### À écrire dans chaque prompt

```text
Interior only. No window showing the outside, no glazed door, no balcony,
no terrace, no garden, no street, no landscape, no sky. Any window in frame
is fully covered — closed curtain, opaque sheer, interior shutter, lowered
blind or frosted glass — and nothing is visible through it. Daylight may
enter as an off-frame source only. No exterior reflected in any mirror.
```

Le QC de chaque série reprend la ligne : **aucun extérieur visible**.

## 14. Les objets du décor — ni personnage, ni alcool (2026-09-27)

Le moteur habille la pièce avec ses propres objets, et le contrôle de fidélité passe aussi par eux. Sur deux passes du 2026-09-27, le QC a trouvé un dessin de personnage encadré sur une crédence, un buste blanc sur une étagère, deux bouteilles façon vin sur un plan de travail, et des cartes photo à contenu douteux. Aucun de ces objets ne figurait dans le brief.

Le QC zoome donc, image par image, sur **les cadres, les bibelots et les bouteilles**. Un personnage, même dessiné ou sculpté, et une bouteille qui se lit comme de l'alcool font retoucher l'image. La retouche est locale et ne touche pas au produit.

À coller dans chaque prompt de décor :

```text
Decor objects only: plants in pots, ceramics, books, kitchenware, abstract
or landscape art without any figure. No human or human-like figure in any
frame, poster, sculpture, bust or figurine. No wine, beer or spirits bottle;
kitchen bottles are clear olive oil or water only.
```

## 15. L'animal tient debout physiquement (2026-10-06)

> Règle de Raji du 2026-10-06, posée sur la fiche test « Valise de transport à roulettes pour chat » (le-sac-chat). Sur l'image « Ouverture par le dessus », la tête du chat sortait par le haut, alors qu'à travers le filet de la face avant, le sac était vide. **« Je veux pas que ça se passe. »** Valable sur tous les produits où un animal apparaît dans ou contre le produit.

Le moteur dessine souvent un animal qui ne tient pas dans l'espace. L'image est jolie en vignette et fausse en grand. Un client qui le voit ne fait plus confiance au produit. Une image qui casse l'une des règles ci-dessous est refusée, même si tout le reste est réussi.

- **Un seul corps, entier et continu.** Si la tête sort d'une ouverture, le corps se voit à l'intérieur, dans le prolongement exact de la tête, à travers les filets ou les parois transparentes. Une tête au-dessus d'un sac vide est rejetée.
- **Un filet ou une paroi ne se traverse pas.** Aucune patte, oreille, moustache ou queue ne passe à travers les mailles. L'animal est derrière le filet, le filet passe devant lui.
- **L'animal sort seulement par une ouverture réellement ouverte** sur le produit.
- **Le compte des membres est juste** : une tête, une queue, pas de patte en double, aucun membre qui disparaît dans le tissu ou qui est coupé net par une paroi.
- **L'échelle est juste** par rapport aux cotes du produit.
- **La tête et le corps sont ceux du même animal, aux mêmes proportions.** Défaut vu à la reprise de la même image : le corps est réapparu derrière le filet, mais massif sous une tête normale. Raji : « on dirait un chat balèze ». Rejeté.
- **L'animal a la corpulence de sa référence et paraît réel.** Quand une série reprend un animal de référence (le chat du gabarit de le-sac-chat), il garde sa taille et sa finesse : petit, fin, photographique. Raji, sur la même image : « le chat ne paraît pas réel… il est beaucoup plus fin ». Joindre l'image de référence de l'animal à chaque demande où il apparaît, et comparer sa corpulence avant de valider.
- **Une pose simple vaut mieux qu'une pose risquée.** Quand l'animal sort par une ouverture, choisir une scène où le reste du corps est caché par une paroi opaque (rideau baissé sur le filet, panneau plein) plutôt que de le montrer en deux morceaux, dehors et à travers le filet. Le moteur raccorde mal deux parties d'un même corps.
- **Ce que montre un filet est vrai** : l'animal s'il est à cet endroit, sinon l'intérieur vide du produit.
- **Pelage et matière naturels.** Aucune texture en relief, tourbillonnée ou gaufrée sur le pelage ou sur le tissu. Défaut vu sur la même série : le moteur a recopié le grain du tissu chiné sur le chat.

À coller dans chaque prompt où l'animal apparaît :

```text
The cat is one real, whole, continuous animal occupying real volume inside the
carrier. If its head comes out of an opening, its body must be visible inside,
in exact continuation of the head, through the mesh. Nothing passes through the
mesh: the mesh is a wall in front of the cat. The cat only comes out where the
carrier is actually open. One head, one tail, no extra or missing limbs, no
limb merging into fabric. Realistic cat size versus the carrier dimensions.
Natural smooth fur and plain heather fabric, no embossed or swirl texture.
```

**QC** : ouvrir chaque image en grand et zoomer sur l'animal, puis regarder à travers chaque filet et se demander ce qu'on doit y voir. Une incohérence se corrige dans le même fil, en nommant le défaut exact : « la tête sort par le dessus mais le sac est vide derrière le filet avant ».
