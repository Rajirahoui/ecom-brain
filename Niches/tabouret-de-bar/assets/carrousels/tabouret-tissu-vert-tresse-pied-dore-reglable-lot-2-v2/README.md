---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar en velours vert émeraude : dossier en bande tressée (23,5 cm) tenu par un fin cadre doré, assise ronde 41 x 41 cm, vérin, colonne, repose-pieds et socle rond dorés, assise réglable de 61,5 à 81,5 cm, hauteur totale 82 à 102 cm — lot de 2"
fournisseur: "Temu 608869510143358"
created: 2026-12-04
statut: sur la fiche en brouillon (2026-12-04), fait sur le PC
---

# Carrousel v2 — Tabouret de bar en velours vert émeraude à dossier tressé, pied doré réglable

Nouveau produit N168 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` (`scratchpad 6a26f558…/cfg_n168.py`, structure reprise du velours tressé noir doré réglable, produit réécrit) ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D24, îlot et plan en pierre grise brute, mur de lattes de chêne derrière, meubles bas en pierre claire, sol en dalles de pierre grise. Le vert émeraude et le doré ressortent.
- Pichet en céramique blanche avec des branches d'olivier, planche ronde en chêne clair vide.

**Références** :
- 1 : `galerie/03`, trois-quarts sur fond blanc ;
- 2 : `galerie/01`, deux de face (montage) ;
- 3 : `galerie/04`, de profil ;
- 4 : `galerie/05`, de dos ;
- 5 : `galerie/03` (pas de schéma chiffré : cotes du texte) ;
- 6 : `galerie/03` recadrée, la tresse (macro).

**Cas particuliers :**
- **Revêtement** : la fiche dit tissu, les photos montrent du velours ; les textes alternatifs disent velours (à aligner sur la fiche si Raji le veut).
- **Même famille** que les tressés rose, crème, bleu et noir déjà en fiche, autre annonce et autres cotes.
- **Pivot** annoncé : jamais montré ni décrit (règle de Raji).
- **Vraie vue de dos** : image 9 = dos ; image 10 = gros plan du pied.
- **Hauteur réglable** : Deux panneaux, îlot (plan d'environ 90 cm, assise 61,5 à 65 cm) et table haute (plan d'environ 105 cm, assise 75 à 80 cm), avec la phrase « Ce tabouret se règle de 61,5 à 81,5 cm : il convient aux deux. » Script repris du velours tressé noir doré réglable, constantes reprises sur `_travail/06-profil-brut.png` (échelle sur la profondeur de 51,5 cm, contrôlée par le dossier de 23,5 cm).
- **Cotes :** du fournisseur. `../_outils/cotes_v2.py trace _travail/03-cotes-base.png 03-cotes.png 1062 590 "v:82 à 102 cm:195:700:1060" "v:61,5 à 81,5 cm:440:725:940"`.
- **Avis** : aucun avis sur l'annonce. L'image 12 est une situation.
- **Marque** de l'annonce : jamais citée.

**Moteur :** Codex compte 1, le 04-12 au matin (11 images du premier coup), synchro git en pause pendant la génération.

**Retouches :**
- Prises des images 1 et 12 (allemande et douteuse) : plaques françaises greffées (`../_outils/prise_greffe.py --teinte`, plaque source 109,384,167,446 ; boîtes 1148,159,1208,216 et 1113,120,1182,188), puis un flou de 0,8. Avant : `_travail/*-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`). Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle aux photos du fournisseur :
- dossier en bande tressée de grosses lanières de velours vert émeraude, tressé aussi au dos, baguette dorée au milieu du dos ;
- fines tiges dorées aux bouts de la bande, jonc doré sous l'assise ronde ;
- vérin, colonne, repose-pieds et socle rond dorés ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.

## Sur la boutique (2026-12-04)

- Produit créé **en brouillon** par `_Scripts/tb_produits.py` (via `scratchpad/creer_brouillons.py`) : `tabouret-de-bar-vert-dossier-tresse-pied-dore-lot-de-2`, 12 images, `gid://shopify/Product/16441812255045`. Vérifié : DRAFT, 12 médias prêts, alts identiques à la fiche.
