---
type: methode
title: Rédaction d'annonces Search (titres, descriptions, composants)
cerveau: INTENTION
updated: 2026-09-17
tags: [google-ads, annonce-responsive, copywriting, epinglage, composant-promotion]
---

# ✍️ Rédaction d'annonces Search

> [!abstract] Mission
> **Composer** les éléments d'une annonce responsive : quoi écrire, dans quel axe, à quelle position, et ce qu'on a le droit d'affirmer quand la boutique est neuve. Le cerveau savait déjà **vérifier** une annonce et **piloter** une campagne. Il ne savait pas en écrire une.
>
> **Entrées** : la carte de mots-clés (une annonce se rédige depuis la requête, pas depuis le produit) · le `BRIEF NICHE` § 1 à 3 pour les objections et le vocabulaire exact, § 4 pour l'offre, § 6 pour la preuve disponible · les données fournisseur réelles (fiche technique, délais constatés) · la page cible construite.
> **Sortie** : `Niches/<niche>/Annonces Google Ads.md`, une fiche par groupe d'annonces avec les titres, leur axe, leur statut d'épinglage, les descriptions, et la source de chaque affirmation chiffrée.
> **Cerveau de rattachement** : [[01_CERVEAU_INTENTION_ET_VEILLE/00_Cerveau INTENTION|Cerveau INTENTION & VEILLE]].

> [!danger] Ce fichier ne rejoue pas la conformité
> La grille de ce qu'une annonce a le droit de dire vit dans [[01_CERVEAU_INTENTION_ET_VEILLE/Google_Ads_Search_PMax/Structures_Campagnes_Google|Structures de campagnes Google]] § 7, et le veto est celui de `00_CERVEAU_MERE/04_Conformité HALAL`. Ici on compose, en supposant ce gate déjà lu. Et rien ne s'écrit avant le SHIP GATE : une annonce qui pointe vers une page non validée est du budget brûlé deux fois.

Origine : `wiki/sources/2026-09-17-guide-annonces-astra-ecom-durability`, méthode retenue, mécanique d'épinglage écartée (§ 2 ci-dessous). Spécifications de la régie vérifiées le 2026-09-17 au centre d'aide officiel.

---

## 1. Le cadre imposé par la régie

Tout ce qui suit se compose **dans** ces limites. Les connaître évite de produire dix descriptions pour quatre emplacements.

| Élément | Nombre | Longueur | Garanti à l'affichage |
|---|---|---|---|
| Titre | 3 minimum, **15 maximum** | 30 caractères | position 1 et position 2 : **oui** · position 3 : **non** |
| Description | 2 minimum, **4 maximum** | 90 caractères | description 1 : **oui** · description 2 : **non** |
| Chemin d'affichage | 2 champs | 15 caractères chacun | |

Trois conséquences qu'on oublie systématiquement :

1. **La position 3 n'existe pas toujours.** L'argument le plus travaillé ne peut pas vivre uniquement là.
2. **Quatre descriptions, pas dix.** Un assistant qui en produit dix impose une présélection à la main.
3. La régie ne note pas un nombre de titres, elle note une **efficacité**. Elle recommande **au moins deux annonces responsives par groupe**, chacune avec une URL finale distincte.

## 2. L'épinglage : la règle du guide qu'on ne suit pas

La source dit d'épingler le titre d'identification **seul** en position 1. La documentation officielle dit l'inverse, et pour une raison mécanique : un composant épinglé ne s'affiche **qu'**à sa position, aucun autre ne peut y apparaître, et le nombre de combinaisons testables s'effondre. La régie qualifie l'épinglage de « déconseillé pour la plupart des annonceurs ».

**Règle du vault : on épingle par groupe de rotation, jamais à l'unité.**

| Ce qu'on épingle | Combien | Pourquoi |
|---|---|---|
| Titres d'identification (axe A) | **2 ou 3 variantes distinctes**, toutes en position 1 | la première position reste toujours une identification produit, et l'algorithme départage les trois entre elles |
| Une mention obligatoire, si elle existe | 1, en description 1 | seul cas légitime d'épinglage unique : une mention qui doit figurer dans **chaque** annonce |
| Tout le reste | rien | preuve, levée d'objection et bénéfices tournent librement |

Le piège de la combinaison reste entier et il est déjà écrit dans `Structures_Campagnes_Google` § 7 : **si une combinaison possible produit une phrase fausse, c'est l'un des éléments qui ne doit pas exister.** On ne répare pas un composant douteux en l'épinglant ailleurs.

## 3. Les trois axes de titre

L'apport réel de la source n'est pas une formule, c'est une **couverture d'axes**. On ne cherche pas la bonne phrase, on fournit de la matière sur trois registres et on laisse le marché trancher.

