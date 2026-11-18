---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar pivotant velours noir matelassé, à accoudoirs, réglable — lot de 2"
fournisseur: "Temu 601100684549472"
created: 2026-11-16
statut: en ligne (2026-11-17)
---

# Carrousel v2 — Tabouret pivotant velours noir à accoudoirs

Troisième carrousel sur le gabarit crème (`../tabouret-velours-tresse-creme-dore-v2/`), à la demande de Raji (« fais un 3e produit pour être sûr »).

**Décor :** D1 « Cuisine sauge », pour les images 1 et 12.

**Références jointes au moteur :** `refs/1-produit-fournisseur.jpg` (forme), `refs/2-client-couleur-reelle.jpeg` (vraie couleur), `refs/3-client-losanges.png` (matelassage). Cotes : `refs/5-cotes-fournisseur.jpg`.

**Référence de dos (corrigée le 18-11) :** `refs/4-client-dos.jpeg` = avis n° 64 de `refs/temu-601100684549472/avis.md`, coloris Gris profond (`avis-photos/064-2.jpeg`, recadrée comme pour le gris v2) : seule vraie vue de dos de ce modèle, extérieur de coque UNI. Elle sert à la structure du dos seulement, pas à la couleur. L'ancienne référence `4-client-dos-structure.jpeg` montrait en fait l'intérieur du dossier vu de devant ; elle est retirée de `refs/` et rangée dans `_travail/archive-dos-matelasse/`.

| # | Fichier | Contrôle (16/11) |
|---|---|---|
| 1 | `01-ilot-deux-tabourets.png` | 2 tabourets devant l'îlot sauge, cruche d'eucalyptus et planche. Fidèle. |
| 2 | `02-fond-blanc-deux-angles.png` | Fond blanc, deux angles. Fidèle. |
| 3 | `03-cotes.png` | `_travail/cotes.py` : 51 cm accoudoirs compris, dossier 41 cm de large et 37 cm de haut, assise 53 à 73 cm, socle 41 cm. Ni profondeur d'assise (ambiguë en trois-quarts) ni hauteur totale (non donnée). |
| 4 | `04-macro-velours.png` | Velours noir, pli en diagonale. |
| 5 | `05-guide-hauteurs.png` | `_travail/guide_hauteurs.py` : îlot 90 cm, assise 60 à 65 cm ; bar 100 cm, assise 70 à 73 cm ; « pour un plan de 80 à 100 cm ». Pas de panneau table haute : le tabouret ne monte qu'à 73 cm. |
| 6 | `06-profil.png` | Profil strict. |
| 7 | `07-gros-plan-dossier-assise.png` | Gros plan des losanges, des accoudoirs et de l'assise. |
| 8 | `08-face.png` | Face stricte. |
| 9 | `09-dos.png` | **Refaite le 18/11** (essai 1 gardé). Dos strict, symétrique : extérieur de coque en velours noir UNI, couture sur le haut et les côtés, flancs des accoudoirs unis, aucun losange visible ; levier à droite, colonne, repose-pieds et socle noirs. Marges remises à 80 % de la hauteur (`_travail/marges.py`, original `_travail/09-dos-brut.png`). |
| 10 | `10-gros-plan-dos.png` | **Refaite le 18/11** (essai 1 gardé). Gros plan de trois-quarts arrière, coupé à gauche et sous l'assise : dos uni, couture du haut et du côté, accoudoir droit entier avec du blanc à droite ; les losanges ne se voient qu'à l'intérieur de l'accoudoir, au-delà du bord. |
| 11 | `11-trois-quarts-avant.png` | Trois-quarts avant. |
| 12 | `12-avis-client.png` | Avis réel de ce modèle (avis n° 32, coloris Noir, 5 étoiles) : « J'ai adoré, confortable et comme sur les photos ». Étoiles et citation seulement. |

## En ligne sur Shopify (2026-11-17)

