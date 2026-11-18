---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar scandinave, coque blanche moulée et coussin blanc, quatre pieds en hêtre, anneau repose-pieds chromé, assise fixe à 69 cm — lot de 2"
fournisseur: "Temu 603735682040120"
created: 2026-11-17
statut: en ligne (2026-11-18), génération automatique du lot
---

# Carrousel v2 — Tabouret de bar scandinave à coque blanche, 69 cm

Génération automatique lancée par Raji le 17-11, sur le kit du gris (`../tabouret-tissu-lin-gris-clair-v2/`) et le script Codex du rouge (`../tabouret-simili-rouge-reglable-v2/_travail/generer_codex.sh`). Ce qui change : le bloc produit, la matière de l'image 4, le décor, les références, les cotes, le guide et l'avis.

**Déroulé :** préparation le 17-11 vers 13 h (références, prompts, scripts, cotes, guide, carte, textes alternatifs), pendant que Codex et ChatGPT web étaient à court de quota. Génération et mise en ligne le 18-11, de 0 h 49 à 1 h 10, après le retour du quota Codex.

**Décor :** D22 « Enduit beige et rotin », pour les images 1 et 12. Texte de la bibliothèque repris tel quel, puis détaillé : îlot long aux deux bouts arrondis, en enduit beige à la chaux, plan assorti au bord arrondi, trois suspensions en rotin tressé, meubles bas en chêne clair et une étagère de céramiques crème au mur du fond, grands carreaux beiges au sol, lumière chaude d'après-midi venue de la gauche, hors champ. Ajouts du brief : prise murale française (décrite en détail, sur le flanc arrondi de l'îlot), deux objets au plus sur le plan (un vase de grès beige avec des herbes sèches, un bol en bois vide), aucune nourriture. D22 a un îlot : la composition du gabarit ne change pas. L'îlot est décrit à 95 cm de haut, pour l'assise fixe à 69 cm ; le haut du dossier (91 cm) reste juste sous le plan.

**Références jointes au moteur** (toutes viennent de `refs/temu-603735682040120/`) :

| Fichier | Source | Rôle |
|---|---|---|
| `refs/1-produit-fournisseur.jpg` | `galerie/01.jpg`, tabouret de gauche recadré seul, sur un carré blanc | forme : vue nette presque de face, fond blanc, sans texte |
| `refs/2-client-face.jpeg` | avis n° 5, coloris Blanc (`avis-photos/005-1.jpeg`), cette fiche | vraies couleurs ; support noir en croix et ses quatre douilles noires, vus de face |
| `refs/3-client-trois-quarts.jpeg` | avis n° 4, coloris Blanc (`avis-photos/004-3.jpeg`) | flanc de la coque, coussin et son bourrelet, anneau fixé à l'intérieur des pieds |
| `refs/4-client-dos.jpeg` | avis n° 4, coloris Blanc (`avis-photos/004-1.jpeg`) | dos réel, de trois-quarts arrière : coque lisse, support noir ; vues de dos seulement |
| `refs/6-client-matiere.jpeg` | avis n° 4 (`avis-photos/004-3.jpeg`, recadrée sur le coussin) | simili lisse et bourrelet du coussin, pour l'image 4 (avec la 3 pour la couleur) |

Cotes : `refs/5-cotes-fournisseur.jpg` (`galerie/05.jpg`).

L'avis n° 4 a été posté sur une autre fiche Temu du même modèle (goodsId 603468320352381, que Temu regroupe avec celle-ci). Le tabouret y est identique : même coque, même support noir à douilles, mêmes pieds en hêtre, même anneau. Ses photos servent seulement de référence de forme. La carte de l'image 12 prend, elle, un avis posté sur CETTE fiche. Pour la matière (6), la photo de l'avis n° 4 a été préférée à celle du n° 5 (`005-2.jpeg`, cette fiche) : sous la lumière chaude du n° 5, le coussin tire vers le crème, alors que la fiche et le fournisseur le donnent blanc.

Photos écartées : `galerie/04`, `06` (texte incrusté), `07` (une personne assise), les scènes `02`, `03`, `08`, `09`, `10` (fenêtres sur dehors, objets), `avis-photos/001-1.jpeg` (tabourets petits et lointains), `004-2.jpeg` (trop loin). Ni les images du v1 (`../tabouret-scandinave-coque-blanche-69-cm-v1/`) ni les photos de Maison Pavane.

**Cas particuliers du brief (§ 3) :**
- **Hauteur fixe (69 cm)** : le guide n'a qu'un panneau, recentré. 69 + 25 à 30 cm = un plan de 94 à 99 cm. Panneau « Îlot haut, plan de 95 à 100 cm », le plan conseillé de la fiche (puce « Assise à 69 cm, pour un plan de 95 à 100 cm »), pour que la page ne dise pas deux choses ; comptoir dessiné à 95 cm (26 cm d'écart). Phrase du bas : « Assise fixe à 69 cm : pour un plan de 95 à 100 cm. » Ni îlot de 90 cm (21 cm d'écart), ni table haute de 105 cm (36 cm). Panneau de 612 px, comme l'industriel, pour l'étiquette « 95 à 100 cm ».
- **Dos** : il existe une vraie vue de dos de ce modèle (avis n° 4, `004-1.jpeg`). Les images 9 et 10 restent des vues de dos.
- **Avec dossier, lot de 2** : l'image 7 garde le gros plan dossier + assise, l'image 1 montre deux tabourets.
- **Avis** : un vrai avis qui convient existe sur cette fiche (n° 2). L'image 12 garde la carte.

