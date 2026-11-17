---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar velours gris foncé à accoudoirs, réglable — lot de 2"
fournisseur: "Temu 601099657628589"
created: 2026-11-17
statut: en ligne, génération automatique du lot (n° 2), à valider par Raji
---

# Carrousel v2 — Tabouret velours gris foncé à accoudoirs

Fait le 17-11 dans la génération automatique demandée par Raji après l'essai du gris clair (`../tabouret-tissu-lin-gris-clair-v2/`). Même gabarit de 12 images, même kit. Seuls changent le bloc produit, la matière, le décor, les références et les cotes.

**Décor :** D6 « Bois foncé et suspensions bois », pour les images 1 et 12. Le décor a un îlot : les images 1 et 12 reprennent la composition « îlot » du vert (D3). Le décor comprend un plan en bois foncé qui retombe jusqu'au sol, quatre suspensions bois et blanc, une crédence beige et un sol en pierre claire. Il y a une prise française sur le flanc de l'îlot et deux objets sur le plan : un vase d'eucalyptus et une carafe d'eau. Il n'y a aucune nourriture.

**Le modèle :** la fiche Temu mélange plusieurs versions : similicuir brun ou noir, avec ou sans accoudoirs. Le nôtre est la version « Gris Foncé (Velours) » à accoudoirs. Ses caractéristiques :
- une coque d'une pièce ;
- un dossier à 6 carrés (3 × 2) et une assise à 9 carrés (3 × 3) ;
- des accoudoirs en tube : le bras et le coude sont gainés de velours, le montant est en métal noir, et le bras finit par un embout noir derrière le dossier ;
- un vérin, un levier, un repose-pieds et un socle disque, tous en noir mat.

L'ancienne consigne de la fiche (`carrousel_cfg.lock`) disait « 2 colonnes × 3 rangées » : c'est faux, les photos montrent 3 × 2.

**Références jointes au moteur** (toutes viennent de `refs/temu-601099657628589/`) :

