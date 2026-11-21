---
type: carrousel-copies
niche: "Tabouret de bar"
original: "tabouret-velours-bordeaux-reglable"
created: 2026-11-18
---

# Copies de `tabouret-velours-bordeaux-reglable` : image 1 refaite

Règle de Raji (16-11) : une copie garde le carrousel v2 de son original (`../`) et ne change que l'image 1, dans un autre décor de la rotation. Les images 2 à 12 et leurs textes alternatifs sont repris de l'original en ligne.

- Image 1 : `<copie>-01.png` ; prompt : `<copie>-01.txt`. Le prompt est celui de l'image 1 de l'original (`../prompts/01-ilot-deux-tabourets.txt`), avec un autre bloc décor et un autre cadrage : appareil de biais, plus haut ou plus bas que les images 1 qui avaient déjà servi ce décor, et deux autres objets sur le plan. Les blocs produit et règles sont inchangés.
- Références jointes : celles de l'image 1 de l'original, `../refs/1-…`, `2-…` et `3-…`.
- Moteur : Codex CLI (`_Scripts/codex_image_cli.sh`, sans fenêtre), garde-temps de 7 min, une relance.
- Mise en ligne le 2026-11-18 : image 1 en JPEG qualité 86, ajout des 12 images, attente qu'elles soient prêtes, puis retrait des anciennes. Vérification par l'API Admin. La sauvegarde des médias d'avant est hors vault (`scratchpad/sauvegarde-produit/<copie>-v1-medias.json`).

| Copie | Décor | Essais | Contrôle | En ligne |
|---|---|---|---|---|
| `tabouret-velours-bordeaux-reglable--rouge` (`tabouret-de-bar-rouge-bordeaux-en-velours-capitonne`) | D7 « Carreaux ciment » | 1 | Deux tabourets entiers devant la table haute en chêne sur pieds noirs, appareil plus haut (125 cm) et de biais à droite, environ 69 % de la largeur. Sol en carreaux de ciment hexagonaux à motif de cubes, crédence en carreaux de ciment noir et blanc, caoutchouc en pot noir ; sur la table, une sansevière en pot blanc et un plateau rond noir vide. Produit fidèle (velours bordeaux framboise, carrés cousus, pied noir). Prise : deux trous et broche en haut, plus un point entre les trous et une marque en bas, effacés en PIL (dégradé d'un pixel à l'autre, `prise_degrade.py`), essai 1 gardé. | VÉRIFIÉ (12 médias READY, alt 1) |
| n° 49 `tabouret-velours-bordeaux-reglable--c-velours` | D5 | 1 (PC, Codex compte 1, `../../_outils/copies_groupe56_prompts.py`) | produit fidèle à l'image 1 de l'original, deux sièges entiers, décor habillé, rien dehors, aucune personne, aucun texte, aucune nourriture ; prise retouchée (`prise_nettoyage.py --vertical 173,179,433,440`) ; alt : « Deux chaises de bar en velours bordeaux devant une péninsule en noyer à plan blanc » | VÉRIFIÉ, 21-11 (PC, `../../_outils/envoi_copie.py`) |
| n° 50 `tabouret-velours-bordeaux-reglable--cuisine` | D6 | 1 (PC, Codex compte 1, `../../_outils/copies_groupe56_prompts.py`) | produit fidèle à l'image 1 de l'original, deux sièges entiers, décor habillé, rien dehors, aucune personne, aucun texte, aucune nourriture ; prise remplacée par une plaque française greffée (`../../_outils/prise_greffe.py`, donneur : image 1 de la copie n° 64, plaque 109,384,167,446 → 127,184,188,241, `--teinte`) ; alt : « Deux tabourets de bar en velours bordeaux devant un îlot en bois foncé à plan en cascade, sous des suspensions en bois » | VÉRIFIÉ, 21-11 (PC, `../../_outils/envoi_copie.py`) |
