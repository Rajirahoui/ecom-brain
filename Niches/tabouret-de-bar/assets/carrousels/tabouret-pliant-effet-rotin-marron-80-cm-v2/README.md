---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar pliant, assise ronde en résine tressée effet rotin marron, pieds croisés en acier, assise fixe à 80 cm — lot de 2"
fournisseur: "Temu 603357506816352"
created: 2026-11-18
statut: en ligne (2026-11-18), génération automatique du lot
---

# Carrousel v2 — Tabouret de bar pliant effet rotin marron 80 cm

Fait par la génération automatique lancée par Raji le 17-11 (modèle n° 21 du lot), le 18-11 entre 1 h 20 et 1 h 50. Le kit vient du gris (`../tabouret-tissu-lin-gris-clair-v2/`) en passant par l'acacia (`../tabouret-acacia-rond-75-cm-v2/`), l'autre tabouret rond sans dossier, sans vue de dos réelle et sans avis. Le moteur Codex vient du rouge (`../tabouret-simili-rouge-reglable-v2/_travail/generer_codex.sh`). Ce qui change : le bloc produit, la matière de l'image 4, le décor, les références, les cotes, le guide et les cadrages d'un tabouret PLIANT à pieds croisés en X.

**Décor :** D26 « Travertin et bois du soir », pour les images 1 et 12. Le texte anglais de la bibliothèque est repris mot pour mot en tête du bloc DECOR. D26 a un îlot (« a walnut island ») : composition du gabarit.
- **Îlot :** façade en lames verticales de noyer miel, nettement plus claire que les tabourets marron foncé pour qu'ils ressortent ; plan épais en travertin, à 107 cm (assise à 80 cm, donc 27 cm d'écart).
- **Derrière :** meubles en chêne à poignées laiton, plan arrière et crédence en travertin, sol en grandes dalles de travertin pâle. Lumière dorée du soir venue de la gauche, hors champ, sans fenêtre visible.
- **Ajouts du brief :** prise murale française sur la crédence, deux objets sur l'îlot (un grand bol en céramique vide, un torchon en lin plié), aucune nourriture.
- **Plan arrière :** une pile de bols crème et une planche à découper.

**Coloris :** un seul, le marron (`#5a3a2a` dans la fiche). Assise en résine marron chocolat au relief tressé, cadre en acier laqué marron métallisé, embouts noirs.

**Références jointes au moteur** (toutes viennent de `refs/temu-603357506816352/`) :

| Fichier | Source | Rôle |
|---|---|---|
| `refs/1-produit-fournisseur.jpg` | `galerie/08.jpg`, tabouret de gauche recadré seul | forme : vue nette de trois-quarts, fond blanc, sans texte ; pieds croisés en X, rivets de pivot, deux repose-pieds, coude des pieds, embouts noirs |
| `refs/2-fournisseur-assise.jpg` | `galerie/06.jpg`, panneau de gauche (assise sèche) | vraie couleur de la résine, tressage, poignée découpée, bord cerclé de bandes verticales |
| `refs/3-fournisseur-pietement.jpg` | `galerie/08.jpg`, tabouret de droite recadré seul | même tabouret presque de face : les deux repose-pieds à deux hauteurs, les pieds qui s'écartent vers le sol |
| `refs/6-fournisseur-matiere.jpg` | `galerie/06.jpg`, panneau de gauche recadré sur le tressage et la poignée | matière, pour l'image 4 (avec la 2) |

Cotes : `refs/5-cotes-fournisseur.jpg` (`galerie/03.jpg`). Le dossier `detail/` est une copie de `galerie/` (mêmes md5, 01 et 02 inversées) ; `galerie/09` est une image 16:9 en plus, non utilisée.

