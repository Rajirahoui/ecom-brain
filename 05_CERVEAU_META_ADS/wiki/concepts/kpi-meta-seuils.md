---
type: concept
title: KPI Meta Ads et seuils de decision
created: 2026-07-20
updated: 2026-11-03
tags: [meta-ads, kpi, cpm, cpc, ctr, roas]
sources: [[2026-07-20-qamar-testing-module]], [[2026-11-03-qamar-v2-testing]]
---

# KPI Meta Ads et seuils de decision

Source : module 6 Qamar (077), completes par les coachings creas et l'etude de cas 083. Claims cited. Regle transverse : **le ROAS prime sur tout** ([[roas-breakeven]]) — un KPI moche est pardonne si la rentabilite est la.

<!-- v2:2026-11-03-qamar-v2-testing -->
> [!important] Formation Qamar **v2** (2026-11) — fait foi
> Benchmark v2 (vidéo 064) — **le ROAS prime sur tout** :
> - **CPM** : FR < 20 € (30-40 possible) · UK < 30 € (40) · US < 80 € (150 vu rentable) — sert à détecter une pénalité, jamais à couper.
> - **Hook rate 3 s** > 25 % · **CTR lien** > 1,8 % (< 1,2 → refaire la créa).
> - **CPC lien** : FR **< 0,80 €** cible, < 1 € = pas de coupe, > 1 € cher, 2-3 € inquiétant · UK < 1,3 € (1,5) · US < 2,5 $ (< 2 top).
> - **Coût/ATC** ≤ panier moyen ÷ 3 · **CPA** ≤ CPA max · **ROAS** > BE. Pas de seuil v2 pour le coût/paiement initié ; taux de conversion US 4-9 %.
> - Préréglage **« Qamar KPI »** : Diffusion, Nom de l'ad set, Budget, CPM, CTR, Hook rate 3 s, CPC, Coût/ATC, Coût/paiement initié, Coût/achat, ROAS des achats, Valeur de conversion, Montant dépensé, Achats [062].
> Source : [[2026-11-03-qamar-v2-testing]]. Le contenu v1 ci-dessous est conservé ; ce qui contredit cet encadré est **remplacé par la v2**.


| KPI | Definition | Seuil « bon » | Notes |
|---|---|---|---|
| **CPM** | cout pour 1 000 impressions | voir l'echelle detaillee ci-dessous | La lecon 077 annonce « < 10 EUR FR » mais les coachings donnent des seuils bien plus permissifs — ce sont eux qui font foi en pratique. |
| **Hook rate** | lectures video 3 s ÷ impressions | repere **25 %** (087) ; 54 % vu en tres bon | Metrique personnalisee a creer. ⚠️ Le coach relativise fortement en 087 : « ca depend de plein de trucs », une video a hook moyen peut tres bien vendre. |
| **CTR (lien)** | clics lien ÷ impressions | **> 1,8 %** (087) — 2,5 % valide en live (086) | ⚠️ Juge **peu representatif** (087) : quand les CPM sont hauts, l'audience est plus qualifiee et le CTR monte mecaniquement (2-5 %) ; CPM bas → CTR bas. **Preferer le CPC.** |
| **Cout/achat (CPA)** | cout par vente | pas de seuil absolu | Se juge contre le prix produit : CPA 50 EUR sur un produit a 200 EUR = tres rentable ; sur un produit a 49 EUR = perte. C'est le levier principal du ROAS. |
| **CPC (lien)** | cout par clic | **FR < 0,80 EUR** · **UK < 1,30 EUR** (ideal < 1) · **US < 2,50 EUR** | **L'indicateur roi** (087) : plus fiable que le CTR. En France, meme a 1 EUR « il faut changer quelque chose » ; 3 EUR = bug probable. Varie par niche (beaute cher, jardinage moins). |
| **Cout/ATC** | cout par ajout panier | **= panier moyen ÷ 3** | Le seuil le plus actionnable (087). Ex. produit 39 EUR + 4,90 de livraison ≈ 45 EUR de panier → **~15 EUR de cout/ATC acceptable**. Depend de la pub ET de la page produit. |
| **Cout/achat** | cout par vente | ~15 EUR juge « top » (cas Canada) | Depend du prix produit. |
| **ROAS** | CA ÷ depense | **> ROAS BE** | Le seul juge de paix. |
| **Achats (volume)** | nb de ventes par crea | **7-8 ventes = crea prouvee, scalable** | 17 achats a ROAS 6,5 > 1 achat a ROAS 8. |
| **Taux de conversion site** | | **> 2 %** bien (6 % vu en cas ideal) | |
| **Depense minimum** | avant toute analyse | **>= 20 EUR/ad set**, >= 50 EUR/CBO | Aucune decision en dessous. |

