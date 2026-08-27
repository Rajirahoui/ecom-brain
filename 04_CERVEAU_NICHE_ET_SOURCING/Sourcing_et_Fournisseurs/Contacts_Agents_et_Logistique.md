---
type: gabarit
title: Contacts, agents & logistique — fiches fournisseurs et délais réels
cerveau: NICHE
updated: 2026-08-27
tags: [fournisseurs, logistique, delais, echantillons]
---

# 📦 Contacts, agents & logistique

> [!abstract] Nature de ce fichier
> **Réceptacle.** Les données qui vivent ici — noms, prix, MOQ, délais constatés, incidents — sont les données de Raji : elles se relèvent, elles ne s'inventent jamais. Aucune ligne de ces tableaux ne doit être remplie « au jugé » ; une case vide est une information (« pas encore mesuré »), une case inventée est une faute qui se propage jusqu'à la fiche produit publiée.
> **Entrée** : un fournisseur ou un agent contacté. **Sortie** : le **délai réel constaté**, la structure de prix par palier, et le verdict d'engagement. Étage 5 de l'entonnoir ([[04_CERVEAU_NICHE_ET_SOURCING/00_Cerveau NICHE|hub NICHE]]).

---

# PARTIE A — MÉTHODE

## A1. Pourquoi le délai RÉEL est la donnée maîtresse

> [!danger] La règle qui remonte jusqu'à la boutique
> Le délai affiché en boutique doit être **≤ 30 jours et tenu**. Il ne se déduit pas du délai annoncé par le fournisseur : un fournisseur annonce un délai commercial, il ne garantit pas un délai constaté. Annoncer en boutique un délai fondé sur une promesse non vérifiée revient à **promettre au client quelque chose qu'on ne sait pas tenir** — c'est-à-dire à mentir, même sans intention.
> Conséquence : **le délai affichable est une conclusion du sourcing, pas une décision marketing.** Tant que le délai réel n'est pas mesuré sur au moins un envoi complet, la niche reste en GO conditionnel.

Composition du délai réel, poste par poste — c'est la somme qui compte, pas le maillon le plus visible :

| Segment | Ce qu'il couvre | Où se cache le retard |
|---|---|---|
| Traitement commande | de la commande client à la commande fournisseur | week-ends, décalage horaire, jours fériés locaux |
| Production / préparation | fabrication ou prélèvement sur stock | rupture non annoncée, MOQ non atteint |
| Contrôle & expédition | contrôle qualité, emballage, remise au transporteur | attente de consolidation d'un lot |
| Transport principal | aérien / maritime / rail / route | départs hebdomadaires manqués |
| Dédouanement | déclaration, droits, TVA import, contrôles | document manquant = plusieurs jours immobiles |
| Acheminement final | plateforme locale → client | livraison manquée, point relais |

Méthode de fixation du délai affiché :

1. Mesurer le délai **de bout en bout** sur chaque envoi (date de commande → date de livraison réelle), jamais segment par segment estimé.
2. Retenir le **pire cas observé** (ou le délai en dessous duquel tombent au moins 9 envois sur 10), **jamais la moyenne** : la moyenne déçoit la moitié des clients.
3. Ajouter une marge de sécurité explicite (jours fériés, pointe saisonnière, douane).
4. Comparer à 30 jours. Au-dessus → **veto**, changement de fournisseur, de mode de transport, ou constitution de stock.
5. Ré-mesurer à chaque envoi et corriger le délai affiché **à la hausse comme à la baisse**. Un délai affiché qui ne bouge jamais est un délai qu'on ne mesure plus.

## A1 bis. Marketplace ou agent — le seuil de bascule

Source : `wiki/sources/2026-08-12-guide-rayecom-free-debutant` §7, label `asserted`.

| Volume | Interlocuteur accessible | Ce qu'on obtient |
|---|---|---|
| **0 à 10 commandes/jour** | agents spécialisés pour petits volumes. Les agents privés chinois ne s'intéressent pas encore au volume | expédition sérieuse, accompagnement de montée en charge |
| **> 10 commandes/jour** | **agents privés** | négociation du COGS au volume · **stocks tampons en Chine** (délai réduit, jamais à court sur un produit qui scale) · packaging brandé · contrôle qualité renforcé à chaque expédition |

La source recommande de **quitter les marketplaces grand public dès les premières ventes**. Le motif qui compte ici n'est pas le prix, c'est le **contrôle** : sans interlocuteur, on ne peut ni constater un délai, ni vérifier une matière, ni corriger un défaut — donc on ne peut rien **annoncer** honnêtement en boutique.

> [!danger] La chaîne de défaillance, et pourquoi elle finit au paiement
> Relation agent dégradée → délais qui explosent → litiges qui s'accumulent → **processeur de paiement bloqué. Du jour au lendemain.**
>
> C'est le rappel le plus utile de cette source : le sourcing n'est pas un poste de coût, c'est ce qui tient le cashflow. Un délai non tenu ne coûte pas un client mécontent, il coûte la capacité à encaisser — voir `03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Configuration_Shopify/Compte_Shopify_et_Paiements` §4.

