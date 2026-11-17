---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar simili cuir marron cognac capitonné, pivotant, assise fixe à 66,5 cm — lot de 2"
fournisseur: "Temu 601102599222829"
created: 2026-11-17
statut: en ligne (2026-11-18), génération automatique du lot
---

# Carrousel v2 — Tabouret simili cuir marron cognac capitonné

Fait dans la génération automatique lancée par Raji le 17-11, sur le kit du gris (`../tabouret-tissu-lin-gris-clair-v2/`) et le script Codex du rouge (`../tabouret-simili-rouge-reglable-v2/_travail/generer_codex.sh`). Ce qui change : le bloc produit, la matière de l'image 4, le décor, les références, les cotes, le guide et l'avis.

Préparé le 17-11 vers 12 h 45 (références, prompts, scripts, textes alternatifs, carte d'avis). La génération a d'abord été bloquée : Codex répondait `usage_limit_reached` (journal du seul essai : `_travail/01-quota-17-11.codex.png.log`) et ChatGPT web n'avait plus d'images. Elle a repris le 18-11 vers 0 h 15, quand le quota Codex est revenu.

**Décor :** D20 « Bleu nuit et marbre blanc », pour les images 1 et 12. Îlot peint bleu nuit (90 cm), plan en marbre blanc épais veiné de gris, meubles hauts blancs, parquet chêne foncé à bâtons rompus. Ajouts du brief : prise murale française décrite en détail (deux trous ronds côte à côte, une broche de terre au-dessus, rien en dessous), deux objets sur le plan (un vase d'hortensias blancs, une carafe d'eau), aucune nourriture. D20 a un îlot : la composition du gabarit ne change pas. Assise à 66,5 cm pour un plan de 90 cm : le haut du dossier (98 cm) dépasse un peu le plan.

**Références jointes au moteur** (toutes viennent de `refs/temu-601102599222829/`) :

| Fichier | Source | Rôle |
|---|---|---|
| `refs/1-produit-fournisseur.jpg` | `galerie/09.jpg`, tabouret de gauche recadré seul | forme : vue nette, légèrement de trois-quarts, fond blanc, sans texte |
| `refs/2-client-profil.jpeg` | avis n° 10, coloris Brun (`avis-photos/010-1.jpeg`), recadrée pour retirer la personne debout à droite | vraie couleur, baquet vu de côté, assise épaisse, pieds noirs |
| `refs/3-client-capitons.jpeg` | avis n° 4, coloris Brun (`avis-photos/004-1.jpeg`), logo du four flouté | capitonnage à boutons, passepoil, surpiqûres ; la lumière chaude rend la photo plus orangée : le prompt prend la couleur des photos 1 et 2 |
| `refs/4-fournisseur-dos.jpg` | `galerie/02.jpg`, tabouret de droite vu de dos, sans les pictos | dos réel du même modèle ; vues de dos seulement |
| `refs/6-client-matiere.jpeg` | avis n° 4 (`avis-photos/004-1.jpeg`, recadrée sur l'assise) | simili cuir, pour l'image 4 (avec la 2 pour la couleur) |

Cotes : `refs/5-cotes-fournisseur.jpg` (`galerie/03.jpg`).

**Cas particuliers du brief (§ 3) :**
- Hauteur fixe (66,5 cm) : le guide n'a qu'un panneau, l'îlot. 66,5 + 25 à 30 cm = un plan de 90 à 95 cm, le plan conseillé de la fiche. Pas de table haute de 105 cm (38,5 cm d'écart).
- Dos : aucune photo de client n'est prise de dos, mais le fournisseur en a une vraie (`galerie/02.jpg`, tabouret de droite). Les images 9 et 10 restent des vues de dos.
- Avec dossier, lot de 2 : rien à adapter.
- Avis : un vrai avis qui convient existe (n° 1). L'image 12 garde la carte.

**Produit (bloc PRODUIT des prompts) :** simili cuir (PU) cognac à effet vieilli, dossier baquet aux côtés qui descendent en courbe vers l'assise, passepoil, capitonnage à boutons en quatre rangées décalées, coussin d'assise de 9 cm surpiqué, cadre pivotant noir sous l'assise, quatre pieds carrés en acier noir mat un peu évasés, repose-pieds rond noir boulonné aux pieds. Ni chrome, ni vérin, ni socle rond.

**Moteur :** Codex (`_Scripts/codex_image_cli.sh`, sans fenêtre), via `_travail/generer_codex.sh` (garde-temps de 7 min, une relance, code 3 = quota). Deux files (`fileA`, `fileB`), puis une file à la fois pour les reprises (`fileC` : image 1, `fileD` : fond 12). Les 13 générations sont passées au premier appel, en 50 s à 6 min 15 chacune. Aucun quota touché le 18-11 ; ChatGPT web (`generer_web.sh`) n'a pas servi.

Les prompts sont écrits par `_travail/ecrire_prompts.py` (structure exacte du gris). Repris des autres modèles du lot : le profil strict renforcé du rouge et la prise française détaillée du métal noir. Après le 1er essai de l'image 1, la phrase sur la prise a été durcie (« rien sous les trous, pas de Schuko »). Après le 1er fond de l'image 12, une ligne de composition a été ajoutée sur l'orientation de la prise.

**Marges blanches :** Codex a cadré les images 6, 8, 9 et 11 trop serré (93 à 96 % de la hauteur, pour 75 % demandés). Leur fond est un blanc uni, à 254. Chaque image est réduite (78 à 80 %) et recentrée sur une toile blanche, ce qui ramène le tabouret à 75 % de la hauteur. Les blancs de 240 et plus sont d'abord poussés vers 255 pour qu'aucun cadre ne se voie. Les originaux sont dans `_travail/*-brut.png`.

| # | Fichier | Contrôle (18/11) |
|---|---|---|
| 1 | `01-ilot-deux-tabourets.png` | Refaite une fois. 1er essai (`_travail/01-ilot-deux-tabourets-essai1-rejete.png`) : prise ronde à deux trous, mais avec un point en haut ET en bas (griffes de terre, modèle allemand). 2e essai (prompt de prise durci) : prise française nette (deux trous côte à côte, broche de terre en haut) sur le mur blanc au bout de l'îlot. 2 tabourets entiers devant l'îlot bleu nuit à plan en marbre blanc, meubles hauts blancs, parquet à bâtons rompus, vase d'hortensias et carafe d'eau sur le plan. Aucune fenêtre, aucune personne. Produit fidèle : baquet capitonné à boutons, coussin épais, cadre pivotant, quatre pieds carrés noirs, repose-pieds rond. Les deux tabourets prennent environ 73 % de la largeur. |
| 2 | `02-fond-blanc-deux-angles.png` | Fond blanc ; à gauche de trois-quarts, à droite presque de face. Environ 85 % de la largeur, marges blanches tout autour. |
| 3 | `03-cotes.png` | `_travail/cotes.py` sur `_travail/03-cotes-base.png` : dossier de 32,5 cm au-dessus de l'assise, assise de 46 cm de large, assise fixe à 66,5 cm du sol, hauteur totale de 98 cm, 41 cm au sol entre les deux pieds avant (cote oblique). Pas de largeur du dossier (43 cm), de profondeur d'assise (39,5 cm), de profondeur hors tout (50 cm) ni d'épaisseur du coussin (9 cm) : illisibles de face ou étiquette sur le capitonnage. Hauteurs prises au pied avant droit. |
| 4 | `04-macro-simili.png` | Simili cuir cognac à grain fin, un bouton recouvert flou en haut, couture surpiquée en diagonale nette. Ni tissu, ni velours, ni vernis. |
| 5 | `05-guide-hauteurs.png` | `_travail/guide_hauteurs.py`. Un panneau recentré : îlot de 90 à 95 cm (plan dessiné à 93 cm), assise de 66,5 cm, 25 à 30 cm entre les deux ; « Assise fixe à 66,5 cm : pour un îlot de 90 à 95 cm. » Silhouette tirée de `06-profil.png`, entière (quatre pieds, rien à raccourcir) ; dossier et assise remplis, piètement par seuil. |
| 6 | `06-profil.png` | Profil strict, dossier à gauche, aucun bouton visible, coussin vu par la tranche, repose-pieds vu comme une barre. Marges remises (voir plus haut). |
| 7 | `07-gros-plan-dossier-assise.png` | Gros plan du dossier capitonné et de l'assise, coupé à droite, haut des pieds en bas. |
| 8 | `08-face.png` | Face stricte, symétrique. Marges remises. |
| 9 | `09-dos.png` | Dos uni en simili cognac, passepoil, sans bouton, conforme à la photo du fournisseur ; cadre pivotant, quatre pieds, repose-pieds. Marges remises. |
| 10 | `10-gros-plan-dos.png` | Gros plan de dos de trois-quarts, coupé à gauche, haut des pieds et cadre pivotant en bas. |
| 11 | `11-trois-quarts-avant.png` | Trois-quarts avant, dans le sens opposé au tabouret gauche de l'image 2. Marges remises. |
| 12 | `12-avis-client.png` | Fond `_travail/12-fond-avis.png`, carte `_travail/carte_avis.py` posée sur la façade bleu nuit (haut de la carte à y = 500), loin du vase et de la carafe. Deux fonds ont raté la prise : le 1er (`_travail/12-fond-avis-essai1-rejete.png`, la meilleure composition) a deux trous l'un au-dessus de l'autre et deux points sur les côtés ; le 2e (`_travail/12-fond-avis-essai2-rejete.png`, ligne de composition ajoutée) a une prise à quatre trous. Brief § 5 : la prise seule du 1er fond est remplacée en PIL par la prise française de l'image 1 (même décor, même mur blanc), avec `_travail/prise_francaise.py`. Une lumière en bandes tombe sur le mur de gauche, mais aucune fenêtre n'est visible. |

**Avis retenu (image 12) :** avis n° 1 de `refs/temu-601102599222829/avis.json`, coloris 【Brun】 (le coloris de la fiche), 5 étoiles, 15 avr. 2026. Texte complet : « Très bonne qualité, très bien emballé, très confortable, robuste, et beau design ! ». Coupé avec […], mots inchangés : « Très bonne qualité, […] très confortable, robuste, et beau design ! ». « Très bien emballé » est retiré parce qu'il parle de l'envoi. La carte porte seulement les étoiles et la citation. Écartés : n° 10 (« super look avec la table, confortable et de belle qualité... super content », bon aussi), n° 6 (faute « assisse » qu'on ne peut pas corriger), n° 3 (parle du prix et de la livraison), n° 4 (fautes).

## En ligne sur Shopify (2026-11-18)

Ces 12 images remplacent les 9 du v1 sur `tabouret-de-bar-simili-cuir-marron-65-cm-lot-de-2` (`gid://shopify/Product/16367957279045`, ACTIVE). Le v1 contenait en image 9 une carte « avis client, chaise de bar velours marron », qui ne parlait pas de ce modèle : elle disparaît avec lui.
- Sauvegarde des 9 médias v1 avant l'envoi : `scratchpad/sauvegarde-produit/tabouret-simili-cuir-marron-v1-medias.json` (hors vault).
- Envoi en JPEG qualité 86, par `scratchpad/outils/carrousel_un.py` : nouvelles images ajoutées, attente qu'elles soient prêtes, puis retrait des anciennes (9 retirées, aucune erreur).
- Vérifié en ligne (`/products/<handle>.json`) : 12 images, premier texte alternatif = celui de l'image 1.
- Les textes alternatifs sont dans la clé `alts` de `fiches-produits/tabouret-simili-cuir-marron.json`, qui pointe désormais vers ce dossier.

Les 4 copies (`tabouret-simili-cuir-marron--c-cuir`, `--c-cuisine`, `--65-cm`, `--vintage`) gardent le v1 pour l'instant.

Planche : `planche-contact.jpg`.
