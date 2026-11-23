---
type: methode
title: Recette carrousel produit — img2img ChatGPT (réf concurrent + produit réel)
updated: 2026-08-22
tags: [ecom, images, carousel, img2img, chatgpt]
---

# 🖼️ Recette carrousel produit (img2img ChatGPT)

> Produire la galerie produit Shopify en régénérant la **mise en scène des meilleurs concurrents** avec **notre produit gardé 1:1**. Méthode adaptée du système Vinted (`/Users/rajirahoui/Documents/Vinted/Obsidian Vinted/_Ressources/MÉTHODE - Carousel img2img (pipeline complet).md`) — décision du 2026-08-22.
> Amont : le teardown fournit les carrousels décomposés slide par slide → [[03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Teardown concurrents (recette)]] + [[03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Grille teardown (gabarit)]]. La direction visuelle vient du [[02_CERVEAU_CREATION_ET_CONVERSION/BRIEF NICHE (template)|BRIEF NICHE]] §direction_art. Hub : [[TECHNIQUE]].

> [!important] Partage des moteurs image (amende la constante CLAUDE.md du 2026-08-22)
> **Carrousels produit = cette recette (ChatGPT img2img via Playwright).** Le double-attachement de références et la fidélité produit img2img sont le cœur de la méthode.
> **Tout le reste** (bannières, visuels de sections, créas ads) = ChatGPT aussi, même recette, Chrome du relais (décision de Raji du 2026-11-23, `mcp nanobanana` retiré).

## 0. Règle d'or (héritée Vinted, non négociable)

Le **produit reste identique** : jamais déformer, jamais inventer une couleur, forme, logo, matière, taille. Ce que l'acheteur reçoit = ce qu'il voit. On ne change QUE le décor, la lumière, la mise en scène. Un imprimé/logo complexe dérive à la génération → le garder hors champ ou en macro réelle (vraie photo), pas en génération.

## 1. Sourcing des références (GATE avant toute génération)

1. **Réfs concurrent** : télécharger le carrousel du concurrent retenu au teardown → `_Scripts/dl_gallery.sh <url_produit> Niches/<niche>/refs/<produit>/`. Les stores Shopify exposent `…/products/<handle>.json` (galerie complète propre) ; sinon le script parse le HTML ; sinon Playwright à la main.
2. **Vraies photos produit** : galerie fournisseur (AliExpress/1688/autre) → `Niches/<niche>/refs/<produit>/produit/`. Relever les **vraies** caractéristiques : dimensions, matière, couleurs réelles, contenu du colis. Fiche fournisseur = seule source des specs affichables.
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

- **Direction visuelle stable** : la cover validée devient la référence d'environnement des slides suivantes (l'attacher en 3e image si dérive). Même palette, même lumière, même univers sur tout le carrousel — seuls angle, distance, cadrage varient.

## 3. Structure du carrousel (tout vient du TEARDOWN — nombre, ordre, types)

**Rien n'est figé, pas même le nombre d'images.** Le carrousel se calque sur celui du concurrent gagnant : la décomposition slide par slide ([[03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Grille teardown (gabarit)]] §carousel) donne le **nombre de slides**, l'ordre, les types et leur dosage — adaptés à la niche et au produit. Si deux concurrents dominants structurent différemment, prendre celui dont le funnel matche notre angle (BRIEF §angle), pas un mélange.

Invariants quels que soient la niche et le concurrent :
- cover en 1er, **cover sans texte** ;
- chaque slide justifiée par un champ du BRIEF (persona, objection, preuve) — une slide du concurrent qui ne répond à aucune objection de NOTRE persona saute ;
- toute valeur affichée (dimension, claim, contenu colis) = fiche fournisseur ou preuve réelle, sinon la slide n'existe pas ;
- texte autorisé sur slides dimensions/infographie, jamais sur la cover.

Briques disponibles (checklist, à doser selon le teardown) : packshot cover · lifestyle persona · usage/porté/en main (échelle réelle, faceless) · macro détail matière/mécanisme · dimensions cotées · infographie bénéfices · contenu du colis · avant/après réel · variantes réelles.

Adaptations vs Vinted : nombre d'images calqué sur le concurrent (pas la règle 7-12), pas de slides « défauts » (produit neuf) mais **transparence dropshipping/délai dans la fiche**.

## 4. QC puis gate (avant intégration au store)

Chaque slide comparée à :
1. **la vraie photo produit** — coupe, couleur, proportions, logo identiques ? infidèle → régénérer ;
2. **la cover** — même environnement, palette, lumière ? dérive → régénérer avec la cover en référence ;
3. **la checklist halal** — 0 visage d'homme, 0 femme, 0 élément de marque concurrent, 0 chiffre/claim inventé sur les infographies, dimensions = fiche fournisseur au mm.

