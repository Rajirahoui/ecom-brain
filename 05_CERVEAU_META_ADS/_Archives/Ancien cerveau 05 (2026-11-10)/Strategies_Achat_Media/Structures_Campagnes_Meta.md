---
type: methode
title: Structures de campagnes Meta — compte, audiences, tests, signal
cerveau: META
updated: 2026-08-08
tags: [meta-ads, structure-campagne, pixel-capi, attribution]
---

# 🏗️ Structures de campagnes Meta

> **Mission** — poser une architecture de compte qui rend les résultats **lisibles**. Une structure mal faite ne produit pas de mauvais résultats : elle produit des résultats qu'on ne peut pas interpréter, ce qui est pire, parce qu'on décide quand même.
> **Entrées** — BRIEF NICHE (angle, vocabulaire, où traîne le client, offre) · store live avec GO du SHIP GATE · CPA max acceptable · lot de créas conformes.
> **Sorties** — campagnes/ensembles/publicités créés et nommés · Pixel + API de conversions vérifiés · protocole de test créa écrit · fenêtre d'attribution choisie et assumée pour toute la niche.
> **Rattachement** — [[05_CERVEAU_META_ADS/00_Cerveau META]], étape 2 de l'ordre d'exécution.

> [!warning] Tous les repères chiffrés de cette page
> Les seuils, volumes et limites cités sont des **repères à vérifier dans l'interface et la documentation Meta en vigueur**, pas des faits établis. Meta renomme régulièrement ses objectifs, ses options d'audience et ses libellés d'attribution : vérifier les intitulés exacts au moment de la mise en place, et recalibrer tous les chiffres sur les données du compte.

---

## 1. Les trois niveaux — ce qui se décide où

| Niveau | Ce qu'on y décide | Ce qu'on n'y décide PAS |
|---|---|---|
| **Campagne** | objectif, mode de budget (campagne ou ensemble), catégorie spéciale éventuelle | le ciblage, la créa |
| **Ensemble de publicités** | audience, placements, événement d'optimisation, fenêtre d'attribution, budget si ABO, calendrier | l'objectif |
| **Publicité** | créa (vidéo/image), texte principal, titre, description, appel à l'action, URL + UTM | le budget |

Conséquence directe sur les tests : **une variable se teste au niveau où elle se décide**. Tester deux audiences se fait avec deux ensembles ; tester deux créas se fait avec deux publicités dans le même ensemble. Mélanger les deux rend le résultat inattribuable.

## 2. Objectifs de campagne

| Objectif | Quand l'utiliser en e-commerce | Événement d'optimisation | Piège |
|---|---|---|---|
| **Ventes** | défaut absolu pour un store Shopify | `Purchase` (achat) | demande du signal : sans volume d'achats, l'algorithme apprend mal |
| **Ventes**, optimisé plus haut dans l'entonnoir | store neuf, très peu d'achats, le temps d'accumuler du signal | `AddToCart` ou `InitiateCheckout` | optimise pour des gens qui ajoutent au panier sans acheter — **transitoire uniquement**, on rebascule sur l'achat dès que le volume le permet |
| **Trafic** | quasi jamais pour vendre | clic sortant / vue de page de destination | génère des clics bon marché et non acheteurs ; flatte le tableau de bord, ne remplit pas la caisse |
| **Interactions** | validation d'angle très en amont, budget symbolique | interaction, vue de vidéo | ne juge pas la vente ; utile seulement comme signal créatif |
| **Prospects** | collecte d'emails via formulaire natif si un aimant existe | prospect | la liste vaut ce que vaut la séquence email derrière |
| **Notoriété** | non pertinent à notre échelle | couverture | brûle du budget sans boucle de mesure |

Règle : **on optimise pour l'action qu'on veut vraiment**, pas pour celle qui donne les plus jolis chiffres. Un CPC bas sur un objectif Trafic n'a jamais payé une facture fournisseur.

## 3. Budget de campagne (CBO) vs budget par ensemble (ABO)

| | **Budget au niveau campagne** (CBO / budget Advantage+) | **Budget au niveau ensemble** (ABO) |
|---|---|---|
| Qui répartit | l'algorithme, entre les ensembles | nous, ensemble par ensemble |
| Force | efficace quand les ensembles se valent et qu'on veut du rendement | garantit qu'une hypothèse reçoit vraiment du budget |
| Faiblesse | écrase les ensembles faibles avant qu'ils aient du volume → **ruine les tests** | demande de l'arbitrage manuel, plus lent |
| Quand l'utiliser | phase de rendement, une fois les gagnants connus ; scaling | **phase de test** : test d'audiences, test d'angles, tout ce qu'on veut comparer |
| Erreur classique | tester 4 audiences en CBO puis conclure que 3 sont mauvaises alors qu'elles n'ont jamais été diffusées | laisser tourner un ensemble mort par attachement |

