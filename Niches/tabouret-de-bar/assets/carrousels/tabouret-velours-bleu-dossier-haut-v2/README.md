---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar velours bleu à dossier haut réglable — lot de 2"
fournisseur: "Temu 601099676112099"
created: 2026-11-17
statut: en ligne, lot automatique du 17-11 (modèle n° 1)
---

# Carrousel v2 — Tabouret velours bleu à dossier haut

Premier modèle du lot automatique lancé le 17-11 après le test du gris clair (`../tabouret-tissu-lin-gris-clair-v2/`). Fait avec le kit du gris : seuls le bloc produit, la matière de l'image 4, le décor, les références et les coordonnées mesurées changent.

**Décor :** D5 « Noyer et plan blanc », pour les images 1 et 12. Cuisine familiale : façades basses en placage noyer à poignées laiton, plan blanc, péninsule en noyer à plan blanc (environ 90 cm), grand carrelage gris clair, réfrigérateur blanc sans logo en bord de cadre. Sur la péninsule, deux objets seulement : un vase blanc avec de l'eucalyptus et une carafe d'eau. Prise française sur le mur du fond. D5 a une péninsule : les tabourets sont devant elle, comme devant un îlot.

**Références jointes au moteur** (toutes viennent de `refs/temu-601099676112099/`) :

| Fichier | Source | Rôle |
|---|---|---|
| `refs/1-produit-fournisseur.jpg` | `galerie/03.jpg` | forme : la paire bleue de trois-quarts, fond blanc, sans texte |
| `refs/2-client-profil.jpeg` | `avis-photos/011-1.jpeg`, avis n° 11, coloris Bleu | coque vue de côté et d'en haut, ailes, boucle du repose-pieds, socle |
| `refs/3-client-coutures.jpeg` | `avis-photos/006-1.jpeg`, avis n° 6, coloris Bleu | vraie couleur, triangles cousus du dossier et de l'assise (la coque est posée sur une autre chaise : le prompt dit d'ignorer ses pieds en bois) |
| `refs/4-client-dos.jpeg` | `avis-photos/003-4.jpeg`, avis n° 3, coloris Bleu | dos réel : couture courbe en haut, couture verticale au milieu ; vues de dos seulement |
| `refs/6-client-matiere.jpeg` | recadrage de `avis-photos/006-1.jpeg` (assise) | velours, pour l'image 4 |

Cotes : `refs/5-cotes-fournisseur.jpg` (`galerie/04.jpg`).

Le modèle a de vraies photos de clientes du coloris bleu, dont une de dos : aucun cas particulier du brief ne s'applique (dos réel gardé, avis réel en image 12). Tabouret réglable de 64 à 85 cm : deux panneaux au guide.

**Moteur :** ChatGPT web, dans le Chrome invisible du robot (port 9444), outil `_travail/gpt_image_web.mjs`, deux files au plus. Pas de quota touché. Le Chrome partagé a saturé vers 11 h 30 (trois agents, onglets restés ouverts) : composeur introuvable, connexions CDP qui expirent. Les images 07, 08, 09, 10 et 11 ont échoué une ou deux fois pour cette raison, puis sont passées à la relance.

Changements apportés à la copie de `gpt_image_web.mjs` pendant le lot :
- l'onglet se referme aussi sur une erreur imprévue ou un signal (avant, un échec laissait l'onglet ouvert) ;
- 120 s pour le composeur et pour la connexion CDP.

Prompts écrits par `_travail/ecrire_prompts.py`.

