---
type: methode
title: Épreuve économique amont — le verdict 3c, avant le devis
cerveau: NICHE
updated: 2026-08-15
tags: [validation, unit-economics, cac, entonnoir]
---

# 💶 Épreuve économique amont — le verdict 3c, avant le devis

> [!abstract] Ce que cette épreuve est, ce qu'elle n'est pas
> Ce fichier rend un verdict économique **avant** la fiche de marge, avec des données gratuites et approximatives. Il ne remplace ni l'étage 4 ni le veto V5 — il élimine tôt et pour pas cher ce que l'étage 4 tranche tard et pour de bon.
> **Trois choses qu'il est.** Un calcul qui ne demande **aucun devis** : des prix relevés sur la page de résultats, un prix catalogue affiché, un CPC estimé. Une **prévision** du coût d'une vente, là où l'entonnoir ne tenait jusqu'ici qu'un plafond de dépense par clic. Un **point de sortie** de l'entonnoir, qui rend `GO économique`, `Pari` ou `Stop` et qui inscrit le calcul quand c'est Stop.
> **Deux choses qu'il n'est pas.** Ce n'est pas une fiche de marge : aucun nombre produit ici n'entre dans une fiche de marge, ne s'y substitue, ni ne dispense de la remplir. Ce n'est pas le veto V5 : le refus économique définitif se prononce à l'étage 4, sur devis daté.
> **Entrée** : relevé 3b.0 daté · prix catalogue · frais variables · CPC estimé · marge nette visée par unité. **Sortie** : un verdict parmi quatre. Étage **3c** de l'entonnoir ([[04_CERVEAU_NICHE_ET_SOURCING/00_Cerveau NICHE|hub NICHE]]).

---

## 1. Ce que l'épreuve exige avant de calculer quoi que ce soit

L'épreuve se joue une fois le panier relevé et le plancher passé, et jamais après avoir contacté un fournisseur : son intérêt est entier tant qu'elle ne coûte que des minutes. Cinq entrées, aucune facultative.

| Entrée | Où elle se prend | Ce qui la rend irrecevable |
|---|---|---|
| **Prix marché médian** | relevé 3b.0, sur les prix réellement affichés par les concurrents, avec sa date | le prix qu'on aimerait pratiquer · une **moyenne** : une seule offre haute la déplace, la médiane ne bouge pas |
| **Coût d'achat catalogue** | prix affiché sur la place de sourcing, au palier qu'on commanderait vraiment, converti par le coefficient du § 4 | un prix lu à une quantité que la trésorerie du moment ne permet pas d'engager : le palier retenu se justifie en une ligne, sinon le premier terme du calcul est faux |
| **Frais variables** | port sortant, emballage, frais de paiement, provision retours — en euros par unité | un pourcentage posé de tête · un poste déclaré négligeable sans l'avoir chiffré |
| **CPC estimé** | requêtes transactionnelles de la grappe, outil et date écrits | un repère de CPC lu dans un contenu tiers |
| **Marge nette visée** | décision de Raji, § 5 — un **taux**, 45 à 65 % du prix de vente HT | absente : l'épreuve ne la suppose pas, elle s'arrête · convertie en montant fixe : le taux ne se fige pas en euros |

Deux limites de compétence à tenir. Le plafond de pré-filtre de la grille Google trie des **requêtes** ; l'épreuve tranche une **niche** — les deux se lisent au même moment de l'entonnoir et ne se remplacent pas. Et tout ce qui sort d'ici est une **estimation** : un nombre produit à 3c ne se recopie ni dans une fiche de marge, ni dans un contenu de la boutique, ni dans une négociation fournisseur.

---

## 2. La formule

```
  prix marché MÉDIAN relevé sur la SERP          (relevé 3b.0)
− coût d'achat catalogue × coefficient de passage
− frais variables : port sortant, emballage, frais de paiement, provision retours
= CONTRIBUTION UNITAIRE PRÉVISIONNELLE

  CAC PRÉVISIONNEL = CPC ÷ taux de conversion

  VERDICT :  contribution prévisionnelle  >  CAC prévisionnel + marge nette visée  ?
```

