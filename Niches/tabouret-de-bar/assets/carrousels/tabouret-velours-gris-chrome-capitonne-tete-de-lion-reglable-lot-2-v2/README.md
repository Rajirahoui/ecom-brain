---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar en velours gris foncé (anthracite à reflets argentés) : dossier haut à oreilles capitonné à boutons devant, dos matelassé en losanges orné d'une tête de lion chromée à anneau, rangée de clous argentés le long des bords ; assise rembourrée de 40 cm ; colonne chromée à vérin, levier, repose-pieds et socle rond de 41,5 cm chromés ; assise réglable de 56 à 78 cm, hauteur totale 96 à 118 cm — lot de 2"
fournisseur: "Temu 606756386227711"
created: 2026-12-06
statut: carrousel prêt (2026-12-06), fait sur le PC
---

# Carrousel v2 — Tabouret de bar velours gris capitonné, tête de lion, réglable

Nouveau produit N180 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` (`scratchpad 888034603823/cfg_n180_181.py`, structure reprise du N116 (capitonné à clous, pied chromé réglable) ; guide du N175, carte d'avis du N133, produit réécrit) ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D26, îlot en bois foncé cannelé à plan en travertin, crédence et murs en travertin, meubles hauts en bois chaud, sol en dalles de travertin, lumière du soir. Le gris et le chrome ressortent.
- Pichet en céramique blanche avec des branches d'olivier, planche ronde en chêne clair vide.

**Références** :
- 1 : `galerie/08` recadrée (0,100,820,1600), face ;
- 2 : `detail/02`, deux en cuisine ;
- 3 : `galerie/07` recadrée (860,230,1560,1560), profil du schéma ;
- 4 : `galerie/08` recadrée (780,100,1600,1600), dos (matelassé en losanges et tête de lion) ;
- 5 : `galerie/07`, schéma coté ;
- 6 : `detail/04` recadrée (390,380,760,750), la tête de lion (macro).

**Cas particuliers :**
- **Pivot** annoncé : jamais montré ni décrit (règle de Raji).
- **Même annonce que le N181** (noir et doré) : deux coloris, deux fiches.
- **Vrai dos** : image 9 = dos, image 10 = gros plan du dos.
- **Hauteur** : Deux panneaux, îlot (plan d'environ 90 cm, assise 60 à 65 cm) et table haute (plan d'environ 105 cm, assise 75 à 78 cm), avec la phrase « Ce tabouret se règle de 56 à 78 cm : il convient aux deux. » Script repris du N175, constantes reprises sur `_travail/06-profil-brut.png` (échelle sur le socle de 41,5 cm) ; vide du repose-pieds en T évidé ; colonne chromée redessinée pleine (reflet blanc) ; socle vu de haut redessiné en cône et plaque plate.
- **Cotes :** du fournisseur. `../_outils/cotes_v2.py trace _travail/03-cotes-base.png 03-cotes.png 1121 600 "v:96 à 118 cm:128:610:1050" "v:56 à 78 cm:505:820:900"`.
- **Avis** : 16 avis sur l'annonce, 10 avec texte. Avis n° 3 (5 étoiles, en français, coloris Noir + Doré du même modèle, 23-09-2026), mot pour mot : « j'adore je suis ravie ». Carte posée sur le fond `_travail/12-fond-avis.png` par `_travail/carte_avis.py` (y = 450), étoiles et texte seulement : image `12-avis-client.png`
- **Marque** de l'annonce : jamais citée.

**Moteur :** Codex le 06-12 : le compte 1 a fait 3 images puis atteint son quota (trois refus), bascule automatique sur le compte 2 pour les 8 autres ; aucune image refaite pour défaut. Synchro git en pause pendant la génération, bac à sable Windows « unelevated ».

**Retouches :**
- Image 1 et fond de l'image 12 (prises allemandes) : plaques françaises greffées (`../_outils/prise_greffe.py --teinte`, plaque source 109,384,167,446 ; boîtes 1076,174,1132,233 et 1053,226,1098,272), puis un flou de 0,8. Avant : `_travail/*-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % par `scratchpad 888034603823/marges_doux.py` : même réduction que `_travail/marges.py`, mais les blancs passent à 255 par une rampe douce (220 à 250) au lieu du seuil net à 240, qui laissait un liseré gris à bord dur autour du socle. Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle aux photos du fournisseur :
- velours gris foncé, dossier haut à oreilles capitonné à boutons, dos matelassé en losanges à tête de lion chromée et anneau, clous argentés ;
- colonne chromée à vérin, levier, repose-pieds et socle rond chromés ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.
