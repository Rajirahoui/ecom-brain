# Campagne 18 — meuble & aménagement intérieur : 25 niches toutes vertes

> **Pour l'exécutant :** plan repris avec `superpowers:executing-plans`. Étapes cochables.
> **Reprise après coupure :** l'état vit dans `_donnees/ledger.json` du dossier de campagne. Relire le ledger avant toute nouvelle mesure — ne jamais re-mesurer une tête déjà tranchée.

**But :** sortir **25 niches meuble/aménagement intérieur qui passent TOUS les gates**, chacune instruite à 100 %, livrées en `Recherche.xlsx` + `Synthèse.md`.

**Périmètre (tranché par Raji le 2026-09-14) :** élargi à l'aménagement — meuble structurel, aménagement fixe (verrière, cloison, dressing), meuble sur-mesure/configurable/dimensionné, mobilier de contrainte (petits espaces, PMR, gaming, télétravail).

**Archétype imposé :** ① problème → solution. Un objet décoratif pur ne passe jamais, quel que soit son volume.

**Outils, état au 2026-09-14 :** Ubersuggest MCP authentifié (tier0, locId **2250**, ~100 rapports/jour) · TrendTrack **API à sec** (1 crédit, reset 15/09 19 h 46) → **UI Playwright gratuite** · Playwright pour SERP, Shopping, Trends, AliExpress · `adstransparency.google.com/?region=FR&domain=<domaine>` pour G9.

**Dossier de campagne :** `04_CERVEAU_NICHE_ET_SOURCING/Recherches/2026-09-14 — Campagne 18 (meuble et amenagement interieur)/`

---

## Contraintes globales — tout gate ci-dessous est binaire

