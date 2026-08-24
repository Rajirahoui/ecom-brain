#!/bin/bash
# carousel_samechat.sh — 🚧 SQUELETTE — pilote ChatGPT (web) via Playwright pour générer
# un carrousel produit en img2img : 1 produit = 1 chat, 2 références attachées par slide.
#
# Méthode complète : cerveau 03, "Recette carrousel produit (img2img ChatGPT)".
# Convention (héritée Vinted) : les sélecteurs ChatGPT changent souvent -> on les capture
# EN LIVE au premier carrousel réel, puis on fige ici la version qui marche.
#
# Usage prévu : carousel_samechat.sh <dossier_refs> <dossier_produit> <dossier_sortie>
#   <dossier_refs>    = refs concurrent (mises en scène à reproduire), triées 00.., 01..
#   <dossier_produit> = vraies photos de NOTRE produit (fournisseur)
#   <dossier_sortie>  = rendus téléchargés, nommés comme la réf source
#
# Flux à implémenter (playwright-cli, session dédiée) :
#   1. Ouvrir chatgpt.com, session connectée -> NOUVEAU chat (1 produit = 1 chat, jamais réutiliser).
#   2. Pour chaque slide :
#      a. Attacher réf concurrent + vraie photo produit dans le composer
#         (setFiles d'abord ; refus Chrome -> drag & drop depuis le Finder, secours validé Vinted).
#      b. Envoyer le prompt double LOCK (gabarit dans la recette) — cover validée en 3e réf si dérive décor.
#      c. Attendre la fin de génération, télécharger le rendu dans <dossier_sortie>.
#      d. PAUSE QC : fidélité produit + continuité décor + halal. Rejet -> régénérer, on n'avance pas.
#   3. Cadence humaine (pas de rafale), un seul compte, jamais deux produits en parallèle.
#
# GARDE-FOUS (repris de la recette, à coder, pas seulement à lire) :
#   - refuser de tourner si un des deux dossiers d'entrée est vide ;
#   - jamais d'image d'un autre produit dans le chat ;
#   - rendu contenant logo/watermark concurrent = supprimé.
set -euo pipefail
echo "🚧 Squelette — à cracker au premier carrousel réel (capturer les sélecteurs ChatGPT en live," >&2
echo "   puis figer le flux ici). Méthode : Recette carrousel produit (img2img ChatGPT), cerveau 03." >&2
exit 2
