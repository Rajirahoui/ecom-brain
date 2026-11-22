---
type: gabarit
title: Constantes opérateur — ce qui est vrai de Raji, pas d'une marque
cerveau: MERE
updated: 2026-09-07
tags: [operateur, legal, refus, constantes, conformite]
---

# 🪪 Constantes opérateur

> **Mission.** Fixer ce qui ne change **jamais**, quelle que soit la marque du store : l'entité juridique qui édite, les refus non négociables, les planchers légaux et de service. Aucun autre cerveau ne redéfinit ces champs — ils les consomment.
> **Entrées** : documents légaux réels (immatriculation, TVA), arbitrages déjà rendus par Raji.
> **Sorties** : mentions légales, CGV et politique de confidentialité de **chaque** store ; refus opposables à toute niche. Contrôle final : [[00_CERVEAU_MERE/05_SHIP GATE]] § Brand.
> **Hub du cerveau** : [[00_CERVEAU_MERE/00_Orchestrateur]].

---

> [!important] Modèle retenu : **une marque par niche**
> Chaque store porte son propre nom, sa propre mission, ses propres valeurs, son propre positionnement et sa propre voix. Ces éléments **ne vivent pas ici** : ils sont construits par le cerveau CRÉATION et se posent dans le `BRIEF NICHE` § 0.
> Ce fichier ne garde que la couche en dessous — l'opérateur. Même société derrière tous les stores, mêmes refus, mêmes planchers.
>
> **Test d'appartenance à ce fichier** : une ligne n'y entre que si sa violation sur **un seul** store constitue un problème sur **tous**. Sinon, elle relève du BRIEF de la niche.

## 0. MÉTHODE — comment remplir ce fichier

### a. Règle de remplissage

Ce fichier contient des **données de Raji**, pas des hypothèses. Un champ inconnu reste marqué `À REMPLIR` : un champ inventé contamine tous les stores en aval (les mentions légales, les CGV et les factures citeront une entité fausse). Aucune valeur ne se déduit d'un modèle générique.

### b. Où trouver l'information

| Champ à remplir | Source réelle | Qui tranche | Si la source manque |
|---|---|---|---|
| Raison sociale, forme juridique, SIREN/SIRET, TVA intracom, adresse de l'éditeur | extrait d'immatriculation, avis INSEE, espace pro | administratif, aucune interprétation | bloquant : pas de mentions légales conformes → pas de live |
| Hébergeur, directeur de la publication, contact client, responsable RGPD | contrat Shopify, décision Raji | Raji | bloquant pour les mentions légales |
| Refus propres | arbitrages déjà rendus — un produit refusé, une pratique écartée | Raji | les refus déjà remplis (§2) ne se négocient pas |
| Planchers de service (délai, retour, garantie) | ce que le fournisseur tient **réellement** aujourd'hui | contrainte fournisseur, jamais envie marketing | plancher non tenable = plancher interdit |

### c. Cadence de mise à jour

Relecture à chaque nouvelle niche (les constantes doivent tenir sans réécriture), révision de fond une fois par trimestre ou après tout arbitrage qui contredit une ligne existante. Toute modification met à jour `updated` en frontmatter — les stores déjà en ligne appliquent l'ancienne version tant qu'ils ne sont pas repassés.

---

## 1. État civil de l'éditeur

Une seule entité juridique, quel que soit le nombre de marques.

