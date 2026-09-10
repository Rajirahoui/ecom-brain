---
type: livrable
niche: "Arbre à chat"
date: 2026-09-10
cerveau: INTENTION
tags: [ecom, gmc, merchant-center, arbre-a-chat, conformite]
---

# GMC : fiche de saisie du store Chateliers

> **Ce que c'est.** Les chaînes exactes à recopier dans Google Merchant Center et dans les réglages Shopify, telles qu'elles sont publiées sur chateliers.com depuis le 10/09/2026. Règle d'identité littérale (cerveau 01, `Merchant_Center_et_Flux_Produit` § 3 et § 4) : une valeur différente entre deux endroits vaut une valeur absente.
> **Source des valeurs** : `00_CERVEAU_MERE/01_Constantes_Operateur` § 1 (entité, extrait RNE du 10/09/2026) et le [[BRIEF NICHE]] § 0 et § 4 (retour 30 jours).
> **Script qui les a écrites** : `build-theme/remplir_entite.py` (sauvegarde dans `build-theme/backup-pages-2026-09-10/`).

## 1. Identité (Merchant Center → Informations sur l'entreprise)

| Champ GMC | Valeur à taper, au caractère près |
|---|---|
| Nom de l'entreprise (affiché aux acheteurs) | `Chateliers` |
| Site web | `https://chateliers.com` |
| Adresse | `178 Chemin des Postes` · `59120` · `Loos` · `France` |
| Téléphone de l'entreprise | `+33 7 81 23 36 28` |
| Service client : téléphone | `+33 7 81 23 36 28` |
| Service client : e-mail | `contact@chateliers.com` |
| Service client : URL | `https://chateliers.com/pages/contact` |
| Entité juridique (vérification d'identité) | `Raji Rahoui`, entrepreneur individuel, SIREN `109 561 860`, SIRET `109 561 860 00015`, code APE `47.91A`, immatriculé au RNE le 10/09/2026 |
| TVA | `non applicable, article 293 B du CGI` **(hypothèse à confirmer par Raji : si option TVA, corriger d'abord les pages, puis GMC)** |

Où ces chaînes sont déjà publiées : pied de page (toutes les pages), `/pages/contact`, `/policies/contact-information`, `/pages/mentions-legales`, `/policies/legal-notice`, `/pages/cgv` art. 4, `/pages/cgu`, `/pages/suivi-de-commande`, JSON-LD `Organization` de l'accueil.

## 2. Horaires du service client

`du lundi au vendredi, de 9 h à 18 h (heure de Paris)` : pied de page, page contact, policy Coordonnées, page Aide, JSON-LD (`Mo-Fr 09:00-18:00`). **Décision par défaut du 10/09, à confirmer** : Google peut appeler ce numéro pendant ces heures.

## 3. Livraison (Merchant Center → Livraison et retours → Services de livraison)

| Champ GMC | Valeur |
|---|---|
| Pays de livraison | `France` (seul marché actif sur Shopify ; les zones UE 22 € et International 29 € existent dans le profil de livraison mais aucun marché ne les ouvre au checkout) |
| Service 1 | nom `Livraison offerte`, frais `0,00 €`, tous les produits |
| Service 2 | nom `Express`, frais `10,99 €` **(à définir ou à supprimer : aucun délai propre n'est connu, un « Express » sans délai plus court est une promesse vide)** |
| Heure limite de commande | `12:00`, fuseau `Europe/Paris` (page Livraison : « du lundi au vendredi, 12 h (heure de Paris) ») |
| Délai de préparation | **⛔ NE PAS SAISIR** : `{DELAI_PREPARATION}` encore en variable sur la page |
| Délai d'acheminement | **⛔ NE PAS SAISIR** : `{DELAI_ACHEMINEMENT}` encore en variable |

> [!danger] Les trois délais sont le seul point encore vide, et il bloque toute la séquence GMC
> 0 commande sur la boutique au 10/09, donc rien de constaté, donc rien de publié (gate HALAL § 6, cerveau 01 § 3). La page `/pages/livraison` et la policy `shipping-policy` restent en `noindex` tant qu'ils ne sont pas écrits. Le chemin le plus court : activer Shopify Payments (non activé au 10/09, aucune commande ne peut passer), passer la première vraie commande ou une commande test, relever les deux dates, puis remplir les trois jetons par `remplir_entite.py` en ajoutant `{DELAI_PREPARATION}`, `{DELAI_ACHEMINEMENT}`, `{DELAI_TOTAL}` à `VALEURS`, retirer `livraison` et `shipping-policy` des listes de `snippets/ch-schema.liquid`, et recopier les mêmes nombres ici et dans GMC.

## 4. Retours (Merchant Center → Livraison et retours → Règles de retour)

| Champ GMC | Valeur |
|---|---|
| URL de la politique | `https://chateliers.com/pages/retours` |
| Délai de retour | `30` jours à compter de la réception (14 jours légaux, étendus commercialement à 30 : « satisfait ou remboursé ») |
| Frais de retour | `Gratuits` (pris en charge par Chateliers, sans condition de montant) |
| Méthode | retour par transporteur, après validation par e-mail à `contact@chateliers.com` |
| Adresse de retour | `Raji Rahoui, entrepreneur individuel (EI), 178 Chemin des Postes, 59120 Loos, France` |
| Délai de remboursement | `14` jours au plus après réception et inspection |

Cohérence vérifiée le 10/09 : fiche produit (accordéon « Retours, rétractation et contact »), JSON-LD `hasMerchantReturnPolicy` (`merchantReturnDays: 30`, `FreeReturn`), page Retours, policy Remboursement, CGV art. 10, page Aide (question « Et s'il ne l'adopte pas ? »). **Coût assumé par Raji** : le retour d'un colis de 22 kg est à sa charge.

## 5. Flux produit (préparé, pas branché)

- 30 produits (29 ACTIVE, 1 DRAFT `bundle-durabilite`). Aucun n'a de GTIN : `mm-google-shopping.custom_product = true` posé sur les 30 (équivaut à `identifier_exists: false`, pilote § 5 : on n'invente jamais un GTIN).
- `mm-google-shopping.condition = new` sur les 30.
- `mm-google-shopping.google_product_category` : `4997` Meubles pour chats (arbres, griffoirs, muraux, bundles), `500059` Accessoires pour meubles pour chats (poteau de rechange), `5001` Jouets pour chats (jouet à mâcher), `4` Accessoires pour chats (herbe séchée).
- Titres de flux : les métachamps `global.title_tag` existent sur la plupart des fiches (couche de traduction SEO, pilote § 5). À vérifier fiche par fiche au branchement.
- Poids : seul Le Massif porte un poids (22,2 kg), les 29 autres sont à 0 kg. Sans effet sur les frais (tarifs fixes), à remplir avant tout tarif au poids.
- Application de flux : non installée (`Google & YouTube` absent de la liste des apps). Le branchement suit la séquence du § 6.

## 6. Séquence (rappel, cerveau 01 § 2, inchangée)

1. ~~Pages légales complètes~~ : faites le 10/09 **sauf les trois délais**.
2. Activer Shopify Payments et l'e-mail expéditeur (voir § 7).
3. Première commande reçue → délais constatés → page Livraison complète → noindex levé.
4. 14 jours d'incubation SEO à compter des pages complètes.
5. Compte GMC avec les valeurs du § 1, domaine revendiqué, livraison et retours identiques au site (§ 3 et § 4).
6. Flux (app tierce, titre SEO), approbation 48 à 72 h au premier envoi, contrôle des refus.
7. Fiches gratuites activées. Compte Ads 48 h après approbation, liaison en dernier.

## 7. Ce qui reste à la main de Raji (aucune mutation API ne le couvre)

| Geste | Où | Valeur |
|---|---|---|
| Activer Shopify Payments | Paramètres → Paiements | entité EI, SIREN 109 561 860, IBAN. **Sans ça, 0 commande possible, donc 0 délai constaté.** |
| Téléphone de la boutique | Paramètres → Général → Coordonnées de la boutique | `+33 7 81 23 36 28` |
| Nom légal de l'entreprise (facturation) | Paramètres → Général | `Raji Rahoui` |
| E-mail expéditeur des notifications clients | Paramètres → Notifications → E-mail de l'expéditeur | `contact@chateliers.com` (actuellement `vini542378@gmail.com`) |
| Option « Express » 10,99 € | Paramètres → Expédition → zone France | définir un délai propre ou supprimer le tarif |
| Zones UE 22 € et International 29 € | Paramètres → Expédition | supprimer, ou ouvrir les marchés correspondants et étendre les pages : tant que rien n'est tranché, la page Livraison dit « France métropolitaine » et c'est vrai au checkout |
| TVA | à confirmer | franchise 293 B (écrit) ou numéro FR (à corriger partout) |
| Médiateur de la consommation | adhésion à souscrire (art. L612-1) | les CGV disent « désignation en cours » et renvoient à la plateforme européenne ODR |

## 8. Contrôle

`python3 build-theme/verif_pages_legales.py` : noindex uniquement sur Livraison et shipping-policy, aucun jeton sur les pages indexées, coordonnées présentes deux fois (corps + pied de page) sur contact, mentions, suivi et les deux policies, JSON-LD Organization avec téléphone, adresse et horaires, hub `informations-legales` dépublié.
