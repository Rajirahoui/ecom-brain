---
type: methode
title: Fiches de calcul de marges — modèle économique unitaire FR/EU
cerveau: NICHE
updated: 2026-08-08
tags: [marges, unit-economics, tva, pricing-cost]
---

# 🧮 Fiches de calcul de marges — modèle unitaire FR/EU

> [!abstract] Mission
> Répondre à une seule question, avant toute dépense : **combien reste-t-il réellement dans la caisse quand une unité est vendue, livrée, payée, et parfois retournée ?** Tant que ce nombre n'est pas écrit, aucune décision d'acquisition n'est possible — ni sur la [[04_CERVEAU_NICHE_ET_SOURCING/Validation_Niche_Meta_TikTok/Criteres_Effet_Wow_et_Impulsion|grille impulsion]], ni sur la [[04_CERVEAU_NICHE_ET_SOURCING/Validation_Niche_Google_SEO/Criteres_Volumes_et_Intention|grille Google]].
> **Entrée** : un produit candidat + un devis fournisseur + une hypothèse de prix de vente. **Sortie** : contribution unitaire, CAC maximum supportable, ROAS de point mort, point mort mensuel. Étage 4 de l'entonnoir ([[04_CERVEAU_NICHE_ET_SOURCING/00_Cerveau NICHE|hub NICHE]]).

> [!danger] Principe d'honnêteté du modèle
> Un modèle de marge qui « oublie » un poste n'est pas optimiste : il est faux. Les postes les plus souvent omis — port entrant, frais de paiement, retours, casse, remises réelles — sont précisément ceux qui transforment une marge apparente confortable en perte. **Mieux vaut un modèle pessimiste et vrai qu'un tableur qui rassure.**

---

## 1. Les trois marges — ne jamais les confondre

| Marge | Formule | Ce qu'elle sert à décider | Erreur classique |
|---|---|---|---|
| **Marge brute** | `CA HT − coût d'achat rendu (COGS + port entrant + droits)` | négocier avec le fournisseur, comparer deux sources | la présenter comme « la marge » : elle ignore tout ce qui arrive après la commande |
| **Marge de contribution** *(la marge de décision)* | `marge brute − port sortant − emballage − frais de paiement − provision retours/casse − remise moyenne` | **fixer le CAC maximum, décider GO/NO-GO, arbitrer un canal** | l'ignorer et raisonner sur la marge brute pour piloter la publicité |
| **Marge nette** | `contribution totale − coûts fixes (plateforme, apps, outils, abonnements, temps) − impôts` | savoir si l'activité gagne de l'argent sur une période | la calculer par produit : les coûts fixes ne sont pas unitaires |

> [!info] La seule marge qui pilote l'acquisition est la **marge de contribution**.
> C'est elle qui absorbe la publicité. Un produit peut afficher une marge brute large et une contribution ridicule si le colis est lourd et les retours fréquents.

---

## 2. Les postes de coût — inventaire complet FR/EU

| Poste | Contenu | Où on le trouve | Piège |
|---|---|---|---|
| **COGS** | prix unitaire fournisseur au palier réellement commandé | devis daté | prendre le prix du gros palier qu'on ne commandera pas |
| **Port entrant** | fret usine → entrepôt/domicile, réparti par unité | devis transitaire | l'oublier sur les envois aériens ou l'écraser sur un volume théorique |
| **Droits de douane & formalités** | droits selon nomenclature, frais de dossier, frais de dédouanement (import hors UE) | transitaire / déclarant | supposer « pas de douane » sans avoir vérifié la nomenclature |
| **TVA à l'importation** | avancée à l'entrée, **récupérable si assujetti** (autoliquidation possible) | déclaration | la compter comme un coût quand elle est récupérable, ou l'oublier en trésorerie quand elle ne l'est pas |
| **Emballage & préparation** | carton, calage, étiquette, notice FR, temps de préparation | relevé réel | « c'est négligeable » — au vu du volume, ça ne l'est pas |
| **Port sortant** | expédition au client, par tranche de poids, avec suivi | grille transporteur | modéliser le port moyen alors que la grille est par palier |
| **Frais de paiement** | commission du prestataire (part variable + part fixe par transaction), frais des moyens de paiement alternatifs, litiges | barème réel du prestataire | prendre un pourcentage de mémoire au lieu du barème du contrat |
| **Retours & rétractation** | taux de retour × (port retour éventuel + remboursement du port aller + produit non revendable) | historique, ou hypothèse prudente | modéliser un taux de retour nul |
| **Casse & SAV** | produits perdus, cassés, gestes commerciaux, renvois | historique | traiter le SAV comme un incident et non comme un coût récurrent |
| **Remises réelles** | codes promo, remise de bienvenue, offres — **moyenne pondérée**, pas le cas nominal | analytics / plan promo | calculer la marge au prix plein alors qu'une partie des ventes part remisée |
| **Coût d'acquisition (CAC)** | dépense média ÷ nombre de commandes, ou coût du contenu amorti | régies / plan de contenu | confondre coût par clic et coût par commande |
| **Coûts fixes** | abonnement plateforme, applications, nom de domaine, outils, comptabilité | factures | les répartir par unité et croire que c'est une marge unitaire |

