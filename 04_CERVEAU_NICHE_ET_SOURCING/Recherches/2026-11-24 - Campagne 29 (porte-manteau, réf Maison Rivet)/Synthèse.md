---
type: synthese
canal: google
marche: FR
campagne: 29
date: 2026-11-24
---

# Campagne 29 : porte-manteau (réf. Maison Rivet) et déco fonctionnelle × Google

> Ouverte le 2026-11-24 sur la demande de Raji : « analyse le porte manteau en niche seule et ce genre de niche déco d'intérieur ». Déclencheur : un ami de Raji vend des porte-manteaux en Google Ads + SEO (`maison-rivet.com`, 1 200 € de CA en 18 jours au 2e mois, déclaré).
> Plan validé : `Plan.md` · démontage : `Teardown — Maison Rivet.md` · classeur : `Recherche.xlsx` (26 lignes, 0 case vide) · données : `_donnees/` · hub : [[04_CERVEAU_NICHE_ET_SOURCING/00_Cerveau NICHE]]

## Verdict en une ligne

**Aucune niche retenue : 26 têtes instruites, 26 mortes.** Le porte-manteau meurt sur la saison (V7, creux d'été à 37 % du pic). La déco fonctionnelle meurt sur le panier (G8 : aucune tête n'a un Q3 Shopping à 100 € ou plus).

## 1. Le porte-manteau, ligne de référence

| Critère | Mesure (24/11) | Lecture |
|---|---|---|
| Volume | `porte manteau` 49 500, `mural` 33 100, `sur pied` 18 100 | ✅ |
| Intention, SD | Transactional, SD 33 (sur pied : 25) | ✅ |
| SERP | 4 spécialistes Shopify : patere-murale.fr (n°1 sur `mural`), le-porte-manteau.com, votreportemanteau.com (n°1 sur `sur pied`, DA 4), portemanteauxfactory.com. IKEA seule enseigne en tête | ✅ marché ouvert, mais déjà occupé |
| Shopping | `porte manteau` médiane 45,95 €, Q3 119,90 € · `sur pied` médiane 59,95 €, Q3 120,96 € · `mural` Q3 62,99 € | ⚠ une bande étroite de 100 à 120 €, sur le sur pied seulement |
| Plancher | enseignes et marques en direct à 23,99-31,90 € (sur pied), 11,90 € (mural) | le rayon à 100 € et plus appartient aux nichés en annonces Shopping |
| AliExpress | sur pied doré base marbre 39,19 € (×3,0 à 119 €) · modèle branche 15,59 € (×7,6) | marge : le marbre ne tient pas 45 % nets (CAC max −0,65 €), la branche oui |
| **Saison** | **creux juin-juillet 27 100 contre 74 000 de novembre à janvier : 37 sur 100** | ❌ **V7**, plancher 50 (même mort que la lampe solaire en c25) |

**La contradiction à trancher par Raji.** Maison Rivet vend, et la grille dit non. Les deux sont vrais : il a ouvert le 05/09 et lancé ses annonces le 29/10, en pleine montée de la demande. Ses 1 200 € sont faits au plateau d'hiver, et l'été perd 63 % des recherches. Ses annonces sont de format Image (Shopping ou PMax) et tournent depuis moins d'un mois : c'est une preuve de vente, pas encore une preuve de rentabilité. Son trafic SEO est de 7 visites par mois : les ventes viennent des annonces.

**Ce qui le rouvrirait** : accepter un store saisonnier (actif d'octobre à février), ce que V7 interdit aujourd'hui sur le canal Google.

## 2. Le vivier déco fonctionnelle (25 têtes)

Source du vivier : les types du catalogue Maison Rivet (crochet, patère, portant, banc, penderie, étagère de salle de bain), puis les objets utiles de la maison. Les morts des campagnes 6, 18, 24, 25 et 26 n'ont pas été rouverts, sauf `claustra`, re-mesuré par erreur et reconfirmé mort.

| Colonne tueuse | Têtes |
|---|---|
| **G8, panier** (Q3 Shopping sous 100 €) | portant à vêtements (Q3 84 €), porte-serviette (53 €), vide-poche (37,50 €), porte-papier toilette (30,50 €), crochet mural (26,82 €), cache-pot (26,50 €) |
| **Intention** (Informational ou Navigational) | dressing (165 000), boîte aux lettres (90 500), paravent, claustra, patère |
| **G3, SD > 35** | penderie (36), horloge murale (36), étagère de salle de bain (41), meuble d'entrée (53) |
| **V7, saison** | porte-bijoux (24), porte-revues (36), valet de chambre (45) |
| **V1, volume** | banc d'entrée, porte-parapluie, porte-bouteilles, support à plantes, porte-clés mural, support vélo mural, échelle décorative |

**Ce que la campagne apprend.** Sur l'objet utile de la maison, le motif de mort n'est ni la SERP ni le volume : c'est le **ticket**. Le rayon de chaque requête affiche 10 à 50 €, et le palier à 100 € n'existe que là où l'objet devient un meuble (sur pied, portant, banc), qui à son tour meurt sur la saison, la SD ou le coefficient. Ne pas relancer une campagne « petit rangement déco » sans une porte qui échappe au prix.

## 3. Top 5

| Rang | Ligne | Statut |
|---|---|---|
| #1 | Aucune niche retenue | rien à lancer |
| #2 | Portant à vêtements | mort G8 ; seul candidat que rouvrirait un retour de G8 au seul panier construit (49 500, SD 26, creux 55, n°2 des ventes de Maison Rivet à 148,90 €) |
| #3 | Porte-manteau | mort V7 ; seul veto ; rouvrable si Raji accepte un store saisonnier |

## 4. Limites du relevé

- Trends bloqué par IP (constaté depuis c20) : la saisonnalité est lue sur la série Ubersuggest de 12 mois, proxy nommé comme tel.
- SERP lues sur le cache Ubersuggest (03-04/10), sans rafraîchissement payant.
- Playwright indisponible et Claude in Chrome sans réponse : relevés par `_Scripts/cdp_headless.py`, consentement Google refusé.
- Délai fournisseur et poids des sur pied non lus (fiches AliExpress à ouvrir une par une) : V4 reste en attente.
- La règle G8 appliquée ici : offre construite à 100 € ou plus **et** dans le Q3 du Shopping de la tête. Elle concilie la décision du 16/09 (panier construit) et la correction du 15/10 (panier lu au Shopping de la tête). La médiane seule, comme en c24, tuerait aussi le porte-manteau.
- Quota : 32 rapports Ubersuggest sur 60.
