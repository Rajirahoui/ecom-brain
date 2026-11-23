---
type: methode
title: Lire les signaux concurrents — valider par la dépense des autres
cerveau: NICHE
updated: 2026-08-15
tags: [validation, winning-product, ad-library, marge, time-to-market, marche]
---

# 🔭 Lire les signaux concurrents

> **Mission.** Décider quoi tester en lisant ce que le marché a **déjà** validé. Un concurrent qui dépense lourd depuis des mois sur un produit a payé la validation à notre place : le signal est gratuit, encore faut-il le lire correctement.
> **Entrées** : une idée de produit ou de niche, l'Ad Library Meta, un outil de suivi de dépense publicitaire.
> **Sortie** : des candidats en amont de l'étage 0, les étages 3a et 6 alimentés en preuves datées — pas en impressions — et la trace de parole qu'exige le veto V6.
> **Hub du cerveau** : [[04_CERVEAU_NICHE_ET_SOURCING/00_Cerveau NICHE]].

---

> [!check] Décision du 2026-08-15 — c'est un instrument de lecture, pas une étape de lancement Meta
> Ce fichier a été écrit comme une étape du parcours d'un produit qu'on lancerait en publicité payante. Il est requalifié : **ce qu'il décrit est un instrument, et un instrument sert quel que soit le canal sur lequel on lancera**. Ce que la dépense des autres révèle — qu'un produit trouve preneur, à quel rythme, avec quel angle, et depuis combien de temps — ne devient pas faux parce qu'on a l'intention de vendre par l'organique. Le fichier garde par ailleurs son usage d'origine, intact, le jour où un lancement payant aura lieu : la requalification ajoute une nature, elle n'en retire aucune.
> **Meta ne reçoit aucun budget dans cette utilisation.** On lit la bibliothèque publicitaire, on n'y achète rien : c'est une surface de recherche gratuite, ouverte, et qui le reste. Toute lecture faite ici est donc à coût nul, ce qui explique sa place dans l'entonnoir — elle peut se pratiquer avant même que la niche existe, là où aucune dépense ne serait justifiable. Le jour où un budget sera engagé sur ce canal, ce sera une autre décision, prise ailleurs, et elle ne découlera pas de ce fichier. Sources et divergences : `wiki/concepts/Demande existante vs interruption`, `wiki/concepts/Isolement produit gagnant`.

---

> [!caution] Origine et statut de cette méthode
> Tout ce qui suit vient d'une source unique, `wiki/sources/2026-08-12-guide-rayecom-free-debutant`, label `asserted` : un **vendeur de formation**, aucun chiffre mesuré ni publié. Le **raisonnement** est solide et vérifiable par soi-même ; les **valeurs** sont des points de départ à recalibrer. Ne jamais présenter un de ces chiffres à un tiers comme un résultat constaté.

## 1. Les quatre critères d'un produit testable

Ils se cumulent. Un produit qui n'en coche que trois n'est pas « presque bon » : il porte un risque identifié qu'il faut nommer avant de dépenser.

| # | Critère | Seuil cité | Ce qu'il protège |
|---|---|---|---|
| 1 | **Marge** | **× 4,5 minimum sur le COGS, idéalement × 5** | en scaling les coûts montent : un produit lancé à × 4,5 peut retomber à × 3 sur audiences froides. Partir trop bas fait scaler à perte sans le voir |
| 2 | **Demande croissante** | plusieurs concurrents qui poussent **depuis 2-3 mois**, budgets en hausse, créas récentes qui prennent du spend | le marché est éduqué : on n'a pas à payer l'éducation |
| 3 | **Time-to-market** | produit en explosion **depuis moins de 3 mois**, ou qui a déjà performé **à la même période** les années précédentes | arriver tard, c'est se battre pour les restes |
| 4 | **Contenu disponible** | produit déjà présent en organique, nombreuses pubs actives | sans contenu, il faut tout produire : **50 à 300 € par vidéo**, et facilement 3 à 5 k€ dépensés avant d'avoir validé quoi que ce soit |

La source nuance elle-même le critère 1 : « ce n'est pas une règle absolue, faire un × 3 avec beaucoup plus de volume est plus intéressant dans certains cas ». Ce qui compte est la **contribution unitaire × volume**, pas le multiple seul — le calcul fait autorité, pas le ratio. Voir [[04_CERVEAU_NICHE_ET_SOURCING/Sourcing_et_Fournisseurs/Fiches_Calcul_Marges]].

**Deux leviers pour améliorer la marge après coup**, à ne jamais utiliser pour justifier un go marginal à J0 :

- négocier le COGS au volume — la source annonce 15 à 30 % de réduction vers 200 commandes/jour ;
- augmenter l'AOV par bundles et upsells — mais l'offre doit être réelle (voir le cerveau CRÉATION).