| Champ | Valeur | Statut |
|---|---|---|
| Modèle de marque | **une marque par niche** — décision arrêtée le 2026-08-11 | acté |
| Raison sociale (éditeur) | **aucune** : l'exploitant est **Reda Tahraoui**, entreprise en personne physique. Les stores portent des noms commerciaux (Estrora…), pas des raisons sociales | rempli le 2026-11-22 |
| Forme juridique | **entreprise en personne physique (indépendant), inscrite à la BCE**. Avant : particulier sans immatriculation (constaté le 2026-09-07) | rempli le 2026-11-22 |
| SIREN / SIRET | sans objet : l'entité est belge, la BCE délivre un numéro d'entreprise, pas un SIRET | sans objet |
| Numéro d'entreprise BCE | **1045.394.833** (donné par Raji le 2026-11-22, chiffre de contrôle modulo 97 vérifié) | rempli le 2026-11-22 |
| TVA intracommunautaire | **BE 1045.394.833** (donné par Raji le 2026-11-22). **Régime normal**, statut étudiant indépendant (confirmé par Raji le 2026-11-22) : pas de mention de franchise. Prix toujours affichés TTC, aucune TVA ajoutée au panier (`taxesIncluded: true` sur le-sac-chat). La TVA due est donc **incluse** dans le prix : 21/121 du prix de vente en Belgique, à compter dans la marge | rempli le 2026-11-22 |
| Adresse de l'éditeur (mentions légales) | Rue des Eburons 66, Boîte 01, 4000 Liège, Belgique | confirmé le 2026-09-07 |
| Directeur de la publication | Reda Tahraoui | confirmé le 2026-09-07 |
| Email de contact client | **une adresse par store** (`contact@<domaine>`), pas une constante opérateur — elle vit dans le `BRIEF NICHE` | par store |
| Téléphone du service client | 0467079575 (format international `+32467079575`) | confirmé le 2026-09-07 |
| Horaires du service client | du lundi au vendredi, de 9h à 18h — **valeur à recopier à l'identique en pied de page et en page contact** | confirmé le 2026-09-07 |
| Hébergeur (mentions légales) | Shopify Inc., 151 O'Connor Street Ground Floor, Ottawa, Ontario, K2P 2L8, Canada — tél. 1-888-746-7439 | rempli |
| Délégué / responsable RGPD | Reda Tahraoui | confirmé le 2026-09-07 |

> [!warning] Ces champs alimentent les mentions légales, les CGV et la politique de confidentialité de **chaque** store. Ils se recopient, ils ne se réécrivent pas store par store.

> [!success] Levé le 2026-11-22
> Raji est inscrit à la BCE : numéro d'entreprise 1045.394.833, TVA BE 1045.394.833. Le constat ci-dessous reste pour l'historique. Le-sac-chat porte les deux numéros depuis le 2026-11-22 (coordonnées, mentions légales, conditions de service, politique de retour). Estrora, Tildane et Le Tabouret de Bar ne les portent pas encore.

> [!danger] Constat du 2026-09-07 — l'opérateur n'est pas immatriculé
> Raji vend depuis la Belgique et vise le marché français, **en tant que particulier, sans numéro d'entreprise ni numéro de TVA**.
>
> Ce n'est pas un champ manquant parmi d'autres, c'est une condition d'exercice :
> - **Belgique** — toute activité commerciale habituelle impose une inscription à la Banque-Carrefour des Entreprises (BCE) et un numéro d'entreprise, obtenus via un guichet d'entreprises agréé.
> - **France** — l'article 6-III de la LCEN et l'article L111-1 du Code de la consommation imposent au vendeur professionnel d'afficher son identité et son numéro d'immatriculation. Une boutique qui vend de façon répétée à des consommateurs français est un vendeur professionnel, quelle que soit l'étiquette qu'elle se donne.
> - **Paiements** — Shopify Payments et Stripe demandent l'identité du bénéficiaire ; sans entité, l'encaissement ne s'ouvre pas.
> - **TVA** — au-delà de 10 000 € de ventes B2C annuelles vers d'autres États membres, la TVA du pays du client s'applique et se déclare via le guichet OSS. En dessous, c'est la TVA belge.
>
> Conséquence directe sur le pipeline : **tout le travail amont reste faisable** (niche, persona, offre, blueprint, copy, build en `DRAFT`), et c'est bien ce qui a été fait sur `sduiz1-1g`. Le passage en `ACTIVE` est verrouillé jusqu'à immatriculation.

> [!danger] Bloquant de publication
> Tant que ce tableau porte un `À REMPLIR` sur les lignes légales, **aucun store ne passe live**. Le travail amont (niche, persona, offre, blueprint, copy, build en `DRAFT`) reste entièrement faisable — c'est le passage en `ACTIVE` qui est verrouillé.

## 2. Ce que l'opérateur refuse de faire

Vrai sur tous les stores, toutes les marques, toutes les niches. Colonnes remplies pour les refus issus du gate ; les lignes `<…>` sont les refus propres à Raji.

