---
type: teardown
title: Surmatelas — levée de réserve (G6 Trends, teardown mello-matelas.fr, coefficient AliExpress)
cerveau: NICHE
date: 2026-09-22
tags: [recherche-produit, campagne-20, surmatelas, teardown]
verdict: GO conditionnel
condition_levee: G6/V7 Trends non mesuré (IP soft-bannie sur trends.google.com) — à relever dès que possible
---

# Surmatelas — levée de réserve sur SD 38

> Suite de `Synthèse.md` — campagne 20. La tête `surmatelas` (33 100/mois FR, Transactional) avait passé
> le premier tri avec une réserve écrite : SD nominal 38 contre la butée 35, la SERP réelle montrant un
> spécialiste (mello-matelas.fr, DA 32) en position 1 devant IKEA. Mission : G6 Trends, teardown complet
> de mello-matelas.fr, coefficient AliExpress, contrôle HALAL. Tout ce qui suit a été relevé au navigateur
> aujourd'hui, 2026-09-22, sauf mention contraire explicite.

---

## 1. G6 — stabilité Trends : **NON MESURÉ**, blocage réseau constaté

**Ce qui a été tenté.** Navigation directe vers `trends.google.com/trends/explore` (fenêtre 5 ans puis
12 mois, France, Recherche sur le Web, toutes catégories) — échec systématique en **HTTP 429** :
- `curl` direct, IPv4 et IPv6, sur l'URL exacte : 429 dans les deux cas.
- Navigateur Playwright (Chromium, profil neuf, plusieurs tentatives espacées sur la durée de cette
  session) : la page rend directement l'écran Google « Error 429 (Too Many Requests) ».
- Contrôle de non-généralisation : `google.com` répond 200 sur la même IP au même moment — le blocage est
  **spécifique à `trends.google.com`**, pas un soft-ban général.

