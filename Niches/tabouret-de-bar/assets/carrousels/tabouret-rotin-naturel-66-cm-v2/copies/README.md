---
type: carrousel-copies
niche: "Tabouret de bar"
original: "tabouret-rotin-naturel-66-cm"
created: 2026-11-18
---

# Copies de `tabouret-rotin-naturel-66-cm` : image 1 refaite

Règle de Raji (16-11) : une copie garde le carrousel v2 de son original (`../`) et ne change que l'image 1, dans un autre décor de la rotation. Les images 2 à 12 et leurs textes alternatifs sont repris de l'original en ligne.

- Image 1 : `<copie>-01.png` ; prompt : `<copie>-01.txt`. Le prompt est celui de l'image 1 de l'original (`../prompts/01-ilot-deux-tabourets.txt`), avec un autre bloc décor et un autre cadrage : appareil de biais, plus haut ou plus bas que les images 1 qui avaient déjà servi ce décor, et deux autres objets sur le plan. Les blocs produit et règles sont inchangés.
- Références jointes : celles de l'image 1 de l'original, `../refs/1-…`, `2-…` et `3-…`.
- Moteur : Codex CLI (`_Scripts/codex_image_cli.sh`, sans fenêtre), garde-temps de 7 min, une relance.
- Mise en ligne le 2026-11-18 : image 1 en JPEG qualité 86, ajout des 12 images, attente qu'elles soient prêtes, puis retrait des anciennes. Vérification par l'API Admin. La sauvegarde des médias d'avant est hors vault (`scratchpad/sauvegarde-produit/<copie>-v1-medias.json`).

| Copie | Décor | Essais | Contrôle | En ligne |
|---|---|---|---|---|
| `tabouret-rotin-naturel-66-cm--c-osier` (`chaise-de-bar-facon-osier-coque-en-rotin-tresse`) | D27 « Table haute de salle à manger » | 1 | D27 n'a pas d'îlot : chaises devant une table haute en frêne teinté noir (95 cm), sur un tapis en jute, appareil plus haut et de biais à gauche, environ 60 % de la largeur. Affiche abstraite en arches bleu profond et sable, suspension plissée en papier ; sur la table, un lierre en pot de terre cuite et un bougeoir en grès. Produit fidèle (coque d'une pièce, chevrons sur trois montants, quatre pieds noirs, cadre repose-pieds). Prise : broche en haut et deux trous, plus un point entre les trous et une marque en bas, effacés en PIL (`prise_degrade.py`), essai 1 gardé. | VÉRIFIÉ (12 médias READY, alt 1) |
| n° 43 `tabouret-rotin-naturel-66-cm--beige` | D26 | 1 (PC, Codex compte 1, `../../_outils/copies_groupe56_prompts.py`) | produit fidèle à l'image 1 de l'original, deux sièges entiers, décor habillé, rien dehors, aucune personne, aucun texte, aucune nourriture ; prise conforme, aucune retouche ; paire à environ 68 % de la largeur ; alt : « Deux tabourets de bar en rotin tressé naturel devant un îlot en tasseaux de noyer à plan en travertin » | VÉRIFIÉ, 21-11 (PC, `../../_outils/envoi_copie.py`) |
| n° 45 `tabouret-rotin-naturel-66-cm--c-rotin` | D1 | 1 (PC, Codex compte 1, `../../_outils/copies_groupe56_prompts.py`) | produit fidèle à l'image 1 de l'original, deux sièges entiers, décor habillé, rien dehors, aucune personne, aucun texte, aucune nourriture ; prise remplacée par une plaque française greffée (`../../_outils/prise_greffe.py`, donneur : image 1 de la copie n° 64, plaque 109,384,167,446 → 128,476,188,536) ; alt : « Deux chaises de bar en rotin tressé naturel devant un îlot vert sauge à plan en chêne » | VÉRIFIÉ, 21-11 (PC, `../../_outils/envoi_copie.py`) |
