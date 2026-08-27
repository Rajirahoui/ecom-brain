---
type: methode
title: Pilotage — enchères, fenêtre d'observation, coupe et isolement d'un gagnant
cerveau: INTENTION
updated: 2026-08-27
tags: [google-ads, cpc, encheres, roas, regle-de-coupe, scaling]
---

# 🎚️ Pilotage des enchères, coupe et isolement

> [!abstract] Mission
> La structure du compte se décide avant le lancement ; **le pilotage commence à la première dépense.** Ce fichier tient ce que la structure ne dit pas : quel mode d'enchère, à quel niveau, combien de temps on regarde sans toucher, à quoi on compare un rendement, quand on coupe — et ce qu'on fait d'un produit qui gagne, avant de lui donner plus d'argent.
>
> **Entrées** — le compte structuré et les règles de décision écrites avant lancement de [[01_CERVEAU_INTENTION_ET_VEILLE/Google_Ads_Search_PMax/Structures_Campagnes_Google|Structures de campagnes Google]] § 5 · la fiche de marge du produit (contribution unitaire et ROAS de point mort, calculés dans `04_CERVEAU_NICHE_ET_SOURCING/Sourcing_et_Fournisseurs/Fiches_Calcul_Marges.md` § 4) · le flux approuvé.
> **Sortie** — `Niches/<niche>/Google Ads — Journal de pilotage.md` : une ligne datée par décision, avec le chiffre qui l'a déclenchée et l'issue retenue parmi les trois du § 4.
> **Cerveau de rattachement** — [[01_CERVEAU_INTENTION_ET_VEILLE/00_Cerveau INTENTION|Cerveau INTENTION & VEILLE]].

> [!danger] Ce fichier ne s'ouvre jamais avant le lancement
> Il suppose le SHIP GATE passé, la mesure vérifiée par une commande test, le flux approuvé et les règles de décision déjà écrites. Le lire pendant la construction du compte, c'est régler des enchères sur des campagnes qui n'ont encore rien acheté.

---

## 1. Le coût par clic : ce qu'on fixe, ce qu'on constate

Le prix d'un clic n'est pas un tarif affiché par le moteur : c'est le résultat d'une enchère entre annonceurs sur la même requête. Deux nombres portent le même nom et ne se pilotent pas pareil.