| Pratique refusée | Motif | Alternative licite appliquée |
|---|---|---|
| Faux avis, notes ou témoignages | mensonge | garantie réelle, démonstration produit honnête, transparence sur l'absence d'avis |
| Compteur d'urgence ou de rareté non adossé à un fait | mensonge | promotion à date de fin réelle et tenue, stock réellement limité annoncé tel quel |
| Prix barré n'ayant jamais été pratiqué | mensonge + pratique commerciale trompeuse (droit conso EU) | prix barré uniquement s'il a réellement été appliqué, avec la période d'application |
| Délai annoncé non tenu | mensonge | ne pas référencer le produit tant que le fournisseur ne tient pas le délai |
| Contrefaçon, « inspiré de », logo imité | illégal | sourcing sans marque tierce |
| Allégation santé ou financière non étayée | interdit par les politiques Meta/Google et par le droit conso | bénéfice d'usage descriptif et vérifiable |
| `<refus propre à Raji>` | `<…>` | `<…>` |

> [!note] Un refus ne se négocie pas au motif d'un test de conversion
> Les lignes issues du gate ne sont pas des bonnes pratiques optionnelles. Un A/B test qui montre qu'un compteur faux convertit mieux ne rouvre pas la discussion.

## 2 bis. Plateformes — trois axes qu'il ne faut pas confondre

> [!important] Correction du 2026-08-12
> Une première version de cette section rangeait sous un même « refusé » des choses de nature très différente. C'était faux. **Une règle de plateforme n'est pas une règle morale**, et la protection d'une activité contre une sanction injustifiée n'est pas une tromperie.

### Le point de départ : l'asymétrie est réelle

L'application des règles publicitaires est **automatisée**. Les faux positifs sont fréquents, le recours est souvent inexistant ou traité par un automate, et une boutique parfaitement conforme peut perdre son compte **sans motif réel et sans préavis**. C'est un fait d'exploitation, pas une plainte.

Conséquence directe : **se prémunir contre une sanction arbitraire est de la continuité d'activité**, pas du contournement. Un opérateur qui prépare des accès de secours ne prépare pas une fraude, il prépare une panne.

### Les trois axes

| Axe | Nature | Qui tranche |
|---|---|---|
| **1. Envers le client** | vérité de ce qui est affiché et promis | **veto du gate** — non négociable, §2 |
| **2. Bien d'autrui** | contenu, visuels, textes, marques de tiers | **refusé** — indépendant de toute plateforme |
| **3. Envers la plateforme** | relation **contractuelle** | **arbitrage de risque — décision de Raji** |

Confondre les trois est ce qui produit soit du laxisme, soit de la rigidité inutile.

### Axe 2 — le bien d'autrui

Refusé, et le motif n'a rien à voir avec la détection : **reprendre la vidéo, les visuels ou les textes d'un concurrent reste la reprise du travail d'un autre**, que la plateforme s'en aperçoive ou non.

C'est pour ça que le « filtre anti-duplication » recommandé par certaines sources est refusé ici — non pas parce qu'il trompe Meta, mais parce qu'il n'existe que pour rendre réutilisable **un contenu qui ne nous appartient pas**. Appliquer le filtre qu'on veut sur **sa propre** vidéo ne pose évidemment aucun problème.

S'inspirer d'un **format**, d'un angle, d'une structure qui marche : légitime, et c'est même la bonne méthode.

### Axe 3 — ce qui relève du risque, pas de l'interdit

| Pratique | Statut | Ce qu'il faut savoir |
|---|---|---|
| **Proxy / VPN** | libre | ne ment à personne. Outil de travail courant |
| **Comptes et accès de secours**, administrateurs multiples | **recommandé** | c'est la réponse rationnelle à une sanction arbitraire |
| **Structure multi-comptes / multi-entités** | libre | organisation d'entreprise ordinaire |
| **Agence ou partenaire** | libre | — |
| **Chauffer un compte neuf** | libre | un compte réellement utilisé *est* un compte réel |
| **BM loué ou acheté** | **risque à assumer** | on opère sur l'identité d'un tiers : si le compte tombe, tout ce qui est dessus tombe, et la responsabilité contractuelle et fiscale devient trouble. Ce n'est pas un interdit moral, c'est une dépendance qu'on choisit en connaissance de cause |
| **Rouvrir après une suspension** | **risque à assumer** | violation d'une clause contractuelle. Le coût n'est pas moral, il est pratique : détection, perte du domaine, perte du pixel et de l'historique |
| **Plusieurs boutiques à soi occupant la même SERP en concurrents apparents** | **risque à assumer** | la sanction est algorithmique et groupée : une empreinte commune détectée déclasse le réseau entier d'un coup, pas un site à la fois. À ne pas confondre avec la détention défensive des variantes de son mot-clé (`.com`, `.fr`, avec et sans tirets) : tant qu'un seul site est exploité, il n'y a ni pari ni question |

