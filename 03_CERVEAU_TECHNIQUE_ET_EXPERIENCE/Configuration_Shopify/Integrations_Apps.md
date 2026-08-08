---
type: methode
title: Intégrations & applications Shopify — politique d'installation
cerveau: TECHNIQUE
updated: 2026-08-08
tags: [shopify, apps, performance, rgpd]
---

# 🧩 Intégrations & applications Shopify

> **Mission** : décider quelles applications ont le droit d'exister sur un store, dans quel ordre les alternatives sont examinées, et comment en sortir proprement.
> **Entrées** : un besoin fonctionnel formulé (issu du blueprint, d'un gate ou d'une demande d'exploitation) + le budget de poids de page.
> **Sortie** : une décision tracée dans `Niches/<niche>/Apps.md` (installer / remplacer par du natif / coder en Liquid / refuser) et, le cas échéant, une app installée dont le coût est mesuré.
> Cerveau : [[03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/00_Cerveau TECHNIQUE]].

---

## 1. Principe — une app est une dette, pas une fonctionnalité

Installer une application prend trente secondes et se paie tous les jours : en millisecondes sur chaque page vue, en euros tous les mois, en dépendance à un éditeur tiers, et en dette de nettoyage le jour où elle part. Le réflexe « il existe sûrement une app pour ça » est le premier ennemi du gate Perf.

Trois règles de cadrage :

1. **Le besoin se formule avant la solution.** « Il faut une app d'avis » n'est pas un besoin ; « rassurer sur la qualité de la matière alors que le store n'a pas encore de clients » en est un, et il a plusieurs réponses possibles dont aucune n'est forcément une app.
2. **Une app non utilisée est pire qu'une app absente** : elle charge son JavaScript même quand personne ne s'en sert.
3. **Zéro app à l'ouverture est un objectif atteignable** pour un store de niche mono-produit ou petit catalogue. Le blueprint part de zéro et justifie chaque ajout, jamais l'inverse.

## 2. Le coût réel d'une application

| Coût | Nature | Comment le constater |
|---|---|---|
| **Poids JavaScript** | chaque app charge ses scripts, souvent sur **toutes** les pages, même celles qui n'utilisent pas la fonctionnalité | mesure avant / après installation (§8), onglet réseau du navigateur |
| **Requêtes tierces** | connexions à des domaines externes : DNS, TLS, latence non maîtrisée | liste des domaines contactés dans l'audit de performance |
| **Blocage du rendu** | script injecté haut dans la page qui retarde la peinture du contenu principal | dégradation du LCP après installation |
| **Décalage visuel** | contenu injecté après coup (widget d'avis, bandeau) qui pousse la mise en page | dégradation du CLS |
| **Abonnement** | mensualité, souvent par paliers de volume ou de commandes | facture Shopify — relever le montant réel affiché, ne jamais l'estimer |
| **Dépendance** | l'éditeur change de tarif, casse une mise à jour, ferme, ou est racheté | risque non mesurable — se traduit en coût de migration |
| **Dette de nettoyage** | code résiduel dans le thème après désinstallation | §10 |
| **Conformité** | l'app devient un sous-traitant de données personnelles à déclarer | §7 |

Le coût qui décide n'est jamais le prix affiché : c'est la somme *poids + dépendance + nettoyage*.

## 3. Échelle de décision — quatre barreaux, dans cet ordre

Aucun barreau ne se saute. Passer au suivant exige d'écrire pourquoi le précédent ne suffit pas.

| # | Barreau | Question | Si oui |
|---|---|---|---|
| **0** | **Besoin réel** | ce besoin est-il porté par un champ du BRIEF ou un critère de gate ? sert-il le persona, ou seulement le confort interne ? | continuer ; sinon **refuser** et noter le refus |
| **1** | **Natif Shopify** | le thème, les réglages, les fonctions de la plateforme ou une application première partie couvrent-ils le besoin ? | **s'arrêter là** — le natif ne coûte ni script tiers ni dette |
| **2** | **Liquid / metafields** | une section, un snippet ou un champ personnalisé résout-il le besoin en quelques dizaines de lignes ? | coder via `shopify-plugin:shopify-liquid`, documenter dans le blueprint |
| **3** | **Application tierce** | le besoin résiste aux trois barreaux et justifie une dette permanente ? | passer la grille d'admission §4 avant d'installer |

Repères utiles au barreau 2 : une bande de réassurance, un comparatif, un guide des tailles, une FAQ dépliante, un badge de garantie, un bloc « composition du produit », un affichage de délai de livraison sont tous du **contenu**, donc du Liquid ou des metafields — jamais des applications. Voir [[03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/design]] §mapping Shopify pour la spécification, et [[03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Configuration_Shopify/Recette build Shopify (MCP)]] pour l'exécution.

## 4. Grille d'admission — à remplir avant toute installation

Une réponse négative sur une ligne marquée **bloquant** interdit l'installation.

| Vérification | Bloquant | Comment vérifier |
|---|---|---|
| Le besoin a échoué aux barreaux 0 à 2, par écrit | oui | note de décision dans `Apps.md` |
| L'app ne repose sur aucun mécanisme interdit (§6) | oui | lecture des fonctionnalités annoncées, captures de l'éditeur |
| L'app utilise les extensions de thème modernes (blocs / intégrations activables) plutôt qu'une injection de code dans le thème | oui | documentation de l'éditeur, page de l'app |
| Le chargement est limité aux pages concernées | non, mais fort | test après installation, page d'accueil incluse |
| Traitement de données personnelles identifié, hébergement et transferts documentés | oui si données personnelles | politique de confidentialité de l'éditeur (§7) |
| Tarif réel relevé (palier applicable au volume prévu, pas le prix d'appel) | oui | grille tarifaire de l'app |
| Une procédure de sortie existe : export des données, désinstallation documentée | oui | documentation de l'éditeur |
| Maintenance visible : mises à jour récentes, support joignable | non, mais fort | page de l'app, journal des versions |
| Impact mesuré avant / après sur une page produit | oui | §8, méthode dans [[03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Design_et_UX/Optimisations_Vitesse_et_Mobile]] |

## 5. Catégories à examiner

Pour chaque catégorie : ce qu'il faut chercher d'abord, et ce qu'il faut vérifier avant d'installer quoi que ce soit. La disponibilité et le nom exact des solutions natives évoluent — **vérifier dans l'admin du store et la documentation officielle avant de conclure**, ne pas se fier à une liste figée.

| Catégorie | Regarder d'abord | À vérifier avant d'installer une app tierce |
|---|---|---|
| **Avis clients** | rien du tout tant qu'il n'y a pas de clients : la preuve se fait par garantie, transparence et qualité des visuels | **interdit** si l'app permet d'importer, générer ou filtrer les avis (§6). Vérifier : avis vérifiés uniquement, aucun avis n'est masqué selon sa note, données exportables, poids du widget, décalage visuel à l'affichage |
| **Email / SMS** | solution d'emailing native de la plateforme pour les premiers envois ; les transactionnels sont déjà natifs | consentement collecté et prouvable (RGPD), désinscription en un clic, hébergement des données, coût par contact au palier réel, pixel de suivi conditionné au consentement |
| **Upsell / cross-sell / bundles** | recommandations natives du thème, produits complémentaires, offre groupée gérée par la plateforme ou par une simple variante | l'app ne doit pas ajouter d'article au panier sans action explicite, ni pré-cocher une option (interdit). Vérifier : injection dans le panier et le checkout, poids, compatibilité avec le thème |
| **Recherche & filtres** | recherche et filtres natifs (application première partie de la plateforme, gratuite) — suffisante en dessous de quelques centaines de références | volume réel du catalogue : au-dessous de ~100 produits, une app de recherche est presque toujours injustifiée. Vérifier le poids du script et le comportement sans JavaScript |
| **Fidélité / parrainage** | rien avant d'avoir des clients récurrents mesurés | mécanisme réellement honoré (points, remises), coût par membre, impact sur le panier, aucune promesse invérifiable affichée |
| **Abonnement** | solution d'abonnement première partie, intégrée au checkout | droit de la consommation FR/EU : résiliation simple, information précontractuelle, reconduction explicite. Vérifier la compatibilité du portail client |
| **Analytics / pixels** | analytics natifs de la plateforme + pixel personnalisé exécuté dans l'environnement dédié (bac à sable), plutôt qu'un script injecté dans le thème | un seul système de mesure principal. Vérifier : chargement différé, conditionnement au consentement, aucun doublon de pixel, respect du mode consentement |
| **Traduction / multi-devise** | fonctions de marchés et de traduction natives de la plateforme | prix affichés **TTC** dans chaque marché, arrondis contrôlés, contenus légaux traduits eux aussi, pas de traduction automatique laissée telle quelle sur les pages légales |

Règle transversale : **une catégorie = au maximum une application.** Deux apps qui font le même travail se marchent dessus, doublent le poids et rendent l'attribution des mesures impossible.

## 6. ☪️ Interdits absolus — applications refusées quelle que soit leur performance

Ces mécanismes sont des mensonges. Ils sont interdits, y compris s'ils sont proposés par des applications populaires, bien notées et installées par la concurrence. Une app qui ne propose ce mécanisme qu'en option reste refusée si l'option ne peut pas être désactivée de façon vérifiable.

| Mécanisme interdit | Pourquoi c'est un mensonge | Alternative licite |
|---|---|---|
| Import d'avis depuis une place de marché ou un autre store | ces avis ne portent pas sur **notre** produit vendu par **nous** ; les présenter comme les nôtres est une tromperie | aucune section avis tant qu'il n'y a pas d'avis réels. À la place : garantie écrite, photos réelles et détaillées, transparence sur le fonctionnement, page « à propos » véridique |
| Génération d'avis, avis « de démonstration » laissés en place | avis inventés = faux témoignage | idem ci-dessus ; collecter de vrais avis après les premières livraisons, via une demande post-achat |
| Filtrage ou masquage des avis négatifs | présenter une note artificiellement haute trompe l'acheteur | publier tous les avis authentiques et répondre publiquement aux négatifs — la réponse honnête rassure davantage qu'une note parfaite |
| Compte à rebours qui se réinitialise à chaque visite | l'échéance annoncée est fausse | promotion avec **date de fin réelle**, unique pour tout le monde, honorée : le code expire vraiment à la date affichée |
| « Plus que X en stock » non adossé au stock réel | fausse rareté | afficher le stock uniquement s'il est synchronisé et vrai ; sinon ne rien afficher |
| « X personnes regardent ce produit », « Y personnes l'ont acheté aujourd'hui » | chiffres fabriqués ou gonflés par un générateur | rien. La preuve se construit avec des faits vérifiables : garantie, délai tenu, description exacte |
| Notifications de ventes récentes fictives (bandeau « Karim vient d'acheter… ») | achats inventés, souvent avec des prénoms tirés au hasard | rien, ou un contenu vrai : « expédié en 48 h après commande », si c'est le cas |
| Prix barré généré automatiquement | un prix barré qui n'a jamais été pratiqué est une fausse réduction, également problématique au regard du droit de la consommation FR/EU | prix barré uniquement s'il correspond à un prix réellement pratiqué auparavant, conservé et justifiable |
| Roue de la fortune / loterie de remise | mécanisme d'aléa monnayé et incitation artificielle | offre de bienvenue claire, identique pour tous, si l'offre a été décidée en amont |
| Popup impossible à fermer, refus caché derrière un texte culpabilisant | contrainte et manipulation | popup à sortie d'intention avec fermeture visible, un seul objectif : la capture d'email |

Le principe général vaut au-delà de cette liste : **si une fonctionnalité affiche à l'acheteur une information que le store ne peut pas prouver, elle est interdite.** Référence : `00_CERVEAU_MERE/04_Conformité HALAL`.

## 7. RGPD, consentement et transparence

| Point | Obligation concrète | Conséquence sur les apps |
|---|---|---|
| Sous-traitance | chaque app qui traite des données personnelles est un sous-traitant à recenser | tenir la liste dans `Apps.md` : nom, finalité, données traitées, hébergement |
| Consentement | les traceurs non nécessaires ne se déclenchent qu'après consentement, et le refus doit être aussi simple que l'acceptation | vérifier que les pixels et scripts marketing de l'app sont bien conditionnés, pas seulement « déclarés » |
| Information | la politique de confidentialité liste les catégories de destinataires | mettre la page à jour **à chaque ajout ou retrait d'app**, pas une fois par an |
| Transferts hors UE | à documenter | relever l'hébergement annoncé par l'éditeur |
| Droits des personnes | suppression, accès, portabilité | vérifier que l'app permet d'exécuter une demande de suppression |
| Transparence publicitaire | contenus commerciaux identifiables comme tels | une app qui déguise une publicité en contenu éditorial est refusée |

## 8. Procédure d'installation propre

1. **Sauvegarder le thème** : dupliquer le thème avant toute installation susceptible de toucher au code. Sans copie, un retour arrière n'existe pas.
2. **Mesurer avant** : audit de performance sur la page d'accueil et une page produit (MCP `ubersuggest` `pagespeed_audit`, méthode complète dans [[03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Design_et_UX/Optimisations_Vitesse_et_Mobile]]). Noter LCP, INP, CLS, poids total, nombre de requêtes.
3. **Installer une seule app à la fois.** Deux installations simultanées rendent toute attribution impossible.
4. **Configurer au minimum** : activer uniquement la fonctionnalité demandée, désactiver tout le reste, en particulier les modules « conversion » livrés par défaut (§6).
5. **Vérifier le mode d'intégration** : privilégier une activation par bloc ou intégration de thème, désactivable en un geste. Si l'app exige un collage de code dans le thème, consigner **où** le code a été collé, ligne et fichier — c'est la seule façon de le retrouver ensuite.
6. **Mesurer après**, sur les mêmes pages, dans les mêmes conditions. Comparer.
7. **Vérifier le rendu à 375 px** et refaire le parcours d'achat complet (`playwright-cli`) : une app d'upsell casse souvent le panier sur mobile.
8. **Décider** : gain fonctionnel supérieur au coût mesuré ? Sinon, désinstaller immédiatement (§10) — pendant la période d'essai, pas trois mois plus tard.
9. **Inscrire la décision** dans `Apps.md`, gain comme refus.

## 9. Registre des applications — `Niches/<niche>/Apps.md`

Un store sans registre est un store dont personne ne sait pourquoi il est lent. Format à tenir, une entrée par app installée **et** par refus notable :

```yaml
- app: <nom exact>
  statut: installee | refusee | desinstallee
  besoin: <le besoin, formulé côté persona ou côté gate>
  barreaux_ecartes: "natif: <pourquoi insuffisant> · liquid: <pourquoi insuffisant>"
  cout_mensuel: <montant relevé sur la facture, palier applicable>
  impact_perf: "LCP <avant> -> <apres> · poids <avant> -> <apres> · mesuré le <date>"
  donnees_personnelles: <catégories traitées, hébergement> | aucune
  integration: bloc de theme | integration activable | code colle dans <fichier:ligne>
  date_installation: AAAA-MM-JJ
  date_desinstallation: AAAA-MM-JJ | —
  residus_verifies: oui | non
```

## 10. Désinstallation propre — checklist des résidus

Désinstaller depuis l'admin retire l'application, **pas nécessairement ce qu'elle a laissé dans le store**. Dérouler la liste dans l'ordre, sur une copie du thème d'abord.

- [ ] **Sauvegarde** : thème dupliqué avant nettoyage.
- [ ] **Blocs et intégrations de thème** : désactiver le bloc ou l'intégration dans l'éditeur de thème, sur **tous** les modèles (accueil, produit, collection, panier, page).
- [ ] **Code collé manuellement** : rechercher le nom de l'app et son domaine dans l'ensemble des fichiers du thème (mise en page, sections, snippets, feuilles de style, fichiers de configuration). Les instructions d'installation d'anciennes apps demandent souvent un collage dans le fichier de mise en page principal.
- [ ] **Scripts injectés hors thème** : vérifier qu'aucun script résiduel n'est déclaré côté boutique ou sur la page de statut de commande. Un script orphelin continue de charger un domaine mort à chaque page.
- [ ] **Fichiers orphelins** : sections et snippets ajoutés par l'app, restés dans le thème sans être appelés — supprimer après vérification qu'ils ne sont référencés nulle part.
- [ ] **Pixels et balises** : retirer le pixel personnalisé créé pour l'app ; vérifier qu'aucun identifiant de suivi ne subsiste dans les réglages.
- [ ] **Champs personnalisés et objets** : definitions de metafields ou de metaobjects créées par l'app — les conserver seulement si le contenu est réutilisé, sinon supprimer.
- [ ] **Automatisations et webhooks** : flux d'automatisation, règles et abonnements créés par l'app, désactivés.
- [ ] **Modèles de page** : modèles créés spécifiquement pour l'app, réassignés à un modèle standard avant suppression, pour ne pas casser des pages publiées.
- [ ] **Facturation** : vérifier sur la facture suivante que l'abonnement a réellement cessé.
- [ ] **Données personnelles** : demander la suppression des données côté éditeur, mettre à jour la politique de confidentialité et la liste des sous-traitants.
- [ ] **Contrôle final** : parcours complet (accueil → collection → produit → panier → paiement) en mobile et desktop, console du navigateur propre, aucune requête vers le domaine de l'ancienne app.
- [ ] **Nouvelle mesure de performance** et mise à jour du registre `Apps.md` (statut `desinstallee`, `residus_verifies: oui`).

## 11. Anti-patterns

1. **Installer pour essayer, décider plus tard.** L'essai non conclu devient un abonnement permanent et un script permanent. Toute installation a une date de verdict.
2. **Empiler deux apps de la même catégorie**, par exemple deux systèmes d'avis ou deux outils de mesure : poids doublé, données contradictoires.
3. **Sauter le barreau Liquid** parce qu'installer va plus vite que coder trente lignes — c'est vrai le jour même, faux dès la première mesure de performance.
4. **Accepter les réglages par défaut** d'une app de conversion : ils activent presque toujours un compteur, un bandeau de rareté ou une notification fictive (§6).
5. **Coller du code dans le thème sans le noter** : le résidu devient introuvable et survit à trois refontes.
6. **Désinstaller sans nettoyer** : l'app disparaît de l'admin, ses scripts et ses blocs restent.
7. **Ignorer le poids sur les pages non concernées** : une app d'avis qui charge son widget sur l'accueil et le panier paie son coût là où elle ne rend aucun service.
8. **Justifier une app par « les concurrents l'ont »** : la concurrence n'est pas une justification, et une partie de ce qu'elle installe est interdite ici.

## 12. Definition of done

- [ ] Chaque besoin fonctionnel du store a traversé les quatre barreaux du §3, par écrit.
- [ ] Aucune app installée sans grille d'admission §4 complète et sans ligne dans `Niches/<niche>/Apps.md`.
- [ ] Zéro app relevant des mécanismes interdits du §6 — vérifié fonctionnalité par fonctionnalité, réglages par défaut inclus.
- [ ] Une seule app par catégorie, au maximum.
- [ ] Impact performance mesuré avant / après pour chaque app conservée, écarts reportés au budget de poids du blueprint.
- [ ] Liste des sous-traitants à jour et politique de confidentialité alignée sur les apps réellement présentes.
- [ ] Apps d'essai non retenues désinstallées **et** nettoyées selon le §10, résidus vérifiés.
- [ ] Console du navigateur propre et aucune requête vers un domaine d'app absente, contrôlé sur le parcours complet.
