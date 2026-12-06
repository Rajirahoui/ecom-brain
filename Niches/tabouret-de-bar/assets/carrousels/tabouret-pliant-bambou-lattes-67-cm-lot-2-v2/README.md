---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar pliant en tiges de bambou naturel : dossier à quatre barreaux horizontaux entre deux montants, assise en fines cannes de bambou dans un cadre de grosses tiges (double tige à l'avant), piètement croisé en X, plateau repose-pieds en petites tiges, traverse basse ; assise fixe à 67 cm, hauteur totale 97 cm, assise de 34 cm de large, 40 x 57,5 cm — lot de 2"
fournisseur: "Temu 607593703513613"
created: 2026-12-06
statut: carrousel prêt (2026-12-06), fait sur le PC
---

# Carrousel v2 — Tabouret de bar pliant en bambou, 67 cm

Nouveau produit N194 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` (`scratchpad 888034603823/cfg_n194.py`, structure reprise du N57 `tabouret-pliant-teck-dossier-76-cm` (structure : pliant à dossier, piètement en X) ; produit, vues, matière et décor réécrits ; guide du N57, produit réécrit) ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D20, bleu nuit et marbre blanc : îlot peint en bleu nuit à épais plan en marbre blanc veiné, meubles et crédence blancs en marbre, parquet de noyer en chevrons. Le bambou miel ressort.
- Vase en céramique blanche mate avec quelques tulipes blanches, planche ronde en noyer vide.

**Références** :
- 1 : `galerie/02` (rendu sur fond blanc avec quatre encadrés), le tabouret du centre seul, traits de renvoi et points effacés (`ref_n194.py` : masque des pixels gris peu saturés, inpainting, traînées blanchies) ;
- 2 : `galerie/02` recadrée (745,595,925,872), le petit tabouret de l'encadré bas droit, de trois-quarts gauche ;
- 3 : `galerie/02` recadrée (30,598,310,870), le dossier de près ;
- 5 : `galerie/07`, schéma de cotes (97 cm au total, 67 cm d'assise, 34 cm de large, 40 x 57,5 cm) ;
- 6 : `galerie/02` recadrée (30,62,312,338), les cannes de l'assise (macro) ; 7 : l'encadré de l'articulation (gardé).

**Cas particuliers :**
- **Autre modèle que `tabouret-pliant-bambou-61-cm`** (assise ronde, 61 cm) : pas un doublon.
- **Photos avec des personnes** (galerie/01, 03 à 06) : écartées ; seul le rendu sur fond blanc de galerie/02 et le schéma servent.
- **Pas de vue de dos** : image 9 = trois-quarts droite, retournée en miroir (Codex l'avait faite sous le même angle que l'image 11 ; produit symétrique ; avant : `_travail/09-trois-quarts-droite-avant-miroir.png`), image 10 = piètement et plateau repose-pieds.
- **Proportions** : Codex a fait le dossier un peu haut ; le guide se cale sur le haut de l'assise mesuré, pas sur l'échelle de la hauteur totale.
- **Textes anglais** des photos et **nom de marque** de l'annonce : jamais cités.
- **Hauteur** : Un panneau, îlot (plan de 90 à 95 cm, fiche ; assise fixe de 67 cm), avec la phrase « Assise fixe à 67 cm : pour un plan de 90 à 95 cm. » Script repris du N57, lancé avec SOL = 1205 et SEAT = 452 (haut de l'assise mesuré sur le profil), graines 627,652 (sous l'assise), 614,865 (sous le croisement), 627,990 (entre le plateau et la traverse basse) et 627,1116 (sous la traverse).
- **Cotes :** du fournisseur. `../_outils/cotes_v2.py trace _travail/03-cotes-base.png 03-cotes.png 1094 380 "v:97 cm:172:500:1010" "v:67 cm:488:680:880"`.
- **Avis** : aucun avis sur l'annonce. L'image 12 est une situation.
- **Marque** de l'annonce : jamais citée.

**Moteur :** Codex le 06-12 : le compte 1 au quota, bascule automatique sur le compte 2, qui a fait les 11 images du premier coup. Synchro git en pause pendant la génération, bac à sable Windows « unelevated ».

**Retouches :**
- Image 12 (prise à quatre trous) : plaque française greffée (`../_outils/prise_greffe.py --teinte`, plaque source 109,384,167,446 ; boîte 59,116,117,173), puis un flou de 0,8. Avant : `_travail/12-situation-avant-prise.png`. Image 1 : prise déjà française.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % par `scratchpad 888034603823/marges_doux.py` : même réduction que `_travail/marges.py`, mais les blancs passent à 255 par une rampe douce (220 à 250) au lieu du seuil net à 240, qui laissait un liseré gris à bord dur autour du socle. Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle aux photos du fournisseur :
- tiges de bambou naturel couleur paille miel, nœuds plus foncés, extrémités coupées visibles ;
- dossier à quatre barreaux, assise en cannes avec double tige à l'avant, piètement croisé en X, plateau repose-pieds, traverse basse ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.
