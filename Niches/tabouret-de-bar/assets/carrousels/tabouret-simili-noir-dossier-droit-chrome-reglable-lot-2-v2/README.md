---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar réglable en simili cuir noir : assise et haut dossier droit d'une seule pièce, dos lisse, vérin chromé avec levier, repose-pieds chromé en fer à cheval, socle rond chromé, assise de 60 à 80,5 cm, hauteur totale 94,5 à 115 cm — lot de 2"
fournisseur: "Temu 603566550949434"
created: 2026-12-02
statut: carrousel prêt (2026-12-02), fait sur le PC
---

# Carrousel v2 — Tabouret de bar réglable en simili cuir noir, dossier droit, chromé

Nouveau produit N158 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` (`scratchpad/cfg_n158.py`, structure reprise du capitonné à clous gris réglable, produit réécrit) ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D17, îlot en terrazzo clair, murs et meubles blancs, parquet de chêne naturel. Le noir et le chrome ressortent.
- Pichet en céramique blanche avec des branches d'olivier, planche ronde en chêne clair vide.

**Références** (1200 px ramenées à 1000) :
- 1 : `galerie/08`, deux de trois-quarts sur fond blanc ;
- 2 : `galerie/07` recadrée, face ;
- 3 : `galerie/06` recadrée, profil ;
- 4 : `galerie/05` recadrée, trois-quarts arrière (vrai dos) ;
- 5 : `galerie/06` (pas de schéma : cotes du texte) ;
- 6 : `detail/03`, haut du dossier (macro).

**Cas particuliers :**
- **Pas de schéma** chez le fournisseur : cotes du texte (assise 60 à 80,5, total 94,5 à 115, profondeur 47, assise 38,5 x 38, dossier 35,5 x 36,5).
- **Rotation** annoncée par le fournisseur : jamais reprise. **Nom de modèle** de l'annonce : jamais cité.
- **Vraie vue de dos** : image 9 = dos, image 10 = gros plan du dos.
- **Hauteur réglable** : deux panneaux, Îlot (plan d'environ 90 cm, assise 60 à 65 cm) et Table haute (plan d'environ 105 cm, assise 75 à 80 cm), phrase « Ce tabouret se règle de 60 à 80,5 cm : il convient aux deux. » (la copie du capitonné disait 63 à 84 cm : corrigé avant le rendu). Script repris du capitonné à clous gris, `_travail/guide_hauteurs.py`, constantes RE-MESURÉES : pas de cote du socle, échelle tirée de « hauteur totale = assise + 34,5 cm » (10,99 px/cm), assise y = 420, sol y = 1200, colonne raccourcie au-dessus du repose-pieds (sur le fourreau).
- **Cotes :** 94,5 à 115 cm (hauteur totale) et 60 à 80,5 cm (assise), du fournisseur. `../_outils/cotes_v2.py trace _travail/03-cotes-base.png 03-cotes.png 1089 700 "v:94,5 à 115 cm:174:600:1010" "v:60 à 80,5 cm:485:765:880"`.
- **Avis** : aucun avis sur l'annonce. L'image 12 est une situation.

**Moteur :** Codex compte 2 le 02-12, synchro git en pause pendant la génération.

**Retouches :**
- Prise de l'image 12 (prise allemande) : une plaque française a été greffée avec `../_outils/prise_greffe.py --teinte` (plaque source 109,384,165,444), boîte 1136,95,1190,150, puis un flou de 1,0. Avant : `_travail/12-situation-avant-prise.png`. La prise de l'image 1 est déjà française.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`), puis gris clairs neutralisés (`scratchpad/neutre.py`). Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle aux photos du fournisseur :
- assise et haut dossier droit d'une seule pièce en simili cuir noir, dos lisse ;
- vérin chromé avec levier, repose-pieds en fer à cheval, socle rond chromé ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.
