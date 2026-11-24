---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar en velours vieux rose (rose foncé) capitonné en carrés, coque d'une pièce, quatre pieds fuselés en acier noir, cadre repose-pieds noir, assise fixe à 76 cm — lot de 4"
fournisseur: "Temu 604190126480424"
created: 2026-11-24
statut: sur la fiche en brouillon (2026-11-24), fait sur le PC
---

# Carrousel v2 — Tabouret de bar en velours rose foncé capitonné, 76 cm, lot de 4

Nouveau produit N38 : la fiche existait dans le vault, pas sur la boutique. Même modèle que le velours vert foncé N20 (`../tabouret-velours-vert-fonce-capitonne-76-cm-lot-4-v2/`), en rose : configuration reprise (couleur, objets, décor changés), guide de hauteur repris tel quel (même silhouette, même 76 cm), mêmes cotes. Configuration : `_travail/config.json` ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D21 « Vert forêt laqué » (le rose ressort sur le vert).
- Pichet en céramique blanche avec eucalyptus, planche ronde en chêne clair vide.

**Références** (même mise en page de photos que le vert) :
- 1 : `galerie/02`, trois-quarts ;
- 2 : `galerie/01`, quatre tabourets ;
- 3 : `galerie/04`, profil ;
- 4 : `galerie/05`, vraie vue de dos ;
- 5 : `galerie/06`, cotes (modèle gris) ;
- 6 : `galerie/03`, recadrée sur le dossier capitonné.

**Cas particuliers :**
- **Vraie vue de dos** : image 9 = dos lisse, image 10 = gros plan du dos.
- **Hauteur fixe** : `05-guide-hauteur.png` du N20 : Îlot de bar (plan de 100 à 105 cm), « Assise fixe à 76 cm : pour un plan de 100 à 105 cm. »
- **Cotes :** 104 cm (hauteur totale) et 76 cm (assise), du fournisseur.
- **Avis** : aucun avis sur la fiche Temu. L'image 12 est une situation.
- **Couleur** : « rose foncé » sur la fiche ; les photos montrent un vieux rose un peu mauve, c'est ce que décrit le prompt (« dusty rose »). Pas de collection « rose » dans le méga-menu : rangé dans velours.

**Moteur :** Codex compte 1, le 24-11, tout au premier essai.

**Retouches :**
- Prise de l'image 1 (point entre les trous, marque sur le côté) : plaque française greffée (`../_outils/prise_greffe.py --teinte`, boîte 1065,123,1128,190). Avant : `_travail/01-ilot-deux-tabourets-avant-prise.png`.
- Prise de l'image 12 (petite marque en bas) : même greffe, boîte 1160,91,1221,153. Avant : `_travail/12-situation-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`).

**Contrôle :** les 12 images ont été regardées. Produit fidèle :
- velours vieux rose capitonné en carrés sur l'avant, dos lisse ;
- quatre pieds fuselés noirs, cadre repose-pieds carré noir ;
- aucune personne, aucune vue sur l'extérieur, prises françaises.

## Sur la boutique (2026-11-24)

- Produit créé **en brouillon** par `_Scripts/tb_produits.py` (via `scratchpad/creer_brouillons.py`, sans lecture de la vitrine) : `tabouret-de-bar-velours-rose-fonce-capitonne-76-cm-lot-de-4`, 12 images, `gid://shopify/Product/16411832516933`. Vérifié : DRAFT, 12 médias, alts identiques à la fiche.