| Gate | Seuil exact | Source |
|---|---|---|
| **V1 volume** | tête ≥ **15 000**/mois FR, relevée **SANS accent** (les graphies ne s'additionnent pas) | Criteres_Volumes_et_Intention G1 |
| **V2 / G4 SERP** | au moins **un spécialiste Shopify dans le top 3 organique de la TÊTE** — pas d'une variante | erreurs-recherche-produit §10 |
| **G3 difficulté** | SD ≤ **35** (butée absolue), ≤ 30 = zone travaillable | G3 |
| **Intention** | `Transactional` ou `Commercial`. `Informational` = rejet, quel que soit le volume | G2 |
| **V7 saisonnalité** | creux hors pic ≥ **50** sur Trends 5 ans ET 12 mois. Profil en piques (plateau bas + pic isolé) = veto sec, aucune réserve | V7 |
| **Plancher détail FR** | le prix FR doit être fixé par des **boutiques nichées Shopify**, pas par IKEA/Conforama/Leroy/Action/Lidl. Relevé au **bloc Shopping**, **AVANT le sourcing** | plancher-detail-fr-tue-la-niche |
| **G8 panier** | ≥ **100 €** TTC réalisable. Sous 100 € = arrêt sans score | G8 |
| **Marge** | coefficient **×4** sur le prix d'achat livré | c17 |
| **Port** | chiffré en colonne, jamais estimé. Un port qui casse le ×4 tue la ligne | c13 panneau acoustique |
| **G9 ads** | ≥ **200 annonces Google FRANCE** (champ `google_active_ads`, jamais `fb_ad_number`) | erreurs §11 |
| **Délai** | fournisseur réel ≤ **30 j** | V4 |
| **HALAL images** | posé **à l'intake** : zéro femme sur l'imagerie native du marché, zéro visage d'homme visible | grille-stricte |
| **Charge émotionnelle** | ≥ 2/3 sur le test V6, et l'archétype ① écrit en une phrase | V6 |

**Règle de verdict :** une colonne sous le seuil = **MORT**, consigné avec la colonne tueuse. **Deux colonnes jaunes = mort, pas réserve.** Les réserves n'existent que là où une règle écrite les prévoit.

**Anti-doublon — ne rentrent pas :** bureau assis-debout · chaise de bureau ergonomique · lit cabane · lit superposé/mezzanine · lit Montessori · lit bébé évolutif · étagère murale · luminaire design · panneau acoustique · tête de lit · housses de canapé · rangement d'atelier · cave à vin.

---

## Étape 1 — Vivier (~120 têtes), construit à l'envers de l'imagination

**Fichier produit :** `_donnees/vivier.json` — `[{tete, sous_famille, source, probleme, halal_intake}]`

- [ ] 1.1 Extraire les têtes des boutiques meuble FR qui chiffrent : UI TrendTrack Playwright, `tab=all-shops&market=FR%3Dmain&minBestSellerPrice=100&maxBestSellerPrice=600&minProducts=5&maxProducts=200&minTraffic=2000`, catégorie Home & Garden. Relever best-sellers + similar shops.
- [ ] 1.2 Ajouter la **troisième voie** : sur-mesure, configurable, vendu à la dimension ou au cahier des charges — la seule famille que la distribution FR n'importe pas en conteneur, donc la seule où le plancher de détail n'est pas déjà posé.
- [ ] 1.3 Ajouter le mobilier **de contrainte** : petits espaces, sous-pente, studio, PMR/senior, gaming, télétravail, insonorisation, encombrement.
- [ ] 1.4 Passer chaque tête au **gate images HALAL** et au test « pourquoi personne ne la voit ? » AVANT toute mesure. Une niche évidente n'a pas d'angle.
- [ ] 1.5 Retirer les têtes de l'anti-doublon ci-dessus.

## Étape 2 — Criblage volume / intention / difficulté

**Fichier produit :** `_donnees/ledger.json` — une entrée par tête, avec sa date de mesure.

- [ ] 2.1 Pour chaque tête : `mcp__ubersuggest__keyword_overview(keyword=<SANS accent>, locId=2250, language=fr)`.
- [ ] 2.2 Consigner `search_volume`, `search_intent`, `seo_difficulty`, `cpc`, et les **13 `monthly_searches`** (ils donnent le premier ratio creux/pic gratuitement).
- [ ] 2.3 Appliquer V1 (< 15 000 = mort), l'intention (`Informational` = mort), G3 (SD > 35 = mort).
- [ ] 2.4 Quota : ~100 rapports/jour. Si épuisé, basculer sur l'interface web Ubersuggest via Playwright (`/api/get_token` donne le compteur exact) plutôt que d'attendre.

## Étape 3 — Qui tient la tête de SERP

- [ ] 3.1 Pour chaque survivante : `mcp__ubersuggest__serp_analysis(keyword, locId=2250, language=fr, limit=20)`.
- [ ] 3.2 Classer chaque occupant : marketplace · enseigne · marque · **spécialiste Shopify**.
- [ ] 3.3 Verdict G4 : **pas de spécialiste Shopify dans le top 3 de la tête = mort.** Une SD basse mesure l'optimisation des pages, jamais l'autorité des marques qui les possèdent.

## Étape 4 — Saisonnalité, sur la forme de la courbe

- [ ] 4.1 Google Trends France, **5 ans puis 12 mois**, via Playwright (`_Scripts/paa_google.py` montre le profil Chrome visible qui passe le captcha).
- [ ] 4.2 Lire le **creux hors pic**, pas la moyenne. Plateau bas + pic isolé = **V7 sec**, même si tout le reste est vert.

## Étape 5 — Plancher de détail FR (le tueur n°1, avant le sourcing)

- [ ] 5.1 Bloc Shopping Google FR sur la tête, via Playwright. Relever la **médiane** et les **trois prix les plus bas** avec leur vendeur.
- [ ] 5.2 Identifier qui fixe le prix : enseigne (IKEA, Conforama, But, Leroy, Action, Lidl, Maisons du Monde) ou **boutiques nichées Shopify**.
- [ ] 5.3 Enseigne au plancher et coefficient ×4 impossible = **mort**, colonne tueuse « plancher détail ».

## Étape 6 — Sourcing, port, marge

- [ ] 6.1 AliExpress Choice via Playwright — la **recherche passe, la fiche produit est bloquée par reCAPTCHA** : trier par ventes, relever prix/poids/délai depuis la liste, recouper sur Amazon FR.
- [ ] 6.2 Lien fournisseur obligatoire, forme `fr.aliexpress.com/item/<id>.html`. Catégorie bloquée sur AliExpress = **niche morte** (modèle drop halal, jamais de stock).
- [ ] 6.3 Chiffrer le **port réel** au poids et au volume. Le format long (> 1,5 m) se traite comme le panneau acoustique : chercher la version courte du marché avant de tuer.
- [ ] 6.4 Marge : prix posé 5 % sous la médiane, coefficient ×4, contribution nette après port, emballage, frais de paiement, provision retours.

## Étape 7 — G9, la preuve que la niche convertit sur la recherche

- [ ] 7.1 Pour le spécialiste repéré à l'étape 3 : `adstransparency.google.com/?region=FR&domain=<domaine>`.
- [ ] 7.2 Relever le **type** de campagne (Search / Shopping / YouTube), brandé vs conquesting vs générique, la **durée de diffusion médiane** et la trajectoire. Un compteur seul ne prouve rien.
- [ ] 7.3 Seuil : ≥ **200 annonces Google France**.

## Étape 8 — Livrable

- [ ] 8.1 `python3 _Scripts/build_recherche.py <lignes.json> <Recherche.xlsx>` — template ECOM BOSS intact, 4 onglets, colonnes A-Q inchangées, colonnes R+ pour la campagne (PROBLÈME RÉSOLU, CHARGE /3, PLANCHER DÉTAIL, PORT, G9, VERDICT, COLONNE TUEUSE).
- [ ] 8.2 **Zéro case vide** : toute donnée non relevée s'écrit « à relever », jamais un tiret.
- [ ] 8.3 `Synthèse.md` : les 25 vertes classées, puis le cimetière avec la colonne tueuse de chaque morte.
- [ ] 8.4 Mettre à jour le § 8 de `Tableur de recherche produit.md` (table des campagnes menées) et le `🗂️ DASHBOARD`.
- [ ] 8.5 `superpowers:verification-before-completion` avant d'annoncer quoi que ce soit : compter les lignes vertes, prouver le 25.

---

## Condition d'arrêt

Le compte s'arrête à **25 lignes vertes**, pas à 25 lignes instruites. Si le vivier de 120 têtes ne les produit pas, on élargit le vivier (étape 1) et on recommence — on n'abaisse aucun seuil, et on ne remonte aucune ligne « avec réserve ».
