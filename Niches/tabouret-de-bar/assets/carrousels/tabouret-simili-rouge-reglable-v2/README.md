---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar simili cuir rouge, assise baquet matelassée en losanges, réglable — lot de 2"
fournisseur: "Temu 601099625246036"
created: 2026-11-17
statut: en ligne (2026-11-17), génération automatique du lot
---

# Carrousel v2 — Tabouret simili cuir rouge réglable

Fait par la génération automatique lancée par Raji le 17-11, sur le kit du gris (`../tabouret-tissu-lin-gris-clair-v2/`). Seuls le bloc produit, la matière de l'image 4, le décor, les références, les cotes, le guide et l'avis changent.

**Décor :** D7 « Carreaux ciment », pour les images 1 et 12. D7 n'a pas d'îlot : les tabourets sont devant la table de bar en chêne massif sur pieds noirs, contre une crédence en carreaux de ciment gris et blanc. Ajouts du brief : prise murale française, deux objets au plus sur la table (une plante en pot, une carafe d'eau), aucune nourriture.

**Références jointes au moteur** (toutes viennent de `refs/temu-601099625246036/`) :

| Fichier | Source | Rôle |
|---|---|---|
| `refs/1-produit-fournisseur.jpg` | `galerie/22.jpg` | forme : vue nette de trois-quarts, rouge, sans texte |
| `refs/2-client-couleur.jpeg` | avis n° 4, coloris Rouge (`avis-photos/004-6.jpeg`) | vraie couleur, un rouge franc ; forme de la coque, levier, repose-pieds, socle |
| `refs/3-client-coutures.jpeg` | avis n° 15, coloris Rouge (`avis-photos/015-2.jpeg`, recadrée) | coutures en losanges, assise lisse, grain du simili |
| `refs/4-client-dos.jpeg` | avis n° 69, coloris Noir (`avis-photos/069-2.jpeg`) | dos réel du même modèle (lisse, sans losanges) ; vues de dos seulement, le prompt garde le rouge |
| `refs/6-client-matiere.jpeg` | avis n° 15 (`avis-photos/015-2.jpeg`, recadrée sur le grain) | simili cuir, pour l'image 4 (avec la 2 pour la couleur) |

Cotes : `refs/5-cotes-fournisseur.jpg` (`galerie/04.jpg`).

Choix de couleur : la galerie du fournisseur tire vers le corail, l'avis n° 15 vers le bordeaux (soleil chaud). Le prompt prend la couleur de l'avis n° 4, un rouge franc, qui est aussi celle de la fiche (`#c4232b`, « un rouge franc »).

**Règles du 17-11 vérifiées (brief § 3) :**
- Dos : il existe une vraie vue de dos de ce modèle (avis n° 69, et n° 68 de trois-quarts arrière), en noir. Les images 9 et 10 restent donc des vues de dos.
- Avis : un vrai avis qui convient existe (n° 32). L'image 12 garde donc la carte.

**Moteur :**
- ChatGPT web, Chrome invisible du robot (port 9444), `_travail/gpt_image_web.mjs`, deux files (`fileA`, `fileB`) : images 1, 2, 3 (base), 4 et 7, toutes au premier essai.
- Vers 11 h 33, ChatGPT web a cessé de charger son champ de saisie pour les trois agents du lot (« Impossible de charger l'historique », champ `pending-home-input` jamais remplacé), puis la connexion CDP elle-même a expiré. Ce n'était pas le quota (pas de code 3). Images 8, 9, 10, 11 et 12 : 2 échecs chacune côté web.
- Relais par Codex (`_Scripts/codex_image_cli.sh`, sans fenêtre), via `_travail/generer_codex.sh` (garde-temps de 7 min, une relance), deux files (`fileC`, `fileD`) : images 6 (2e essai), 8, 9, 10, 11 et 12 (fond), toutes au premier essai, 1 min chacune. Pas de quota touché.
- `_travail/gpt_image_web.mjs` referme désormais son onglet sur toute erreur et note son identifiant d'onglet. Les essais web ratés avant cette correction ont laissé des onglets `chatgpt.com/` ouverts dans le Chrome 9444 (voir le rapport de l'agent).

Les prompts sont écrits par `_travail/ecrire_prompts.py`. Les mots propres au gris dans les cadrages (« six squares », « linen-look weave ») y sont remplacés par leur équivalent pour cette coque baquet à losanges.

| # | Fichier | Contrôle (17/11) |
|---|---|---|
| 1 | `01-table-haute-deux-tabourets.png` | 2 tabourets entiers devant la table de bar en chêne sur pieds noirs, crédence et sol en carreaux de ciment gris et blanc, grande plante en pot de terre cuite, plante et carafe d'eau sur la table, prise française ronde sur le mur. Produit fidèle : coque baquet, losanges à l'intérieur seulement, assise lisse, levier, repose-pieds et socle bombé chromés. Les deux tabourets prennent environ 70 % de la largeur. |
| 2 | `02-fond-blanc-deux-angles.png` | Fond blanc ; à gauche de trois-quarts, à droite presque de face. |
| 3 | `03-cotes.png` | `_travail/cotes.py` : largeur 49 cm, dossier de 26,5 cm au-dessus de l'assise, assise de 63 à 83 cm du sol, hauteur totale de 86 à 106 cm, socle de 38,5 cm. Pas de profondeur d'assise (34,5 cm), d'épaisseur (4,5 cm) ni de repose-pieds (29 cm) : illisibles de face. |
| 4 | `04-macro-simili.png` | Simili cuir rouge franc, grain fin, une couture du losange en diagonale. Ni velours, ni tissu, ni vernis. |
| 5 | `05-guide-hauteurs.png` | `_travail/guide_hauteurs.py`. Îlot de 90 cm, assise de 63 à 65 cm ; table haute de 105 cm, assise de 75 à 80 cm ; « Ce tabouret se règle de 63 à 83 cm : il convient aux deux ». Silhouette tirée de `06-profil.png`, colonne raccourcie en deux tronçons (565-795, puis 835-1040) pour garder le levier et le repose-pieds. |
| 6 | `06-profil.png` | Refaite une fois : le 1er essai (web, `_travail/06-profil-essai1-rejete.png`) était de trois-quarts, on voyait l'intérieur du baquet. 2e essai (Codex, prompt de profil strict renforcé) : profil strict, dossier à gauche, aucun losange visible. |
| 7 | `07-gros-plan-dossier-assise.png` | Gros plan de la coque à losanges et de l'assise, coupé à droite. |
| 8 | `08-face.png` | Face stricte. |
| 9 | `09-dos.png` | Dos lisse de la coque, sans losanges, conforme à la photo du client (avis n° 69). |
| 10 | `10-gros-plan-dos.png` | Gros plan de dos, coupé à gauche, haut de la colonne en bas. |
| 11 | `11-trois-quarts-avant.png` | Trois-quarts avant. |
| 12 | `12-avis-client.png` | Fond `_travail/12-fond-avis.png` (décor D7, Codex), carte `_travail/carte_avis.py` posée plus bas que le gris (y = 425) pour ne pas couvrir la carafe. La crédence et le sol n'ont pas exactement le même motif qu'à l'image 1 (même famille de carreaux ciment gris et blanc). |

**Avis retenu (image 12) :** avis n° 32 de `refs/temu-601099625246036/avis.json`, coloris Rouge vif / 2 pièces (le lot que vend la fiche, 78,66 €), 5 étoiles, 21 mai 2026. Texte complet : « Simples et rapides à monter, ces deux sièges sont très élégants, stables et confortables. Pas besoin d'outils, tout est fourni. Super pratiques pour mon mange debout dans ma cuisine. » La carte garde la première phrase, mots inchangés : « Simples et rapides à monter, ces deux sièges sont très élégants, stables et confortables ». Elle porte seulement les étoiles et la citation. La carte prend la largeur de sa plus longue ligne (439 px au lieu de 390).

## En ligne sur Shopify (2026-11-17)

Ces 12 images remplacent les 9 du v1 sur `tabouret-de-bar-simili-rouge-reglable-lot-de-2` (`gid://shopify/Product/16370181570885`). Le v1 contenait en image 9 une carte « avis client, chaise de bar velours marron », qui ne parlait pas de ce modèle : elle disparaît avec lui.
- Sauvegarde des 9 médias v1 avant l'envoi : `scratchpad/sauvegarde-produit/tabouret-simili-rouge-reglable-v1-medias.json` (hors vault).
- Envoi en JPEG qualité 86, par `scratchpad/outils/carrousel_un.py` : nouvelles images ajoutées, attente qu'elles soient prêtes, puis retrait des anciennes (9 retirées, aucune erreur).
- Vérifié en ligne (`/products/<handle>.json`) : 12 images, premier texte alternatif = celui de l'image 1.
- Les textes alternatifs sont dans la clé `alts` de `fiches-produits/tabouret-simili-rouge-reglable.json`, qui pointe désormais vers ce dossier.

Les 3 copies (`tabouret-simili-rouge-reglable--c-confortable`, `--c-reglable`, `--cuir`) gardent le v1 pour l'instant.

Planche : `planche-contact.jpg`.