---

## 3. TVA — le raisonnement HT / TTC

Le prix affiché aux particuliers en France est **TTC**. Le chiffre d'affaires, lui, se raisonne **HT** : la TVA collectée n'est pas un revenu, elle est reversée.

```
CA HT par unité = prix TTC / (1 + taux de TVA)
```

| Situation | Ce qui change dans le modèle |
|---|---|
| **Assujetti à la TVA** | la TVA collectée sort du CA ; la TVA payée sur les achats et les frais est déductible ; la TVA à l'import est récupérable (mais pèse en trésorerie) |
| **Franchise en base** | pas de TVA facturée au client, **mais** pas de TVA déductible sur les achats : le coût d'achat réel est le TTC. Les seuils et conditions se vérifient auprès de l'administration fiscale — **ils évoluent, ne jamais travailler de mémoire** |
| **Ventes vers d'autres pays de l'UE** | régime de TVA des ventes à distance intracommunautaires (guichet unique) au-delà d'un seuil : le taux applicable peut devenir celui du pays du client. À vérifier avant d'ouvrir un marché, pas après |

Taux : la France applique un taux normal et plusieurs taux réduits selon la nature du produit. **Aucun taux n'est repris de mémoire dans ce fichier** : le taux applicable au produit concerné se vérifie auprès de l'administration fiscale au moment du calcul, et se note dans la fiche avec sa date de vérification. Les taux et les seuils évoluent.

---

## 4. Les formules qui décident

```
(1) CA HT unitaire            = prix TTC / (1 + TVA)

(2) Coût d'achat rendu        = COGS + port entrant + droits + formalités

(3) Marge brute unitaire      = (1) − (2)

(4) Contribution unitaire     = (3) − port sortant − emballage − frais de paiement
                                  − provision retours/casse − remise moyenne

(5) Taux de contribution      = (4) / (1)

(6) CAC maximum supportable   = (4) − marge nette visée par unité

(7) ROAS de point mort        = 1 / (5)          [ou : CA HT / contribution]

(8) Profit par commande       = (4) − CAC réel

(9) Point mort mensuel        = coûts fixes mensuels / (8)   → en commandes/mois
```

Lecture des deux nombres qui comptent le plus :

| Nombre | Ce qu'il interdit |
|---|---|
| **CAC maximum supportable (6)** | dépasser ce coût par commande, c'est vendre à perte — quel que soit le volume |
| **ROAS de point mort (7)** | annoncer un « bon ROAS » sans référence : un ROAS de 2 est excellent si le point mort est à 1,6 et catastrophique s'il est à 3,2 |

Exemple de mécanique (chiffres purement illustratifs, à remplacer par les siens) : si le taux de contribution vaut 0,40, alors `ROAS de point mort = 1 / 0,40 = 2,5`. L'arithmétique est universelle ; **la valeur 0,40 ne l'est pas et se calcule produit par produit.**

---

## 5. Marge minimale acceptable — elle dépend du canal

Il n'existe pas de seuil universel. Ce qui varie, c'est **quand** le coût d'acquisition tombe et **s'il se répète**.

| Canal | Nature du CAC | Exigence sur la contribution | Raisonnement |
|---|---|---|---|
| **Impulsion payante (Meta/TikTok)** | immédiat, à chaque commande, et il monte quand on scale | **élevée, en euros par commande** | la publicité se paie avant l'encaissement ; une contribution faible en valeur absolue ne survit pas à une hausse de coût média de quelques dizaines de pourcents |
| **Search / Shopping payant** | immédiat mais sur intention qualifiée, conversion généralement meilleure | **moyenne à élevée** | `CPC maximum = contribution × taux de conversion attendu` — c'est cette inégalité qui décide, pas un pourcentage |
| **SEO / organique** | investissement initial (contenu), coût marginal proche de zéro ensuite | **plus tolérante**, mais exige de la trésorerie et du temps | on paie en amont et en temps ; le risque n'est pas la marge, c'est le délai avant le premier euro |
| **Email / retour client** | quasi nul par commande | **la plus tolérante** | seul canal où une contribution modeste reste viable — à condition qu'il y ait déjà une base de clients |

