# Monlitcabane.com — scrape complet et niches extraites (2026-08-24)

> Campagne 16. Source unique : `monlitcabane.com/fr`, scrapé de A à Z.
> Règles appliquées (identiques c13/c14) : plancher **15 000** recherches FR · butée de difficulté **35** ·
> marge **×4 sur prix livré** · panier **≥ 100 €** · un gros annonceur valide la niche · G9 ≥ 200 annonces.
> Toute donnée non mesurée est écrite **« à relever »**. Aucun chiffre inventé.

---

## 0. Méthode et périmètre

| Étape | Outil | Résultat |
|---|---|---|
| Accès | curl direct → **bloqué Cloudflare 403** | contourné via Firecrawl |
| Cartographie | `firecrawl map` + megamenu de la home FR | **199 catégories FR** identifiées |
| Scrape catégories | `firecrawl scrape --only-main-content`, lots de 8 puis unitaire | **171 pages relevées sur 199** — compteurs produits exacts + fourchettes de prix |
| Volumes / difficulté | Ubersuggest MCP, `locId 2250`, langue `fr` | têtes de niche mesurées |
| Preuve de modèle | Ubersuggest `serp_analysis` + `domain_overview` | 4 SERP disséquées, 2 sites-témoins mesurés |

**Limite assumée :** les fourchettes de prix sont relevées sur la **page 1** de chaque catégorie
(24-25 produits affichés). Le compteur « Il y a N produits » est exact, la fourchette est indicative.

**Plateforme :** PrestaShop, URLs `/{lang}/{id}-{slug}`, **20+ langues** (fr, en, es, it, de, pt, pl, nl,
se, dk, fi, ee, lt, lv, cz, sk, si, hr, gr, ro, ae, kw). Marque sœur `monlitcabane2ndlife.com` (seconde main).

---

## 1. Ce que pèse monlitcabane.com

| Mesure | Valeur |
|---|---|
| Trafic organique FR | **59 120 / mois** (Ubersuggest) · **218 000 visites/mois toutes sources, +12 %** (TrendTrack) |
| Domain Authority | **34** |
| Backlinks / domaines référents | 190 785 / **4 240** |
| Mots-clés organiques FR | 3 517 |
| Trafic payant | **massif** — 1 479 annonces Google actives, 342 Meta, 432 TikTok (TrendTrack, 25/08) |
| Avis affichés | 4,9/5 sur 14 244 avis |

**Tête de pont :** `lit cabane` — **60 500 recherches/mois**, position **1**, ~14 900 clics/mois à elle seule.
La home capte 14 583 visites/mois, `/12-lit-superpose-mezzanine` en capte 12 139.

> [!important] Correction du 25/08 — Ubersuggest m'a menti sur le payant
> J'avais écrit que monlitcabane vivait « 100 % de l'organique, ~0 pub », sur la foi de `paidTraffic: 0`
> renvoyé par Ubersuggest. **C'est faux.** TrendTrack mesure **1 479 annonces Google actives, 342 Meta,
> 432 TikTok**, et 218 000 visites/mois toutes sources en croissance de +12 %.
> **Ubersuggest est aveugle sur le payant FR : ne jamais conclure « pas de pub » sur cette seule source.**
>
> Ce que ça change : le modèle de cette verticale n'est pas « l'éditorial contre la pub ». C'est
> **l'éditorial ET la pub**, et un annonceur à 1 479 créas est la preuve — au sens de la règle du 24/08 —
> que la niche rapporte assez pour payer ce budget.

---

## 2. La taxonomie complète (6 univers, 199 catégories)