### Axe A : identification (le produit est-il le bon ?)

Structure : **produit + caractéristique différenciante**. Le nom du produit d'abord, pour que la personne sache en une seconde qu'elle est au bon endroit. Trois familles de caractéristique :

- **Physique** : étanche, pliable, léger, bois massif.
- **Spécialisation** : spécial moquette, adapté aux grands chats, pour appartement.
- **Bénéfice central** : ce que la personne obtient vraiment (gain de temps, confort, sécurité).

### Axe B : preuve (pourquoi vous croire ?)

C'est l'axe où le guide livre des coquilles vides. **Ce qu'on a le droit d'écrire dépend de l'état réel de la boutique**, et cette table est la traduction du gate sur cet axe précis.

| État de la boutique | Preuve autorisée en titre | Preuve interdite |
|---|---|---|
| Neuve, aucune commande reçue | la **donnée fournisseur vérifiable** (« Charge utile 12 kg », « Pin massif 28 mm »), la **garantie réelle** (« Satisfait ou remboursé 30 j »), le **délai constaté** s'il est court | tout ce qui compte des clients, des avis ou des ventes : la boutique n'en a aucun |
| Avis fournisseur importés tels quels, origine affichée | le **compte réel des avis publiés**, et rien d'autre. Le compteur affiché doit être exactement le nombre publié | présenter ces avis comme des clients de la boutique |
| Commandes et avis propres | preuve sociale chiffrée, à la date du relevé | un chiffre arrondi vers le haut, ou non redaté quand il bouge |

Deux familles demandent une vigilance supplémentaire quel que soit l'état de la boutique. Les **allégations de santé** (« recommandé par des médecins », « élimine 99 % des bactéries ») sont encadrées par les politiques publicitaires et par le droit de la consommation : par défaut on ne les écrit pas. Les **allégations de performance** (« résiste à 120 kg ») sont licites si la fiche technique fournisseur les porte **et** que la page les affiche avec son astérisque d'origine de donnée.

Sur la **promotion**, l'évènement commercial explique pourquoi on fait une remise, il ne fabrique pas le prix de référence. Un pourcentage n'est licite que si le prix antérieur a réellement été pratiqué, et l'annonce doit dire exactement ce que la page affiche, au centime. En pratique, la promotion ne se joue pas dans un titre de 30 caractères : elle se joue au § 5.

### Axe C : levée d'objection (qu'est-ce qui vous retient ?)

Un titre, une objection, détruite frontalement. « Installation en 3 minutes » casse « c'est compliqué ». « Recharge complète en 40 min » casse « c'est long à charger ». La force de l'axe tient entièrement à l'étape qui le précède (§ 4), jamais à l'écriture elle-même.

> [!warning] Ne pas enfermer l'axe C en position 3
> La source assigne un axe par position, donc la levée d'objection en titre 3. Or le titre 3 n'est pas garanti d'affichage. **Les trois axes se répartissent sur les 15 emplacements, ils ne se réduisent pas à trois titres.** La levée d'objection doit exister aussi en position libre, et la meilleure d'entre elles mérite une description.

## 4. Trouver les objections avant d'écrire

Étape séparée, faite en premier, sur des traces écrites. Quatre gisements, par ordre de proximité au marché :

1. **Le `BRIEF NICHE` § 3.** Les objections y sont déjà consignées avec le vocabulaire exact du persona. Si elles n'y sont pas, le brief est incomplet et la demande remonte au cerveau CRÉATION, elle ne se comble pas au jugé.
2. **Les avis négatifs** chez les concurrents directs et sur les places de marché. On lit un marché, on ne reprend aucun contenu.
3. **Les questions posées par le moteur** sur la requête cible. Relevé par `_Scripts/paa_google.py`, profil neuf et Chrome visible, le mode invisible rend un captcha.
4. **Les forums et fils de discussion** de la niche.

Chaque objection se classe **émotionnelle ou rationnelle**. La règle utile de la source : l'objection la plus bloquante est souvent émotionnelle avant d'être rationnelle, et c'est celle-là qui mérite le titre, pas la plus facile à traiter.

## 5. Descriptions et composant de promotion

**Les quatre descriptions** se construisent sur trois entrées : les points forts du produit, le **délai de livraison uniquement s'il est court et constaté** (décomposé selon `Merchant_Center_et_Flux_Produit` § 3, jamais un délai global optimiste), et le point de douleur principal des produits concurrents. La description 1 étant la seule garantie, elle porte ce qui doit toujours passer.