Ces 12 images remplacent les 9 du v1 sur la fiche d'origine, lancée par Raji avec la génération automatique de tous les carrousels (« tu peux faire tous les carrousels, en automatique »).
- Envoi en JPEG qualité 86.
- Ordre de l'opération : nouvelles images ajoutées, attente qu'elles soient prêtes, puis retrait des anciennes.
- Les textes alternatifs sont dans la clé `alts` de la fiche `.json`, qui pointe désormais vers ce dossier.

## Dos corrigé (2026-11-18)

**Le défaut.** Les images 9 et 10 du 16-11 montraient un dos matelassé de losanges. Ce dos n'existe pas : sur ce modèle, l'extérieur de la coque est UNI. La référence de dos de l'époque (`4-client-dos-structure.jpeg`) montrait en fait l'intérieur du dossier, vu de devant. La vraie vue de dos d'un client (avis n° 64, même modèle en Gris profond) et la galerie du fournisseur (`galerie/09.jpg`) montrent un dos uni, comme les carrousels `../tabouret-velours-pivotant-gris-v2/` et `../tabouret-velours-pivotant-marron-v2/`. Montrer un dos qui n'existe pas trompe le client : images refaites.

**Refait :**
- Prompts `prompts/09-dos.txt` et `prompts/10-gros-plan-dos.txt` réécrits d'après ceux du gris v2 : velours noir et métal noir, même coque que les images 6, 8 et 11. Dos uni ; losanges seulement à l'intérieur du dossier et des accoudoirs.
- Deux références : `refs/1-produit-fournisseur.jpg` (forme, vrai noir, losanges intérieurs) et `refs/4-client-dos.jpeg` (structure du dos, couleur grise à ignorer, dit dans le prompt).
- Moteur : Codex seul, `_travail/generer_codex.sh` (copie de celui du transparent, chemins absolus, sorties et journaux dans `scratchpad/noir-dos/codex/`, hors vault). Deux files en parallèle. Un essai chacune, gardé : 60 s pour l'image 9, 65 s pour l'image 10. Aucun quota touché.
- Marges : image 9 ramenée de 98 % à 80 % de la hauteur (`_travail/marges.py`, copie du gris). L'image 10 est un gros plan coupé, elle n'a pas de marges à remettre.
- Archive : anciennes images 9 et 10 (avec leurs journaux), anciens prompts, ancienne référence de dos et ancienne planche dans `_travail/archive-dos-matelasse/`. `planche-v2.jpg` est refaite avec les nouveaux dos.

**En ligne (18-11) :**
- Sauvegarde des 12 médias v2 d'avant la correction : `scratchpad/sauvegarde-produit/tabouret-velours-pivotant-noir-v2-avant-dos-medias.json` (hors vault).
- Envoi des 12 JPEG qualité 86 sur `gid://shopify/Product/16369037607237` par `scratchpad/outils/carrousel_un.py` : 12 ajoutées, toutes READY, 12 anciennes retirées.
- Vérifié par l'API Admin : 12 médias READY, textes alternatifs dans l'ordre. Alt 9 : « Dos uni du tabouret de bar en velours noir ». Alt 10 : « Gros plan sur le dos uni du tabouret de bar noir ». Les 10 autres textes n'ont pas changé.
- `fiches-produits/tabouret-velours-pivotant-noir.json` : seuls les alts 9 et 10 changent.
- Les 2 copies (`copies/`) avaient repris les anciennes images 9 et 10. Elles sont remontées par `scratchpad/lot/copie_monter.py --forcer`, avec la même image 1 et le même alt 1 qu'avant, et sont VÉRIFIÉES par l'API Admin. Sauvegardes d'avant : `scratchpad/sauvegarde-produit/<copie>-v2-avant-dos-medias.json`.

**Défaut connu, accepté :** les images 6, 8 et 11 (16-11) remplissent 96 à 98 % de la hauteur, contre 80 % pour la nouvelle image 9. Elles n'ont pas été touchées.