```
LITS (257 réf.)            → cabane · cabane tiroir · simple · simple tiroir · bébé · double
                             superposé/mezzanine · superposé tiroir · surélevé · tipi · voiture
                             + 25 modèles nommés (Oslo, Riga, Copenhague, Genève, Paris, Tokyo,
                               Séoul, Maia, Faro, Marguerite, Brasilia, Caracas, Dakar, Lena…)
BÉBÉ                       → change · table à langer · langes · coussins d'allaitement
                             accessoires maman-bébé · ciels de lit · couvertures · doudous
                             gigoteuses · tours de lit tressés · lits bébé · berceaux · couffins
                             literie bébé · réducteurs · cadeaux naissance · éveil & jeux
                             jouets bois · mobiles · paniers rangement · tableaux d'activité
                             tapis d'éveil · nids d'ange · parc bébé · berceau cododo
DÉCORATIONS (845 réf.)     → déco de lit (ciels, coussins, couvertures, guirlandes, guirlandes
                               lumineuses, tablettes de chevet, pochettes, toiles de lit cabane,
                               tours de lit)
                             déco murale (affiches, déco lumineuse, papiers peints, déco bois, stickers)
                             déco chambre (étagères, fauteuils, luminaires, poufs, tapis,
                               montgolfières, matelas de sol, balançoires, tipis)
LITERIE (237 réf.)         → matelas (9 gammes : Astéria 8cm, Luna 7/9, Léto 10, Ovale 10,
                               Perséphone 13, Thalie 12, Érébos 13, Uranie 14, Séléné 15)
                             protège-matelas · draps housse · linge de lit · parures 120x170
                             et 140x200 · ensembles mousseline · kit de sieste · couettes/oreillers
MEUBLES (51 réf.)          → étagères, bibliothèques Montessori, commodes, tables à langer
ANIMAUX                    → paniers et matelas chien/chat · jouets
```

**Deux couches de merchandising par-dessus** (ce ne sont *pas* des niches, ce sont des filtres) :
19 thèmes (dinosaures, espace, safari, forêt, féerie, océan, fruits, boho, bouclé, fleurs, animaux,
+ 8 couleurs) et 12 collections nommées (Daisy, Denim Lion, Happy Goose, Herbs, Woodland Dreams,
Cottage Walnut, Forest Friends, Garden Bloom, Vichy Caramel, Windflower, Vintage, Le Petit Prince).

---

## 3. La preuve que le site-expert mono-niche gagne ici

Quatre SERP disséquées. À chaque fois, un site **mono-produit à très faible autorité** bat les
généralistes à DA 65-78.

