---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar marron à dossier coquille : coque évasée côtelée de surpiqûres verticales devant, dos lisse, coussin d'assise épais, quatre pieds fuselés noirs, cadre repose-pieds, assise fixe à 64,75 cm, hauteur totale 90 cm — lot de 4"
fournisseur: "Temu 607302014868840"
created: 2026-12-02
statut: carrousel prêt (2026-12-02), fait sur le PC
---

# Carrousel v2 — Tabouret de bar marron à dossier coquille, pieds noirs, 64,75 cm

Nouveau produit N156 : la fiche existait dans le vault, pas sur la boutique. Même annonce que les deux autres coloris (N155 beige pieds dorés, N156 marron, N157 vert pieds noirs). Configuration : `_travail/config.json` (`scratchpad/cfg_n155_157.py brun`, structure reprise du velours noir surpiqué N41, produit réécrit) ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D16, îlot à façade cannelée bleu ciel et plan en marbre blanc, meubles crème à boutons en laiton, parquet de chêne miel. Le marron cognac et les pieds noirs ressortent.
- Pichet en céramique blanche avec des branches d'olivier, planche ronde en noyer vide.

**Références** (1200 px ramenées à 1000) :
- 1 : `galerie/07`, quatre marron sur fond blanc ;
- 2 : `galerie/04` recadrée, le schéma de face (forme seulement) ;
- 3 : `galerie/04` recadrée, le schéma de profil (forme seulement) ;
- 4 : `galerie/11` recadrée, deux verts de trois-quarts arrière (forme du dos seulement) ;
- 5 : `galerie/04`, cotes ;
- 6 : `galerie/07` recadrée, le dossier côtelé de près (macro).

**Cas particuliers :**
- **Matière** non précisée par le fournisseur (« matériaux de revêtement ») : décrite d'après les photos, jamais nommée.
- **Vue de dos** : aucune sur fond blanc ; la forme du dos vient de deux verts vus de trois-quarts arrière dans une scène (`galerie/11`). Image 9 = dos, image 10 = gros plan du dos.
- **Noir** de la même annonce : pas repris (couleur des pieds incertaine sur les photos).
- **Hauteur fixe** : un panneau Îlot de cuisine (plan de 90 à 95 cm, fiche) avec la phrase « Assise fixe à 64,75 cm : pour un plan de 90 à 95 cm. » Script repris du N146, `_travail/guide_hauteurs.py`. Sol y = 1204, assise y = 335, seuil 14, graines 646,600, 646,800, 646,1000 et 646,1150.
- **Cotes :** 90 cm (hauteur totale) et 64,75 cm (assise), du schéma du fournisseur. `../_outils/cotes_v2.py trace _travail/03-cotes-base.png 03-cotes.png 1091 720 "v:90 cm:175:600:1010" "v:64,75 cm:440:690:880"`.
- **Avis** : aucun avis sur l'annonce. L'image 12 est une situation.
- **Marque** de l'annonce : jamais citée.

**Moteur :** Codex compte 2 le 02-12, synchro git en pause pendant la génération.

**Retouches :**
- Prises des images 1 et 12 (prises allemandes) : une plaque française a été greffée avec `../_outils/prise_greffe.py --teinte` (plaque source 109,384,165,444), boîtes 123,141,182,200 et 45,78,97,132, puis un flou de 0,9 et de 1,0. Avant : `_travail/*-avant-prise.png`.
- Image de cotes refaite : la première montrait le groupe de quatre de la référence 1 (`_travail/_v1-03/`) ; consigne « a single stool standing ALONE » ajoutée (`plus03`).
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`), puis gris clairs neutralisés (`scratchpad/neutre.py`). Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle aux photos du fournisseur :
- dossier coquille évasé, côtelé de surpiqûres verticales devant, dos lisse à passepoil ;
- coussin d'assise épais à passepoil ;
- quatre pieds fuselés noirs, cadre repose-pieds ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.