Pourquoi cette formule n'existait pas : le vault n'écrivait que le **plafond**. `CPC maximum supportable = contribution × taux de conversion` (critère G7 de la grille Google) répond à « jusqu'où ai-je le droit de monter mon enchère ». Il ne répond pas à « ce CPC-là me coûte combien par vente ». C'est la même algèbre lue dans l'autre sens — une division au lieu d'une multiplication — et c'est la **seule** direction dans laquelle la question se pose quand le CPC est une donnée qu'on subit et non un curseur qu'on règle. Tant qu'on n'écrivait que le plafond, une niche pouvait passer l'étage 3b entière sans que personne ait jamais posé le coût d'une commande.

La contribution calculée ici est **prévisionnelle**, et elle ne vaut jamais mieux que le prix catalogue qui la nourrit. La contribution réelle se calcule au complet, poste par poste et sur devis, dans les [[04_CERVEAU_NICHE_ET_SOURCING/Sourcing_et_Fournisseurs/Fiches_Calcul_Marges|fiches calcul marges]] : aucune de leurs formules n'est reprise ici, et passer 3c ne dispense d'aucune ligne de ce tableau.

**Exemple témoin, vérifié.** `0,30 € ÷ 1 % = 30 €` de CAC. Sur un produit vendu 30 €, la contribution ne peut structurellement pas atteindre 30 € : l'inégalité est perdue avant qu'on ait ouvert une seule page de fournisseur. Ce que le témoin montre, et qu'aucun plafond ne montrait, c'est qu'un CPC qu'on trouve modeste et un taux de conversion qu'on trouve ordinaire produisent, une fois divisés l'un par l'autre, un coût par vente de l'ordre du prix de vente entier. Le 1 % sert ici à rendre la division lisible ; le verdict, lui, se joue aux deux bornes du § 3.

---

## 3. Le verdict aux deux bornes

Les deux bornes sont deux taux de conversion, **0,5 %** et **2 %**. On n'en choisit pas un : le CAC prévisionnel se calcule **aux deux**, et c'est ce qui tient ou ne tient pas à chacune qui nomme l'issue.

| | Condition | Suite |
|---|---|---|
| **GO économique** *(issue)* | l'inégalité tient à **0,5 %** | continue à l'étage 4 |
| **Pari** *(issue)* | tient à 2 % mais pas à 0,5 % | continue, le mot « pari » est écrit dans la fiche de validation |
| *Leviers* *(étape, pas issue)* | échec aux deux bornes | tester les leviers, le calcul se rejoue sur le panier obtenu et peut rendre GO ou Pari |
| **Stop** *(issue)* | échec aux deux bornes **et** aucun levier ne suffit | ligne au registre des écartées, avec le calcul qui l'a tuée |

**Une donnée approximative n'a pas le droit de tuer seule.** C'est la raison pour laquelle l'échec simple ne suffit pas, et pourquoi *Leviers* est une étape et non un verdict : entre un prix catalogue qui n'est pas un devis et un CPC qui n'est qu'une estimation d'outil, un échec à la borne haute peut n'être qu'une erreur d'entrée. Un Stop, lui, se prononce quand deux hypothèses de conversion séparées par un facteur quatre échouent toutes les deux **et** qu'aucun levier ne rattrape — à ce niveau, ce n'est plus l'imprécision des entrées qui décide.

Les leviers ne s'improvisent pas au moment de l'échec : ils sont listés avec leurs conditions de licéité en [[04_CERVEAU_NICHE_ET_SOURCING/Validation_Niche_Meta_TikTok/Criteres_Effet_Wow_et_Impulsion|grille impulsion]] § 3. Un levier qui n'existe pas encore ne se compte pas dans le nouveau panier : ce qui rentre dans le recalcul, c'est ce qui sera réellement expédié, réellement décrit, réellement facturé. Le calcul se rejoue **en entier** sur le panier obtenu ; on ne corrige pas le verdict en retouchant un seul terme.

