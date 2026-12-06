---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar en velours vieux rose : coque d'une pièce matelassée en carrés (dossier bas de 26 cm, trois colonnes sur deux rangées ; assise de 40 x 37 cm en trois par trois), dos lisse, vérin, levier, repose-pieds en boucle et socle rond de 39 cm noirs mats, assise réglable de 62 à 83 cm, hauteur totale 85 à 106 cm — lot de 4"
fournisseur: "Temu 603841428834512"
created: 2026-12-06
statut: carrousel prêt (2026-12-06), fait sur le PC
---

# Carrousel v2 — Tabouret de bar rose en velours matelassé, réglable

Nouveau produit N184 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` (`scratchpad 888034603823/cfg_n184.py`, structure reprise du velours jaune `tabouret-velours-jaune-capitonne-reglable` (même modèle, mêmes cotes) ; guide du jaune, produit réécrit) ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D1, cuisine sauge : îlot à façade vert sauge et plan épais en chêne massif, meubles bas sauge à boutons laiton, crédence en zellige blanc, longue étagère en chêne, parquet en chêne clair. Le rose et le noir ressortent.
- Pichet en céramique crème avec quelques branches d'olivier, planche ronde en chêne clair vide.

**Références** :
- 1 : `galerie/05`, trois-quarts rapproché d'un seul tabouret (le lot de 4 en quinconce de `galerie/01` n'est pas en référence 1, sinon l'image des cotes montre le groupe) ;
- 2 : `galerie/02`, de face ;
- 3 : `galerie/03`, de profil ;
- 4 : `galerie/04`, vraie vue de dos ;
- 5 : `galerie/07`, schéma coté ;
- 6 : `galerie/05` recadrée (200,150,1400,1000), le matelassage (macro) ;
- 7 : `galerie/06`, repose-pieds de près ; 8 : `galerie/01`, le lot de 4 (gardées).

**Cas particuliers :**
- **Pivot** annoncé : jamais montré ni décrit (règle de Raji).
- **Même modèle que le velours jaune** (`tabouret-velours-jaune-capitonne-reglable`) : mêmes cotes, configuration et guide repris.
- **Vrai dos** : image 9 = dos, image 10 = gros plan du dos.
- **Nom de modèle** de l'annonce : jamais cité.
- **Hauteur** : Deux panneaux, îlot (plan d'environ 90 cm, assise 62 à 65 cm) et table haute (plan d'environ 105 cm, assise 75 à 80 cm), avec la phrase « Ce tabouret se règle de 62 à 83 cm : il convient aux deux. » Script repris du velours jaune, constantes reprises sur `_travail/06-profil-brut.png` (échelle sur le socle de 39 cm).
- **Cotes :** du fournisseur. `../_outils/cotes_v2.py trace _travail/03-cotes-base.png 03-cotes.png 1093 580 "v:85 à 106 cm:167:555:1000" "v:62 à 83 cm:455:720:880"`.
- **Avis** : aucun avis sur l'annonce. L'image 12 est une situation.
- **Marque** de l'annonce : jamais citée.

**Moteur :** Codex le 06-12 : le compte 1 au quota (trois refus en 10 s), bascule automatique sur le compte 2, qui a fait les 11 images du premier coup. Synchro git en pause pendant la génération, bac à sable Windows « unelevated ».

**Retouches :**
- Images 1 et 12 (prises à clips, point entre les trous) : plaques françaises greffées (`../_outils/prise_greffe.py --teinte`, plaque source 109,384,167,446 ; boîtes 38,257,92,310 et 216,173,256,213), puis un flou de 0,8. Avant : `_travail/*-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % par `scratchpad 888034603823/marges_doux.py` : même réduction que `_travail/marges.py`, mais les blancs passent à 255 par une rampe douce (220 à 250) au lieu du seuil net à 240, qui laissait un liseré gris à bord dur autour du socle. Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle aux photos du fournisseur :
- velours vieux rose satiné, coque d'une pièce matelassée en carrés (3 x 2 au dossier, 3 x 3 à l'assise), dos lisse ;
- vérin, levier, repose-pieds en boucle et socle rond noirs mats ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.
