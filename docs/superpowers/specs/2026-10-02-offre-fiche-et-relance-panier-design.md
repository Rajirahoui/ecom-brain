---
type: spec
title: Encart offre du jour sur la fiche, et relance panier abandonné, store Chateliers
niche: arbre-a-chat
etape: 3 (offre) puis 6 (build) et 9 (lancement)
created: 2026-10-02
tags: [ecom, offres, promo, email, relance, shopify, halal, arbre-a-chat]
---

# Spec : encart « offre du jour » sur la fiche, et relance panier abandonné

Deux chantiers indépendants, validés par Raji le 2026-10-02 en brainstorming.

- **A.** Sur la fiche produit, le client voit dès l'arrivée le prix qu'il paiera vraiment avec l'offre du jour, quand le produit seul suffit à la déclencher.
- **B.** Quelqu'un saisit son email au checkout et n'achète pas : il reçoit un rappel à 10 minutes, puis un code de 10 % à 24 heures.

> **La règle qui tient la partie A.** Le prix de la fiche n'est jamais barré par l'offre du jour. L'offre est une remise de commande conditionnée à un seuil, qui revient tous les trois jours. Un barré à chaque passage ferait du prix le plus bas des 30 derniers jours le prix remisé, et barrer le prix normal deviendrait illégal dès le deuxième passage (code de la consommation, art. L112-1-1). L'encart dit donc le prix au panier, sans barrer : c'est vrai tous les jours, et le barré à pleine taille reste disponible pour un vrai événement daté.

---

## 1. Les décisions de Raji, prises le 02/10

| Sujet | Décision |
|---|---|
| Fiche | Encart « Avec l'offre du jour : 189,00 € » sous le prix, sans barré, minuteur réel. Rien sur les produits sous le seuil. |
| Maquettes | Les maquettes de l'encart sont validées par Raji **avant tout push** sur un thème. |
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

## 3. Partie A : l'encart sur la fiche

### 3.1 Règle d'affichage

L'encart se rend si et seulement si **toutes** ces conditions tiennent :

