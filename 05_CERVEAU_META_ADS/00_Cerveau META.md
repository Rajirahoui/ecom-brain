---
type: cerveau
title: Cerveau META ADS — créer la demande par interruption
cerveau: META
updated: 2026-09-26
tags: [meta-ads, paid-social, creative, interruption]
aliases:
  - META
  - Cerveau 05
---

# 📢 Cerveau META ADS

> **Mission** — créer la demande là où elle n'existe pas encore. Sur Meta et TikTok, personne ne cherche le produit : le fil défile, et c'est la créa qui arrête le pouce. Ce cerveau décide **quelle créa interrompt**, **quelle structure de compte la diffuse**, **quel budget la juge** et **quand on coupe ou on monte**.
> **Entrées** — BRIEF NICHE rempli (angle, vocabulaire exact, où traîne le client, offre, preuve) · store live avec GO du SHIP GATE · tracking vérifié · calcul de marge de la niche (CPA max acceptable).
> **Sorties** — structure de campagne nommée et lancée · lot de créas conformes · règles de décision chiffrées et datées · verdicts par créa et par audience qui repartent au feedback loop.

---

## 1. Position dans le pipeline

Ce cerveau s'active à l'**étape 9 (lancement)**, **après le GO du SHIP GATE** — jamais avant.

| Règle | Raison |
|---|---|
| Aucun euro de trafic payé sur un store non validé | Le paid amplifie ce qui existe. Un store qui ne convertit pas en organique ne convertira pas mieux avec du budget : on paie pour constater le même échec, plus cher. |
| Tracking vérifié par commande test AVANT le premier euro | Sans mesure, il n'y a pas de décision, seulement une opinion qui coûte de l'argent. |
| Marge et CPA max acceptable calculés AVANT le premier euro | Sans plafond, aucun seuil de coupe n'est défendable. Le calcul de marge appartient au cerveau NICHE ET SOURCING ; ce cerveau le consomme, il ne le refait pas. |
| Le GO final de mise en ligne des campagnes appartient à Raji | Même logique que le SHIP GATE : la dépense engage. |

Amont : le BRIEF NICHE fournit l'angle, le vocabulaire et les canaux. Aval : chaque verdict (créa gagnante, audience morte, angle qui ne prend pas) part en `raw/` puis au wiki — la niche N+1 démarre avec les enseignements de la N.

## 2. Interruption vs intention — l'opposition qui structure tout

Ce cerveau est l'**opposé volontaire** du cerveau INTENTION ET VEILLE (Google, SEO, recherche). Confondre les deux produit des ads qui ne marchent pas.

| | **INTENTION** (Google, SEO) | **INTERRUPTION** (Meta, TikTok) |
|---|---|---|
| État mental | l'internaute cherche, il a déjà formulé un besoin | l'internaute ne cherche rien, il se distrait |
| Qui parle en premier | lui (sa requête) | nous (la créa) |
| Ce qu'on doit gagner | la comparaison — être le meilleur choix | l'**attention** — exister avant d'être jugé |
| Unité de travail | le mot-clé et la page qui y répond | le **hook** et les 3 premières secondes |
| Awareness typique | solution-aware / product-aware | unaware / problem-aware |
| Rôle du prix | argument de comparaison, tôt | argument de conversion, tard |
| Ce qui tue la performance | mauvaise correspondance requête ↔ page | mauvais hook — le reste de la vidéo n'est jamais vu |

**Ce que ça implique pour le message :**

1. **Ne jamais ouvrir par le produit.** Personne n'attendait ce produit. On ouvre par la douleur, le résultat ou la rupture visuelle. Le produit arrive comme réponse, pas comme annonce.
2. **Le message doit créer le problème dans la tête avant de vendre la solution.** En intention, le problème est déjà posé par la requête ; ici, il faut le poser soi-même — avec les mots exacts du persona (champ `vocabulaire` du BRIEF).
3. **La créa est la variable dominante.** Le ciblage compte moins qu'on ne le croit ; la créa est le vrai ciblage — elle sélectionne son audience en parlant à ceux qu'elle concerne.
4. **Le volume de créas n'est pas du gaspillage, c'est le protocole.** En intention, on optimise une page. En interruption, on produit des angles et on laisse la diffusion trancher.
5. **La promesse doit rester tenable.** L'interruption pousse à la surenchère : c'est exactement là que les interdits HALAL et les politiques publicitaires mordent le plus fort. Un hook plus fort ne justifie jamais un mensonge.

