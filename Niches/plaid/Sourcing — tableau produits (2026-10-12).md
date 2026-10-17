---
type: sourcing
niche: "Plaid"
date: 2026-10-12
source: "AliExpress (fiches lues au Chrome visible, prix et livraison par taille vers la France), Amazon.fr (60 à 70 annonces par rayon) ; données : _donnees/sourcing.json"
---

# Sourcing Douce Veillée : prix d'achat, plancher français, coefficient

> Règle du vault (`04_CERVEAU_NICHE_ET_SOURCING/Sourcing_et_Fournisseurs/Epreuve_Economique_Amont.md` § 5) : prix de vente posé **5 % sous la médiane française**, coefficient visé **×2,5 à ×5,5** sur le prix d'achat livré. Entité en franchise de TVA : le prix affiché est le montant encaissé.

## 1. Plancher français (Amazon.fr, médiane des annonces)

| Rayon | Min | Médiane | 3e quartile |
|---|---|---|---|
| plaid canapé | 6,99 € | 21,84 € | 26,99 € |
| plaid polaire | 4,39 € | 21,91 € | 29,74 € |
| plaid noël | 6,65 € | 24,35 € | 32,49 € |
| plaid sherpa | 12,99 € | 29,99 € | 37,99 € |
| plaid tartan | 8,95 € | 29,99 € | 41,00 € |
| coffret cocooning | 5,95 € | 29,90 € | 37,99 € |
| plaid grosse maille | 17,99 € | 33,69 € | 41,74 € |
| plaid fausse fourrure | 11,14 € | 39,99 € | 59,99 € |
| chaussettes cocooning antidérapantes | 5,99 € | 11,99 € | 14,98 € |
| bougie parfumée pot verre couvercle bois | 4,59 € | 21,90 € | 32,79 € |

## 2. Meilleures offres AliExpress livrables en France

