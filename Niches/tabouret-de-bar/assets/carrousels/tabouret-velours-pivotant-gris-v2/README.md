---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar pivotant velours gris profond matelassé, à accoudoirs, réglable de 53 à 73 cm — lot de 2"
fournisseur: "Temu 601100684549472 (coloris Gris profond)"
created: 2026-11-18
statut: en ligne (2026-11-18), génération automatique du lot
---

# Carrousel v2 — Tabouret pivotant velours gris profond à accoudoirs

Modèle oublié dans le lot, repris le 18-11. C'est le MÊME tabouret que le pivotant velours noir (`../tabouret-velours-pivotant-noir-v2/`, même fiche Temu 601100684549472), dans le coloris « Gris profond ». Le noir sert de référence : même suite d'images, mêmes cotes, même guide des hauteurs (le tabouret ne monte qu'à 73 cm : îlot et bar, pas de table haute). Seuls le coloris et le décor changent. Aucune image du noir n'est reprise : les 11 images générées sont neuves.

Kit : `_travail/ecrire_prompts.py` sur la structure du gris (`../tabouret-tissu-lin-gris-clair-v2/`), par la version du pivotant marron (`../tabouret-velours-pivotant-marron-v2/`, même coque) ; `_travail/generer_codex.sh` du transparent (`../tabouret-transparent-pieds-chromes-66-cm-v2/`, chemins absolus, sorties dans le scratchpad) ; `cotes.py`, `guide_hauteurs.py`, `carte_avis.py` du noir.

**Déroulé (18-11) :** préparation de 9 h 36 à 9 h 41 (références, prompts), génération de 9 h 41 à 9 h 51, mise en ligne à 9 h 54.

**Décor :** D8 « Enduit arrondi et zellige vert », pour les images 1 et 12. 2e usage : D8 a déjà servi au tabouret industriel noir et bois (`../tabouret-industriel-noir-bois-sans-dossier-v2/`). Texte de la bibliothèque gardé, puis détaillé : îlot de 90 cm en enduit blanc chaud aux angles arrondis, plan en noyer épais, meubles bas en enduit avec plan en noyer contre le mur du fond, crédence en zellige vert bouteille, parquet de chêne miel à longues lames. Ajouts du brief : prise murale française (décrite en détail), deux objets sur le plan, aucune nourriture.

Pour que les deux images 1 ne se ressemblent pas (consigne du 18-11) :

| | Industriel noir et bois (1er usage) | Ce modèle |
|---|---|---|
| Caméra (image 1) | de face | de biais, à 30 degrés sur la droite : l'îlot fuit vers la gauche, son bout arrondi se voit à droite |
| Mur du fond | étagère en noyer avec bols et cruche en laiton, applique en laiton, deux globes opalins | grande hotte arrondie en enduit, ni étagère ni suspension |
| Objets sur le plan | cruche en grès avec branches d'olivier, carafe d'eau | vase en verre avec des tulipes blanches, bougeoir en laiton avec une bougie blanche |
| Prise | sur le zellige | sur le bout arrondi de l'îlot, sous le plan |
| Lumière | de gauche | de droite |

**Coloris :** « Gris profond » d'après les photos des clients de ce coloris : gris moyen à foncé, neutre, un peu froid (graphite), reflet argenté sur le velours ; l'assise paraît souvent d'un ton plus foncé, selon le sens du poil. Le gris de la galerie du fournisseur est plus clair et bleuté : le prompt le dit.

**Références jointes au moteur** (toutes viennent de `refs/temu-601100684549472/`) :

| Fichier | Source | Rôle |
|---|---|---|
| `refs/1-produit-fournisseur.jpg` | `galerie/01.jpg` | forme : deux tabourets gris, l'un de trois-quarts, l'autre de face, fond blanc, sans texte |
| `refs/2-client-couleur.jpeg` | avis n° 12, coloris Gris profond (`avis-photos/012-1.jpeg`, recadrée sous les meubles) | vraie couleur, losanges du dossier et des accoudoirs, assise unie, métal noir |
| `refs/3-client-losanges.jpeg` | avis n° 4, coloris Gris profond (`avis-photos/004-2.jpeg`, haut recadré) | losanges de près, assise unie, colonne et socle |
| `refs/4-client-dos.jpeg` | avis n° 64, coloris Gris profond (`avis-photos/064-2.jpeg`, recadrée) | seule vraie vue de dos : extérieur de coque uni ; vues de dos seulement |
| `refs/6-client-matiere.jpeg` | avis n° 12 (`avis-photos/012-2.jpeg`, recadrée sur l'assise et les losanges) | velours, pour l'image 4 (avec la 3) |

Cotes : `refs/5-cotes-fournisseur.jpg` (`galerie/05.jpg`). Photos écartées : avis n° 62 et 176 (assise rayée ou abîmée, 3 et 1 étoiles), photos de cartons et de notice, galerie à textes (`03`, `04`, `08`, `09`, `detail/`), galerie noire (`02`, `07`). Ni les images du v1, ni celles du noir v2, ni les photos de Maison Pavane.

**Dos (écart avec le noir) :** les prompts du noir (16-11) décrivaient un dos matelassé de losanges, et ses images 9 et 10 le montrent ainsi. La photo de dos d'un client de ce coloris (avis n° 64) et la galerie du fournisseur (`galerie/09.jpg`) montrent un extérieur de coque UNI, avec une couture sur les bords, comme chez le marron (avis n° 8 de sa fiche). Ici les images 9 et 10 suivent la photo réelle : dos uni. Le noir v2 n'est pas touché (signalé à l'agent principal).

**Cas particuliers du brief (§ 3) :**
- **Réglable (53 à 73 cm)** : deux panneaux, comme le noir : îlot de 90 cm (assise 60 à 65 cm) et bar de 100 cm (assise 70 à 73 cm), phrase « Ce tabouret se règle de 53 à 73 cm : pour un plan de 80 à 100 cm. » Pas de table haute de 105 cm : la plage ne monte pas assez.
- **Avec dossier, lot de 2, vraie vue de dos** : gabarit normal (image 7 = dossier et assise, images 9 et 10 = dos).
- **Avis** : un vrai avis en français du même coloris existe : l'image 12 garde la carte.

**Moteur :** Codex seul (`_Scripts/codex_image_cli.sh`, sans fenêtre), via `_travail/generer_codex.sh` (garde-temps de 7 min, une relance, code 3 = quota), deux files au plus : `fileA` et `fileB` (les 11 images), puis `fileC` (image 1, 2e essai). Chaque génération a pris de 65 s à 3 min 15. Aucun quota touché, pas de passage par ChatGPT web. Journaux : `_travail/file*.log` et `_travail/codex-*.out` ; images de travail dans `scratchpad/lot/31-tabouret-velours-pivotant-gris/codex/` (hors vault).

**Marges blanches :** Codex a cadré les images 6, 8, 9 et 11 trop serré (94 à 98 % de la hauteur). `_travail/marges.py` les ramène à 80 %, tabouret recentré ; originaux dans `_travail/*-brut.png`. Seuil de blanc remis à 240 (le transparent l'avait monté à 250 pour sa coque claire). Image 2 gardée telle quelle (80 % de la hauteur, marges tout autour).

**Prises murales :** images 1 (2e essai) et 12, prises françaises (deux trous côte à côte, broche de terre en haut). Le moteur y a laissé une vis entre les trous et de petites marques sur le bord de l'alvéole (3 h, 6 h, et 9 h sur l'image 1). `_travail/prise_nettoyage.py` les efface en reprenant la teinte voisine (originaux : `_travail/01-ilot-deux-tabourets-essai2.png`, `_travail/12-fond-avis-brut.png`). La prise elle-même n'est pas remplacée.

Commandes, pour refaire une image à la main (depuis ce dossier, `python3` et pas `python3 -I`, polices dans `scratchpad/fonts`) :
- prompts : `python3 _travail/ecrire_prompts.py` ;
- génération (reprise après un quota, ou image à refaire) : `bash _travail/generer_codex.sh <nom> [<nom> …]`, deux files au plus ; code 3 = « usage limit », attendre le retour du quota et relancer la même commande ;
- marges : `python3 _travail/marges.py 06-profil` (lit toujours `_travail/06-profil-brut.png` s'il existe) ;
- prises : `python3 _travail/prise_nettoyage.py 01 _travail/01-ilot-deux-tabourets-essai2.png 01-ilot-deux-tabourets.png` et `python3 _travail/prise_nettoyage.py 12 _travail/12-fond-avis-brut.png _travail/12-fond-avis.png` ;
- cotes : `python3 _travail/cotes.py _travail/03-cotes-base.png 03-cotes.png` ;
- guide : `python3 _travail/guide_hauteurs.py <polices> 06-profil.png 05-guide-hauteurs.png` (`MASQUE=1` garde le masque pour contrôle) ;
- carte : `python3 _travail/carte_avis.py <polices> _travail/12-fond-avis.png 12-avis-client.png 520 585`.

| # | Fichier | Contrôle (18/11) |
|---|---|---|
| 1 | `01-ilot-deux-tabourets.png` | **Refaite une fois.** Essai 1 (`_travail/01-ilot-deux-tabourets-essai1-prise.png`) : image juste, mais prise sans broche de terre visible, avec une vis entre les trous et deux marques en haut et en bas du bord (lisible comme une prise allemande). Essai 2 (phrase « broche de terre bien visible » ajoutée) : prise française, marques résiduelles nettoyées. Deux tabourets entiers le long de l'îlot en enduit, caméra de biais, bout arrondi à droite avec la prise ; zellige vert, hotte en enduit, plaque de cuisson sur le plan du fond ; tulipes et bougeoir sur l'îlot. Produit fidèle : coque baquet, losanges à l'intérieur du dossier et des accoudoirs, assise unie, levier, colonne, repose-pieds et socle noirs. Les deux tabourets prennent environ 70 % de la largeur (60 % demandés), gardé : ils sont entiers et bien lisibles. Ni fenêtre, ni personne, ni nourriture, ni texte. |
| 2 | `02-fond-blanc-deux-angles.png` | Fond blanc ; à gauche de trois-quarts (flanc uni de la coque), à droite presque de face ; 80 % de la hauteur, marges tout autour. |
| 3 | `03-cotes.png` | Base presque de face (15 degrés). `_travail/cotes.py` : 51 cm accoudoirs compris, dossier 41 cm de large et 37 cm au-dessus de l'assise, assise de 53 à 73 cm, socle de 41 cm. Pas de profondeur d'assise (38 cm) : illisible de face. Pas de hauteur totale : le fournisseur ne la donne pas. Pas de « Ø ». |
| 4 | `04-macro-velours.png` | Velours gris graphite, une couture piquée en diagonale du bas à gauche vers le bord droit, losanges flous au-dessus. |
| 5 | `05-guide-hauteurs.png` | `_travail/guide_hauteurs.py`, comme le noir : îlot 90 cm (60 à 65 cm), bar 100 cm (70 à 73 cm), phrase du bas du noir. Silhouette tirée de `06-profil.png` (après marges) : socle y 1128, dessus de l'assise y 450 (caché par l'accoudoir en profil, reporté depuis la base des cotes), colonne raccourcie entre la manette et le repose-pieds. |
| 6 | `06-profil.png` | Profil, dossier à gauche, flanc uni de la coque, levier, repose-pieds. Marges remises. |
| 7 | `07-gros-plan-dossier-assise.png` | Gros plan des losanges, de l'accoudoir gauche et de l'assise unie, coupé à droite, haut du dossier à 12 %. |
| 8 | `08-face.png` | Face stricte, symétrique. Marges remises. |
| 9 | `09-dos.png` | Dos uni en velours, couture en haut, levier, repose-pieds et socle, conforme à la photo du client (avis n° 64). Marges remises. |
| 10 | `10-gros-plan-dos.png` | Gros plan de trois-quarts arrière, dos uni, coupé à gauche et sous l'assise, accoudoir droit entier. |
| 11 | `11-trois-quarts-avant.png` | Trois-quarts avant, tourné dans le sens opposé au tabouret gauche de l'image 2. Marges remises. |
| 12 | `12-avis-client.png` | Fond `_travail/12-fond-avis.png` (même cuisine D8 que l'image 1, caméra un peu de biais, tulipes et bougeoir aux deux bouts du plan, prise nettoyée), carte `_travail/carte_avis.py` posée sur l'enduit de l'îlot (y 520, x 585), au milieu du vide entre les deux tabourets. |

**Avis retenu (image 12) :** avis n° 4 de `refs/temu-601100684549472/avis.md`, coloris Gris profond, 5 étoiles, 9 févr. 2026, avec deux photos du client (dont `refs/3-client-losanges.jpeg`). Texte complet, mots inchangés : « Trop doux excellent produit bonne qualité », posé sur trois lignes. Il parle du produit (le velours, la qualité). La carte porte seulement les cinq étoiles et la citation (ni nom, ni date, ni modèle). Autres avis français du coloris : n° 3 et 46 (« conforme à la description »), n° 6, n° 66 (« Comme sur la photo »).

Défauts connus, acceptés :
- Image 1 : les deux tabourets prennent environ 70 % de la largeur au lieu de 60 %.
- Images 9 et 10 : dos uni, différent du dos matelassé du noir v2 (voir « Dos »).
- Image 6 : le repose-pieds se lit un peu en ellipse, le profil n'est pas parfaitement strict (comme chez le noir et le marron).

## En ligne sur Shopify (2026-11-18)

Ces 12 images remplacent les 9 du v1 sur `tabouret-de-bar-velours-gris-matelasse-pivotant-lot-de-2` (`gid://shopify/Product/16369050583365`, ACTIVE). Le v1 contenait en image 9 une carte « avis client, tabouret de bar velours marron », qui ne parlait pas de ce modèle : elle disparaît avec lui.
- Juste avant l'envoi, état relu sur Shopify : 9 médias, tous créés le 13-11 (v1), aucun carrousel v2 déjà posé par le PC.
- Sauvegarde des 9 médias v1 avant l'envoi : `scratchpad/sauvegarde-produit/tabouret-velours-pivotant-gris-v1-medias.json` (hors vault).
- Envoi en JPEG qualité 86, par `scratchpad/outils/carrousel_un.py` : 12 nouvelles images ajoutées, toutes READY, puis retrait des anciennes (9 retirées, aucune erreur).
- Vérification : le `curl` du site public (`/products/<handle>.json`) échoue derrière le pare-feu du Mac (code 60, certificat SSL intercepté). Vérifié par l'API Admin : 12 médias, tous READY, textes alternatifs dans l'ordre, le premier = celui de l'image 1.
- `fiches-produits/tabouret-velours-pivotant-gris.json` : `carrousel` pointe vers ce dossier, `alts` porte les 12 textes (copie de travail : `scratchpad/lot/31-tabouret-velours-pivotant-gris/alts.json`, hors vault).

Les 3 copies (`tabouret-velours-pivotant-gris--c-pivotante`, `--gris`, `--moderne`) gardent le v1 pour l'instant.

Planche : `planche-contact.jpg`.