## Echelle CPM reelle (coachings 084/085/086 — prime sur la lecon 077)

| CPM France | Lecture |
|---|---|
| 15 EUR | bien |
| **20 EUR** | **normal / OK** (« magnifique » en beaute, normal en bebe/animaux) |
| > 25 EUR | cher (086) |
| 35 EUR | « un peu eleve mais ca va » (085) |
| 40-60 EUR | anormal → probleme de crea |
| 80-90 EUR | « impossible » → crea rejetee par l'algo, a refaire entierement |

UK : 20-30 EUR normal (donc 20 EUR au UK = tres bien). US : plus cher encore. Canada vu a 47-48 EUR et rentable.

⚠️ **Le CPM ne se lit JAMAIS seul** : (a) il n'a de sens que rapporte a la niche et au marche ; (b) il est ininterpretable sous 20 EUR de depense ; (c) il demarre haut puis baisse — attendre ~2 jours ; (d) **le ROAS prime** : « meme si tu as un CPM a 300 EUR, tu as depense 22 EUR, tu as fait tes ventes, t'es rentable, c'est bon » (085, [33:14]). Les seuils CPM/CPC ne servent qu'**en l'absence de ventes**, comme outil de diagnostic ([[arbre-decision-testing]]).

Reperes CPC confirmes en live : **0,55 EUR FR = tres bien**, < 0,60 EUR = bien, < 1 EUR = acceptable. CTR **2,5 % = bonnes stats**.

## Setup des colonnes (a faire une fois)

Ads Manager → colonnes personnalisees, dans l'ordre : Diffusion · Nom de l'ad set · Budget · CPM · CTR (clics sur le lien) · **Hook rate** (metrique personnalisee : lectures video 3 s ÷ impressions, format %) · CPC (lien) · cout/ATC · cout/paiement initie · cout/ajout infos paiement · cout/achat · ROAS (achats uniquement) · valeur de conversion · montant depense · achats. **Enregistrer comme prereglage** (ex. « KPI 2026 ») sinon tout est perdu.

## ⭐ Correction majeure : le CPC d'abord, pas le CPM (live 146 « Analyse des performances »)

Ce live **declasse le CPM** comme metrique de decision, contrairement a l'ordre enonce en 087 :

- **On commence par le CPC.** Le CPM ne sert qu'a repondre a « est-ce que Meta penalise ma pub ? » — **jamais a couper**.
- **Le CTR est secondaire** : des pubs a faible CTR sortent de bons ROAS.
- **Mecanisme explicatif** : quand le CPM est cher, Meta sert des **audiences plus qualifiees**, donc le CTR monte — et **le CPC final peut etre identique** a celui d'une pub a 20 EUR de CPM [34:06]. Consequence directe : **ne jamais couper une pub rentable au motif d'un CPM eleve.**
- Le formateur **deconseille explicitement une grille de CPM figee** : ca varie par niche, saison et marche — « en disant ca, vous allez faire des erreurs ». Il admet que sa propre grille est datee (« ca a un petit peu augmente »).
- Le CPM **redescend** apres ~1 semaine si la pub genere de l'interaction (commentaires) ; des J2 aux US. S'il est tres eleve des le depart, ne pas esperer de baisse.

