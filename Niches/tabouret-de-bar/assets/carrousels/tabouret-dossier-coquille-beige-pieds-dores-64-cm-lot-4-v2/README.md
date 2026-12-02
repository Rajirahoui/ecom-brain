---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar beige à dossier coquille : coque évasée côtelée de surpiqûres verticales devant, dos lisse, coussin d'assise épais, quatre pieds fuselés dorés, cadre repose-pieds, assise fixe à 64,75 cm, hauteur totale 90 cm — lot de 4"
fournisseur: "Temu 607302014868840"
created: 2026-12-02
statut: carrousel prêt (2026-12-02), fait sur le PC
---

# Carrousel v2 — Tabouret de bar beige à dossier coquille, pieds dorés, 64,75 cm

Nouveau produit N155 : la fiche existait dans le vault, pas sur la boutique. Même annonce que les deux autres coloris (N155 beige pieds dorés, N156 marron, N157 vert pieds noirs). Configuration : `_travail/config.json` (`scratchpad/cfg_n155_157.py beige`, structure reprise du velours noir surpiqué N41, produit réécrit) ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D20, îlot peint en bleu nuit à épais plan en marbre blanc veiné, meubles blancs, crédence en marbre, parquet de noyer. Le beige et les pieds dorés ressortent.
- Pichet en céramique blanche avec des branches d'olivier, planche ronde en chêne clair vide.

**Références** (1200 px ramenées à 1000) :
- 1 : `galerie/03`, quatre beiges sur fond blanc ;
- 2 : `galerie/04` recadrée, le schéma de face ;
- 3 : `galerie/04` recadrée, le schéma de profil ;
- 4 : `galerie/11` recadrée, deux verts de trois-quarts arrière (forme du dos seulement) ;
- 5 : `galerie/04`, cotes ;
- 6 : `galerie/01` recadrée, le dossier côtelé de près (macro).

**Cas particuliers :**
- **Matière** non précisée par le fournisseur (« matériaux de revêtement ») : décrite d'après les photos, jamais nommée.
- **Vue de dos** : aucune sur fond blanc ; la forme du dos vient de deux verts vus de trois-quarts arrière dans une scène (`galerie/11`). Image 9 = dos, image 10 = gros plan du dos.
- **Noir** de la même annonce : pas repris (couleur des pieds incertaine sur les photos).
- **Hauteur fixe** : un panneau Îlot de cuisine (plan de 90 à 95 cm, fiche) avec la phrase « Assise fixe à 64,75 cm : pour un plan de 90 à 95 cm. » Script repris du N146, `_travail/guide_hauteurs.py`. Sol y = 1170, assise y = 316, seuil 8 (crème sur fond blanc), graines 640,600, 640,840, 640,1000 et 640,1100.
- **Cotes :** 90 cm (hauteur totale) et 64,75 cm (assise), du schéma du fournisseur. `../_outils/cotes_v2.py trace _travail/03-cotes-base.png 03-cotes.png 1096 800 "v:90 cm:179:670:1010" "v:64,75 cm:438:760:880"`.
- **Avis** : aucun avis sur l'annonce. L'image 12 est une situation.
- **Marque** de l'annonce : jamais citée.

**Moteur :** Codex compte 2 le 02-12, synchro git en pause pendant la génération.

**Retouches :**
- Prise de l'image 12 (points en trop sur la face) : une plaque française a été greffée avec `../_outils/prise_greffe.py --teinte` (plaque source 109,384,165,444), boîte 1134,69,1210,147, puis un flou de 0,8. Avant : `_travail/12-situation-avant-prise.png`. La prise de l'image 1 est déjà française.
- Image de cotes refaite : la première montrait le groupe de quatre de la référence 1 (`_travail/_v1-03/`) ; consigne « a single stool standing ALONE » ajoutée (`plus03`).
- Vues 6, 8, 9 et 11 refaites : la première version sortait en cuir blanc brillant et froid (écart rouge-bleu 1 à 5 contre 17 à 21 ailleurs), les autres images en crème mat ; couleur appuyée dans « produit » et « fini » de la configuration (« reads clearly BEIGE next to the pure white background »). Premières versions : `_travail/_v1-vues/`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`). Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle aux photos du fournisseur :
- dossier coquille évasé, côtelé de surpiqûres verticales devant, dos lisse à passepoil ;
- coussin d'assise épais à passepoil ;
- quatre pieds fuselés dorés, cadre repose-pieds ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.