| # | Fichier | Contrôle (17/11) |
|---|---|---|
| 1 | `01-ilot-deux-tabourets.png` | 2 tabourets entiers devant la péninsule en noyer, environ 70 % de la largeur. Façades noyer et poignées laiton au fond, frigo blanc sans logo à droite, prise française (ronde, à broche) au mur. Produit fidèle : coque papillon, triangles cousus, levier, boucle du repose-pieds et socle noirs. **2e essai** : le 1er remplissait 85 % de la largeur et cachait la péninsule ; prompt corrigé (60 %, caméra reculée). |
| 2 | `02-fond-blanc-deux-angles.png` | Fond blanc ; à gauche de trois-quarts, à droite presque de face. |
| 3 | `03-cotes.png` | `_travail/cotes.py` : dossier de 37 cm au-dessus de l'assise, assise de 50 cm d'une aile à l'autre (ligne avec liseré blanc, sinon illisible sur le velours foncé), de 64 à 85 cm du sol, hauteur totale de 97 à 118 cm, socle de 41 cm. Non tracées : profondeur d'assise (40 cm) et repose-pieds (29 cm), illisibles de face ; le « 56 cm » du fournisseur, pris en biais sur sa vue de trois-quarts, est ambigu. |
| 4 | `04-macro-velours.png` | Velours bleu roi profond, poil court, couture en diagonale entre deux triangles rembourrés. |
| 5 | `05-guide-hauteurs.png` | `_travail/guide_hauteurs.py`. Îlot de 90 cm, assise de 64 à 65 cm ; table haute de 105 cm, assise de 75 à 80 cm ; « Ce tabouret se règle de 64 à 85 cm : il convient aux deux. ». Silhouette tirée de `06-profil.png` ; colonne raccourcie en deux tronçons (655-800, puis 905-1030) pour garder le repose-pieds ; intérieur de la boucle du repose-pieds vidé au remplissage, sinon elle sortait pleine. |
| 6 | `06-profil.png` | Profil, dossier à gauche, boucle du repose-pieds vers l'avant. |
| 7 | `07-gros-plan-dossier-assise.png` | Gros plan du dossier et de l'assise, coupé à droite. Le haut du dossier est plus près du bord que les 12 % demandés. |
| 8 | `08-face.png` | Face stricte, levier à gauche de l'image. |
| 9 | `09-dos.png` | Dos uni : couture courbe en haut, couture verticale au milieu, comme la photo de la cliente. |
| 10 | `10-gros-plan-dos.png` | Gros plan de dos, coupé à gauche, aile droite et levier visibles. Le haut du dossier touche presque le bord. |
| 11 | `11-trois-quarts-avant.png` | Trois-quarts avant. |
| 12 | `12-avis-client.png` | Fond `_travail/12-fond-avis.png` (décor D5), carte `_travail/carte_avis.py`. **2e essai du fond** : au 1er, les assises des deux tabourets entraient dans le centre et passaient sous la carte ; prompt corrigé (chaque tabouret dans les 30 % de son bord). |

## Avis retenu (image 12)

Avis n° 6 de `refs/temu-601099676112099/avis.json`, coloris Bleu / 2 pièces, 5 étoiles. Citation entière, mots et ponctuation inchangés : « Super douce! Super confortable! super belle! Je recommande à 100% ». La carte porte seulement les étoiles et la citation, sur 5 lignes (carte de 366 px de haut au lieu de 320).

Pourquoi lui : il est en français, du même coloris, et il parle du produit (douceur du velours, confort, beauté). Il n'a pas besoin d'être coupé. Le n° 10 (« très confortables et larges […] montage hyper simple ») aurait demandé de retirer « un peu plus clair que sur la description », une réserve sur la couleur : on ne l'a pas pris.

## En ligne sur Shopify (2026-11-17)

Ces 12 images remplacent les 9 du v1 sur `tabouret-de-bar-velours-bleu-reglable-lot-de-2` (`gid://shopify/Product/16368007741765`, ACTIVE). Le v1 contenait en image 9 une carte « avis client, tabouret de bar velours marron », qui ne parlait pas de ce modèle : elle disparaît avec lui.
- Envoi en JPEG qualité 86.
- Ordre de l'opération : nouvelles images ajoutées, attente qu'elles soient prêtes, puis retrait des anciennes.
- Vérifié sur `/products/tabouret-de-bar-velours-bleu-reglable-lot-de-2.json` : 12 images, premier texte alternatif « Deux tabourets de bar en velours bleu devant une péninsule de cuisine en noyer ».
- Les textes alternatifs sont dans la clé `alts` de `fiches-produits/tabouret-velours-bleu-dossier-haut.json`, qui pointe désormais vers ce dossier.

Les 3 copies (`tabouret-velours-bleu-dossier-haut--c-confortable`, `--avec-dossier`, `--bleu`) gardent le v1 pour l'instant.

Planche : `planche-contact.jpg`.