## 2. Les trois patterns de courbe

On lit le **nombre de publicités actives** d'un concurrent dans le temps, et sa dépense estimée.

| Pattern | Ce qu'on voit | Lecture | Décision |
|---|---|---|---|
| **Explosion** | volume faible pendant des mois, puis montée franche et continue | l'annonceur voit de la traction et met toute son énergie dessus. Personne n'investit massivement sur des pubs qui ne convertissent pas | **c'est là qu'on se place** |
| **Plateau haut après explosion** | pic élevé, redescente, puis stabilisation à haut niveau | ce n'est pas une faiblesse : c'est de l'optimisation — l'annonceur a coupé ce qui ne performait pas. Mais le produit a probablement déjà été dupliqué sur plusieurs marchés | **à analyser** : des boutiques récentes arrivent-elles encore à se placer ? Si oui, le marché absorbe encore. Sinon, étudier qui a réussi et comment |
| **Plateau long sans croissance** | 700-1 000 pubs actives depuis plus d'un an, plat | boutique mature et installée | **on passe son chemin** — sauf marché encore vierge, ce qui demande de l'expérience |

> [!important] La seule règle sans exception
> **Toute courbe décroissante est éliminée d'office.** Pas de débat, pas d'exception. Un produit dont les concurrents réduisent la dépense est un produit qu'ils ont arrêté de trouver rentable.

Signal composite recherché : **haut volume de pubs + forte croissance + dépense qui monte**. Confirmation dans l'Ad Library Meta, en regardant les dates de lancement des pubs — si plusieurs boutiques ont commencé à scaler au même moment l'an dernier, le motif saisonnier se répète.

> [!caution] Les estimations de chiffre d'affaires
> La source déduit du volume de pubs des fourchettes de CA (« 30 000 à 100 000 € par semaine », « 500 000 € à 1 M€ mensuel »). Ce sont des **extrapolations d'un vendeur de formation**, sans méthode publiée. Le signal exploitable est **la direction** — ça monte, ça stagne, ça baisse — pas le montant. Ne jamais reprendre ces chiffres.

## 3. Choix du marché

| Marché | Ce qu'il offre | Ce qu'il coûte | Pour qui |
|---|---|---|---|
| **Big 5 anglophones** (US, UK, CA, AU) | volumes énormes | **CPM US annoncé 3 à 4 × celui de la France**, concurrence féroce | profils expérimentés, 15-20 k€ de trésorerie minimum |
| **France / Italie / Espagne** | cultures de consommation proches, créas qui se traduisent bien. La source annonce **70 à 80 %** de chances qu'un produit validé en France fonctionne en Italie ou en Espagne | — | **terrain de départ** |
| **Allemagne / Pays-Bas** | paniers moyens plus élevés | acheteurs plus exigeants, SAV plus sollicité | après une première validation |
| **Marchés de niche** (Tchéquie, Finlande, Pologne) | peu de concurrence, CPM bas | volume plafonné | premiers paliers avec budget limité |

**Blue Ocean** — peu exploité, coûts bas, mais demande encore émergente. **Red Ocean** — saturé, coûts élevés, mais demande validée. Aucun des deux n'est supérieur : ils déplacent le risque, l'un vers la demande, l'autre vers le coût.

> [!warning] Ce que le vault ajoute et que la source ne dit pas
> Le marché ne se choisit pas seulement sur le CPM. **FR/EU impose** prix TTC, rétractation 14 jours, mentions légales, RGPD et un délai annoncé tenable. Un marché « pas cher en CPM » où l'on ne peut pas tenir le délai de 30 jours est un marché fermé ici, quel que soit son coût d'acquisition. Voir `00_CERVEAU_MERE/01_Constantes_Operateur` §3.

## 4. Où ça s'branche dans l'entonnoir

| Étage de [[04_CERVEAU_NICHE_ET_SOURCING/00_Cerveau NICHE]] | Ce que cette méthode apporte |
|---|---|
| **3a** — grille impulsion | les critères §1 et les patterns §2 chiffrent la demande observée |
| **4** — économie unitaire | le multiple × 4,5 est un **pré-filtre**, jamais le verdict : le verdict reste la contribution unitaire calculée |
| **6** — terrain prenable | le pattern §2 dit si le terrain est en croissance, mûr ou verrouillé |

**En amont de l'étage 0 — l'instrument produit des candidats.** Les trois branchements ci-dessus supposent une niche déjà nommée. Or la lecture se pratique aussi sans objet de départ : on parcourt la bibliothèque publicitaire et les courbes du §2 pour voir **ce qui monte**, et ce qui monte devient une idée à examiner. C'est l'entrée la moins chère de tout le système, et la seule qui ne demande pas qu'on ait déjà eu l'idée. Une précision d'ordre, qui n'est pas négociable : ce flux arrive **avant** l'étage 0, il ne le contourne pas. Un candidat repéré ici passe l'anti-doublon comme n'importe quelle autre idée — la niche est peut-être déjà en usine, ou déjà écartée avec sa raison, et un signal publicitaire brillant ne rouvre pas un dossier fermé.

