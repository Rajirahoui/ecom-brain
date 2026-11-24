---
type: plan
campagne: 31
canal: google
marche: FR
cerveau: NICHE
statut: valide-2026-11-24
date: 2026-11-24
---

# Campagne 31 : le profil Maison Rivet, sur un objet du quotidien

> Hub : [[04_CERVEAU_NICHE_ET_SOURCING/00_Cerveau NICHE]] · recette : [[04_CERVEAU_NICHE_ET_SOURCING/Recette recherche produit (Assistant)]] · grille : [[04_CERVEAU_NICHE_ET_SOURCING/Validation_Niche_Google_SEO/Criteres_Volumes_et_Intention]]

## 1. Demande

Raji, 24/11, en réponse au futon retenu par la campagne 30 : « on est en France, prends un produit utilisé assez souvent ». Le futon sort : peu de foyers français en ont un. Le profil de la campagne 30 reste, avec une condition de plus.

## 2. Le profil cherché

Les sept critères de la campagne 30 (tête ≥ 15 000, spécialiste DA < 25 dans le top 3, mono-produit au Shopping, catalogue large, Q3 Shopping ≥ 100 €, coefficient ≥ ×3, creux ≥ 50), plus :

8. **Un objet courant en France, utilisé au moins chaque semaine.** Pas d’objet de culture étrangère, pas d’achat de projet.

## 3. Vivier (17 têtes jamais mesurées, plus l’osmoseur ajouté en cours)

Les 607 têtes des campagnes 1 à 30 ont été relues : la poubelle, l'étendoir, l'oreiller, le surmatelas, le drap-housse, la poêle, la cocotte, le couteau, la chaise de bureau, le tapis de bain, le rideau de douche, le porte-serviette, le panier à linge et la table à repasser sont déjà morts, et ne sont pas rouverts. La batterie de cuisine et la casserole sont laissées à la niche poêle inox.

Chambre : housse de couette, parure de lit, couette · Salle de bain : serviette de bain · Table et cuisine : ménagère (couverts), service de vaisselle, moulin à poivre, boîte à pain, égouttoir à vaisselle, tabouret de bar, chaise de salle à manger · Courses et entrée : chariot de courses, paillasson, escabeau · Travail : sac à dos ordinateur, lampe de bureau, support d'écran.

## 4. Déroulé

Celui de la campagne 30 : criblage `keyword_overview` (arrêt au premier seuil raté), G8 au Shopping, SERP en cache, AliExpress sur les finalistes, puis clôture (`rows.json` → `build_recherche.py`, `fiches.json` → `candidats_json.py`, Synthèse, journal, commit).

## 5. Contraintes

- Ubersuggest ≤ 35 rapports (compteur du jour : 49 sur 100 à l'ouverture).
- Gate HALAL avant la mesure. Grille non assouplie.
- Rien dans `Niches/`, aucune publication.
