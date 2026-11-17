---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar velours bordeaux réglable — lot de 2"
fournisseur: "Temu 601099667516774"
created: 2026-11-17
statut: en ligne (2026-11-18), lot automatique, à valider par Raji
---

# Carrousel v2 — Tabouret velours bordeaux réglable

Carrousel du lot automatique, fait sur le modèle du gris (`../tabouret-tissu-lin-gris-clair-v2/`). Préparé le 17-11 ; les deux moteurs étaient alors à court de quota. Images générées et mise en ligne le 18-11, à la reprise du quota Codex.

**Décor :** D19 « Brique et bleu nuit », pour les images 1 et 12. Le texte de la bibliothèque n'écrit pas d'îlot : il parle d'un mur de briques, de meubles bas bleu nuit et d'un plan en chêne massif. Décision : on place devant le mur un îlot fait des mêmes façades bleu nuit, avec un plan en chêne massif, et les tabourets sont devant cet îlot de 90 cm. Le texte anglais du décor est repris mot pour mot en tête du bloc DECOR. Ajouts :
- une prise française, sur la brique au-dessus du plan du fond ;
- deux objets au plus sur l'îlot : une carafe en grès et une petite plante ;
- aucune nourriture.

**Références jointes au moteur** (toutes viennent de `refs/temu-601099667516774/`) :

| Fichier | Source | Rôle |
|---|---|---|
| `refs/1-produit-fournisseur.jpg` | `galerie/01.jpg`, tabouret de gauche recadré | forme : vue nette de trois-quarts, coloris Bourgogne, sans texte |
| `refs/2-client-profil.jpeg` | avis n° 10, coloris Bourgogne (`avis-photos/010-2.jpeg`) | coque baquet vue de côté, levier, repose-pieds, socle ; couleur en lumière neutre |
| `refs/3-client-coutures.jpeg` | avis n° 2, coloris Bourgogne (`avis-photos/002-1.jpeg`) | carrés cousus du dossier et de l'assise, velours ; lumière chaude, couleur un peu plus rouge |
| `refs/4-client-dos.jpeg` | avis n° 1, coloris Bourgogne (`avis-photos/001-1.jpeg`), recadré sur le tabouret | vraie vue de dos : coque lisse, sans capiton ; vues de dos seulement. Le recadrage écarte les bouteilles et la figurine de l'étagère |
| `refs/6-client-matiere.jpeg` | avis n° 10 (`avis-photos/010-2.jpeg`), recadré sur la coque | velours et carrés, pour l'image 4 (avec la 3) |

Cotes : `refs/5-cotes-fournisseur.jpg` (`galerie/04.jpg`).

**Couleur visée.** Les photos ne s'accordent pas :
- le fournisseur montre un framboise profond ;
- l'avis n° 2, photographié au soleil, un rouge vin ;
- l'avis n° 10, en lumière neutre, un framboise rosé ;
- l'avis n° 1 parle de « rose vieilli ».

Le prompt demande donc un bordeaux framboise : un rouge vin tirant sur le framboise, plus clair là où la lumière frôle le velours. Pas de rouge vif, pas de rose pâle, pas de violet.

**Cas particuliers :** aucun. Le tabouret a un dossier et une vraie vue de dos existe (avis n° 1). Il est réglable de 59,5 à 81 cm, donc le guide garde ses deux panneaux : îlot de 90 cm et table haute de 105 cm.

**Moteur :** Codex (`_travail/generer_codex.sh`, sans fenêtre, garde-temps de 7 min, une relance).
- 17-11 à 12 h 44 : essai unique de l'image 1, refusé (« usage_limit_reached »). Arrêt sur consigne.
- 18-11 à partir de 00 h 14 : deux files (`fileA`, `fileB`), puis `fileC` et `fileD` pour les reprises des images 1 et 12. Aucun quota touché ; de 60 s à 6 min 15 par image.
- 10 images sur 11 passent au premier essai. Seule la prise murale a fait refaire l'image 1 et le fond de l'image 12.

Les prompts sont écrits par `_travail/ecrire_prompts.py`. Par rapport au gris, seuls changent :
- le bloc produit (PRODUIT, DOS, FINI), la matière de l'image 4, le décor et les références ;
- les mots propres au gris dans les cadrages (« six squares », la ligne du profil).

Le profil (image 6) reprend la consigne renforcée du rouge : vue de côté stricte, sans voir l'intérieur de la coque.

**La prise murale.** Le moteur dessine une prise allemande (griffes de terre en haut et en bas) :
- image 1, essai 1 : prise sur le flanc de l'îlot, allemande ;
- image 1, essai 2 : consigne précisée (broche de terre en haut, rien en bas), encore allemande ;
- fond de l'image 12, essai 1 : allemande ;
- image 1, essai 3, et fond de l'image 12, essai 2 : la prise passe sur la brique au-dessus du plan du fond, avec une ligne de composition dédiée (celle du métal noir). L'image 1 sort avec une vraie prise française (broche de terre en haut, rien en bas). Le fond 12 a encore une prise allemande.

