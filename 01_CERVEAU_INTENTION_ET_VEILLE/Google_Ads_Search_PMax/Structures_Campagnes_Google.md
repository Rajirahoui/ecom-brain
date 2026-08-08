---
type: methode
title: Structures de campagnes Google — Search, Shopping, Performance Max
cerveau: INTENTION
updated: 2026-08-08
tags: [google-ads, merchant-center, performance-max, consent-mode]
---

# 🎯 Structures de campagnes Google (Search · Shopping · PMax)

> [!abstract] Mission
> Acheter la demande **déjà formulée**, sans la payer deux fois et sans mentir dans une annonce. Ce fichier couvre le choix de format, l'arborescence de compte, la correspondance des mots-clés, le flux Merchant Center, le budget de test, la mesure sous consentement et la rédaction conforme.
>
> **Entrées** — la carte de mots-clés (colonnes intention et page cible) de [[01_CERVEAU_INTENTION_ET_VEILLE/Referencement_Semantique/Mots_Cles_SEO_GEO|Mots-clés SEO & GEO]] · le catalogue avec prix TTC, disponibilité et délais **réels** · l'offre validée · les pages légales complètes.
> **Sortie** — `Niches/<niche>/Google Ads — Structure compte.md` : arborescence, listes de négatifs, flux Merchant validé, plan de mesure, règles de décision écrites **avant** le lancement.
> **Cerveau de rattachement** — [[01_CERVEAU_INTENTION_ET_VEILLE/00_Cerveau INTENTION|Cerveau INTENTION & VEILLE]].

> [!danger] Préalable bloquant
> On n'allume aucune campagne avant deux conditions : le store a passé le SHIP GATE (étape 8 du PLAYBOOK), **et** la mesure est installée et vérifiée par une commande test. Payer du trafic vers une page non validée et non mesurée, c'est brûler le budget deux fois : une fois en clics, une fois en apprentissage impossible.

---

## 1. Search, Shopping ou Performance Max

| Format | Ce qui le déclenche | Ce qui s'affiche | À utiliser quand | À éviter quand |
|---|---|---|---|---|
| **Search** | un mot-clé | annonce texte | la requête existe et qualifie ; on veut du contrôle fin ; défense de la marque | catalogue très large et requêtes trop génériques : le coût par clic devient ingérable |
| **Shopping standard** | requête + flux produit | image, prix, marchand | produit visuel, prix tenable, flux propre ; on veut garder la main sur les requêtes et les enchères | flux non conforme ; marge trop faible pour absorber le coût par clic |
| **Performance Max** | signaux automatisés, tous les inventaires | Search, Shopping, Display, YouTube, Discover, Gmail | on a déjà un historique de conversions et un flux propre ; on accepte de perdre la visibilité sur le placement | store neuf sans conversions : l'algorithme apprend sur du bruit et le diagnostic devient impossible |
| **Demand Gen** | audiences, pas requêtes | créas visuelles | relève de la logique d'**interruption** : ce n'est pas ce cerveau | — |

**Ordre de déploiement pour un store neuf FR :**

1. **Search Marque** (défense, budget faible) + **Shopping standard** sur le catalogue → on apprend quelles requêtes convertissent réellement, avec des données lisibles.
2. **Search Générique** sur les requêtes transactionnelles identifiées dans la carte de mots-clés, une fois que les termes de recherche du Shopping ont confirmé lesquelles valent la peine.
3. **Performance Max** seulement une fois qu'il existe un historique de conversions propre et un flux sans erreur.

