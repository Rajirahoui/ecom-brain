---
type: methode
title: Optimisations vitesse & mobile — Core Web Vitals appliqués à une boutique
cerveau: TECHNIQUE
updated: 2026-08-08
tags: [performance, mobile, core-web-vitals, shopify]
---

# ⚡ Optimisations vitesse & mobile

> **Mission** : garantir qu'un store se charge vite et s'utilise au pouce, sur un téléphone moyen et un réseau moyen — pas sur l'ordinateur de celui qui l'a construit.
> **Entrées** : budget de poids fixé au blueprint, store DRAFT construit, visuels du dossier de niche.
> **Sortie** : mesures relevées (pas estimées), corrections appliquées par ordre de rapport gain/effort, écarts résiduels documentés pour le gate Perf.
> Cerveau : [[03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/00_Cerveau TECHNIQUE]].

---

## 1. Principe — la performance est un budget, pas un rattrapage

Une page lente ne se répare pas à la fin : elle se prévient au blueprint. Chaque image, chaque police, chaque application est une ligne de dépense prélevée sur un budget décidé à l'avance ([[03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/design]] §budget perf).

Deux règles de cadrage :

1. **Mesurer, jamais supposer.** « Ça a l'air rapide » sur une fibre et un ordinateur récent ne dit rien de l'expérience réelle. Toute affirmation de performance dans ce système s'appuie sur une mesure datée.
2. **La vitesse sert la vente, pas le score.** Optimiser le chiffre d'un outil en dégradant la lisibilité ou en supprimant une information légale est un échec, quel que soit le score obtenu. L'ordre d'arbitrage reste HALAL > Brand > CRO > SEO > Perf.

## 2. Core Web Vitals, traduits en langage boutique

Trois métriques, mesurées au chargement réel. Les seuils ci-dessous sont ceux publiés par Google ; ils évoluent, **les revérifier à la documentation officielle avant de conclure**.

| Métrique | Ce qu'elle mesure, concrètement | Seuil « bon » publié | Sur une boutique, c'est quoi |
|---|---|---|---|
| **LCP** (Largest Contentful Paint) | le temps avant que le **plus gros élément visible** soit peint | ≤ 2,5 s | presque toujours la **photo produit principale** ou l'image de la bannière d'accueil. Tant qu'elle n'est pas là, le visiteur regarde une page blanche |
| **INP** (Interaction to Next Paint) | le délai entre une action et la réaction visible de la page | ≤ 200 ms | le tap sur « Ajouter au panier », l'ouverture d'un filtre, le changement de variante. Un INP dégradé donne la sensation d'un bouton mort — le visiteur tape deux fois, puis part |
| **CLS** (Cumulative Layout Shift) | le décalage visuel du contenu pendant le chargement | ≤ 0,1 | le prix qui saute quand un widget s'insère, le bouton d'achat qui descend sous la bannière cookies. Sur mobile, cela se traduit par un tap sur le mauvais élément |

À retenir : **le LCP décide si la visite commence, l'INP décide si elle continue, le CLS décide si elle se termine par une erreur de clic.**

## 3. Causes typiques de lenteur sur une boutique Shopify

Classées par fréquence observée sur des stores de niche construits vite.

| Cause | Mécanisme | Métrique touchée |
|---|---|---|
| **Images non compressées ou surdimensionnées** | une photo de 3 000 px servie dans une vignette de 300 px : le navigateur télécharge tout, puis réduit | LCP, poids total |
| **Format inadapté** | PNG utilisé pour une photo, images non servies en format moderne | LCP |
| **Bannière ou vidéo en haut de page** | une vidéo d'ambiance pèse plusieurs mégaoctets et concurrence l'élément principal | LCP, poids |
| **Carrousel / slider** | toutes les diapositives se chargent, y compris celles que personne ne verra ; le script de défilement occupe le fil principal | LCP, INP |
| **Polices web** | fichiers volumineux, plusieurs familles et graisses, chargement bloquant, puis substitution visible | LCP, CLS |
| **Applications tierces** | chaque app charge ses scripts, souvent sur toutes les pages ; certains bloquent le rendu | LCP, INP, CLS |
| **Widgets injectés après coup** | note d'avis, bandeau d'annonce, popup, bannière de consentement insérés une fois la page peinte | CLS |
| **Images sans dimensions déclarées** | le navigateur ne réserve pas la place, le contenu saute à l'arrivée de l'image | CLS |
| **JavaScript du thème mal chargé** | scripts exécutés avant le contenu au lieu d'être différés | LCP, INP |
| **Trop d'éléments par page** | grille de collection affichant l'intégralité du catalogue d'un coup | INP, poids |

