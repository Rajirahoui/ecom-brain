---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar industriel carré, bois rustique et métal noir, sans dossier, assise fixe à 72 cm — lot de 4"
fournisseur: "Temu 603562541170348"
created: 2026-11-17
statut: en attente, génération bloquée par le quota d'images (Codex et ChatGPT web) ; reprise après 22 h 26 le 17-11
---

# Carrousel v2 — Tabouret de bar industriel carré, bois rustique et métal noir

Génération automatique lancée par Raji le 17-11, sur le kit du gris (`../tabouret-tissu-lin-gris-clair-v2/`) et le script Codex du rouge (`../tabouret-simili-rouge-reglable-v2/_travail/generer_codex.sh`). Ce qui change : le bloc produit, la matière de l'image 4, le décor, les références, les cotes, le guide et l'avis. Les cadrages d'un tabouret sans dossier à piètement carré sont repris de l'industriel noir et bois (`../tabouret-industriel-noir-bois-sans-dossier-v2/`) et du métal noir empilable (`../tabouret-metal-noir-empilable-76-cm-lot-4-v2/`), tous deux en ligne.

**État au 17-11, vers 13 h :** mode préparation. Les deux moteurs d'images sont à court de quota jusque vers 22 h 26 : aucune génération lancée, aucun moteur essayé, Shopify pas touché (la fiche garde son carrousel v1). Prêts : références, 11 prompts, scripts de génération, cotes, guide, carte d'avis et les 12 textes alternatifs.