**Cas particuliers du brief (§ 3) et des précisions du 18-11 :**
- **Pas de photo client** : la fiche n'a qu'un avis, une note de 5 étoiles sans texte ni photo. Les trois références sont des photos du fournisseur.
- **Tabouret pliant** : montré déplié sur toutes les images. Le mécanisme est décrit d'après `galerie/03`, `04` et `08` et vérifié image par image : deux paires de pieds croisées en X vues de côté, un rivet argenté au croisement de chaque côté (vers 52 cm du sol), une barre repose-pieds par paire (vers 20 et 25 cm), un léger coude des pieds à hauteur des barres, embouts noirs. Aucune image du tabouret replié (le v1 en avait une).
- **Sans dossier** : l'image 7 est un gros plan de l'assise.
- **Pas de vue de dos réelle** : aucune photo n'en montre une, et ce tabouret n'a pas de dos (aucune photo n'en désigne un). Pas de dos inventé. Les images 9 et 10 deviennent deux autres positions, prises parmi les angles des photos réelles :
  - 9 : de face, légèrement plongeante, dessus de l'assise et poignée visibles (angle de `galerie/04` et `08`) ;
  - 10 : gros plan du croisement des pieds, des deux repose-pieds et des embouts, de trois-quarts, coupé à gauche.
- **Hauteur fixe** : le guide (image 5) n'a qu'un panneau, recentré. 80 cm + 25 à 30 cm = un plan de 105 à 110 cm : la règle du brief (assise vers 75-80 cm, table haute de 105 cm) et le plan conseillé de la fiche. Panneau « Table haute, plan de 105 à 110 cm » (plan dessiné à 108 cm) ; phrase du bas : « Assise fixe à 80 cm : pour un plan de 105 à 110 cm. »
- **Image 12 : photo en situation, sans carte.** Voir « Avis » plus bas.

**Moteur :** Codex (`_Scripts/codex_image_cli.sh`, sans fenêtre), via `_travail/generer_codex.sh`, garde-temps de 7 min et une relance. Deux files au plus en même temps : `fileA` et `fileB`, puis `fileC`, `fileD` et `fileE` pour les reprises (journaux des reprises copiés depuis le dossier temporaire du lot).
- 11 images au premier appel, de 85 s à 3 min 05 chacune ; cinq refaites une fois (100 à 160 s), voir le tableau.
- Aucun quota touché. ChatGPT web (`generer_web.sh`) n'a pas servi.
- Incident : la synchro git du vault a remplacé `fileA.log` et `fileB.log` vers 1 h 31 pendant que les files tournaient. Les lignes des images 6, 10, 11 et 12 y sont reconstituées d'après l'heure des fichiers produits ; les images elles-mêmes n'ont pas été touchées.

Les prompts sont écrits par `_travail/ecrire_prompts.py` (structure exacte du gris, par l'acacia). Pas de prompt `12-fond-avis` ni de `carte_avis.py` : il n'existe aucun avis à mettre en carte.

**Marges blanches :** Codex a cadré les images 8, 9 et 11 trop serré (92 à 95 % de la hauteur). `_travail/marges.py` les réduit et les recentre sur une toile de la couleur du fond (254), pour ramener le tabouret à 80 % de la hauteur. Aucun cadre ne se voit. Les originaux sont dans `_travail/*-brut.png`.

| # | Fichier | Contrôle (18/11) |
|---|---|---|
| 1 | `01-ilot-deux-tabourets.png` | Refaite une fois. 1er essai (`_travail/01-ilot-deux-tabourets-essai1-rejete.png`) : prise allemande (griffes de terre en haut et en bas, point central). 2e essai (phrase de prise durcie) : broche de terre en laiton bien en haut, mais un point entre les trous, un petit trait dessous et deux encoches sur les côtés. Ces quatre marques sont effacées en PIL par `_travail/prise_nettoyage.py` (teinte de la face voisine, rien d'autre ne bouge ; avant retouche : `_travail/01-ilot-deux-tabourets-avant-retouche.png`). Résultat : prise française, deux trous et la broche en haut. Deux tabourets entiers devant l'îlot en noyer à plan en travertin, environ 69 % de la largeur. Bol et torchon sur l'îlot, bols et planche sur le plan arrière, dalles de travertin. Aucune fenêtre, aucune personne, aucune nourriture. Produit fidèle : assise ronde tressée, X avec rivets, deux repose-pieds, coude des pieds, embouts noirs. |
| 2 | `02-fond-blanc-deux-angles.png` | Fond blanc ; à gauche de trois-quarts (X et rivet bien lisibles), à droite presque de face (deux barres à deux hauteurs). 70 % de la hauteur. |
| 3 | `03-cotes.png` | `_travail/cotes.py` sur `_travail/03-cotes-base.png`, coordonnées mesurées par balayage. Cotes tracées : hauteur d'assise 80 cm (= hauteur totale), 32,5 cm au sol entre les bords extérieurs des pieds avant. Pas tracés : la profondeur (29 cm), illisible de face ; le diamètre de l'assise, que le fournisseur ne donne pas (et jamais de « Ø ») ; la hauteur des repose-pieds, pas donnée. |
| 4 | `04-macro-rotin.png` | Refaite une fois. 1er essai (`_travail/04-macro-rotin-essai1-rejete.png`) : tressage juste, mais le bord de l'assise était lisse, strié dans sa longueur, alors que le vrai est cerclé de bandes verticales. 2e essai (bandes perpendiculaires au bord décrites) : tressage effet rotin marron foncé, bord arrondi en diagonale cerclé de bandes verticales, comme `galerie/06`. |
| 5 | `05-guide-hauteurs.png` | `_travail/guide_hauteurs.py`. Un seul panneau recentré : table haute, plan de 105 à 110 cm, assise 80 cm, 25 à 30 cm d'écart. Silhouette tirée de `06-profil.png` par seuil : le X reste ajouré. |
| 6 | `06-profil.png` | Refaite une fois. 1er essai (`_travail/06-profil-essai1-rejete.png`) : trop trapu (hauteur = 2,1 fois l'assise, pieds très écartés au sol). 2e essai (proportions de la photo 1 imposées) : profil strict élancé (2,5 fois l'assise), assise vue par la tranche, X avec rivet au croisement vers 53 cm, barres vues en bout, embouts noirs. 85 % de la hauteur, gardé tel quel. |
| 7 | `07-gros-plan-assise.png` | Refaite une fois. 1er essai (`_travail/07-gros-plan-assise-essai1-rejete.png`) : tubes trop gros et pieds croisés juste sous l'assise (vers 10 cm au lieu de 28). 2e essai (croisement hors du cadre demandé) : assise tressée, poignée découpée, bord cerclé, haut de deux pieds droits et fins ; coupé à droite. |
| 8 | `08-face.png` | Face stricte, symétrique : deux barres à deux hauteurs, rivets, pieds écartés sous les barres, poignée au fond de l'assise. Marges remises. |
| 9 | `09-vue-plongeante.png` | Face légèrement plongeante, tournée un peu à droite : dessus tressé de l'assise et poignée, X étroit avec rivets, deux barres, embouts. Marges remises. |
| 10 | `10-gros-plan-repose-pieds.png` | Gros plan de trois-quarts : rivets du croisement en haut, deux repose-pieds, coude des pieds, embouts noirs ; un pied coupé par le bord gauche. |
| 11 | `11-trois-quarts-avant.png` | Trois-quarts avant, tourné à gauche (miroir de la photo 1). Marges remises. |
| 12 | `12-situation.png` | Refaite une fois, puis prise remplacée. 1er essai (`_travail/12-situation-essai1-rejete.png`) : prise allemande, et le 2e tabouret était au-delà du bout de l'îlot, au milieu de la pièce. 2e essai (2e tabouret contre l'îlot imposé) : un tabouret de trois-quarts sous le plan, le second plus loin contre la même façade. Mais la prise portait encore trois points (haut, centre, bas). Deux essais ratés sur la prise : brief § 5, la prise seule est remplacée en PIL par celle de l'image 1 (même décor, même crédence en travertin), avec `_travail/prise_francaise.py` (avant : `_travail/12-situation-avant-prise.png`). Aucun texte. |

**Avis (image 12) : pas de carte.** `avis.json` ne contient qu'un avis (n° 1, 5 étoiles, 10 oct. 2026), une note sans texte ni photo. Les trois avis « similaires » ont été écartés à la capture, car ils viennent d'autres fiches. Il n'existe donc aucun avis qui convient : pas de carte, et l'image 12 devient une 2e photo en situation, sans aucun texte (brief § 3, consigne de Raji du 17-11).

## En ligne sur Shopify (2026-11-18)

Ces 12 images remplacent les 9 du v1 sur `tabouret-de-bar-pliant-effet-rotin-marron-80-cm-lot-de-2` (`gid://shopify/Product/16371600851269`, ACTIVE). Le v1 contenait en image 9 une carte « avis client, tabouret de bar velours marron », qui ne parlait pas de ce modèle : elle disparaît avec lui.
- Sauvegarde des 9 médias du v1 (identifiants, textes alternatifs, URL) avant l'envoi : `sauvegarde-produit/tabouret-pliant-effet-rotin-marron-80-cm-v1-medias.json`, dans le dossier temporaire de la session du lot.
- Envoi en JPEG qualité 86, nommés `tabouret-de-bar-pliant-effet-rotin-marron-80-cm-lot-de-2-<NN-nom>.jpg`, par `carrousel_un.py`.
- Ordre de l'opération : nouvelles images ajoutées, attente qu'elles soient prêtes (12 READY), puis retrait des 9 anciennes (aucune erreur).
- Vérifié sur la boutique (`/products/tabouret-de-bar-pliant-effet-rotin-marron-80-cm-lot-de-2.json`) : 12 images. Premier texte alternatif : « Deux tabourets de bar pliants effet rotin marron devant un îlot en noyer à plan en travertin, cuisine en bois à la lumière du soir ».
- Les textes alternatifs sont dans la clé `alts` de `fiches-produits/tabouret-pliant-effet-rotin-marron-80-cm.json`, qui pointe désormais vers ce dossier (`carrousel`).

Les 2 copies de ce produit (`tabouret-pliant-effet-rotin-marron-80-cm--marron` et `--rotin`, registre `fiches-produits/_copies.md`) gardent le v1 pour l'instant.

Planche : `planche-contact.jpg`.