## 4. Budget de poids de page

Repères internes de travail, à confirmer par la mesure sur chaque store — **ce ne sont pas des standards officiels**, ce sont les limites que ce système se fixe.

| Poste | Repère visé | Plafond |
|---|---|---|
| Page produit, poids total | ~1 Mo | 2 Mo |
| Page d'accueil, poids total | ~1 Mo | 2 Mo |
| Image de bannière (hero) | ≤ 300 Ko | 400 Ko |
| Image produit principale | ≤ 150 Ko | 200 Ko |
| Vignette de grille | ≤ 60 Ko | 100 Ko |
| Polices, toutes familles et graisses confondues | ≤ 150 Ko | 200 Ko |
| Scripts tiers (applications) | 0 Ko | à justifier ligne par ligne |
| Domaines tiers contactés | 0 à 2 | 3 |

Le budget est écrit dans le blueprint, puis vérifié sur le store construit. Un dépassement se corrige ou se documente — jamais se découvre au gate.

## 5. Méthode d'optimisation, ordonnée par rapport gain/effort

Dérouler dans cet ordre. Remesurer après chaque bloc : sans remesure, l'ordre suivant n'a plus de sens.

| Priorité | Action | Gain attendu | Effort | Détail |
|---|---|---|---|---|
| 1 | **Redimensionner et compresser les images** aux dimensions réellement affichées | fort | faible | §6 |
| 2 | **Supprimer les applications non indispensables** | fort | faible | politique : [[03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Configuration_Shopify/Integrations_Apps]] |
| 3 | **Prioriser l'image principale** (chargement immédiat et priorité haute) et **différer tout le reste** | fort | faible | §6 |
| 4 | **Déclarer largeur et hauteur** sur toutes les images et réserver la place des blocs injectés | fort sur CLS | faible | §8 |
| 5 | **Remplacer le carrousel de bannière par une image fixe** | moyen à fort | faible | une image fixe surpasse presque toujours un slider, en vitesse comme en conversion |
| 6 | **Réduire les polices** : deux familles maximum, graisses strictement nécessaires, format compressé moderne | moyen | faible | §7 |
| 7 | **Retirer la vidéo en haut de page**, ou la remplacer par une image avec lecture au clic | moyen | faible | une vidéo en lecture automatique en haut de page est un budget entier dépensé pour de l'ambiance |
| 8 | **Différer le JavaScript non critique** du thème | moyen | moyen | attention à ne pas casser le sélecteur de variante ni l'ajout au panier |
| 9 | **Paginer les collections** (ou charger par lots) au lieu d'afficher tout le catalogue | moyen | moyen | grille : 12 à 24 produits par vue |
| 10 | **Alléger le balisage** des sections sur mesure | faible | moyen | `shopify-plugin:shopify-liquid` |
| 11 | **Auditer les scripts restants** un par un, domaine par domaine | variable | élevé | ne se justifie qu'après les dix précédents |

## 6. Images — formats, dimensions, chargement

**Formats.** Photo → format moderne compressé servi par le réseau de diffusion de la plateforme (la conversion automatique est généralement assurée selon le navigateur — **le vérifier sur le store réel**). Logo, icône, pictogramme → SVG. Réserver le PNG aux images à transparence nette. Éviter les captures d'écran non retravaillées.

**Dimensions.** Servir au plus le double de la taille d'affichage, pour couvrir les écrans à forte densité, et pas davantage.

| Usage | Largeur source visée | Ratio |
|---|---|---|
| Bannière d'accueil | 1 600 à 2 000 px | fixé une fois, tenu partout |
| Image produit principale | 1 400 à 2 048 px | identique sur tout le catalogue |
| Vignette de grille | 600 à 800 px | identique sur tout le catalogue |
| Icône de réassurance | SVG | — |

**Chargement.** Trois règles suffisent à couvrir la quasi-totalité des cas :

