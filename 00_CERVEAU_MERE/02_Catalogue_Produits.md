---
type: gabarit
title: Catalogue produits consolidé — toutes niches
cerveau: MERE
updated: 2026-08-08
tags: [catalogue, sku, marge, fournisseurs]
---

# 📦 Catalogue produits consolidé

> **Mission.** Tenir la liste unique de tout ce qui est vendu ou testé, toutes niches confondues, avec les chiffres réels : prix TTC, coût de revient, marge, fournisseur, délai constaté, store d'accueil. Une fiche produit ne peut être plus vraie que la ligne de ce tableau.
> **Entrées** : devis et factures fournisseurs, commandes test réellement passées, exports Shopify des stores en ligne.
> **Sorties** : source unique des chiffres pour les fiches produit, les offres, les calculs de rentabilité et les décisions d'arrêt de niche. Contrôle final : [[00_CERVEAU_MERE/05_SHIP GATE]] § HALAL et § CRO.
> **Hub du cerveau** : [[00_CERVEAU_MERE/00_Orchestrateur]].

---

## 1. Règle de source — d'où viennent les chiffres

> [!danger] Une fiche produit ment si sa source ment
> Toute donnée publiée sur un store (dimensions, matière, poids, délai, disponibilité, prix de référence) descend de ce fichier. Un chiffre estimé ici devient un mensonge publié là-bas — interdit par [[00_CERVEAU_MERE/04_Conformité HALAL]] §2. Aucune valeur n'est arrondie « vers le haut », aucune n'est déduite d'un produit voisin.

