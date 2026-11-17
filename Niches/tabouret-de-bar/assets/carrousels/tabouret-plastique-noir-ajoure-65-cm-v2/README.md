---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar plastique noir à dossier ajouré, assise fixe à 64,5 cm — lot de 2"
fournisseur: "Temu 601099685252829"
created: 2026-11-17
statut: en ligne (2026-11-17), génération automatique du lot
---

# Carrousel v2 — Tabouret plastique noir à dossier ajouré 65 cm

Fait par la génération automatique lancée par Raji le 17-11, sur le kit du gris (`../tabouret-tissu-lin-gris-clair-v2/`) et le script Codex du rouge (`../tabouret-simili-rouge-reglable-v2/_travail/generer_codex.sh`). Ce qui change : le bloc produit, la matière de l'image 4, le décor, les références, les cotes, le guide et l'avis.

**Décor :** D12 « Blanc et trois globes », pour les images 1 et 12. Cuisine blanche sans poignées, colonnes en chêne clair, îlot en chêne clair à plan blanc (90 cm), trois suspensions globes plissées blanches, parquet chêne pâle. Ajouts du brief : prise murale française sur le flanc blanc de l'îlot, deux objets sur le plan (un vase blanc avec des branches d'olivier, une carafe d'eau), aucune nourriture. D12 a un îlot : la composition du gabarit ne change pas.

**Références jointes au moteur** (toutes viennent de `refs/temu-601099685252829/`) :

| Fichier | Source | Rôle |
|---|---|---|
| `refs/1-produit-fournisseur.jpg` | `galerie/03.jpg`, tabouret de gauche recadré seul | forme : vue nette de trois-quarts, noir, sans texte |
| `refs/2-client-couleur.jpeg` | avis n° 1, coloris Noir (`avis-photos/001-1.jpeg`) | vraie couleur (noir mat), coque, quatre pieds fuselés, repose-pieds carré |
| `refs/3-client-profil.jpeg` | avis n° 5, coloris Noir (`avis-photos/005-1.jpeg`) | vue de côté et de dessus : assise pleine, croisillon qui enveloppe les côtés |
| `refs/4-client-dos.jpeg` | avis n° 20, coloris Gris (`avis-photos/020-3.jpeg`) | dos réel du même modèle, de face ; vues de dos seulement, le prompt garde le noir |
| `refs/6-client-matiere.jpeg` | avis n° 1 (`avis-photos/001-1.jpeg`, recadrée sur le croisillon et l'assise) | plastique, pour l'image 4 (avec la 2 pour la couleur) |

Cotes : `refs/5-cotes-fournisseur.jpg` (`galerie/04.jpg`).

**Cas particuliers du brief (§ 3) :**
- Hauteur fixe (64,5 cm) : le guide n'a qu'un panneau, l'îlot. 64,5 + 25 à 30 cm = un plan de 90 à 95 cm, le plan conseillé de la fiche. Pas de table haute de 105 cm (40 cm d'écart).
- Dos : il existe une vraie vue de dos de ce modèle (avis n° 20, de face ; aussi n° 21 de trois-quarts arrière, en gris, et n° 18 en noir mais petite). Les images 9 et 10 restent des vues de dos.
- Avec dossier, lot de 2 : rien à adapter.
- Avis : un vrai avis qui convient existe (n° 4). L'image 12 garde la carte.

**Moteur :** Codex (`_Scripts/codex_image_cli.sh`, sans fenêtre), via `_travail/generer_codex.sh` (garde-temps de 7 min, une relance), deux files (`fileA`, `fileB`). Les 11 images sont passées au premier essai, 55 à 70 s chacune. Pas de quota touché ; ChatGPT web n'a pas servi.

Les prompts sont écrits par `_travail/ecrire_prompts.py`. Les mots propres au gris dans les cadrages (« six squares », colonne, socle rond, levier) y sont remplacés par leur équivalent pour cette coque ajourée sur quatre pieds.

