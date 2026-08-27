---
type: source
title: "La Meute (app) — Passage en marque 17-21 : 3PL Chine ou France, transporteurs, moyens de transport, cotation"
created: 2026-08-27
updated: 2026-08-27
tags: [passage-en-marque, la-meute, logistique, 3pl, transport, incoterm, douane, tresorerie]
sources: "[[raw/transcripts/2026-08-27-la-meute-app-24-passage-en-marque-17-gerer-sa-logistique-depuis-la-chine-via]]"
auteur: "intervenant La Meute (module Passage en marque)"
publie: 2026-08
duree: 00:24:00
conflit_interet: "formateur vendant l'accès à sa communauté"
---

# La Meute (app) — Passage en marque 17-21 : 3PL Chine ou France, transporteurs, moyens de transport, cotation

## Résumé

Le sous-module logistique, entièrement neuf pour le vault. Il tranche une question que `04_CERVEAU_NICHE_ET_SOURCING` n'a jamais posée : **où stocke-t-on**, et ce que ce choix coûte en trésorerie.

La thèse est nette — **3PL en Chine au démarrage** (3-5 jours de livraison, aucun transit à financer, production relancée toutes les deux semaines), **3PL en France quand on scale** (1-3 jours, « stock en France » affichable, mais ~55 jours de bateau à financer par commande). Le reste du sous-module outille le passage du second : trouver un transitaire, choisir un mode de transport, demander une cotation.

Autres sources : [[raw/transcripts/2026-08-27-la-meute-app-24-passage-en-marque-18-trouver-un-transporteur-fiable-et-compet]] · [[raw/transcripts/2026-08-27-la-meute-app-24-passage-en-marque-19-les-differents-moyens-de-transport]] · [[raw/transcripts/2026-08-27-la-meute-app-24-passage-en-marque-20-cotation-transport-logistique-france-via]] · [[raw/transcripts/2026-08-27-la-meute-app-24-passage-en-marque-21-avantages-dun-3pl-en-france-pour-scaler]]

## Claims

### 3PL en Chine — le modèle de démarrage