## 3. Entrées / Sorties

**Entrées obligatoires — si l'une manque, stop, remonter au cerveau responsable :**

| Entrée | Provenance | Champs consommés |
|---|---|---|
| BRIEF NICHE rempli | `Niches/<niche>/BRIEF NICHE.md` | angle + angles secondaires · vocabulaire exact (verbatims) · douleurs classées · objections · où il traîne · offre (prix, garantie, urgence réelle) · preuve · direction artistique |
| Copy du store | `Niches/<niche>/Copy.md` | table de voix — les ads parlent avec la MÊME voix que le store, sinon le clic déçoit |
| Verdict SHIP GATE | dossier de la niche | GO daté (5/5) |
| Économie de la niche | travail de sourcing/marge | coût produit, frais, marge unitaire → CPA max acceptable, ROAS seuil |
| Tracking | Shopify + plateformes | Pixel/CAPI posés, événements e-commerce vérifiés, UTM conventionnés, commande test passée |
| Mémoire wiki | `wiki/` | hooks, angles, audiences et formats déjà testés sur d'autres niches |

**Sorties :**

| Sortie | Où | Quoi |
|---|---|---|
| Structure de compte | plateforme + `Niches/<niche>/Plan lancement.md` | campagnes/ensembles/pubs nommés selon la convention, budgets posés |
| Lot de créas | `Niches/<niche>/Creas/` | chaque créa avec son hook, son angle du BRIEF (`brief_applique:`) et son verdict de conformité |
| Règles de décision | plan de lancement | budget de test, durée minimale, seuils de coupe et de montée, dates de revue |
| Verdicts | plan + `raw/` → wiki | ce qui a marché, ce qui a échoué, **et pourquoi** |

## 4. Carte du cerveau

| Fichier | Type | Ce qu'il possède |
|---|---|---|
| [[05_CERVEAU_META_ADS/marketing]] | cerveau exécutant | plan de lancement 30 jours, choix des canaux, organique, email, promos, A/B, boucle J+7/J+30, analytics |
| [[05_CERVEAU_META_ADS/Plan lancement (template)]] | gabarit | le réceptacle du plan 30 jours à copier dans le dossier de la niche |
| [[05_CERVEAU_META_ADS/Strategies_Achat_Media/Structures_Campagnes_Meta]] | méthode | objectifs, CBO/ABO, audiences, protocole de test créa, attribution, Pixel + API de conversions, consentement RGPD, nomenclature, diagnostic, politiques Meta |
| [[05_CERVEAU_META_ADS/Strategies_Achat_Media/Regles_Scaling_et_Budgets]] | méthode | budget de test, durée minimale de jugement, seuils de coupe/montée, scaling vertical vs horizontal, fatigue créative, saisonnalité |
| [[05_CERVEAU_META_ADS/Retention_Email_et_SMS]] | méthode | monétiser la base que la publicité a payée : flows panier abandonné et post-achat, SMS, cadre RGPD. **Rattaché ici par adjacence — le vault n'a pas de cerveau rétention** |
| [[05_CERVEAU_META_ADS/Recette montage flows email Klaviyo]] | recette | le montage complet rejoué d'Olyvor : compte et clé API, domaine d'envoi, code de bienvenue, 3 flows, popup, les 9 mails, pièges de l'API, contrôle halal. **À lire dès qu'on remonte les mails d'un store** |
| [[05_CERVEAU_META_ADS/Creatives_et_Briefs/Funnel_Creatif_et_Natives]] | méthode | **quoi produire et en quelle proportion** : TOFU/MOFU/BOFU adossé à l'awareness du BRIEF, structure de native et sa ligne licite, statics, structure d'ad copy |
| [[05_CERVEAU_META_ADS/Creatives_et_Briefs/Hooks_et_Angles_Creatifs]] | méthode | typologie de hooks, dérivation depuis l'angle du BRIEF, structure de vidéo courte, formats, TikTok vs Reels, répertoire de tournage conforme |
| [[05_CERVEAU_META_ADS/Creatives_et_Briefs/Briefs_UGC_et_Editeurs]] | méthode + gabarit | brief créateur/monteur prêt à copier, sélection, recette de livraison, droits d'usage, alternatives sans UGC |

