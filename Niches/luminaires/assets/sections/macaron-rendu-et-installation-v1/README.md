# Macaron — rendu et installation v1

Passe produite le **2026-09-16** avec l'outil intégré `imagegen`, sans écriture Shopify.

## Livrables

- `rendu-01-sejour-familial-22m2.png` — trois Moutarde et rose au-dessus d'une table familiale.
- `rendu-02-cuisine-ilot-cottage.png` — deux Bleu ciel et jaune au-dessus d'un îlot.
- `rendu-03-coin-repas-jourdain.png` — deux Rose et marine au-dessus d'un coin repas compact.
- `rendu-04-salle-manger-mur-bleu.png` — trois Anthracite et marine dans une salle à manger du soir.
- `inst-01-coupez-le-courant.png` — disjoncteur d'éclairage abaissé.
- `inst-02-fixez-et-raccordez.png` — platine fixée, deux connecteurs fermés, rosace intacte encore abaissée.
- `inst-03-posez-l-ampoule.png` — produit monté, rosace fermée et luminaire allumé.
- `alts.json` — textes alternatifs des sept images.

## Verrous appliqués

- Deux coques mates, disque/anneau LED clair continu et câble textile noir fin.
- Petite taille : coque haute cylindrique ; tailles moyenne et grande : coque haute en bol.
- Un seul modèle par image, comptes `3 / 2 / 2 / 3`.
- Anneau LED blanc chaud visible sur chaque suspension allumée.
- Aucun extérieur, personne, main, texte, logo, prix, cote ni avis.
- Raccordement : deux connecteurs fermés, aucun cuivre ou conducteur dénudé visible.
- Séquence corrigée après retour de Raji : l'étape 2 montre le raccordement **avant** fermeture, rosace entière abaissée ; l'étape 3 montre la rosace fermée affleurante. Aucune coupe ni ouverture permanente dans la rosace.

## Statut

**QC visuel et technique réussi — brouillon local sous réserve de droits des quatre photographies Houzz utilisées comme bases.** Les rendus ne sont pas branchés à Shopify.

## QC final — 2026-09-16

- [x] 7 PNG carrés de 1254 × 1254 px.
- [x] 7 hashes MD5 uniques.
- [x] Comptes conformes : `3 / 2 / 2 / 3`, un seul modèle par rendu.
- [x] Deux coques, anneau LED continu et câble noir lisibles sur chaque produit.
- [x] Accord décor/modèle : chêne-terre cuite, cuisine claire-bois, bois-rose-marine, mur bleu-charbon.
- [x] Pièces habillées et cadrages rapprochés ; produit porté à environ 20–27 % de hauteur après correction.
- [x] Aucun extérieur, personne, main, texte, logo, cote, prix ou filigrane.
- [x] Étape 2 : deux connecteurs fermés, zéro cuivre visible, rosace entière abaissée ; étape 3 : rosace fermée affleurante.
- [x] Quatre logements distincts, aucun décor du carrousel `macaron-v1` repris.

`python3 _Scripts/decors_utilises.py luminaires` conserve six collisions historiques entre `cercle-v1` et `silex-30-v1`, sans aucune collision impliquant cette passe.

Les sources et leur droit non démontré sont tracés dans `RECHERCHE-DECORS.md`. Les prompts finaux et les corrections sont dans `PROMPTS.md`.
