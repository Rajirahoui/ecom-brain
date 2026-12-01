---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar en bois d'hévéa massif, finition naturelle claire, haut dossier à barreaux verticaux, coussin beige, assise fixe à 60 cm, hauteur totale 107 cm — lot de 2"
fournisseur: "Temu 607043914143340"
created: 2026-11-25
statut: carrousel prêt (2026-12-02), fait sur le PC
---

# Carrousel v2 — Tabouret de bar en hévéa clair, dossier à barreaux, 60 cm

Nouveau produit N110 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` (`scratchpad/cfg_n110.py`) ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D21, meubles vert forêt laqués, crédence en marbre clair, îlot à tasseaux de chêne et plan en pierre pâle. Le bois clair et le beige ressortent.
- Pichet en céramique blanche avec des tulipes blanches, planche ronde en noyer vide.

**Références** :
- 1 : `galerie/04` recadrée, deux tabourets sur fond blanc, encarts retirés ;
- 2 : `galerie/05` recadrée, deux tabourets sur fond blanc ;
- 3 : `galerie/07`, dessin au trait coté (forme) ;
- 5 : `galerie/07`, cotes : 60 cm, 107 cm, dossier 47, 52,5 x 48 au sol ;
- 6 : `galerie/05` recadrée, veinage, coussin et barreaux de près (macro).

**Cas particuliers :**
- **Photos du fournisseur** d'aspect image de synthèse, plusieurs avec des personnes : celles-là n'ont pas servi. Teinte du bois à vérifier à réception (voir la fiche, `a_valider`).
- **Pliage** : une photo du fournisseur montre le tabouret replié. Jamais montré ni décrit.
- **Pas de vraie vue de dos** : image 9 = trois-quarts droite, image 10 = gros plan du piètement.
- **Hauteur fixe** : un panneau Îlot de cuisine (plan de 85 à 90 cm, fiche) avec la phrase « Assise fixe à 60 cm : pour un plan de 85 à 90 cm. » Script repris du pliant bambou 61 cm (bois clair), passé à 60 cm, `_travail/guide_hauteurs.py`.
- **Cotes :** 107 cm (hauteur totale) et 60 cm (assise), du fournisseur.
- **Avis** : aucun avis sur la fiche Temu. L'image 12 est une situation.
- **Marque** de l'annonce : jamais citée.

**Moteur :** Codex. Images 1 à 9 le 25-11 au soir ; 10, 11 et 12 le 02-12 (compte 1), les deux comptes ayant atteint leur limite hebdomadaire entre-temps. L'image 12 a été reprise dans `generated_images` (Codex bloqué après l'avoir faite).

**Retouches :**
- Prise de l'image 1 (prise allemande à clips) : une plaque française a été greffée avec `../_outils/prise_greffe.py`, boîte 1113,68,1174,131. Avant : `_travail/01-ilot-deux-tabourets-avant-prise.png`.
- Prise de l'image 12 (même défaut) : même greffe avec `--teinte`, boîte 1161,48,1218,109, puis un flou de 0,8. Avant : `_travail/12-situation-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`). Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle aux photos du fournisseur :
- bois d'hévéa clair, haut dossier à sept barreaux sous une traverse cintrée ;
- assise carrée avec coussin beige ;
- quatre pieds de section carrée, traverses basses, repose-pieds devant ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.
