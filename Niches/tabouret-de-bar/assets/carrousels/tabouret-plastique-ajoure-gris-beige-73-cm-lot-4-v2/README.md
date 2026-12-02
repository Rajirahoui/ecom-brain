---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar à coque moulée d'une pièce en plastique mat, en forme de baquet bas : dossier enveloppant ajouré de trois longues fentes horizontales, quatre pieds fins en métal de la couleur de la coque, cadre repose-pieds, assise fixe à 73,5 cm, hauteur totale 98 cm — lot de 4 : 2 gris clair et 2 beiges"
fournisseur: "Temu 607262554818196"
created: 2026-12-02
statut: carrousel prêt (2026-12-02), fait sur le PC
---

# Carrousel v2 — Tabouret de bar en plastique ajouré, gris clair et beige, 73,5 cm

Nouveau produit N160 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` (`scratchpad/cfg_n160.py`, structure reprise de la coque ajourée moutarde, produit réécrit) ; prompts : `../_outils/carrousel_v2.py`, puis couleur imposée image par image (« COLOURS IN THIS IMAGE ») : 1 = gris clair à gauche, beige à droite ; 2 = beige, gris clair ; 3, 6, 9, 11 = gris clair ; 7, 8, 10 = beige ; 12 = beige, gris clair.

**Décor :** D14, meubles noir mat sans poignées, îlot plaqué noyer à plan noir fin, réglette lumineuse chaude, parquet de chêne. Le gris clair et le beige ressortent.
- Pichet en céramique blanche avec des branches d'olivier, planche ronde en chêne clair vide.

**Références** (1500 px ramenées à 1000) :
- 1 : `galerie/01`, les quatre sur fond blanc ;
- 2 : `galerie/02` recadrée, le schéma (gris) ;
- 3 et 4 : `galerie/03` recadrée, quatre de dos à un bar (décor ignoré) ;
- 5 : `galerie/02`, cotes : 98, 73,5, assise 41 x 38, dossier 27, repose-pieds 32, 48 x 49 ;
- 6 : `galerie/01` recadrée, fentes du dossier (macro).

**Cas particuliers :**
- **Trois photos distinctes** chez le fournisseur (`galerie/04` et `detail/01` = `galerie/01`).
- **Lot mixte** : 2 gris clair et 2 beiges, pieds assortis.
- **Vue de dos** : d'après la scène (`galerie/03`) : image 9 = dos, image 10 = gros plan du dos.
- **Hauteur fixe** : un panneau Îlot de bar (plan de 100 à 105 cm, fiche et schéma) avec la phrase « Assise fixe à 73,5 cm : pour un plan de 100 à 105 cm. » Script repris du rotin naturel haut dossier, `_travail/guide_hauteurs.py`. Sol y = 1170, assise y = 295, seuil 8 (gris clair sur fond blanc), graines 640,500, 640,700, 640,900 et 640,1100.
- **Cotes :** 98 cm (hauteur totale) et 73,5 cm (assise), du schéma du fournisseur. `../_outils/cotes_v2.py trace _travail/03-cotes-base.png 03-cotes.png 1067 760 "v:98 cm:194:660:1010" "v:73,5 cm:412:710:880"`.
- **Avis** : aucun avis sur l'annonce. L'image 12 est une situation.
- **Marque** de l'annonce : jamais citée.

**Moteur :** Codex compte 2 le 02-12, synchro git en pause pendant la génération.

**Retouches :**
- Prises des images 1 et 12 (barre centrale, prise allemande) : une plaque française a été greffée avec `../_outils/prise_greffe.py --teinte` (plaque source 109,384,165,444), boîtes 1107,160,1172,227 et 1160,168,1206,213, puis un flou de 1,4 et de 1,2. Avant : `_travail/*-avant-prise.png`.
- Image de cotes refaite : malgré la consigne « a single stool standing ALONE », la première montrait le lot de quatre (`_travail/_v1-03/`) ; refaite d'après le schéma seul (`--refs 03-cotes-base=refs/2-fournisseur-schema.jpg,refs/6-fournisseur-fentes.jpg`, phrase des références du prompt réécrite).
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`). Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle aux photos du fournisseur :
- coque en plastique mat en baquet bas, dossier enveloppant ajouré de trois fentes horizontales ;
- quatre pieds fins et cadre repose-pieds de la couleur de la coque ;
- couleurs conformes à la consigne, image par image ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.