**Ce qui bascule sur l'axe 1** : le *cloaking* — montrer une page à la plateforme et une autre à l'acheteur. Ce n'est pas un arbitrage de risque, parce que **l'acheteur** est trompé. Veto.

> [!check] Décision du 2026-08-15 — saturer une SERP avec ses propres boutiques relève de l'axe 3
> Exploiter plusieurs boutiques qui apparaissent comme concurrentes sur un même mot-clé est **autorisé**, en risque assumé et documenté : ce que l'opérateur met en jeu est son classement et son réseau, pas la vérité due à l'acheteur. Raji porte ce risque en connaissance de cause. La qualification en axe 1 que porte la page `wiki/concepts/PBN` n'est pas retenue : une page de connaissance enregistre ce qu'une source affirme, elle ne qualifie pas les axes — c'est ce §2 bis qui le fait, et il tranche ici. Deux conditions déjà écrites ailleurs dans ce fichier s'appliquent au réseau sans rien ajouter, et ne se négocient sur aucune boutique : chacune dit la vérité sur ce qu'elle vend, ce qu'elle facture et ce qu'elle livre (§2, vérité) ; aucune preuve ne circule d'une boutique à l'autre, un avis appartenant à la boutique qui l'a reçu (§3, zéro avis fabriqué). Comme tout pari d'axe 3, celui-ci s'écrit dans le dossier de la niche avec ce qu'on perd le jour où il tombe. Sources et divergences : `wiki/concepts/PBN`.
>
> **Déduction, pas encore règle — à confirmer par Raji.** Un troisième cas se pose et n'a pas été tranché : une boutique du réseau qui se présenterait comme comparateur, banc d'essai ou avis indépendant sur les autres. Rien dans le §2 ne l'interdit aujourd'hui, et la ranger d'office en axe 1 serait une extension du veto décidée sans arbitrage. Elle reste donc ouverte : tant qu'elle n'est pas tranchée, on ne monte pas ce montage, et on ne l'interdit pas non plus au nom du gate.

### Ce que le vault attend concrètement

1. **Prévoir la panne plutôt que l'espérer absente.** Accès de secours, domaine et pixel détenus en propre, sauvegarde des créas et des audiences exportables, canal d'acquisition secondaire. C'est ce qui rend un bannissement survivable.
2. **Ne jamais faire dépendre la conformité client de la tolérance d'une plateforme.** On n'écrit pas une promesse vraie parce que Meta le vérifie, on l'écrit parce que c'est la règle.
3. **Documenter les paris.** Un BM loué ou une réouverture se notent dans le dossier de la niche avec la raison et ce qu'on perd si ça tombe. Un risque assumé est un risque écrit.

> [!note] Ce que ce fichier ne tranche pas
> Ce fichier sépare ce qui trompe un client (veto), ce qui prend le bien d'un tiers (refusé), et ce qui est un **arbitrage commercial** entre le coût d'une contrainte et le risque d'une sanction.

## 3. Planchers de service

Ce sont des **planchers**, pas des promesses. La promesse d'une marque se formule par niche et ne peut jamais descendre sous ces lignes.

