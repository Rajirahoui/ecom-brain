---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar vert à dossier coquille : coque évasée côtelée de surpiqûres verticales devant, dos lisse, coussin d'assise épais, quatre pieds fuselés noirs, cadre repose-pieds, assise fixe à 64,75 cm, hauteur totale 90 cm — lot de 4"
fournisseur: "Temu 607302014868840"
created: 2026-12-02
statut: carrousel prêt (2026-12-02), fait sur le PC
---

# Carrousel v2 — Tabouret de bar vert à dossier coquille, pieds noirs, 64,75 cm

Nouveau produit N157 : la fiche existait dans le vault, pas sur la boutique. Même annonce que les deux autres coloris (N155 beige pieds dorés, N156 marron, N157 vert pieds noirs). Configuration : `_travail/config.json` (`scratchpad/cfg_n155_157.py vert`, structure reprise du velours noir surpiqué N41, produit réécrit) ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D3, îlot à façade cannelée en chêne miel et plan en quartz blanc, mur enduit beige, larges lames de chêne. Le vert olive et les pieds noirs ressortent.
- Pichet en céramique blanche avec des branches d'olivier, planche ronde en noyer vide.

**Références** (1200 px ramenées à 1000) :
- 1 : `galerie/09`, quatre verts sur fond blanc ;
- 2 : `galerie/11` recadrée, deux verts à un îlot (décor ignoré) ;
- 3 : `galerie/04` recadrée, le schéma de profil (forme seulement) ;
- 4 : `galerie/11` recadrée, deux verts de trois-quarts arrière ;
- 5 : `galerie/04`, cotes ;
- 6 : `galerie/09` recadrée, le dossier côtelé de près (macro).

**Cas particuliers :**
- **Matière** non précisée par le fournisseur (« matériaux de revêtement ») : décrite d'après les photos, jamais nommée.
- **Vue de dos** : aucune sur fond blanc ; la forme du dos vient de deux verts vus de trois-quarts arrière dans une scène (`galerie/11`). Image 9 = dos, image 10 = gros plan du dos.
- **Noir** de la même annonce : pas repris (couleur des pieds incertaine sur les photos).
- **Hauteur fixe** : un panneau Îlot de cuisine (plan de 90 à 95 cm, fiche) avec la phrase « Assise fixe à 64,75 cm : pour un plan de 90 à 95 cm. » Script repris du N146, `_travail/guide_hauteurs.py`. Sol y = 1154, assise y = 364, seuil 14, graines 640,600, 640,800, 640,1000 et 640,1100.
- **Cotes :** 90 cm (hauteur totale) et 64,75 cm (assise), du schéma du fournisseur. `../_outils/cotes_v2.py trace _travail/03-cotes-base.png 03-cotes.png 1120 790 "v:90 cm:131:640:1010" "v:64,75 cm:420:750:880"`.
- **Avis** : aucun avis sur l'annonce. L'image 12 est une situation.
- **Marque** de l'annonce : jamais citée.

**Moteur :** Codex compte 2 le 02-12, synchro git en pause pendant la génération.

**Retouches :**
- Prises des images 1 et 12 (point central de prise allemande) : une plaque française a été greffée avec `../_outils/prise_greffe.py --teinte` (plaque source 109,384,165,444), boîtes 1111,100,1179,168 et 1136,99,1194,155, puis un flou de 0,9 et de 1,2. Avant : `_travail/*-avant-prise.png`.
- Image de cotes refaite : malgré la consigne « a single stool standing ALONE », la première montrait le groupe de quatre (`_travail/_v1-03/`) ; refaite avec une référence à un seul tabouret (`refs/7-fournisseur-un-seul.jpg`, `galerie/09` recadrée sur le tabouret de devant), passée par `--refs 03-cotes-base=refs/7-fournisseur-un-seul.jpg,refs/2-fournisseur-deux.jpg,refs/3-fournisseur-profil.jpg`, et la phrase de l'image 1 du prompt adaptée.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`), puis gris clairs neutralisés (`scratchpad/neutre.py`). Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle aux photos du fournisseur :
- dossier coquille évasé, côtelé de surpiqûres verticales devant, dos lisse à passepoil ;
- coussin d'assise épais à passepoil ;
- quatre pieds fuselés noirs, cadre repose-pieds ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.