**Ordre de lecture retenu** : ROAS (des qu'il y a des ventes) → **CPC** → cout/ATC → cout par paiement initie → CPA. Le CPM devient un **signal de conformite** (mot-cle interdit, trop de peau, avant/apres), pas un critere de coupe.

## ⭐ Le CTR est une FONCTION du CPM — pas un critere autonome (coaching 151)

Explication mecanique qui invalide le CTR comme seuil independant :

> « Le CTR joue vachement en fonction de ton CPM. Quand tu as un CPM bas — imagine 8 EUR — tu vas avoir des CTR a 1,2 ou 1,5. Et quand tu as un CPM eleve, tu vas avoir de gros CTR, parce que le trafic va etre plus quali, mieux cible » [24:38].

**Consequence : un CTR eleve peut etre le SYMPTOME d'un CPM cher, pas un bon signal.** Le seuil « CTR > 1,8 % » d'un eleve est explicitement invalide en live comme critere de validation autonome. Repere donne : « au-dessus de 1,5-2 % c'est bien », mais **toujours relatif au CPM** (exemple : CPM 8 EUR → CTR 1,2-1,5 % est normal et sain).

C'est cohérent avec la regle du live 146 : on lit le **CPC** en premier, pas le CTR.

## La chaine de seuils derivee du prix produit (live 146)

Enchainement complet, calculable pour n'importe quel produit :

**cout/ATC = prix ÷ 3** → **cout par paiement initie = ce chiffre × 2** → **cout par achat <= prix du produit** (en testing on est encore en perte, mais c'est le plancher d'espoir).

Exemple produit a 45 EUR : ATC ~15 EUR → paiement initie ~30 EUR → achat <= 45 EUR.

## Reperes CPM et CPC par marche (live 146, a qualifier par niche)

CPM France : < 15 EUR tres bon · **9 EUR excellent** · > 25 EUR Meta n'aime pas · 46/65/83 EUR = rejet manifeste. **Beaute FR : 30 EUR n'est pas choquant** ; certaines niches descendent a 6 EUR. Plus cher en Q4.
CPC : **US 2-3 EUR a J1** puis baisse (<= 1,50 EUR bien, < 1 EUR top) · **Australie < 1 EUR**. CTR cible enonce ici : **> 2,5 %** (contre 1,8 % en 087 — les deux claims coexistent).

## Ordre de lecture impose (087)

**1. Le ROAS d'abord** (global ET par pub). S'il est bon, tout le reste est secondaire : « si j'ai un bon ROAS, meme avec un CPM a 1 million, je m'en fiche » [41:39].
**2. S'il est mauvais**, redescendre dans l'ordre du funnel : CPM → (CTR) → **CPC** → **cout/ATC** → cout/paiement initie → CPA.

**Cible de ROAS = ROAS breakeven + 1** (087) : si BE = 1,4 → couper sous 1,5, viser **au moins 2,4**. 1,6 = « pas foufou ». Voir [[roas-breakeven]].

## Fiabilite du tracking (087) — a integrer dans toute lecture

Meta **ne traque pas 10 a 15 %, parfois 20 % des ventes** ; la data peut n'arriver que le lendemain. Sur 10 ventes reelles, en attendre 7-8 attribuees. Methode : attribuer mentalement les ventes manquantes a la pub qui a les meilleurs CPC / cout-ATC / cout-paiement-initie. Une vente Shopify sans ligne dans Meta n'est donc PAS une anomalie.

## Lecture en entonnoir

Suivre la chaine impression → clic → ATC → checkout → achat : **l'etape ou la data « devient bizarre » est celle a corriger**. CPC eleve → creas. Bon CPC sans ATC → offre/page/copy. Bons ATC sans vente → forte traction, iterer ads et offre. Detail : [[arbre-decision-testing]].