| Donnée | Source admise | Source interdite |
|---|---|---|
| Dimensions, poids, matière, composition | fiche technique fournisseur + **mesure sur l'échantillon reçu** | photo de la page fournisseur, produit similaire, valeur « logique » |
| COGS | facture réelle (produit + port + frais de paiement + éventuels droits/taxes à l'import) | prix affiché en vitrine du fournisseur, prix négocié espéré |
| Délai réel | durée constatée entre paiement et livraison sur une **commande test** | délai annoncé par le fournisseur seul |
| Disponibilité | confirmation fournisseur datée | supposition de stock |
| Prix de référence barré | prix réellement pratiqué par la marque, avec période d'application | prix « conseillé », prix d'un concurrent, prix jamais appliqué |

### Statut de donnée (colonne obligatoire sur chaque fiche)

| Statut | Signification | Publiable sur un store |
|---|---|---|
| `vérifié` | mesuré ou constaté par la marque (échantillon reçu, commande test livrée) | oui |
| `déclaré` | fourni par le fournisseur, non encore vérifié | oui **uniquement** si formulé comme donnée fournisseur et non critique ; jamais pour un délai |
| `à vérifier` | non confirmé | non — la ligne ne part pas en fiche produit |

Un produit dont le **délai** n'est pas `vérifié` ne passe pas en statut `actif`.

## 2. Convention de SKU

Format : `NCH-FAM-000-VAR`

| Segment | Contenu | Règle | Exemple de forme |
|---|---|---|---|
| `NCH` | code niche, 3 lettres | figé à l'ouverture de la niche, jamais réattribué | `<XXX>` |
| `FAM` | famille de produit, 3 lettres | regroupe les produits interchangeables d'une même niche | `<YYY>` |
| `000` | numéro séquentiel dans la famille | incrémental, jamais recyclé même après retrait | `001`, `002` |
| `VAR` | variante (taille, coloris, capacité) | `STD` si variante unique | `<NOIR>`, `<L>`, `STD` |

Règles :

- Le SKU est **immuable** : un changement de prix, de fournisseur ou de store ne change pas le SKU. Un changement de produit physique crée un nouveau SKU.
- Un SKU retiré n'est jamais réattribué (sinon l'historique de marge et d'analytics devient faux).
- Même SKU dans le catalogue, dans Shopify et sur la facture fournisseur — sans exception, sinon le rapprochement des marges est impossible.
- Codes niches déjà attribués : à tenir dans le tableau §7 pour éviter les collisions.

## 3. Catalogue consolidé

Une ligne par SKU vendable. Prix affichés **TTC** (obligation FR/EU) ; la marge se calcule sur le HT.

| SKU | Niche | Produit | Statut | Prix TTC | Prix HT | COGS | Marge € | Marge % | Fournisseur | Délai réel | Statut donnée | Store Shopify |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `<NCH-FAM-001-STD>` | `<niche>` | `<nom commercial>` | `<test/actif/retiré>` | `<… €>` | `<… €>` | `<… €>` | `<… €>` | `<… %>` | `<fournisseur>` | `<… j constatés>` | `<vérifié/déclaré/à vérifier>` | `<store.myshopify.com>` |
| | | | | | | | | | | | | |

**Conventions de calcul** (à appliquer telles quelles, jamais improvisées) :

| Grandeur | Formule | Précision |
|---|---|---|
| Prix HT | `Prix TTC ÷ (1 + taux TVA)` | taux applicable à confirmer selon le régime de l'éditeur (franchise en base éventuelle) et la catégorie de produit |
| COGS | produit + port entrant + frais de paiement + emballage + droits/taxes à l'import | jamais le seul prix d'achat |
| Marge € | `Prix HT − COGS` | hors coût d'acquisition publicitaire |
| Marge % | `Marge € ÷ Prix HT` | sert de filtre de viabilité, seuil défini dans la stratégie générale |
| Marge nette après acquisition | `Marge € − coût d'acquisition par commande` | calculée en revue, pas dans ce tableau |

> [!warning] Le prix barré
> Une colonne « prix barré » n'est ajoutée que si un prix supérieur a **réellement** été pratiqué par la marque : noter alors le montant **et** les dates d'application. Sans ces deux informations, aucun prix barré ne s'affiche sur le store (HALAL §4 + droit de la consommation FR/EU).

## 4. Fiche produit détaillée (bloc à dupliquer par SKU)

```markdown
### <NCH-FAM-000-VAR> — <nom commercial>

| Champ | Valeur | Statut donnée | Source |
|---|---|---|---|
| Niche / store | <…> | — | — |
| Statut cycle de vie | <test / actif / retiré> | — | date de changement : <…> |
| Description factuelle (1 phrase, sans adjectif) | <…> | — | — |
| Matière / composition | <…> | <vérifié/déclaré> | <facture / mesure échantillon> |
| Dimensions (L × l × H) | <…> | <…> | <mesure du <date>> |
| Poids net / emballé | <…> | <…> | <…> |
| Pays d'origine | <…> | <…> | <document fournisseur> |
| Variantes disponibles | <…> | <…> | <…> |
| Prix TTC / HT | <…> | — | décision offre |
| COGS détaillé (produit + port + frais) | <…> | vérifié | facture <réf> |
| Fournisseur / référence chez lui | <…> | — | <lien ou contact> |
| MOQ | <…> | <…> | <…> |
| Délai constaté (commande test) | <… j> | vérifié | commande du <date>, reçue le <date> |
| Délai annoncé au client | <… j ouvrés, ≤ 30 j> | — | doit être ≥ délai constaté |
| Garantie / SAV | <…> | — | — |
| Images disponibles | <fournisseur / propres / générées> | — | conformes HALAL §5 : zéro visage d'homme, aucune femme |
| Points de vigilance | <casse, taille qui taille petit, odeur, notice absente…> | — | retours clients réels |
```

Règle : un champ vide reste vide. Un champ rempli « au plus probable » est un défaut plus grave qu'un champ manquant, parce qu'il devient invisible une fois publié.

## 5. Statuts & cycle de vie

| Statut | Définition | Conditions d'entrée | Conditions de sortie |
|---|---|---|---|
| `test` | en cours d'évaluation, publié ou non | échantillon reçu **ou** commande test lancée ; COGS connu | passe `actif` si délai vérifié + marge au-dessus du seuil ; sinon `retiré` |
| `actif` | vendable, publié sur un store en ligne | délai `vérifié` ≤ 30 j · marge % ≥ seuil défini en stratégie · fournisseur fiable · toutes données publiées `vérifié` | passe `retiré` selon critères d'arrêt |
| `retiré` | plus vendable | rupture fournisseur, délai qui dérape, marge insuffisante, qualité constatée mauvaise, non-conformité | jamais réactivé sans nouvelle commande test |

Un `retiré` conserve sa ligne **et sa raison de retrait** : c'est ce qui empêche de reprendre le même produit six mois plus tard en croyant l'avoir découvert.

| SKU retiré | Date | Raison précise | Fournisseur en cause |
|---|---|---|---|
| `<…>` | `<…>` | `<délai passé à … j / casse à réception / marge réelle … %>` | `<…>` |

## 6. Fournisseurs

| Fournisseur | Contact / plateforme | Produits (SKU) | Délai annoncé | Délai constaté | Nb commandes test | Taux d'incident | Paiement | Fiabilité |
|---|---|---|---|---|---|---|---|---|
| `<…>` | `<…>` | `<…>` | `<… j>` | `<… j>` | `<…>` | `<…>` | `<…>` | `<fiable / sous surveillance / écarté>` |

Règles :

- Aucun fournisseur ne passe `fiable` sans **au moins une commande test livrée** et mesurée (HALAL §6).
- Un fournisseur `écarté` garde sa ligne et sa raison.
- Un fournisseur dont le délai constaté dépasse le délai annoncé au client fait basculer tous ses SKU en `test` immédiatement, le temps de corriger l'annonce ou de changer de source.

## 7. Registre des codes niches

| Code | Niche | Store Shopify | Date d'attribution | Statut |
|---|---|---|---|---|
| `<XXX>` | `<…>` | `<…>` | `<…>` | `<actif / clos>` |

Un code de niche close n'est jamais réattribué.

## 8. Anti-patterns

1. **COGS = prix d'achat seul** — port, frais de paiement, emballage et droits oubliés : la marge affichée est fausse et toutes les décisions d'arrêt qui en découlent le sont aussi.
2. **Délai annoncé sur la foi du fournisseur** — sans commande test, le délai publié est une supposition. Une supposition publiée comme fait viole HALAL §6.
3. **Spécifications recopiées de la page fournisseur** — dimensions et matières non vérifiées finissent en description mensongère sur la fiche produit (HALAL §2).
4. **Prix barré décoratif** — montant jamais pratiqué, ou pratiqué sans traçabilité des dates. Interdit, sans discussion de conversion.
5. **SKU recyclé ou divergent entre catalogue et Shopify** — l'historique de marge et les analytics deviennent inexploitables.
6. **Ligne supprimée après retrait d'un produit** — perte de la mémoire d'échec ; le même mauvais produit revient.
7. **Chiffre laissé sans statut de donnée** — impossible de savoir ce qui est publiable ; par défaut, une donnée sans statut est traitée comme `à vérifier` et bloque la publication.
8. **Catalogue mis à jour seulement à la création du store** — les prix fournisseurs et délais bougent ; un catalogue périmé fait vendre à perte ou promettre un délai dépassé.

## 9. Definition of done

- [ ] Chaque SKU vendable a une ligne au §3, avec prix TTC, prix HT, COGS complet, marge € et marge %.
- [ ] Chaque ligne porte un `statut donnée` ; aucune ligne `à vérifier` n'est publiée sur un store.
- [ ] Chaque produit en statut `actif` a un délai **constaté par commande test**, ≤ 30 jours, et le délai annoncé au client est supérieur ou égal au constaté.
- [ ] Chaque SKU `actif` a sa fiche détaillée §4 renseignée, dimensions et matière mesurées ou explicitement marquées `déclaré`.
- [ ] Aucun prix barré sans montant réellement pratiqué **et** dates d'application.
- [ ] Chaque fournisseur du §6 a au moins une commande test mesurée avant de porter un SKU `actif`.
- [ ] Les SKU `retiré` conservent leur ligne et leur raison de retrait.
- [ ] SKU identiques entre ce catalogue, l'admin Shopify et les factures fournisseurs.
- [ ] Registre des codes niches §7 à jour, aucune collision.
- [ ] `updated` en frontmatter à la date de la dernière modification réelle.
