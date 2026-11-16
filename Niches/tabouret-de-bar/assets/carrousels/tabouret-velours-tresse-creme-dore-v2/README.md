---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar velours crème, dossier tressé, pied doré, réglable — lot de 2"
fournisseur: "Temu 601103039285958"
created: 2026-11-16
statut: en ligne
---

# Carrousel v2 — Tabouret velours crème, dossier tressé, pied doré

Ce carrousel remplace le v1, qui a 9 images toutes dans la même cuisine. Il est fait avec Codex, sans fenêtre à l'écran (`_Scripts/codex_image_cli.sh`).

**Décor :** D2 « tasseaux noyer et travertin », pris dans `Niches/tabouret-de-bar/Décors — bibliothèque (d'après Maison Pavane).md`.

**Image 1 :** demande de Raji du 2026-11-16. Elle reprend la mise en place des premières photos des fiches de Maison Pavane : 2 tabourets côte à côte devant l'îlot, l'appareil à hauteur d'assise, un soleil rasant. Elle n'est pas sur fond blanc : c'est une exception à la règle du vault, pour ce carrousel. Aucune photo de Maison Pavane n'a été jointe au moteur.

**Références jointes au moteur :** `refs/1-produit-fournisseur.jpg` (la forme), `refs/2-client-couleur-reelle.jpeg` et `refs/4-client-dossier-vu-dessus.jpeg` (la vraie couleur et le tressage).

| # | Fichier | Prompt | Contrôle |
|---|---|---|---|
| 1 | `01-ilot-deux-tabourets.png` | `prompts/01-ilot-deux-tabourets.txt` | 16/11 : ouverte en grand et comparée à la photo du fournisseur. Bon : tressage, boules dorées, jonc doré de l'assise, manette, repose-pieds rond, pied trompette. Couleur beige blanc cassé. Aucun extérieur, aucun texte, aucune personne. Le motif vertical sur le pied est le reflet de la colonne. **À valider par Raji.** |
| 2 | `02-fond-blanc-deux-angles.png` | `prompts/02-fond-blanc-deux-angles.txt` | 16/11 : fond blanc pur ; tabouret de gauche en trois-quarts (environ 25°), celui de droite presque de face, d'après l'exemple de Raji. Produit fidèle. |
| 3 | `03-cotes.png` | base `prompts/03-cotes-base.txt`, cotes tracées par `_travail/cotes.py` | 16/11 : les cotes sont tracées en Avenir Next, pas gravées par le moteur. Valeurs du fournisseur (`refs/5-cotes-fournisseur.jpg`) : 51 cm au dossier, assise 40 cm, assise de 55 à 77 cm, 98 cm au plus haut, repose-pieds à 40,5 cm. Ni socle ni épaisseur d'assise : le fournisseur ne les donne pas. |
| 4 | `04-macro-velours.png` | `prompts/04-macro-velours.txt` | 16/11 : velours beige blanc cassé, pli en diagonale, d'après l'exemple de Raji. Ni cuir, ni bouclette. |
| 5 | `05-guide-hauteurs.png` | tracé par `_travail/guide_hauteurs.py` (polices Gloock et DM Sans, sous licence OFL) | 16/11 : guide « quelle hauteur d'assise », d'après l'exemple de Raji. Couleurs de Maison Pavane à la demande de Raji (fond `#FBF9F7`, brun `#554433`), logo de la boutique en bas (LE / Tabouret / DE BAR, comme l'en-tête du thème). La silhouette est celle de notre tabouret, découpée dans `06-profil.png`. Les plages viennent de la règle des 25 à 30 cm et de la course réelle du vérin, de 55 à 77 cm : îlot de 90 cm, assise de 60 à 65 cm ; table haute de 105 cm, assise de 75 à 77 cm. Pas de 80 cm, puisque le tabouret ne monte pas jusque-là. |
| 6 | `06-profil.png` | `prompts/06-profil.txt` | 16/11 : profil strict sur fond blanc, d'après l'exemple de Raji. Produit fidèle. Placée après le guide, à la demande de Raji. |
| 7 | `07-gros-plan-dossier-assise.png` | `prompts/07-gros-plan-dossier-assise.txt` | 16/11 : gros plan du dossier et de l'assise, coupé à droite, d'après l'exemple de Raji. Tressage, boule dorée, jonc de l'assise : fidèles. |
| 8 | `08-face.png` | `prompts/08-face.txt` | 16/11 : face stricte, centrée, d'après l'exemple de Raji. Fidèle. |
| 10 | `10-gros-plan-dos.png` | `prompts/10-gros-plan-dos.txt` (+ `refs/6-client-dos-structure.jpeg`) | 16/11 : gros plan de dos en trois-quarts, coupé à gauche. Tiges dorées du dos conformes à la photo du client vue de dos. |
| 9 | `09-dos.png` | `prompts/09-dos.txt` (+ `refs/6-client-dos-structure.jpeg`) | 16/11 : dos strict ; tige centrale et montants à boule conformes à la photo du client. Boules proches du bord haut. |
| 11 | `11-trois-quarts-avant.png` | `prompts/11-trois-quarts-avant.txt` | 16/11 : trois-quarts avant, fidèle. |
| 12 | `12-avis-client.png` | fond `prompts/12-fond-avis.txt`, carte `_travail/carte_avis.py` | 16/11 : demande de Raji, la 12 porte l'avis client, comme dans les autres carrousels. C'est un vrai avis de ce modèle (Temu 601103039285958, avis n° 2, `ja***ed`, 25 janv. 2026, coloris Beige, 5 étoiles), recopié mot pour mot et coupé avec […], nom masqué d'origine, sans photo de profil. Nom, date et ligne de modèle retirés à la demande de Raji : la carte porte seulement les étoiles et la citation. La cuisine est le décor D2 de l'image 1. L'ancien trois-quarts arrière est dans `archive/`. **Bloquant de lancement :** écrire la provenance des avis sur la fiche (voir `Build — reste manuel.md`, point 6). |

## En ligne sur Shopify (2026-11-17)

Sur demande de Raji (« fais-en un dans Shopify pour voir »), ces 12 images remplacent les 9 du v1 sur le produit `tabouret-de-bar-velours-creme-tresse-dore-lot-de-2` (`gid://shopify/Product/16369041375557`, ACTIVE). Elles ont été envoyées en JPEG qualité 86, sous le nom `<handle>-NN-<rôle>.jpg`. Les textes alternatifs sont dans la clé `alts` de `fiches-produits/tabouret-velours-tresse-creme-dore.json`, qui pointe désormais vers ce dossier.

L'ancienne image 9 du v1 portait l'avis d'un tabouret en velours marron : elle n'est plus en ligne sur cette fiche. Elle reste sur les 3 copies de ce produit, qui ont encore le carrousel v1 :
- `chaise-de-bar-velours-creme-dossier-tresse-dore`
- `tabouret-de-bar-blanc-casse-en-velours-tresse`
- `tabouret-de-bar-esprit-design-italien-velours-creme`

Sur ordinateur, la galerie en mosaïque montre une grande photo puis des paires. Avec 12 images, la carte d'avis se retrouve seule sur sa dernière ligne.
