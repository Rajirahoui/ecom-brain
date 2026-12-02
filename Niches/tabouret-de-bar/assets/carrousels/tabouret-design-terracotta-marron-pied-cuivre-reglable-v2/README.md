---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar design réglable : coque en similicuir caramel, galette ronde en pied-de-poule terracotta et beige, vérin, repose-pieds en T et socle rond finition cuivre rose, assise de 55 à 82 cm, hauteur totale 79 à 107 cm — à l'unité"
fournisseur: "Temu 604309580295055"
created: 2026-12-02
statut: carrousel prêt (2026-12-02), fait sur le PC
---

# Carrousel v2 — Tabouret de bar design terracotta et marron, pied cuivre, réglable

Nouveau produit N119 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` (`scratchpad/cfg_n119.py`) ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D18, îlot blanc mat à plan et crédence en marbre noir veiné d'or, meubles blancs, sol clair. Le caramel, le terracotta et le cuivre ressortent.
- Pichet en céramique blanche avec des herbes de la pampa séchées, planche ronde en chêne clair vide.

**Références** (photos de 1920 px ramenées à 1000) :
- 1 : `detail/01`, trois-quarts sur fond blanc ;
- 2 : `detail/02`, de face ;
- 3 : `detail/07`, trois-quarts vu d'un peu plus haut ;
- 4 : `detail/08`, trois-quarts arrière (vrai dos) ;
- 5 : `detail/09`, cotes : 55-82, 79-107, assise 45 x 39, dossier 25, socle 42, repose-pieds 10-37 ;
- 6 : `detail/05`, coque et galette de près (macro).

**Cas particuliers :**
- **Marque** : produit d'une marque de mobilier espagnole ; nom et référence jamais cités.
- **Prix** fournisseur élevé (246 € pièce) : à valider par Raji (voir la fiche, `a_valider`).
- **Pivot** : jamais montré ni décrit (règle de Raji).
- **Vraie vue de dos** : image 9 = dos, image 10 = gros plan du dos.
- **Hauteur réglable** : deux panneaux, Îlot (plan d'environ 90 cm, « 60 à 65 cm ») et Table haute (plan d'environ 105 cm, « 75 à 80 cm »), phrase « Ce tabouret se règle de 55 à 82 cm : il convient aux deux. » Script repris du N116, `_travail/guide_hauteurs.py`, constantes reprises sur le profil : sol y = 1165, galette y = 338, socle x 380 à 870 (11,67 px/cm), colonne nue 905-1100 sous le repose-pieds. Le repose-pieds SUIT l'assise (10 à 37 cm du sol) : la colonne est raccourcie ou rallongée sous lui.
- **Cotes :** « 79 à 107 cm » (hauteur totale), « 55 à 82 cm » (assise) et « 42 cm » (socle), du fournisseur. `../_outils/cotes_v2.py trace _travail/03-cotes-base.png 03-cotes.png 1094 750 "v:79 à 107 cm:167:570:1010" "v:55 à 82 cm:404:760:880" "h:42 cm:348:736:1150"`.
- **Avis** : aucun avis sur la fiche Temu. L'image 12 est une situation.

**Moteur :** Codex le 02-12 (compte 1 limité à 1 h, le compte 2 a pris le relais), synchro git en pause pendant la génération.

**Retouches :**
- Prises des images 1 et 12 (prises allemandes à clips) : une plaque française a été greffée avec `../_outils/prise_greffe.py --teinte`, boîtes 1130,261,1181,313 et 1166,100,1217,150, puis un flou de 0,8. Avant : `_travail/*-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`). Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle aux photos du fournisseur :
- coque en similicuir caramel à dossier évasé, galette ronde en pied-de-poule terracotta et beige, passepoil ;
- vérin, levier, repose-pieds en T et socle rond finition cuivre rose ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.