1. L'image la plus grande visible sans défilement (la principale) se charge **immédiatement et en priorité haute** ; elle n'est jamais en chargement différé.
2. **Tout le reste est différé** : images sous la ligne de flottaison, vignettes de galerie secondaire, images de pied de page.
3. Chaque balise image porte **largeur et hauteur** et un jeu de tailles adapté à l'écran, pour qu'un téléphone ne télécharge pas la version destinée à un grand écran.

Erreur classique à bannir : appliquer le chargement différé à l'image principale « puisque c'est mieux pour la performance ». C'est l'inverse : cela retarde précisément l'élément que le LCP mesure.

**Cohérence.** Les ratios et le traitement visuel sont ceux fixés dans [[03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Design_et_UX/Design tokens]] §images. Une image conforme au poids mais hors ratio casse le gate Brand.

**Règles halal, rappelées ici parce qu'elles se vérifient au même moment** : aucun visage d'homme visible, aucune femme dans le cadre, produit jamais déformé ni embelli mensongèrement — y compris sur les images décoratives et les compressions agressives qui modifient la couleur réelle du produit.

## 7. Polices

| Règle | Raison |
|---|---|
| Deux familles maximum (une titre, une texte) | chaque famille supplémentaire est un ou plusieurs fichiers à télécharger avant l'affichage définitif |
| Deux à trois graisses maximum par famille | une graisse inutilisée est un fichier payé pour rien |
| Format compressé moderne uniquement | les formats anciens pèsent nettement plus |
| Polices servies par la plateforme ou hébergées sur le domaine du store | un domaine tiers de plus, c'est une résolution DNS et une négociation de connexion supplémentaires |
| Affichage du texte pendant le chargement de la police | le texte doit être lisible tout de suite, quitte à changer d'apparence ensuite |
| Substitution avec des métriques proches | limite le décalage visuel au moment du remplacement (CLS) |
| Envisager les polices système sur la police de texte | zéro octet téléchargé — option sérieuse pour une niche utilitaire, à arbitrer avec la direction artistique |

## 8. Décalage visuel (CLS) — les quatre coupables habituels

