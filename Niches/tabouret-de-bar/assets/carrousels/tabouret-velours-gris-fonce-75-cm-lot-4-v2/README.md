---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar en velours gris foncé, dossier haut piqué en losanges, coque d'une pièce, quatre pieds fins en métal noir, cadre repose-pieds noir, assise fixe à 75,5 cm — lot de 4"
fournisseur: "Temu 609273505539168"
created: 2026-11-22
statut: sur la fiche en brouillon (2026-11-24), fait sur le PC
---

# Carrousel v2 — Tabouret de bar en velours gris foncé à losanges, 75,5 cm, lot de 4

Nouveau produit N22 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D26 « Travertin et bois du soir » (premier usage pour un nouveau produit).
- Îlot en noyer cannelé à plan en travertin, lumière dorée du soir.

**Références** :
- 1 : `galerie/02`, trois-quarts ;
- 2 : `galerie/01`, quatre tabourets sur fond blanc ;
- 3 : `galerie/06`, profil ;
- 4 : `galerie/07`, vraie vue de dos ;
- 5 : `galerie/08`, cotes (112 cm au total, 75,5 cm d'assise, assise 44 x 40 cm, repose-pieds à 32,5 cm) ;
- 6 : `galerie/04`, recadrée sur le dossier en losanges.

**Cas particuliers :**
- **Vraie vue de dos** : image 9 = dos lisse, image 10 = gros plan du dos.
- **Hauteur fixe** : un seul panneau, Îlot de bar (plan de 100 à 105 cm), « Assise fixe à 75,5 cm : pour un plan de 100 à 105 cm. » Guide copié du N20.
- **Cotes :** 112 cm (hauteur totale) et 75,5 cm (assise), du fournisseur.
- **Avis** : aucun avis sur la fiche Temu. L'image 12 est une situation.
- **Marque** de l'annonce Temu : jamais montrée ni citée.

**Moteur :** Codex compte 1, le 24-11 (la file attendait depuis le quota du 22-11). Tout au premier essai sauf l'image 12.

**Retouches et reprises :**
- Image 12 refaite : au 1er essai (`_travail/12-situation-essai1-rejete.png`), la lumière du soir rendait le velours presque anthracite, bien plus foncé que sur l'image 1 et les photos du fournisseur. Consigne « COLOR CHECK » ajoutée au prompt.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`).
- Prise de l'image 1 : française d'origine (deux trous, broche en haut), pas de retouche.

**Contrôle :** les 12 images ont été regardées. Produit fidèle :
- velours gris foncé, dossier piqué en losanges, dos lisse ;
- quatre pieds fins noirs, cadre repose-pieds carré noir ;
- aucune personne, aucune vue sur l'extérieur, prises françaises.

## Sur la boutique (2026-11-24)

- Produit créé **en brouillon** par `_Scripts/tb_produits.py` (via `scratchpad/creer_brouillons.py`, sans lecture de la vitrine) : `tabouret-de-bar-velours-gris-fonce-75-cm-lot-de-4`, 12 images, `gid://shopify/Product/16411535769925`. Vérifié : DRAFT, 12 médias prêts, alts identiques à la fiche.