| Nombre | Nature | Ce qu'on en fait |
|---|---|---|
| **Enchère** (le plafond qu'on pose) | une décision, révisable à tout moment | c'est le seul levier direct : on la monte, on la baisse, on la règle par référence |
| **Coût par clic constaté** (le moyen payé) | une observation, produite par la concurrence | c'est un indicateur, jamais une consigne — il se relève, il ne se fixe pas |

Trois exigences de contrôle :

1. **Estimer avant de dépenser.** L'ordre de grandeur du clic sur les requêtes transactionnelles se relève dans l'outil de planification du moteur, gratuit et accessible avec le compte que ce cerveau ouvre de toute façon, **avant** la première diffusion. Une enchère de départ posée sans cette estimation est un chiffre au doigt mouillé.
2. **Régler par référence, pas par compte.** Dès que le catalogue mélange des prix et des niveaux de concurrence différents, une enchère unique surpaie une moitié du catalogue et sous-paie l'autre. Le réglage descend à la référence — c'est la seule façon de rendre effective la segmentation par marge de [[01_CERVEAU_INTENTION_ET_VEILLE/Google_Ads_Search_PMax/Structures_Campagnes_Google|Structures de campagnes Google]] § 2.
3. **L'ajustement va dans les deux sens.** On baisse sur ce qui dépense sans convertir ; on **monte** sur ce qui ne dépense pas parce que l'enchère est trop basse pour entrer dans l'enchère. Une référence à zéro impression n'est pas une référence morte, c'est souvent une enchère invisible. **Précisions du 2026-08-27** : l'estimation du point 1 se relève sur **Keyword Planner** — moyenne du mot-clé le moins cher et du plus cher — jamais sur un outil tiers ; et un **CPC max posé sous l'enchère du marché empêche la diffusion** — cause n°1 d'une campagne sans impressions, remède **+10 à 15 centimes** et on réobserve.

> [!note] Bornes de réglage — repères d'ordre de grandeur, non arbitrés
> Deux bornes circulent dans le corpus comme fautives : une enchère trop basse ne dépense rien et ne produit aucune donnée ; une enchère élevée sur un catalogue à panier ordinaire ne se rentabilise jamais. Elles ne sont **pas** transposables telles quelles : elles dépendent du panier et de la contribution, et le plafond de CPC d'entrée de niche est arbitré ailleurs (`04_CERVEAU_NICHE_ET_SOURCING/Validation_Niche_Google_SEO/Criteres_Volumes_et_Intention.md` § 3, critère G7). Ce fichier ne le rejoue pas : ici le CPC est un levier quotidien, là-bas c'est un filtre d'entrée. Toute borne en euros écrite dans un dossier de niche porte la mention de sa provenance et la date de son relevé.
> Et le CPC constaté du tableau ci-dessus se traduit en coût par vente, ce que ni ce fichier ni le plafond G7 ne donnent : **le CAC prévu pour un CPC constaté se calcule à l'étage 3c du cerveau NICHE**, `04_CERVEAU_NICHE_ET_SOURCING/Sourcing_et_Fournisseurs/Epreuve_Economique_Amont` § 2. Utile ici pour une raison précise : quand une référence dépense sans convertir, le nombre qui dit s'il faut baisser l'enchère ou couper la référence est un coût par vente, pas un coût par clic.

## 2. Mode d'enchère — manuel d'abord, et pour une raison qui n'est pas la prudence

| Mode | Ce qu'il permet | Quand |
|---|---|---|
| **Manuel** (on pose l'enchère) | l'enchère est **attachée à chaque référence** : la segmentation par marge produit un effet réel | au lancement, et tant que l'historique de conversions est mince |
| **Maximisation de clics** | l'enchère est **globale** : le moteur répartit comme il veut | jamais sur un compte segmenté par marge — la segmentation devient décorative |
| **Rendement cible** (automatique) | l'algorithme optimise sur un objectif de rendement | seulement après accumulation d'un historique de conversions réel |

> [!check] Décision du 2026-08-15 — l'enchère reste manuelle tant que la segmentation par marge doit produire un effet
> Le compte se lance en enchère **manuelle**, et le motif écrit dans le dossier de niche n'est pas « pour garder le contrôle » : c'est la **granularité**. Une arborescence segmentée par marge — le principe structurant du compte — n'a aucun effet si le mode d'enchère répartit le budget globalement, puisque la distinction que l'arborescence dessine n'est alors appliquée par personne. Un compte peut ainsi être structuré correctement et neutralisé par un réglage que ce cerveau n'avait jamais mentionné. Le passage à un mode automatique n'est pas interdit, il est **conditionné** : historique de conversions réel et suffisant pour que l'algorithme apprenne sur autre chose que du bruit, et bascule traitée comme une modification structurelle — donc relance d'apprentissage, donc rien d'autre ne bouge en même temps. Une affirmation de source non reprise, parce qu'elle n'est ni vérifiable ni formulée clairement : que le mode manuel « s'optimiserait tout seul pour la conversion ». Seul l'argument de granularité est opposable. Sources et divergences : `wiki/concepts/Stratégie d'enchère`, `wiki/concepts/CPC`.

## 3. La fenêtre d'observation — ce qu'on accepte de perdre, et pendant combien de temps

> [!check] Décision du 2026-08-15 — la fenêtre d'observation porte une date de fin et une perte budgétée, toutes deux écrites avant de diffuser
> Le cerveau disait de ne rien retoucher pendant la stabilisation sans dire jusqu'à quand, ni au nom de quoi. La fenêtre devient un objet daté et chiffré, posé au journal **avant** la première diffusion, et le contrôle porte sur quatre points. **Un — une date de fin.** Elle s'écrit au lancement, et l'ordre de grandeur retenu est de deux à trois semaines. **Valeur de passage** : le corpus la donne comme repère d'un opérateur qui vend une formation, sans mesure publiée, et personne ne l'a arbitrée ici. Chaque dossier de niche écrit la sienne avec cette mention. **Deux — ce qu'on achète pendant la fenêtre, ce sont des lignes de données, pas des ventes.** Un rendement sous le point mort pendant cette période ne déclenche rien : il était prévu au budget, et la table du § 4 lui réserve une issue à part entière. Couper là-dessus revient à jeter ce qu'on vient de payer. **Trois — une seule intervention reste ouverte** : remonter l'enchère quand la campagne ne dépense pas. Sans dépense, la fenêtre s'écoule sans produire ce pour quoi on l'a ouverte, et on peut ainsi attendre trois semaines un signal qu'un réglage empêche d'arriver. Cet ajustement reste compatible avec la règle « une variable à la fois » — c'en est une, et une seule. **Quatre — la perte se budgète avant, elle ne se constate pas après.** Le montant qu'on accepte de perdre sur la fenêtre entière s'écrit au dossier de niche, et une campagne qu'on ne peut pas financer jusqu'à sa date de fin ne s'allume pas. **Aucun plancher de budget n'est arbitré** : ni par le corpus, qui signale lui-même ce manque, ni par Raji. Tant qu'il ne l'est pas, la seule discipline opposable est celle-ci : un chiffre écrit avant, opposable après. Sources et divergences : `wiki/concepts/Phase d'apprentissage`, `wiki/concepts/Règle de coupe`.

> [!note] Complément du 2026-08-27 — pourquoi la fenêtre existe, et combien elle coûte au minimum
> **Ne jamais couper pendant l'apprentissage, et la raison est mécanique** : l'algorithme y teste délibérément des CPC bas, moyens et hauts — les résultats sont erratiques **par construction**, pas par malchance. Couper tôt fausse les données et fait passer à côté de campagnes viables. Et la perte budgétée du point quatre a désormais son plancher calculable dès l'intake : **l'enveloppe minimale par produit = CPC ÷ taux de conversion attendu** (0,59 € à 1 % → 59 €), avec **7-10 jours de diffusion minimum** avant toute analyse. Une fenêtre financée sous cette enveloppe n'achète pas la donnée qu'elle prétend acheter. Sources et divergences : `wiki/concepts/Phase d'apprentissage`, `wiki/concepts/Coût de test d'un produit`.

Toute modification structurelle — budget, mode d'enchère, ciblage — rouvre la fenêtre. Une fenêtre rouverte se redate au journal : c'est ce qui empêche de compter trois semaines d'observation là où il n'y a eu que trois semaines d'agitation.

## 4. Le rendement : à quoi on le compare, et les trois issues

Le rendement d'une campagne ne se compare **jamais à 1**. À 1, la publicité rembourse le chiffre d'affaires et le coût produit sort de la caisse : la campagne perd exactement ce que la marchandise a coûté. Le seul point de comparaison est le **ROAS de point mort** du produit, calculé dans la fiche de marge (`04_CERVEAU_NICHE_ET_SOURCING/Sourcing_et_Fournisseurs/Fiches_Calcul_Marges.md` § 4, formule 7). Ce cerveau le **consomme**, il ne le recalcule pas et ne le réénonce pas.

Refusé explicitement : toute cible de rendement générique — un pourcentage recopié d'un formateur, d'un forum ou d'un autre marché. Une cible qui ne descend pas de la contribution du produit ne veut rien dire sur ce produit.

> [!check] Décision du 2026-08-15 — la coupe se pré-trie sur le prix de vente et se tranche sur le coût d'acquisition cible, et elle a trois issues
> Deux dénominateurs, deux usages, dans cet ordre. **Pré-tri** : la dépense d'une référence rapportée à son **prix de vente**, calculable en une passe sur un export de dizaines de références sans ouvrir une seule fiche de marge — il sert à sortir la file d'attente du lundi matin, jamais à condamner. **Verdict** : la dépense rapportée à un **multiple du coût d'acquisition cible**, adossé à la contribution réelle, seul habilité à couper. Le pré-tri classe, la contribution tranche ; l'un ne remplace pas l'autre et le pré-tri ne rend aucun arrêt. **Aucune valeur n'est arbitrée**, et la source qui en propose une l'affaiblit elle-même trente secondes plus tard en ne coupant pas une référence au-delà de son propre seuil : seul le principe « dépense rapportée au prix de vente » a une portée, la valeur n'en a pas. Le multiple du coût d'acquisition cible n'est pas davantage chiffré ici — il se calibre sur nos données dès qu'une niche aura tourné, et jusque-là chaque dossier de niche écrit le sien avant lancement, avec la mention **valeur de passage**. Le gain qui ne dépend d'aucun seuil, et qui est la vraie correction : la table de décision passe de **deux issues à trois**. Sources et divergences : `wiki/concepts/Règle de coupe`, `wiki/concepts/ROAS`, `wiki/concepts/Taux de conversion`.

> [!check] Décision du 2026-08-22 (arbitrée le 2026-08-23) — la règle des trois verrous : le verdict de coupe reçoit enfin ses valeurs
> La décision du 2026-08-15 laissait toutes les valeurs « de passage ». Le corpus EcomBoss en propose, elles contredisent la première source (5 jours vs 15-20, marge nette vs prix de vente), et l'arbitrage retient la **règle des trois verrous — les trois doivent être ouverts avant de couper** :
> **Un — ne rien toucher pendant 5 jours.** Google est en apprentissage ; toucher remet le chrono à zéro. C'est le plancher de la fenêtre du § 3, pas son remplacement — la fenêtre écrite au dossier de niche peut rester plus longue.
> **Deux — ne rien juger avant ~100 clics.** Taux de conversion Google typique 0,5-3 % : zéro vente à 80 clics est une absence de données, pas un échec.
> **Trois — kill switch : 2× la marge nette dépensée, zéro vente → couper.** L'unité est la marge nette parce qu'elle mesure la perte réelle : à 2× la marge dépensée, même une vente immédiate ne rattraperait pas la ligne. Exemple : produit vendu 79 €, marge nette 35 € → kill switch à 70 € ; à 0,30 € le clic ≈ 230 clics, verrous 1 et 2 largement ouverts, la coupe est légitime. Contre-exemple : marge 10 € → 20 € ≈ 60 clics, verrou 2 fermé, on ne coupe pas encore — **les verrous se protègent entre eux**. Le 1,5× prix de vente de la première source est déclassé en repère de pré-tri historique ; le pré-tri au prix de vente du bloc précédent reste valable pour classer la file, jamais pour trancher. Les **trois issues restent trois** : le kill switch n'autorise que la coupe, il ne dit rien des deux autres sorties. Après 100 clics conformes et zéro vente, le défaut se cherche dans l'offre, le branding ou la page — pas dans la campagne. Sources et divergences : `wiki/concepts/Règle de coupe`, `wiki/sources/2026-08-16-ecom-boss-module-05-d-quand-couper-sa-campagne-google-ads`.

Les trois issues, et ce qui les sépare :

| Issue | On la retient quand | Ce qu'on écrit au journal |
|---|---|---|
| **Couper** | seuil de verdict atteint, aucune conversion, et la page de destination a été vérifiée conforme | la référence, la dépense, la date, et la donnée qui autoriserait un ré-examen |
| **Baisser l'enchère et prolonger** | la référence convertit mais au-dessus du coût cible, ou dépense trop vite pour ce qu'elle rapporte | l'ancienne et la nouvelle enchère, et la date de fin de la nouvelle fenêtre |
| **Laisser tourner sous le point mort** | la fenêtre d'observation n'est pas close, ou le rendement est légèrement insuffisant mais **stable** et la donnée collectée sert la bascule automatique | le montant qu'on accepte de perdre, et jusqu'à quelle date |

Ordre de lecture avant toute décision, et il n'est pas négociable : **trier les références par nombre de clics décroissant**, et ne juger que celles qui ont du volume. Un ratio calculé sur une poignée de clics est du bruit, et couper sur ce bruit détruit des références saines. C'est la même discipline que le seuil de dépense, exprimée en clics au lieu d'euros — les deux formulations sont utiles, parce que la règle de coupe raisonne en euros et l'interface trie en clics.

## 5. Isoler un gagnant — le geste qui précède la montée de budget

Augmenter le budget d'une campagne qui sert plusieurs références n'est pas un scaling : c'est une dépense dont personne ne saura dire à quelle référence elle a profité, ni ce qu'elle a coûté à celles qui ne la méritaient pas. Le vault refuse cette dépense. C'est le principe « une campagne = un budget = une décision » du § 2 de `Structures_Campagnes_Google`, descendu au niveau de la référence.

**Conditions d'entrée, cumulatives** — elles existent pour écarter le faux gagnant, c'est-à-dire un rendement flatteur produit par une vente isolée :

| Condition | Statut du seuil |
|---|---|
| rendement **au-dessus du ROAS de point mort** du produit, jamais au-dessus de 1 | ferme — il descend de la fiche de marge, pas d'un repère extérieur |
| un nombre plancher de **conversions** atteint | **valeur de passage**, à écrire au dossier de niche |
| un nombre plancher de **clics** atteint | **valeur de passage**, à écrire au dossier de niche |

Les deux planchers de volume viennent du corpus comme repères d'un opérateur qui vend une formation, sous avertissement de conflit d'intérêt et sans mesure publiée. Ils ne sont arbitrés par personne : chaque dossier écrit les siens et les remplace dès qu'une niche aura tourné.

**Mise en œuvre**, deux voies, au choix selon ce que l'outil de flux permet : exclusion massive du catalogue puis réactivation de la seule référence par son identifiant, ou étiquette personnalisée posée dans le flux et ciblée par la nouvelle campagne.

> [!check] Décision du 2026-08-15 — pas un euro de plus sur une référence encore mêlée aux autres, et la sortie se fait des deux côtés
> Le succès se traitait ici en une ligne — monter le budget par paliers — et sautait le geste qui doit le précéder. **Aucune montée de budget ne s'engage tant que la référence rentable partage sa campagne.** Elle part d'abord dans une campagne à elle, avec son budget et son enchère ; la montée vient après. Le contrôle porte sur trois points. **Un — les trois conditions d'entrée se vérifient et s'écrivent au journal avant la sortie**, et elles sont cumulatives : un rendement au-dessus du point mort sans les deux planchers de volume ne suffit pas, et les deux planchers sans le rendement encore moins. Leurs valeurs sont des valeurs de passage (tableau ci-dessus) ; leur caractère cumulatif, lui, ne l'est pas. **Deux — la sortie est symétrique**, et c'est le point que la source ne dit pas : la référence isolée s'exclut de la campagne mère dans le même mouvement. Sans exclusion en regard, deux campagnes du même compte se disputent les mêmes requêtes et l'opérateur achète son propre clic deux fois. Une campagne d'isolement ouverte sans cette exclusion est une opération à annuler le jour même, pas à surveiller. **Trois — la mise en œuvre est indifférente, le résultat ne l'est pas.** Exclusion puis réactivation par identifiant, ou étiquette dans le flux : ce qui se contrôle est qu'à l'arrivée la campagne dédiée ne serve qu'une référence et que la mère ne la serve plus. La montée qui suit reste soumise au § 3 — par paliers, rien d'autre ne bouge en même temps, un saut brutal rouvrant la fenêtre d'observation qu'on vient de fermer. Sources et divergences : `wiki/concepts/Isolement produit gagnant`, `wiki/concepts/ROAS`.

> [!check] Décision du 2026-08-23 — la montée : ordre des leviers, cadence, et ce qu'on ne touche pas pendant qu'elle dure
> Ce fichier savait couper et baisser ; il ne disait pas comment **monter**. Quatre règles entrent (corpus EcomBoss module 5, `asserted`) :
> **Un — l'ordre des leviers.** Le point de rentabilité se cherche à l'**enchère** (pas de 5 centimes), la croissance se prend au **budget**. On ne monte le budget qu'après des signaux positifs datés — repère : 3 jours rentables d'affilée — jamais au ressenti.
> **Deux — la cadence : +40-50 % par palier, maximum.** Les algorithmes s'appuient sur la stabilité ; un saut de budget brutal (50 → 1 000) casse l'apprentissage. Trésorerie : une campagne peut dépenser jusqu'à **2× son budget quotidien** — le palier se budgète sur ce double. *Divergence relevée le 2026-08-27* : la refonte La Meute donne **+15-20 % tous les 3-4 jours** (Google recommande 5-7 j) sur la condition ROAS > ROAS break-even. Les deux se réconcilient : 40-50 % est le **plafond** d'un palier, 15-20 % tous les 3-4 jours la **cadence prudente par défaut** — et la condition d'entrée reste la nôtre (signaux positifs datés, ROAS au-dessus du point mort de la fiche de marge).
> **Trois — pendant la diffusion Shopping, les fiches ne bougent pas.** Ni première image, ni titre, ni suppression-réimport d'un produit : le changement brusque côté GMC est un motif de ban (même logique que la stabilité côté campagne). Une refonte de fiche se planifie hors diffusion.
> **Quatre — le Q4 se prend déjà scalé.** Préparation dès août-septembre (GMC propre, images conformes), montée **avant** la vague pendant que les CPC sont normaux, PMax active 2-3 semaines avant le rush avec un historique solide. Et à partir du ~17 décembre, si le délai ne permet plus une livraison avant Noël : couper les pubs ou l'afficher en header — la source y vient par les litiges, notre gate y était déjà par le délai vrai. Boucle de scaling complète : budget ↑ → plus assez de clics → enchère ↑ → ajout de produits → recommencer. Sources : `wiki/sources/2026-08-20-ecom-boss-module-05-a-scaling-vertical-augmenter-le-budget`, `wiki/sources/2026-08-16-ecom-boss-module-05-c-methodes-pour-scaler-en-tout-securite`, `wiki/sources/2026-08-16-ecom-boss-module-05-c-preparer-son-q4`.

## 6. Anti-patterns

1. **Piloter en enchère globale** un compte structuré par marge : la structure existe et n'est appliquée par personne.
2. **Basculer en mode automatique** sans historique de conversions, puis lire le résultat comme une performance.
3. **Couper pendant la fenêtre d'observation** parce que le rendement est sous le point mort : c'est ce que la fenêtre a déclaré accepter.
4. **Laisser une fenêtre s'éterniser** faute de dépense, sans jamais remonter l'enchère.
5. **Comparer un rendement à 1**, ou à une cible générique reprise ailleurs.
6. **Juger une référence sur quelques clics** au lieu de trier par volume avant de regarder quoi que ce soit.
7. **Traiter le pré-tri sur le prix de vente comme un verdict** — il classe, il ne coupe pas.
8. **Réciter un multiple** comme s'il était établi : aucune valeur n'est arbitrée, chaque dossier écrit la sienne en valeur de passage.
9. **Monter le budget d'un gagnant resté dans sa campagne mère.**
10. **Isoler sans exclure de la mère** : deux campagnes qui s'enchérissent l'une contre l'autre.
11. **Décider sans écrire au journal** : une décision de pilotage non datée ne se relit pas, donc ne se corrige jamais.
12. **Changer l'enchère, l'annonce et le budget le même jour**, puis conclure sur ce qui a marché.

## 7. Definition of done

- [ ] Mode d'enchère écrit au dossier de niche, avec le motif de granularité, **avant** la première diffusion.
- [ ] Ordre de grandeur du coût par clic relevé sur l'outil de planification, daté, avant de poser l'enchère de départ.
- [ ] Fenêtre d'observation ouverte au journal avec sa date de fin, et budget de la fenêtre entière posé au dossier.
- [ ] ROAS de point mort du produit repris de la fiche de marge — jamais recalculé ici, jamais remplacé par une cible générique.
- [ ] Seuil de verdict de coupe écrit avant lancement, marqué **valeur de passage**, avec le pré-tri sur prix de vente séparé et identifié comme tel.
- [ ] Chaque décision porte au journal sa date, le chiffre déclencheur, et laquelle des **trois** issues a été retenue.
- [ ] Références triées par clics décroissants avant toute lecture de ratio.
- [ ] Tout gagnant isolé remplit les trois conditions d'entrée écrites, et il est exclu de la campagne mère le même jour.
- [ ] Aucune modification structurelle groupée avec une autre ; chaque relance de fenêtre est redatée.