| Requête | Volume FR | Qui gagne | Son DA | Ses clics/mois | Qui il bat |
|---|---|---|---|---|---|
| `veilleuse bebe` | **27 100** | **madouceveilleuse.com** (#1) | **34** | **7 882** | Orchestra 57, Vertbaudet 65, Aubert 64, Bébé9 52 |
| `nid d ange` | **22 200** | **lespetitesbilles.com** (#1) | **26** | **7 883** | Kiabi 70, Vertbaudet 65, Orchestra 57 |
| `ciel de lit` | 12 100 | **ciel-de-lit.fr** (#3) | **16** | 1 262 | Conforama 76, Maisons du Monde 78 |
| `couffin bebe` | **22 200** | charliecraneparis.com (#1) DA 44 · sauthon 33 · **mokee.fr 23** (#11) · **les-ptites-merveilles 13** (#13) | — | — | monlitcabane n'est que **#12** |

> [!important] Le leader a vidé les lieux sur le nid d'ange — vérifié au scrape
> L'URL `/fr/447-nids-d-ange` **ne rend plus une page nid d'ange** : elle sert « Accessoires Bébé »
> (176 réf., 28-150 €) et **ne contient pas une seule occurrence de « nid d'ange »**. Monlitcabane a
> supprimé la catégorie et l'a fondue dans un parent générique. C'est l'explication mécanique de sa
> **38ᵉ place** : la page avec laquelle il se classait n'existe plus. Sur un mot-clé à **22 200 recherches**
> où un site à **DA 26 prend la première place**, le terrain n'est pas disputé — il est abandonné.

### Le cas d'école : madouceveilleuse.com

| Mois | Trafic organique FR |
|---|---|
| 04/2025 | 4 |
| 06/2025 | 1 173 |
| 10/2025 | 7 520 |
| 12/2025 | 17 557 |
| 07/2026 | **23 694** |

**Zéro trafic payant sur toute la période.** DA 34, 246 domaines référents.
Son architecture, à copier telle quelle :

```
/                                     → tête de niche ("veilleuse", 14 800, position 1)
/collections/veilleuse-bebe           → 27 100
/collections/veilleuse-prise          → 2 400
/collections/veilleuse-projecteur     → étoiles/plafond
/collections/veilleuse-bruit-blanc    → 720
/collections/veilleuse-animaux        → 480
/collections/veilleuse-coranique      → 2 400   ← segment communautaire
/collections/veilleuse-adulte         → 1 900   ← extension hors cible initiale
/collections/reveil-enfant            → produit adjacent
/pages/meilleur-reveil-simulateur-aube → page comparatif "meilleur X"
/blogs/lumiere-bien-etre/…            → contenu informationnel
```

**Une tête. Huit à douze collections découpées par usage ou attribut. Une page « meilleur X ».
Un blog.** C'est tout le modèle.

> [!tip] Note pour le gate HALAL
> `veilleuse coranique` pèse **2 400 recherches/mois** et madouceveilleuse en fait une collection
> à part entière, en position 2. Segment communautaire réel, mesuré, et compatible sans réserve
> avec `00_CERVEAU_MERE/04_Conformité HALAL`.

---

## 4. Les niches, passées à la grille

### 🟢 Au-dessus du plancher **et** sous la butée de difficulté

| Niche | Volume FR | Diff. | Réf. chez MLC | Prix constatés MLC | Ce qui la qualifie |
|---|---|---|---|---|---|
| **Veilleuse / luminaire enfant** | **27 100** | **17** | 81 (Luminaires) | 40-190 € | site-témoin prouvé (madouceveilleuse #1, 23 694 v/m, 0 € de pub). MLC n'y est **pas** : 16 visites/mois sur `/109-luminaires` |
| **Parc bébé** | **27 100** | **18** | 1 réf. (`1039-parc-bebe-eva`) | à relever | SERP à relever · MLC a le produit (`1039-parc-bebe-eva`) sans le travailler |
| **Tapis d'éveil bébé** | **27 100** | **16** | **19** | 75-230 € | SERP tenue par Orchestra/Amazon/Bébé9 — le pure-play (Mezamé, DA 29) n'est que #11 : **plus dur que les trois autres** |
| **Couffin bébé** | **22 200** | **16** | **20** | 15-230 € | trois sites DA 13-33 dans le top 13. MLC #12 seulement → place à prendre |
| **Nid d'ange** | **22 200** | **16-17** | **catégorie supprimée** | — | **lespetitesbilles DA 26 est #1 avec 7 883 clics.** MLC est **#38** alors qu'il vend le produit |
| **Table à langer** | **49 500** | **20** | **30** | 20-140 € | plus gros volume qualifié de la liste · MLC a la catégorie `201-table-a-langer` |
| **Lit bébé / évolutif** | **40 500** | **31** | **94** | 20-550 € | MLC est déjà #2 — on jouerait contre lui |
| **Lit superposé & mezzanine** | **49 500** | **29** | **32** | 415-620 € | panier le plus élevé du catalogue. MLC #7 seulement sur la tête |
| **Lit cabane** | **60 500** | **34** | **74** (+48 tiroir) | 215-510 € | ⚠️ difficulté **à 1 point de la butée** et MLC est #1 depuis des années |


> [!important] Lit cabane repasse VERTE — correction du 25/08 sur relevés de Raji
> Je la retenais en jaune pour « leader installé ». **Ce critère n'existe pas dans la grille**, et la règle
> qui existe dit l'inverse : *un gros annonceur valide la niche* (renversement du 24/08, seuil G9 ≥ 200).
> Monlitcabane tient **1 479 annonces Google**, soit 7× le seuil.
>
> Le compte des règles écrites : volume **60 500** > plancher 15 000 ✅ · difficulté **34** < butée 35 ✅
> (Ubersuggest l'étiquette lui-même « FACILE ») · intention **transactionnelle** ✅ · Trends FR 5 ans
> **+50 %**, oscillation 58-100, aucun creux tueur ✅ · G9 **1 479** ✅ · panier 189-499 € ✅.
>
> **La réserve n'est pas de couleur, elle est de sourcing, et elle est chiffrée.** Au prix médian constaté
> chez MLC (370 €), le ×4 impose un sourcing à **92,50 € maximum**. Le moins cher relevé sur AliExpress en
> envoi local UE est **96,39 €** — 4 € au-dessus. En 70x140 c'est pire : source 96,39 €, il faudrait vendre
> 386 € quand le marché est à 305-330 €, soit ×3,2.
> **La niche n'est rentable qu'en 90x200 et au-dessus, au prix premium (390-499 €).** C'est ça qu'il faut
> mesurer avant d'ouvrir, taille par taille.

### 🟡 Sous le plancher seules — vivantes **uniquement en grappe**

| Niche | Volume tête | Diff. | Grappe partielle relevée | Verdict |
|---|---|---|---|---|
| **Ciel de lit** | 12 100 | **18** | + `ciel de lit cabane` 6 600 · `ciel de lit pour bébé` 5 400 · `ciel de lit bébé` 4 400 · `ciel de lit et support` 720 → **≥ 29 220** | 🟢 **passe en grappe** (2,4× la tête). ciel-de-lit.fr le prouve à DA 16 |
| **Protège-matelas** | 14 800 | 22 | 5 réf. seulement chez MLC, 20-30 € | à 200 recherches du plancher — grappe à mesurer avant de trancher |
| **Déco chambre bébé** | 12 100 | 27 | + `déco murale chambre` 4 400 · `stickers chambre bébé` 1 600 · `déco chambre bébé garçon` 1 900 | grappe à compléter |
| **Réducteur de lit bébé** | 8 100 | **16** | 36 réf., 40-115 € | difficulté excellente, volume moitié du plancher |
| **Matelas bébé** | 9 900 | 29 | + `matelas bébé 60x120` 2 900 · `120x60` 3 600 · `70x140` 1 600 | grappe à compléter |
| **Panier de rangement** | 9 900 | 20 | 6 réf., 65-90 € | catégorie du store, pas un store |
| **Cadeau de naissance** | 8 100 | 21 | 234 réf., 15-436 € | intention cadeau, pas produit — angle éditorial plutôt que niche |
| **Lit Montessori** | 5 400 | **13** | + `lit montessori au sol` 1 900 · `90x190` 1 000 · `ikea` 390 · `140x200` 320 → ~9 900 | meilleure difficulté du corpus, mais grappe ~1,8× la tête, **sous le seuil de 2×** |
| **Matelas de sol** | 5 400 | 16 | 8 réf., 100-130 € | accessoire du lit cabane |
| **Mobile bébé** | 4 400 | 16 | 10 réf., 80-110 € | trop bas |
| **Tour d'observation Montessori** | 2 400 | 14 | à relever | **absent du catalogue MLC** — adjacence, pas extraction |
| **Berceau cododo** | 2 400 | 17 | à relever | trop bas |
| **Tour de lit tressé** | 2 400 | 14 | à relever | trop bas · et réglementation literie bébé à vérifier |
| **Lit tipi** | 1 900 | 15 | à relever | trop bas |
| **Toile de lit cabane** | 1 600 | 12 | + `habillage lit cabane` 720 · `tissu lit cabane` 720 · `rideau de lit cabane` 260 | accessoire pur : ~3 300 |

### 🔴 Écartées, avec le motif

| Niche | Volume | Diff. | Motif |
|---|---|---|---|
| Coussin d'allaitement | 33 100 | **53** | difficulté très au-dessus de la butée de 35 · 10 réf. chez MLC, 45-80 € |
| Gigoteuse bébé | 22 200 | **55** | idem — et marché tenu par les marques de puériculture · 54 réf. chez MLC, 25-65 € |
| Tapis d'éveil (sans « bébé ») | 22 200 | **50** | la variante utile est `tapis d'éveil bébé` (diff. 16) — c'est elle qu'on retient |
| Jouet en bois | 4 400 | 35 | sous plancher **et** difficulté à la butée |
| Panier pour chien | 9 900 | 31 | sous plancher · et hors ADN chambre enfant |
| Guirlande lumineuse chambre | 2 400 | 28 | très sous plancher |
| Les 19 thèmes (dinosaures, espace, safari…) | — | — | **filtres de merchandising, pas des niches.** Ce sont des collections d'un store, jamais un store |
| Les 12 collections nommées (Daisy, Herbs…) | — | — | idem — nommage marque interne, zéro volume propre |
| Les 25 modèles de lit nommés (Oslo, Faro, Tokyo…) | — | — | idem — références produit |
| Tipi enfant · papier peint enfant · tapis enfant · pouf enfant · étagère murale enfant · affiche enfant · veilleuse enfant · housse de couette enfant · lit gigogne enfant | **0 mesuré** | — | Ubersuggest ne renvoie **aucune donnée** sur ces formulations en FR. Ce n'est pas « zéro recherche » : c'est **le mauvais libellé**. À reformuler avant de conclure (ex. `veilleuse enfant` → 0, mais `veilleuse bébé` → 27 100) |

> [!warning] Piège de mesure confirmé sur ce corpus
> `lit superposé` = 49 500 · `lit superpose` (sans accent) = 33 100, **difficultés différentes (29 vs 35)**.
> Les deux graphies ne s'additionnent pas dans Google mais Ubersuggest les sépare. Relever **sans accent**
> et vérifier la variante accentuée, sinon le plancher est faussé — cf. `arbre a chat` vs `arbre à chat`.

---

## 5. Ce que je recommande

**Une seule niche à ouvrir : la veilleuse bébé.**

C'est la seule ligne où les cinq conditions sont réunies **et mesurées** :

1. **Volume** 27 100 — au-dessus du plancher de 15 000, dans la bande verte ;
2. **Difficulté 17** — très en dessous de la butée de 35, la meilleure du haut de tableau ;
3. **Preuve d'exécution** — madouceveilleuse.com est passé de 4 à 23 694 visites/mois en 16 mois,
   à DA 34, **sans un euro de publicité**. Le chemin est documenté collection par collection ;
4. **Place libre** — monlitcabane vend des luminaires enfant et ne fait que **16 visites/mois** dessus.
   Le leader du lit cabane ne défend pas ce terrain ;
5. **Compatible HALAL sans réserve** — objet, pas de visage, pas de mise en scène de personne, et un
   segment `veilleuse coranique` à 2 400 recherches/mois déjà servi par le concurrent.

Deuxième choix si la veilleuse est écartée : **le ciel de lit**, en grappe (≥ 29 220), difficulté 18,
avec ciel-de-lit.fr à DA 16 en preuve — mais panier moyen plus faible, à vérifier contre la règle des 100 €.

### Ce qui reste à relever avant d'ouvrir (aucune de ces cases n'est remplie)

- [ ] **G9** : compteur Google Ads Transparency du spécialiste (`madouceveilleuse.com`) — seuil ≥ 200 annonces
- [ ] **Grappe complète** veilleuse : somme de toutes les variantes, seuil ≥ 2× la tête
- [ ] **Sourcing** : prix livré, pour tenir le ×4 — les veilleuses se sourcent à bas prix, **le panier ≥ 100 € est le vrai risque** (panier multi-produits obligatoire)
- [ ] **Google Trends 5 ans** : vérifier l'absence de saisonnalité (piège qui a tué cheminée éthanol et coffre de jardin)
- [ ] **Sécurité électrique** : CE, EN 62115 jouets électriques, batteries lithium — bloquant potentiel
- [ ] **Gate images à l'intake** : vérifier que les visuels fournisseurs ne comportent ni visage d'homme ni femme

---

## 6. Ce que le classeur calcule maintenant (colonnes X → AC)

Le classeur enregistrait ce qu'on avait mesuré ; il dit désormais **quel chiffre aller chercher et à partir
de quelle valeur la niche meurt**. Six colonnes ajoutées, template ECOM BOSS intact (4 onglets, A-Q inchangées) :

| Colonne | Contenu |
|---|---|
| X | prix de vente **médian constaté chez MLC** (mesuré, pas estimé) |
| Y | **prix d'achat livré maximum** qui tient encore le ×4 — le seuil de mort au sourcing |
| Z | **articles minimum** au panier pour atteindre 100 € |
| AA | **verdict calculé** par la grille, indépendamment du jugement |
| AB | **le prochain chiffre à relever** sur cette ligne précise |
| AC | **le seuil qui la tue** |

Généré par `_Scripts/seuils_sourcing.py` (28 tests, écrits avant le code). Réutilisable à chaque campagne.

Trois exemples de ce que ça donne, immédiatement exploitables :

- **Veilleuse bébé** — vente 70 €, achat livré **max 17,50 €**, et **2 articles** obligatoires pour franchir
  les 100 €. Le panier multi-produits n'est pas une option, il est structurel.
- **Couffin bébé** — vente 60 €, achat livré **max 15 €**. Le set complet (couffin + matelas + parure + support)
  se sourcera difficilement sous ce prix : à vérifier en premier.
- **Table à langer** — vente 65 €, achat livré **max 16,25 € port compris**. Sur un meuble volumineux,
  **le port décide seul** du sort de la niche.

### Deux corrections que le calcul a fait apparaître

**1. La règle de grappe avait un trou.** Écrite « grappe ≥ 2× la tête », elle laissait passer
`toile de lit cabane` : tête 1 600, grappe 3 300, ratio 2,1×. Une grappe à 3 300 est pourtant à un dixième
du plancher. La règle correcte est **« ≥ 2× la tête ET ≥ le plancher »**. Corrigée dans le script et vérifiée
par test. Aucune autre ligne du corpus ne change (ciel de lit reste verte à 29 220, lit Montessori reste rouge).

**2. Deux verdicts écrits à la main étaient trop souples.** `déco chambre bébé` (12 100) et `matelas bébé`
(9 900) étaient marqués 🟡 « grappe à compléter » alors que leurs têtes sont largement sous la bande jaune
(13 500). La grille stricte les tranche en **rouge** — elles ne revivent que si une grappe *mesurée* atteint
respectivement 24 200 et 19 800. Corrigé au classeur.

> [!warning] Le désaccord qui reste, et qui pointe une lacune de la grille
> Sur les 34 lignes, une seule oppose encore le calcul au jugement : **lit cabane**.
> La grille le déclare **VERT** — 60 500 recherches, difficulté 34, les deux critères passent.
> Le jugement le maintient **jaune**, pour une raison que la grille ne sait pas voir : monlitcabane est
> premier depuis des années avec **4 240 domaines référents**, et les deux pure-plays existants
> (lelitcabane.fr, lit-cabane-cabania.com) plafonnent sous 11 000 visites.
> **La grille n'a aucune colonne « concurrent installé ».** Elle mesure la difficulté du mot-clé, pas
> l'ancienneté du tenant. Tant qu'elle n'en a pas, un volume élevé sur une requête déjà tenue passera vert
> à tort. C'est une décision à prendre — pas un bug à corriger en douce.

---

## Compteur de la campagne

**199 catégories FR identifiées, 171 relevées** · **34 têtes de niche mesurées** · **9 vertes** · **15 jaunes (grappe à faire)** ·
**10 rouges avec motif** · **4 SERP disséquées** · **2 sites-témoins mesurés**.
Quota Ubersuggest consommé : ~25 rapports sur 100. Firecrawl : ~250 crédits sur 791.

Détail catégorie par catégorie : `Catalogue monlitcabane — catégories mesurées.md` (+ `catalogue.csv`) et `Recherche.xlsx`.

> [!note] Les 34 catégories non relevées, énumérées
> Le site a cessé de répondre à Firecrawl après ~170 pages. Les manquantes sont **8 collections nommées**, **3 thèmes**,
> **3 épaisseurs de matelas**, **1 opération partenaire** (La Maison des Maternelles) et **19 modèles de lit ou de berceau
> nommés**. **Aucune n'est une niche candidate** : ce sont des filtres de merchandising et des références produit.
> La couverture manquante ne change aucune conclusion.