| Fichier | Source | Rôle |
|---|---|---|
| `refs/1-produit-fournisseur.jpg` | `galerie/03.jpg`, la mention « Material: Velvet » repeinte en blanc | forme et couleur : deux tabourets velours de trois-quarts |
| `refs/2-client-profil.jpeg` | avis n° 5, coloris Noir Charbon (similicuir), recadré sur les tabourets | profil : forme des accoudoirs, de la coque et du métal. Le prompt dit de ne PAS prendre sa couleur ni sa matière (aucune photo client du velours n'est de profil) |
| `refs/3-client-velours.jpeg` | avis n° 36, coloris Gris Foncé (Velours), recadré | reflet du velours, carrés de l'assise, accoudoir gainé. La lumière froide bleuit le gris : le prompt le signale |
| `refs/4-client-dos.jpeg` | avis n° 6, coloris Gris Foncé (Velours), recadré et agrandi × 2 | vraie vue de dos (dossier uni, bouts des accoudoirs) ; vues de dos seulement |
| `refs/6-client-matiere.jpeg` | avis n° 6, dos du tabouret de droite, agrandi × 4 | velours à la lumière du jour, pour l'image 4 |

Cotes : `refs/5-cotes-fournisseur.jpg` (`galerie/15.jpg`, la version velours à accoudoirs).

**Moteur :**
- Le premier moteur était ChatGPT web, dans le Chrome invisible du robot (port 9444), avec deux files comme le gris.
- Vers 11 h 33, la machine était à une charge de 28. Trois agents avaient ouvert une vingtaine d'onglets ChatGPT, et le Chrome du robot ne répondait plus : `connectOverCDP` expirait et le composeur était absent. Une sonde en lecture seule a montré tous les onglets muets.
- La file A a donc échoué sur les images 4, 8, 10 et 12, deux essais chacune. Ces images et la reprise de l'image 1 sont passées par Codex CLI (`_travail/generer_codex.sh`). C'est le moteur de secours du brief, avec un garde-temps de 7 min qui tue tout le groupe de processus. Aucun quota n'a été touché.
- `_travail/gpt_image_web.mjs` a reçu un ajout : il referme son onglet sur toute erreur. Avant cet ajout, un essai qui expirait laissait son onglet ouvert dans le Chrome partagé.
- Répartition :
  - ChatGPT web : 2, 3 (base), 6, 7, 9 et 11 ;
  - Codex : 1, 4, 8, 10 et 12 (fond).

Les prompts sont écrits par `_travail/ecrire_prompts.py`, sur la structure du gris. Dans les lignes de composition, les mots propres au gris ont été remplacés par ceux de ce modèle :
- « chrome » devient « noir » ;
- « lin » devient « velours » ;
- les accoudoirs sont nommés dans les vues 2, 6, 7, 8, 9 et 10.

| # | Fichier | Contrôle (17/11) |
|---|---|---|
| 1 | `01-ilot-deux-tabourets.png` | **Refaite une fois.** Le 1er essai (`_travail/01-essai1-prise-non-francaise.png`) montrait une prise à fente et deux trous, de type britannique. Le bloc décor décrit désormais la prise de type E : deux trous ronds et une broche de terre. 2e essai (Codex) : 2 tabourets entiers devant l'îlot en bois foncé, 4 suspensions, vase d'eucalyptus et carafe, prise française vérifiée au zoom. Aucune fenêtre : le soleil n'entre que par une ombre sur le mur de gauche. Produit fidèle. Les deux tabourets prennent environ 75 % de la largeur, plus que les 60 % visés, mais ils sont entiers et bien visibles. |
| 2 | `02-fond-blanc-deux-angles.png` | Fond blanc ; à gauche de trois-quarts, à droite presque de face. 2e passage : le 1er avait échoué faute de pouvoir cliquer sur « envoyer ». |
| 3 | `03-cotes.png` | `_travail/cotes.py` trace 4 cotes : assise de 42 cm de large (trait blanc sur le velours foncé), de 63 à 84 cm du sol, hauteur totale de 95 à 116 cm, socle de 41 cm. La profondeur d'assise (37 cm) manque car elle ne se lit pas de face. La hauteur du dossier manque aussi : le fournisseur ne la donne que pour la version sans accoudoirs. |
| 4 | `04-macro-velours.png` | Velours gris anthracite, couture piquée en diagonale entre deux carrés. Velours un peu « écrasé », comme sur les photos client. Ni lin, ni cuir. |
| 5 | `05-guide-hauteurs.png` | `_travail/guide_hauteurs.py` : îlot de 90 cm avec une assise de 63 à 65 cm, table haute de 105 cm avec une assise de 75 à 80 cm, et la phrase « Ce tabouret se règle de 63 à 84 cm : il convient aux deux ». La silhouette vient de `06-profil.png` ; la colonne est raccourcie en deux tronçons (652-782, puis 862-1030). Le masque laisse vides les creux fermés (sous l'accoudoir, dans l'anneau), sinon l'accoudoir faisait un bloc plein. |
| 6 | `06-profil.png` | Profil strict, dossier à gauche, accoudoir gainé avec embout noir derrière le dossier. |
| 7 | `07-gros-plan-dossier-assise.png` | Gros plan du dossier, de l'assise et des accoudoirs, coupé à droite. |
| 8 | `08-face.png` | Face stricte, symétrique. |
| 9 | `09-dos.png` | Dos uni en velours ; les bouts des accoudoirs dépassent de chaque côté, comme sur la photo client de dos (avis n° 6). Leurs embouts sont gainés et non noirs : petit écart. |
| 10 | `10-gros-plan-dos.png` | Gros plan de dos de trois-quarts, embout noir de l'accoudoir visible. La coupe à gauche est légère : le bord gauche du dossier touche le cadre et l'autre accoudoir sort du champ. |
| 11 | `11-trois-quarts-avant.png` | Trois-quarts avant. |
| 12 | `12-avis-client.png` | Fond `_travail/12-fond-avis.png` (décor D6, prise française vérifiée au zoom, centre vide), carte `_travail/carte_avis.py`. |

**Avis retenu (image 12) :**
- Avis n° 1 de `avis.json`, coloris Gris Foncé (Velours), 5 étoiles, du 4 juin 2026.
- Citation coupée avec […], mots inchangés : « très satisfaite de mon achat […] de jolis tabourets […] très jolie couleur ».
- La phrase sur l'expédition en 2 jours est coupée.
- La carte porte seulement les étoiles et la citation.

Il existe une vraie vue de dos (avis n° 6) et un avis qui convient : les deux consignes de Raji du 17-11 (pas de dos inventé, pas de carte sans avis) ne changent rien pour ce modèle.

## En ligne sur Shopify (2026-11-17)

Ces 12 images remplacent les 9 du v1 sur `tabouret-de-bar-velours-gris-accoudoirs-reglable-lot-de-2` (`gid://shopify/Product/16368046145861`, ACTIVE). Le v1 contenait en image 9 une carte « avis client, tabouret de bar velours marron », qui ne parlait pas de ce modèle : elle disparaît avec lui.
- La sauvegarde des médias v1 est dans le dossier de travail de la session : `sauvegarde-produit/tabouret-velours-gris-accoudoirs-v1-medias.json`.
- Envoi en JPEG qualité 86.
- Ordre de l'opération : nouvelles images ajoutées, attente qu'elles soient prêtes, puis retrait des anciennes.
- Vérifié sur `products/<handle>.json` : 12 images, premier texte alternatif « Deux tabourets de bar en velours gris foncé à accoudoirs devant un îlot de cuisine en bois foncé ».
- Les textes alternatifs sont dans la clé `alts` de `fiches-produits/tabouret-velours-gris-accoudoirs.json`, qui pointe désormais vers ce dossier.

Les copies de ce produit gardent le v1 pour l'instant.

Planche : `planche-contact.jpg`.