| Coupable | Correction |
|---|---|
| Images sans dimensions déclarées | déclarer largeur et hauteur, ou un ratio en CSS |
| Bannière d'annonce ou bandeau de consentement injecté après le rendu | réserver la hauteur du bloc dès le rendu initial, ou l'afficher en superposition sans pousser le contenu |
| Widget tiers inséré dans la page produit (note d'avis, badge) | réserver l'emplacement, ou supprimer le widget |
| Substitution de police tardive | police à métriques proches + affichage immédiat du texte |

Cas particulier français : **la bannière de consentement RGPD est obligatoire, donc elle ne se supprime pas.** Elle se conçoit : hauteur réservée ou superposition, refus aussi simple que l'acceptation, aucun script marketing déclenché avant le choix. Une bannière conforme et bien intégrée ne coûte presque rien ; une bannière ajoutée à la va-vite casse à la fois le CLS et le premier tap.

## 9. Mobile — l'ergonomie au pouce

Tout se décide à **375 px de large**. Le desktop est une extension.

| Point | Règle de travail | Pourquoi |
|---|---|---|
| **Zone de tap** | cible d'au moins ~44 à 48 px de côté, espacée d'au moins 8 px de ses voisines (repères issus des guides d'interface Apple et Android — **à revérifier à leur documentation**) | un doigt n'est pas un curseur ; deux liens collés produisent une erreur sur deux |
| **Taille de police** | 16 px minimum pour le texte courant **et pour tous les champs de formulaire** | en dessous de 16 px, certains navigateurs mobiles zooment automatiquement à la mise au point du champ, ce qui désoriente et casse la mise en page |
| **Longueur de ligne** | 35 à 45 caractères sur mobile | au-delà, l'œil perd la ligne |
| **Zone du pouce** | les actions principales dans la moitié basse de l'écran ; la navigation secondaire peut rester en haut | ce qui est en haut à gauche d'un grand téléphone est hors d'atteinte à une main |
| **Barre d'achat collante** | sur la page produit, barre basse persistante : nom court + prix + bouton d'ajout. Hauteur réservée dès le rendu | le bouton d'achat reste accessible sans remonter, quel que soit le point de lecture |
| **Contenu de la barre collante** | prix réel, variante sélectionnée, disponibilité vraie. **Aucun compteur, aucune mention de rareté non vérifiée** | interdit absolu : voir `00_CERVEAU_MERE/04_Conformité HALAL` |
| **Galerie produit** | défilement horizontal simple avec indicateur de position, sans lecture automatique | l'automatisme empêche de regarder l'image voulue |
| **Menu** | cinq entrées maximum, accessible en un tap | un menu à tiroirs sur mobile est un menu qu'on n'ouvre pas |
| **Formulaires** | une colonne, libellés visibles (jamais uniquement à l'intérieur du champ), remplissage automatique activé, clavier adapté au type de champ (numérique pour le code postal, courriel pour l'adresse) | chaque champ mal typé coûte une manipulation de clavier |
| **Champs demandés** | strictement ceux nécessaires à la livraison et à la facturation | audit avec `marketing-skills:form-cro` |
| **Frais et délais** | frais de port et délai annoncés **avant** l'écran de paiement | exigence de loyauté et critère du gate CRO ; les coûts révélés tardivement sont une pratique interdite ici |
| **Paiement express** | activé, placé haut dans le tunnel | supprime la saisie manuelle pour une partie des visiteurs |

**Test au pouce** — à faire réellement, sur un téléphone tenu à une main :

1. Ouvrir l'accueil, trouver le produit phare : atteignable sans deuxième main ?
2. Ouvrir la page produit : photo, promesse, prix, bouton d'achat visibles **sans défiler** ?
3. Choisir une variante, ajouter au panier : la page réagit-elle immédiatement au tap ?
4. Aller au panier, puis au paiement : combien de taps, combien de champs, le clavier est-il le bon ?
5. Trouver le délai de livraison et la politique de retour : combien de taps depuis la page produit ?
6. Refaire le parcours avec la bannière de consentement affichée, puis refusée : rien ne casse ?

Un échec à l'une de ces six étapes est un correctif, pas une remarque.

## 10. Méthode de mesure

**Laboratoire contre terrain.** Un audit synthétique donne un diagnostic reproductible et des pistes ; les données réelles d'utilisateurs, disponibles seulement après le lancement et avec un trafic suffisant, donnent la vérité. Avant le lancement, on travaille en laboratoire, en sachant que c'est une approximation.

| Outil | Usage | Moment |
|---|---|---|
| `claude-seo:seo-performance` | analyse détaillée des Core Web Vitals et des recommandations techniques | après le build, puis après chaque bloc d'optimisation |
| MCP `ubersuggest` → `pagespeed_audit` | audit de page, mobile et desktop, comparaison avant/après | mesure de référence et contrôles |
| `playwright-cli` | parcours réel du store, captures à 375 px et en desktop, vérification du rendu et des interactions | à chaque passe, et pour constituer les pièces du gate |
| Console du navigateur | requêtes, poids réel, domaines tiers contactés, erreurs | contrôle final avant gate |

**Contrainte pratique à anticiper :** pendant le build, le store est derrière un mot de passe, donc **les auditeurs externes ne peuvent pas l'atteindre**. Deux voies : mesurer via un lien de prévisualisation de thème partageable (à vérifier sur le store), ou effectuer la mesure de référence juste après la mise en ligne puis corriger. Dans les deux cas, `playwright-cli` reste utilisable en permanence pour le rendu, les interactions et le poids observé.

**Protocole de comparaison** — sans lui, les chiffres ne veulent rien dire :

1. Toujours les mêmes deux pages : l'accueil et une page produit représentative.
2. Toujours le même profil : mobile, réseau bridé.
3. Trois exécutions, retenir la médiane.
4. Consigner la date, l'outil, la valeur, dans le dossier de la niche.
5. Ne changer qu'un bloc d'optimisation entre deux mesures.

## 11. Tableau symptôme → cause → correction

| Symptôme observé | Cause probable | Correction |
|---|---|---|
| Page blanche pendant plusieurs secondes, puis tout apparaît d'un coup | ressource bloquante en haut de page (police, script d'app, feuille de style volumineuse) | différer le non critique, réduire les polices, retirer l'app fautive |
| L'image principale arrive bien après le texte | image trop lourde, ou mise en chargement différé par erreur | redimensionner et compresser, forcer le chargement immédiat en priorité haute |
| LCP dégradé alors que les images sont légères | bannière vidéo, carrousel, ou police bloquante | remplacer la vidéo par une image, supprimer le carrousel, revoir le chargement des polices |
| Le prix ou le bouton d'achat « saute » pendant le chargement | image sans dimensions, widget injecté, bandeau d'annonce | déclarer les dimensions, réserver la place des blocs injectés |
| Le contenu descend quand la bannière cookies s'affiche | bannière insérée dans le flux après rendu | passer en superposition ou réserver la hauteur dès le rendu initial |
| Le bouton « Ajouter au panier » semble ne rien faire, puis réagit | fil principal occupé par du JavaScript (apps, sélecteur de variantes lourd) | retirer des scripts tiers, alléger le script de variantes, différer le non critique |
| Le tap ouvre le mauvais lien | cibles trop petites ou trop rapprochées, ou décalage tardif | cibles ~44 à 48 px, espacement, correction du CLS |
| Le navigateur zoome à la sélection d'un champ | police du champ sous 16 px | passer les champs de formulaire à 16 px minimum |
| Page de collection très lente | catalogue entier affiché, vignettes surdimensionnées | pagination ou chargement par lots, vignettes à la bonne taille |
| Poids total correct mais navigation poussive | trop de domaines tiers, latence réseau cumulée | réduire le nombre d'apps et de domaines contactés |
| Score correct en laboratoire, ressenti lent en vrai | mesure faite en desktop non bridé | refaire la mesure au profil mobile bridé, protocole §10 |
| Tout est lent depuis une date précise | app installée récemment | consulter le registre `Apps.md`, désinstaller et nettoyer |

## 12. Anti-patterns

1. **Optimiser sans mesure de référence** : impossible de savoir si la correction a servi ou nui.
2. **Mesurer sur son propre ordinateur, en desktop, en fibre**, et en tirer une conclusion sur l'expérience mobile.
3. **Mettre l'image principale en chargement différé** : la correction la plus fréquemment appliquée à l'envers.
4. **Sacrifier une obligation légale pour un score** : retirer la bannière de consentement, cacher les frais de port, alléger une page légale. Interdit.
5. **Compenser la lenteur par un écran d'attente animé** : le visiteur attend toujours, et la page pèse davantage.
6. **Ajouter une app d'optimisation de vitesse** : ajouter un script pour corriger un problème de scripts.
7. **Placer un compteur ou une mention de rareté dans la barre d'achat collante** parce que « c'est l'endroit le plus vu » : interdit, quelle que soit la conversion annoncée.
8. **Valider la performance une seule fois** : chaque ajout d'app, d'image ou de section rouvre le budget.
9. **Réduire la taille de police ou l'espacement pour faire entrer plus de contenu sans défilement** : gain nul en vitesse, perte réelle en lisibilité et en précision de tap.

## 13. Definition of done

- [ ] Budget de poids du blueprint reporté et confronté à la mesure réelle, poste par poste (§4).
- [ ] Mesure de référence effectuée sur l'accueil **et** une page produit, profil mobile bridé, protocole §10 respecté, résultats datés et archivés dans le dossier de la niche.
- [ ] Blocs d'optimisation §5 déroulés dans l'ordre, avec remesure après chaque bloc.
- [ ] Toutes les images redimensionnées à l'usage, compressées, ratios conformes aux tokens, largeur et hauteur déclarées.
- [ ] Image principale en chargement immédiat et priorité haute ; tout le reste différé.
- [ ] Deux familles de polices au maximum, graisses limitées, texte lisible pendant le chargement.
- [ ] CLS : dimensions déclarées, place réservée pour la bannière de consentement et tout bloc injecté.
- [ ] Aucun script tiers non justifié — croisé avec le registre d'applications.
- [ ] Test au pouce §9 passé sur les six étapes, sur téléphone réel, bannière de consentement affichée puis refusée.
- [ ] Barre d'achat collante en place, contenu strictement véridique, hauteur réservée.
- [ ] Formulaires en une colonne, champs à 16 px minimum, remplissage automatique et clavier adaptés.
- [ ] Frais de port et délai (≤ 30 jours) visibles avant l'écran de paiement.
- [ ] Console propre : aucune ressource cassée, aucune requête vers un domaine d'app absente.
- [ ] Captures mobile et desktop archivées comme pièces du gate Perf ; écarts résiduels au budget documentés avec leur raison.