Ligne de conduite : **ABO pour apprendre, CBO pour encaisser.** Un test lancé en CBO n'est pas un test, c'est une allocation.

## 4. Audiences

| Type | Ce que c'est | Quand | Limites à connaître |
|---|---|---|---|
| **Large / automatique** (Advantage+ audience) | peu ou pas de contrainte, l'algorithme cherche | défaut sur un marché grand public FR, et dès que la créa est le vrai ciblage | demande du signal de conversion pour converger ; illisible si la créa est floue |
| **Intérêts** | centres d'intérêt déclarés/inférés | niche identifiable où le persona a un marqueur net (pratique, matériel, communauté) | intérêts déclaratifs ≠ intention d'achat ; empiler 20 intérêts revient à faire du large en moins bien |
| **Similaires** (lookalike) | modélisées à partir d'une source (acheteurs, visiteurs, liste email) | **seulement quand la source est réelle et suffisante** | une source pauvre produit une similaire pauvre : à J0, sans clients, ce levier n'existe pas |
| **Personnalisées** (retargeting) | visiteurs, interactions, listes clients | §8 | volume plafonné par le trafic déjà généré ; inutile avant d'avoir du trafic |

Décision structurante pour un store neuf : **la créa cible mieux que la case à cocher.** Un hook qui parle de la douleur exacte du persona écarte de lui-même ceux qu'elle ne concerne pas. On commence donc large, avec des créas nettement différenciées par angle, et on laisse la diffusion révéler la demande.

Contexte FR/EU : le consentement conditionne une partie du signal (§7), et les audiences fondées sur des données comportementales sont plus étroites qu'ailleurs. Les similaires y sont moins fiables qu'on ne l'imagine — vérifier les options disponibles pour l'UE dans l'interface au moment de la mise en place.

## 5. Protocole de test créa — une variable à la fois

**La règle** : entre deux cellules comparées, **exactement une** différence.

| Ce qu'on teste | Structure | Ce qui doit rester identique |
|---|---|---|
| Hook (3 premières secondes) | 1 ensemble, N publicités ne différant que par les premières secondes | audience, placements, texte, offre, montage après le hook |
| Angle (promesse) | 1 ensemble, N publicités = N angles du BRIEF | audience, format, offre |
| Format (vidéo vs image, vertical vs carré) | 1 ensemble, N publicités | audience, angle, texte |
| Audience | N ensembles en ABO, **mêmes** publicités dans chacun | créas strictement identiques |
| Offre / prix | N campagnes ou N ensembles selon la page de destination | créa et audience |

Séquence recommandée, du plus impactant au moins impactant : **angle → hook → format → texte → audience**. Tester l'audience en premier sur des créas médiocres revient à comparer deux façons de montrer un message qui ne marche pas.

Protocole écrit avant le lancement, et pas modifié en cours : variable testée · nombre de cellules · budget par cellule · durée minimale · métrique de décision · seuil. Détail des seuils et durées : [[05_CERVEAU_META_ADS/_Archives/Ancien cerveau 05 (2026-11-10)/Strategies_Achat_Media/Regles_Scaling_et_Budgets]].

## 6. Fenêtres d'attribution — ce qu'elles changent à la lecture

La fenêtre d'attribution ne change pas les ventes : elle change **le nombre de ventes que la plateforme s'attribue**. Confondre les deux fait prendre des décisions inverses de la réalité.

| Fenêtre | Ce qu'elle compte | Effet sur les chiffres affichés | Usage |
|---|---|---|---|
| 1 jour après clic | achat dans les 24 h suivant un clic | le plus conservateur, le plus proche d'un lien direct | lecture prudente, panier à décision rapide |
| 7 jours après clic | achat dans les 7 jours suivant un clic | plus généreux ; capte les paniers à délai de réflexion | usage courant en e-commerce |
| + 1 jour après affichage (vue) | ajoute les achats survenus après une simple impression | gonfle nettement le ROAS affiché ; s'attribue des ventes qui seraient survenues sans la pub | à manier avec méfiance, surtout en retargeting |

Règles de lecture :

