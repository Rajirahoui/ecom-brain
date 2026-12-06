---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar en velours côtelé taupe (brun grisé moyen, grosses côtes) : coque enveloppante à demi-accoudoirs, côtes verticales sur le dossier qui suivent la courbe des accoudoirs, coussin d'assise séparé aux côtes transversales ; quatre pieds fuselés en métal noir mat, cadre repose-pieds carré noir ; assise fixe à 65 cm, hauteur totale 92 cm, 44 x 46 cm au sol — lot de 4 à monter"
fournisseur: "Temu 609210154753587"
created: 2026-12-06
statut: carrousel prêt (2026-12-06), fait sur le PC
---

# Carrousel v2 — Tabouret de bar velours côtelé taupe, demi-accoudoirs, 65 cm

Nouveau produit N178 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` (`scratchpad 888034603823/cfg_n178.py`, structure reprise du N137 (même modèle en velours uni jaune, bleu et gris, 65 cm, vrai dos), produit réécrit) ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D18, îlot blanc mat à plan en marbre noir veiné d'or, meubles blancs, crédence en marbre noir, sol en pierre calcaire claire. Le taupe et le noir ressortent.
- Pichet en céramique blanche avec des branches d'olivier, planche ronde en chêne clair vide.

**Références** :
- 1 : `galerie/03`, trois-quarts sur fond blanc ;
- 2 : `galerie/02`, les quatre ;
- 3 : `galerie/04`, face ;
- 4 : `galerie/05`, trois-quarts arrière (vrai dos) ;
- 5 : `galerie/06`, schéma coté (92, 44 x 46) ;
- 6 : `galerie/03` recadrée (180,0,700,330), les côtes (macro).

**Cas particuliers :**
- **Même modèle** que le B8 et le N137 (velours uni) : ici en velours côtelé taupe, une seule couleur.
- **Vrai dos** : image 9 = dos, image 10 = gros plan du dos.
- **Image 8** : l'ombre de sol coupée par la réduction des marges faisait une bande grise à bord net entre les pieds ; bande remise en blanc, ombres des patins gardées.
- **Hauteur** : Un panneau, îlot de cuisine (plan de 90 à 95 cm), avec la phrase « Assise fixe à 65 cm : pour un plan de 90 à 95 cm. » Script repris du N137 ; sol y = 1210, assise y = 333, graines 640,650 et 640,1050.
- **Cotes :** du fournisseur. `../_outils/cotes_v2.py trace _travail/03-cotes-base.png 03-cotes.png 1093 430 "v:92 cm:140:535:1010" "v:65 cm:425:790:880"`.
- **Avis** : aucun avis sur l'annonce. L'image 12 est une situation.
- **Marque** de l'annonce : jamais citée.

**Moteur :** Codex compte 1, le 06-12 (11 images du premier coup), synchro git en pause pendant la génération, bac à sable Windows « unelevated ».

**Retouches :**
- Image 1 : prise déjà française (terre en haut), laissée telle quelle. Image 12 (prise à quatre trous) : plaque française greffée (`../_outils/prise_greffe.py --teinte`, plaque source 109,384,167,446 ; boîte 66,77,112,135), puis un flou de 0,8. Avant : `_travail/12-situation-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % par `scratchpad 888034603823/marges_doux.py` : même réduction que `_travail/marges.py`, mais les blancs passent à 255 par une rampe douce (220 à 250) au lieu du seuil net à 240, qui laissait un liseré gris à bord dur autour du socle. Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle aux photos du fournisseur :
- velours côtelé taupe à grosses côtes, coque à demi-accoudoirs aux côtes verticales, coussin d'assise aux côtes transversales ;
- quatre pieds fuselés noirs, cadre repose-pieds carré noir ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.