| # | Fichier | Contrôle (17/11) |
|---|---|---|
| 1 | `01-ilot-deux-tabourets.png` | 2 tabourets entiers devant l'îlot en chêne clair à plan blanc, trois globes plissés, colonne en chêne, vase d'olivier et carafe d'eau sur le plan, prise française ronde (deux trous, broche de terre) sur le flanc blanc de l'îlot. Produit fidèle : coque noire mate d'une pièce, croisillon en losanges sur le dossier et les côtés, assise pleine, quatre pieds fuselés, repose-pieds carré. Les deux tabourets prennent environ 70 % de la largeur. |
| 2 | `02-fond-blanc-deux-angles.png` | Fond blanc ; à gauche de trois-quarts, à droite presque de face. |
| 3 | `03-cotes.png` | `_travail/cotes.py` : dossier de 21,5 cm au-dessus de l'assise, assise de 38,5 cm de large, assise à 64,5 cm du sol, hauteur totale de 84,5 cm, 44 cm au sol entre les deux pieds avant (cote oblique, le long du sol, comme sur la photo du fournisseur). Pas de profondeur d'assise (36 cm) ni de profondeur au sol (47 cm) : illisibles sur cette vue presque de face. Hauteurs prises au pied avant droit, le plus proche des verticales. |
| 4 | `04-macro-plastique.png` | Polypropylène noir mat, croisillon en losanges au-dessus, bande pleine courbe en diagonale, assise lisse en bas. Ni brillant, ni gris, ni tissu. |
| 5 | `05-guide-hauteurs.png` | `_travail/guide_hauteurs.py`. Un panneau recentré : îlot de 90 à 95 cm, assise de 64,5 cm, 25 à 30 cm entre les deux ; « Assise fixe à 64,5 cm : pour un îlot de 90 à 95 cm. » Silhouette tirée de `06-profil.png`, entière (pas de colonne à raccourcir) ; coque remplie (losanges pleins), piètement par seuil pour garder le vide entre les pieds. Le haut du dossier de la silhouette monte un peu plus que les 84,5 cm réels (proportions de l'image générée, mise à l'échelle sur l'assise). |
| 6 | `06-profil.png` | Profil strict, dossier à gauche, repose-pieds vu par la tranche. |
| 7 | `07-gros-plan-dossier-assise.png` | Gros plan du croisillon et de l'assise, coupé à droite, haut des pieds en bas. |
| 8 | `08-face.png` | Face. |
| 9 | `09-dos.png` | Dos : même croisillon vu de l'extérieur, rebord plein en haut, bande pleine en bas, fixations métal, conforme à la photo du client (avis n° 20). |
| 10 | `10-gros-plan-dos.png` | Gros plan de dos de trois-quarts, coupé à gauche, haut des pieds et platine vissée en bas. |
| 11 | `11-trois-quarts-avant.png` | Trois-quarts avant. |
| 12 | `12-avis-client.png` | Fond `_travail/12-fond-avis.png` (décor D12, Codex), carte `_travail/carte_avis.py` posée sur la façade de l'îlot (y = 640) pour ne couvrir ni le vase ni la carafe. Une fenêtre au bord gauche, fermée par un store baissé opaque : rien du dehors. |

**Avis retenu (image 12) :** avis n° 4 de `refs/temu-601099685252829/avis.json`, coloris Noir / 2 pièces (le coloris de la fiche), 5 étoiles, 12 juil. 2025. Texte complet, sans coupe, mots inchangés : « Conforme à la photo, c'est de très bonne qualité. » La carte porte seulement les étoiles et la citation. Écartés : n° 1 (parle du rapport qualité prix et d'une vis abîmée), n° 11 (« Excellente assise et stabilité, beaux tabourets de bar », bon aussi, mais le n° 4 colle au modèle de la carte crème : fidèle à la photo, bonne qualité).

## En ligne sur Shopify (2026-11-17)

Ces 12 images remplacent les 9 du v1 sur `tabouret-de-bar-plastique-noir-ajoure-65-cm-lot-de-2` (`gid://shopify/Product/16370134286661`, ACTIVE). Le v1 contenait en image 9 une carte « avis client, tabouret de bar velours marron », qui ne parlait pas de ce modèle : elle disparaît avec lui.
- Sauvegarde des 9 médias v1 avant l'envoi : `scratchpad/sauvegarde-produit/tabouret-plastique-noir-ajoure-65-cm-v1-medias.json` (hors vault).
- Envoi en JPEG qualité 86, par `scratchpad/outils/carrousel_un.py` : nouvelles images ajoutées, attente qu'elles soient prêtes, puis retrait des anciennes (9 retirées, aucune erreur).
- Vérifié en ligne (`/products/<handle>.json`) : 12 images, premier texte alternatif = celui de l'image 1.
- Les textes alternatifs sont dans la clé `alts` de `fiches-produits/tabouret-plastique-noir-ajoure-65-cm.json`, qui pointe désormais vers ce dossier.

Les 3 copies (`tabouret-plastique-noir-ajoure-65-cm--c-noire`, `--65-cm`, `--avec-dossier`) gardent le v1 pour l'instant.

Planche : `planche-contact.jpg`.