1. **Choisir une fenêtre, la garder pour toute la niche.** Comparer deux campagnes lues sur deux fenêtres différentes n'a aucun sens.
2. **La source de vérité reste Shopify.** Le chiffre d'affaires réel et le nombre de commandes se lisent côté boutique ; la plateforme sert à optimiser la diffusion, pas à valider la rentabilité.
3. **Surveiller l'écart** entre ventes attribuées par la plateforme et commandes Shopify sur la période. Un écart qui se creuse au fil du scaling signale une sur-attribution, pas une réussite.
4. **Un délai de conversion existe** : les ventes d'aujourd'hui continuent de se rattacher aux jours précédents pendant la durée de la fenêtre. Juger le jour même sous-estime toujours la performance — raison de plus pour ne pas couper trop tôt.

## 7. Signal — Pixel, API de conversions, consentement, domaine

Ordre d'installation. Chaque étape est bloquante pour la suivante.

| # | Étape | Contenu | Vérification |
|---|---|---|---|
| 1 | **Vérification du domaine** | domaine du store vérifié dans le gestionnaire d'entreprise (enregistrement DNS, balise ou fichier) | statut « vérifié » affiché ; sans cela, la configuration des événements et certaines options restent indisponibles |
| 2 | **Pixel** | posé via l'intégration Shopify officielle plutôt qu'un script collé à la main | outil de test d'événements : événements reçus, sans doublon |
| 3 | **API de conversions** (côté serveur) | envoi serveur en complément du navigateur — récupère une partie du signal perdu (bloqueurs, restrictions navigateur) | qualité de correspondance visible dans le gestionnaire d'événements |
| 4 | **Déduplication** | même identifiant d'événement envoyé côté navigateur et côté serveur | aucun événement compté deux fois dans le rapport de diagnostic |
| 5 | **Événements e-commerce** | `ViewContent`, `AddToCart`, `InitiateCheckout`, `Purchase` — avec valeur et devise (EUR) | commande test réelle : les 4 événements apparaissent, `Purchase` avec le bon montant TTC |
| 6 | **Priorisation des événements** | classement des événements pour la mesure agrégée ; le nombre d'événements priorisables par domaine est plafonné (repère à vérifier dans l'interface) | `Purchase` en priorité 1, toujours |
| 7 | **Consentement RGPD** | bandeau conforme : dépôt des traceurs **après** consentement, refus aussi simple que l'acceptation, choix conservé | test en navigation privée : aucun traceur publicitaire avant clic sur « accepter » |
| 8 | **UTM** | convention unique sur tous les liens sortants | les sessions arrivent étiquetées dans l'analytique Shopify |

**Perte de signal, dit clairement** : une part des visiteurs refuse les traceurs. Ces ventes existent mais ne remontent pas à la plateforme. Conséquence : le ROAS affiché sous-estime structurellement la réalité, tandis que l'attribution « après affichage » la surestime. Les deux biais ne s'annulent pas proprement. D'où la règle unique : **on pilote la rentabilité sur les commandes Shopify, on optimise la diffusion sur les événements plateforme.** Le consentement ne se contourne pas — un bandeau qui dépose avant choix est une infraction, pas une astuce.

## 8. Retargeting — segments et fréquence

Condition d'existence : avoir du trafic. Sans trafic entrant, il n'y a rien à recibler ; le budget de départ va à l'acquisition.

| Segment | Fenêtre indicative | Message | Piège |
|---|---|---|---|
| Vue produit sans ajout panier | courte (quelques jours) | rappel du bénéfice principal + levée de l'objection n°1 du BRIEF | audience la plus large des trois, la moins chaude : ne pas y mettre l'offre la plus agressive |
| Ajout panier sans commande | très courte | réassurance : garantie, délai réel, frais de port, retours 14 jours | **jamais** de fausse rareté ni de compte à rebours factice pour « forcer » |
| Checkout entamé sans achat | très courte | friction : moyen de paiement, frais, délai — répondre au blocage réel | ne pas insister au-delà de quelques jours |
| Acheteurs | selon cycle de réachat | produit complémentaire, réachat | à **exclure** systématiquement des campagnes d'acquisition |

Fréquence : surveiller le nombre moyen d'expositions par personne sur la période. Un retargeting sur une audience minuscule sature vite — la même personne voit la même vidéo un nombre de fois qui devient hostile. Signes de saturation : fréquence qui grimpe, CTR qui baisse, coût par résultat qui monte, commentaires agacés. Réponses : élargir la fenêtre, plafonner le budget, alterner la créa, ou couper.

**Exclusions obligatoires** : acheteurs récents hors des campagnes d'acquisition ; segments de retargeting exclus les uns des autres pour éviter qu'ils s'enchérissent entre eux.

## 9. Nomenclature — obligatoire

Sans convention, un compte devient illisible en trois semaines et les bilans deviennent impossibles.