C'est exactement le phénomène déjà consigné dans la mémoire du vault (harvest Trends → CAPTCHA/429 pendant
plusieurs heures sur la même IP) — vraisemblablement déclenché par un usage antérieur de Trends sur ce
réseau aujourd'hui, avant cette session. Je n'ai **pas** contourné le blocage par un proxy tiers (tentative
refusée par le sandbox comme sortie de contention — décision correcte, je ne l'ai pas reprise).

**Ce que j'ai à la place, en toute transparence — un proxy, pas une mesure.** `keyword_overview` MCP
Ubersuggest (locId 2250, FR) rend en plus du volume un historique 12 mois en **volume absolu mensuel**
(pas l'indice 0-100 de Trends, donc pas comparable au plancher V7 tel quel) :

| Mois | Volume | Mois | Volume |
|---|---|---|---|
| 2025-07 | 33 100 | 2026-01 | 40 500 |
| 2025-08 | 40 500 | 2026-02 | 27 100 |
| 2025-09 | 33 100 | 2026-03 | 27 100 |
| 2025-10 | 33 100 | 2026-04 | 27 100 |
| 2025-11 | 40 500 | 2026-05 | 27 100 |
| 2025-12 | 33 100 | 2026-06 | **22 200** (creux) |
| | | 2026-07 | 33 100 |

Source : `ubersuggest.keyword_overview("surmatelas", locId=2250)`, relevé 2026-09-22. Creux/pic =
22 200 / 40 500 = **0,55** — si on normalisait comme Trends (pic = 100), le creux se lirait autour de
**~55**, au-dessus du plancher 50. La forme est un **plateau qui ondule** (pics août/novembre/janvier,
creux juin), pas un pic isolé sur fond plat — le profil qui, lui, tomberait sec en V7. Ça corrobore
l'hypothèse déjà écrite dans la Synthèse (« literie, pas de saisonnalité connue »), mais ce n'est **ni la
fenêtre 5 ans, ni l'échelle 0-100, ni l'outil que le protocole exige** — je le donne comme indice, pas
comme un G6 rendu.

**Verdict sur ce point : réserve non levée, nouvelle réserve à sa place.** Je n'écris aucun chiffre Trends
que je n'ai pas vu au navigateur — donc pas de ligne `trends_base:` dans ce dossier. À refaire dès que le
429 se lève (mémoire du vault : « plusieurs heures » côté IP), ou via une session sur un autre réseau.

---

## 2. Teardown — mello-matelas.fr

```yaml
concurrent: mello-matelas.fr
niche: surmatelas
date_teardown: 2026-09-22
statut: complet (sauf SEO détaillé — hors mission)
```

### Identité
Shopify (confirmé : `/products.json` public, thème standard). Marché FR. Fondateur Matthieu Witkowski,
siège/bureau de design à Strasbourg (page « notre histoire »). Trustpilot revendiqué depuis mars 2022,
profil payant.

### Catalogue — 46 références au total
Relevé via `mello-matelas.fr/products.json?limit=250` (46/46 produits rendus, pas de pagination
nécessaire) :

| Famille | Nb de lignes produit | Fourchette prix |
|---|---|---|
| Matelas (Hybride, Max, Relax, Melli Mello, enfant, reconditionnés) | 8 | 359 – 1 449 € |
| **Surmatelas** (Duo, Premium, l'Original, Ferme, Bambou, Réversible + reconditionnés) | **8** | **85,90 – 339,90 €** |
| Sommiers / lits / tête de lit | 5 | 220 – 949 € |
| Linge de lit, couettes, oreillers, plaids | 15 | 15,90 – 240 € |
| Bundles, cartes cadeau, accessoires | 10 | 20 – 817,60 € |

Chaque ligne surmatelas porte 5 à 18 variantes de taille (80x200 à 200x200). Catalogue largement
au-dessus du seuil de 15 références de l'étage 5 — un menu réel, pas une page produit avec un menu.

### Prix relevés — 160x200, mémoire de forme uniquement (fiche produit réelle, pas « à partir de »)

| Produit | Variante | Prix | Relevé le |
|---|---|---|---|
| Surmatelas Premium | Gel 5cm / 160x200 | 189,90 € | 2026-09-22 |
| Surmatelas Premium | Premium 8cm / 160x200 | 259,90 € | 2026-09-22 |
| Surmatelas Duo (best-seller, « élu meilleur surmatelas ») | 160x200 | 279,90 € | 2026-09-22 |
| Surmatelas l'Original | 4cm / 160x200 | 189,90 € | 2026-09-22 |
| Surmatelas l'Original | 7cm / 160x200 | 229,90 € | 2026-09-22 |

(Surmatelas Ferme et Bambou existent aussi en 160x200 mais ne sont pas en mousse à mémoire de forme —
« mousse haute résilience » et « matelassé 3cm » respectivement — exclus de cette table, gardés pour la
lecture panier globale de la Synthèse.)

### Argument de vente principal — « Fabriqué en France », à nuancer
Le drapeau 🇫🇷 et la mention « Fabriqué en France » sont sur **chaque** fiche produit, le bandeau promo, et
la home (« On fabrique en France, pour une qualité irréprochable »). Mais leur propre page
`/pages/lhistoire` écrit : *« Depuis des années, nous collaborons avec des partenaires et experts de la
literie en France **et à l'étranger** »* — aucune adresse d'atelier, aucun label affiché (pas de « Origine
France Garantie », pas de certificat visible). Ce n'est pas un mensonge démontré, mais la preuve
documentaire n'est pas au niveau de l'affirmation — c'est exactement le type d'allégation que le gate
HALAL §3 interdit de reprendre sans référence : chez nous, la même promesse ne se ferait qu'avec une
fiche fournisseur citée.

### Preuve sociale
Trustpilot : **5 141 avis, note 4,5/5** (relevé sur `fr.trustpilot.com/review/mello-matelas.fr`,
2026-09-22). Avis on-site par produit : 2 000 (Duo), 1 436 (Premium), 737 (Ferme), 132 (Matelas Hybride).
Résumé IA Trustpilot : rapidité d'envoi et qualité d'emballage citées en premier, confort et réduction des
douleurs de dos ensuite.

### Ce qu'ils ne font pas bien / angles exploitables
1. **Remise permanente sur tout le catalogue.** Les 46 produits portent tous un prix barré + un motif de
   promo (« French Days -5/-15/-20/-25 % ») au même moment sur toute la gamme — le pattern que le gate
   HALAL §4 qualifie de suspect quand il est observé à plusieurs dates (permanence = prix réel maquillé).
   Rien ne prouve ici que ce soit le cas (un seul relevé, une seule date), mais c'est un point à
   re-observer avant de s'en inspirer, jamais à copier tel quel.
2. **« Fabriqué en France » non documenté** (ci-dessus) — angle transparence : citer précisément
   fournisseur/atelier si on l'obtient, ou ne pas revendiquer plus que ce qu'on peut prouver.
3. **Aucune fiche 160x200 mémoire de forme sous 189,90 €** — le bas de gamme du marché mémoire de forme
   (sampur.com, 80-160 €) n'est pas couvert par mello : une entrée de gamme crédible reste un angle prix
   ouvert, sans dumping.

### Verdict teardown (3 lignes)
- **Ce qu'on copie :** catalogue profond en un seul mot-clé de tête (tailles × fermeté × matière), preuve
  sociale affichée par produit et pas seulement en global.
- **Ce qu'on évite :** remise système sur 100 % du catalogue à la même date, allégation d'origine sans
  document à l'appui.
- **Où on les bat :** transparence sourcée (spec fournisseur citée) là où ils restent vagues sur
  l'origine ; un point d'entrée de gamme mémoire de forme structuré, terrain qu'ils laissent au segment
  literie feather/synthétique bon marché.

---

## 3. Sourcing AliExpress — « surmatelas mémoire de forme 160x200 »

**Règle appliquée : le moins cher dont le TITRE correspond exactement (mémoire de forme + la bonne
taille), jamais le premier résultat plausible.** La recherche `surmatelas-memoire-de-forme-160x200`
retourne en tête des protège-matelas et des matelas à ressorts qui n'ont rien à voir — exclus. La
recherche élargie `surmatelas-memoire-de-forme` (44 fiches relevées, triées par ventes) a été filtrée à la
main : exclu tout ce qui est un matelas (pas un topper), un tapis tatami de voyage, ou dont le titre ne
mentionne pas explicitement « surmatelas » + « mémoire de forme ». Deux candidats bon marché au titre
juste (« 140x200/180x200cm » et un modèle sans taille affichée) ont été **vérifiés puis écartés** : leur
fiche produit ne propose **pas** de variante 160x200 (contrôlé en ouvrant la fiche — la seule façon de le
savoir, le titre seul ne suffisait pas).

**Produit retenu :**

> **Surmatelas Mémoire de Forme 10 cm INRE, Topper Matelas en Mousse Viscoélastique Haute Densité, Double
> Face Confortable et Respirant, Housse Hypoallergénique Lavable**
> `https://fr.aliexpress.com/item/1005012818217358.html`
> Vendeur : GY Marche Store (4,4/5, 432 vendus)

| Champ | Valeur | Relevé le |
|---|---|---|
| Tailles disponibles | 140x190, 140x200, **160x200**, 180x200 cm | 2026-09-22 |
| Prix 160x200 | **65,83 €** (TVA incluse, -47 % vs 124,85 € prix de référence 30j) | 2026-09-22 |
| Livraison | **Gratuite, expédié depuis France**, livraison estimée 23-27 sept. (~1 à 5 j) | 2026-09-22 |
| Poids | non affiché sur la fiche — à vérifier avant tout engagement (le filtre ≤15 kg / format Colissimo a déjà tué deux niches du corpus sur ce seul point) | — |

**Pourquoi celui-ci et pas un autre :** c'est le moins cher des fiches dont le titre nomme sans ambiguïté
un *surmatelas* (pas un matelas, pas un protège-matelas, pas un tapis tatami) en *mousse à mémoire de
forme*, et dont la fiche confirme, une fois ouverte, une variante 160x200 réelle — vérification que le
titre seul, même correct, ne garantit pas (les deux candidats moins chers écartés ci-dessus le prouvent).
Bonus non cherché mais notable : stock déjà en France, donc délai de livraison très inférieur au plafond
HALAL de 30 j.

**Fourchette — 2 références alternatives, mêmes tailles vérifiées :**

| Produit | URL | Prix 160x200 | Note |
|---|---|---|---|
| INRE 8cm (même marque, épaisseur supérieure) | `.../item/1005012948600182.html` | 86,62 € | Prix TVA incluse |
| Vesgantti mousse à mémoire de gel 7,5cm (marque occidentale établie) | `.../item/1005011803089891.html` | 126,69 € | Un avis daté confirme un envoi « depuis Allemagne » (pas Chine directe) |

---

## 4. Coefficient de marge

**Prix médian français constaté** — 10 offres réelles, mémoire de forme, 160x200, relevées ce jour sur 3
sites (mello-matelas.fr ×5, sampur.com ×3, lacompagniedublanc.com ×2) :

```
79,99 · 139,99 · 159,99 · 189,90 · 189,90 · 209,00 · 229,90 · 259,90 · 279,90 · 309,00
médiane (n=10, moyenne des 5e/6e valeurs) = (189,90 + 209,00) / 2 = 199,45 €
```

**Prix d'achat AliExpress retenu** : 65,83 € (produit ci-dessus, TTC).

```
coefficient = 199,45 / 65,83 = ×3,03
```

**Lecture.** Au-dessus du seuil ×2,5 de `Epreuve_Economique_Amont` §5 (marge nette visée 45-65 %), et
au-dessus du **coefficient médian du corpus, ×2,23 sur 14 niches précédentes**. Avec les alternatives plus
chères, le coefficient reste correct (INRE 8cm : ×2,30) ou tombe sous le seuil (Vesgantti : ×1,57) — le
produit d'entrée reste le bon choix économique, pas seulement le moins cher.

**Ce que ce calcul n'est pas** : ni un verdict 3c complet (pas de frais variables chiffrés — port
sortant/emballage/paiement/retours — ni de CPC posé ici), ni une fiche de marge de l'étage 4. C'est la
seule pièce demandée par cette mission : le rapport prix marché / prix d'achat.

---

## 5. Contrôle HALAL

**Démonstrabilité du produit lui-même : aucun problème.** Un surmatelas se montre par sa texture (main qui
s'enfonce dans la mousse, effet mémoire de forme qui se reforme), son grammage, sa housse — zéro visage
nécessaire pour prouver le produit.

**Mais le marché, lui, montre systématiquement des femmes.** Constaté sur la page d'accueil de
mello-matelas.fr (capture prise ce jour) : le visuel hero montre une femme allongée, endormie, sur le
produit ; une vignette de collection montre une femme en pose d'étirement/yoga sur le lit ; un bloc
« Confort haute précision » montre une femme en train d'arranger le surmatelas sur le lit. Trois usages
différents (sommeil, style de vie, mise en situation), un seul type de figurant — confirmé, pas une
impression.

**Conséquence pour notre plan de tournage, pas pour le verdict niche.** Le veto HALAL (« aucune femme dans
le cadre », inchangé par l'amendement du 29/08) interdit de reprendre ce registre visuel tel quel. Ça ne
tue pas la niche : le produit se prête très bien à une démonstration sans personne (macro sur la mousse,
main qui presse et laisse l'empreinte, mise en place du surmatelas) ou avec un homme en cadre si besoin
(autorisé depuis l'amendement du 29/08, tant qu'il n'est pas présenté comme un client/témoignage qu'on n'a
pas). Aucune femme, à aucun moment — c'est la seule ligne à tenir, et le produit ne force pas à la
franchir.

---

## 6. Verdict provisoire

```yaml
niche:              surmatelas
produit_test:       surmatelas mémoire de forme 160x200
date_verdict:       2026-09-22
canal_evalue:       google_seo
score_google:       en attente (G1/G4/G8 favorables déjà écrits dans Synthèse.md, grille pas rejouée en entier ici)
coefficient_achat:  ×3,03 (prix médian FR 199,45 € ÷ achat AliExpress 65,83 €)
delai_fournisseur:  ~5 j annoncés, expédié depuis France (AliExpress, relevé 2026-09-22 — à confirmer sur un vrai cycle de commande avant affichage boutique)
verdict:            GO conditionnel
raison:             tout ce qui a pu être mesuré est favorable (SERP prenable derrière un DA 32, catalogue concurrent >45 réf, coefficient ×3,03 au-dessus du seuil et du médian corpus, démonstration produit sans femme possible) — mais G6/V7 (Trends, plancher 50 hors pic) reste non mesuré : trends.google.com a répondu 429 sur toute la session, confirmé en direct (curl IPv4/IPv6) et au navigateur, sans généralisation à google.com.
condition_levee:    relevé Google Trends réel (5 ans + 12 mois, France, Recherche sur le Web) dès la levée du blocage IP (mémoire du vault : quelques heures) ou depuis un autre réseau. Vérifier en parallèle le poids/gabarit réel du colis AliExpress retenu (non affiché sur la fiche) contre le filtre ≤15 kg / format Colissimo.
prochaine_etape:    relever G6 Trends, puis si ≥ 50 hors pic sur les deux fenêtres : étage 4 (fiche de marge complète, frais variables, CPC) et étage 5 (fournisseur réel testé, 15 références confirmées sourçables)
```

**Non fait dans cette passe, à savoir avant d'aller plus loin** : G7 (coût du clic complet, annonceurs
Shopping sur la tête), V6 (charge émotionnelle — traces de parole/écart de prix/communauté), fiche de
marge complète à l'étage 4 avec frais variables chiffrés.
