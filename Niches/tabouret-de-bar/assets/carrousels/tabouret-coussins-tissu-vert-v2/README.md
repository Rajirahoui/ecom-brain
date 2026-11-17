---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar confortable avec dossier, tissu vert — lot de 2"
fournisseur: "Temu 601101558970824"
created: 2026-11-17
statut: en ligne, à valider par Raji
---

# Carrousel v2 — Tabouret tissu vert à coussins

Quatrième carrousel sur le gabarit crème (`../tabouret-velours-tresse-creme-dore-v2/`). C'est le premier qui a été fait de bout en bout dans une seule session, à la demande de Raji (« refais un carrousel pour voir comment tu t'en sors »).

**Décor :** D3 « Bois cannelé miel », pour les images 1 et 12. C'était le décor suivant de la bibliothèque à ne pas encore avoir servi.

**Références jointes au moteur** (toutes viennent de `refs/temu-601101558970824/`) :

| Fichier | Source | Rôle |
|---|---|---|
| `refs/1-produit-fournisseur.jpg` | `galerie/05.jpg` | forme : face, côté, trois-quarts arrière, dos |
| `refs/2-client-couleur-reelle.jpeg` | avis n° 2 | vraie couleur, plus mate et plus bleutée que sur les photos du fournisseur |
| `refs/3-client-coutures.jpeg` | avis n° 17 | coutures du dossier et de l'assise |
| `refs/4-client-dos-structure.jpeg` | avis n° 54 | dos et arceau en U ; vues de dos seulement |
| `refs/6-client-matiere.jpeg` | avis n° 17 | tissu, pour l'image 4 |

Cotes : `refs/5-cotes-fournisseur.jpg` (`galerie/03.jpg`). `refs/7-produit-ambiance.jpg` est gardée pour mémoire et n'a pas été jointe.

**Moteur :** la limite Codex a été atteinte le 17-11 à 00 h 56, avec un retour annoncé à 3 h 24. Les 11 images générées l'ont donc été dans ChatGPT web :
- outil `_travail/gpt_image_web.mjs`, dans le Chrome invisible du robot (port 9444), avec un nouvel onglet refermé à la fin ;
- file d'attente `_travail/generer_web.sh` ;
- tout est passé au premier essai.

Les prompts sont écrits par `_travail/ecrire_prompts.py`. Ils reprennent mot pour mot la structure de ceux du noir pivotant ; seuls le bloc produit, la matière et le décor changent.

| # | Fichier | Contrôle (17/11) |
|---|---|---|
| 1 | `01-ilot-deux-tabourets.png` | 2 tabourets devant l'îlot en chêne cannelé, plan blanc, vase de branches d'olivier, carafe, planches contre le mur. Produit fidèle : dossier en haricot avec coussin lombaire, assise double, arceau, levier, repose-pieds, socle. **Défaut connu :** la prise sur le flanc de l'îlot est de modèle américain. La consigne a été corrigée ensuite (« prise française »), et l'image 12 a bien une prise française. |
| 2 | `02-fond-blanc-deux-angles.png` | Fond blanc ; à gauche, trois-quarts avec la barre noire vue de côté ; à droite, presque de face. |
| 3 | `03-cotes.png` | `_travail/cotes.py` : dossier de 50 cm de large et 25 cm de haut, assise de 48 cm de large, de 63 à 85 cm du sol, socle de 36 cm. Ni profondeur d'assise (40 cm, illisible de face), ni hauteur totale (non donnée par le fournisseur). |
| 4 | `04-macro-tissu.png` | Tissu vert mat, tissage fin, pli en diagonale le long d'une couture passepoilée. Ni velours, ni cuir. |
| 5 | `05-guide-hauteurs.png` | `_travail/guide_hauteurs.py`. Îlot de 90 cm, assise de 63 à 65 cm ; table haute de 105 cm, assise de 75 à 80 cm ; « Ce tabouret se règle de 63 à 85 cm : il convient aux deux ». La silhouette vient de `06-profil.png`. La colonne est raccourcie dans deux tronçons, sous le levier puis sous le repose-pieds, pour ne pas couper le repose-pieds. |
| 6 | `06-profil.png` | Profil strict, barre noire courbe du dessous de l'assise au dossier. |
| 7 | `07-gros-plan-dossier-assise.png` | Gros plan du coussin lombaire et de l'assise double, coupé à droite. |
| 8 | `08-face.png` | Face stricte. |
| 9 | `09-dos.png` | Dos : arceau en U fixé au dossier, conforme à la vue « Back » du fournisseur et à la photo du client. |
| 10 | `10-gros-plan-dos.png` | Gros plan de dos, coupé à gauche. |
| 11 | `11-trois-quarts-avant.png` | Trois-quarts avant. |
| 12 | `12-avis-client.png` | Fond `_travail/12-fond-avis.png` (décor D3, prise française), carte `_travail/carte_avis.py`. Vrai avis de ce modèle : n° 3, Michel, 11 févr. 2026, coloris Vert, 5 étoiles. Citation : « très bien, montage facile, très beau rendu et très confortable ». Les mots sont inchangés ; seule l'espace manquante après la 2e virgule a été ajoutée. La carte porte seulement les étoiles et la citation. Texte en `#281C12`, la couleur actuelle de la boutique. |

## En ligne sur Shopify (2026-11-17)

Ces 12 images remplacent les 9 du v1 sur `tabouret-de-bar-vert-confortable-reglable-lot-de-2` (`gid://shopify/Product/16367957246277`, ACTIVE) :
- envoi en JPEG qualité 86 ;
- ordre de l'opération : nouvelles images ajoutées, attente qu'elles soient prêtes, puis retrait des anciennes ;
- les textes alternatifs sont dans la clé `alts` de `fiches-produits/tabouret-coussins-tissu-vert.json`, qui pointe désormais vers ce dossier.

Planche : `planche-contact.jpg`. Références : `planche-references.jpg`.