**Produit (bloc PRODUIT des prompts) :** coque moulée blanche d'une seule pièce, satinée mate ; dossier mi-haut, un peu plus large en haut, bord supérieur arrondi, qui descend en courbe vers l'assise ; assise en baquet peu profond, bord avant légèrement roulé ; coussin fin en simili blanc lisse, avec un bourrelet tout autour, posé dans la coque ; support noir en croix sous la coque, quatre douilles noires où s'emboîtent les pieds ; quatre pieds ronds en hêtre clair, un peu fuselés, très écartés ; un anneau chromé vissé à l'intérieur des pieds, à 30 cm du sol. Ni accoudoirs, ni vérin, ni pivot, ni barreaux. Le prompt dit « faux leather » pour le coussin (ce que montrent les photos) ; les textes alternatifs, eux, disent seulement « coussin rembourré », comme la fiche, qui ne donne pas la matière.

**Image 4 :** `04-macro-coussin` : le bourrelet du coussin en diagonale, le dessus rembourré flou au-dessus, une bande de coque lisse en dessous. Le nom ne dit pas « simili » : il finit dans le nom du fichier en ligne et la fiche ne donne pas la matière.

**Moteur :** Codex (`_Scripts/codex_image_cli.sh`, sans fenêtre), via `_travail/generer_codex.sh` (copie du rouge : garde-temps de 7 min, une relance, code 3 = quota), deux files en parallèle (`_travail/fileA.log`, `_travail/fileB.log`). Les 11 images sont sorties au premier essai, en 55 à 95 s chacune, 7 minutes en tout. Aucune image refaite. Pas de quota touché ; ChatGPT web (secours) n'a pas servi.

Les prompts sont écrits par `_travail/ecrire_prompts.py` (structure exacte du gris). Repris des autres modèles du lot : le profil strict renforcé du rouge, la coupe à droite renforcée de l'image 7 et le placement des tabourets de l'image 12 du scandinave bois et simili blanc, la prise française détaillée du métal noir.

**Avis retenu (image 12) :** avis n° 2 de `refs/temu-603735682040120/avis.json`, posté sur cette fiche (goodsId 603735682040120), coloris Blanc (le seul vendu), 5 étoiles, 8 sept. 2025. Texte complet, mots inchangés, sans coupe : « Très bien et beau ». La carte (`_travail/carte_avis.py`, 390 × 182 px, une ligne) porte seulement les étoiles et la citation. Pourquoi lui : c'est le seul avis en français qui parle du produit sans parler du prix. Les n° 1 et 5 disent « rapport qualité prix » (le prix est exclu), le n° 3 (« Super !!! ») ne dit rien du produit, les n° 4, 6, 7, 8 et 9 ne sont pas en français et viennent d'autres fiches Temu du même modèle, les n° 10 à 16 n'ont pas de texte.

**Cotes (image 3) :** valeurs du fournisseur (`galerie/05.jpg`), dans `_travail/cotes.py` : hauteur totale 91 cm, assise à 69 cm du sol, anneau repose-pieds à 30 cm du sol, assise 38,5 cm de large (d'une pointe du coussin à l'autre, comme le fournisseur). Pas tracées : les profondeurs (33 cm d'assise, 42,5 cm au sol), illisibles de face ; les 38,5 cm entre les pieds avant au sol (les pieds, très écartés, sont nettement plus larges que l'assise : deux traits de longueurs différentes portant le même « 38,5 cm » se contrediraient) ; les 22 cm du dossier, qui ne sont pas une valeur du fournisseur. Coordonnées relevées le 18-11 sur la base générée (balayage des rangs, puis zoom à la grille) : haut du dossier y = 98, dessus du coussin y = 400, anneau contre le pied avant droit y = 820, bas du pied avant droit y = 1138.

**Textes alternatifs :** les 12 sont dans la clé `alts` de `fiches-produits/tabouret-scandinave-coque-blanche-69-cm.json` (copie de travail : `scratchpad/lot/17-tabouret-scandinave-coque-blanche-69-cm/alts.json`, hors vault).

