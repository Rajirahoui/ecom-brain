---
type: spec
title: Prix barré pendant l'offre du jour, et relance panier abandonné, store Chateliers
niche: arbre-a-chat
etape: 3 (offre) puis 6 (build) et 9 (lancement)
created: 2026-10-02
tags: [ecom, offres, promo, email, relance, shopify, halal, arbre-a-chat]
---

# Spec : prix barré pendant l'offre du jour, et relance panier abandonné

Deux chantiers indépendants, validés par Raji le 2026-10-02 en brainstorming. Partie A révisée le même soir sur maquettes : l'encart sans barré est remplacé par le prix barré.

- **A.** Sur la fiche produit, le client voit dès l'arrivée le prix qu'il paiera vraiment avec l'offre du jour, quand le produit seul suffit à la déclencher.
- **B.** Quelqu'un saisit son email au checkout et n'achète pas : il reçoit un rappel à 10 minutes, puis un code de 10 % à 24 heures.

> **La règle qui tient la partie A.** Le prix barré doit être le prix le plus bas pratiqué sur le produit pendant les 30 jours précédents (code de la consommation, art. L112-1-1). Le barré ne s'affiche donc que sur un produit dont le prix n'a pas monté depuis 30 jours, et qui n'a pas déjà été barré dans les 30 derniers jours : le prix remisé d'un passage devient sinon la référence du suivant. C'est le code qui tient ce registre, produit par produit, jamais une décision à la main.

---

## 1. Les décisions de Raji, prises le 02/10

| Sujet | Décision |
|---|---|
| Fiche | Prix habituel barré, prix avec l'offre juste à côté, une ligne « Offre du jour, fin dans » avec le minuteur réel (version 2 des maquettes, validée le 02/10). Rien sur les produits sous le seuil. |
| Produits montés le 01/10 | Aucun barré jusqu'au 31/10, puis barré automatique, sans intervention. La remise reste appliquée au panier entre-temps. |
| Formules | Le barré de la ligne de prix vaut pour le produit seul. Le bouton porte le barré seulement quand le produit seul est sélectionné ; une formule garde son propre affichage. |
| Maquettes | Validées par Raji **avant tout push** sur un thème : `https://claude.ai/artifact/Vw3ATZoxXxcFJcJtbm2i3A`, version 2. |
| Séquence email | Email 1 à 10 minutes, rappel sans code. Email 2 à 24 heures, code 10 %. |
| Code | Un code commun par mois, une utilisation par client, vraie date de fin. Passe par Messaging (Shopify Email), déjà installé. |
| Destinataires | **Tous les clients** qui ont saisi leur email, abonnés ou non. Risque CNIL signalé (prospection sans accord préalable, art. L34-5 du code des postes et des communications électroniques), assumé par Raji. |
| Signature | « L'équipe Chateliers ». |

Décidé sans question, parce qu'une règle écrite le tranche : le code 10 % ne se cumule avec aucune autre remise. Avec l'offre 10 € sur un panier de 120 €, le panier tomberait à x1,86, sous le plancher x2.

## 2. Ce que disent les données (relevé du 02/10)

- **L'offre en cours** : `CH-OFFRE-dix-des-cent-vingt`, remise automatique de commande de 10 € dès 120 € d'achat, fin le 02/10 à 22 h 14. Métachamp `shop.metafields.offre.courante` : `cle`, `titre`, `bandeau`, `bandeau_court`, `badge`, `cible`, `fin`. **Ni `montant` ni `seuil`.**
- **La rotation** (`offres.py`, `ROTATION`) tourne sur trois jours : 10 € dès 120 €, 20 € dès 200 €, 35 € dès 300 €.
- **Produits qui déclenchent seuls** :
  - Jour 1 : 13 fiches, dont le Massif 229, l'arbre 184 cm 199, le 170 cm 199, les sol-plafond 252 (187) et 256 (240), les deux ensembles muraux 153, le parcours 5 éléments 149. Les poteaux de rechange dépendent de la longueur (19,90 à 180). Le parcours 3 éléments, à 119 €, rate le seuil d'un euro.
  - Jour 2 : le Massif et le sol-plafond 256.
  - Jour 3 : aucun.
