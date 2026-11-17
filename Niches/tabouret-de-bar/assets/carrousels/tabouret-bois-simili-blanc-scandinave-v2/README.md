---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar scandinave en bois, assise et galette de dossier en simili cuir blanc, assise fixe à 65 cm — lot de 2"
fournisseur: "Temu 601099677866368"
created: 2026-11-17
statut: en ligne (2026-11-17), génération automatique du lot
---

# Carrousel v2 — Tabouret de bar scandinave bois et simili blanc

Fait par la génération automatique lancée par Raji le 17-11, sur le kit du gris (`../tabouret-tissu-lin-gris-clair-v2/`). Seuls le bloc produit, la matière de l'image 4, le décor, les références, les cotes, le guide et l'avis changent.

**Décor :** D10 « Zellige vert d'eau », pour les images 1 et 12. D10 a un îlot : composition du gabarit, les deux tabourets devant l'îlot habillé de zellige vert d'eau, plan en travertin, façades en chêne clair derrière, sol en pierre beige. L'îlot est décrit à 90 cm de haut, pour aller avec l'assise fixe à 65 cm. Ajouts du brief : prise murale française (posée dans le zellige de l'îlot), deux objets au plus sur le plan (vase de céramique crème avec des branches d'olivier, feuilles seules, et un petit bol vide en grès), aucune nourriture.

**Références jointes au moteur** (toutes viennent de `refs/temu-601099677866368/`) :

| Fichier | Source | Rôle |
|---|---|---|
| `refs/1-produit-fournisseur.jpg` | `galerie/05.jpg`, recadrée sur le tabouret de gauche | forme : vue nette de trois-quarts, blanc, sans texte |
| `refs/2-client-trois-quarts.jpeg` | avis n° 29, coloris Blanc (`avis-photos/029-2.jpeg`) | vraies couleurs (simili blanc, hêtre clair) ; forme de l'assise, des pieds et des traverses |
| `refs/3-client-profil.jpeg` | avis n° 29, coloris Blanc (`avis-photos/029-1.jpeg`) | profil : épaisseur de l'assise, pieds arrière qui montent et s'inclinent pour porter la galette, vide entre assise et dossier |
| `refs/4-client-dos.jpeg` | avis n° 29, coloris Blanc (`avis-photos/029-3.jpeg`) | dos réel : passepoil cousu autour de la galette, pieds arrière vissés par un boulon chacun ; vues de dos seulement |
| `refs/6-client-matiere.jpeg` | avis n° 46, coloris Blanc (`avis-photos/046-1.jpeg`, recadrée sur le simili) | grain du simili et passepoil, pour l'image 4 (avec la 2 pour la couleur) |

Cotes : `refs/5-cotes-fournisseur.jpg` (`detail/03.jpg`, la version en cm seuls de `galerie/04.jpg`).

**Cas particuliers du brief (§ 3) :**
- Hauteur fixe (65 cm) : le guide n'a qu'un panneau, l'îlot de 90 cm, recentré sur la planche.
- Dos : il existe une vraie vue de dos de ce modèle (avis n° 29, et le fournisseur en `galerie/09.jpg`). Les images 9 et 10 restent donc des vues de dos.
- Tabouret avec dossier : l'image 7 garde le gros plan dossier + assise.
- Avis : un vrai avis qui convient existe (n° 12). L'image 12 garde donc la carte.

**Moteur :** Codex (`_Scripts/codex_image_cli.sh`, sans fenêtre), via `_travail/generer_codex.sh` (copie du kit du rouge : garde-temps de 7 min, une relance), deux files en parallèle (`fileA`, `fileB`), puis une file pour la reprise de l'image 7 (`fileC`). Les 11 images sont sorties au premier essai, 45 à 85 s chacune ; seule l'image 7 a été refaite (voir le tableau). Pas de quota touché, ChatGPT web (secours) pas utilisé.

Les prompts sont écrits par `_travail/ecrire_prompts.py`. Les mots propres au gris dans les cadrages (« six squares », « rolled edge », colonne, levier, anneau et socle chromés) y sont remplacés par leur équivalent pour ce tabouret à quatre pieds en bois, assise et galette de dossier séparées. Le cadrage de profil strict reprend le renfort du rouge.

| # | Fichier | Contrôle (17/11) |
|---|---|---|
| 1 | `01-ilot-deux-tabourets.png` | 2 tabourets entiers devant l'îlot en zellige vert d'eau, plan en travertin, façades basses en chêne clair, vase d'olivier (feuilles seules) et bol vide sur le plan, prise française ronde à deux trous dans le zellige, près du bout gauche. Produit fidèle : galette de dossier séparée, assise épaisse, quatre pieds en hêtre clair, traverse avant plus basse. Les deux tabourets prennent environ 65 % de la largeur. Aucune fenêtre. |
| 2 | `02-fond-blanc-deux-angles.png` | Fond blanc ; à gauche de trois-quarts, à droite presque de face. |
| 3 | `03-cotes.png` | `_travail/cotes.py` : galette du dossier 21 cm, assise 42 cm de large, assise à 65 cm du sol, hauteur totale 92 cm, traverse repose-pieds à 22 cm, 38 cm entre les pieds avant au sol. Pas de profondeur (36 cm d'assise, 43 cm au sol) : illisibles de face. Pas de 38,5 cm (largeur de la galette) ni de 27,5 cm (haut du dossier au-dessus de l'assise), pour ne pas surcharger et ne pas contredire 92 - 65 = 27. |
| 4 | `04-macro-simili.png` | Simili cuir blanc, grain fin, un passepoil cousu en diagonale douce. Ni tissu, ni vernis. |
| 5 | `05-guide-hauteurs.png` | `_travail/guide_hauteurs.py`. Un panneau : îlot de 90 cm, assise de 65 cm, « 25 à 30 cm » entre les deux ; « Assise fixe à 65 cm : ce tabouret va avec un plan de 90 à 95 cm ». Silhouette tirée de `06-profil.png`, entière. Le masque du gris a été adapté : le fond enfermé entre les pieds, l'assise et la traverse est rempli depuis un point de ce cadre, et près du sol seul le bois saturé est gardé (pas l'ombre portée). |
| 6 | `06-profil.png` | Profil strict, dossier à gauche : un pied avant, un pied arrière qui monte et s'incline pour porter la galette, une traverse latérale. |
| 7 | `07-gros-plan-dossier-assise.png` | Refaite une fois : le 1er essai (`_travail/07-gros-plan-dossier-assise-essai1-rejete.png`) n'était pas coupé à droite (galette entière, à 30 px du bord). 2e essai, coupe à droite renforcée dans le prompt : galette, montant droit et assise sortent du cadre à droite, gauche dégagée. |
| 8 | `08-face.png` | Face stricte, symétrique. Le tabouret prend presque toute la hauteur, rien n'est coupé. |
| 9 | `09-dos.png` | Dos de la galette en simili blanc, passepoil, un boulon argenté par pied arrière, conforme à la photo du client (avis n° 29). |
| 10 | `10-gros-plan-dos.png` | Gros plan de dos de trois-quarts, coupé à gauche, haut des pieds en bas. |
| 11 | `11-trois-quarts-avant.png` | Trois-quarts avant, tourné vers la gauche. |
| 12 | `12-avis-client.png` | Fond `_travail/12-fond-avis.png` (décor D10, mêmes zellige, travertin, vase et bol qu'à l'image 1 ; façades hautes en chêne derrière l'îlot), carte `_travail/carte_avis.py` posée à y = 450, sur le zellige, entre les deux tabourets. Prise française ronde à deux trous dans le zellige, près du bout droit de l'îlot. |

**Avis retenu (image 12) :** avis n° 12 de `refs/temu-601099677866368/avis.json`, coloris Blanc / 2 pièces (le coloris vendu), 5 étoiles, 16 avr. 2026. Texte complet : « Très beaux tabourets conformes à la photo. Un peu complexe à monter mais tout est bien répertorié. » La carte garde la première phrase, mots inchangés : « Très beaux tabourets conformes à la photo ». Elle porte seulement les étoiles et la citation. Choisi pour « beaux » et « conformes à la photo », l'esprit de la carte crème ; le n° 9 (« très jolies chaises. confortables et faciles à monter ») était l'autre candidat.

## En ligne sur Shopify (2026-11-17)

Ces 12 images remplacent les 9 du v1 sur `tabouret-de-bar-bois-simili-blanc-scandinave-lot-de-2` (`gid://shopify/Product/16369618256197`). Le v1 contenait en image 9 une carte « avis client, chaise de bar velours marron », qui ne parlait pas de ce modèle : elle disparaît avec lui.
- Sauvegarde des 9 médias v1 avant l'envoi : `scratchpad/sauvegarde-produit/tabouret-bois-simili-blanc-scandinave-v1-medias.json` (hors vault).
- Envoi en JPEG qualité 86, par `scratchpad/outils/carrousel_un.py` : nouvelles images ajoutées, attente qu'elles soient prêtes, puis retrait des anciennes (9 retirées, aucune erreur).
- Vérifié en ligne (`/products/<handle>.json`) : 12 images, premier texte alternatif = celui de l'image 1.
- Les textes alternatifs sont dans la clé `alts` de `fiches-produits/tabouret-bois-simili-blanc-scandinave.json`, qui pointe désormais vers ce dossier.

Les 3 copies (`tabouret-bois-simili-blanc-scandinave--c-bois`, `--65-cm`, `--blanc-et-bois`) gardent le v1 pour l'instant.

Planche : `planche-contact.jpg`.
