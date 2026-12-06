---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar en velours bleu pétrole (bleu canard) : coque d'une pièce, dossier haut de 36 cm matelassé en carrés (trois colonnes sur deux rangées), assise matelassée trois par trois de 43,5 x 40 x 5,5 cm, dos lisse ; colonne à vérin chromée, levier noir, repose-pieds en boucle chromé, socle rond chromé de 38 cm ; assise réglable de 62,5 à 82,5 cm, hauteur totale 95 à 115 cm — lot de 2"
fournisseur: "Temu 603744272003963"
created: 2026-12-06
statut: carrousel prêt (2026-12-06), fait sur le PC
---

# Carrousel v2 — Tabouret de bar bleu canard en velours, réglable

Nouveau produit N175 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` (`scratchpad 888034603823/cfg_n175.py`, structure reprise du velours jaune capitonné réglable (même coque matelassée) pour la configuration, N171 pour le guide, produit réécrit) ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D22, îlot arrondi en enduit beige, murs en enduit, suspensions en rotin, sol en pierre claire. Le bleu canard et le chrome ressortent sur le beige.
- Pichet en céramique blanche avec des branches d'olivier, planche ronde en chêne clair vide.

**Références** :
- 1 : `galerie/27`, trois-quarts sur blanc ;
- 2 : `galerie/02`, les deux sur blanc ;
- 3 : `galerie/29` recadrée (860,100,1410,1345), profil en position haute ;
- 5 : `galerie/32`, schéma coté (36, 43,5 x 40 x 5,5, 95 à 115, 38) ;
- 6 : `galerie/28` recadrée (0,150,800,1500), velours de près (macro).

**Cas particuliers :**
- **Pivot** annoncé : jamais montré ni décrit (règle de Raji).
- **Petite étiquette de marque** cousue sur le côté du dossier chez le fournisseur : retirée.
- **Pas de vue de dos** : image 9 = trois-quarts droite, image 10 = gros plan du pied.
- **Avis** de l'annonce toutes couleurs (106, dont 51 avec texte), aucun propre au bleu canard : image 12 = situation.
- **Même annonce que le taupe** (`tabouret-velours-taupe-matelasse-carres-pied-chrome-reglable`), mis de côté : les photos beige de l'annonce sont du « TISSU BEIGE » (avis), pas le « VELOURS TORTORA » vendu.
- **Hauteur** : Deux panneaux, îlot (plan d'environ 90 cm, assise 62,5 à 65 cm) et table haute (plan d'environ 105 cm, assise 75 à 80 cm), avec la phrase « Ce tabouret se règle de 62,5 à 82,5 cm : il convient aux deux. » Script repris du N171 ; constantes reprises sur `_travail/06-profil-brut.png` (échelle sur le socle de 38 cm) ; intérieur du repose-pieds évidé ; socle vu de haut redessiné en cône et plaque plate.
- **Cotes :** du fournisseur. `../_outils/cotes_v2.py trace _travail/03-cotes-base.png 03-cotes.png 1122 620 "v:95 à 115 cm:157:560:1050" "v:62,5 à 82,5 cm:458:800:890"`.
- **Avis** : aucun avis sur l'annonce. L'image 12 est une situation.
- **Marque** de l'annonce : jamais citée.

**Moteur :** Codex compte 1, le 06-12 (11 images du premier coup), synchro git en pause pendant la génération, bac à sable Windows « unelevated ».

**Retouches :**
- Prise de l'image 12 (point entre les trous) : plaque française greffée (`../_outils/prise_greffe.py --teinte`, plaque source 109,384,167,446 ; boîte 59,303,104,354), puis un flou de 0,8. Avant : `_travail/12-situation-avant-prise.png`. Prise de l'image 1 déjà française.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`). Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle aux photos du fournisseur :
- velours bleu pétrole satiné, coque d'une pièce, dossier haut et assise matelassés en carrés, dos lisse, aucune étiquette ;
- colonne, repose-pieds en boucle et socle rond chromés, levier noir, bague du socle sans inscription ;
- aucune personne, aucune vue sur l'extérieur, prises françaises.