Sur le Pari : le mot se recopie tel quel dans la fiche, parce que c'est la seule trace qui dira, à l'étage 4, à quel niveau de conversion la niche a été laissée passer — et donc quel écart devra être expliqué si la contribution réelle déçoit.

Bloc à reporter dans la fiche de validation :

```yaml
epreuve_3c:
  releve_3b0:        <date>  — <n> concurrents relevés
  prix_median:       <€>
  cout_achat:        <€ catalogue> × <coefficient> = <€>     # § 4
  frais_variables:   <€>   # port sortant + emballage + paiement + retours, détaillés
  contribution_prev: <€>
  cpc_estime:        <€>   (<outil>, <date>)
  cac_a_0_5:         <€>   |  cac_a_2: <€>
  marge_nette_visee: <%>   # § 5 — cible 45-65 % du PV HT ; absente : « en attente du seuil »
  prix_vente_cible:  <€>   # 5 % sous la médiane du 3b.0
  coefficient_achat: <×>   # PV HT ÷ prix d'achat — cible ×2,5 à ×5,5
  leviers_testes:    <aucun | lesquels, et le panier obtenu>
  verdict_3c:        GO économique | Pari | Stop | en attente du seuil
  raison:            <une phrase, avec les nombres qui la portent>
```

---

## 4. Le coefficient de passage, non arbitré

Le coût d'achat entré au § 2 n'est pas un prix payé : c'est un **prix affiché**, relevé sur les places de sourcing déjà connues du vault. Entre ce prix et ce qui sortira réellement du compte en banque, il y a le port entrant, l'emballage et les frais — c'est exactement ce que le coefficient de passage est là pour couvrir, et rien d'autre. Le coefficient ne couvre ni les droits et formalités d'import, ni la remise moyenne, ni quoi que ce soit qui appartient au tableau de l'étage 4.

> [!warning] Coefficient de passage — valeur retenue : **aucune**, et personne ne l'a arbitrée
> **La valeur retenue est qu'il n'y en a pas.** Aucun coefficient de vault n'a été tranché — ni par le corpus, ni par Raji — et l'épreuve n'en fabrique pas un pour se donner un chiffre rond. Ce qui est exigé à la place, à chaque passage : le coefficient est **écrit à la main dans la fiche**, avec ce qu'il couvre poste par poste et d'où vient chaque poste, et le **prix catalogue brut est conservé à côté du coût passé**. Un coefficient posé sans ses postes est un chiffre inventé, pas une hypothèse.
> **Ce qui le remplacera : la première commande réelle.** Le rapport entre ce qui aura été payé tout compris et le prix catalogue affiché le jour de la commande devient le coefficient du vault, daté et sourcé sur une facture. Comme le prix brut reste inscrit dans chaque fiche, les verdicts 3c déjà rendus se recalculent ce jour-là sans qu'un seul relevé soit à refaire.
> **Ce qu'il coûte s'il est faux**, et l'erreur n'est pas symétrique. Trop bas, il fait passer en GO économique une niche dont la contribution réelle sera plus maigre : l'erreur est chère mais **visible**, l'étage 4 la rattrape sur devis. Trop haut, il rend un Stop — et un Stop part au registre des écartées, où l'on ne revient que sur donnée nouvelle écrite. Une niche tuée par un coefficient trop prudent ne laisse aucune trace de sa validité : c'est le seul des deux sens de l'erreur que rien, en aval, ne corrige.

> [!check] Décision du 2026-08-15 — le prix catalogue se relève sur les places déjà connues, et il se relève daté
> Le coût d'achat de l'étage 3c se prend sur les places de sourcing que le vault documente déjà — `wiki/entities/1688`, `wiki/entities/AliExpress`, `wiki/entities/Alibaba` — au palier de commande plausible, jamais au palier d'appel. Trois exigences de relevé, faute desquelles le nombre ne rentre pas dans la formule : le prix porte **sa place, son palier et sa date**, comme n'importe quel relevé de l'entonnoir ; les frais annoncés par la place elle-même n'entrent pas dans le coefficient s'ils sont déjà lisibles séparément, sinon le même euro est compté deux fois ; et un prix relevé sur une place non documentée dans le vault s'accompagne de la page de la place, pas d'un souvenir. Ce que cette décision ne tranche pas : la valeur du coefficient, qui reste non arbitrée ci-dessus.