```
Campagne :   <NICHE>_<OBJECTIF>_<PHASE>_<AAAAMMJJ>
             gants-moto_VENTES_TEST_20260815

Ensemble :   <AUDIENCE>_<TYPE>_<PLACEMENT>_<VARIABLE-TESTEE>
             large_auto_advplacements_angle
             int-moto_interets_advplacements_angle

Publicité :  <ANGLE>_<HOOK>_<FORMAT>_<VERSION>
             douleur-froid_probleme_video9x16_v1
```

| Champ | Valeurs | Règle |
|---|---|---|
| `PHASE` | `TEST`, `RENDEMENT`, `SCALE`, `RETARGET` | une campagne ne change pas de phase : on en crée une nouvelle |
| `VARIABLE-TESTEE` | `angle`, `hook`, `format`, `audience`, `offre` | une seule valeur — si deux sont nécessaires, la structure est fausse |
| `ANGLE` | identifiant de l'angle du BRIEF | permet de remonter du résultat au champ du BRIEF |
| `HOOK` | type de hook (cf. [[05_CERVEAU_META_ADS/_Archives/Ancien cerveau 05 (2026-11-10)/Creatives_et_Briefs/Hooks_et_Angles_Creatifs]]) | rend les bilans exploitables : quel **type** de hook gagne dans cette niche |
| `VERSION` | `v1`, `v2`… | une version = un fichier livré, jamais réutilisée pour un autre montage |

Chaque publicité est également consignée dans le dossier de la niche avec son `brief_applique:`.

## 10. Diagnostic — symptôme → cause probable → action

| Symptôme | Cause probable | Action |
|---|---|---|
| Diffusion nulle ou quasi nulle | budget trop faible pour l'événement optimisé · audience trop étroite · publicité en cours d'examen · enchère non compétitive | vérifier le statut d'examen, élargir l'audience, remonter le budget au niveau du CPA cible, attendre la fin de l'apprentissage |
| CPM très élevé | audience trop étroite · forte concurrence saisonnière · créa mal notée par le système · trop de retargeting sur peu de monde | élargir, changer de période, renouveler la créa, plafonner la fréquence |
| Beaucoup d'impressions, CTR très bas | **hook faible** — le problème est dans les 3 premières secondes, pas dans le ciblage | reprendre [[05_CERVEAU_META_ADS/_Archives/Ancien cerveau 05 (2026-11-10)/Creatives_et_Briefs/Hooks_et_Angles_Creatifs]], tester 3 hooks sur le même corps de vidéo |
| Bon CTR, peu d'ajouts panier | promesse de la créa ≠ page de destination · prix découvert trop tard · page produit lente ou peu convaincante | aligner créa et page, vérifier le rendu mobile, repasser la page au filtre de conversion |
| Ajouts panier mais pas d'achat | frais de port découverts au checkout · moyens de paiement insuffisants · manque de réassurance · délai jugé trop long | annoncer les frais avant le checkout, ajouter le paiement express, expliciter délai et garantie |
| Ventes plateforme ≫ commandes Shopify | attribution après affichage · doublon d'événements · fenêtre trop généreuse | passer en lecture après clic, vérifier la déduplication, piloter sur Shopify |
| Ventes Shopify ≫ ventes plateforme | perte de signal (refus de consentement, blocage navigateur) | déployer/vérifier l'API de conversions, accepter l'écart et piloter sur Shopify |
| Performance qui se dégrade après quelques jours de stabilité | fatigue créative · saturation de l'audience | renouveler la créa, vérifier la fréquence — cf. [[05_CERVEAU_META_ADS/_Archives/Ancien cerveau 05 (2026-11-10)/Strategies_Achat_Media/Regles_Scaling_et_Budgets]] |
| Effondrement juste après une hausse de budget | retour en phase d'apprentissage | revenir au budget précédent, monter par paliers plus petits et plus espacés |
| Publicité rejetée | politique sur les allégations, les attributs personnels, l'avant/après, ou catégorie spéciale non déclarée | lire le motif exact, corriger la claim — **ne jamais** re-soumettre à l'identique en espérant un examen plus clément |
| Compte ou page restreints | multiplication des rejets · pratique interdite (fausse urgence, allégation santé) | **d'abord** chercher la cause de fond et la corriger, puis demander un réexamen. Si la restriction est un faux positif et que le recours échoue, la suite relève de l'arbitrage de risque, pas de l'interdit — `00_CERVEAU_MERE/01_Constantes_Operateur` § 2 bis, axe 3. Dans tous les cas : documenter |

## 11. Conformité — politiques plateforme et cadre FR/EU