- **[L17 00:00:47]** `asserted` — **Trois options d'expédition, une écartée d'emblée** : soi-même (jamais — c'est du temps délégable), 3PL en Chine, 3PL en France. → concepts: [[3PL]]
- **[L17 00:01:14]** `asserted` — ⭐⭐ **L'argument est la trésorerie, pas la vitesse.** Depuis la Chine : **3 à 5 jours** de livraison client, **zéro transit à financer**, production relancée toutes les 2 semaines. Depuis la France : 2 semaines de production **plus ~50 jours de bateau**, donc il faut acheter **deux mois de stock d'un coup** — « vous sortez beaucoup plus de cash d'un coup, vous pouvez moins investir dans vos ads, vous vous développez moins vite ». → concepts: [[3PL]], [[Trésorerie]]
- **[L17 00:03:58]** `asserted` — ⭐ **Le 3PL doit être proche de l'usine.** Transit interne court (parfois le jour même contre 2-3 jours), et frais de pick-up plus bas. La contrainte cède devant la **région de production** : si le produit se fait à Ningbo, on cherche un 3PL près de Ningbo, on ne déplace pas l'usine. → concepts: [[3PL]]
- **[L17 00:03:27]** `asserted` — **Deux montages pour l'acheminement usine → 3PL** : le 3PL va chercher la marchandise (on lui paie le pick-up), ou l'usine livre le 3PL (le shipping fee est alors **négocié dans le prix dès le départ**). En Chine, ce trajet coûte peu, même en conteneur. → concepts: [[3PL]]
- **[L17 00:05:52]** `asserted` — ⭐ **Le critère qui distingue un bon 3PL : il branche une application, il ne travaille pas par fichier Excel.** Il voit les commandes Shopify en direct, les traite automatiquement et **remonte le numéro de suivi dans Shopify** — le client reçoit son tracking sans intervention. → concepts: [[3PL]]
- **[L17 00:07:24]** `asserted` — **Traitement en 24 h du lundi au samedi**, pas le dimanche. **Ne pas dépasser 10 jours de délai total** — traitement compris. → concepts: [[3PL]], [[Délai de livraison annoncé]]
- **[L17 00:07:47]** `asserted` — **Le 3PL chinois fonctionne en compte prépayé (« top-up »)** : on approvisionne à l'avance, ils prélèvent à chaque expédition et alertent quand le solde baisse. **Solde à zéro = commandes non expédiées.** Certains avancent les frais et facturent en fin de semaine, ce qui améliore encore la trésorerie. → concepts: [[3PL]], [[Trésorerie]]
- **[L17 00:06:40]** `asserted` — ⚠️ **Le tracking chinois est visible du client.** La source évoque « des astuces pour éviter que le client sache que ça vient de Chine » tout en lui donnant un numéro de suivi — celui de la poste finale. Voir la contradiction ci-dessous. → concepts: [[Délai de livraison annoncé]]

### 3PL en France — le modèle de scale

- **[L21 00:00:00]** `asserted` — **Ce que la France apporte** : livraison **1 à 3 jours**, parfois lendemain en express ; **« stock en France » affichable sur le site** — « ça permet d'avoir plus de trust et un meilleur taux de conversion » ; satisfaction client supérieure. → concepts: [[3PL]]
- **[L21 00:00:19]** `asserted` — **L'arbitrage est posé sans réponse unique** : « en Chine, l'avantage de la flexibilité ; en France, l'avantage du professionnalisme, de la rapidité et de la satisfaction client ». Le choix dépend du stade et de l'ambition de la marque. → concepts: [[3PL]]

### Transitaires

- **[L18 00:00:00]** `asserted` — **Deux voies pour trouver un transitaire** : Alibaba (dont son IA interne « Accio », qui reformule la requête et sort directement des profils), ou les chaînes YouTube de sourcing et sites spécialisés, qui partagent leurs freight forwarders. → concepts: [[Transitaire]]
- **[L18 00:01:37]** `asserted` — ⭐ **Les transitaires sont spécialisés par mode ET par destination** : mer vers l'Europe, air vers l'Amérique… Prendre un spécialiste de son couple exact donne de meilleurs prix qu'un généraliste. → concepts: [[Transitaire]]
- **[L18 00:04:22]** `asserted` — **Grille de tri d'un transitaire** : **> 10 ans d'expérience** (« sur des transports, on peut exiger largement plus de 10 ans ») · plusieurs dizaines d'employés · **implanté dans la région de vos usines** · **dispose d'un entrepôt** · habitué à exporter vers votre destination (part de Western Europe lisible sur le profil). → concepts: [[Transitaire]]
- **[L18 00:06:28]** `asserted` — ⭐ **Contacter plus de 10 transitaires et demander des dizaines de cotations** — contrairement aux usines, où on s'arrête à 3 après samples, ici la comparaison est gratuite et illimitée. Puis **en garder plusieurs actifs** : les prix varient dans le temps, et des liens tissés avec plusieurs donnent une force de négociation qu'un fournisseur unique ne donne pas. → concepts: [[Transitaire]], [[Négociation fournisseur]]
- **[L18 00:07:51]** `asserted` — ⭐ **L'entrepôt sert la consolidation**, et c'est une erreur de débutant classique : trois usines qui expédient chacune leurs samples = **trois expéditions payées, trois attentes**. Regrouper chez le transitaire = un colis, un prix. Et expédier via usine coûte plus cher que via transitaire. → concepts: [[Transitaire]]

### Modes de transport et formalités

- **[L19 00:00:49]** `asserted` — ⭐ **Quatre modes Chine → France, avec leurs délais** : **air express** (FedEx, DHL) **3 à 5 j** — réservé aux samples · **air classique 10 à 15 j** — cher, pour l'urgence · **train et camion ~1 mois** — prix modéré, peu utilisés · **bateau ~55 j actuellement** (détour lié au canal de Suez au moment du tournage) — le moins cher de loin. → concepts: [[Transitaire]]
- **[L19 00:02:01]** `asserted` — **Le bateau est « l'étape ultime »** : il n'est accessible qu'à qui planifie assez en amont pour absorber 55 jours de transit — donc il récompense la maîtrise du prévisionnel, pas le budget. → concepts: [[Trésorerie]]
- **[L19 00:03:01]** `asserted` — ⭐ **Deux numéros à obtenir : EORI et TVA.** Contournables au début pour de petites commandes en passant par le transitaire (voir la TVA à 22 % consignée en leçon 9), **obligatoires dès le gros volume**. → concepts: [[Valeur perçue et marge x3|Marge]]
- **[L19 00:03:24]** `asserted` — **Le partage des responsabilités douanières** : le transitaire gère les formalités avec l'usine ; **l'acheteur reste responsable de la conformité de ses produits** — mentions légales, notices, certifications. C'est là que se produit le blocage en douane. → concepts: [[Conformité produit]]

### Cotation

- **[L20 00:00:16]** `asserted` — ⭐ **La cotation se demande deux fois.** **Au tout début**, approximative, pour calculer la marge **avant d'acheter quoi que ce soit** : « beaucoup font l'erreur d'oublier le shipping… ils achètent énormément de stock et se rendent compte après que le shipping est énorme ». **Puis** à la commande réelle, quand la date de disponibilité du stock est connue. → concepts: [[Valeur perçue et marge x3|Marge]], [[Transitaire]]
- **[L20 00:01:06]** `asserted` — ⭐ **La packing list est ce qui rend une cotation possible** : demandée à l'usine, elle porte le détail de la commande, **les dimensions et poids des cartons, le poids volumique et l'adresse de pick-up**. Sans elle, aucun transitaire ne peut chiffrer. → concepts: [[Transitaire]]
- **[L20 00:03:30]** `asserted` — ⭐ **DDP au démarrage, FOB ensuite.** En **DDP**, le transitaire prend la marchandise à l'usine et livre jusqu'au 3PL français — tout est géré, c'est le plus simple. En **FOB**, l'usine amène au port de départ et le transitaire prend le relais : plus courant chez les établis, plus optimisable, plus de choses à gérer. → concepts: [[Incoterm]]
- **[L20 00:04:25]** `asserted` — **Champs d'une demande de cotation** : incoterm (**EXW** = marchandise encore à l'usine, **FOB** = au port de départ, avec l'adresse du POL), adresse de pick-up (l'usine), adresse de livraison (le 3PL) **avec nom et téléphone du responsable**, date de disponibilité du stock. → concepts: [[Incoterm]]
- **[L20 00:02:55]** `asserted` — **Une cotation à 50 pièces reste valable si on en commande 100** : plus le volume monte, moins c'est cher — l'écart va toujours dans le bon sens. → concepts: [[Valeur perçue et marge x3|Marge]]

