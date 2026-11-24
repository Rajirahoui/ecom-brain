---
type: plan
campagne: 29
canal: google
marche: FR
cerveau: NICHE
statut: valide-2026-11-24
date: 2026-11-24
---

# Campagne 29 : porte-manteau (référence Maison Rivet) et déco fonctionnelle × Google

> Hub : [[04_CERVEAU_NICHE_ET_SOURCING/00_Cerveau NICHE]] · recette suivie : [[04_CERVEAU_NICHE_ET_SOURCING/Recette recherche produit (Assistant)]] · grille : [[04_CERVEAU_NICHE_ET_SOURCING/Validation_Niche_Google_SEO/Criteres_Volumes_et_Intention]]

## 1. La demande et son pourquoi

Raji, 24/11 : « analyse le porte manteau en niche seule et ce genre de niche déco d'intérieur ».

Pourquoi : un ami de Raji vend des porte-manteaux en Google Ads + SEO, **1 200 € de CA en 18 jours, au 2e mois, en phase de montée** (déclaré par Raji, non vérifiable de l'extérieur). Boutique : `maison-rivet.com`. C'est la preuve qu'on part de quelque chose qui se vend, pas d'une catégorie imaginée.

Version choisie par Raji : **référence + niches voisines** (option recommandée).

## 2. Ce qu'on sait déjà (24/11)

**Ubersuggest, FR, 1 rapport consommé** (`_donnees/ubersuggest_porte_manteau_2026-11-24.json` à écrire au démarrage) :

| Requête | Volume | SD | CPC | Intention |
|---|---|---|---|---|
| `porte manteau` | 49 500 | 33 | 0,32 € | transactionnelle |
| `porte manteau mural` | 33 100 | 23 | 0,28 € | transactionnelle |
| `porte manteau en pied` | 18 100 | **41** (> butée 35) | 0,29 € | non renseignée |
| `porte manteau design` | 2 400 | 17 | 0,84 € | transactionnelle |

La grappe est pleine de requêtes d'enseignes (IKEA 9 900 + 8 100, Action, Gifi, Conforama, Leroy Merlin, Castorama, Maisons du Monde, Lidl, BUT), et le CPC à 0,32 € dit un rayon bon marché. Même profil que `etagere murale`, tuée deux fois (c6 : SERP d'enseignes, plancher 14,99 € ; c24 : médiane Shopping 24,99 €).

**Maison Rivet, lu en public le 24/11** (`/products.json` + tri `best-selling`) : Shopify mono-niche « porte manteau », **386 produits** publiés du 05/09 au 23/11, balise Google Ads `AW-` présente. Types : crochet mural 132, porte-manteau mural 51, sur pied 50, patère murale 47, portant 18, banc porte-manteau 13, penderie 19, rangement chaussures 5. Prix : médiane **44,90 €**, Q3 ~100 €. Best-sellers dans l'ordre : mural noyer massif 48 €, portant métal à roulettes 148,90 €, mural bois 5 crochets 54,90 €, patère dorée inox 30,90 €, sur pied doré base marbre 70 €, banc noyer avec rangement chaussures 439,90 €. Anomalie : des `compare_at_price` sous le prix de vente (60 € barré 10,76 €), probablement le prix fournisseur saisi dans le mauvais champ (coefficient implicite ~×5,6, à vérifier, pas une donnée sourcée).

## 3. Objectifs, non-objectifs, anti-objectifs

**Objectifs**
1. Un verdict tranché sur le porte-manteau, ligne de référence (`reference: true`), grille Google sur 10.
2. Un vivier de 20 à 30 têtes de déco fonctionnelle mesurées de la même façon, verdict binaire pour chacune.
3. `Synthèse.md` (verdict en une ligne, Top 5), `Recherche.xlsx` à 0 case vide, `candidats.json`.

**Non-objectifs** : ouvrir une niche, écrire dans `Niches/`, publier quoi que ce soit, toucher un compte Google Ads, mesurer le canal Meta.

**Anti-objectifs** (échec même si tout est rempli)
- Assouplir la grille parce que l'ami vend. Sa vente est une donnée, pas une exemption : une colonne sous le seuil = morte, avec la colonne tueuse écrite. Si la grille tue le porte-manteau alors que Maison Rivet vend, on l'écrit comme **contradiction à trancher par Raji**, sans réserve maison.
- Rouvrir un mort des campagnes 6, 18, 24, 25, 26 sans donnée nouvelle écrite (étagère murale, miroir, tapis, vase, cadre, coussin, rideau, plante, bougeoir, meuble).
- Copier Maison Rivet : on lit sa structure et ses prix, on ne reprend ni ses fiches ni ses visuels.
- Une ligne non instruite dans le tableau.

## 4. Contraintes