---

## 5. L'entrée bloquante — la marge nette visée par unité

Le troisième terme de l'inégalité est une **décision**, pas un calcul : combien on veut qu'il reste, par unité vendue, une fois l'acquisition payée. Sans ce nombre, l'inégalité du § 2 n'a pas de membre droit complet — elle est indécidable, pas optimiste.

> [!check] Décision du 2026-08-15, **révisée le même jour** — la visée est un **taux**, 45 à 65 % de marge nette
> **Ce qui est en vigueur : une marge nette de 45 à 65 % du prix de vente HT**, la nette se lisant après le prix d'achat, le port sortant, l'emballage, les frais de paiement et la provision retours. Le panier reste tenu entre **100 et 300 €** TTC, et le prix de vente se pose **5 % sous la médiane** relevée au 3b.0.
> **Ce que cette révision remplace** : une visée de **100 € nets par unité**, arbitrée quelques heures plus tôt le même jour. Le motif du changement est écrit parce qu'il compte — un montant fixe forçait un panier élevé, et cinq niches instruites ont montré que tout panier élevé en France est déjà tenu par un contrat de marque, une certification ou un fabricant qui vend en direct. Un **taux** ne force aucun panier : il force un **écart** entre le prix d'achat et le prix de vente.
> **Ce que le taux exige au sourcing, et c'est là qu'il mord.** Frais variables estimés à ~14 € sur un panier de 100 €, ~24 € sur 200 €, ~34 € sur 300 € : le prix d'achat maximum tombe à 32 € / 67 € / 104 € pour 45 % de net, et à 15 € / 34 € / 54 € pour 65 %. Soit un **coefficient de ×2,5 à ×5,5** sur le prix d'achat.
> **Conséquence non négociable : la revente de marque est arithmétiquement exclue.** Un revendeur agréé encaisse ×1,1 à ×1,4, jamais ×2,5. Ces taux ne s'obtiennent qu'en **sourcing usine direct, sur un produit sans marque installée**. Toute niche dont l'acheteur sait nommer la marque qu'il veut avant d'arriver est hors périmètre : le prix y est déjà fixé par le fabricant. Sources et divergences : `wiki/concepts/Panier moyen`, `wiki/concepts/Isolement produit gagnant`.
> **Ce que la visée n'est pas** : un plancher de contribution. L'inégalité du § 2 reste `contribution prévisionnelle > CAC prévisionnel + marge visée` — la marge se lit **après** le coût d'acquisition, pas à sa place.

> [!danger] Elle n'est pas la « marge brute minimale acceptable » du Cerveau Mère
> Le seuil attendu dans `00_CERVEAU_MERE/03_Strategie_Generale` est une **marge brute** : elle se lit **avant** port sortant, emballage, frais de paiement et provision retours. La marge nette visée par unité se lit **après** ces quatre postes. Elles ne sont ni égales, ni proportionnelles, ni dérivables l'une de l'autre — le rapport entre les deux dépend d'un poids de colis, d'un barème de prestataire et d'un taux de retour, c'est-à-dire de trois choses qui changent d'un produit à l'autre. Prendre l'une pour l'autre revient à s'accorder un seuil qu'on n'a jamais fixé.

Comportement quand le nombre manque, sans exception : l'épreuve **calcule quand même** la contribution prévisionnelle et le CAC aux deux bornes, écrit ces trois nombres dans la fiche, puis **s'arrête sur « en attente du seuil »**. Elle ne suppose aucune valeur, ne reprend pas un chiffre d'une autre niche, ne remplace pas la visée par zéro. Le travail déjà fait n'est pas perdu : le jour où le seuil est donné, il ne reste qu'une comparaison à faire.

