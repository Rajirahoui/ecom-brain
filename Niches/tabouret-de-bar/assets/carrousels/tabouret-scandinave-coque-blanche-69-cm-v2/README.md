---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar scandinave, coque blanche moulée et coussin blanc, quatre pieds en hêtre, anneau repose-pieds chromé, assise fixe à 69 cm — lot de 2"
fournisseur: "Temu 603735682040120"
created: 2026-11-17
statut: en attente, génération bloquée par le quota d'images (Codex et ChatGPT web) ; reprise après 22 h 26 le 17-11
---

# Carrousel v2 — Tabouret de bar scandinave à coque blanche, 69 cm

Génération automatique lancée par Raji le 17-11, sur le kit du gris (`../tabouret-tissu-lin-gris-clair-v2/`) et le script Codex du rouge (`../tabouret-simili-rouge-reglable-v2/_travail/generer_codex.sh`). Ce qui change : le bloc produit, la matière de l'image 4, le décor, les références, les cotes, le guide et l'avis.

**État au 17-11, 13 h :** tout ce qui précède la génération est prêt (références, 11 prompts, scripts de génération, cotes, guide, carte d'avis, textes alternatifs). Aucune image générée et aucun moteur essayé : Codex et ChatGPT web sont à court de quota jusque vers 22 h 26 (consigne du coordinateur). Shopify n'a pas été touché : la fiche garde son carrousel v1.

**Décor :** D22 « Enduit beige et rotin », pour les images 1 et 12. Texte de la bibliothèque repris tel quel, puis détaillé : îlot long aux deux bouts arrondis, en enduit beige à la chaux, plan assorti au bord arrondi, trois suspensions en rotin tressé, meubles bas en chêne clair et une étagère de céramiques crème au mur du fond, grands carreaux beiges au sol, lumière chaude d'après-midi venue de la gauche, hors champ. Ajouts du brief : prise murale française (décrite en détail, sur le flanc arrondi de l'îlot), deux objets au plus sur le plan (un vase de grès beige avec des herbes sèches, un bol en bois vide), aucune nourriture. D22 a un îlot : la composition du gabarit ne change pas. L'îlot est décrit à 95 cm de haut, pour l'assise fixe à 69 cm ; le haut du dossier (91 cm) reste juste sous le plan.

**Références jointes au moteur** (toutes viennent de `refs/temu-603735682040120/`) :

| Fichier | Source | Rôle |
|---|---|---|
| `refs/1-produit-fournisseur.jpg` | `galerie/01.jpg`, tabouret de gauche recadré seul, sur un carré blanc | forme : vue nette presque de face, fond blanc, sans texte |
| `refs/2-client-face.jpeg` | avis n° 5, coloris Blanc (`avis-photos/005-1.jpeg`), cette fiche | vraies couleurs ; support noir en croix et ses quatre douilles noires, vus de face |
| `refs/3-client-trois-quarts.jpeg` | avis n° 4, coloris Blanc (`avis-photos/004-3.jpeg`) | flanc de la coque, coussin et son bourrelet, anneau fixé à l'intérieur des pieds |
| `refs/4-client-dos.jpeg` | avis n° 4, coloris Blanc (`avis-photos/004-1.jpeg`) | dos réel, de trois-quarts arrière : coque lisse, support noir ; vues de dos seulement |
| `refs/6-client-matiere.jpeg` | avis n° 4 (`avis-photos/004-3.jpeg`, recadrée sur le coussin) | simili lisse et bourrelet du coussin, pour l'image 4 (avec la 3 pour la couleur) |

Cotes : `refs/5-cotes-fournisseur.jpg` (`galerie/05.jpg`).

L'avis n° 4 a été posté sur une autre fiche Temu du même modèle (goodsId 603468320352381, que Temu regroupe avec celle-ci). Le tabouret y est identique : même coque, même support noir à douilles, mêmes pieds en hêtre, même anneau. Ses photos servent seulement de référence de forme. La carte de l'image 12 prend, elle, un avis posté sur CETTE fiche. Pour la matière (6), la photo de l'avis n° 4 a été préférée à celle du n° 5 (`005-2.jpeg`, cette fiche) : sous la lumière chaude du n° 5, le coussin tire vers le crème, alors que la fiche et le fournisseur le donnent blanc.

Photos écartées : `galerie/04`, `06` (texte incrusté), `07` (une personne assise), les scènes `02`, `03`, `08`, `09`, `10` (fenêtres sur dehors, objets), `avis-photos/001-1.jpeg` (tabourets petits et lointains), `004-2.jpeg` (trop loin). Ni les images du v1 (`../tabouret-scandinave-coque-blanche-69-cm-v1/`) ni les photos de Maison Pavane.