| Plancher | Valeur | Ce qui le rend tenable |
|---|---|---|
| Délai de livraison | délai réel, annoncé avant achat et tenu | délai **constaté sur une commande test**, jamais délai annoncé par le fournisseur seul |
| Prix | **TTC** affiché, frais de port annoncés avant le checkout | obligation FR/EU + [[00_CERVEAU_MERE/05_SHIP GATE]] § CRO |
| Retour | rétractation **14 jours** (droit conso EU) | politique de retour réellement appliquée : délai, procédure, qui paie, délai de remboursement |
| Transparence dropshipping | fonctionnement expliqué avant achat | **mêmes emplacements** sur tous les stores, formulation propre à chacun — l'identité littérale vaut à l'intérieur d'un store, la variation est exigée entre stores (`01_CERVEAU_INTENTION_ET_VEILLE/Referencement_Semantique/Netlinking_et_Autorite.md` § 4) |
| Preuve admise | garantie réelle · badges de paiement réels · avis réels quand ils existent · démonstration honnête du produit, photo comprise · chiffre mesuré sur nos propres données et traçable jusqu'au relevé · spécification fournisseur citée avec sa référence · texte réglementaire cité avec son article — rien hors de cette liste | contrôlé en fiche produit |
| Paiement du fournisseur | **différé autorisé** (arbitrage Raji du 2026-08-27) : acompte puis solde, jusqu'à 100 % à 60 jours après réception du stock. C'est une transaction d'**achat**, distincte de la vente | l'échéance négociée se tient à la date convenue ; le retard délibéré n'est pas couvert par cette ouverture. Escalier et chaîne documentaire : `04_CERVEAU_NICHE_ET_SOURCING/Sourcing_et_Fournisseurs/Contacts_Agents_et_Logistique.md` § A5 |
| Conformité produit (CE & co) | **le vendeur français est l'importateur, donc le responsable** — blessure client, arrêt en douane. Catégorie à marquage (électrique, électronique, jouets, EPI) : rapport de test d'un **laboratoire accrédité** exigé, vérifié sur trois points (référence exacte, date récente, organisme reconnu) — le logo CE d'une fiche AliExpress ne prouve rien. **La conformité ne s'arrête pas au produit** : le **packaging**, la **notice** et les **mentions obligatoires** relèvent de la même exposition (blocage en douane, inspection) et varient par pays de vente — se renseigner auprès de l'usine si elle vend déjà sur le marché visé, du transitaire, ou des services de l'État. Distinguer les certifications **obligatoires** par catégorie (électronique → CE et ROHS, batteries → MSDS) des **bonus de confiance** non obligatoires (OEKO-TEX sur le textile), ces derniers n'étant affichables **que s'ils sont réellement détenus** — sinon c'est une preuve invérifiable au sens du § 3 | **vérification documentaire AVANT sourcing** (critère d'intake, grille NICHE § 5) ; le SHIP GATE revérifie avant publication. Afficher une conformité non documentée = description fausse |
| Ce qu'on ne promet jamais | résultat individuel, effet santé, gain financier, délai plus court que le délai constaté | règles Meta/Google sur allégations santé et finance |

> [!check] Décision du 2026-08-15 — le retour est dû, l'échange est une facilité, la page est unique
> Les 14 jours de rétractation sont un droit de l'acheteur : aucun store ne les présente comme un geste commercial ni ne les met en avant comme un avantage concurrentiel. L'échange, lui, est une facilité que le store accorde ou refuse — refusable, à condition de l'écrire tel quel plutôt que de le laisser deviner. Les deux vivent sur une seule page « Conditions de retour », à URL stable, rédigée **avant** l'ouverture du compte publicitaire puisque son adresse est demandée à la configuration, et recopiée à l'identique dans la déclaration Merchant Center : même règle d'identité et même sanction que pour le délai de livraison. Cinq points ne sont tranchés par aucune source du vault et se vérifient contre le texte en vigueur avant toute publication — le point de départ du délai et le formalisme de son exercice, la répartition des frais de retour, le délai de remboursement à la charge du vendeur, les exceptions par catégorie de produit, et **ce que le vendeur encourt s'il n'a pas informé l'acheteur de ce droit avant la commande**, qui est de loin l'exposition la plus lourde des cinq et la plus facile à oublier puisqu'elle ne se voit pas tant que personne ne réclame. Tant qu'un de ces points n'est pas vérifié, la page n'écrit rien dessus : un silence est réparable, une affirmation fausse sur un droit ne l'est pas. Sources et divergences : `wiki/concepts/Rétractation 14 jours`.

> [!danger] Dropshipping — le piège du délai
> Le modèle retenu est le dropshipping : le fournisseur expédie. Le délai réel n'est donc **pas** connu tant qu'une commande test n'a pas été passée et reçue. Un produit dont le délai n'est pas `vérifié` au sens de [[00_CERVEAU_MERE/02_Catalogue_Produits]] ne part ni en fiche produit, ni en flux Merchant Center.

## 4. Constantes exécutables sur chaque store

La colonne « conséquence opérationnelle » est ce que chaque store exécute sans re-décider.

