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
> **Tout le reste** (bannières, visuels de sections, créas ads) = `mcp nanobanana`, comme avant.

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
