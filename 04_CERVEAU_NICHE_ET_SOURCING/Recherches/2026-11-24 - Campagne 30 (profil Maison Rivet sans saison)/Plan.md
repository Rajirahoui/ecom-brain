---
type: plan
campagne: 30
canal: google
marche: FR
cerveau: NICHE
statut: valide-2026-11-24
date: 2026-11-24
---

# Campagne 30 : le profil Maison Rivet, sans la saison

> Hub : [[04_CERVEAU_NICHE_ET_SOURCING/00_Cerveau NICHE]] · recette : [[04_CERVEAU_NICHE_ET_SOURCING/Recette recherche produit (Assistant)]] · grille : [[04_CERVEAU_NICHE_ET_SOURCING/Validation_Niche_Google_SEO/Criteres_Volumes_et_Intention]]

## 1. Demande

Raji, 24/11, après la campagne 29 : « ce genre de niche, il faut l'analyser pour trouver la bonne niche ». Le porte-manteau est un **profil à chercher**, pas un cas à juger. Go donné le jour même (option recommandée : vivier « maison »).

## 2. Le profil cherché (extrait de c29)

1. Une tête d'achat sur un objet utile de la maison : ≥ 15 000/mois (8 000 toléré avec une grappe ≥ 30 000), intention transactionnelle ou commerciale.
2. Une SERP tenue par de petits spécialistes : un domaine indépendant de DA < 25 dans le top 3 organique.
3. Des annonceurs Shopping qui sont des Shopify mono-produit (« Votre X », « Mon X », nom du produit dans le domaine).
4. Un catalogue large possible : des sous-requêtes qui font des collections.
5. Une gamme à 100 € ou plus dans le Q3 du Shopping de la tête (règle G8 de c29).
6. Un coefficient AliExpress ≥ ×3 sur un modèle dont le titre nomme le produit.
7. **Ce qui manquait au porte-manteau** : creux 12 mois ≥ 50 % du pic (V7).

## 3. Déroulé (le moins cher d'abord)

1. **Vivier** : ~30 têtes d'objets utiles de la maison, jamais mesurées ou restées « à mesurer » (housse de canapé c6, futon c11, lit cabane c16). Sources : les boutiques mono-produit du relevé c24 (200 Shopify déco à balise Google Ads), plus les rayons salle de bain, rangement, chambre, salon, entrée, buanderie. Les morts des campagnes passées ne sont pas rouverts.
2. **Criblage** `keyword_overview` (1 rapport par tête) : volume, intention, SD, creux sur pic. Arrêt au premier seuil raté.
3. **G8** au Shopping (`udm=28`, Chrome visible, consentement refusé, 9 s entre requêtes, 10 requêtes au plus par session) : Q3 ≥ 100 €, et lecture des marchands (mono-produit ou non).
4. **SERP** (`serp_analysis` en cache) sur les survivantes : spécialiste DA < 25 dans le top 3.
5. **AliExpress** et marge sur les finalistes.
6. Clôture : `rows.json` → `build_recherche.py`, `fiches.json` → `candidats_json.py`, 0 case vide, `Synthèse.md`, journal, commit.

## 4. Contraintes

- Ubersuggest ≤ 60 rapports pour la campagne (le compteur du jour est déjà à 33 sur 100).
- Gate HALAL avant la mesure. Grille non assouplie : une colonne sous le seuil = morte, colonne tueuse écrite.
- Rien dans `Niches/`, aucune publication.