**Ce que l'instrument fournit au veto V6.** La charge émotionnelle se relève sur des traces, et l'une des trois se lit précisément ici : la **trace de parole**. Les mots des acheteurs sont sous les créas — commentaires des publicités actives, réponses de l'annonceur, discussions que la publicité déclenche — et c'est le seul endroit où on les trouve en volume, datés, et attribuables à une URL. Ce que le relevé doit rapporter : **dix messages** d'acheteurs distincts, en français, publiés dans les **douze derniers mois**, qui parlent de ce que le produit a changé pour eux plutôt que de ce qu'il est ; **trois** d'entre eux sont recopiés dans la fiche, chacun avec son URL et sa date. Ce que ce fichier ne dit pas et ne redira pas : les deux autres traces, le seuil qui fait tomber V6, et ce qu'on fait quand il tombe — tout cela vit dans [[04_CERVEAU_NICHE_ET_SOURCING/Validation_Niche_Google_SEO/Criteres_Volumes_et_Intention|la grille Google / SEO]] § 2, qui reste propriétaire du test. L'instrument alimente le veto ; il ne le prononce pas.

## 5. Anti-patterns

1. **Confondre le multiple de marge et la rentabilité** — × 5 sur un produit sans volume ne vaut pas × 3 sur un produit qui tourne.
2. **Reprendre les estimations de CA** d'un outil ou d'une source comme des faits.
3. **Entrer sur une courbe décroissante** parce que « le produit a marché ».
4. **Choisir un marché sur le seul CPM**, sans vérifier la faisabilité logistique et légale.
5. **Valider sur trois critères sur quatre** sans nommer le risque restant dans la fiche de validation.
6. **Copier le produit sans lire l'angle** : ce qui est validé, c'est un couple produit × angle × marché, pas un produit seul.

## 6. Definition of done

- [ ] Les 4 critères sont renseignés avec leur source d'observation et leur date.
- [ ] Le pattern de courbe est identifié et nommé, captures à l'appui.
- [ ] Aucune courbe décroissante retenue.
- [ ] Le marché est choisi avec sa contrainte légale et logistique vérifiée, pas seulement son CPM.
- [ ] Les chiffres repris de la source sont marqués `asserted` et recalibrés sur nos propres données dès qu'elles existent.

## 7. Sans TrendTrack (depuis le 2026-11-14)

> [!check] Décision de Raji du 2026-11-23
> TrendTrack n'est plus une source des campagnes Meta. Les deux sources de remplacement sont gratuites et publiques : l'Ad Library Meta et les best-sellers des boutiques Shopify trouvées. Cette section ne remplace pas les § 1 à 3 (critères et patterns de courbe) : elle dit seulement où lire les chiffres.

**Ad Library Meta** (`facebook.com/ads/library`, publique, sans connexion)

1. Filtrer sur le pays visé (France pour un marché FR), toutes catégories, ads actives.
2. Chercher le produit par mot-clé, relever les annonceurs distincts. Pour chaque annonceur : le nombre d'ads actives sur ce produit, et parmi elles combien ont plus d'un mois (date de début affichée sur chaque ad). Les ads inactives se comptent à part si la bibliothèque les montre.
3. Écrire dans `fiches.json` : `ads_actives`, `ads_plus_un_mois`, `ads_inactives` par annonceur dans `concurrents[]`, et la somme dans `mesures`, avec `sources` (outil `Ad Library Meta`, date du jour de lecture). Une ad de plus d'un mois est le signal de tenue ; une courbe sur 4 semaines n'est pas lisible ici, `courbe_4_semaines` reste `null` sauf relevé daté réel.

**Best-sellers des boutiques trouvées**

Pour chaque boutique Shopify repérée dans l'Ad Library : lire `/collections/all?sort_by=best-selling` **en HTML**, pas `products.json` (qui ne donne pas le classement des ventes). Le rang du produit dans cette page est le signal ; le noter avec la date.

**Limites à écrire telles quelles**

- Un captcha ou un blocage peut interdire l'Ad Library : le dire dans `Synthèse.md`, laisser les mesures à `null`, ne rien estimer. La première campagne Meta qui la lit valide la méthode.
- Les comptes sont un instantané daté du jour de lecture, pas une série : ils ne remplacent pas la courbe de TrendTrack et ne donnent ni dépense ni chiffre d'affaires.
- Le filtre pays change les comptes : toujours noter le pays lu.
- Coût en crédits : nul.
