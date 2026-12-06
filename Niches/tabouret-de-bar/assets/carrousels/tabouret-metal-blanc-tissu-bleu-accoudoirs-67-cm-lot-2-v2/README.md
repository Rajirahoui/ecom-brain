---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar en métal blanc et tissu bleu gris : dossier bandeau rembourré (51 cm) posé sur un arceau blanc en fer à cheval qui forme aussi les deux accoudoirs, fins barreaux verticaux blancs, assise ronde rembourrée de 44 cm sur un cerclage blanc, quatre pieds blancs arqués vers l'extérieur à embouts noirs, anneau repose-pieds blanc à 22 cm ; assise fixe à 67 cm, hauteur totale 87 cm, 52 x 51 cm — lot de 2"
fournisseur: "Temu 609316455209557"
created: 2026-12-06
statut: carrousel prêt (2026-12-06), fait sur le PC
---

# Carrousel v2 — Tabouret de bar bleu et blanc à accoudoirs, 67 cm

Nouveau produit N188 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` (`scratchpad 888034603823/cfg_n188.py`, structure reprise du N146 (structure : trois photos, métal, assise fixe, pas de dos) ; produit, vues, matière et décor réécrits ; guide du N186, masque adapté au cadre blanc, produit réécrit) ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D2, tasseaux de noyer et travertin : îlot habillé de tasseaux verticaux de noyer, plan épais en travertin adouci, mur en enduit à la chaux beige, grandes dalles de pierre beige au sol, lumière rasante. Le blanc et le bleu gris ressortent.
- Vase en grès beige avec quelques tulipes blanches, planche ronde en noyer vide.

**Références** :
- 1 : `galerie/02` recadrée (0,40,745,1420), le tabouret de gauche seul ;
- 2 : `galerie/02`, deux tabourets sur fond blanc ;
- 3 : `galerie/03` recadrée (800,260,1420,1200), le profil du schéma ;
- 5 : `galerie/03`, cotes (51, 44, 67, 87, 22, 52 cm) ;
- 6 : `galerie/02` recadrée (60,60,700,520), le tissu de près (macro) ; 7 : `galerie/01`, situation (gardée).

**Cas particuliers :**
- **Trois photos seulement** chez le fournisseur (scène, fond blanc, schéma) : pas de vue de dos ; image 9 = trois-quarts droite, retournée en miroir (Codex l'avait faite sous le même angle que l'image 11 ; produit symétrique ; avant : `_travail/09-trois-quarts-droite-avant-miroir.png`), image 10 = pieds et anneau.
- **Pivot** sous l'assise : jamais montré comme tel ni décrit (règle de Raji) ; le moyeu reste visible comme sur les photos du fournisseur.
- **Plan conseillé** : 89 à 99 cm, donnée du fabricant reprise de la fiche (guide et texte alternatif alignés dessus).
- **Nom de modèle** de l'annonce : jamais cité.
- **Hauteur** : Un panneau, îlot de cuisine (plan de 89 à 99 cm, assise fixe de 67 cm), avec la phrase « Assise fixe à 67 cm : pour un plan de 89 à 99 cm. » Script repris du N186, lancé avec BLANC=1 (cadre blanc sur fond blanc : objet = tout pixel un peu gris ou teinté, ombre au sol écartée sous 236), SOL = 1213 et SEAT = 308 (échelle de la fiche : 87 cm du sol au haut du dossier), graines 580,230 (sous l'accoudoir), 422,220 (entre deux barreaux), 626,760 (sous le moyeu, dans l'arche des pieds) et 626,1040 (sous l'anneau).
- **Cotes :** du fournisseur. `../_outils/cotes_v2.py trace _travail/03-cotes-base.png 03-cotes.png 1112 440 "v:87 cm:144:560:1010" "v:67 cm:367:700:880"`.
- **Avis** : aucun avis sur l'annonce. L'image 12 est une situation.
- **Marque** de l'annonce : jamais citée.

**Moteur :** Codex le 06-12 : le compte 1 au quota, bascule automatique sur le compte 2, qui a fait les 11 images du premier coup. Synchro git en pause pendant la génération, bac à sable Windows « unelevated ».

**Retouches :**
- Image 12 (prise hybride à broche et clips) : plaque française greffée (`../_outils/prise_greffe.py --teinte`, plaque source 109,384,167,446 ; boîte 290,93,349,150), puis un flou de 0,8. Avant : `_travail/12-situation-avant-prise.png`. Image 1 : prise déjà française.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % par `scratchpad 888034603823/marges_doux.py` : même réduction que `_travail/marges.py`, mais les blancs passent à 255 par une rampe douce (220 à 250) au lieu du seuil net à 240, qui laissait un liseré gris à bord dur autour du socle. Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle aux photos du fournisseur :
- métal blanc, tissu bleu gris chiné, dossier bandeau sur arceau en fer à cheval, barreaux verticaux, accoudoirs arrondis, assise ronde sur cerclage ;
- quatre pieds arqués, embouts noirs, anneau repose-pieds ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.