**Décor :** D21 « Vert forêt laqué », pour les images 1 et 12. D21 a un îlot : composition du gabarit. Îlot à façade en lattes de chêne clair, plan en pierre beige pâle, rehaussé à 100 cm (assise à 72 cm, donc 28 cm d'écart) ; derrière, façades laquées vert sapin à poignées laiton, plan de travail en pierre pâle et crédence en marbre clair veiné de gris ; parquet chêne chaud ; lumière dorée du soir venue d'une source hors champ. Habillage ajouté : une courte étagère en chêne avec des bols en grès crème, deux suspensions coniques en laiton. Ajouts du brief : prise murale française (deux trous ronds, une broche de terre en haut, ni broche en bas ni griffes : pas allemande), deux objets sur l'îlot (un vase blanc avec des tulipes blanches, un bougeoir en laiton), aucune nourriture. Lattes de chêne **clair** voulues pour que l'assise brune et les pieds noirs ressortent.

**Coloris :** un seul chez le fournisseur (« Couleur », brun rustique et noir). La couleur du prompt vient de la photo du client : brun moyen chaud, taches fumées brun-gris, fines veines sombres, chant d'un brun plus clair. Le fournisseur tire un peu vers le gris.

**Références jointes au moteur** (toutes viennent de `refs/temu-603562541170348/`) :

| Fichier | Source | Rôle |
|---|---|---|
| `refs/1-produit-fournisseur.jpg` | `galerie/03.jpg`, entière | forme : quatre tabourets nets sur fond blanc, sans texte, vus de trois-quarts un peu d'en haut ; les tabourets se chevauchent trop pour en isoler un proprement |
| `refs/2-client-couleur.jpeg` | avis n° 5 du relevé complet (`avis-photos/005-1.jpeg`), recadrée sur un tabouret | vraie couleur de l'assise et de l'acier, dessus de l'assise, cadre et barreaux décalés, vu d'en haut |
| `refs/3-client-rangee.jpeg` | même avis (`avis-photos/005-2.jpeg`), recadrée (étagère de droite retirée) | trois tabourets en rang : chant de l'assise, cadre vu de côté, barreaux décalés |
| `refs/6-client-matiere.jpeg` | même avis (`avis-photos/005-1.jpeg`), recadrée sur l'assise | matière, pour l'image 4 (avec la 2 pour la couleur) |

Cotes : `refs/5-cotes-fournisseur.jpg` (`galerie/02.jpg`, identique à `detail/01.jpg`). Pas de `refs/4-client-dos` : voir plus bas.

**D'où viennent les photos de clients.** `avis.json` ne garde aujourd'hui que 4 avis, sans photo. Les photos de `avis-photos/` viennent du relevé complet du 14-11 (42 avis, version du fichier dans le commit `cc3a7b7f`). Dans ce relevé, `005-1` et `005-2` sont les deux photos de l'avis n° 5 (5 étoiles, « facile et rapide a monter », 28 avr. 2026), avec le même `goodsId` 603562541170348 : c'est bien ce modèle. Les autres photos ne sont pas de cette fiche et ne sont pas utilisées : `008-1` (`goodsId` 603938552134283), `011-1` (604047117503323), `013-1` et `013-2` (603875788571635). Les deux photos du client sont prises d'en haut au grand-angle : les pieds y semblent se resserrer vers le sol. Le prompt le dit, et rappelle que les pieds sont droits et parallèles comme sur `galerie/03.jpg`.

**Produit (bloc PRODUIT des prompts) :** assise carrée de 30 × 30 cm, 2 cm d'épaisseur, coins légèrement arrondis, débord d'environ 1 cm, décor bois rustique mat ; ceinture carrée en plats d'acier noir sous l'assise, têtes de vis rondes ; quatre pieds droits en tube carré d'acier noir mat, ni évasés ni effilés ; un barreau plat par face, cadre repose-pieds à 23 cm du sol, les deux barreaux qui arrivent sur un même pied décalés d'environ une hauteur de barreau ; bouts de pieds carrés. Ni dossier, ni vérin, ni chrome. Un seul niveau de repose-pieds, à la différence de l'industriel noir et bois.

**Cas particuliers du brief (§ 3) :**
- **Lot de 4** : l'image 1 montre deux tabourets (gabarit), et le prompt précise qu'il n'y en a pas d'autres dans l'image.
- **Sans dossier** : l'image 7 est un gros plan de l'assise (`07-gros-plan-assise.png`).
- **Pas de vue de dos réelle** : aucune photo de client ou du fournisseur n'est prise de l'arrière, et ce piètement carré est le même sur ses quatre faces. Pas de dos inventé : les images 9 et 10 deviennent deux autres positions prises parmi les angles des photos réelles. 9 : trois-quarts plongeant, côté étroit à gauche (`09-vue-plongeante.png`, angle de la photo du client `005-1`, miroir de `galerie/03.jpg`). 10 : gros plan des pieds et du cadre repose-pieds, de trois-quarts, coupé à gauche (`10-gros-plan-repose-pieds.png`, détail de `galerie/03.jpg`). L'image 11 garde le sens de `galerie/03.jpg` (côté étroit à droite) : 9 et 11 ne se répètent pas, piège du métal noir empilable.
- **Face (image 8)** : de face strict, ce piètement serait identique au profil de l'image 6. L'image 8 montre le tabouret de face « par un pied » (tourné de 45°, symétrique), comme les deux modèles carrés du lot.
- **Hauteur fixe** : le guide (image 5) n'a qu'un panneau, recentré. 72 cm + 25 à 30 cm donnent un plan de 97 à 102 cm : ni îlot de 90 cm (18 cm d'écart), ni table haute de 105 cm (33 cm). Panneau « Bar, plan d'environ 100 cm », plan dessiné à 100 cm (28 cm d'écart), même tournure que le gris (« plan d'environ 90 cm »). Phrase du bas : « Assise fixe à 72 cm : pour un plan de bar d'environ 100 cm. » Le fournisseur annonce un plan de 89 à 99 cm (texte de la fiche, pas touché) : 100 cm en est le haut, arrondi ; le bas de sa plage ne laisse que 17 cm, sous la règle des 25 à 30 cm écrite en tête de la planche. Script testé sur une silhouette provisoire (le profil de l'industriel noir et bois) : il tourne, la vraie silhouette viendra de `06-profil.png`.
- **Cotes (image 3)** : valeurs du fournisseur seulement (`galerie/02.jpg` et fiche) : 30 cm et 30 cm (les deux côtés de l'assise), 72 cm (hauteur d'assise, aussi hauteur totale), 23 cm (repose-pieds). Pas de « Ø ». La base est un trois-quarts vu un peu d'en haut, comme la planche du fournisseur, pour que les deux côtés de l'assise se lisent (de face, la profondeur ne se lirait pas, et ne serait pas tracée). Pas tracés : le plan conseillé (89 à 99 cm, pas une cote du tabouret), le poids, la charge. `_travail/cotes.py` refuse de tourner tant que les coordonnées ne sont pas mesurées ; `_travail/mesurer_cotes.py` les trouve sur la base (coins du dessus de l'assise, bas des pieds, dessous du barreau) et marque un aperçu à regarder avant de recopier. Les deux scripts ont été essayés sur la planche du fournisseur nettoyée : tracés corrects.
- **Avis** : un vrai avis en français qui convient existe (n° 4) : l'image 12 garde la carte (`12-avis-client.png`), pas de `12-situation`.

**Moteur prévu :** Codex (`_Scripts/codex_image_cli.sh`, sans fenêtre), via `_travail/generer_codex.sh` (garde-temps de 7 min, une relance, code 3 = quota), deux files au plus. Secours : `_travail/generer_web.sh` avec `_travail/gpt_image_web.mjs` (version corrigée du rouge, qui referme son propre onglet), seulement si Codex répond « usage limit ».

Les prompts sont écrits par `_travail/ecrire_prompts.py` (structure exacte du gris ; `python3 _travail/ecrire_prompts.py` les réécrit dans `prompts/`). Repris des autres modèles du lot : la prise française détaillée, ajoutée aussi en ligne de composition des images 1 et 12 (le métal noir avait eu une prise allemande au 1er fond d'avis) ; les barreaux avant et arrière cachés derrière les pieds au profil ; les trois-quarts 9 et 11 en miroir.

**Avis retenu (image 12) :** avis n° 4 de `refs/temu-603562541170348/avis.json`, coloris « Couleur » (le seul du modèle), 4 étoiles, 1 mars 2026. Texte complet : « jolis tabourets, conformes aux photos , simples à monter, qui semblent solides et bien ajustés (pas de "branlement" ou de grincements). Malheureusement une des assises était abîmée.. pas de chance certainement, mais je recommande ce produit très correct pour le prix ! ». Gardé : le début, mots inchangés, jusqu'à « bien ajustés » (seule l'espace avant la virgule après « photos » est retirée) : « jolis tabourets, conformes aux photos, simples à monter, qui semblent solides et bien ajustés ». Coupé : l'assise arrivée abîmée (l'envoi) et le prix. La carte (`_travail/carte_avis.py`) porte 4 étoiles pleines et une grisée, la citation sur cinq lignes, rien d'autre (ni nom, ni date, ni modèle) ; rendu vérifié sur un fond provisoire. Écartés : n° 1 « génial très bonne qualité 👍 » (court, émoji), n° 2 (retard de livraison, Temu), n° 3 « des tabourets bien costaud » (ne dit que la solidité). L'avis n° 5 du relevé complet (« facile et rapide a monter ») n'est plus dans `avis.json` : pas pris pour la carte.

**Textes alternatifs :** les 12 sont prêts dans le dossier de travail du lot, `16-tabouret-industriel-carre-sans-dossier-lot-4/alts.json`. Celui de l'image 1 décrit le décor demandé (îlot en lattes de chêne, cuisine vert forêt) : le relire sur l'image générée.

## Reprise (après 22 h 26)

```bash
cd "/Users/redle/Desktop/Ecom Brain/Niches/tabouret-de-bar/assets/carrousels/tabouret-industriel-carre-sans-dossier-lot-4-v2"
./_travail/generer_codex.sh 01-ilot-deux-tabourets 02-fond-blanc-deux-angles 03-cotes-base 04-macro-bois 06-profil 08-face > _travail/fileA.log 2>&1 &
./_travail/generer_codex.sh 07-gros-plan-assise 09-vue-plongeante 10-gros-plan-repose-pieds 11-trois-quarts-avant 12-fond-avis > _travail/fileB.log 2>&1 &
```

Sorties : `01-ilot-deux-tabourets.png`, `02-fond-blanc-deux-angles.png`, `04-macro-bois.png`, `06-profil.png`, `07-gros-plan-assise.png`, `08-face.png`, `09-vue-plongeante.png`, `10-gros-plan-repose-pieds.png`, `11-trois-quarts-avant.png` dans ce dossier ; `_travail/03-cotes-base.png` et `_travail/12-fond-avis.png` (bases à compléter). Si une file sort avec « QUOTA CODEX » (code 3) : même liste avec `./_travail/generer_web.sh`.

Contrôles propres à ce modèle (en plus du § 5 du brief) : pieds droits et parallèles (pas évasés comme sur les photos du client) ; un seul barreau par face, décalés ; ceinture noire sous l'assise ; assise carrée à coins à peine arrondis ; jamais plus de deux tabourets à l'image 1 ; prise française zoomée sur 1 et 12.

Puis, après contrôle de chaque image :
1. Cotes : `python3 _travail/mesurer_cotes.py _travail/03-cotes-base.png _travail/03-cotes-mesure.png`, regarder l'aperçu, recopier `COIN_G`, `COIN_A`, `COIN_D`, `PIED_G`, `PIED_P`, `X23`, `BARRE_P` en tête de `_travail/cotes.py`, puis `python3 _travail/cotes.py _travail/03-cotes-base.png 03-cotes.png`.
2. Guide : `python3 _travail/guide_hauteurs.py <polices> 06-profil.png 05-guide-hauteurs.png` (polices : dossier `fonts` du lot, `DMSans.ttf` et `Gloock-Regular.ttf`).
3. Carte : `python3 _travail/carte_avis.py <polices> _travail/12-fond-avis.png 12-avis-client.png <haut de la carte>`, la carte (407 × 366 px) posée au centre vide, sur les lattes de l'îlot.
4. Mise en ligne (§ 6 du brief) : sauvegarde des médias v1, 12 JPEG qualité 86 nommés `tabouret-de-bar-industriel-carre-sans-dossier-lot-de-4-<NN-nom>.jpg`, `carrousel_un.py`, vérification sur la boutique, fiche `.json` (`carrousel`, `alts` ; le fichier n'a pas de saut de ligne final, ne pas en ajouter), planche contact, puis le tableau de contrôle et la section « En ligne sur Shopify » de ce README.
