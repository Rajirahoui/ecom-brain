---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar en velours rose poudré : coque enveloppante capitonnée à boutons avec accoudoirs (dossier 27 cm, accoudoirs à 18 cm), dos lisse à passepoil, assise 36 x 42 cm, quatre pieds fuselés en métal noir, repose-pieds en cadre carré, assise fixe à 67 cm, hauteur totale 93,5 cm, 54 x 57,5 cm — lot de 2"
fournisseur: "Temu 604116306733264"
created: 2026-12-06
statut: carrousel prêt (2026-12-06), fait sur le PC
---

# Carrousel v2 — Tabouret de bar rose en velours capitonné, 67 cm

Nouveau produit N183 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` (`scratchpad 888034603823/cfg_n183.py`, structure reprise du N66 (même modèle en tissu bleu, mêmes cotes) ; guide du N66, produit réécrit) ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D4, coin bar bohème : longue table haute en pin sur tréteaux contre un mur blanc, niche arrondie à étagères (céramiques crème, livres), suspension en rotin, parquet en chêne clair. Le rose et le noir ressortent.
- Petit vase en grès avec quelques tiges de pampa séchées, tasse en céramique crème.

**Références** :
- 1 : `galerie/01`, deux tabourets sur fond blanc ;
- 2 : `galerie/02` recadrée (1000,380,1780,1680), le profil du schéma ;
- 3 : `galerie/04`, capitonnage de près ;
- 4 : `galerie/03`, vraie vue de dos ;
- 5 : `galerie/02`, schéma coté ;
- 6 : `galerie/05`, bord de la coque et haut du pied (macro).

**Cas particuliers :**
- **Même modèle que le N66** (tissu bleu, `tabouret-tissu-bleu-matelasse-accoudoirs-67-cm`) : mêmes cotes, configuration et guide repris.
- **Plan conseillé** : 95 à 100 cm, comme la fiche du rose (le N66 dit 90 à 95 cm).
- **Vrai dos** : image 9 = dos, image 10 = gros plan du dos.
- **Nom de modèle** de l'annonce : jamais cité.
- **Hauteur** : Un panneau, îlot (plan de 95 à 100 cm, assise fixe de 67 cm), avec la phrase « Assise fixe à 67 cm : pour un plan de 95 à 100 cm. » Script repris du N66, lancé avec SOL = 1219 et SEAT = 368 (échelle de la fiche : 93,5 cm du sol au haut du dossier), graines 650,700 et 640,1100 ; seuil des pieds noirs près du sol relevé de 90 à 150 (reflet gris sur le pied gauche).
- **Cotes :** du fournisseur. `../_outils/cotes_v2.py trace _travail/03-cotes-base.png 03-cotes.png 1118 365 "v:93,5 cm:135:515:1000" "v:67 cm:445:790:880"`.
- **Avis** : aucun avis sur l'annonce. L'image 12 est une situation.
- **Marque** de l'annonce : jamais citée.

**Moteur :** Codex le 06-12 : le compte 1 au quota (trois refus en 13 s), bascule automatique sur le compte 2, qui a fait les 11 images du premier coup. Synchro git en pause pendant la génération, bac à sable Windows « unelevated ».

**Retouches :**
- Image 12 (prise allemande) : plaque française greffée (`../_outils/prise_greffe.py --teinte`, plaque source 109,384,167,446 ; boîte 1104,204,1182,284), puis un flou de 0,8. Avant : `_travail/12-situation-avant-prise.png`. Image 1 : prise déjà française.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % par `scratchpad 888034603823/marges_doux.py` : même réduction que `_travail/marges.py`, mais les blancs passent à 255 par une rampe douce (220 à 250) au lieu du seuil net à 240, qui laissait un liseré gris à bord dur autour du socle. Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle aux photos du fournisseur :
- velours rose poudré satiné, coque enveloppante capitonnée à boutons avec accoudoirs, passepoil, dos lisse ;
- quatre pieds fuselés noirs à bague, repose-pieds carré noir ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.