1. `offre.courante` existe, avec `fin`, `montant` et `seuil` renseignés ;
2. `fin` est dans le futur, côté serveur **et** côté navigateur (la page peut être servie depuis le cache après l'échéance) ;
3. le produit est dans la cible (`cible == 'tout'`, ou une collection du produit porte ce handle) ;
4. la variante sélectionnée est disponible et son prix est **supérieur ou égal** au seuil (même règle que `greaterThanOrEqualToSubtotal` de la remise).

Une seule condition manque : rien ne s'affiche, sans erreur Liquid et sans espace vide.

### 3.2 Rendu

```
199,00 €                               prix inchangé, noir, jamais barré
+-------------------------------------+
| Avec l'offre du jour : 189,00 €     |
| 10 € de remise dès 120 € d'achat,   |
| appliquée automatiquement au panier |
| Fin dans 05:12:33                   |  minuteur existant, date réelle
+-------------------------------------+
```

- Le prix affiché vaut `variant.price` moins `montant`. Les deux sont TTC.
- Le texte de la condition reprend le montant et le seuil, lus dans le métachamp, jamais écrits en dur.
- Les couleurs et la taille du chiffre se choisissent sur les maquettes. La décision 6 du plan offres (« le prix reste noir sur la fiche ») vaut pour le prix produit. Le chiffre de l'encart peut être terracotta si Raji le retient sur maquette.
- Pas d'encart dans la barre collante.

### 3.3 Pièces

| Pièce | Rôle |
|---|---|
| `offres.py` | écrit en plus `montant` et `seuil` dans le métachamp. Tests dans `test_offres.py`. |
| `snippets/ch-offre-fiche.liquid` (nouveau) | seul rendu de l'encart. Paramètres : `product`, `variant`. Porte `data-ch-seuil`, `data-ch-montant`, `data-ch-fin`. Réutilise `ch-minuteur` pour le décompte. |
| `sections/ch-fiche-produit.liquid` | appel du snippet sous la ligne de prix, en desktop et en mobile |
| `sections/ch-fiche.liquid` | idem pour le Massif |
| JS de variante (dans les deux sections) | au changement de variante, recalcule le prix de l'encart et le montre ou le cache selon le seuil ; le cache aussi quand le décompte atteint zéro |

Le plan offres du 30/09 disait (décision 8) : minuteur dans le bandeau, l'en-tête des formules et le tiroir, « nulle part ailleurs ». La demande du 02/10 ajoute la fiche, à consigner dans le plan offres.

### 3.4 Cas limites, chacun avec son test

1. Métachamp absent, ou sans `montant` ou `seuil` : rien.
2. `fin` passée côté serveur : rien.
3. `fin` passée pendant que la page est ouverte, ou page servie depuis le cache : le JS retire l'encart.
4. Produit hors cible : rien.
5. Poteau de rechange : variante courte sous le seuil, puis variante longue au-dessus. L'encart apparaît, le prix suit, retour en arrière : il disparaît.
6. Prix exactement égal au seuil : l'encart s'affiche.
7. Variante indisponible : rien.
8. Jour 3 (35 € dès 300 €) : aucun encart sur aucune fiche.

### 3.5 Contrôle et déploiement

1. Maquettes (artifact), desktop et mobile, sur deux fiches réelles (l'arbre 184 cm et un poteau), avec au moins deux variantes de couleur pour le chiffre. **Validation de Raji.**
2. Duplication de MAIN (`dupliquer_theme.py`), contrôle de la liste des fichiers, patch par substitution sur les fichiers tirés du thème. Jamais de régénération par un générateur.
3. `verif_offres.py` étendu, sur les pages servies du thème dupliqué :
   - l'encart est présent si et seulement si le prix est au moins égal au seuil ;
   - le chiffre affiché égale le prix moins le montant ;
   - l'encart est absent quand l'échéance est passée ;
   - témoin négatif : une fiche sous le seuil.
4. Vrai panier en session navigateur (Playwright), produit seul au-dessus du seuil : le total après remise égale le chiffre de l'encart.
5. GO de Raji, puis publication.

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

- **HALAL** : aucun barré sur la fiche. Le minuteur ne lit que la date de fin réelle. La date du code est réelle. Aucune rareté.
- **Plancher x2** après remise, sur le coût réel : le code ne se cumule pas, et les produits sous x2,23 sont exclus.
- **Pushes** : thème dupliqué seulement jusqu'au GO de Raji. `garde_gmc.py` reste actif. On repousse le même fichier si le storefront ne change pas.
- **Zéro tiret cadratin** sur chaque fichier touché.

## 6. Hors périmètre

- Le vrai barré d'événement daté, avec référence des 30 jours : chantier séparé.
- Relance de navigation (visiteur qui regarde sans aller jusqu'au checkout), SMS, pop-up d'inscription, codes personnels à 48 h (Klaviyo).
- Le code `JULIANN20` (20 % sur les arbres, sans date de fin, créé le 02/10 à 17 h 27). Il met les arbres à x1,80, sous le plancher. Signalé à Raji, non traité ici.

## 7. Risques

- **Session parallèle** : `test_offres.py` et `verif_offres.py` portent des modifications non commitées le 02/10 (lecture du texte imbriqué du bandeau). Relire l'état de ces fichiers avant toute écriture, et bâtir dessus sans les écraser.
- **Délai d'abandon** : si Shopify impose plus de 10 minutes avant de déclarer l'abandon, on prend son minimum et on rapporte le chiffre mesuré.
- **Fuite du code commun** sur les sites de codes promo : limitée par la rotation mensuelle, acceptée par Raji.
- **Risque CNIL** sur l'envoi aux non-abonnés : décision de Raji, consignée au § 1.