| Produit | Annonce | Taille | Achat livré | Délai affiché | Vente (règle) | Coefficient | Au 3e quartile |
|---|---|---|---|---|---|---|---|
| Veillée grosse maille à franges | [1005007476653501](https://fr.aliexpress.com/item/1005007476653501.html) | 127 × 172 | 23,79 € | 19-22 oct, Colissimo | 32,01 € | ×1,35 | ×1,67 |
| Flocon fausse fourrure | [1005010012846690](https://fr.aliexpress.com/item/1005010012846690.html) | 150 × 200 | 27,59 € | 19-27 oct | 37,99 € | ×1,38 | ×2,07 |
| Cocon sherpa double face | [1005009837085292](https://fr.aliexpress.com/item/1005009837085292.html) | 150 × 200 | 32,59 € | 19-27 oct | 28,49 € | ×0,87 | ×1,11 |
| Brume polaire corail | [1005011624426524](https://fr.aliexpress.com/item/1005011624426524.html) | 100 × 150 | 13,19 € | 17-21 oct, Colissimo | 20,81 € | ×1,58 | ×2,14 |
| Chalet tartan | [1005007603380877](https://fr.aliexpress.com/item/1005007603380877.html) | 150 × 200 | 25,79 € | 19-22 oct, Colissimo | 28,49 € | ×1,10 | ×1,51 |
| Sapinière Noël (flanelle imprimée) | [1005007404421104](https://fr.aliexpress.com/item/1005007404421104.html) | 130 × 150 | 13,89 € | 19-22 oct | 23,13 € | ×1,67 | ×2,22 |
| Chaussettes antidérapantes | [1005007987956122](https://fr.aliexpress.com/item/1005007987956122.html) | 35-39 / 40-42 / 43-45 | 6,59 € | 17-21 oct, Colissimo | 11,39 € | ×1,73 | ×2,16 |
| Bougie aromathérapie en verre | [1005008144790687](https://fr.aliexpress.com/item/1005008144790687.html) | petite | 4,99 € | 22-29 oct | 20,80 € | ×4,17 | ×6,24 |

Alternatives relevées et plus chères : chenille tricot main 150 × 200 à 42,19 € ; fausse fourrure 1005009806597981 à 28,19 € ; polaire flanelle 150 × 200 à 28,99 € ; tartan 1005008905956900 à 28,59 € ; Noël 150 × 200 à 25,79 €. Tailles non livrables en France sur certaines annonces (grosse maille 130 × 230, fourrure 100 × 150 et 180 × 200, polaire 120 × 200 et 150 × 200 sur l'annonce corail) : **la grille des tailles du site doit suivre ce qui est livrable**, pas l'inverse.

## 3. Verdict

- **Aucun plaid n'atteint ×2,5** au prix réglementaire. Le meilleur est la fausse fourrure à ×2,07, et seulement si on vend au 3e quartile (57 €), donc au-dessus de la règle.
- Les grands formats (150 × 200 et plus) sont les pires : AliExpress y vend presque au prix du détail français. C'est le constat déjà écrit dans `aliexpress-nest-pas-un-grossiste` (coefficient médian ×2,23, et pire sur le textile volumineux).
- **La bougie** est le seul article qui passe (×4,17), mais l'annonce est une petite bougie d'aromathérapie dont l'étiquetage CLP et allergènes n'est pas démontré : non utilisable en l'état.
- **Le coffret** : coût Soirée ≈ 23,79 + 6,59 + bougie conforme (non relevée) + boîte et assemblage (non relevés), soit ≥ 40 € avant assemblage. À 79 € : ×2 au mieux, et 79 € est **2,6 fois la médiane coffret** du marché (29,90 €).
- **Assemblage du coffret** : impossible en dropshipping AliExpress (trois vendeurs, trois colis). CJdropshipping propose des boîtes et un regroupement à la commande : **devis non relevé**.

## 4. Ce qui pourrait encore sauver la niche (à mesurer, pas à supposer)

1. **Devis CJdropshipping ou agent 1688** sur 4 références phares (grosse maille, fausse fourrure, polaire, chaussettes) avec livraison France et assemblage coffret. Seuil : achat livré ≤ 40 % du prix de vente visé.
2. **Positionnement au-dessus de la médiane**, porté par le coffret famille, seul sur le marché : contraire à la règle du § 5, décision de Raji uniquement.
3. Sinon, la niche reste ce que la grille disait le 11/10 : morte au plancher.

## 5. Décision de Raji (2026-10-12) et grille de prix

Raji accepte un coefficient **un peu sous ×2,5** (« pas grave si c'est un peu en dessous ») : visée **≈ ×2**, prix posés près du **3e quartile** français et non sous la médiane. Décision propre à Douce Veillée, elle ne modifie pas la règle du vault.

| Produit | Taille vendue | Achat livré | Prix proposé | Coefficient | Repère FR (3e quartile) |
|---|---|---|---|---|---|
| Flocon fausse fourrure | 150 × 200 | 27,59 € | 59 € | ×2,14 | 59,99 € |
| Brume polaire | 100 × 150 | 13,19 € | 29 € | ×2,20 | 29,74 € |
| Sapinière Noël | 130 × 150 | 13,89 € | 29,90 € | ×2,15 | 32,49 € |
| Cocon sherpa | 100 × 120 | 16,59 € | 35 € | ×2,11 | 37,99 € |
| Chaussettes antidérapantes | 3 pointures | 6,59 € | 14,90 € | ×2,26 | 14,98 € |
| Veillée grosse maille | 127 × 172 | 23,79 € | 49 € | ×2,06 | 41,74 € (au-dessus) |
| Coffret Soirée | Veillée 127 × 172 + bougie + chaussettes | ≈ 40 € (bougie et assemblage non relevés) | 79 € | ≈ ×2 | marché 29,90 à 37,99 € |

**Trop loin même au 3e quartile, à re-sourcer ou retirer :**
- Chalet tartan 150 × 200 (25,79 €, ×1,51 au 3e quartile) : chercher un tartan plus petit ou moins cher.
- Cocon sherpa 150 × 200 (32,59 €, ×1,11) : ne vendre que le petit format.
- Tous les grands formats (150 × 200 et plus) hors fausse fourrure : AliExpress y est au prix du détail.
- **Coffret Veillée en famille** : Veillée n'existe pas en 220 × 240 livrable ; avec une fausse fourrure 200 × 230 (35,79 €) + 4 paires (26,36 €) + bougie + boîte, le coût dépasse 70 €, soit ×1,7 à 119 €. À repenser (prix 139 à 149 € ou plaid plus petit).

**Conséquence sur le site** : les tailles affichées doivent devenir les tailles livrables (Veillée 127 × 172, polaire 100 × 150, Noël 130 × 150, sherpa 100 × 120, fourrure 150 × 200). Le guide des tailles et la collection « Lit et grands formats » sont à revoir en conséquence.