**Cas particuliers du brief (§ 3) :**
- **Hauteur fixe (69 cm)** : le guide n'a qu'un panneau, recentré. 69 + 25 à 30 cm = un plan de 94 à 99 cm. Panneau « Îlot haut, plan de 95 à 100 cm », le plan conseillé de la fiche (puce « Assise à 69 cm, pour un plan de 95 à 100 cm »), pour que la page ne dise pas deux choses ; comptoir dessiné à 95 cm (26 cm d'écart). Phrase du bas : « Assise fixe à 69 cm : pour un plan de 95 à 100 cm. » Ni îlot de 90 cm (21 cm d'écart), ni table haute de 105 cm (36 cm). Panneau de 612 px, comme l'industriel, pour l'étiquette « 95 à 100 cm ».
- **Dos** : il existe une vraie vue de dos de ce modèle (avis n° 4, `004-1.jpeg`). Les images 9 et 10 restent des vues de dos.
- **Avec dossier, lot de 2** : l'image 7 garde le gros plan dossier + assise, l'image 1 montre deux tabourets.
- **Avis** : un vrai avis qui convient existe sur cette fiche (n° 2). L'image 12 garde la carte.

**Produit (bloc PRODUIT des prompts) :** coque moulée blanche d'une seule pièce, satinée mate ; dossier mi-haut, un peu plus large en haut, bord supérieur arrondi, qui descend en courbe vers l'assise ; assise en baquet peu profond, bord avant légèrement roulé ; coussin fin en simili blanc lisse, avec un bourrelet tout autour, posé dans la coque ; support noir en croix sous la coque, quatre douilles noires où s'emboîtent les pieds ; quatre pieds ronds en hêtre clair, un peu fuselés, très écartés ; un anneau chromé vissé à l'intérieur des pieds, à 30 cm du sol. Ni accoudoirs, ni vérin, ni pivot, ni barreaux. Le prompt dit « faux leather » pour le coussin (ce que montrent les photos) ; les textes alternatifs, eux, disent seulement « coussin rembourré », comme la fiche, qui ne donne pas la matière.

**Image 4 :** `04-macro-coussin` : le bourrelet du coussin en diagonale, le dessus rembourré flou au-dessus, une bande de coque lisse en dessous. Le nom ne dit pas « simili » : il finit dans le nom du fichier en ligne et la fiche ne donne pas la matière.