Sur les repères de multiple (prix de vente ÷ coût d'achat), on entend souvent ×3 à ×4 pour l'achat média : **repère de milieu professionnel à vérifier sur ses propres données, jamais une loi**. Un ×3 sur un produit à 15 € laisse quelques euros de contribution — souvent moins qu'un CAC réel. **Raisonner en euros de contribution par commande, jamais en multiple seul.**

---

## 6. Tableau de calcul à remplir (une fiche par produit)

```yaml
produit:            <nom>
fournisseur:        <nom>            devis_date: <YYYY-MM-DD>
palier_commande:    <n unités>
prix_vente_TTC:     <€>
taux_TVA:           <%>  # vérifié pour ce produit
regime_TVA:         assujetti | franchise en base
```

| Poste | Montant unitaire | Source | Vérifié le |
|---|---|---|---|
| Prix TTC affiché | `<€>` | décision prix | |
| − TVA | `<€>` | taux vérifié | |
| **= CA HT (1)** | `<€>` | | |
| COGS unitaire | `<€>` | devis, palier réel | |
| Port entrant / unité | `<€>` | devis transitaire | |
| Droits + formalités / unité | `<€>` | nomenclature | |
| **= Coût d'achat rendu (2)** | `<€>` | | |
| **Marge brute (3)** | `<€>` | (1) − (2) | |
| Port sortant | `<€>` | grille transporteur | |
| Emballage + préparation | `<€>` | relevé réel | |
| Frais de paiement | `<€>` | barème du prestataire | |
| Provision retours & rétractation | `<€>` | taux `<%>` × coût d'un retour | |
| Provision casse & SAV | `<€>` | taux `<%>` | |
| Remise moyenne pondérée | `<€>` | plan promo | |
| **= Contribution unitaire (4)** | `<€>` | | |
| Taux de contribution (5) | `<%>` | (4) / (1) | |
| Marge nette visée / unité | `<€>` | décision | |
| **CAC maximum supportable (6)** | `<€>` | (4) − visée | |
| **ROAS de point mort (7)** | `<x>` | 1 / (5) | |
| Coûts fixes mensuels | `<€>` | factures | |
| **Point mort (9)** | `<n> commandes/mois` | fixes / (8) | |

Règle de remplissage : **une case sans source n'est pas remplie.** « Environ » se note `<€ (estimation, à confirmer)` et bloque le passage en GO ferme.

---

## 7. Stress test — obligatoire avant tout GO

Un modèle qui ne tient que dans son scénario nominal n'est pas un modèle, c'est un espoir. Rejouer la contribution dans quatre scénarios dégradés :

| Scénario | Variation appliquée | Question posée |
|---|---|---|
| CAC qui dérape | coût d'acquisition +30 % | la contribution reste-t-elle positive ? |
| Retours plus élevés que prévu | taux de retour ×2 | le produit reste-t-il rentable ? |
| Fret et matières | port entrant +30 % | faut-il remonter le prix, et le marché l'accepte-t-il ? |
| Promotion subie | part des ventes remisées ×2 | la remise moyenne mange-t-elle la contribution ? |

Verdict du stress test : si **deux scénarios sur quatre** rendent la contribution négative, le produit passe en **GO conditionnel** au mieux — avec la condition écrite (re-sourcing, hausse de prix, bundle) et sa date.

---

## 8. Ce qui se décide ICI — et nulle part ailleurs

> [!danger] Deux contraintes se tranchent au sourcing, jamais à la rédaction de la fiche produit
> **1. Le délai affiché.** Le délai annoncé en boutique doit être ≤ 30 jours **et tenu**. Il se calcule sur le délai **réellement constaté** (préparation fournisseur + transport + dédouanement + acheminement final), pas sur le délai commercial promis par le fournisseur. Détail du relevé : [[04_CERVEAU_NICHE_ET_SOURCING/Sourcing_et_Fournisseurs/Contacts_Agents_et_Logistique|contacts, agents & logistique]]. Un délai réel supérieur à 30 jours est un veto d'entrée, pas un problème de formulation.
> **2. Le prix barré.** Un prix barré n'est licite que s'il correspond à un prix **réellement pratiqué antérieurement** (mensonge sinon — et la règle d'affichage des réductions en France/UE impose un prix de référence réel : vérifier le texte en vigueur avant toute promotion). Concrètement : si l'on veut pouvoir faire une promotion plus tard, il faut **avoir vendu au prix plein d'abord**, ce qui se planifie ici, dans la structure de prix — pas en inventant un prix de départ le jour de la promo.

Trois autres décisions à verrouiller à cette étape :

| Décision | Règle |
|---|---|
| Frais de port | soit intégrés au prix, soit annoncés **avant** le checkout — jamais de coût qui apparaît au dernier écran |
| Transparence sur-commande / dropshipping | si le produit est fabriqué ou expédié après commande, le modèle doit supporter que ce soit **dit clairement** ; si l'économie ne tient que parce que le client l'ignore, l'économie ne tient pas |
| Paiement | intégral à la commande (condition du cadre Bai Salam retenu par le système) — à intégrer dans le plan de trésorerie |

> [!note] Il existe une version rapide de ce calcul — elle est en amont, et elle ne décide rien d'ici
> L'étage 3c de l'entonnoir rend un verdict économique avant qu'un fournisseur soit contacté, sur des estimations gratuites : un prix relevé sur la page de résultats, un prix catalogue affiché, un CPC d'outil. Elle vit en [[04_CERVEAU_NICHE_ET_SOURCING/Sourcing_et_Fournisseurs/Epreuve_Economique_Amont|épreuve économique amont]]. Ce qu'elle épargne à ce fichier-ci : les candidats dont l'économie ne pouvait pas tenir n'arrivent plus jusqu'au tableau du § 6, où chaque ligne demande un devis, un poids de colis et un barème de prestataire.
> Le partage est strict et va dans un seul sens. **Ce fichier-ci reste la seule source des neuf formules du § 4** : aucune n'est reprise là-bas, et aucun nombre produit là-bas ne remonte ici remplir une case. Une estimation ne se promeut pas en poste de coût parce qu'elle était déjà écrite. Ce qui traverse, c'est la décision d'ouvrir une fiche — pas son contenu.

Sur les retours : en cas de rétractation dans le délai légal de 14 jours, le remboursement inclut les frais de livraison aller au tarif standard ; les frais de retour peuvent rester à la charge du client **s'il en a été informé avant la commande**. La rédaction retenue dans les conditions de vente change le coût unitaire du retour — donc la contribution. **Décider la politique de retour avant de figer le modèle**, pas l'inverse.

---

## 9. Anti-patterns

1. **Calculer la marge en pourcentage du prix TTC.** La TVA n'a jamais appartenu au vendeur.
2. **Oublier le port entrant** parce qu'il a été payé « en une fois ». Il se répartit par unité, sur le palier réellement commandé.
3. **Piloter la publicité sur la marge brute.** La marge brute ne paie ni le colis, ni le prestataire de paiement, ni les retours.
4. **Modéliser un taux de retour nul.** Le droit de rétractation existe, il sera utilisé.
5. **Moyenner un catalogue.** Une contribution moyenne masque toujours des produits vendus à perte ; le calcul est unitaire, par référence.
6. **Comparer un CPC au prix de vente.** Le CPC se compare à `contribution × taux de conversion attendu`.
7. **« On se rattrapera sur le volume ».** Une contribution négative se multiplie par le volume : le volume aggrave, il ne sauve pas.
8. **Compter sur un rachat non démontré** pour justifier un CAC supérieur à la contribution de la première commande. Tant qu'il n'y a pas d'historique, la première commande doit tenir seule.
9. **Annoncer un délai que le modèle ne finance pas** (stock, avance de trésorerie). Un délai tenu se paie aussi.
10. **Remplir une case sans source.** Un tableur sans sources n'est pas un modèle : c'est une opinion en colonnes.

---

## 10. Definition of done

- [ ] Une fiche par produit, avec fournisseur, palier de commande et **date du devis**.
- [ ] Tous les postes de la §2 sont renseignés ou explicitement marqués « nul, raison : … ».
- [ ] Taux de TVA vérifié pour ce produit précis ; régime (assujetti / franchise) posé, avec son effet sur la déductibilité.
- [ ] Contribution unitaire, taux de contribution, CAC maximum supportable, ROAS de point mort et point mort mensuel calculés.
- [ ] Stress test §7 joué sur les quatre scénarios, résultat écrit.
- [ ] Politique de retour décidée et son coût intégré à la provision retours.
- [ ] Délai **réel** constaté connu et ≤ 30 j — sinon veto remonté au hub.
- [ ] Position sur le prix barré tranchée : prix plein réellement pratiqué avant toute promotion future, ou aucune promotion annoncée.
- [ ] Frais de port : intégrés ou annoncés avant checkout — décision écrite.
- [ ] Chaque chiffre porte sa source et sa date ; aucune case « environ » ne subsiste dans une fiche marquée GO ferme.
