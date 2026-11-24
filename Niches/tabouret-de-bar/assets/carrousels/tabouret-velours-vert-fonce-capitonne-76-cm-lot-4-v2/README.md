---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar en velours vert foncé capitonné en carrés, coque d'une pièce, quatre pieds fuselés en acier noir, cadre repose-pieds noir, assise fixe à 76 cm — lot de 4"
fournisseur: "Temu 603871225203114"
created: 2026-11-22
statut: sur la fiche en brouillon (2026-11-24), fait sur le PC
---

# Carrousel v2 — Tabouret de bar en velours vert foncé capitonné, 76 cm, lot de 4

Nouveau produit N20 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D23 « Poutres et blanc chaulé » (premier usage).
- Cruche en terre cuite avec branches d'olivier, deux bols blancs vides.

**Références** :
- 1 : `galerie/02`, trois-quarts sur fond blanc ;
- 2 : `galerie/01`, quatre tabourets sur fond blanc ;
- 3 : `galerie/04`, profil ;
- 4 : `galerie/05`, vraie vue de dos ;
- 5 : `galerie/06`, cotes (modèle gris, même dessin) ;
- 6 : `galerie/03`, recadrée sur le dossier capitonné.

**Cas particuliers :**
- **Vraie vue de dos** : image 9 = dos, image 10 = gros plan du dos lisse.
- **Hauteur fixe** : un seul panneau, Îlot de bar (plan de 100 à 105 cm), « Assise fixe à 76 cm : pour un plan de 100 à 105 cm. »
- **Cotes :** 104 cm (hauteur totale) et 76 cm (assise), du fournisseur.
- **Avis** : aucun avis sur la fiche Temu. L'image 12 est une situation.
- **Marque** de l'annonce Temu : jamais montrée ni citée.

**Moteur :** Codex. Images 1 à 9 le 22-11 (compte 2) ; images 10, 11 et 12 le 24-11 (compte 1), bloquées entre-temps par le quota des deux comptes. Tout au premier essai.

**Retouches :**
- Prise de l'image 1 : plaque française greffée (`../_outils/prise_greffe.py --teinte`). Avant : `_travail/01-ilot-deux-tabourets-avant-prise.png`.
- Prise de l'image 12 (petites marques en bas et sur le côté) : même greffe, boîte 39,314,83,361. Avant : `_travail/12-situation-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`).

**Contrôle :** les 12 images ont été regardées. Produit fidèle :
- velours vert foncé capitonné en carrés sur l'avant, dos lisse ;
- quatre pieds fuselés noirs, cadre repose-pieds carré noir ;
- aucune personne, aucune vue sur l'extérieur, prises françaises.

## Sur la boutique (2026-11-24)

- Produit créé **en brouillon** par `_Scripts/tb_produits.py` (via `scratchpad/creer_brouillons.py`, sans lecture de la vitrine) : `tabouret-de-bar-velours-vert-fonce-capitonne-76-cm-lot-de-4`, 12 images, `gid://shopify/Product/16411272544581`. Vérifié : DRAFT, 12 médias prêts, alts identiques à la fiche.
