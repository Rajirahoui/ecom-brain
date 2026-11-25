---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar à petit dossier, assise ronde et dossier rectangulaire en similicuir gris, deux tiges et quatre pieds fins en métal noir, repose-pieds en cadre carré, assise fixe à 65 cm — lot de 4"
fournisseur: "Temu 609100633052155"
created: 2026-11-25
statut: sur la fiche en brouillon (2026-11-25), fait sur le PC
---

# Carrousel v2 — Tabouret de bar 65 cm en similicuir gris à petit dossier

Nouveau produit N91 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D22, îlot arrondi en enduit de chaux beige, trois suspensions en rotin tressé, murs enduits, grands carreaux beiges. Le gris et le noir ressortent.
- Pichet en céramique blanche avec des brins d'olivier, planche ronde en noyer vide.

**Références** :
- 1 à 4 : `galerie/04` découpée en quatre (trois-quarts, face, profil, dos ; fond gris ignoré) ;
- 5 : `galerie/02`, cotes (textes allemands ignorés) : 65 cm, 85,5 cm, dossier 20,5, assise 30,5 x 38, 38 x 38 au sol ;
- 6 : `galerie/06` recadrée sans le bandeau, bord de l'assise de près (macro).

**Cas particuliers :**
- **Vraie vue de dos** : image 9 = dos, image 10 = gros plan du dos.
- **Matière** : le fournisseur se contredit (« flanelle », « tissu ») ; le titre, le texte et les photos disent PU : la fiche dit similicuir.
- **Hauteur fixe** : un panneau Îlot (plan de 90 à 95 cm, fiche) avec la phrase « Assise fixe à 65 cm : pour un plan de 90 à 95 cm. »
  - Script repris du N88, pour le métal noir (`_travail/guide_hauteurs.py`).
  - Graines entre les pieds et sous le repose-pieds. Sol y = 1204, assise y = 335.
- **Cotes :** 85,5 cm (hauteur totale) et 65 cm (assise), du fournisseur.
- **Avis** : aucun avis propre sur la fiche Temu. L'image 12 est une situation.
- **Marque** de l'annonce : jamais citée.

**Moteur :** Codex compte 2 (quota du compte 1 atteint), le 25-11, tout au premier essai sur ce compte.

**Retouches :**
- Prise de l'image 1 (point entre les trous) : une plaque française a été greffée avec `../_outils/prise_greffe.py --teinte`, boîte 63,268,106,315. Avant : `_travail/01-ilot-deux-tabourets-avant-prise.png`.
- Prise de l'image 12 : déjà française, rien à faire.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`). Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle aux photos du fournisseur :
- assise ronde en similicuir gris sur une cuvette noire ;
- petit dossier rectangulaire rembourré, tenu par deux tiges noires qui partent sous l'assise ;
- quatre pieds fins fuselés noirs, repose-pieds en cadre carré ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.

## Sur la boutique (2026-11-25)

- Produit créé **en brouillon** par `_Scripts/tb_produits.py` (via `scratchpad/creer_brouillons.py`, sans lecture de la vitrine) : `tabouret-de-bar-65-cm-similicuir-gris-a-dossier-lot-de-4`, 12 images, `gid://shopify/Product/16415606833477`. Vérifié : DRAFT, 12 médias, alts identiques à la fiche.