Commandes PIL, pour refaire une image à la main (depuis ce dossier, `python3` et pas `python3 -I`, polices dans `scratchpad/fonts`) :
- cotes : `python3 _travail/cotes.py _travail/03-cotes-base.png 03-cotes.png` (`--mesure` pour relever des coordonnées) ;
- guide : `python3 _travail/guide_hauteurs.py <polices> 06-profil.png 05-guide-hauteurs.png 1178 351 "630,650"` (bas des pieds, dessus du coussin, un point du fond enfermé entre les pieds, le support et l'anneau ; `MASQUE=1` garde le masque pour contrôle) ;
- carte : `python3 _travail/carte_avis.py <polices> _travail/12-fond-avis.png 12-avis-client.png 590`.

| # | Fichier | Contrôle (18/11) |
|---|---|---|
| 1 | `01-ilot-deux-tabourets.png` | 2 tabourets entiers devant l'îlot arrondi en enduit beige, plan assorti, trois suspensions en rotin, étagère de chêne avec céramiques crème et meubles bas en chêne au fond, grands carreaux beiges. Sur le plan : vase de grès avec herbes sèches, bol en bois vide. Prise française ronde (deux trous, broche de terre en haut, vis centrale) sur le flanc arrondi de l'îlot. Aucune fenêtre, rien du dehors. Produit fidèle : coque blanche d'une pièce, coussin et son bourrelet, support noir en croix à quatre douilles, quatre pieds en hêtre écartés, anneau chromé. Les deux tabourets prennent environ 55 % de la largeur. |
| 2 | `02-fond-blanc-deux-angles.png` | Fond blanc ; à gauche de trois-quarts, à droite presque de face ; rien de coupé (marges de 77 et 80 px). |
| 3 | `03-cotes.png` | `_travail/cotes.py` : 38,5 cm sur le coussin, 30 cm (anneau), 69 cm (assise) et 91 cm (total) à droite, sol sous le pied avant droit. |
| 4 | `04-macro-coussin.png` | Simili blanc à grain fin, bourrelet du coussin en courbe diagonale, bande de coque lisse dessous. Ni tissu, ni vernis, ni crème. |
| 5 | `05-guide-hauteurs.png` | `_travail/guide_hauteurs.py`. Un seul panneau recentré : « Îlot haut, plan de 95 à 100 cm », assise 69 cm, 25 à 30 cm d'écart, comptoir à 95 cm ; « Assise fixe à 69 cm : pour un plan de 95 à 100 cm. » Silhouette tirée de `06-profil.png` (sol y = 1178, coussin y = 351), entière, fond enfermé vidé depuis (630, 650) : coque, deux pieds en V renversé, anneau vu de côté. |
| 6 | `06-profil.png` | Profil strict, dossier à gauche : deux pieds en V renversé, anneau vu de chant, coque en L sans voir l'intérieur. |
| 7 | `07-gros-plan-dossier-assise.png` | Gros plan coque + coussin, coupé à droite et en bas, gauche dégagée. |
| 8 | `08-face.png` | Face stricte, symétrique, rien de coupé. |
| 9 | `09-dos.png` | Dos lisse de la coque, support noir et douilles, pieds et anneau, conforme à la photo du client (avis n° 4). |
| 10 | `10-gros-plan-dos.png` | Gros plan de trois-quarts arrière, coupé à gauche et en bas, droite dégagée. |
| 11 | `11-trois-quarts-avant.png` | Trois-quarts avant, tourné vers la gauche. |
| 12 | `12-avis-client.png` | Fond `_travail/12-fond-avis.png` (décor D22 : même îlot, mêmes vase, bol, suspensions et étagère qu'à l'image 1), tabourets aux deux bords, prise française sur le flanc gauche de l'îlot. Carte `_travail/carte_avis.py` posée à y = 590, sur l'enduit vide de l'îlot, entre les deux tabourets. |

Défaut connu, accepté : sur les images générées, le dossier est un peu plus haut par rapport aux pieds que sur les photos du fournisseur (rapport hauteur totale / hauteur d'assise d'environ 1,40 sur la base des cotes, contre 1,32 chez le fournisseur). Forme, couleurs et pièces sont fidèles ; les cotes portent les valeurs du fournisseur.

## En ligne sur Shopify (2026-11-18)

Ces 12 images remplacent les 9 du v1 sur `tabouret-de-bar-scandinave-coque-blanche-69-cm-lot-de-2` (`gid://shopify/Product/16370322997573`, ACTIVE). Le v1 contenait en image 9 une carte « avis client, chaise de bar velours marron », qui ne parlait pas de ce modèle : elle disparaît avec lui.
- Sauvegarde des 9 médias v1 avant l'envoi : `scratchpad/sauvegarde-produit/tabouret-scandinave-coque-blanche-69-cm-v1-medias.json` (hors vault).
- Envoi en JPEG qualité 86, par `scratchpad/outils/carrousel_un.py` : 12 nouvelles images ajoutées, toutes READY, puis retrait des anciennes (9 retirées, aucune erreur).
- Vérifié en ligne (`/products/<handle>.json`, une requête) : 12 images, premier texte alternatif = celui de l'image 1.
- `fiches-produits/tabouret-scandinave-coque-blanche-69-cm.json` : `carrousel` pointe vers ce dossier, `alts` porte les 12 textes.

Les 3 copies (`tabouret-scandinave-coque-blanche-69-cm--c-cuisine`, `--c-scandinave`, `--blanc-et-bois`) gardent le v1 pour l'instant.

Planche : `planche-contact.jpg`.
