---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar en tissu effet lin gris foncé, coque capitonnée en carrés, quatre pieds évasés en bois massif clair, repose-pieds carré en métal noir, assise fixe à 70 cm — lot de 2"
fournisseur: "Temu 601099625198980"
created: 2026-11-22
statut: sur la fiche en brouillon (2026-11-22), fait sur le PC
---

# Carrousel v2 — Tabouret de bar lin gris foncé capitonné, pieds en bois, 70 cm

Nouveau produit N16 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D10 « Zellige vert d'eau » (déjà pris par N6 : ici appareil à droite, autres objets).
- Vase blanc de branches d'olivier séchées, deux tasses en grès moucheté vides.

**Références** (photos du fournisseur, coloris Gris foncé) :
- 1 : `galerie/06`, deux tabourets sur fond blanc ;
- 2 : `galerie/03`, les deux, autre angle ;
- 3 : `galerie/08`, profil ;
- 5 : `galerie/04`, cotes ;
- 6 : `galerie/07`, recadrée sur le dossier capitonné.

**Cas particuliers :**
- **Pas de vue de dos** du gris foncé :
  - image 9 : trois-quarts depuis l'autre côté ;
  - image 10 : pieds et repose-pieds.
- **Hauteur fixe** : un panneau, « Assise fixe à 70 cm : pour un plan de 95 à 100 cm ». Silhouette = masque de `_travail/06-profil-brut.png`, avec une graine dans le vide entre les pieds (`630,700`) pour ne pas le remplir.
- **Cotes :** 96 cm (hauteur totale) et 70 cm (assise), du fournisseur.
- **Image 12 = avis réel** : n° 2 de `refs/temu-601099625198980/avis.json`, 5 étoiles, coloris Gris foncé, 10 juil. 2025. Texte entier, mots inchangés : « Très beau et confortable. Facile à monter et semble solide. », coupé en deux lignes. Il parle du produit, ni du prix ni de la livraison. Script : `_travail/carte_avis.py`.

**Moteur :** Codex compte 2, tout au premier essai.
- Image 9 sortie du même côté que l'image 11. Le modèle est symétrique : elle est retournée en miroir. Avant : `_travail/09-trois-quarts-droite-avant-miroir.png`.

**Retouches :**
- Prise de l'image 1 (prise allemande) : remplacée par la plaque française du n° 64 (`../_outils/prise_greffe.py --teinte`), flou de 0,8. Avant : `_travail/01-ilot-deux-tabourets-avant-prise.png`.
- Prise de l'image 12 (prise allemande, point entre les trous) : remplacée par la même plaque française, flou de 1,0. Avant : `_travail/12-fond-avis-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 %.

**Contrôle :** les 12 images ont été regardées. Produit fidèle :
- tissu effet lin gris foncé, capitonnage en carrés (trois colonnes, deux rangs au dossier) ;
- quatre pieds évasés en bois clair, plaque noire sous l'assise ;
- cadre repose-pieds carré en métal noir.

## Sur la boutique (2026-11-22)

- Produit créé **en brouillon** par `_Scripts/tb_produits.py` (via `scratchpad/creer_brouillons.py`, sans lecture de la vitrine bloquée en 429) : `tabouret-de-bar-lin-gris-fonce-capitonne-pieds-bois-70-cm-lot-de-2` (`gid://shopify/Product/16403569344837`), 12 images.
- Vérifié à la création : statut DRAFT, 12 médias, alts identiques à la fiche.