> [!warning] PMax cannibalise
> Performance Max peut servir les requêtes de marque et récolter des ventes déjà acquises par ailleurs (SEO, retour direct, notoriété créée par les campagnes d'interruption). Son ROAS paraît alors excellent sans qu'aucune vente nouvelle n'ait été créée. Si PMax tourne en même temps qu'une campagne Search Marque, **exclure la marque de PMax** et juger la performance sur le chiffre d'affaires **total** Shopify, pas sur le tableau de la plateforme.

## 2. Arborescence de compte

```
Compte
├── Search — MARQUE                    budget faible · exact + expression · défense
├── Search — GÉNÉRIQUE                 1 groupe = 1 intention = 1 page de destination
│   ├── Groupe: <intention A>          5-15 mots-clés proches → /collections/<slug>
│   └── Groupe: <intention B>          5-15 mots-clés proches → /products/<slug>
├── Shopping — STANDARD                subdivision par marge, pas seulement par catégorie
│   ├── Groupe de produits: forte marge / best-sellers    enchère haute
│   └── Groupe de produits: reste du catalogue            enchère basse
└── Performance Max — <catégorie>      plus tard · 1 groupe d'éléments par thème réel
```

| Principe | Raison |
|---|---|
| **Une campagne = un budget = une décision** | mélanger marque et générique dans une même campagne laisse la marque, moins chère, absorber le budget et masquer la vraie performance du générique |
| **Un groupe d'annonces = une intention = une page** | si deux mots-clés méritent deux pages différentes, ce sont deux groupes. Une page de destination mal alignée détruit le taux de conversion avant même le copy |
| **Segmenter par marge** | le pilotage se fait sur la marge, pas sur le chiffre d'affaires : un ROAS élevé sur un produit à faible marge peut détruire le résultat |
| **Séparer par zone si les frais/délais diffèrent** | France et reste UE n'ont ni les mêmes coûts de livraison ni les mêmes délais annoncés — donc pas la même rentabilité |
| **Peu de campagnes au démarrage** | un compte fragmenté disperse les conversions et allonge l'apprentissage |

## 3. Correspondance des mots-clés et exclusions

| Correspondance | Syntaxe | Portée réelle | Usage pour un store neuf |
|---|---|---|---|
| Exact | `[mot clé]` | requêtes de même **sens**, pas seulement la formulation littérale | cœur transactionnel + marque |
| Expression | `"mot clé"` | requêtes contenant ce sens | extension contrôlée, après validation des termes de recherche |
| Large | `mot clé` | large, dépend des signaux du compte | uniquement avec un budget de découverte séparé, des négatifs serrés et une relecture hebdomadaire du rapport de termes de recherche |

> [!warning] L'exact n'est plus littéral
> Les correspondances se sont assouplies au fil des années : un mot-clé exact déclenche des requêtes jugées de même sens. **Le rapport de termes de recherche est la seule vérité** sur ce qui a été acheté. Le relire chaque semaine au démarrage, sans exception : c'est là que le budget fuit.

Familles de mots-clés à exclure, à construire dès le premier jour :

| Famille | Exemples de termes | Pourquoi |
|---|---|---|
| Gratuité | gratuit, gratuitement, télécharger, PDF | aucune intention d'achat |
| Occasion / DIY | occasion, d'occasion, leboncoin, fabriquer soi-même, tuto, patron, DIY | on vend du neuf |
| Emploi / B2B | emploi, salaire, grossiste, fournisseur, en gros, revendeur | mauvais public |
| Réparation / SAV | réparer, pièce détachée, notice, mode d'emploi, garantie <marque tierce> | intention informationnelle |
| Marketplaces | amazon, aliexpress, temu, cdiscount, wish | l'internaute veut la marketplace, pas une boutique |
| Concurrents | `<marques concurrentes>` | à exclure par défaut ; ne les cibler que dans une campagne de conquête assumée et conforme |
| Hors zone | `<pays non livrés>` | on ne livre pas |
| Hors catalogue | attributs, tailles, matières qu'on ne vend pas | clics garantis perdus |

Bonnes pratiques : listes de négatifs **partagées au niveau du compte** pour les familles universelles, listes spécifiques par campagne pour le reste. Ajouter les négatifs au fil du rapport de termes de recherche, jamais par anticipation seule.

## 4. Flux produit Merchant Center

Le flux est la pièce la plus fragile de tout le dispositif : une erreur de prix suspend la diffusion, une page légale manquante suspend le compte.

| Champ | Attendu | Piège FR/EU |
|---|---|---|
| `id` | identifiant stable et unique | le changer casse l'historique du produit |
| `title` | produit + attributs distinctifs, mot-clé tôt, ~150 caractères max | texte promotionnel ou MAJUSCULES : refus |
| `description` | factuelle et complète | HTML, liens, mentions promotionnelles |
| `link` | URL canonique en https | redirection, page 404, page nécessitant un compte |
| `image_link` | image produit propre, produit seul, fond net | filigrane, texte incrusté, bandeau promo : refus |
| `availability` | `in stock` / `out of stock` — **réelle** | disponibilité mensongère : suspension |
| `price` | prix **TTC en EUR**, identique au centime à celui de la page | écart flux/page : cause de refus la plus fréquente |
| `sale_price` + `sale_price_effective_date` | uniquement si le prix de référence a **réellement** été pratiqué | prix de référence fictif : pratique trompeuse et refus |
| `brand`, `gtin` / `mpn` | identifiants réels du produit | inventer un GTIN : jamais |
| `condition` | `new` / `used` / `refurbished`, exact | — |
| `shipping` | frais et délais réels par zone | délai annoncé qui ne peut être tenu |
| `google_product_category`, `product_type` | catégorisation correcte et précise | mauvaise catégorie = requêtes hors sujet et budget perdu |

Causes fréquentes de refus ou de suspension :

| Motif | Déclencheur concret | Correction |
|---|---|---|
| Écart de prix ou de disponibilité | flux non synchronisé avec le store | resynchroniser, vérifier devise et TTC, recontrôler après mise à jour |
| Informations professionnelles insuffisantes | mentions légales, coordonnées ou politique de retour absentes/incomplètes | publier des pages complètes : identité de l'éditeur, contact réel, CGV, retour 14 j, livraison |
| Politique de retour manquante ou vague | page absente ou générique | page dédiée : délai, procédure, qui paie le retour, délai de remboursement |
| Représentation trompeuse | promesse invérifiable, prix barré fictif, avis fabriqués | supprimer la pratique — ne jamais chercher à contourner |
| Image non conforme | filigrane, texte promo incrusté, visuel générique | image produit propre (produit seul, plan objet, mains ; aucun visage) |
| Produit interdit ou restreint | catégorie sensible, allégation santé | vérifier la politique en vigueur **avant** de lister |
| Site incomplet | checkout cassé, page produit inaccessible, frais de port non annoncés | corriger avant re-soumission |

> [!danger] Une suspension se paie cher
> Lever une suspension de compte Merchant Center est long et incertain. Deux heures de vérification avant la première soumission valent mieux que trois semaines de compte bloqué. Et une pratique trompeuse ne se « corrige » pas en la déguisant : elle se supprime.

## 5. Budget de test et règles de décision

**Principe :** écrire la règle de décision **avant** de voir les chiffres. Une règle écrite après coup est toujours réécrite pour justifier ce qu'on avait déjà envie de faire.

Avant de lancer, fixer par écrit : budget total du test · durée minimale · seuil de dépense par mot-clé ou groupe · action décidée d'avance pour chaque cas de figure.

**Dimensionnement** — repère de méthode, à calibrer sur ses propres données et jamais à réciter : un mot-clé ou un groupe n'est lisible que lorsqu'il a dépensé un multiple du coût d'acquisition cible. Tant que la dépense reste inférieure à ce seuil, l'absence de vente ne prouve rien.

| Situation observée **au seuil fixé** | Lecture | Action décidée d'avance |
|---|---|---|
| Seuil de dépense atteint, zéro conversion | l'intention ne convertit pas, ou la page ne tient pas la promesse | vérifier d'abord la page de destination ; si elle est conforme, couper le mot-clé/groupe |
| Conversions, mais au-dessus du coût cible | trafic qualifié, trop cher | resserrer la correspondance, ajouter des négatifs, baisser l'enchère, améliorer la page — une modification à la fois |
| Conversions au coût cible | ça tient | monter le budget **par paliers** ; un doublement brutal relance la phase d'apprentissage |
| Beaucoup d'impressions, très peu de clics | annonce hors sujet, ou requêtes mal ciblées | lire le rapport de termes de recherche, réécrire l'annonce, afficher le prix |
| Bon taux de clic, très peu de ventes | l'annonce promet autre chose que la page | aligner annonce et page : même offre, même prix, même délai |
| Dépense concentrée sur un ou deux termes larges | fuite | négatifs immédiats, retour en expression ou exact |
| Performance qui s'effondre après une modification | apprentissage relancé | ne rien retoucher pendant la stabilisation ; c'était une modification de trop |

Règles de patience :

- **Une variable à la fois.** Changer enchère, annonce et page le même jour rend le résultat illisible.
- **Juger sur des semaines entières**, jamais sur un jour ou un week-end isolé.
- Les modifications structurelles (budget, stratégie d'enchères, ciblage) relancent l'apprentissage : les grouper et les espacer.
- Piloter sur la **marge**, pas sur le chiffre d'affaires ni sur le ROAS affiché.

## 6. Suivi des conversions et consentement RGPD

| Élément | Exigence | Vérification |
|---|---|---|
| Balise Google + GA4 | installées, événement d'achat côté site, **valeur réelle** de la commande, devise EUR | commande test de bout en bout |
| Déduplication | **un seul** événement d'achat par commande | Shopify, balise et applications peuvent compter la même vente deux ou trois fois — comparer sur une même fenêtre |
| Bannière de consentement | consentement **préalable** au dépôt des cookies publicitaires ; refuser doit être aussi simple qu'accepter ; aucune case pré-cochée ; aucun dépôt avant choix | inspection réelle du navigateur, pas confiance dans l'application |
| Consent Mode v2 | transmettre `ad_storage`, `ad_user_data`, `ad_personalization`, `analytics_storage` | sans ces signaux, les conversions issues de l'EEE ne sont plus correctement attribuées |
| Politique de confidentialité | ce qui est collecté, par qui, combien de temps, comment s'y opposer | page publiée, à jour, liée depuis la bannière |
| Mentions légales | identité de l'éditeur, hébergeur, contact | exigé aussi par Merchant Center (§4) |
| Suivi avancé des conversions | données client hachées : possible, mais exige une base légale et une information claire | ne pas l'activer sans mise à jour préalable de la politique de confidentialité |

> [!note] Conséquence à assumer
> Après consentement, la mesure est **partielle par construction**. Un ROAS de plateforme n'est pas un chiffre comptable : il se réconcilie avec le chiffre d'affaires réel Shopify sur la même période. Décider sur le seul tableau de la régie, c'est décider sur une estimation modélisée.

## 7. Rédaction d'annonces conforme

| Règle | Application | Interdit |
|---|---|---|
| Promesse vérifiable | « livraison France <n>-<n> jours ouvrés » si c'est le délai réel | « livré en 24 h » si ce n'est pas garanti |
| Prix | TTC, cohérent avec la page au centime | prix d'appel sur un produit indisponible |
| Promotion | uniquement si le prix de référence a réellement été pratiqué (règle du prix antérieur — vérifier le texte en vigueur) | remise fictive, « -70 % » permanent |
| Superlatifs | seulement si prouvables et sourcés | « n°1 », « le meilleur », « élu <x> » sans preuve |
| Urgence | uniquement une échéance réelle et datée | compte à rebours perpétuel, « stock limité » non vérifié |
| Santé / bien-être | bénéfice d'usage factuel uniquement ; les allégations santé sont encadrées et restreintes par les politiques publicitaires | « soigne », « guérit », « fait maigrir » |
| Finance / revenus | aucune promesse de gain | « gagnez <n> € par mois » |
| Cohérence annonce ↔ page | même offre, même prix, même délai des deux côtés | annonce qui promet ce que la page ne montre pas |
| Assets / extensions | liens annexes vers des pages **réelles** (livraison, retours, guides) | extension pointant vers une page inexistante |
| Visuels (Shopping, PMax) | produit seul, plan objet, mains, silhouette de dos sans visage | tout visage d'homme, toute présence féminine |

> [!danger] Annonces responsives : le piège de la combinaison
> Les annonces responsives assemblent automatiquement les titres et descriptions fournis. **Si une combinaison possible produit une phrase fausse, l'un des éléments ne doit pas exister.** Épingler ce qui doit toujours s'afficher (prix, délai réel), tester les combinaisons, et ne jamais laisser l'algorithme composer une promesse que le store ne tient pas. Une machine qui assemble n'excuse pas un mensonge.

## 8. Tableau de diagnostic

| Symptôme | Cause probable | Action |
|---|---|---|
| Produits refusés en masse dans Merchant Center | écart prix/disponibilité entre flux et pages, ou pages légales incomplètes | resynchroniser le flux ; compléter mentions légales, CGV, retour, livraison |
| Compte Merchant suspendu pour « représentation trompeuse » | prix barré fictif, promesse invérifiable, avis fabriqués | supprimer la pratique, refondre la page, demander un réexamen — jamais contourner |
| Aucune impression sur Search | enchère trop basse, mot-clé sans volume réel, zone trop étroite, annonce refusée | vérifier l'état d'approbation, la zone, l'enchère, l'existence du volume |
| Beaucoup d'impressions, très peu de clics | annonce hors sujet, prix absent, position basse | lire les termes de recherche, réécrire, ajouter les assets |
| Clics chers, zéro vente | requêtes non transactionnelles, page de destination faible, offre non compétitive | négatifs, réaligner intention → page, revoir l'offre |
| ROAS PMax excellent, chiffre d'affaires global inchangé | PMax récolte la marque et une demande déjà acquise | exclure la marque de PMax, comparer au CA total Shopify |
| Conversions Google supérieures aux commandes Shopify | double comptage (balise + application + thème), ou fenêtre d'attribution différente | déduplication, commande test, comparer sur la même fenêtre |
| Conversions qui chutent après la mise en place de la bannière | mesure post-consentement partielle | vérifier Consent Mode v2, puis piloter sur le CA réel |
| Coût qui explose après passage en large | absence de négatifs | revenir en expression, construire la liste de négatifs, relire le rapport de termes chaque semaine |
| Search Marque anormalement cher | concurrents qui enchérissent sur la marque, ou faible qualité annonce/page | aligner annonce et page sur la marque ; évaluer si la défense vaut son coût |
| Performance instable après chaque modification | trop de changements rapprochés | figer, laisser stabiliser, une variable à la fois |
| Ventes correctes mais résultat négatif | pilotage sur le CA et non sur la marge | recalculer par produit avec marge, frais de livraison et retours |

## 9. Anti-patterns

1. **Allumer Performance Max en premier** sur un store neuf, sans conversions ni flux propre : la campagne apprend sur du bruit et devient indiagnosticable.
2. **Laisser la marque dans PMax** puis lire son ROAS comme une création de valeur.
3. **Lancer avant la mesure** ou avant le SHIP GATE.
4. **Mots-clés larges sans négatifs** et sans relecture hebdomadaire du rapport de termes de recherche.
5. **Juger en trois jours**, ou sur un week-end.
6. **Modifier cinq paramètres le même jour**, puis conclure sur ce qui a marché.
7. **Promettre dans l'annonce ce que la page ne tient pas** — y compris par combinaison automatique d'annonce responsive.
8. **Prix barré fictif** dans le flux ou dans l'annonce.
9. **Piloter sur le chiffre d'affaires** au lieu de la marge.
10. **Traiter le ROAS de la plateforme comme une donnée comptable** au lieu de le réconcilier avec Shopify.
11. **Reprendre une structure de compte d'un autre marché** sans refaire les négatifs et la catégorisation pour la France.
12. **Mélanger ce compte avec les campagnes d'interruption** dans un même tableau de bord : les deux logiques ne se jugent pas avec les mêmes métriques ni au même rythme.

## 10. Definition of done

- [ ] SHIP GATE passé et mesure vérifiée par une commande test **avant** toute diffusion.
- [ ] Arborescence écrite : une campagne = un budget = une décision ; un groupe = une intention = une page de destination.
- [ ] Marque et générique séparés ; marque exclue de PMax si les deux coexistent.
- [ ] Listes de négatifs de compte et de campagne en place dès le premier jour.
- [ ] Flux Merchant Center validé : prix TTC identiques au centime, disponibilité réelle, images conformes (aucun visage), catégorisation correcte.
- [ ] Pages légales complètes et publiées : mentions légales, CGV, retour 14 j, livraison, confidentialité.
- [ ] Consentement conforme (refus aussi simple qu'accepter, aucun dépôt avant choix) et Consent Mode v2 câblé.
- [ ] Déduplication des conversions vérifiée ; valeur de conversion = valeur réelle de commande en EUR.
- [ ] Règles de décision (seuil de dépense, durée, action par cas) écrites **avant** le lancement.
- [ ] Annonces relues : zéro promesse invérifiable, zéro fausse urgence, zéro remise fictive ; combinaisons responsives testées.
- [ ] Pilotage documenté sur la marge, réconcilié avec le chiffre d'affaires réel Shopify.
- [ ] `Niches/<niche>/Google Ads — Structure compte.md` écrit et daté ; première revue des termes de recherche planifiée à J+7.
