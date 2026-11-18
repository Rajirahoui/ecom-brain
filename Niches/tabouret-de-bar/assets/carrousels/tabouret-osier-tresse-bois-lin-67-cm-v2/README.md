---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar en bois clair, dossier tressé en corde naturelle, assise rembourrée en lin beige, quatre pieds carrés et traverses en bois, assise fixe à 67 cm — lot de 2"
fournisseur: "Temu 606996266883677"
created: 2026-11-18
statut: en ligne (2026-11-18), génération automatique du lot
---

# Carrousel v2 — Tabouret de bar osier tressé, bois et lin, 67 cm

Fait dans la génération automatique lancée par Raji le 17-11. Base : le kit du gris (`../tabouret-tissu-lin-gris-clair-v2/`), le script Codex du rouge repris via le pliant noir à dossier (`../tabouret-pliant-noir-dossier-60-cm-v2/_travail/` : `generer_codex.sh`, `marges.py`, `ecrire_prompts.py`), `cotes.py` et `guide_hauteurs.py` du cannage (`../tabouret-cannage-rotin-bois-66-cm-v2/`), même cas de hauteur fixe. Ce qui change : le bloc produit, la matière de l'image 4, le décor, les références, les cotes, le guide et l'image 12.

**Déroulé :** le 18-11, préparation de 8 h 35 à 9 h (références, prompts, scripts, sauvegarde des médias v1), génération de 9 h à 9 h 08, mise en ligne à 9 h 10.

**Décor :** D11 « Blanc lumineux », pour les images 1 et 12. Les 27 décors ont tous servi une fois : la rotation repart, et D11 a déjà servi au velours vert (`../tabouret-velours-vert-coque-losanges-v2/`). Le texte de D11 est gardé (îlot blanc, plan blanc, mur blanc, parquet clair, carafe d'eau, lumière latérale franche). La composition change pour que les deux images 1 ne se ressemblent pas :

| | Velours vert (D11, 16-11) | Ce carrousel (D11, 18-11) |
|---|---|---|
| Caméra | de face, face à l'îlot | en biais (environ 30°), depuis la droite ; flanc droit de l'îlot visible |
| Lumière | de la gauche | de la droite, ombres en diagonale |
| Sur le plan | un bol blanc et un pot de basilic | une carafe d'eau et un verre |
| Mur | blanc nu | une étagère flottante en chêne clair avec trois vases blancs ; une colonne de rangement blanche sans poignée |
| Sol | parquet en lames larges | parquet en point de Hongrie |

Un seul verre au lieu des deux de la bibliothèque : deux objets au plus sur le plan (brief). Prise française sur le flanc de l'îlot, comme le veut la règle commune des décors (« one wall socket on the side of the island »). D11 a un îlot : la composition du gabarit ne change pas. L'îlot est décrit à 95 cm, pour l'assise fixe à 67 cm (28 cm d'écart, dans le plan conseillé de la fiche, 92 à 97 cm) ; le haut des montants (98 cm) arrive au niveau du plan.

**Coloris :** « Beige + Lin + Mousse-1 », le seul de la fiche. Bois massif teinte chêne clair (blond miel), dossier en corde de papier torsadée couleur paille, coussin en lin ivoire à beige clair avec passepoil.