## Contradictions repérées

- ⛔ **Un passage tombe sous le gate, et il est écarté** (L17 @00:06:40) : « il y a des astuces pour éviter que le client sache que ça vient de Chine, tout en lui donnant un tracking number ». Dissimuler l'origine de l'expédition contredit frontalement `00_CERVEAU_MERE/04_Conformité HALAL` § 6 — **transparence sur-commande / dropshipping** — et `01_Constantes_Operateur` § 2, qui refuse explicitement « la dissimulation du fonctionnement dropshipping / sur-commande ». Claim **conservée au wiki comme mémoire de ce que la source affirme, jamais transmise à un cerveau**. Ce qui reste utilisable de ce passage : donner un numéro de suivi lisible par le client est un bon geste de service — il n'a pas besoin de masquer quoi que ce soit.
- ⚠️ **Le délai chinois est compatible avec le gate, mais seulement s'il est constaté.** Les 3-5 jours annoncés et le plafond de 10 jours passent très largement sous les 30 jours du gate. Mais `01_Constantes_Operateur` § 3 impose un **délai constaté sur commande test**, jamais un délai annoncé par un prestataire — la règle ne bouge pas, et un 3PL neuf se mesure avant d'être affiché.
- **Le « stock en France » affiché est un argument légitime… à condition d'être vrai** (L21 @00:00:19). Il devient une allégation fausse au sens du gate dès qu'une partie du catalogue part encore de Chine. Aucune source ne traite le cas mixte, qui est pourtant le plus probable pendant la transition.
- **Ouverture d'un sujet absent du vault : où stocke-t-on.** `04_CERVEAU_NICHE_ET_SOURCING` traite le fournisseur, le délai et la marge, mais **rien sur l'entrepôt**. La question ne se pose qu'au passage en stock — donc elle n'a jamais été posée — mais l'arbitrage Chine/France a des conséquences directes sur deux choses que le vault tient déjà : le **délai affichable** (gate) et le **cash disponible pour les ads** (budget de lancement, cerveau INTENTION).
- **Chiffre daté à ne pas figer** — les ~55 jours de bateau sont explicitement liés au détour du canal de Suez « au moment où je tourne cette vidéo ». C'est une conjoncture, pas une constante logistique.

## Dettes de collecte

- **La packing list (L20) est montrée à l'écran, largement caviardée** (« j'ai caché pas mal de trucs parce que c'est une packing list réelle ») — sa structure est décrite mais non lisible.
- **Le modèle de demande de cotation (L20)** est commenté champ par champ à l'écran ; le texte exact n'est pas dicté.