Dispatch, arbitrage entre cerveaux et fil de session appartiennent à [[00_CERVEAU_MERE/00_Orchestrateur]].

## 5. Ordre d'exécution

| # | Étape | Fichier de référence | Sortie |
|---|---|---|---|
| 1 | Vérifier le GO SHIP GATE + le tracking + le CPA max | ce fichier §1 | feu vert ou stop |
| 2 | Poser la structure de compte et la nomenclature | [[05_CERVEAU_META_ADS/Strategies_Achat_Media/Structures_Campagnes_Meta]] | campagnes/ensembles créés, non lancés |
| 3 | Dériver les hooks et angles depuis le BRIEF | [[05_CERVEAU_META_ADS/Creatives_et_Briefs/Hooks_et_Angles_Creatifs]] | liste de hooks × angles à produire |
| 4 | Produire les créas (interne, créateur ou monteur) | [[05_CERVEAU_META_ADS/Creatives_et_Briefs/Briefs_UGC_et_Editeurs]] | fichiers livrés + recette faite |
| 5 | Filtre de conformité créa (HALAL + politiques plateforme) | ce fichier §7 | créas retenues / rejetées, motif écrit |
| 6 | Fixer budget de test, durée minimale, seuils, dates de revue | [[05_CERVEAU_META_ADS/Strategies_Achat_Media/Regles_Scaling_et_Budgets]] | règles écrites AVANT le lancement |
| 7 | Lancer, ne pas toucher jusqu'à la date de revue | idem | campagnes actives |
| 8 | Revue : couper, itérer, monter | idem | décisions datées et motivées |
| 9 | Bilan et remontée au wiki | [[05_CERVEAU_META_ADS/marketing]] | verdicts ingérés |

## 6. Skills

| Skill (nom exact) | Quand | Ce qu'on en attend |
|---|---|---|
| `marketing-skills:paid-ads` | étapes 2, 6, 7 | structure de campagne, budgets, logique d'achat média |
| `marketing-skills:ad-creative` | étapes 3-4 | déclinaisons créatives d'un angle, variantes de hooks |
| `marketing-skills:social-content` | étape 3, en parallèle | contenus organiques natifs qui valident les angles à coût zéro avant de payer |
| `marketing-skills:ab-test-setup` | étapes 6-8 | protocole de test propre : une variable, une durée, un seuil décidés d'avance |
| `marketing-skills:analytics-tracking` | étape 1, bloquant | Pixel, API de conversions, événements, UTM, commande test |
| `marketing-skills:launch-strategy` | amont, avec le plan 30 jours | séquencement lancement, ordre des canaux |

Génération d'images produit (fonds, déclinaisons de formats) : `mcp nanobanana` — soumis aux mêmes règles d'image que tout le reste.

## 7. Filtre de conformité — aucune créa ne sort sans

Deux filtres se cumulent : la conformité religieuse (veto absolu, référence : la fiche Conformité HALAL du cerveau mère) et les politiques des plateformes. Une créa qui passe l'une et échoue l'autre ne part pas.

