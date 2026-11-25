---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar en tissu chenille gris foncé, assise ronde épaisse, dossier bandeau incurvé sur deux montants noirs, pieds en métal noir, repose-pieds en H, assise fixe à 68 cm — lot de 2"
fournisseur: "Temu 605998475537139"
created: 2026-11-25
statut: sur la fiche en brouillon (2026-11-25), fait sur le PC
---

# Carrousel v2 — Tabouret de bar en tissu chenille gris foncé, dossier bandeau, 68 cm

Nouveau produit N62 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D8, îlot arrondi en enduit blanc, plan en noyer, zellige vert bouteille. Le gris foncé ressort sur le blanc.
- Vase en céramique blanche avec eucalyptus, planche ronde en chêne vide.

**Références** :
- 1 : `galerie/03`, deux tabourets gris foncé sur fond blanc ;
- 2 : `detail/14`, deux tabourets gris foncé dans une cuisine (décor ignoré) ;
- 3 : `detail/06`, coloris beige vu de profil (forme seulement) ;
- 4 : `detail/05`, coloris beige vu de dos (forme seulement) ;
- 5 : `galerie/04`, cotes : 92 cm, 68 cm, dossier 50 x 25, assise 49 cm, coussin 9 cm, profondeur 49,7 cm, repose-pieds à 22 cm ;
- 6 : `galerie/03` recadrée, chenille (macro).

**Cas particuliers :**
- **Dos** : pas de photo de dos en gris foncé, la forme vient du beige. Image 9 = dos (les deux montants noirs passent derrière le bandeau), image 10 = gros plan du dos.
- **Hauteur fixe** : un panneau Îlot de bar (plan de 95 à 100 cm, fiche) avec la phrase « Assise fixe à 68 cm : pour un plan de 95 à 100 cm. »
  - Script repris du N59, pour les pieds en métal noir (`_travail/guide_hauteurs.py`).
  - Graines entre les pieds, au-dessus et au-dessous de la barre.
- **Cotes :** 92 cm (hauteur totale) et 68 cm (assise), toutes deux du fournisseur.
- **Avis** : 17 avis. La carte reprend un avis 5 étoiles du coloris Crème (même modèle), texte entier, mots inchangés : « Super rien à dire je suis satisfaite de mon achat, chaise très confortable. »
  - Avis écartés : celui qui parle de pieds réglables (absent de la fiche), ceux en italien, allemand et turc, et ceux à moins de 5 étoiles.
  - La carte est posée en haut, sur le zellige. Au milieu, elle couvrait les deux assises ; en bas, elle sortait de l'image.
- **Marque** de l'annonce : jamais citée.

**Moteur :** Codex compte 1, le 25-11, tout au premier essai. Les images 1, 4, 9 et 11 ont été récupérées dans `generated_images` : Codex était resté bloqué après la génération (code 124 à 450 s).

**Retouches :**
- Prise de l'image 1 (allemande) : une plaque française a été greffée avec `../_outils/prise_greffe.py --teinte`, boîte 1121,136,1176,195. Avant : `_travail/01-ilot-deux-tabourets-avant-prise.png`.
- Prise du fond de l'image 12 (allemande) : même greffe, boîte 1126,122,1181,175, puis un flou de 0,6. Avant : `_travail/12-fond-avis-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`). Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle :
- chenille gris anthracite chinée, assise ronde épaisse ;
- dossier en bandeau incurvé porté par deux fins montants noirs, avec un jour sous le dossier ;
- quatre pieds fins noirs, repose-pieds en H ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.

## Sur la boutique (2026-11-25)

- Produit créé **en brouillon** par `_Scripts/tb_produits.py` (via `scratchpad/creer_brouillons.py`, sans lecture de la vitrine) : `tabouret-de-bar-tissu-chenille-gris-fonce-68-cm-lot-de-2`, 12 images, `gid://shopify/Product/16412338749765`. Vérifié : DRAFT, 12 médias, alts identiques à la fiche.