| Constante | Conséquence opérationnelle | Vérifiée par |
|---|---|---|
| Ordre d'arbitrage Brand > CRO > SEO > Perf | un conflit se tranche par le plus haut, sans négociation | [[00_CERVEAU_MERE/00_Orchestrateur]] § arbitrage |
| Vérité de chaque chiffre affiché | tout chiffre publié trace vers une source réelle (fournisseur, commande, analytics) | [[00_CERVEAU_MERE/05_SHIP GATE]] |
| Absence de pression fabriquée | zéro compteur artificiel, zéro rareté non vérifiée, zéro prix barré fictif | idem |
| Délai annoncé | **mêmes emplacements** sur tous les stores : dans un store, le délai s'écrit une fois et se recopie au mot près partout où il en est question ; d'un store à l'autre, la formulation varie, hygiène d'empreinte (`01_CERVEAU_INTENTION_ET_VEILLE/Referencement_Semantique/Netlinking_et_Autorite.md` § 4) | idem |
| Socle légal FR/EU | mentions légales, CGV, rétractation 14 j, politique de confidentialité RGPD, bannière cookies conforme, prix TTC | [[00_CERVEAU_MERE/05_SHIP GATE]] § Brand |
| Identité de l'éditeur §1 | mêmes coordonnées légales sur tous les stores | pages légales |
| Qualité de preuve admise | garantie réelle · badges de paiement réels · avis réels quand ils existent · démonstration honnête du produit, photo comprise · chiffre mesuré sur nos propres données et traçable jusqu'au relevé · spécification fournisseur citée avec sa référence · texte réglementaire cité avec son article — rien hors de cette liste ; toute preuve documentaire d'un tiers porte sa référence à côté de l'affirmation | fiche produit |

## 5. Ce qui se décide par niche — hors périmètre de ce fichier

| Élément variable | Où il est décidé |
|---|---|
| Nom de la marque, domaine, logo | `BRIEF NICHE` § 0, via le cerveau CRÉATION |
| Mission, raison d'être de la marque | `BRIEF NICHE` § 0 |
| Valeurs de la marque, positionnement | `BRIEF NICHE` § 0 |
| Tonalité de voix, mots signature, mots bannis | `BRIEF NICHE` § 0 puis `Charte_Editoriale` de la niche |
| Formulation de la promesse client | `BRIEF NICHE` § 0 — sous les planchers §3 ci-dessus |
| Persona, douleurs, objections, vocabulaire exact | `BRIEF NICHE` § 1 |
| Angle marketing, awareness, sophistication | `BRIEF NICHE` § 2-3 |
| Prix, bundle, garantie chiffrée, mécanisme de promotion | `BRIEF NICHE` § 4 |
| Direction artistique, palette, typographie | `BRIEF NICHE` § 7 puis blueprint du store |
| Canaux d'acquisition et budget | plan de lancement de la niche |

Ce fichier ne recopie aucun de ces éléments.

## 6. Anti-patterns

1. **Remonter une décision de marque ici** — mission, valeurs ou ton écrits dans ce fichier « parce que ça vaudra sûrement pour les prochains stores ». Avec une marque par niche, c'est faux par construction, et ça contamine la niche suivante.
2. **Entité inventée pour combler un vide** — une raison sociale ou un SIREN de remplissage rend les mentions légales fausses. Un champ vide est un état valide.
3. **Refus repris comme « bonne pratique » optionnelle** — les refus du §2 ne se négocient pas.
4. **Plancher confondu avec promesse** — annoncer un délai large par commodité, alors que le fournisseur livre en 12. Le plancher borne, il ne fixe pas.
5. **Délai déclaré au lieu de constaté** — reprendre le délai annoncé par le fournisseur sans commande test. C'est le défaut n°1 du dropshipping et il se paie en suspension Merchant Center et en manquement au gate.
6. **Mise à jour silencieuse** — modifier un refus ou un plancher sans toucher `updated`, alors que les stores en ligne appliquent l'ancienne version.

## 7. Definition of done

- [ ] §1 complet — les mentions légales de n'importe quel store peuvent être générées à partir de ce seul tableau.
- [ ] §2 : refus du §2 conservés intacts, refus propres à Raji ajoutés avec leur alternative licite.
- [ ] §3 : chaque plancher adossé à un fait fournisseur ou logistique, délai constaté sur commande test.
- [ ] §4 : chaque ligne passe le test d'appartenance (violation sur un store = problème sur tous).
- [ ] Aucun champ `À REMPLIR` restant, ou liste des manques explicitement assumée en tête de session.
- [ ] `updated` en frontmatter à la date de la dernière modification réelle.