- **Hausse du 01/10** : 13 produits remontés vers x2,25 (`prix_marge.py`, commit `ea3d4f6`). C'est une raison de plus de ne pas barrer ce mois-ci.
- **Thème MAIN** : `Offres 2026-09-30` (`200899985791`).
- **Rendus du prix sur la fiche** :
  - `sections/ch-fiche-produit.liquid` (fiches génériques) : lignes de prix desktop et mobile, barre collante.
  - `sections/ch-fiche.liquid` (le Massif, codé en dur) : même structure.
  - Le JS existant met à jour `.ch-cta-prix` au changement de variante.
- **Apps** : Messaging (Shopify Email) est installé. Aucune autre app email. Domaine d'envoi authentifié chez OVH depuis le 26/09.
- **Messaging, panier abandonné** :
  - Attente de 10 h par défaut, modifiable dans Flow.
  - Filtre les non-abonnés par défaut, mais le champ « À » accepte « Tous les clients ».
  - Pas d'API publique : la configuration se fait dans l'admin.

## 3. Partie A : le prix barré sur la fiche

### 3.1 Règle d'affichage

Le barré se rend si et seulement si **toutes** ces conditions tiennent :

1. l'interrupteur `shop.metafields.offre.barre_actif` vaut `true` ;
2. `offre.courante` existe, avec `fin`, `montant` et `seuil` renseignés, et `fin` est dans le futur, côté serveur **et** côté navigateur ;
3. le produit porte `product.metafields.offre.barre_fin` égal à la `fin` de l'offre en cours : c'est la marque posée par le moteur d'offres quand le produit est éligible (§ 3.2) ;
4. la variante sélectionnée est disponible et son prix est **supérieur ou égal** au seuil.

Une seule condition manque : la ligne de prix reste celle d'aujourd'hui, sans erreur Liquid.

### 3.2 Le registre d'éligibilité, produit par produit

Deux métachamps produit, écrits seulement par script :

| Métachamp | Sens |
|---|---|
| `offre.libre_des` (date) | le barré ne peut pas commencer avant cette date. Absent : libre. |
| `offre.barre_fin` (date et heure) | la fin de l'offre pendant laquelle ce produit est barré. Le thème la compare à la fin de l'offre en cours. |

Qui les écrit :

- **Initialisation, une fois** : les produits dont un prix a monté depuis le relevé du 30/09 reçoivent `libre_des = 2026-10-31` (30 jours après la hausse du 01/10). Liste au § 2.
- **À chaque pose d'offre** (`offres.py appliquer`) : chaque produit actif dont une variante atteint le seuil, et dont `libre_des` est absent ou passé, reçoit `barre_fin = fin de l'offre` et `libre_des = fin + 30 jours`. Les autres ne sont pas touchés. Une repose de la même offre (relance le même jour) reporte la marque des produits déjà marqués pour l'offre remplacée.
- **À chaque hausse de prix** (`prix_marge.py`) : le produit monté reçoit `libre_des = jour de la hausse + 30 jours`.

### 3.3 Rendu

```
~~229,00 €~~  209,00 €  TTC · Disponible, livraison offerte en France
Offre du jour, fin dans [04 h] [52 m] [26 s]
[ Ajouter au panier · ~~229,00~~ 209,00 € ]
```

- Barré en gris `#8A7860`, barré d'un trait ; prix avec l'offre en encre `#2B1F14`, à la taille du prix actuel (décision 6 du plan offres : le prix reste noir sur la fiche).
- Ligne minuteur : `ch-minuteur` existant, libellé « Offre du jour, fin dans ».
- Bouton : le créneau `<s class="ch-cta-barre">` déjà présent porte le prix habituel, `.ch-cta-prix` le prix avec l'offre, **seulement quand le produit seul est sélectionné**. Une formule choisie garde son propre affichage.
- Les données structurées (JSON-LD) gardent le prix produit réel : la remise est une remise de commande, et le flux Google porte ce même prix.

### 3.4 Pièces