Pour l'image 12, deux essais ratés : la prise seule est remplacée en PIL par celle de l'image 1 (même décor, même mur de briques), avec `_travail/prise_francaise.py`. Les essais rejetés restent dans `_travail/` (`*-prise-allemande.png`).

| # | Fichier | Contrôle (18/11) |
|---|---|---|
| 1 | `01-ilot-deux-tabourets.png` | Essai 3. 2 tabourets entiers devant l'îlot bleu nuit à plan en chêne, mur de briques, meubles bas bleu nuit et évier noir au fond, étagère en chêne avec céramiques crème, carafe en grès et plante sur l'îlot, prise française zoomée sur la brique. Ni fenêtre, ni personne, ni texte, ni nourriture. Produit fidèle : coque baquet d'une pièce, capiton en carrés (4 × 3 au dossier), passepoil, levier, repose-pieds, bague et socle noirs. **Écart :** les deux tabourets prennent environ 78 % de la largeur (le gabarit vise 60 %), ils sont bien visibles. Velours un peu plus framboise que sur les autres images. |
| 2 | `02-fond-blanc-deux-angles.png` | Fond blanc ; à gauche de trois-quarts, à droite presque de face. |
| 3 | `03-cotes.png` | `_travail/cotes.py` sur `_travail/03-cotes-base.png`, coordonnées mesurées sur la base. Valeurs : dossier de 23,5 cm au-dessus de l'assise, assise de 42,5 cm de large, de 59,5 à 81 cm du sol, hauteur totale de 82,5 à 104 cm, socle de 38,5 cm. Pas de profondeur d'assise (35 cm) : elle ne se lit pas de face. |
| 4 | `04-macro-velours.png` | Velours bordeaux, couture en diagonale entre deux carrés, piqûres nettes. Ni lin, ni cuir. |
| 5 | `05-guide-hauteurs.png` | `_travail/guide_hauteurs.py`. Îlot de 90 cm, assise de 62 à 65 cm ; table haute de 105 cm, assise de 75 à 80 cm ; « Ce tabouret se règle de 59,5 à 81 cm : il convient aux deux ». Silhouette tirée de `06-profil.png`, colonne raccourcie en deux tronçons (565-785, puis 835-1045) pour garder le repose-pieds. |
| 6 | `06-profil.png` | Profil strict, dossier à gauche, on ne voit pas l'intérieur de la coque. |
| 7 | `07-gros-plan-dossier-assise.png` | Gros plan de la coque et de l'assise, coupé à droite. |
| 8 | `08-face.png` | Face stricte. |
| 9 | `09-dos.png` | Dos lisse en velours uni, platine noire sous l'assise, levier. |
| 10 | `10-gros-plan-dos.png` | Gros plan de dos, coupé à gauche, passepoil et levier visibles. |
| 11 | `11-trois-quarts-avant.png` | Trois-quarts avant. |
| 12 | `12-avis-client.png` | Fond `_travail/12-fond-avis.png` (décor D19, essai 2, prise remplacée en PIL), centre vide sur la façade bleu nuit. Carte `_travail/carte_avis.py` posée à y = 470, sous la carafe et la plante. |

## Image 12 : avis retenu

Avis n° 2, coloris Bourgogne, 5 étoiles, 29 juil. 2025, texte entier, mots inchangés : « couleurs superbe et qualité au rendez vous. je recommande++ ». Seule l'espace avant le point est retirée.

L'avis n° 1 n'a pas été pris, bien qu'il soit du même coloris et dise « conforme à la description » et « montage facile ». Il dit aussi que la couleur n'est pas celle de l'appellation « rouge bourgogne » mais un « rose vieilli ». Couper ce passage pour une fiche vendue « bordeaux » en changerait le sens.

La carte porte les étoiles et la citation, ni nom ni date. Les « ++ » sont en DM Sans parce que Gloock les dessine minuscules.

## En ligne sur Shopify (2026-11-18)

Ces 12 images remplacent les 9 du v1 sur `tabouret-de-bar-velours-bordeaux-reglable-lot-de-2` (`gid://shopify/Product/16371644596549`, ACTIVE). Le v1 contenait en image 9 une carte « avis client, tabouret de bar velours marron », qui ne parlait pas de ce modèle : elle disparaît avec lui.
- Le jeton Admin (24 h) avait expiré : il a été renouvelé par `_Scripts/shopify_token.sh`.
- Sauvegarde des 9 médias du v1 : `sauvegarde-produit/tabouret-velours-bordeaux-reglable-v1-medias.json`, dans le scratchpad de la session.
- Envoi en JPEG qualité 86. Ordre de l'opération : nouvelles images ajoutées, attente qu'elles soient prêtes, puis retrait des anciennes.
- Vérification sur `le-tabouret-de-bar.com/products/tabouret-de-bar-velours-bordeaux-reglable-lot-de-2.json` : 12 images, premier texte alternatif « Deux tabourets de bar en velours bordeaux devant un îlot bleu nuit à plan en chêne, mur de briques ».
- Les textes alternatifs sont dans la clé `alts` de `fiches-produits/tabouret-velours-bordeaux-reglable.json`, qui pointe désormais vers ce dossier.

Les copies de ce modèle, s'il y en a, gardent le v1 pour l'instant.

Planche : `planche-contact.jpg`.
