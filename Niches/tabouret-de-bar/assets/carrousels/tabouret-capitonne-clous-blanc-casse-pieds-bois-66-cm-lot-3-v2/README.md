---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar capitonné en tissu effet lin blanc cassé, dossier coquille à boutons, rangée de clous argentés, pieds en bois massif noir, anneau repose-pieds, assise fixe à 66 cm — lot de 3"
fournisseur: "Temu 609654683879076"
created: 2026-11-25
statut: sur la fiche en brouillon (2026-11-25), fait sur le PC
---

# Carrousel v2 — Tabouret de bar capitonné blanc cassé à clous, 66 cm

Nouveau produit N84 : la fiche existait dans le vault, pas sur la boutique. Même annonce Temu pour trois coloris (N83 gris, N84 blanc cassé, N85 marron), trois fiches. Configuration : `_travail/config.json` (commune : `scratchpad/cfg_n83_n85.py`) ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D5, cuisine familiale en noyer, péninsule en noyer à plan blanc fin, grands carreaux gris clair au sol. Le blanc cassé et le noir ressortent.
- Pichet en céramique blanche avec des tulipes blanches, planche ronde en chêne clair vide.

**Références** :
- 1 : `galerie/03` recadrée, de face sur fond blanc ;
- 2 : `galerie/18`, deux tabourets, face et trois-quarts ;
- 3 : `galerie/16`, deux tabourets à un îlot, de côté ;
- 4 : `galerie/03` recadrée, de dos sur fond blanc ;
- 5 : `galerie/14`, cotes en pouces converties : 66 cm, 96 cm, dossier 42, assise 49,5 x 49,5, épaisseur 12, anneau à 20,6 cm, 51 x 53 au sol ;
- 6 : `galerie/17` recadrée, encart « dossier capitonné » (macro).

**Cas particuliers :**
- **Vraie vue de dos** : image 9 = dos, image 10 = gros plan du dos. De dos, la coque est lisse, sans boutons ni clous (photos du fournisseur).
- **« Sans dossier »** du titre fournisseur : faux, toutes les photos montrent un dossier capitonné.
- **Pivot** éventuel : jamais montré ni décrit (règle de Raji).
- **Hauteur fixe** : un panneau Îlot (plan de 90 à 95 cm, fiche) avec la phrase « Assise fixe à 66 cm : pour un plan de 90 à 95 cm. »
  - Script repris du N78, pour les pieds noirs et un repose-pieds (`_travail/guide_hauteurs.py`).
  - Tissu blanc cassé sur fond blanc : seuil 10 (le seuil 6 laissait des bords bosselés, `_travail/05-guide-seuil6.png`). Graines entre les pieds, au-dessus et au-dessous de l'anneau, et dans l'ombre au sol. Sol y = 1186, assise y = 452.
- **Cotes :** 96 cm (hauteur totale) et 66 cm (assise), du fournisseur.
- **Avis** : aucun avis sur la fiche Temu. L'image 12 est une situation.
- **Marque** de l'annonce : jamais citée.

**Moteur :** Codex compte 2 (quota du compte 1 atteint), le 25-11, tout au premier essai sur ce compte.

**Retouches :**
- Prise de l'image 1 (cercle au centre, marques sur les côtés et en bas) : une plaque française a été greffée avec `../_outils/prise_greffe.py --teinte`, boîte 988,104,1048,164. Avant : `_travail/01-ilot-deux-tabourets-avant-prise.png`.
- Prise de l'image 12 (prise allemande à clips) : même greffe, boîte 1018,73,1074,129, puis un flou de 0,9. Avant : `_travail/12-situation-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`). Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle aux photos du fournisseur :
- tissu effet lin blanc cassé, dossier bas en coquille capitonné de boutons, dos lisse ;
- assise épaisse bordée de clous argentés à l'avant et sur les côtés ;
- quatre pieds évasés en bois peint en noir, anneau repose-pieds en métal noir ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.

## Sur la boutique (2026-11-25)

- Produit créé **en brouillon** par `_Scripts/tb_produits.py` (via `scratchpad/creer_brouillons.py`, sans lecture de la vitrine) : `tabouret-de-bar-blanc-casse-capitonne-clous-66-cm-lot-de-3`, 12 images, `gid://shopify/Product/16414713938245`. Vérifié : DRAFT, 12 médias, alts identiques à la fiche.