Négociation au volume : la source annonce **15 à 30 % de réduction du COGS vers 200 commandes/jour** (`asserted`). À traiter comme un ordre de grandeur, jamais comme une marge à anticiper dans un calcul de rentabilité à J0.

> [!important] Ce que la relation agent débloque et qui n'est pas qu'économique
> Packaging brandé, contrôle qualité, stocks tampons : ce sont les trois conditions matérielles d'un délai **court et tenu**, donc d'une annonce honnête en boutique et d'un flux Merchant Center conforme. Le gate ne se satisfait pas d'un délai déclaré — il exige un délai **constaté**. Sans agent, il n'y a personne pour le garantir.

## A2. Qualifier un fournisseur avant de s'engager

| Étape | Ce qu'on fait | Ce qu'on obtient | Ne pas passer à la suite si… |
|---|---|---|---|
| 1. Identification | vérifier l'existence réelle (raison sociale, ancienneté, adresse, capacité de production ou de stock) | une entité identifiable | l'interlocuteur refuse de nommer l'entreprise |
| 2. Cadrage produit | fiche technique écrite : matière, dimensions, poids, tolérances, certifications, contenu du colis | des specs **écrites**, qui seront la source de la fiche produit | les specs ne viennent que par oral |
| 3. Devis structuré | prix par palier, MOQ, conditions de paiement, incoterm, délais annoncés | une base de calcul pour les marges | pas de prix par palier écrit et daté |
| 4. Échantillon | commander en payant, dans les conditions réelles (même mode d'expédition) | qualité réelle **et premier délai constaté** | l'échantillon est envoyé par un mode plus rapide que la production |
| 5. Contrôle | comparer l'échantillon aux specs annoncées, poids et dimensions mesurés soi-même | écart specs / réalité | écart non expliqué sur une caractéristique vendeuse |
| 6. Test de réactivité | poser une question précise et chronométrer la réponse ; poser un problème fictif simple (une pièce manquante) | comportement en cas d'incident | silence de plusieurs jours |
| 7. Décision | fiche remplie, verdict d'engagement | GO / GO conditionnel / NO-GO fournisseur | une case critique reste vide |

### A2 bis-0. Nature et taille de l'usine — ce qui se lit avant les critères de fiabilité (2026-08-27)

Les critères ci-dessus mesurent la **fiabilité** d'un fournisseur. Trois autres se lisent **avant**, et disqualifient plus vite :

- ⭐ **Trade company ou usine ?** `Import Export Co.` ou `Trade Co.` dans la raison sociale = **intermédiaire** — MOQ plus bas, mais **prix plus élevés** et aucun accès au développement produit. `Co., Ltd` = usine. **Le test décisif : une usine n'est jamais généraliste.** Elle fait les valises *ou* les sacs, jamais les deux. Une société qui couvre toute la niche est presque toujours un intermédiaire.
- **Le nom se lit en quatre segments** : `<ville ou région> <marque> <type de produit> <forme juridique>`. Le premier donne la **zone de production**, le dernier le statut.
- **Taille visée : usine moyenne**, 5 à 200 employés, surface **> 2 500-3 000 m²**. « Quand on débute, on ne rentre pas avec des trop grosses usines. » Motif donné : les très petites structures ne tiennent pas les process qualité — la borne haute, elle, n'est pas justifiée par la source.
- **Recherche : par « Fabricant », jamais par « Produit »**, et **requête en anglais**. Une recherche produit rend des milliers de fiches issues des mêmes usines.
- ⚠️ **L'usine consulte votre fiche acheteur avant de répondre**, et y voit votre montant dépensé sur la plateforme et votre historique de recherches. Photo propre, email professionnel, volume annuel déclaré honnêtement.

**L'entonnoir de sélection**, en quatre resserrements : **10+ usines** sorties sur fiche → contact et questions (§ A3) → on garde les **5-7** rapides et sérieuses → négociation → on garde les **3 meilleures** → **samples** → usine finale → **une dernière renégociation**.

## A2 bis. Compter les références d'une niche

Le fournisseur ne se qualifie pas seulement sur son délai : il se qualifie aussi sur ce qu'il permet de **remplir**. Une niche qui ne porte pas quinze références n'ouvre pas de store — un catalogue trop court ne tient ni un menu, ni un maillage interne, ni une seconde vente, et le modèle du vault fait de chaque niche une marque entière, pas une page produit.

**Ce qui compte pour une référence.** Une variante distincte, réellement commandable au palier qu'on engagerait : trois tailles d'un même sac font trois références. C'est l'assouplissement voulu par la décision — on compte ce qui remplira des lignes de catalogue, pas des familles de produits.

**Ce qui ne compte pas**, et chacun de ces cas se rencontre :

- une référence qu'**aucun fournisseur identifié ne tient** — une idée de produit n'est pas une référence ;
- une référence dont le seul fournisseur annonce un **délai supérieur à 30 jours** : elle échoue déjà la première condition de l'étage, elle ne peut pas servir à passer la seconde ;
- une couleur ou une taille **affichée sur une fiche mais indisponible** au palier retenu — l'affichage d'une place de sourcing n'engage rien.

**Le seuil : 15 références.** En dessous, l'étage 5 s'arrête et la niche part au registre des écartées **avec le compte relevé**, pas avec la mention « catalogue insuffisant ».

**Ce que le compte doit porter**, faute de quoi il n'est pas rejouable : le **fournisseur**, la **date** du relevé, et le **palier de commande** retenu. Un compte fait à un palier d'appel puis appliqué à un palier réel est un compte faux.

> [!check] Décision du 2026-08-15 — la profondeur de catalogue devient une condition, pas une préférence
> Le critère n'existait ni dans la grille ni dans les sources : il vient de Raji, qui pose une boutique à quinze références minimum, variantes comprises, même quand un seul produit héros sera poussé en publicité. Ce que la décision **ne** dit pas et qu'on n'invente pas : aucun seuil de profondeur par sous-catégorie, aucune règle sur la répartition des références entre gammes. Le compte est global. Sources et divergences : `wiki/concepts/Mot-clé de collection`, `wiki/concepts/Marché vs niche`.
>
> **Corroboration et nuance du 2026-08-27.** La refonte La Meute pose **10-15 produits minimum sur Google Ads** (« le mono-produit fonctionne mais ce n'est pas le mieux ») : le seuil de 15 du vault reste, il est le plus strict des deux. Deux lectures s'ajoutent sans changer le seuil : la question mono/multi se tranche **dans la concurrence** (80 % des concurrents en multi = il y a une raison) ; et un mono-produit n'est admissible que si sa **gamme complémentaire** est sourçable et porte le panier (cas matcha : 20 € → 60 €) — c'est elle qui fournit les références du compte. Les campagnes mono-niches (16-17) restent valides à condition que ce relevé de gamme existe. Sources et divergences : `wiki/concepts/Catalogue produit`, `wiki/concepts/Panier moyen`.

## A2 ter. AliExpress Choice — le mode de sourcing retenu

> [!check] Décision du 2026-08-15 — on source en **AliExpress Choice**, pas en AliExpress ordinaire, pas en Alibaba
> **Le modèle est l'achat à l'unité, sans stock.** AliExpress vend à la pièce, Alibaba vend du stock avec des minimums de 100 à 500 unités. Une boutique qui vise 50 à 200 références pour ranker en SEO ne peut pas les stocker toutes : c'est AliExpress qui porte le catalogue, et Alibaba qui prendra le relais produit par produit quand un gagnant se dégagera. Sources et divergences : `wiki/entities/AliExpress`, `wiki/entities/Alibaba`.
> **Pourquoi Choice et pas l'AliExpress ordinaire.** Le programme Choice garantit une livraison de **7 à 10 jours** là où l'expédition ordinaire est longue et imprévisible — c'est ce qui rend le délai compatible avec le plafond de 30 jours du gate HALAL, et sans lui le dropshipping AliExpress ne l'est pas. Il porte en plus quatre protections qui déplacent le risque hors de nous : remboursement si le colis est endommagé, remboursement s'il est perdu, remboursement s'il n'est pas livré sous 35 jours, et **retour garanti 90 jours**. Un client mécontent renvoie à leur adresse, pas à la nôtre.
> **Ce qu'on refuse, sans exception.** Un produit vendu **uniquement en bundle** : on achète à l'unité ou on passe. Un produit Choice dont les frais de livraison ne sont pas nuls sans que ces frais aient été intégrés au prix de vente. Un produit à livraison gratuite mais dont le délai affiché dépasse le plafond — la gratuité s'achète souvent en semaines.
> **Ce qu'on vérifie à chaque relevé** : présence du badge Choice · frais de livraison (zéro, ou intégrés au prix) · **délai affiché**, lu et daté · absence d'obligation de bundle · nombre de ventes et d'avis. Un relevé sans le délai n'est pas un relevé.
> **Viser un maximum de références en Choice** dans le catalogue : c'est ce qui rend la promesse de livraison tenable sur l'ensemble de la boutique, et pas seulement sur le produit d'appel.

> [!check] Décision de Raji du 2026-08-17 — le modèle est confirmé et il est exclusif : **drop halal via AliExpress, jamais de stock**
> Posée face au cas concret qui aurait justifié le conteneur (lit cabane : 60 500/mois, meilleur Trends de sa campagne, mais unité AliExpress au prix du détail FR). Raji tranche : **on ne passe pas au stock/conteneur, même quand l'arithmétique de l'unité est serrée** — le modèle reste l'achat à l'unité AliExpress (Choice de préférence), zéro stock, zéro MOQ. Conséquences mécaniques, appliquées le jour même : une niche dont la catégorie est **bloquée sur AliExpress** est morte définitivement dans ce modèle (couteau japonais, catégorie lames — rejet définitif) ; une niche dont l'unité ne marge pas se retravaille **à l'intérieur d'AliExpress** (autres réfs, autre segment de taille, accessoires margés autour du héros) ou meurt — jamais par un devis Alibaba. Ce que la décision ne ferme pas : Alibaba reste l'étape de **relais produit par produit quand un gagnant est prouvé** (A2 ter) — c'est l'entrée en stock *spéculatif* avant preuve qui est refusée.
> **Priorité d'instruction ajoutée par Raji le même jour** : ce qui compte le plus dans une niche validée, ce sont **les produits best-sellers des concurrents** — les fiches TrendTrack les donnent boutique par boutique (section Best Seller). À l'étape teardown (grille complète), le relevé des best-sellers concurrents devient un livrable obligatoire.

## A3. Questions à poser — et ce que la réponse révèle

| Question | Réponse attendue | Ce que révèle une mauvaise réponse |
|---|---|---|
| Êtes-vous fabricant ou revendeur ? | réponse nette, vérifiable | un revendeur qui se dit fabricant cachera aussi le reste |
| Quel est le MOQ par référence et par coloris/variante ? | chiffre par variante | un MOQ « flexible » masque souvent un stock qui n'existe pas |
| Prix par palier, et validité du devis ? | grille + date d'expiration | prix sans validité = prix qui bougera après la commande |
| Délai de production **et** délai d'expédition, séparément ? | deux nombres distincts | un délai global vague est un délai jamais tenu |
| Que se passe-t-il en cas de rupture en cours de production ? | procédure décrite | « ça n'arrive jamais » = aucune procédure |
| Quels documents fournissez-vous pour la douane et la conformité (facture, nomenclature, certificats) ? | liste précise | documents flous = immobilisation au dédouanement |
| Le produit porte-t-il les marquages exigés dans l'UE et une notice en français ? | oui/non documenté | un « on peut ajouter ce que vous voulez » sur un marquage réglementaire est un signal grave |
| Puis-je faire retirer toute mention de marque tierce ? | oui, avec preuve | un logo tiers sur le produit = risque de contrefaçon |
| Quels moyens et conditions de paiement ? | conditions écrites | pression pour un paiement non traçable |
| Fournissez-vous des photos et vidéos du produit réel ? | fichiers bruts | uniquement des visuels retouchés ou empruntés = on ne sait pas ce qu'on vend |
| Quelle est votre capacité si la demande est multipliée ? | ordre de grandeur honnête | promesse illimitée = promesse creuse |

> [!warning] Sur les visuels fournisseur
> Les visuels du fournisseur sont réutilisables **seulement** s'ils montrent le produit réellement livré, sans visage d'homme visible et sans aucune femme dans le cadre, et sans marque tierce. Dans les faits, la majorité des packs fournisseurs comporte des visuels non conformes : **prévoir dès le sourcing une production visuelle propre** (produit seul, mains, macro) — c'est un coût du modèle, à intégrer dans la fiche de marge.

### A3 bis. Les leviers de négociation (2026-08-27)

Le § A3 dit **quoi demander** ; il ne disait pas **comment obtenir**. Cinq leviers, dans l'ordre d'efficacité donné par la source :

1. ⭐ **La projection de ventes documentée** — un fichier montrant la courbe mensuelle, les unités et le CA attendu. Double effet : il prouve le professionnalisme, et il donne à l'usine — qui porte des coûts fixes — la visibilité dont elle a besoin pour s'engager.
2. **La chaîne de valeur explicitée** — de meilleurs prix → plus de budget d'acquisition → plus de ventes → commandes plus grosses et plus fréquentes chez eux. On parle de « nous », jamais de « moi ».
3. ⭐ **Négocier en basse saison, juste après le Nouvel An chinois** — les usines sortent d'un creux d'activité et sont plus souples sur les MOQ, les lead times et les prix. **Même calendrier que le risque de délai** (`00_CERVEAU_MERE/04_Conformité HALAL` § 6), deux usages opposés : on relève les dates une fois, on s'en sert deux fois.
4. **La « test order »** — quand le MOQ est trop élevé, formuler la commande comme un test suivi de commandes plus grosses. **À condition que ce soit l'intention réelle** : la source pose elle-même l'interdit de mentir.
5. **Demander le prix à plusieurs paliers** (50 / 500 / 1 000 pièces) dès le premier message : connaître le prix des gros volumes permet de tenter de l'obtenir plus bas. Le taux de change se négocie aussi.

**Le préalable qui conditionne tout** : ⭐ **décomposer chaque poste avant de négocier.** Un prix de shipping global à 6 USD ne dit pas où attaquer — on demande la ventilation (TVA, taxes, manutention, pick and pack, transport sec), et le prix produit de même (matières, main-d'œuvre, absorption des coûts fixes). « Si vous ne savez pas où vous payez, vous ne savez pas où négocier. »

**Le cadre** : la contrepartie doit rester intéressante pour l'usine. Une concession arrachée sous contrainte ne tient pas, et détériore la relation qui produit les paliers de paiement.

Sources et divergences : `wiki/concepts/Négociation fournisseur`, `wiki/concepts/Nouvel An chinois`.

## A4. Signaux d'alerte

| Signal | Lecture | Réaction |
|---|---|---|
| Prix nettement en dessous du marché sans explication | contrefaçon, qualité dégradée, ou piège au deuxième envoi | demander l'explication, exiger un échantillon du lot de production |
| Refus d'échantillon payant | rien à montrer | arrêt |
| Délais qui « dépendent » sans jamais se chiffrer | pas de maîtrise du flux | arrêt ou test grandeur nature avant tout engagement |
| Specs qui changent entre deux messages | pas de fiche technique réelle | tout figer par écrit, ou arrêt |
| Logos ou marques tierces sur le produit ou l'emballage | risque de contrefaçon | arrêt (veto d'entrée du hub) |
| Pression à commander vite (« prix valable aujourd'hui ») | technique de vente, pas une information | ignorer le calendrier imposé |
| Communication qui bascule vers un canal non traçable | perte de preuve en cas de litige | tout ramener sur un canal écrit et archivé |
| Interlocuteur qui change à chaque échange | pas d'engagement du côté d'en face | exiger un référent nommé |
| Échantillon parfait, production différente | pratique connue | contrôler chaque lot, pas seulement le premier |
| Impossibilité de fournir les documents de conformité | produit non commercialisable en UE | arrêt |

## A5. Commander en stock — payment terms, documents, contrôle qualité

> Cette section ne s'ouvre qu'au **passage en marque** : elle suppose une niche qui tourne et un fournisseur déjà qualifié par A1-A4. En dropshipping, rien ici ne s'applique.

**L'escalier des payment terms.** Le paiement différé au fournisseur est **autorisé** — arbitrage de Raji du 2026-08-27, consigné dans `00_CERVEAU_MERE/04_Conformité HALAL` § 6 : ce paragraphe régit la vente au client, pas l'achat à l'usine. L'escalier se gagne avec la confiance et ne se demande pas au premier échange : **30 % d'acompte / 70 % après contrôle qualité** au départ, puis 20/80, 10/90, 100 % en fin de production, 70 % + 30 % à un mois, 50/50, jusqu'à **100 % à 60 jours après réception du stock**. À ce dernier palier la marchandise est vendue et encaissée avant d'être payée — c'est le levier de trésorerie que le dropshipping ne donne pas. Ce que l'ouverture ne couvre pas : **l'échéance négociée se tient à la date convenue**, le retard délibéré n'en fait pas partie.

**Le contrôle qualité se paie avant le solde, jamais après.** Produits fabriqués : acompte → production → **contrôle qualité** → solde. Produits déjà en stock chez l'usine : **contrôle qualité** → paiement. L'ordre est le point entier : une fois la marchandise payée et sortie, aucune clause ne se fait respecter à distance. Le contrôle est délégué à un tiers (SGS, Intertek, QIMA), **200 à 300 USD par production**, partiel ou complet — négligeable rapporté à une production, et c'est ce qui rend opposable tout le reste.

**Trois protections qui se posent une fois et servent à chaque production :**

- **Le sample validé devient la référence contractuelle.** Il part chez le tiers qui contrôle, qui s'en sert pour vérifier chaque production. Il **se renouvelle** : un échantillon dégradé par le temps valide des productions contre un objet qui n'est plus celui qu'on a accepté.
- **Une pièce archivée par production**, étiquetée de son numéro. Permet de comparer la production N à la première, de ses propres yeux, indépendamment du tiers.
- **Un audit d'usine annuel** par le même tiers — machines, effectif et formation du staff, lignes, certifications. Ce n'est pas un contrôle de production mais un suivi de trajectoire : une usine qui se dégrade d'année en année se quitte, après discussion.

**Quel incoterm choisir.** ⭐ **DDP au démarrage, FOB ensuite.** En **DDP**, le transitaire prend la marchandise à l'usine et livre jusqu'à destination — tout est géré, c'est le plus simple quand on ne connaît pas encore la chaîne. En **FOB**, l'usine amène au port de départ et le transitaire prend le relais : plus courant chez les établis, plus optimisable, mais plus de postes à gérer. **EXW** désigne le prix sortie d'usine, l'incoterm par défaut du sourcing chinois. Détail des champs de cotation : `wiki/concepts/Incoterm`.

**La chaîne documentaire, dans l'ordre.** **PI** (proforma invoice, émise par l'usine) : produits, quantités, prix unitaire, **incoterm**, payment terms, **lead time** — elle se valide **avant le premier acompte**, à la toute fin de la négociation. **PO** (purchase order, émise par nous) : reprend la PI **et y ajoute nos clauses** — dédommagement en cas de retard sur le lead time, remplacement ou remboursement des défectueux, **obligation de signaler tout changement de matière** ; l'usine la signe et la tamponne. **CI** (commercial invoice) : la facture finale, **archivée à chaque commande** — c'est la preuve d'achat qu'un processeur de paiement peut demander.

**Quand un contrôle échoue.** Le levier n'est pas le contrat, c'est **le solde impayé** : une usine qui n'a pas été payée est celle qui doit trouver la solution, et l'issue la plus fréquente est la reprise à ses frais pour encaisser le solde. Le 30/70 **borne la perte maximale à 30 %** de la production — c'est le motif chiffré du « jamais 100 % d'avance ». Si le défaut vient d'une spécification qu'on n'a pas donnée, l'usine n'est pas en tort : le recours est une **négociation 50/50** sur la reprise. Prévention : ne laisser **aucune zone d'ombre** dans la spécification, ce qui rend tout défaut imputable par construction.

> [!check] Décision du 2026-08-27 — ce que le vault n'a pas tranché sur cette section
> Deux points restent ouverts et ne se comblent pas au jugé. **Un** — aucun palier de l'escalier n'est adossé à un critère mesurable : la source dit « avec la confiance », sans dire après combien de commandes ni sur quel signal on demande le palier suivant. Chaque dossier de niche écrit donc le palier obtenu et sa date, et rien de plus. **Deux** — la périodicité de renouvellement du sample de référence dépend du produit et n'est chiffrée nulle part ; elle s'écrit à la fiche fournisseur au moment où le premier sample part chez le tiers. Sources : `wiki/sources/2026-08-27-la-meute-app-passage-en-marque-06-11-commander-et-securiser`, `wiki/sources/2026-08-27-la-meute-app-passage-en-marque-13-16-conformite-inspection-et-ia`.

---

# PARTIE B — GABARITS À REMPLIR

## B1. Fiche fournisseur

```yaml
fournisseur:        <raison sociale>
alias_interne:      <nom court>
pays:               <pays>
type:               fabricant | revendeur | grossiste | plateforme
contact:            <nom du référent> · <fonction>
canal:              <canal écrit et archivé>
premier_contact:    <YYYY-MM-DD>
statut:             prospect | échantillon en cours | qualifié | actif | écarté
raison_si_ecarte:   <une phrase factuelle>
```

**Produits couverts**

| Référence | Description | Specs écrites reçues ? | Certifications / marquages | Notice FR |
|---|---|---|---|---|
| `<ref>` | `<description>` | oui / non | `<liste>` | oui / non |

**Prix par palier** (toujours daté — un prix sans date est inutilisable)

| Palier (unités) | Prix unitaire | Incoterm | Devise | Validité | Relevé le |
|---|---|---|---|---|---|
| `<n>` | `<montant>` | `<EXW / FOB / DDP…>` | `<devise>` | `<date>` | `<YYYY-MM-DD>` |

**MOQ & conditions**

| Élément | Valeur |
|---|---|
| MOQ par référence | `<n>` |
| MOQ par variante / coloris | `<n>` |
| Personnalisation possible | `<oui/non — quoi, à quel MOQ, quel surcoût>` |
| Conditions de paiement | `<acompte / solde / échéances>` |
| Moyens de paiement acceptés | `<liste — traçables uniquement>` |
| Documents douane fournis | `<facture commerciale, nomenclature, certificats…>` |

**Délais : annoncé vs RÉEL** (le cœur de la fiche)

| Envoi | Date commande | Délai annoncé | Date livraison réelle | **Délai réel (j)** | Mode de transport | Écart | Cause de l'écart |
|---|---|---|---|---|---|---|---|
| `<#1>` | `<YYYY-MM-DD>` | `<n j>` | `<YYYY-MM-DD>` | `<n>` | `<mode>` | `<+/- n>` | `<douane / production / transport>` |

> Synthèse à recalculer après chaque envoi : `délai réel médian : <n> j` · `pire cas observé : <n> j` · `délai affichable retenu : <n> j` · `≤ 30 j : oui / non`.

**Qualité & réactivité**

| Critère | Note `<0-3>` | Preuve / observation |
|---|---|---|
| Conformité aux specs annoncées | | `<mesures faites soi-même>` |
| Régularité entre lots | | `<comparaison lot n / lot n+1>` |
| Emballage à réception | | `<état, casse>` |
| Délai de réponse moyen | | `<constaté>` |
| Comportement en cas d'incident | | `<ce qui s'est passé>` |
| Transparence (répond aux questions gênantes) | | `<exemples>` |

**Verdict fournisseur**

```yaml
verdict:            GO | GO conditionnel | NO-GO
condition:          <ce qui reste à vérifier, avant quelle date>
delai_affichable:   <n jours>  # dérivé du pire cas + marge, jamais de la promesse fournisseur
risque_principal:   <une phrase>
plan_B:             <fournisseur de secours identifié : oui/non — lequel>
```

## B2. Fiche agent / bureau de sourcing

```yaml
agent:              <nom>
societe:            <raison sociale>
pays:               <pays>
perimetre:          <recherche fournisseur | contrôle qualité | consolidation | expédition | dédouanement>
remuneration:       <commission % | forfait | marge sur achat — écrit et daté>
transparence_prix:  <a-t-on accès au prix usine réel : oui / non / partiel>
premier_contact:    <YYYY-MM-DD>
statut:             prospect | testé | actif | écarté
```

| Point à vérifier | Constat |
|---|---|
| Rémunération explicite et unique (pas de marge cachée en plus de la commission) | `<>` |
| Accès direct au fournisseur possible ? | `<>` |
| Contrôle qualité : que vérifie-t-il exactement, avec quel rapport écrit ? | `<>` |
| Prend-il en charge la consolidation et le dédouanement ? | `<>` |
| Que se passe-t-il si un lot est refusé ? | `<>` |
| Références vérifiables | `<>` |

## B3. Options logistiques — délais annoncés vs constatés

| Option | Transitaire / service | Délai annoncé | **Délai constaté (min-max)** | Coût par kg / par colis | Suivi | Douane & TVA import | Casse observée | Dernier relevé |
|---|---|---|---|---|---|---|---|---|
| `<aérien express>` | `<>` | `<n j>` | `<n-n j>` | `<>` | `<oui/non>` | `<qui déclare, qui avance>` | `<n cas / n envois>` | `<YYYY-MM-DD>` |
| `<aérien standard>` | | | | | | | | |
| `<maritime + acheminement>` | | | | | | | | |
| `<entrepôt UE / stock local>` | | | | | | | | |
| `<expédition directe au client>` | | | | | | | | |

Colonnes à ne jamais laisser vides : **délai constaté**, **douane & TVA import**, **dernier relevé**. Ce sont les trois qui décident respectivement du délai affichable, de la marge, et de la fraîcheur de l'information.

### B3 bis. Où stocke-t-on — l'arbitrage 3PL, et le choix du transitaire (2026-08-27)

Ce gabarit compare des **options de transport** ; il ne posait pas la question qui vient avant : **où la marchandise est stockée**. Elle ne se pose qu'au passage en stock, et l'arbitrage est **de trésorerie avant d'être de vitesse**.

| | 3PL en Chine | 3PL en France |
|---|---|---|
| Délai client | **3-5 j** au mieux, plafond conseillé **10 j** traitement compris | 1-3 j, parfois le lendemain |
| Transit à financer | **aucun** | le transport international, ~55 j par bateau (chiffre conjoncturel, détour Suez) |
| Cash immobilisé | un cycle de production | **deux mois de stock d'un coup** |
| Cadence de réappro | production relancée toutes les 2 semaines | rythmée par le transit |
| Argument site | — | « stock en France » : trust et conversion |
| Recommandé | **au démarrage** | quand on scale |

Le motif est explicite : depuis la France, « vous sortez beaucoup plus de cash d'un coup, vous pouvez moins investir dans vos ads, vous vous développez moins vite ».

**Trois points de contrôle sur un 3PL**, dans l'ordre :

1. ⭐ **Il branche une application, il ne travaille pas par fichier Excel** — il voit les commandes en direct, les traite automatiquement et **remonte le numéro de suivi dans Shopify**.
2. **Il fonctionne en compte prépayé (« top-up »)** : on approvisionne d'avance, il prélève à chaque expédition et alerte quand le solde baisse. ⚠️ **Solde à zéro = commandes non expédiées.** Certains avancent les frais et facturent en fin de semaine, ce qui améliore encore la trésorerie.
3. **Il est proche de l'usine** — transit interne court, frais de pick-up plus bas. La contrainte cède devant la région de production : si le produit se fait à Ningbo, on cherche un 3PL près de Ningbo.

**Choisir un transitaire** — la méthode diffère de celle des usines, parce que la comparaison y est gratuite :

- ⭐ **Spécialisés par mode ET par destination** (mer vers l'Europe, air vers l'Amérique…). Le spécialiste du couple exact donne de meilleurs prix qu'un généraliste.
- Grille : **> 10 ans**, plusieurs dizaines d'employés, **implanté dans la région des usines**, **dispose d'un entrepôt**, habitué à la destination visée.
- ⭐ **En contacter plus de 10 et demander des dizaines de cotations** — contrairement aux usines où l'on s'arrête à trois après samples. Puis **en garder plusieurs actifs** : les prix bougent, et plusieurs relations donnent une force de négociation.
- ⭐ **L'entrepôt sert la consolidation.** Trois usines qui expédient chacune leurs samples = **trois expéditions payées, trois attentes**. Regrouper chez le transitaire = un colis, un prix. Expédier via l'usine coûte toujours plus cher que via le transitaire.

**La cotation se demande deux fois** : une première **approximative, avant tout achat**, pour calculer la marge — « beaucoup oublient le shipping, achètent du stock et se rendent compte après » — puis une seconde à la commande réelle. Elle exige une **packing list** fournie par l'usine : détail de la commande, **dimensions et poids des cartons, poids volumique, adresse de pick-up**. Sans elle, aucun transitaire ne peut chiffrer.

⛔ **Un point du corpus est écarté par le gate** : la source évoque des « astuces pour éviter que le client sache que ça vient de Chine ». Dissimuler l'origine de l'expédition contredit `00_CERVEAU_MERE/04_Conformité HALAL` § 6 et `01_Constantes_Operateur` § 2. **On donne un numéro de suivi lisible parce que c'est un bon service, jamais pour masquer quoi que ce soit.** Le « stock en France » affiché suit la même règle : légitime tant qu'il est vrai, allégation fausse dès qu'une partie du catalogue part encore de Chine.

Sources et divergences : `wiki/concepts/3PL`, `wiki/concepts/Transitaire`, `wiki/concepts/Incoterm`.

## B4. Suivi des échantillons

| # | Produit | Fournisseur | Commandé le | Payé | Reçu le | **Délai réel (j)** | Conforme aux specs ? | Écarts constatés | Photos/vidéos prises | Décision |
|---|---|---|---|---|---|---|---|---|---|---|
| `<1>` | `<>` | `<>` | `<YYYY-MM-DD>` | `<montant>` | `<YYYY-MM-DD>` | `<n>` | oui / non | `<poids réel, matière, finition, coloris>` | oui / non | garder / re-sourcer / arrêt |

Contrôles minimaux à l'arrivée : peser, mesurer, ouvrir, manipuler, comparer au devis, photographier tel quel. **Les mesures relevées ici deviennent les specs publiées** — elles ne s'arrondissent pas vers le haut.

## B5. Registre des incidents

| Date | Fournisseur / transitaire | Incident | Impact (commandes, jours, €) | Réaction du fournisseur | Résolution | Conséquence sur le délai affiché |
|---|---|---|---|---|---|---|
| `<YYYY-MM-DD>` | `<>` | `<retard, casse, non-conformité, rupture>` | `<>` | `<>` | `<>` | `<délai relevé de n j / inchangé>` |

Un incident non écrit se répète. Trois incidents de même nature = re-sourcing, pas une quatrième chance.

## B6. Fiche de décision « délai affiché en boutique »

```yaml
produit:              <nom>
envois_mesures:       <n>            # 0 = aucune décision possible
delai_reel_median:    <n j>
delai_reel_pire_cas:  <n j>
marge_securite:       <n j>          # jours fériés, pointe saisonnière, douane
DELAI_AFFICHE:        <n j>          # pire cas + marge, arrondi vers le haut
conforme_30j:         oui | non      # non → veto, remonter au hub
mention_boutique:     "<phrase exacte affichée au client>"
transparence:         "<mention sur-commande / fabrication après achat, si applicable>"
revu_le:              <YYYY-MM-DD>
```

La `mention_boutique` écrite ici est celle qui sera reprise telle quelle dans les pages de la boutique. Si elle change, c'est **ici** qu'elle change d'abord.

---

## Anti-patterns

1. **Reprendre le délai annoncé par le fournisseur** dans la boutique. C'est une promesse commerciale, pas une mesure.
2. **Afficher la moyenne des délais.** Un client sur deux sera déçu, et la promesse sera fausse pour lui.
3. **Commander un échantillon par un mode d'expédition plus rapide que la production.** On mesure alors un délai qui n'existera jamais en réel.
4. **Publier les specs du fournisseur sans les avoir vérifiées.** Poids, dimensions et matière se mesurent soi-même.
5. **Réutiliser le pack visuel du fournisseur** sans contrôle : visages, femmes à l'image, marques tierces, produits retouchés — non conformes.
6. **Négocier sur un canal non archivé.** Sans trace écrite, aucun recours en cas de litige.
7. **Laisser une case du tableau des délais vide en la comblant de mémoire.** Une case inventée ici devient un mensonge publié en boutique.
8. **N'avoir aucun plan B.** Un fournisseur unique sur un produit héros est un point de rupture unique.
9. **Ne remesurer jamais.** Les délais dérivent (saison, douane, transport) ; un délai affiché se re-vérifie.

## Definition of done

- [ ] Une fiche B1 par fournisseur envisagé, avec prix par palier **datés** et MOQ par variante.
- [ ] Au moins un échantillon commandé, payé et reçu dans les conditions réelles d'expédition (B4).
- [ ] Specs mesurées soi-même et comparées aux specs annoncées ; écarts écrits.
- [ ] Tableau des délais B1 rempli sur au moins un envoi complet ; médian et pire cas calculés.
- [ ] Fiche B6 remplie : délai affiché dérivé du **pire cas + marge**, conformité ≤ 30 j tranchée, mention boutique rédigée.
- [ ] Options logistiques B3 renseignées avec **délais constatés** et traitement douane/TVA import.
- [ ] Signaux d'alerte de la §A4 passés en revue ; aucun signal grave ouvert.
- [ ] Production visuelle propre budgétée (produit seul / mains / macro), visuels fournisseur non conformes écartés.
- [ ] Plan B identifié, ou risque de fournisseur unique écrit dans le verdict.
- [ ] Nombre de références sourçables compté et daté, comparé au seuil de **15 références** — fournisseur et palier de commande inscrits (A2 bis).
- [ ] **Si passage en stock, volet logistique (B3 bis)** : implantation du 3PL tranchée avec son motif de trésorerie · 3PL vérifié sur les trois points (application connectée, compte prépayé, proximité usine) · au moins 10 transitaires comparés · packing list obtenue et cotation demandée **avant** l'achat.
- [ ] **Si passage en stock (A5)** : payment terms obtenus et datés · contrôle qualité tiers commandé **avant** le versement du solde · PI validée avant l'acompte, PO signée et tamponnée avec ses clauses, CI archivée · sample de référence déposé chez le tiers avec sa date de renouvellement.
- [ ] Verdict fournisseur écrit et reporté dans la fiche de validation du hub.
