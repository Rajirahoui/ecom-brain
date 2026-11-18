---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar rétro, dossier en cannage de rotin dans un cadre teinte noyer, assise rembourrée beige, piètement en contreplaqué cintré teinte noyer, cadre repose-pieds noir, assise fixe à 66 cm — lot de 2"
fournisseur: "Temu 605638771992879"
created: 2026-11-18
statut: en ligne (2026-11-18), génération automatique du lot
---

# Carrousel v2 — Tabouret de bar cannage et bois teinte noyer, 66 cm

Génération automatique lancée par Raji le 17-11, sur le kit du gris (`../tabouret-tissu-lin-gris-clair-v2/`) et le script Codex du rouge (`../tabouret-simili-rouge-reglable-v2/_travail/generer_codex.sh`), repris par le scandinave coque blanche (`../tabouret-scandinave-coque-blanche-69-cm-v2/`). Ce qui change : le bloc produit, la matière de l'image 4, le décor, les références, les cotes, le guide et l'avis.

**Déroulé :** le 18-11, préparation de 1 h 05 à 1 h 15 (références, prompts, scripts), génération de 1 h 16 à 1 h 30, mise en ligne à 1 h 35.

**Décor :** D25 « Damier beige », pour les images 1 et 12. Texte de la bibliothèque repris tel quel, puis détaillé : un long comptoir en enduit blanc cassé à la chaux, plan assorti au bord arrondi, meubles bas blanc cassé sans électroménager, deux étagères en bois foncé (presque expresso) avec quelques céramiques crème, sable et gris pâle, sol en grands carreaux mats en damier crème et beige, lumière chaude venue de la gauche, hors champ. Ajouts du brief : prise murale française (décrite en détail, sur la façade du comptoir, près de son bout gauche), deux objets au plus sur le plan (un pichet crème avec quelques branches d'eucalyptus séché, un bol vide en bois foncé), aucune nourriture. D25 a un comptoir : la composition du gabarit ne change pas. Le comptoir est décrit à 93 cm de haut, pour l'assise fixe à 66 cm (27 cm d'écart, au milieu du plan conseillé de la fiche, 90 à 96 cm) ; le haut du dossier (96 cm) arrive au niveau du plan.

**Références jointes au moteur** (toutes viennent de `refs/temu-605638771992879/`) :

| Fichier | Source | Rôle |
|---|---|---|
| `refs/1-produit-fournisseur.jpg` | `galerie/01.jpg`, haut coupé (y ≥ 160) pour retirer le plan de l'îlot et ce qu'il porte (viennoiseries, verre, magazine) | forme : deux tabourets de trois-quarts, sans texte |
| `refs/2-client-trois-quarts.jpeg` | avis n° 1, coloris Beige (`avis-photos/001-1.jpeg`), recadrée sur le tabouret (sans le cadre au mur) | seule photo de cliente : vraies couleurs (noyer plus sombre que la galerie), cannage, assise beige, cadre repose-pieds |
| `refs/3-fournisseur-dossier.jpg` | `detail/04.jpg`, gros plan du dossier, sans le bandeau « Rattan Backrest » ; l'échantillon de cannage à plat au-dessus de l'arc est passé en blanc | cadre en noyer, jonc clair autour du cannage, deux tiges noires vues à travers |
| `refs/4-fournisseur-dos.jpg` | `galerie/06.jpg` (= `detail/05.jpg`), tabouret de droite recadré seul et agrandi ×2 | seul vrai dos : dos du dossier en placage noyer avec une ouverture centrale sur le cannage, tiges noires en U renversé ; vues de dos seulement. Son bois paraît plus clair (lumière) : le prompt garde la couleur des photos 1 à 3 |
| `refs/6-fournisseur-matiere.jpg` | `detail/04.jpg`, sans le bandeau de titre (y ≥ 250) | cannage à plat et dans son cadre, pour l'image 4 (avec la 2 pour les tons réels) |

Cotes : `refs/5-cotes-fournisseur.jpg` (`galerie/04.jpg`).

Photos écartées : `galerie/02.jpg` et `detail/01.jpg` (texte incrusté « Product Details »), `galerie/03.jpg` et `detail/02.jpg` (même scène que `galerie/01.jpg`), `galerie/05.jpg` (bandeau de titre), `galerie/07.jpg` et `detail/06.jpg` (bonne vue, mais redondante avec la 1), `galerie/06.jpg` en entier (bouteilles d'alcool, verre de vin et nourriture sur le plan : seul le tabouret de droite est gardé, pour le dos). Ni les images du v1, ni les photos de Maison Pavane.

**Cas particuliers du brief (§ 3) :**
- **Une seule photo de cliente** (avis n° 1) : elle sert pour les couleurs ; les détails viennent du fournisseur (`detail/04.jpg`), comme le prévoit le cas « pas de photo client ».
- **Hauteur fixe (66 cm)** : le guide n'a qu'un panneau, recentré. 66 + 25 à 30 cm = un plan de 91 à 96 cm. Panneau « Îlot de cuisine, plan de 90 à 96 cm », le plan conseillé de la fiche (« Plan conseillé|90 à 96 cm », puce « Assise à 66 cm, pour un plan de 90 à 96 cm »), pour que la page ne dise pas deux choses, comme le scandinave et le simili marron ; comptoir dessiné à 93 cm (27 cm d'écart). Phrase du bas : « Assise fixe à 66 cm : pour un plan de 90 à 96 cm. » Pas de table haute de 105 cm (39 cm d'écart).
- **Dos** : aucune photo de cliente de dos, mais le fournisseur en a une vraie (`galerie/06.jpg`, tabouret de droite, de trois-quarts arrière). Les images 9 et 10 restent des vues de dos, comme le simili marron.
- **Avec dossier, lot de 2** : l'image 7 garde le gros plan dossier + assise, l'image 1 montre deux tabourets.
- **Avis** : un vrai avis qui convient existe sur cette fiche (n° 1). L'image 12 garde la carte.

**Produit (bloc PRODUIT des prompts) :** dossier horizontal en rectangle aux grands angles arrondis (39 × 21 cm environ), légèrement galbé, cadre teinte noyer de 3 cm, jonc de cannage clair sur le bord intérieur, cannage de rotin naturel à jours octogonaux, couleur paille miel ; deux fines tiges rondes noires mates, à 14 cm l'une de l'autre, qui sortent sous l'arrière de l'assise et montent derrière le dossier (vide d'environ 10 cm entre assise et dossier) ; coussin d'environ 4 cm en simili beige clair, uni, posé sur une planche d'assise en contreplaqué teinte noyer dont la tranche se voit ; quatre pieds plats en contreplaqué cintré : de chaque côté, pied avant et pied arrière forment une seule pièce en U renversé aux épaules arrondies ; pieds écartés vers le sol ; cadre repose-pieds carré en tiges rondes noires à 22 cm du sol ; patins noirs. Ni accoudoirs, ni pivot, ni vérin, ni chrome. Dos (photo 4) : placage noyer à fil horizontal avec une ouverture centrale arrondie sur le dos du cannage ; les deux tiges montent en se rapprochant et se rejoignent en un coude juste sous le haut du dossier.

**Moteur :** Codex (`_Scripts/codex_image_cli.sh`, sans fenêtre), via `_travail/generer_codex.sh` (garde-temps de 7 min, une relance, code 3 = quota). Deux files en parallèle (`fileA`, `fileB`), puis une file pour la reprise du fond 12 (`fileC`). Les 12 générations sont passées au premier appel, en 65 à 105 s chacune. Aucun quota touché ; ChatGPT web (`generer_web.sh`, secours) n'a pas servi.

Les prompts sont écrits par `_travail/ecrire_prompts.py` (structure exacte du gris). Repris des autres modèles du lot : le profil strict renforcé, la coupe à droite renforcée de l'image 7, le placement des tabourets de l'image 12 et la prise française détaillée. Après le 1er fond de l'image 12, deux lignes de composition propres à ce fond ont été ajoutées : la prise décrite pièce par pièce (broche de terre à 12 h, rien entre les trous ni à 6 h) et le coussin « fin, environ 4 cm ».

**Marges blanches :** Codex a cadré les images 6, 8, 9 et 11 trop serré (92 à 96 % de la hauteur, pour 75 % demandés). Leur fond est un blanc uni à 254. `_travail/marges.py` pousse les blancs de 240 et plus à 255, réduit l'image (0,81 à 0,85) et la recolle sur une toile blanche, tabouret recentré à 78 % de la hauteur. Les originaux sont dans `_travail/*-brut.png`.

Commandes PIL, pour refaire une image à la main (depuis ce dossier, `python3` et pas `python3 -I`, polices dans `scratchpad/fonts`) :
- marges : `python3 _travail/marges.py 06-profil` (lit toujours `_travail/06-profil-brut.png` s'il existe) ;
- cotes : `python3 _travail/cotes.py _travail/03-cotes-base.png 03-cotes.png` (`--mesure` pour relever des coordonnées) ;
- guide : `python3 _travail/guide_hauteurs.py <polices> 06-profil.png 05-guide-hauteurs.png 1114 418 "620,700;620,1000"` (bas des patins, dessus du coussin, deux points du fond enfermé entre les pieds ; `MASQUE=1` garde le masque pour contrôle) ;
- carte : `python3 _travail/carte_avis.py <polices> _travail/12-fond-avis.png 12-avis-client.png 440`.

| # | Fichier | Contrôle (18/11) |
|---|---|---|
| 1 | `01-ilot-deux-tabourets.png` | 2 tabourets entiers devant le comptoir en enduit blanc cassé, deux étagères en bois foncé avec bols, pichet et assiettes crème, sol en damier crème et beige. Sur le plan : pichet crème à branches d'eucalyptus à gauche, bol en bois foncé vide à droite. Prise française nette (deux trous côte à côte, broche de terre en haut, vis centrale) sur la façade du comptoir, à gauche, vérifiée au zoom. Aucune fenêtre (lumière en taches sur le mur, source hors champ), aucune personne. Produit fidèle : dossier en cannage dans son cadre noyer, deux tiges noires, coussin beige fin sur sa planche, pieds en U renversé, cadre repose-pieds carré. Les deux tabourets prennent environ 66 % de la largeur. |
| 2 | `02-fond-blanc-deux-angles.png` | Fond blanc ; à gauche de trois-quarts, à droite presque de face ; 75 % de la hauteur, 85 % de la largeur, marges tout autour. |
| 3 | `03-cotes.png` | `_travail/cotes.py` sur `_travail/03-cotes-base.png` : 39 cm au-dessus du dossier (sa plus grande largeur), 41,5 cm sur l'assise, 22 cm (repose-pieds), 66 cm (assise) et 96 cm (total) à droite, sol sous le patin avant droit. Pas de profondeur d'assise (38 cm) ni au sol (46 cm), illisibles de face ; pas de 32 cm de dossier (point bas illisible de face) ; pas de largeur au sol 48 cm (voir plus bas). |
| 4 | `04-macro-cannage.png` | Cannage de rotin naturel à jours octogonaux, brins striés couleur paille ; le jonc clair et le bord du cadre en noyer traversent en diagonale, du bas à gauche vers le bord droit, au tiers inférieur ; bois teinte noyer à fil fin dessous. |
| 5 | `05-guide-hauteurs.png` | `_travail/guide_hauteurs.py`. Un panneau recentré : « Îlot de cuisine, plan de 90 à 96 cm », assise 66 cm, 25 à 30 cm d'écart, comptoir à 93 cm ; « Assise fixe à 66 cm : pour un plan de 90 à 96 cm. » Silhouette tirée de `06-profil.png` (sol y = 1114, coussin y = 418), entière. Masque : près du sol, bois saturé et patins noirs gardés, ombre grise retirée ; puis ouverture (15 px) dans la bande du sol pour effacer les pointes laissées par les patins des pieds du fond. |
| 6 | `06-profil.png` | Profil strict, dossier à gauche, vu par la tranche (sans voir le cannage) ; un seul côté du piètement en U renversé, cadre repose-pieds vu comme une barre ; tiges noires vues de côté. Marges remises. |
| 7 | `07-gros-plan-dossier-assise.png` | Gros plan du dossier en cannage, des deux tiges et du coussin, coupé à droite et en bas (haut des pieds), gauche dégagée. |
| 8 | `08-face.png` | Face stricte, symétrique. Marges remises. |
| 9 | `09-dos.png` | Dos : placage noyer avec ouverture centrale sur le cannage, tiges noires en U renversé, comme la photo du fournisseur (`galerie/06.jpg`) ; pieds et cadre repose-pieds. Marges remises. |
| 10 | `10-gros-plan-dos.png` | Gros plan de trois-quarts arrière, coupé à gauche et en bas, droite dégagée ; le coude des tiges sous le haut du dossier, leur retour sous l'assise. |
| 11 | `11-trois-quarts-avant.png` | Trois-quarts avant, dans le sens opposé au tabouret gauche de l'image 2. Marges remises. |
| 12 | `12-avis-client.png` | **Fond refait une fois.** L'essai 1 (`_travail/12-fond-avis-essai1-prise-ambigue.png`) avait une prise ronde sans broche de terre nette, avec une marque en haut et une en bas (lisible comme les griffes d'une prise allemande), et des coussins épais. L'essai 2 (`_travail/12-fond-avis.png`, lignes de composition ajoutées) : prise française nette (broche de terre en haut), coussins fins, tabourets au bord gauche et au bord droit, façade du comptoir vide au centre. Carte `_travail/carte_avis.py` posée à y = 440, entre les deux dossiers (552 × 182 px), sans toucher aucun tabouret. |

**Avis retenu (image 12) :** avis n° 1 de `refs/temu-605638771992879/avis.json`, coloris 【Beige】 (le seul coloris vendu), 5 étoiles, 3 nov. 2026, avec une photo (celle de `refs/2-client-trois-quarts.jpeg`). Texte entier, mots inchangés, sans coupe : « Super qualité, je recommande ». Il parle du produit (la qualité) et ne dit rien du prix, de la livraison ni du vendeur. La carte porte seulement les étoiles et la citation. Les deux autres avis de la fiche ne conviennent pas : n° 2 « Top » ne dit rien du produit, n° 3 n'a pas de texte.

**À signaler (texte de la fiche, non modifié) :** la fiche (`fiches-produits/tabouret-cannage-rotin-bois-66-cm.json`, « Encombrement au sol|46 × 46 cm ») ne suit pas la galerie du fournisseur (`galerie/04.jpg` : 48 cm de face, 46 cm de profil). La cote de 48 cm n'est pas tracée sur l'image 3 pour ne pas contredire le texte de la page ; c'est le texte qui serait à corriger.

Défaut connu, accepté : comme sur le scandinave, le dossier est un peu plus haut par rapport aux pieds que chez le fournisseur (rapport hauteur totale / hauteur d'assise d'environ 1,55 sur la base des cotes, contre 1,45 chez le fournisseur). Le bois généré tire un peu plus vers le noyer doré de la galerie que vers le noyer sombre de la photo de la cliente. Forme, pièces et couleurs restent fidèles ; les cotes portent les valeurs du fournisseur.

## En ligne sur Shopify (2026-11-18)

Ces 12 images remplacent les 9 du v1 sur `tabouret-de-bar-cannage-rotin-bois-66-cm-lot-de-2` (`gid://shopify/Product/16371354140997`, ACTIVE). Le v1 contenait en image 9 une carte « avis client, chaise de bar velours marron », qui ne parlait pas de ce modèle : elle disparaît avec lui.
- Sauvegarde des 9 médias v1 avant l'envoi : `scratchpad/sauvegarde-produit/tabouret-cannage-rotin-bois-66-cm-v1-medias.json` (hors vault).
- Envoi en JPEG qualité 86, par `scratchpad/outils/carrousel_un.py` : 12 nouvelles images ajoutées, toutes READY, puis retrait des anciennes (9 retirées, aucune erreur).
- Vérifié en ligne (`/products/<handle>.json`, une requête) : 12 images, premier texte alternatif = celui de l'image 1.
- `fiches-produits/tabouret-cannage-rotin-bois-66-cm.json` : `carrousel` pointe vers ce dossier, `alts` porte les 12 textes (copie de travail : `scratchpad/lot/20-tabouret-cannage-rotin-bois-66-cm/alts.json`, hors vault).

Les 3 copies (`tabouret-cannage-rotin-bois-66-cm--c-osier`, `--c-rotin`, `--bois`) gardent le v1 pour l'instant.

Planche : `planche-contact.jpg`.