**Le composant de promotion** sort la remise des 30 caractères d'un titre et l'affiche sous l'annonce, plus en évidence. Chemin : composants d'annonce, « Autres composants », « Composant de promotion ». Il porte des champs que la source ne cite pas et qui décident de la conformité : occasion, langue, devise, conditions (code promotionnel, montant minimum d'achat), et surtout **dates de promotion**. Ce champ de dates est ce qui rend une promotion datée praticable proprement, donc licite.

Trois règles de fonctionnement à connaître avant de s'appuyer dessus :

- Un composant lié à une occasion doit avoir été **créé ou modifié dans les six mois précédant sa date de début**, sinon il ne diffuse pas.
- Un composant **non modifié depuis six mois est mis en veille automatiquement**.
- Il existe au niveau compte, campagne ou groupe d'annonces : **le plus spécifique écrase les autres**.

Arbitrage de format retenu de la source, sans seuil chiffré publié : sur du panier élevé, afficher le **montant** de la remise. Sur du panier faible, afficher le **pourcentage**.

## 6. Les prompts, et la clause à ajouter à chacun

Les cinq prompts de la source sont utilisables tels quels pour produire de la matière. Aucun ne connaît le gate : chacun prend une clause avant d'être envoyé. Les postures d'auteur qu'ils invoquent (Schwartz, Whitman, Halbert, Kennedy) sont des consignes de registre, elles ne portent aucune règle de véracité.

| Prompt | Clause à ajouter |
|---|---|
| Premiers titres | « Aucun superlatif ni classement. Chaque caractéristique citée doit venir de la fiche technique que je te donne. » |
| Seconds titres | « Interdiction d'inventer un nombre de clients, d'avis, de ventes ou une note. Tu n'utilises que les chiffres de cette liste : [données réelles]. Aucune allégation de santé. » |
| Identification des objections | rien à ajouter, mais **croiser le résultat avec le `BRIEF NICHE` § 3** : une objection que l'assistant invente et que le marché n'exprime nulle part est une objection d'agence |
| Titres anti-objection | « La réponse à l'objection doit être vraie et vérifiable sur la page produit. » |
| Descriptions | « Maximum 90 caractères, pas 60 minimum. Produis-en 6, je n'en garderai que 4. Le délai de livraison ne se cite que s'il figure dans cette ligne : [délai constaté]. » |

Un prompt produit une proposition, jamais une décision : le choix des composants retenus et de leur épinglage s'écrit à la main dans la fiche de sortie.

## 7. Anti-patterns

1. **Épingler un seul titre en position 1.** Fige la tête d'annonce sur un texte unique, supprime le test, dégrade l'efficacité. On épingle deux ou trois variantes, ou rien.
2. **Mettre la levée d'objection uniquement en titre 3.** Position non garantie : l'argument peut ne jamais s'afficher.
3. **Garder les dix descriptions produites par l'assistant.** Quatre emplacements. Le tri est le travail.
4. **Remplir l'axe preuve avec le gabarit de la source.** « Plus de 1000 clients satisfaits » sur une boutique sans commande est un mensonge, quel que soit le succès du format.
5. **Traiter le Q4 comme une justification de prix.** Il justifie le geste commercial, pas le prix de référence.
6. **Mettre la remise dans un titre** alors que le composant de promotion l'affiche mieux, la date, et la rend vérifiable.
7. **Écrire depuis le produit seul.** Tous les prompts de la source prennent les mots-clés en entrée, et c'est leur meilleure idée : l'annonce répond à une requête.
8. **Rédiger avant le SHIP GATE.** Une annonce vers une page non validée coûte deux fois.

## 8. Definition of done

- [ ] Chaque groupe d'annonces porte **au moins deux** annonces responsives, URL finale distincte pour chacune.
- [ ] Les trois axes (identification, preuve, levée d'objection) sont couverts sur les titres, et aucun n'est enfermé en position 3.
- [ ] L'épinglage se limite à **2 ou 3 variantes d'identification** en position 1, plus une mention obligatoire en description 1 si elle existe.
- [ ] Les objections utilisées viennent du `BRIEF NICHE` § 3 ou d'un relevé daté, jamais d'une invention d'assistant.
- [ ] Toute affirmation chiffrée d'un titre ou d'une description a sa **source écrite** dans la fiche de sortie, et la page cible affiche la même chose.
- [ ] Aucune combinaison possible de titres et de descriptions ne produit une phrase fausse.
- [ ] Descriptions : 4 au maximum, 90 caractères au maximum, description 1 porteuse de ce qui doit toujours s'afficher.
- [ ] Délai de livraison cité uniquement s'il est constaté et décomposé.
- [ ] Composant de promotion créé **avec ses dates**, si et seulement si le prix de référence a réellement été pratiqué.
- [ ] Efficacité de chaque annonce relevée, et l'épinglage réexaminé si elle est faible.
