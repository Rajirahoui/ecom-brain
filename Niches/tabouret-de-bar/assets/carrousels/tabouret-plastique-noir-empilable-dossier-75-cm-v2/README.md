---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar monobloc en plastique noir mat (polypropylène renforcé de fibre de verre) : dossier plein légèrement incliné porté par les pieds arrière, fente ouverte au-dessus de l'assise, quatre pieds droits de section carrée, barres repose-pieds basses, empilable, assise fixe à 75 cm, hauteur totale 105 cm — à l'unité"
fournisseur: "Temu 603566550960274"
created: 2026-12-02
statut: carrousel prêt (2026-12-02), fait sur le PC
---

# Carrousel v2 — Tabouret de bar en plastique noir empilable, dossier, 75 cm

Nouveau produit N159 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` (`scratchpad/cfg_n159.py`, structure reprise de l'extérieur blanc empilable N55, produit réécrit) ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D2, îlot à tasseaux de noyer et plan épais en travertin, mur en enduit beige à la chaux, grandes dalles beige. Le noir ressort.
- Pichet en céramique blanche avec des branches d'olivier, planche ronde en chêne clair vide.

**Références** (1950 px ramenées à 1000) :
- 1 : `galerie/01`, trois-quarts avant ;
- 2 : `galerie/02`, face ;
- 3 : `galerie/03`, profil ;
- 5 : `galerie/09`, cotes : 105, 75, 45, 51, 33 ;
- 6 : `galerie/04`, dossier de près (macro).

**Cas particuliers :**
- **Hauteur** : le texte du fournisseur appelle « hauteur de siège » les 105 cm : retenus comme hauteur totale (assise 75 cm).
- **Pas de vue de dos** : image 9 = trois-quarts droite, image 10 = gros plan des pieds. **Empilage** jamais montré. **Nom de modèle** de l'annonce : jamais cité.
- **Quantité** : à l'unité (titre et texte au singulier).
- **Prix** provisoire élevé pour un tabouret en plastique (349,9 €), à valider.
- **Hauteur fixe** : un panneau Îlot de bar (plan de 100 à 105 cm, fiche) avec la phrase « Assise fixe à 75 cm : pour un plan de 100 à 105 cm. » Script repris du rotin naturel haut dossier, `_travail/guide_hauteurs.py`. Sol y = 1180, assise y = 420, seuil 14, graines 626,600, 626,800, 626,1000 et 626,1120.
- **Cotes :** 105 cm (hauteur totale) et 75 cm (assise), du fournisseur. `../_outils/cotes_v2.py trace _travail/03-cotes-base.png 03-cotes.png 1095 720 "v:105 cm:180:590:1010" "v:75 cm:475:690:880"`.
- **Avis** : aucun avis sur l'annonce. L'image 12 est une situation.

**Moteur :** Codex compte 2 le 02-12, synchro git en pause pendant la génération.

**Retouches :**
- Prises des images 1 et 12 (prises allemandes) : une plaque française a été greffée avec `../_outils/prise_greffe.py --teinte` (plaque source 109,384,165,444), boîtes 59,151,101,196 et 53,118,100,168, puis un flou de 1,0 et de 1,6 (image 12, floue). Avant : `_travail/*-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`), puis gris clairs neutralisés (`scratchpad/neutre.py`). Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle aux photos du fournisseur :
- monobloc en plastique noir mat, dossier plein légèrement incliné, fente ouverte au-dessus de l'assise ;
- quatre pieds droits de section carrée, barres repose-pieds basses ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.