| Interdit | Ce que ça couvre | Alternative licite |
|---|---|---|
| Visage d'homme visible | acteur face caméra, plan poitrine, regard caméra | mains seules, plan objet, surplomb, voix off, silhouette de dos hors visage |
| Toute présence féminine à l'image | figurante, mannequin, main féminine, silhouette, photo d'ambiance | même répertoire que ci-dessus, produit seul |
| Faux témoignage, faux avis | « une cliente raconte… » écrit par nous, avis générés | démonstration filmée du produit réel, garantie, transparence sur l'absence d'avis à J0 |
| Faux avant/après | mise en scène trompeuse, retouche, résultat non obtenu avec le produit | avant/après **réel** et **sur un objet ou une surface uniquement, jamais sur une personne** : filmé en continuité, même cadrage, même lumière, sans coupe suspecte |
| Chiffre inventé | « 10 000 clients », « 98 % de satisfaction » sortis de nulle part | dire ce qu'on sait vraiment, ou ne rien dire |
| Fausse urgence / fausse rareté | compte à rebours qui se réinitialise, « plus que 3 en stock » non vérifié | date de fin de promo réelle, programmée et tenue |
| Prix barré fictif | prix de référence jamais pratiqué | prix barré uniquement s'il a réellement existé, sur la durée légale |
| Délai flou ou > 30 jours | « expédition rapide » sans chiffre, délais réels dépassés | délai réel annoncé, ≤ 30 jours, tenu ; sur-commande dite explicitement |
| Allégation santé/finance non prouvée | « soigne », « guérit », « fait perdre X kg », « gagnez de l'argent » | bénéfice fonctionnel vérifiable et descriptible |

Cadre FR/EU applicable aux ads : prix TTC affichés, droit de rétractation de 14 jours mentionné sur le store, mentions légales et politique de confidentialité accessibles, bannière de consentement conforme au RGPD avant tout dépôt de traceur, transparence publicitaire au titre du DSA (une publicité doit être identifiable comme telle), et respect des politiques Meta/Google sur les allégations santé, les catégories spéciales et les attributs personnels.

## 8. Anti-patterns (chacun = stop)

1. **Envoyer du paid sur un store sans GO** — on paie pour découvrir un problème que le SHIP GATE aurait trouvé gratuitement.
2. **Traiter Meta comme Google** — écrire une ad qui répond à une requête que personne n'a formulée. Sans hook, il n'y a pas de message, seulement une dépense.
3. **Juger une créa au bout de quelques heures** — l'erreur la plus fréquente et la plus coûteuse. Les seuils et la durée se fixent avant, pas pendant.
4. **Lancer sans plafond de CPA** — sans le calcul de marge, « ça marche » n'a pas de définition.
5. **Copier la créa d'un concurrent** — on copie sa promesse sans connaître sa marge, son fournisseur ni sa véracité. On s'inspire de la structure, jamais de la claim.
6. **Muscler le hook en mentant** — une créa qui ment est retirée quelle que soit sa performance. Il n'existe aucun arbitrage possible sur ce point.
7. **Changer trois choses à la fois** puis conclure — plus aucun apprentissage n'est attribuable.
8. **Décider sur le tableau de bord de la plateforme seul** — l'attribution des régies se flatte. La vente Shopify tranche.

## 9. Definition of done

- [ ] GO SHIP GATE daté, tracking vérifié par commande test, CPA max acceptable écrit — les trois avant le premier euro.
- [ ] Structure de compte créée et nommée selon la convention de [[05_CERVEAU_META_ADS/Strategies_Achat_Media/Structures_Campagnes_Meta]].
- [ ] Chaque créa porte son `brief_applique:` (angle + douleur/objection du BRIEF) et son type de hook.
- [ ] Chaque créa a passé le filtre §7, verdict écrit (retenue / rejetée + motif).
- [ ] Budget de test, durée minimale, seuils de coupe et de montée, dates de revue : écrits AVANT le lancement, pas ajustés en cours de route sans décision datée.
- [ ] Revues tenues aux dates prévues, décisions motivées et consignées.
- [ ] Verdicts (gagnants ET perdants, avec le pourquoi) versés en `raw/` pour ingestion wiki.

## Passage de relais

Le pipeline est un **cycle** : la boucle de feedback referme le wiki sur la niche suivante. Ce cerveau n'est ni le premier ni le dernier.

| | Cerveau | Ce qui transite |
|---|---|---|
| **← recoit de** | [[01_CERVEAU_INTENTION_ET_VEILLE/00_Cerveau INTENTION|Cerveau INTENTION]] | store live valide SEO, mesure installee et verifiee par commande test |
| **→ transmet a** | [[wiki/index|Wiki]] | donnees reelles de lancement : analytics, offres qui convertissent, creas qui accrochent (etape 10) |

Un relais ne se court-circuite pas : si l'entree manque, la demande remonte au cerveau amont via [[00_CERVEAU_MERE/00_Orchestrateur]], elle ne se comble pas au jugé.