**Références jointes au moteur** (toutes viennent de `refs/temu-606996266883677/`, aucune photo client : la fiche Temu n'a aucun avis) :

| Fichier | Source | Rôle |
|---|---|---|
| `refs/1-produit-fournisseur.jpg` | `galerie/08.jpg` | forme : vue nette de trois-quarts avant (avant vers la droite), fond blanc, sans texte |
| `refs/2-fournisseur-profil.jpg` | `galerie/10.jpg` | profil strict : montants arrière inclinés, épaisseur du coussin, ceinture d'assise, traverses |
| `refs/3-fournisseur-face.jpg` | `galerie/07.jpg` | vraies couleurs (chêne clair, corde paille, coussin ivoire) et motif du tressage vu de face |
| `refs/4-fournisseur-dos.jpg` | `galerie/11.jpg` | seule vue de dos, de trois-quarts arrière : dos du tressage, même motif ; vues de dos seulement |
| `refs/6-fournisseur-matiere.jpg` | `galerie/07.jpg`, recadrée sur la moitié droite du dossier (x 420-720, y 20-330) et agrandie ×3 | corde torsadée, raccord en diagonale entre les brins verticaux et horizontaux, montant en chêne : image 4 (avec la 3) |

Cotes : `refs/5-cotes-fournisseur.jpg` (`galerie/04.jpg`). Les 10 images de `detail/` sont des fichiers de `galerie/` (sommes de contrôle identiques).

Photos écartées : `galerie/01`, `02`, `03`, `05` et `06` (scènes de cuisine avec des bouteilles de vin dans un casier et sur l'étagère, et une fenêtre), `galerie/09` (bonne vue plongeante, redondante avec la 08). Ni les images du v1, ni les photos de Maison Pavane.

**Produit (bloc PRODUIT des prompts) :** tabouret en bois massif teinte chêne clair. Quatre pieds carrés droits, un peu effilés vers le sol, avec patins. Les pieds arrière montent au-dessus de l'assise et deviennent les deux montants du dossier, légèrement inclinés vers l'arrière, à sommet carré. Quatre traverses à la même hauteur, environ 23 cm du sol ; celle de devant sert de repose-pieds. Une ceinture en bois d'environ 7 cm sous l'assise. Le coussin, carré et épais d'environ 9 cm, est en lin ivoire uni avec un passepoil en bas. Le dossier, d'environ 31,5 cm de haut, est en corde de papier torsadée couleur paille, tressé façon paillage : quatre triangles, brins verticaux en haut et en bas, brins horizontaux sur les côtés qui s'enroulent autour des montants, raccords en X aplati avec une courte ligne horizontale au centre. Le haut des montants, nu, dépasse un peu du tressage. Ni accoudoirs, ni métal, ni pivot, ni vérin. Dos (photo 4) : même tressage, ceinture arrière en chêne, dos du coussin.

**Cas particuliers du brief appliqués :**
- **Pas de photo client** (0 avis) : formes, couleurs et détails viennent du fournisseur (`galerie/07`, `08`, `10`, `11`).
- **Dos :** il existe une vraie vue de dos chez le fournisseur (`galerie/11.jpg`, trois-quarts arrière). Les images 9 et 10 restent donc des vues de dos, comme le cannage et le pliant noir.
- **Avec dossier :** l'image 7 garde le gros plan dossier + assise.
- **Hauteur fixe (67 cm) :** le guide n'a qu'un panneau, l'îlot, recentré. 67 + 25 à 30 cm = un plan de 92 à 97 cm, qui est aussi le plan conseillé de la fiche (« Plan conseillé|92 à 97 cm »). Pas de table haute de 105 cm (38 cm d'écart).
- **Lot de 2 :** l'image 1 montre les deux tabourets.
- **Aucun avis :** l'image 12 devient `12-situation.png`, sans carte (voir plus bas).

**Moteur :** Codex seul (`_Scripts/codex_image_cli.sh`, sans fenêtre), via `_travail/generer_codex.sh` :
- garde-temps de 7 min, une relance, code 3 = quota ;
- deux files en parallèle (`fileA`, `fileB`), puis une file à la fois pour les deux reprises (`fileC` : image 12 ; `fileD` : image 7) ;
- les 13 générations sont passées au premier appel, en 55 à 105 s chacune ;
- aucun quota touché ; ChatGPT web (`generer_web.sh`, `gpt_image_web.mjs` du rouge, chemins corrigés) n'a pas servi.

Le script écrit images et journaux hors du vault (dossier temporaire de la session du lot, variable `OUT`), parce que la synchro git du vault fait des `pull --rebase --autostash` qui peuvent remplacer un fichier en cours d'écriture. Les images ont été contrôlées, puis copiées ici, avec une comparaison des sommes de contrôle. Les journaux des files sont recopiés dans `_travail/file*.log`.

**Prompts :** écrits par `_travail/ecrire_prompts.py`, sur la structure exacte du gris. La phrase de prise française (`PRISE`) reprend la version durcie du pliant noir (image du cadran). Après le 1er essai de l'image 12, une ligne de composition propre à cette image décrit la prise pièce par pièce, avec la moitié basse de l'alvéole lisse et vide. L'image 7 a reçu la coupe à droite renforcée du cannage.

**Marges blanches :** Codex a cadré les images 6, 8, 9 et 11 trop serré (91 à 94 % de la hauteur, pour 75 % demandés). `_travail/marges.py` les réduit (85 à 88 %) et les recentre sur une toile blanche, à 80 % de la hauteur ; les originaux sont dans `_travail/*-brut.png`. L'image 2 (75 % de la hauteur, 83 % de la largeur) est gardée telle quelle.

**Prises (images 1 et 12), retouche PIL :** les deux prises sorties sont françaises (broche de terre en métal en haut, deux trous côte à côte). Codex y a quand même ajouté une petite marque sombre en bas de l'alvéole : 4 à 6 px sur l'image de 1 254 px. S'y ajoutent un point pâle entre les trous et, sur l'image 12, un point sur le bord droit. Pour que la marque du bas ne se lise pas comme la griffe basse d'une prise allemande, `_travail/prise_nettoyage.py` efface ces marques seules : chaque ligne est remplacée par le dégradé des pixels voisins, puis adoucie. Rien d'autre n'est touché. Les images avant retouche sont gardées : `_travail/01-ilot-deux-tabourets-avant-nettoyage-prise.png` et `_travail/12-situation-avant-nettoyage-prise.png`. Ce n'est pas le remplacement complet de la prise prévu par le brief après deux essais ratés : la prise de ces deux images était déjà française.

Commandes PIL, pour refaire une image à la main (depuis ce dossier, `python3` et pas `python3 -I`, polices dans `scratchpad/fonts`) :
- marges : `cp _travail/06-profil-brut.png 06-profil.png`, puis `python3 _travail/marges.py reduire 06-profil.png _travail/06-profil-brut.png 0.80` (la commande recopie d'abord l'image dans le brut) ;
- cotes : `python3 _travail/cotes.py _travail/03-cotes-base.png 03-cotes.png` (`--mesure` pour relever des coordonnées) ;
- guide : `python3 _travail/guide_hauteurs.py <polices> 06-profil.png 05-guide-hauteurs.png 1127 438 "640,700;640,800"` (bas des patins, dessus du coussin, deux points du fond enfermé entre les pieds, la ceinture et les traverses ; `MASQUE=1` garde le masque pour contrôle) ;
- prises : `python3 _travail/prise_nettoyage.py _travail/01-ilot-deux-tabourets-avant-nettoyage-prise.png 01-ilot-deux-tabourets.png 1156,454,1160,459 1156,437,1159,441` et `python3 _travail/prise_nettoyage.py _travail/12-situation-avant-nettoyage-prise.png 12-situation.png 145,470,150,477 167,451,171,455 145,452,148,456`.

| # | Fichier | Contrôle (18/11) |
|---|---|---|
| 1 | `01-ilot-deux-tabourets.png` | 2 tabourets entiers devant l'îlot blanc, de trois-quarts (avant vers la droite, comme la photo 1), environ 70 % de la largeur. Flanc droit de l'îlot visible, avec la prise française (retouche des marques, voir plus haut). Étagère en chêne avec trois vases blancs, colonne blanche à droite, parquet en point de Hongrie, carafe et verre sur le plan, ombres franches venues de la droite. Aucune fenêtre, aucune personne, aucune nourriture, aucun texte. Produit fidèle : tressage en quatre triangles, haut des montants qui dépasse, coussin ivoire à passepoil, ceinture, pieds carrés, traverses tout autour. |
| 2 | `02-fond-blanc-deux-angles.png` | Fond blanc ; à gauche de trois-quarts (avant vers la droite, côté gauche visible), à droite presque de face. Entiers, 75 % de la hauteur, marges tout autour. |
| 3 | `03-cotes.png` | Tracé par `_travail/cotes.py` sur `_travail/03-cotes-base.png` (de face, 79 % de la hauteur). Cotes : 31,5 cm (du dessus de l'assise au haut du dossier, à gauche) ; 23 cm (repose-pieds), 67 cm (assise) et 98 cm (total), à droite, sol sous le patin avant droit. Échelle de 10,11 px/cm, prise sur la hauteur totale ; 67 cm tombe sur le haut du coussin (y = 448 pour 450 mesuré). Pas tracés : 44 et 41 cm (voir « À signaler »), 50 cm (flèche en biais, on ne sait pas ce qu'elle mesure), 9 cm (épaisseur du coussin, trop petit). Jamais de « Ø ». |
| 4 | `04-macro-tressage.png` | Corde de papier torsadée couleur paille, mate : brins verticaux flous en haut, raccord en diagonale du bas à gauche vers le bord droit, au tiers inférieur, brins horizontaux nets dessous. Ni plastique, ni cannage à jours, ni brillant. |
| 5 | `05-guide-hauteurs.png` | `_travail/guide_hauteurs.py`. Un panneau recentré : « Îlot de cuisine, plan de 92 à 97 cm », assise 67 cm, « 25 à 30 cm », comptoir dessiné à 95 cm. Phrase du bas : « Assise fixe à 67 cm : pour un plan de 92 à 97 cm. » Silhouette tirée de `06-profil.png` (après marges), entière (sol y = 1127, coussin y = 438). |
| 6 | `06-profil.png` | Profil strict, dossier à gauche, tressage vu par la tranche, montant arrière incliné ; coussin, ceinture, traverse latérale ; pieds du fond cachés derrière ceux de devant. Marges remises. |
| 7 | `07-gros-plan-dossier-assise.png` | **Refaite une fois.** Le 1er essai (`_travail/07-gros-plan-dossier-assise-essai1-dossier-entier.png`) montrait le dossier entier, montant droit compris ; seul le coussin touchait le bord droit. 2e essai, coupe renforcée : montant droit et bout du tressage hors champ à droite, montant gauche et marge blanche à gauche, bas coupé dans la ceinture. Tressage net, coussin à passepoil, fil du chêne. |
| 8 | `08-face.png` | Face stricte, symétrique, comme la photo 3 ; traverse avant entre les pieds avant. Marges remises. |
| 9 | `09-dos.png` | Dos strict : dos du tressage, même motif en quatre triangles, comme `galerie/11.jpg` ; haut des montants, dos du coussin, ceinture arrière, traverse arrière. Marges remises. |
| 10 | `10-gros-plan-dos.png` | Gros plan de trois-quarts arrière, coupé à gauche (montant gauche hors champ) et en bas sous la ceinture ; montant droit entier, corde enroulée autour, marge blanche à droite ; coussin vu au-delà. |
| 11 | `11-trois-quarts-avant.png` | Trois-quarts avant, miroir de la photo 1 (avant vers la gauche, côté droit visible), dans le sens opposé au tabouret gauche de l'image 2. Marges remises. |
| 12 | `12-situation.png` | **Refaite une fois.** Pas de carte d'avis (voir plus bas) : 2e photo en situation, sans texte. Le 1er essai (`_travail/12-situation-essai1-prise-allemande.png`) avait une prise lisible comme allemande : du métal en haut ET en bas de l'alvéole, et une marque sur le côté. 2e essai : même cuisine, autre cadrage. Caméra depuis la gauche, un peu plongeante, un tabouret de trois-quarts au premier plan contre le bout gauche de l'îlot, le second plus loin le long de l'îlot, flou. Flanc gauche de l'îlot avec la prise française (broche en haut ; marques retouchées, voir plus haut). Étagère et vases, carafe et verre, point de Hongrie. |

**Image 12, avis :** pas de carte. La fiche Temu de ce modèle n'a aucun avis (`refs/temu-606996266883677/avis.md` : 0 avis annoncé, 0 récupéré). Il n'existe donc aucun avis qui puisse être cité. L'image 12 devient une 2e photo en situation, sans texte (brief § 3, consigne de Raji du 17-11). `_travail/carte_avis.py` est gardé pour mémoire, non utilisé.

**À signaler (texte de la fiche, non modifié) :** la fiche (`fiches-produits/tabouret-osier-tresse-bois-lin-67-cm.json`) dit « Assise|41 cm de large, 44 cm de profondeur ». Sur la galerie du fournisseur (`galerie/04.jpg`), c'est l'inverse. La flèche des 44 cm longe la face avant de l'assise, d'un pied avant à l'autre : c'est la largeur. Celle des 41 cm longe le côté droit, du montant arrière au coin avant : c'est la profondeur. Les photos de face et de profil (`galerie/07` et `10`) vont dans le même sens : l'assise est un peu plus large que profonde (environ 425 px contre 400 px, à la même échelle). La largeur n'est donc pas tracée sur l'image 3, pour ne pas contredire le texte de la page, comme le cannage. C'est le texte de la fiche (caractéristiques, et sans doute la description « 41 × 44 cm ») qui serait à corriger : 44 cm de large, 41 cm de profondeur.

Défauts connus, acceptés :
- le coussin tire un peu plus vers le beige lin sur les images 7, 10 et 12 que sur la photo du fournisseur (ivoire presque blanc) ; la fiche dit « lin beige » ;
- sur la base des cotes, le repose-pieds tombe à environ 21 cm du sol à l'échelle de la hauteur totale ; la cote affiche les 23 cm du fournisseur, tracés jusqu'au dessus de la traverse ;
- sur l'image 12, le second tabouret, au fond et flou, est tourné vers la gauche, le long de l'îlot, au lieu d'avoir le dos contre l'îlot.

## En ligne sur Shopify (2026-11-18)

Ces 12 images remplacent les 9 du v1 sur `tabouret-de-bar-osier-tresse-bois-lin-67-cm-lot-de-2` (`gid://shopify/Product/16371407257925`, ACTIVE). Le v1 contenait en image 9 une carte « avis client, chaise de bar velours marron », qui ne parlait pas de ce modèle : elle disparaît avec lui.
- Sauvegarde des 9 médias du v1 (identifiants, textes alternatifs, URL) avant l'envoi : `sauvegarde-produit/tabouret-osier-tresse-bois-lin-67-cm-v1-medias.json`, dans le dossier temporaire de la session du lot (hors vault).
- Envoi en JPEG qualité 86, nommés `tabouret-de-bar-osier-tresse-bois-lin-67-cm-lot-de-2-<NN-nom>.jpg`, par `outils/carrousel_un.py` (même dossier temporaire) : 12 nouvelles images ajoutées, toutes READY, puis retrait des 9 anciennes (aucune erreur).
- Vérification : la requête publique (`curl -s https://le-tabouret-de-bar.com/products/<handle>.json`) échoue depuis ce Mac (code 60, certificat SSL, le pare-feu Fortinet intercepte le site). Vérifié à la place par l'API Admin : 12 médias, tous READY, dans l'ordre. Le premier texte alternatif est « Deux tabourets de bar en bois clair, dossier tressé et assise en lin, devant un îlot de cuisine blanc ».
- `fiches-produits/tabouret-osier-tresse-bois-lin-67-cm.json` : `carrousel` pointe vers ce dossier, `alts` porte les 12 textes (copie de travail : `lot/25-tabouret-osier-tresse-bois-lin-67-cm/alts.json`, dans le dossier temporaire de la session, hors vault).

Les copies de ce produit (registre `fiches-produits/_copies.md`) gardent le v1 pour l'instant.

Planche : `planche-contact.jpg`.