| Pièce | Rôle |
|---|---|
| `barre.py` (nouveau) | fonctions pures de l'éligibilité ; initialisation du registre ; marquage à la pose d'une offre ; interrupteur `--couper` / `--allumer` |
| `offres.py` | `appliquer` appelle le marquage après la pose de la remise |
| `prix_marge.py` | pose `libre_des` sur chaque produit qu'il monte |
| `snippets/ch-prix-offre.liquid` (nouveau) | seul rendu du barré et de la ligne minuteur, sous les mêmes conditions |
| `snippets/ch-prix-offre-js.liquid` (nouveau) | bouton et échéance côté navigateur, rendu une fois par section |
| `sections/ch-fiche-produit.liquid`, `sections/ch-fiche.liquid` | le prix desktop et mobile passe par `ch-prix-offre` |

### 3.5 Cas limites, chacun avec son test

1. Interrupteur coupé : aucun barré nulle part.
2. Métachamp d'offre absent, ou sans `montant` ou `seuil` : aucun barré.
3. `fin` passée côté serveur : aucun barré. Passée page ouverte ou servie depuis le cache : le JS retire barré, ligne minuteur et barré du bouton.
4. Produit monté le 01/10 (`libre_des` au 31/10) : aucun barré avant cette date, même au-dessus du seuil.
5. Produit déjà barré il y a moins de 30 jours : la pose d'une nouvelle offre ne le marque pas.
6. Pose répétée de la même offre le même jour : les produits marqués le restent, rien ne s'empile.
7. Variante sous le seuil : prix normal. Prix exactement égal au seuil : barré.
8. Formule choisie : le bouton n'affiche pas le barré de l'offre.

### 3.6 Contrôle et déploiement

1. Maquettes validées (version 2).
2. Registre initialisé, interrupteur allumé, marquage vérifié par lecture des métachamps.
3. Duplication de MAIN, patch par substitution sur les fichiers tirés, jamais de régénération.
4. Harnais `verif_barre.py` sur les pages servies du thème dupliqué : barré présent si et seulement si le produit est marqué pour l'offre en cours et le prix atteint le seuil ; montants justes ; JSON-LD inchangé ; témoins négatifs (produit monté le 01/10, produit sous le seuil).
5. Vrai panier Storefront : le total du produit seul égale le prix affiché à côté du barré.
6. GO de Raji, publication, puis lecture des diagnostics Merchant Center le lendemain du premier barré (§ 7).

## 4. Partie B : la relance panier abandonné

### 4.1 Séquence

Automatisation « panier abandonné » de Messaging, éditée dans Flow :

1. Déclencheur : le client abandonne son checkout. Champ « À » : **Tous les clients**.
2. Attente de 10 minutes, ou le minimum que Shopify accepte s'il est plus long (à mesurer et à rapporter tel quel).
3. Condition : aucune commande passée depuis. Puis **email 1** : rappel du panier, articles et bouton de retour au checkout, sans code.
4. Attente de 24 heures.
5. Même condition. Puis **email 2** : le code 10 % et sa vraie date de fin.

### 4.2 Le code

| Paramètre | Valeur |
|---|---|
| Nom | mois en clair + 10 : `OCTOBRE10`, `NOVEMBRE10`… |
| Titre admin | `CH-RELANCE-2026-10` |
| Remise | 10 % sur la commande |
| Limite | une utilisation par client, pas de plafond global |
| Cumul | aucun avec les remises de commande ni les remises produit. Cumul livraison laissé ouvert, la livraison est déjà à 0 € par les tarifs. |
| Début | à la création |
| Fin | le 7 du mois suivant à 23 h 59, heure de Paris (décalage horaire exact au changement d'heure) |

Le chevauchement d'une semaine garantit qu'un email parti le dernier jour du mois ne porte jamais un code déjà mort. L'email 2 affiche cette date de fin réelle.

**Plancher** : avant création, `plancher.py` liste les produits dont le multiplicateur est sous x2,23. Avec 10 % de remise, ils passeraient sous x2. Ils sont exclus du code par la liste des produits éligibles, et la liste est rapportée à Raji. Aucun exclu : le code vaut sur tout le catalogue.

**Script `code_relance.py`** :
- `--mois AAAA-MM`, sans écriture par défaut, `--ecrire` pour créer ;
- idempotent : cherche le code avant de le créer, ne crée jamais de doublon ;
- tests dans `test_code_relance.py` : nom tiré du mois, date de fin au 7 du mois suivant avec le bon décalage (heure d'hiver comme d'été), idempotence, liste d'exclusion du plancher.

**Entretien mensuel** : le 1er du mois, lancer `code_relance.py --mois <mois> --ecrire`, puis remplacer le code et la date dans l'email 2 (admin Messaging, pas d'API). Une ligne de rappel au DASHBOARD.