« En attente du seuil » n'est pas un GO qui attend : la niche ne descend pas à l'étage 4 dans cet état, et aucune dépense ne s'engage sur une inégalité dont un terme est vide.

---

> [!check] Décision de Raji du 2026-09-16 — le drop AliExpress reste le modèle, et le ticket est plafonné
> **Corrige une version antérieure du même jour, écrite puis annulée dans l'heure.** Une première rédaction
> ouvrait le « sourcing usine direct sur une niche à la fois » ; Raji l'a écartée. Elle est sans effet.
>
> **Ce qui vaut.** Le modèle arrêté le 2026-08-17 tient **sans amendement** : drop halal via **AliExpress**,
> jamais de stock, pas de MOQ engagé. Alibaba ne sert toujours qu'en relais **après** un gagnant prouvé.
>
> **Ce qui s'ajoute — le plafond de ticket.** Raji ne vend pas de high ticket : **panier maximum 350 à 400 €**.
> Le § 5 tenait déjà le panier entre 100 et 300 € TTC ; la borne haute est désormais explicite et fait règle.
> Conséquence directe sur le corpus : toute niche dont la médiane Shopping dépasse 400 € sort du périmètre,
> quels que soient ses autres chiffres — lit escamotable (502,78 €), volet roulant solaire (489,26 €) et
> lit coffre (422,55 €) en sortent, en plus des motifs qui les tuaient déjà.
>
> **Ce que la mesure du jour laisse debout.** Les 14 coefficients relevés en c18 et c19 gardent leur valeur
> de constat : médiane **×2,23**, un seul sur quatorze au-dessus de ×4, quatre au-dessus de ×2,5. Ils disent
> ce que le drop AliExpress rend réellement, et c'est contre cette réalité que les prochaines campagnes se
> dimensionnent — pas contre un espoir de prix usine.

> [!danger] Décision du 2026-08-15 — deux filtres qui passent **avant** le calcul, parce qu'ils le rendent inutile
> **Poids et gabarit : ≤ 15 kg, format Colissimo.** Le port sortant n'est pas un poste comme un autre, c'est celui qui décide. Deux instructions complètes l'ont montré le même jour : 45 € de port sur un bureau assis-debout de 45-55 kg, soit 23 points de marge nette évaporés sur un prix de vente de 196 € HT ; 32 € sur un poulailler hors gabarit, soit 23,5 % du prix HT. Dans les deux cas la niche était morte avant qu'on ouvre une page de fournisseur, et dans les deux cas il a fallu des heures pour le découvrir. Le filtre se pose donc **en tête d'entonnoir** : au-dessus de 15 kg ou hors gabarit Colissimo, la candidate sort sans instruction. La formation le disait déjà sous une autre forme — « coût de livraison bas », « impossible à livrer = abandonne la niche ».
> **Angle marketing : obligatoire et écrit avant validation.** Le prix de vente se pose 5 % sous la médiane relevée, mais un avantage de prix n'est pas une stratégie : la formation avertit qu'un site sans angle « vendra juste moins cher », et que c'est « une faillite garantie ». Aucune niche ne passe 3c sans qu'une phrase écrite dise **ce qu'on offre que les concurrents n'offrent pas** — qualité, spécialisation, expérience client, positionnement, service. « Moins cher » n'est pas une réponse recevable, c'est l'absence de réponse. Sources et divergences : `wiki/concepts/Angle marketing`.

