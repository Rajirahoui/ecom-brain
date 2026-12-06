---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar en bouclette moutarde : dossier bas cintré (56 cm de large) en bandes rembourrées tressées, tenu par un fin cadre noir à rivets, vide entre dossier et assise ; dos lisse barré d'une fine bande noire ; assise ronde épaisse (44 cm) ; quatre pieds fuselés en métal noir, repose-pieds carré à 30 cm ; assise fixe à 76 cm, hauteur totale 98 cm — lot de 2"
fournisseur: "Temu 606239882852121"
created: 2026-12-06
statut: carrousel prêt (2026-12-06), fait sur le PC
---

# Carrousel v2 — Tabouret de bar moutarde à dossier tressé, 76 cm

Nouveau produit N185 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` (`scratchpad 888034603823/cfg_n185.py`, structure reprise du N183 (structure : assise fixe, pieds fuselés noirs, repose-pieds carré) ; produit, vues, matière et décor réécrits ; guide du N183, produit réécrit) ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D15, cuisine taupe et cave à vin : îlot gris chaud à plan en pierre claire, meubles hauts taupe à poignées noires, vitrine éclairée à verres, parquet en chêne clair. Le moutarde et le noir ressortent sur le gris.
- Pichet en grès avec quelques herbes sèches, deux tasses en céramique crème vides.

**Références** :
- 1 : `galerie/04`, deux tabourets de trois-quarts ;
- 2 : `galerie/01`, deux tabourets de face ;
- 3 et 4 : `galerie/02` recadrée (420,0,800,760), le tabouret de droite vu de dos à trois-quarts ;
- 5 : `galerie/08`, cotes (98, 76, 56, 44, 30) ;
- 6 : `galerie/04` recadrée (40,40,440,360), le tressage (macro).

**Cas particuliers :**
- **Toutes les photos du fournisseur sont en situation** (cheminée, textes allemands sur 08 à 11) : consigne « ignorer le décor » dans chaque prompt.
- **Pas de vrai profil** chez le fournisseur : profil généré d'après les trois-quarts, deux pieds visibles.
- **Dos** vu de trois-quarts seulement (`galerie/02`) : image 9 = dos, image 10 = gros plan du dos.
- **Matière** : la fiche dit velours, les photos montrent une bouclette ; on suit les photos.
- **Nom de modèle** de l'annonce : jamais cité.
- **Hauteur** : Un panneau, table haute (plan de 100 à 105 cm, assise fixe de 76 cm), avec la phrase « Assise fixe à 76 cm : pour un plan de 100 à 105 cm. » Script repris du N183, lancé avec SOL = 1204 et SEAT = 324 (échelle de la fiche : 98 cm du sol au haut du dossier), graines 630,700 et 630,1100.
- **Cotes :** du fournisseur. `../_outils/cotes_v2.py trace _travail/03-cotes-base.png 03-cotes.png 1082 398 "v:98 cm:189:380:1000" "v:76 cm:386:690:880"`.
- **Avis** : aucun avis sur l'annonce. L'image 12 est une situation.
- **Marque** de l'annonce : jamais citée.

**Moteur :** Codex le 06-12 : le compte 1 au quota (trois refus en 10 s), bascule automatique sur le compte 2, qui a fait les 11 images du premier coup. Synchro git en pause pendant la génération, bac à sable Windows « unelevated ».

**Retouches :**
- Images 1 et 12 (prises allemandes à clips) : plaques françaises greffées (`../_outils/prise_greffe.py --teinte`, plaque source 109,384,167,446 ; boîtes 324,248,364,287 et 81,152,128,199), puis un flou de 0,8. Avant : `_travail/*-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % par `scratchpad 888034603823/marges_doux.py` : même réduction que `_travail/marges.py`, mais les blancs passent à 255 par une rampe douce (220 à 250) au lieu du seuil net à 240, qui laissait un liseré gris à bord dur autour du socle. Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle aux photos du fournisseur :
- bouclette moutarde ocre, bandes rembourrées tressées dans un fin cadre noir à rivets, vide au-dessus de l'assise, dos lisse barré de noir ;
- assise ronde épaisse, quatre pieds fuselés noirs, repose-pieds carré noir ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.
