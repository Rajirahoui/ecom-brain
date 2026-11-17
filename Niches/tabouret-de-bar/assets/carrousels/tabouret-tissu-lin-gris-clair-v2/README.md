---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar tissu gris clair réglable — lot de 2"
fournisseur: "Temu 601099657140716"
created: 2026-11-17
statut: en ligne, carrousel test avant la génération automatique, à valider par Raji
---

# Carrousel v2 — Tabouret tissu gris clair réglable

Cinquième carrousel sur le gabarit crème (`../tabouret-velours-tresse-creme-dore-v2/`). Raji l'a demandé le 17-11 comme essai, pour voir le rendu exact de la génération automatique avant de la lancer sur les 31 modèles restants. Il a donc été fait avec la méthode prévue pour tous, sans étape en plus.

**Décor :** D4 « Coin bar bohème », pour les images 1 et 12. C'était le décor suivant de la bibliothèque à ne pas encore avoir servi. D4 n'a pas d'îlot : les tabourets sont devant la table haute en pin.

**Références jointes au moteur** (toutes viennent de `refs/temu-601099657140716/`) :

| Fichier | Source | Rôle |
|---|---|---|
| `refs/1-produit-fournisseur.jpg` | `galerie/11.jpg` | forme : vue nette de trois-quarts |
| `refs/2-client-profil.jpeg` | avis n° 9, coloris Gris clair | forme de la coque et pièces métal vues de côté |
| `refs/3-client-coutures.jpeg` | avis n° 12, coloris Gris clair | vraie couleur, carrés cousus du dossier et de l'assise |
| `refs/4-client-dos.jpeg` | avis n° 5, coloris Gris clair | dos ; vues de dos seulement |
| `refs/6-client-matiere.jpeg` | avis n° 5 | tissu, pour l'image 4 |

Cotes : `refs/5-cotes-fournisseur.jpg` (`galerie/04.jpg`).

**Moteur :** ChatGPT web, dans le Chrome invisible du robot (port 9444) :
- outil `_travail/gpt_image_web.mjs` ;
- deux files en parallèle (`_travail/generer_web.sh`) ;
- les 11 images sont passées au premier essai, en 5 minutes.

Les prompts sont écrits par `_travail/ecrire_prompts.py`, sur la structure de ceux du vert ; seuls le bloc produit, la matière et le décor changent.

| # | Fichier | Contrôle (17/11) |
|---|---|---|
| 1 | `01-table-haute-deux-tabourets.png` | 2 tabourets devant la table haute en pin, niche arrondie avec céramiques et livres, suspension en rotin, vase de pampa, prise française sur le mur. Produit fidèle : coque d'une pièce, 6 carrés au dossier, levier, repose-pieds et socle chromés. |
| 2 | `02-fond-blanc-deux-angles.png` | Fond blanc ; à gauche de trois-quarts, à droite presque de face. |
| 3 | `03-cotes.png` | `_travail/cotes.py` : dossier de 32 cm au-dessus de l'assise, assise de 44 cm de large, de 62 à 84 cm du sol, hauteur totale de 93 à 114 cm, socle de 39 cm. Pas de profondeur d'assise (37 cm), illisible de face. |
| 4 | `04-macro-tissu.png` | Tissu effet lin gris clair, couture piquée entre deux carrés en diagonale. Ni velours, ni cuir. |
| 5 | `05-guide-hauteurs.png` | `_travail/guide_hauteurs.py`. Îlot de 90 cm, assise de 62 à 65 cm ; table haute de 105 cm, assise de 75 à 80 cm ; « Ce tabouret se règle de 62 à 84 cm : il convient aux deux ». Silhouette tirée de `06-profil.png`, colonne raccourcie en deux tronçons (645-820, puis 905-1075) pour garder le repose-pieds. |
| 6 | `06-profil.png` | Profil strict, dossier à gauche. |
| 7 | `07-gros-plan-dossier-assise.png` | Gros plan du dossier et de l'assise, coupé à droite. |
| 8 | `08-face.png` | Face stricte. |
| 9 | `09-dos.png` | Dos uni, platine noire sous l'assise. |
| 10 | `10-gros-plan-dos.png` | Gros plan de dos, coupé à gauche. |
| 11 | `11-trois-quarts-avant.png` | Trois-quarts avant. |
| 12 | `12-avis-client.png` | Fond `_travail/12-fond-avis.png` (décor D4), carte `_travail/carte_avis.py`. Vrai avis de ce modèle : n° 1, coloris Gris clair, 5 étoiles, 22 déc. 2025. Citation coupée avec […], mots inchangés : « très satisfaite de mon achat […] ils sont très beaux, le tissu est joli ». La carte porte seulement les étoiles et la citation. |

## En ligne sur Shopify (2026-11-17)

Ces 12 images remplacent les 9 du v1 sur `tabouret-de-bar-tissu-gris-clair-reglable-lot-de-2` (`gid://shopify/Product/16367957344581`, ACTIVE). Le v1 contenait en image 9 une carte « avis client, tabouret de bar velours marron », qui ne parlait pas de ce modèle : elle disparaît avec lui.
- Envoi en JPEG qualité 86.
- Ordre de l'opération : nouvelles images ajoutées, attente qu'elles soient prêtes, puis retrait des anciennes.
- Les textes alternatifs sont dans la clé `alts` de `fiches-produits/tabouret-tissu-lin-gris-clair.json`, qui pointe désormais vers ce dossier.

Les 3 copies (`chaise-de-bar-en-tissu-gris-clair-reglable`, `tabouret-de-bar-gris-clair-en-tissu-effet-lin`, `chaise-de-bar-reglable-en-tissu-gris-clair`) gardent le v1 pour l'instant.

Planche : `planche-contact.jpg`.
