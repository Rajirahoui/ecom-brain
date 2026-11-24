---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar industriel tout rouge : assise de tracteur en fonte ajourée, tige filetée et manette à boule, repose-pieds torsadé sur collier, quatre pieds galbés à volutes, assise réglable de 50 à 68 cm, sans dossier — lot de 2"
fournisseur: "Temu 603566550949973"
created: 2026-11-24
statut: sur la fiche en brouillon (2026-11-24), fait sur le PC
---

# Carrousel v2 — Tabouret de bar industriel rouge, assise de tracteur en fonte

Nouveau produit N24 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D24 « Pierre grise brute » (premier usage pour un nouveau produit).
- Pichet en grès gris foncé avec branches nues, planche en chêne brut vide.

**Références** :
- 1 : `galerie/01`, trois-quarts sur fond blanc (`detail/02` = même photo) ;
- 2 : `galerie/06`, face ;
- 3 : `galerie/04`, profil ;
- 5 : `galerie/02`, cotes (44 / 34 / 56-74 / 50-68 cm) ;
- 6 : `galerie/08`, assise de près ;
- 7 : `galerie/07`, tige filetée et manette (macro, image 4).

**Cas particuliers :**
- **Sans dossier** : image 7 = gros plan de l'assise.
- **Pas de vue de dos** : image 9 = trois-quarts depuis l'autre côté ; image 10 = pieds, repose-pieds et collier.
- **Hauteur réglable, mais basse** (50 à 68 cm) : deux panneaux, Table (plan d'environ 75 cm, assise « 50 cm ») et Îlot (plan d'environ 90 cm, assise « 60 à 65 cm »), « Ce tabouret se règle de 50 à 68 cm : il convient aux deux. » Pas de panneau Table haute : l'assise ne monte pas assez. Guide copié du N23 ; échelle prise sur l'encombrement de 44 cm ; colonne raccourcie entre l'écrou et le collier ; graines sous le piètement (l'ombre du sol bloquait le remplissage).
- **Cotes :** « 56 à 74 cm » (haut du rebord) et « 50 à 68 cm » (assise), du fournisseur. Les 44 et 34 cm (encombrement) ne sont pas tracés : la fiche donne aussi une assise de 38 x 25 cm, on ne voit pas d'où partent ces cotes.
- **Avis** : aucun avis sur la fiche Temu. L'image 12 est une situation.
- **Rotation** de l'assise montrée par le fournisseur (pictogramme 360°) : ni montrée ni écrite (règle de Raji). **Marque** de l'annonce : jamais citée.

**Moteur :** Codex compte 1, le 24-11, tout au premier essai.

**Retouches :**
- Prise de l'image 1 (broches en haut et en bas, marques sur les côtés) : plaque française greffée (`../_outils/prise_greffe.py --teinte`, boîte 112,153,159,206). Avant : `_travail/01-ilot-deux-tabourets-avant-prise.png`.
- Prise de l'image 12 (point entre les trous) : même greffe, boîte 157,115,207,165. Avant : `_travail/12-situation-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`).

**Contrôle :** les 12 images ont été regardées. Produit fidèle :
- assise de tracteur ajourée en fonte rouge patinée, tige filetée foncée, manette à boule ;
- repose-pieds en barre torsadée sur collier boulonné, quatre pieds galbés à volutes et patins ;
- aucune personne, aucune vue sur l'extérieur, prises françaises.

## Sur la boutique (2026-11-24)

- Produit créé **en brouillon** par `_Scripts/tb_produits.py` (via `scratchpad/creer_brouillons.py`, sans lecture de la vitrine) : `tabouret-de-bar-industriel-rouge-fonte-assise-tracteur-lot-de-2`, 12 images, `gid://shopify/Product/16411562705221`. Vérifié : DRAFT, 12 médias prêts, alts identiques à la fiche.
