---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de comptoir en métal doré satiné : dossier en échelle (40 cm) à trois barreaux plats légèrement cintrés entre deux montants qui prolongent les pieds arrière, assise carrée rembourrée en velours gris clair (41 x 41 cm) sur un fin cadre doré, quatre pieds droits, traverses repose-pieds ; assise fixe à 57 cm, hauteur totale 96 cm, 40 x 46,5 cm — lot de 4"
fournisseur: "Temu 609793733413198"
created: 2026-12-06
statut: carrousel prêt (2026-12-06), fait sur le PC
---

# Carrousel v2 — Tabouret de bar doré à dossier échelle, coussin gris

Nouveau produit N191 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` (`scratchpad 888034603823/cfg_n191.py`, structure reprise du N189 (structure : métal, dossier ajouré, assise carrée, fixe) ; produit, vues, matière et décor réécrits ; guide du N189, produit réécrit) ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D14, noir mat et noyer : îlot plaqué noyer à plan noir mat, meubles bas et hauts noir mat sans poignées, réglette lumineuse chaude sous les meubles hauts, parquet de chêne moyen. Le doré et le gris ressortent.
- Vase en céramique blanche mate avec quelques tulipes blanches, plateau rond en noyer vide.

**Références** :
- 1 : `galerie/06` nettoyée (étiquettes « 16.1″ » et badge de charge recopiés depuis le fond : `ref_n191.py`) puis recadrée (90,105,350,705), la vue de face du schéma, un seul tabouret (le lot de 4 n'est jamais en référence 1) ;
- 2 : `galerie/01`, quatre tabourets devant un îlot ;
- 3 : `galerie/06` nettoyée puis recadrée (435,100,735,705), le profil du schéma ;
- 5 : `galerie/06`, cotes en pouces (22,4 = 57 cm, 37,8 = 96 cm, 15,7 = 40 cm, 16,1 = 41 cm, 18,3 = 46,5 cm) ;
- 6 : `galerie/04` recadrée (280,380,800,760), l'assise en velours (macro) ; 7 : `galerie/03`, vue plongeante sur l'îlot (gardée).

**Cas particuliers :**
- **Assise basse** (57 cm) : tabouret de comptoir ; îlot du décor ramené à 84 cm, guide « Comptoir » 80 à 85 cm (fiche).
- **galerie/02 écartée** (une personne assise) et **galerie/05 écartée** (barreaux entourés de rouge).
- **Pas de vue de dos** : image 9 = trois-quarts droite, retournée en miroir (Codex l'avait faite sous le même angle que l'image 11 ; produit symétrique ; avant : `_travail/09-trois-quarts-droite-avant-miroir.png`), image 10 = pieds et traverses.
- **Textes anglais** des photos et **nom de marque** de l'annonce : jamais cités.
- **Hauteur** : Un panneau, comptoir (plan de 80 à 85 cm, assise fixe de 57 cm), avec la phrase « Assise fixe à 57 cm : pour un plan de 80 à 85 cm. » Script repris du N189, titre raccourci en « Comptoir » (« Comptoir de cuisine » chevauchait le sous-titre), lancé avec SOL = 1183 et SEAT = 513 (échelle de la fiche : 96 cm du sol au haut des montants), graines 640,800 (entre les pieds) et 640,1100 (sous la traverse).
- **Cotes :** du fournisseur. `../_outils/cotes_v2.py trace _travail/03-cotes-base.png 03-cotes.png 1117 375 "v:96 cm:137:520:1010" "v:57 cm:535:715:880"`.
- **Avis** : aucun avis sur l'annonce. L'image 12 est une situation.
- **Marque** de l'annonce : jamais citée.

**Moteur :** Codex le 06-12 : le compte 1 au quota, bascule automatique sur le compte 2, qui a fait les 11 images du premier coup. Synchro git en pause pendant la génération, bac à sable Windows « unelevated ».

**Retouches :**
- Images 1 et 12 (prises à clips) : plaques françaises greffées (`../_outils/prise_greffe.py --teinte`, plaque source 109,384,167,446 ; boîtes 142,281,193,331 et 62,116,116,175), puis un flou de 0,8. Avant : `_travail/*-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % par `scratchpad 888034603823/marges_doux.py` : même réduction que `_travail/marges.py`, mais les blancs passent à 255 par une rampe douce (220 à 250) au lieu du seuil net à 240, qui laissait un liseré gris à bord dur autour du socle. Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle aux photos du fournisseur :
- métal doré satiné, dossier échelle à trois barreaux plats, montants dans le prolongement des pieds arrière, assise carrée en velours gris clair sur un fin cadre doré ;
- quatre pieds droits, traverses basses ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.