Gate : carrousel complet (même nombre de slides que la structure décidée au teardown), direction visuelle continue, toute valeur affichée sourcée fiche fournisseur. Un critère rate → on n'intègre pas au store (`00_CERVEAU_MERE/04_Conformité HALAL` a veto, comme partout). Les visuels validés vont dans `Niches/<niche>/assets/` et sont branchés à l'étape 6 (voir `📖 PLAYBOOK`).

## 5. Scripts

| Script | Rôle | Statut |
|---|---|---|
| `_Scripts/dl_gallery.sh <url> <dossier>` | télécharge la galerie d'une page produit (Shopify `.json`, sinon parse HTML) | ✅ fonctionnel |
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

Reprendre des avis fournisseur **mot pour mot** est licite (cadre du 27/08). Mais l'habillage doit être aussi vrai que le texte : on garde la **forme masquée d'origine** (`N***a`, la date, la variante) et **aucune photo de profil**. Inventer un nom complet ou un visage serait de la fabrication, et le visage tombe en plus sous la règle halal.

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
Un seul lieu pour toute la série, décrit avec la palette de la marque en hexadécimal. Le moteur respecte les codes couleur quand on les donne.

### Format
**Carré 1:1** décidé le 29/08. Le moteur rend 1254 × 1254. Le 4:5 donne un produit plus grand sur mobile, mais le carré est le format du flux Merchant Center et c'est celui de sac-cabine. **Ne jamais recadrer du 4:5 vers le carré** : on perd 20 % de hauteur et le texte gravé saute. On régénère.

### Ce qui casse encore, et qu'il faut surveiller
Le moteur **rejoue la composition précédente** quand deux demandes se ressemblent, et le téléchargement peut **rapporter l'image de la demande d'avant**. Les deux se combinent en un décalage silencieux de toute la série. Contrôle obligatoire avant intégration : ouvrir chaque fichier, vérifier qu'il montre ce que son nom annonce, et vérifier qu'aucun n'est un doublon (`md5 -q *.png | sort | uniq -d`).

---

## 8. Chantier images (Assistant) : port 9444, un fil par image, plafond 10, vignettes

> Suivi par la tâche Mac de Cortex (chantier `images`). Contrat JSON et arrêts : `02_CERVEAU_CREATION_ET_CONVERSION/Recette métiers (Assistant)` § 6, en texte (autre cerveau). Décisions de Raji du 2026-11-23.

1. **Arrêts** : les deux jeux de références du § 1 manquent (refs concurrent via `_Scripts/dl_gallery.sh`, vraies photos fournisseur dans `Niches/<niche>/refs/<handle>/produit/`), ou `copy.json` n'est pas validé : on s'arrête et on le dit.
2. **Chrome du relais, port 9444** : `python3 _Scripts/chatgpt_img2img.py <ref_scene> <ref_produit> <sortie> --port 9444 [--extra "<consigne>"] [--verrous <fichier>] [--md5]`. Le port 9222 reste celui de Raji, jamais utilisé par le chantier. Le script ouvre son propre onglet CDP et le ferme ; aucun autre outil Chrome pendant un appel, une image à la fois.
3. **Un fil par image**, jamais deux images dans le même fil. Nombre : `nombre_vise = min(10, galerie du concurrent)`. L'ordre : la **cover** d'abord ; pour les suivantes, la cover devient la 3e référence jointe.
4. **Verrous** (§ 7) passés par `--verrous` : palette et anti-références de `persona.json.direction_art`, matière et couleur de `fournisseur-<handle>.md`. Aucune femme dans le cadre ; un visage d'homme seulement comme modèle, jamais comme client.
5. **Contrôle de chaque sortie** : 1254 × 1254, md5 renvoyé par `--md5` et distinct de toutes les autres, nom de fichier = contenu (ouvrir le fichier avant de l'inscrire), aucun logo concurrent. Un doublon : l'image est refaite, pas renommée.
6. **Sortie** : `Niches/<niche>/assets/<handle>/01..NN.webp`, `Niches/<niche>/images-<handle>.json` (vérifié par `python3 _Scripts/verifier_metier.py images Niches/<niche> --handle <handle>`), et des vignettes de 600 px `<handle>-NN.webp` dans `$CORTEX_RELAIS_SORTIE`, 20 pièces au plus.
7. **Quota ChatGPT atteint** (réponse en texte, pas d'image) : `etat: manquante` pour cette image et les suivantes, arrêt propre, message « N sur M, quota ChatGPT atteint, reprendre demain ». Une limite en texte n'est pas un timeout : ne pas relancer en boucle.