> [!danger] Décision du 2026-08-15, campagne 2 — le **test du plancher de détail**, troisième filtre qui passe avant le calcul
> **La règle.** Avant d'instruire une candidate, comparer le **prix AliExpress à l'unité** du type d'appareil visé à la **plus basse offre française neuve** du même type. Si le prix AliExpress est **égal ou supérieur** au plancher français, la catégorie est fermée : on ne peut pas sourcer plus cher que ce que le marché vend déjà. Deux onglets, deux minutes, aucune instruction engagée.
> **Ce qui l'a fait naître.** Le traitement de l'air a passé le volume, l'intention, le poids et le test de marque — puis s'est effondré sur l'arithmétique : coefficient **×1,78** sur le purificateur, **×1,23** sur le déshumidificateur, pour un plancher exigé à ×2,5. Preuve la plus dure du dossier : le **HUMILABS OL20-BD068CF** est facturé **133,90 à 147,21 € l'unité sur AliExpress** pendant que la France en descend à **79,99 €** chez Darty et 89,99 € chez Cdiscount. Le détail français est **moins cher que le gros chinois à l'unité**.
> **Le mécanisme, parce qu'il se généralise.** Une catégorie déjà importée **en conteneur** par la distribution française — marques propres IKEA, EQUATION/Leroy Merlin, Lidl — et vendue **en direct** par les marques chinoises elles-mêmes (Xiaomi, Midea, Comfee, Dreame, Hisense, TCL) a un prix de gros que l'achat à l'unité ne bat jamais. Le test de marque du § précédent ne voit pas ce mur : sur le Levoit Core 300S Pro, six revendeurs indépendants s'écartent de **22 %** — aucun prix imposé, marché formellement ouvert, et pourtant infranchissable.
> **Ce que la règle ne dit pas.** Elle ne condamne pas une catégorie parce qu'elle contient des marques : elle la condamne quand le **plancher** de son rayon est sous le prix d'achat unitaire. Une catégorie que la distribution n'importe pas en masse — sur-mesure, configurable, vendue à la dimension, accessoire de niche à faible volume unitaire — reste ouverte même si des marques y existent. Détail chiffré : `Recherches/2026-08-15 — Catégories sans hiérarchie de marque/Recherche.xlsx`.

## 5 bis. Le CPC relevé trie les niches avant tout le reste — décision du 2026-08-19

> **La règle.** Le CPC rendu par Ubersuggest **dans le même appel que le volume** n'est pas seulement une entrée du calcul 3c : c'est un **critère de sélection à part entière**, et il coûte zéro rapport supplémentaire. On le lit tout de suite, on en tire le **taux de conversion minimum exigé** — `conversion mini = CPC ÷ CAC maximum admissible`, où `CAC max = marge avant publicité − 45 % du prix HT` — et on compare au réel du marché français, **1 à 2,5 %**. Au-dessus de 2,5 %, la niche n'est **pas lançable en acquisition payante**, quel que soit son coefficient.

> **Ce qui l'a fait naître.** La campagne 6 a produit cinq candidates qui tenaient toutes la marge *avant* publicité — de 49,2 % à 71,2 % du HT. Passées au CAC construit sur leur **CPC réellement relevé**, une seule survit :
>
> | Candidate | CPC relevé | Panier | Marge avant pub | Conversion mini exigée | Verdict payant |
> |---|---|---|---|---|---|
> | **WC japonais** (entrée « abattant wc ») | **0,28 €** | 89 € | 67,2 % | **1,70 %** | **tenable** |
> | WC japonais en pack | 0,28 € | 129 € | 67,9 % | **1,14 %** | confortable |
> | Harnais chien | 0,71 € | 49,90 € | 68,8 % | 7,19 % | hors de portée |
> | Housse de fauteuil relax | 0,72 € | 89,90 € | 59,8 % | 6,51 % | hors de portée |
> | Applique murale | 0,84 € | 69 € | 53,0 % | 18,3 % | hors de portée |
> | Tire-lait en pack | 0,69 € | 139 € | 61,3 % | 3,66 % | difficile |
> | Housse de canapé seule | 0,72 € | 39,90 € | 49,2 % | 52 % | mort-né |
>
> Le harnais anti-traction a le meilleur coefficient de tout le système (**×7,6**) et ne passe pas : son clic coûte deux fois et demie celui du bidet. **Le coefficient dit ce qu'on gagne sur un produit ; le CPC dit ce qu'on paye pour avoir le droit de le vendre.**

