# Fiches produit — Estrora (niche luminaires)

Contenu et pages produit dérivés de la maquette validée le 7 septembre 2026
(`maquette-src/valide/2026-09-07-fiche-produit/`). Tout est en brouillon : aucun prix
n'est fixé, aucun produit ne doit passer en `ACTIVE`.

## Comment c'est fabriqué

| Fichier | Rôle |
|---|---|
| `products.shared.mjs` | constantes partagées (échelle du simulateur, mentions expédition et garantie) |
| `products.data.mjs` | contenu des deux produits Temu + assemblage de la liste finale |
| `products.aliexpress.mjs` | contenu des six produits AliExpress |
| `build-pages.mjs` | injecte ce contenu dans la maquette validée → `fiche-pc.dc.html` et `fiche-mobile.dc.html` |
| `build-docs.mjs` | écrit `fiche.md` (copie lisible) et `sources.json` (traçabilité) |

    node build-pages.mjs && node build-docs.mjs

Chaque substitution de `build-pages.mjs` est vérifiée : si un motif de la maquette a changé,
le script s'arrête au lieu de laisser passer la copie de démonstration. Un contrôle final
refuse toute page où subsisterait `travertin`, `[VALEUR]`, `jours ouvrés` ou une promesse de
livraison offerte.

## Rendu de contrôle

Les captures sont dans `../screenshots/produits/`. Les images étant en chemin relatif, le
rendu se fait par un petit serveur local :

    python3 -m http.server 8899        # depuis Niches/luminaires/
    node ../maquette-src/render.mjs <produit>/fiche-pc.dc.html <produit>/_render-pc.html
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new \
      --hide-scrollbars --virtual-time-budget=15000 --force-device-scale-factor=0.5 \
      --window-size=1440,7800 --screenshot=out.png \
      "http://127.0.0.1:8899/produits/<produit>/_render-pc.html"

## État du lot

| Source | Nom Estrora | Variantes | État |
|---|---|---|---|
| Temu `601100366703821` | Atelier 27 | 9 coloris · Ø 27 cm | Prêt à arbitrer — prix et délai à fixer |
| Temu `601103756215229` | Nébuleuse 32 | blanc · 32 × 19,5 cm | **Bloqué** — délai fournisseur 23 à 42 jours ouvrés |
| AliExpress `1005010439434189` | Pivot 350 | 2 versions · 20/30/40/50 cm | Prêt à arbitrer — prix et délai à fixer |
| AliExpress `1005007059518926` | Reflet | 3 finitions · 40/60 cm | **Bloqué** — aucun indice de protection annoncé pour un usage salle de bain |
| AliExpress `1005009508646245` | Halo Lin | blanc · Ø 45/58/70 cm | **Bloqué** — délai fournisseur 12 octobre au 8 novembre |
| AliExpress `1005007456795468` | Cercle | 3 finitions · Ø 20/30 cm | Prêt à arbitrer — contradictions fournisseur listées |
| AliExpress `1005010305622556` | Linéa | 2 teintes · 55 à 145 cm | Prêt à arbitrer — prix et délai à fixer |
| AliExpress `1005005192168697` | Nuage | blanc · 3 formats | **Bloqué** — matière contradictoire (papier ou plastique) |

Le détail de ce qui manque produit par produit est dans chaque `fiche.md`, section
« Informations encore inconnues », et dans `sources.json`, clés `unknowns` et `blocking`.

## Décisions à prendre par Raji

1. **Prix de vente TTC** des huit produits : aucune fiche n'a de prix.
2. **Politique d'expédition.** La maquette validée annonçait « livraison offerte » et
   « expédition sous 2 jours ». Ces promesses ne sont pas encore décidées et n'ont donc pas
   été reprises : le bandeau affiche « Livraison — frais affichés avant paiement » et
   « Délai d'expédition — à confirmer avant mise en ligne ».
3. **Vente croisée.** Les blocs « Souvent choisi avec » et « Compléter la pièce » sont vides
   tant que le catalogue n'est pas figé.
4. **Trois produits bloqués** (Nébuleuse 32, Reflet, Nuage) et un quatrième au délai
   inacceptable (Halo Lin) : les garder en brouillon ou chercher une autre source.

## Règles appliquées

- Images : uniquement celles des fournisseurs, aucune image générée, aucun visage d'homme
  visible, aucune femme. Vérification visuelle faite planche par planche.
- Aucune note, aucun avis, aucun volume de vente, aucun prix barré, aucun stock, aucun
  compte à rebours repris du fournisseur.
- Toute valeur non lisible sur la fiche fournisseur est écrite « non communiquée ».
- Les contradictions du fournisseur sont publiées telles quelles au lieu d'être tranchées.
- Un abat-jour seul n'est jamais présenté comme une suspension complète.
