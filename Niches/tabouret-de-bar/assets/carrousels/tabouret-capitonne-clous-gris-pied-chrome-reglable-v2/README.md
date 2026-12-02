---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar réglable en velours gris, dossier à oreilles capitonné à boutons et bordé de clous argentés, vérin, repose-pieds en T et socle rond chromés, assise de 63 à 84 cm, hauteur totale 95 à 116 cm — lot de 2"
fournisseur: "Temu 603519037891935"
created: 2026-12-02
statut: carrousel prêt (2026-12-02), fait sur le PC
---

# Carrousel v2 — Tabouret de bar gris capitonné à clous, pied chromé, réglable

Nouveau produit N117 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` (`scratchpad/cfg_n116.py` / `cfg_n117.py`) ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D2, îlot à tasseaux de noyer et plan épais en travertin, mur en enduit beige à la chaux, grandes dalles beige, lumière rasante. Le gris et le chrome ressortent.
- Pichet en céramique blanche avec des herbes de la pampa séchées, planche ronde en noyer vide.

**Références** :
- 1 : `galerie/06`, deux tabourets gris devant un îlot (couleur et forme, décor ignoré) ;
- 2 : bleu `../temu-603490046850420/galerie/07`, trois-quarts sur fond blanc (forme seulement, même modèle) ;
- 3 : `galerie/01`, deux tabourets gris, de face et de trois-quarts ;
- 4 : `galerie/04` recadrée, un tabouret gris vu de dos (vrai dos) ;
- 5 : bleu `galerie/05`, cotes : 95 à 116 cm, 63 à 84 cm, assise 46 x 43,5, socle 45 cm ;
- 6 : `galerie/06` recadrée sur le dossier capitonné gris (macro).

**Cas particuliers :**
- **Photos du gris** : seulement en cuisine. La couleur vient d'elles, la forme des vues sur fond blanc du bleu (N116, même modèle, autre vendeur).
- **Seul avis** du gris : 5 étoiles, en italien (« bellissimi comodi meglio che in foto »). Pas de carte d'avis, comme le N92 (avis allemand).
- **Pivot** : jamais montré ni décrit (règle de Raji).
- **Vraie vue de dos** : image 9 = dos, image 10 = gros plan du dos.
- **Hauteur réglable** : deux panneaux, Îlot (plan d'environ 90 cm, « 63 à 65 cm ») et Table haute (plan d'environ 105 cm, « 75 à 80 cm »), phrase « Ce tabouret se règle de 63 à 84 cm : il convient aux deux. » Script repris du N77 (réglable, socle chromé), `_travail/guide_hauteurs.py`, constantes reprises sur le profil : Sol y = 1200, assise y = 385, socle x 370 à 890 (11,56 px/cm), colonne nue 625-765 et 870-1070, repose-pieds en T 768-850. Le repose-pieds est sur le fourreau : la colonne est raccourcie ou rallongée au-dessus de lui.
- **Cotes :** « 95 à 116 cm » (hauteur totale), « 63 à 84 cm » (assise) et « 45 cm » (socle), du fournisseur. `../_outils/cotes_v2.py trace _travail/03-cotes-base.png 03-cotes.png 1112 670 "v:95 à 116 cm:166:530:1010" "v:63 à 84 cm:522:720:880" "h:45 cm:254:655:1170"`.
- **Avis** : pas de carte d'avis. L'image 12 est une situation.
- **Marque** de l'annonce : jamais citée.

**Moteur :** Codex compte 1, le 02-12, avec la synchro git en pause pendant la génération (`scratchpad/gen.sh`).

**Retouches :**
- Prises des images 1 et 12 (prises allemandes à clips) : une plaque française a été greffée avec `../_outils/prise_greffe.py --teinte`, boîtes 1124,151,1188,215 et 1040,66,1095,118, puis un flou de 0,8. Avant : `_travail/*-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`). Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle aux photos du fournisseur :
- velours gris, dossier à oreilles capitonné à boutons en losanges, rangée de clous argentés sur le dossier et autour de l'assise, dos lisse ;
- vérin, levier, repose-pieds en T et socle rond chromés ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.