| Sujet | Ce qui est interdit ou encadré | Ce qu'on fait |
|---|---|---|
| **Allégations santé** | promettre guérison, soulagement médical, perte de poids chiffrée, effet thérapeutique non prouvé | décrire une fonction vérifiable (« maintient la chaleur », « soutient le poignet ») sans promesse médicale |
| **Avant/après** | représentations idéalisées, résultats improbables, gros plans sur une partie du corps | avant/après **réel** du produit lui-même (état d'une surface, d'un objet) ; jamais sur un corps |
| **Attributs personnels** | sous-entendre qu'on connaît un attribut de la personne (« vous, qui souffrez de… », « à votre âge ») | parler de la situation à la troisième personne ou de façon générale |
| **Catégories spéciales** | crédit, emploi, logement, sujets sociaux/politiques : déclaration obligatoire et ciblage restreint | hors de notre périmètre e-commerce ; si un produit s'en approche, déclarer, ne pas ruser |
| **Contrefaçon, marques** | logos, noms et visuels de marques tierces | produit propre, visuels propres |
| **Transparence publicitaire (DSA)** | une publicité doit être identifiable comme telle ; informations sur l'annonceur accessibles | compte publicitaire correctement renseigné, aucun contenu déguisé en contenu éditorial neutre |
| **RGPD** | dépôt de traceurs sans consentement, refus rendu difficile | bandeau conforme, refus en un clic, choix conservé, politique de confidentialité à jour |
| **Prix** | prix hors taxes affiché au consommateur, prix barré fictif | prix TTC, prix barré uniquement s'il a réellement été pratiqué |
| **Délais et rétractation** | délai annoncé non tenu, absence d'information sur les retours | délai réel annoncé et tenu, rétractation 14 jours rappelée sur le store |
| **Vérité des créas** | faux témoignage · fausse urgence · chiffre inventé | répertoire de solutions dans [[05_CERVEAU_META_ADS/_Archives/Ancien cerveau 05 (2026-11-10)/Creatives_et_Briefs/Hooks_et_Angles_Creatifs]] ; aucun arbitrage |

## 12. Anti-patterns

1. **Tester en CBO.** L'algorithme concentre le budget sur une cellule et les autres hypothèses meurent sans avoir été mesurées. Un test se fait en ABO.
2. **Empiler les variables.** Nouvel angle + nouvelle audience + nouveau format dans la même comparaison : le résultat n'apprend rien.
3. **Multiplier les ensembles minuscules.** Dix ensembles à budget symbolique n'atteignent jamais le volume nécessaire pour sortir de l'apprentissage. Moins d'ensembles, mieux dotés.
4. **Modifier un ensemble en cours de test** (budget, audience, créa) puis lire le résultat comme s'il n'avait pas changé.
5. **Optimiser sur un événement haut de tunnel « parce que ça coûte moins cher »** au-delà de la phase transitoire. Le clic bon marché n'est pas l'objectif.
6. **Lire la performance sur la fenêtre la plus flatteuse** et l'appeler rentabilité.
7. **Poser le Pixel sans commande test.** Un événement qui remonte mal fausse l'optimisation ET la lecture, pendant des semaines.
8. **Contourner le consentement** ou re-soumettre une publicité rejetée sans corriger la claim. Les deux mettent le compte en danger et, dans le premier cas, sont illicites.
9. **Retargeter agressivement une audience minuscule.** On paie cher pour agacer les mêmes personnes.
10. **Nommer les campagnes à la main, au fil de l'eau.** Trois semaines plus tard, plus aucun bilan n'est possible.

## 13. Definition of done

- [ ] Domaine vérifié, Pixel posé, API de conversions active, déduplication contrôlée.
- [ ] Les 4 événements e-commerce remontent avec valeur et devise, confirmés par une **commande test réelle**.
- [ ] Bandeau de consentement testé en navigation privée : aucun traceur publicitaire avant acceptation, refus en un clic.
- [ ] UTM conventionnés, sessions étiquetées visibles côté Shopify.
- [ ] Objectif de campagne = Ventes, événement d'optimisation choisi et justifié par écrit.
- [ ] Phase de test structurée en ABO ; une seule variable par comparaison, protocole écrit avant lancement.
- [ ] Fenêtre d'attribution choisie, écrite, identique pour toute la niche.
- [ ] Nomenclature §9 appliquée à 100 % des campagnes, ensembles et publicités.
- [ ] Exclusions posées : acheteurs hors acquisition, segments de retargeting mutuellement exclusifs.
- [ ] Chaque publicité a passé le filtre de conformité §11 avec verdict écrit, et porte son `brief_applique:`.