### 4.3 Les emails

- Écrits en français, dans la voix du BRIEF §0, avec le vocabulaire du persona.
- Zéro tiret cadratin. Zéro rareté ou urgence inventée : la seule date citée est la fin réelle du code.
- Signés « L'équipe Chateliers ».
- Lien de désinscription natif de Messaging, conservé.
- Brouillons passés par `marketing-skills:copywriting` puis `humanizer:humanizer`, puis **validés par Raji avant activation**.

### 4.4 Tests

1. Vrais paniers en session navigateur (seul `cart.js` et le checkout font foi) :
   - code seul : 10 % appliqués ;
   - code avec un panier d'au moins 120 € pendant l'offre du jour : relever laquelle des deux remises Shopify retient ;
   - code avec deux articles de la même famille (−50 % sur le second) : idem ;
   - aucun cas ne descend sous le plancher x2.
2. De bout en bout : un checkout abandonné avec une adresse de test. Relever l'heure réelle de l'email 1 et de l'email 2, et appliquer le code reçu dans un vrai panier.
3. L'automatisation reste **désactivée** jusqu'au GO de Raji sur les textes et les tests.

## 5. Gates

- **HALAL** : un barré ne s'affiche que sur un produit éligible au registre (§ 3.2), la référence est toujours le plus bas prix des 30 jours. Le minuteur ne lit que la date de fin réelle. La date du code est réelle. Aucune rareté.
- **Plancher x2** après remise, sur le coût réel : le code ne se cumule pas, et les produits sous x2,23 sont exclus.
- **Pushes** : thème dupliqué seulement jusqu'au GO de Raji. `garde_gmc.py` reste actif. On repousse le même fichier si le storefront ne change pas.
- **Zéro tiret cadratin** sur chaque fichier touché.

## 6. Hors périmètre

- Le vrai barré d'événement daté, avec référence des 30 jours : chantier séparé.
- Relance de navigation (visiteur qui regarde sans aller jusqu'au checkout), SMS, pop-up d'inscription, codes personnels à 48 h (Klaviyo).
- Le code `JULIANN20` (20 % sur les arbres, sans date de fin, créé le 02/10 à 17 h 27). Il met les arbres à x1,80, sous le plancher. Signalé à Raji, non traité ici.

## 7. Risques

- **Prix non concordant chez Google** : le Massif, l'arbre 170 cm, le compact et le parcours 5 éléments sont dans la campagne Shopping active. Google peut lire « 229 € barré, 209 € » sur la page alors que le flux dit 229 €, et suspendre le produit. Parade : JSON-LD au prix réel, lecture des diagnostics Merchant Center le lendemain du premier barré, et `barre.py --couper` qui éteint le barré partout en une commande.

- **Session parallèle** : `test_offres.py` et `verif_offres.py` portent des modifications non commitées le 02/10 (lecture du texte imbriqué du bandeau). Relire l'état de ces fichiers avant toute écriture, et bâtir dessus sans les écraser.
- **Délai d'abandon** : si Shopify impose plus de 10 minutes avant de déclarer l'abandon, on prend son minimum et on rapporte le chiffre mesuré.
- **Fuite du code commun** sur les sites de codes promo : limitée par la rotation mensuelle, acceptée par Raji.
- **Risque CNIL** sur l'envoi aux non-abonnés : décision de Raji, consignée au § 1.