**Moteur prévu :** Codex (`_Scripts/codex_image_cli.sh`, sans fenêtre), via `_travail/generer_codex.sh` (copie du rouge : garde-temps de 7 min, une relance, code 3 = quota), deux files au plus. Secours : `_travail/generer_web.sh` avec `_travail/gpt_image_web.mjs` (version corrigée du rouge, qui referme son onglet même en cas d'erreur), seulement si Codex répond « usage limit ».

Les prompts sont écrits par `_travail/ecrire_prompts.py` (structure exacte du gris). Repris des autres modèles du lot : le profil strict renforcé du rouge, la coupe à droite renforcée de l'image 7 et le placement des tabourets de l'image 12 du scandinave bois et simili blanc, la prise française détaillée du métal noir.

**Avis retenu (image 12) :** avis n° 2 de `refs/temu-603735682040120/avis.json`, posté sur cette fiche (goodsId 603735682040120), coloris Blanc (le seul vendu), 5 étoiles, 8 sept. 2025. Texte complet, mots inchangés, sans coupe : « Très bien et beau ». La carte (`_travail/carte_avis.py`, 390 × 182 px, une ligne) porte seulement les étoiles et la citation. Pourquoi lui : c'est le seul avis en français qui parle du produit sans parler du prix. Les n° 1 et 5 disent « rapport qualité prix » (le prix est exclu), le n° 3 (« Super !!! ») ne dit rien du produit, les n° 4, 6, 7, 8 et 9 ne sont pas en français et viennent d'autres fiches Temu du même modèle, les n° 10 à 16 n'ont pas de texte.

**Cotes (image 3) :** valeurs du fournisseur (`galerie/05.jpg`), dans `_travail/cotes.py` : hauteur totale 91 cm, assise à 69 cm du sol, anneau repose-pieds à 30 cm du sol, assise 38,5 cm de large. Pas tracées : les profondeurs (33 cm d'assise, 42,5 cm au sol), illisibles de face ; les 38,5 cm entre les pieds avant au sol (les pieds, très écartés, sont nettement plus larges que l'assise : deux traits de longueurs différentes portant le même « 38,5 cm » se contrediraient) ; les 22 cm du dossier, qui ne sont pas une valeur du fournisseur. Les coordonnées restent à mesurer sur la base générée (constantes à `None` en tête du script, qui refuse de tracer tant qu'elles manquent).

**Textes alternatifs :** les 12 sont prêts dans `scratchpad/lot/17-tabouret-scandinave-coque-blanche-69-cm/alts.json` (hors vault), dans l'ordre des images.

## Reprise (après le retour du quota)

Polices : `F=/private/tmp/claude-501/-Users-redle-Desktop-Ecom-Brain/d6f86e86-f8d4-4578-bb6c-e27e1ccaca76/scratchpad/fonts`. Dossier de travail : `W=/private/tmp/claude-501/-Users-redle-Desktop-Ecom-Brain/d6f86e86-f8d4-4578-bb6c-e27e1ccaca76/scratchpad/lot/17-tabouret-scandinave-coque-blanche-69-cm`. Toutes les commandes partent de ce dossier v2. Les scripts PIL tournent avec `python3`, pas `python3 -I`.

1. **Génération** (deux files) :
   ```
   bash _travail/generer_codex.sh 01-ilot-deux-tabourets 02-fond-blanc-deux-angles 03-cotes-base 04-macro-coussin 06-profil > _travail/fileA.log 2>&1 &
   bash _travail/generer_codex.sh 07-gros-plan-dossier-assise 08-face 09-dos 10-gros-plan-dos 11-trois-quarts-avant 12-fond-avis > _travail/fileB.log 2>&1 &
   ```
   « QUOTA CODEX » (code 3) : relancer les images manquantes par `bash _travail/generer_web.sh <noms>` (Chrome 9444 : n'ouvrir que ses propres onglets, ne jamais fermer celui d'un autre, jamais `browser.close()`). Les deux bloqués : s'arrêter et le dire.
2. **Contrôle** de chaque image (brief § 5) ; essai rejeté gardé dans `_travail/<nom>-essaiN-<raison>.png`, prompt corrigé dans `ecrire_prompts.py`.
3. **Cotes** : `python3 _travail/cotes.py --mesure _travail/03-cotes-base.png`, remplir les constantes, puis `python3 _travail/cotes.py _travail/03-cotes-base.png 03-cotes.png`.
4. **Guide** : relever sur `06-profil.png` le bas des pieds (SOL), le dessus du coussin (SEAT) et un point du fond enfermé entre les pieds, l'anneau et l'assise, puis `MASQUE=1 python3 _travail/guide_hauteurs.py "$F" 06-profil.png 05-guide-hauteurs.png SOL SEAT "x,y;x,y"` ; regarder `05-guide-hauteurs-masque.png` (coque blanche : baisser ou monter le seuil, 7e argument, 14 par défaut) puis le supprimer.
5. **Carte** : `python3 _travail/carte_avis.py "$F" _travail/12-fond-avis.png 12-avis-client.png [y]` (y = haut de la carte, 330 par défaut, à descendre si la carte couvre un objet).
6. **Mise en ligne** (brief § 6) : sauvegarde GraphQL des médias v1 dans `scratchpad/sauvegarde-produit/tabouret-scandinave-coque-blanche-69-cm-v1-medias.json` ; 12 JPEG qualité 86 nommés `tabouret-de-bar-scandinave-coque-blanche-69-cm-lot-de-2-<NN-nom>.jpg` dans `$W/jpg/` ; `python3 scratchpad/outils/carrousel_un.py gid://shopify/Product/16370322997573 "$W/jpg" "$W/alts.json"` ; une seule vérification `curl -s https://le-tabouret-de-bar.com/products/tabouret-de-bar-scandinave-coque-blanche-69-cm-lot-de-2.json` ; puis `carrousel` et `alts` dans `fiches-produits/tabouret-scandinave-coque-blanche-69-cm.json`, `planche-contact.jpg`, tableau de contrôle et section « En ligne » ci-dessous.

Noms des 12 images, dans l'ordre : `01-ilot-deux-tabourets`, `02-fond-blanc-deux-angles`, `03-cotes`, `04-macro-coussin`, `05-guide-hauteurs`, `06-profil`, `07-gros-plan-dossier-assise`, `08-face`, `09-dos`, `10-gros-plan-dos`, `11-trois-quarts-avant`, `12-avis-client`.

| # | Fichier | Contrôle |
|---|---|---|
| 1 | `01-ilot-deux-tabourets.png` | à générer |
| 2 | `02-fond-blanc-deux-angles.png` | à générer |
| 3 | `03-cotes.png` | base `_travail/03-cotes-base.png` à générer, puis `_travail/cotes.py` |
| 4 | `04-macro-coussin.png` | à générer |
| 5 | `05-guide-hauteurs.png` | `_travail/guide_hauteurs.py`, après l'image 6 |
| 6 | `06-profil.png` | à générer |
| 7 | `07-gros-plan-dossier-assise.png` | à générer |
| 8 | `08-face.png` | à générer |
| 9 | `09-dos.png` | à générer |
| 10 | `10-gros-plan-dos.png` | à générer |
| 11 | `11-trois-quarts-avant.png` | à générer |
| 12 | `12-avis-client.png` | fond `_travail/12-fond-avis.png` à générer, puis `_travail/carte_avis.py` |