- **Grille Google en vigueur** : tête ≥ 8 000 avec grappe ≥ 30 000 · intention transactionnelle ou commerciale · SD ≤ 35 (butée) · creux Trends ≥ 50 · **panier construit ≥ 100 €** (G8 se lit sur l'offre qu'on met en vente, décision du 16/09) · marge nette 45-65 % · un spécialiste dans le top 3 de la tête.
- **Gate HALAL avant toute mesure**, deux points propres au rayon :
  - **Contrefaçon** : le porte-manteau design est un rayon de copies (Vitra Hang-It-All, Eames, Thonet, HAY). Toute ligne AliExpress qui reprend un modèle d'éditeur est écartée.
  - **Images** : visuels natifs d'entrée (manteaux, sacs, personnes). On note qui apparaît ; nos visuels seront produits sans femme.
- **Plancher de détail relevé avant le sourcing** : IKEA, Action, Gifi, Lidl, Amazon FR, au bloc Shopping.
- **Le poids** : un sur-pied de 180 cm ou un banc est un colis de meuble. Le coefficient se mesure au coût livré réel (motif de mort n°1 du meuble en c18).
- **Outils** : Ubersuggest ≤ 60 rapports pour la campagne (1 consommé), Google Trends espacé et en comparatif, SERP et Shopping via Playwright, AliExpress en Chrome visible (fiches bloquées en headless), Google Ads Transparency pour les annonceurs (`?region=FR&domain=`). Pas de TrendTrack (fermé depuis le 14/11).

## 5. Approches considérées

| | Approche | Ce qu'elle coûte | Retenue |
|---|---|---|---|
| 1 | **Porte-manteau en référence + 20-30 voisines** | une longue session, ~60 rapports | ✅ choix de Raji : c'est exactement la demande |
| 2 | Porte-manteau seul, à fond | court | ✗ répond à la moitié de la demande |
| 3 | Voisines seulement, le porte-manteau laissé à l'ami | moyen | ✗ saute la référence. Le risque qu'elle évite reste écrit : ouvrir la même niche = acheter les mêmes mots-clés Google Ads que lui |

## 6. Déroulé

**A. Référence porte-manteau**
1. Démontage Maison Rivet : catalogue complet sauvegardé, best-sellers, annonces Google actives (nombre, type Search ou Shopping, durée médiane), mots-clés SEO positionnés (1 rapport Ubersuggest `domain_overview`).
2. SERP de `porte manteau` et `porte manteau mural` : qui tient le top 10 (enseignes, marketplaces, spécialistes Shopify), Maison Rivet y figure-t-il ?
3. Bloc Shopping des deux têtes : médiane, Q1, Q3.
4. Plancher de détail : IKEA, Action, Gifi, Amazon FR.
5. Trends 12 mois (saisonnalité rentrée ou hiver probable).
6. **Panier construit ≥ 100 €** : quelle offre le porte (sur pied design, portant, banc, lot mural + patères) et à quel prix le rayon la vend.
7. AliExpress : coût livré des équivalents des 5 best-sellers, titre lu avant de retenir un prix.
8. Marge nette, CAC max, ROAS au point mort, puis verdict.

**B. Vivier déco fonctionnelle**
- Source du vivier, dans l'ordre du protocole « partir de ce qui se vend » : les types du catalogue Maison Rivet, les autres boutiques mono-niche vues dans les SERP et dans Transparency, puis le criblage Ubersuggest.
- Mécanique visée : objet utile de la maison, catalogue large possible, palier design vendu au-dessus des enseignes.
- Pressenties, à cribler (aucune n'est retenue d'avance) : portant à vêtements, penderie ouverte, banc d'entrée, porte-serviettes, porte-clés mural, vide-poche, porte-parapluie, horloge murale, porte-revues, casier à vin mural, porte-papier toilette design, barre de cuisine à ustensiles, porte-vélo mural, support à plantes, porte-chapeaux.
- Criblage d'abord (volume, intention, SD), puis SERP et Shopping sur les survivantes, puis plancher, AliExpress, marge. Entonnoir attendu d'après c18 : quelques pour-cent, soit 1 à 3 vertes sur 30.

**C. Clôture** : `rows.json` → `python3 _Scripts/build_recherche.py`, `fiches.json` → `candidats_json.py`, contrôle 0 case vide, `Synthèse.md`, append `📜 Journal sessions`, commit.

## 7. Décisions prises sans demander (à corriger si besoin)

- Canal Google seul : l'ami vend en Ads et en SEO ; Meta n'est pas mesuré.
- Maison Rivet est la référence de lecture, pas un modèle à copier.
- Pas de sous-agents par défaut (budget). Sonnet seulement si un relevé parallèle fait vraiment gagner du temps.
- Le prix fournisseur apparent de Maison Rivet n'entre pas dans les calculs : seul le coût AliExpress relevé compte.

## 8. Laissé à l'exécution

L'ordre fin des relevés, le choix des 20-30 têtes après criblage, les offres panier testées.