> **Comment le lire en dix secondes.** Un panier de 89 € HT à 74 € laisse environ 50 € de marge avant pub ; garder 45 % nets impose un CAC sous ~16 €, donc un CPC sous **0,32 €** à 2 % de conversion. Repère opérationnel : **CPC ≤ 0,35 € pour un panier de 89 €**, **≤ 0,50 € pour un panier de 129 €**, **≤ 0,15 € pour un panier de 39 €**. Au-delà, la niche n'existe qu'en **organique** — ce qui reste légitime, mais déplace le premier euro de six à douze mois et doit être dit comme tel dans la fiche.

> **Ce que la règle ne dit pas.** Elle ne condamne pas une niche à CPC élevé : elle la **classe en organique**. Une niche d'organique n'est pas une mauvaise niche, c'est une niche à trésorerie longue — et le choix entre les deux appartient à Raji, pas au calcul. Elle ne dit rien non plus de Meta, où le coût se lit en CPM et en taux d'accroche, pas en CPC de mot-clé.

## 6. Anti-patterns

1. **Rendre un verdict 3c sans avoir fait le relevé 3b.0.** Sans prix concurrents relevés et datés, le premier terme de la formule est une opinion — et tout ce qui en découle aussi.
2. **Traiter le résultat de 3c comme un fait.** C'est une estimation construite sur un prix affiché et un CPC d'outil. Elle oriente l'entonnoir ; elle ne s'oppose à personne, et elle ne se recopie nulle part comme un chiffre acquis.
3. **Tuer une niche sur l'échec d'une seule borne.** Un échec à 2 % ouvre l'étape leviers, il ne conclut rien. Le Stop demande les deux bornes **et** les leviers.
4. **Supposer une marge nette visée.** Un seuil supposé rend un verdict qui a l'air d'en être un. « En attente du seuil » est un état légitime, l'invention n'en est pas un.
5. **Recopier ici une formule des fiches de marge.** Deux exemplaires d'une même formule divergent au premier ajustement ; l'étage 4 reste le seul endroit où la contribution réelle se calcule.
6. **Calculer sur une moyenne de prix concurrents.** Une offre haute isolée suffit à déplacer une moyenne — la formule dit médiane, elle le dit pour cette raison.
7. **Compter un levier dont les conditions ne sont pas tenues.** Un levier n'entre dans le recalcul que si ses conditions de licéité — celles de la [[04_CERVEAU_NICHE_ET_SOURCING/Validation_Niche_Meta_TikTok/Criteres_Effet_Wow_et_Impulsion|grille impulsion]] § 3, aucune n'est redonnée ici — sont réunies au moment où l'on calcule. Sinon il gonfle le panier de la fiche, et rien d'autre.
8. **Rejouer 3c sur une seule entrée retouchée** jusqu'à ce que le verdict change. Un recalcul se fait en entier, sur un panier ou un relevé qui a réellement changé, et il porte sa nouvelle date.

---

## 7. Definition of done

- [ ] Relevé 3b.0 **daté** présent, avec le nombre de concurrents relevés et le prix médian retenu.
- [ ] Coût d'achat catalogue relevé avec sa place, son palier et sa date ; coefficient de passage écrit avec les postes qu'il couvre ; prix brut conservé à côté du coût passé.
- [ ] Frais variables détaillés en euros par unité — aucun poste laissé implicite.
- [ ] CPC estimé porté avec son outil et sa date.
- [ ] CAC prévisionnel calculé **aux deux bornes**, 0,5 % et 2 %, les deux nombres écrits.
- [ ] Verdict écrit parmi `GO économique` / `Pari` / `Stop`, ou `en attente du seuil` si la marge nette visée manque — jamais un verdict rendu sur une visée supposée.
- [ ] Si **Pari** : le mot figure dans la fiche de validation, avec la borne à laquelle l'inégalité tient.
- [ ] Si des **leviers** ont été testés : lesquels, le panier obtenu, et le calcul rejoué en entier sur ce panier.
- [ ] Si **Stop** : ligne au registre des écartées portant **le calcul qui l'a tuée** — contribution prévisionnelle, CAC aux deux bornes, marge visée — et non la seule mention « économie insuffisante ».
- [ ] Bloc `epreuve_3c` du § 3 reporté dans la fiche de validation du hub.
