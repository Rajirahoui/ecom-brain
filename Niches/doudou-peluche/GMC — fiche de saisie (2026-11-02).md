---
type: livrable
niche: "Doudou et peluche"
date: 2026-11-02
cerveau: INTENTION
tags: [ecom, gmc, merchant-center, calinuage, conformite]
---

# GMC : fiche de saisie du store Calinuage

> **Ce que c'est.** Les chaînes exactes à recopier dans Merchant Center, telles qu'elles sont publiées sur calinuage.com. Règle d'identité littérale (cerveau 01, `Merchant_Center_et_Flux_Produit` § 3 et § 4) : une valeur différente entre deux endroits vaut une valeur absente.
> **Source des valeurs** : `00_CERVEAU_MERE/01_Constantes_Operateur` § 1 (entité, RNE du 10/09/2026), [[BRIEF NICHE]] § 0, décisions de Raji du 22/10 (`Plan, pages légales et footer GMC (2026-10-22).md`).
> **Modèle suivi** : `Niches/arbre-a-chat/GMC — fiche de saisie (2026-09-10).md` (store Chateliers).
> **Vérifié sur le live et l'Admin API le 2026-11-02** : pages légales 200, trois délais présents, retours « gratuit, sans condition de montant », remboursement « quatorze jours », zone de livraison unique `France` avec `Standard` à 0,00 €, 5 fiches ACTIVE contrôlées `availableForSale: true`.

## 1. Identité (Merchant Center → Informations sur l'entreprise)

| Champ GMC | Valeur à taper, au caractère près |
|---|---|
| Nom de l'entreprise (affiché aux acheteurs) | `Calinuage` |
| Site web | `https://calinuage.com` |
| Adresse | `178 Chemin des Postes` · `59120` · `Loos` · `France` |
| Téléphone de l'entreprise | `+33 7 81 23 36 28` |
| Service client : téléphone | `+33 7 81 23 36 28` |
| Service client : e-mail | `contact@calinuage.com` |
| Service client : URL | `https://calinuage.com/pages/contact` |
| Entité juridique (vérification d'identité) | `Raji Rahoui`, entrepreneur individuel, SIREN `109 561 860`, SIRET `109 561 860 00015`, code APE `47.91A`, immatriculé au RNE le 10/09/2026 |
| TVA | `non applicable, article 293 B du CGI` (franchise en base, confirmé par Raji le 14/09) |
| Horaires du service client | `du lundi au vendredi, de 9 h à 18 h (heure de Paris)` |

Où ces chaînes sont déjà publiées : pied de page, `/pages/contact`, `/policies/contact-information`, `/pages/mentions-legales`, `/policies/legal-notice`, `/pages/cgv`, `/pages/retours`.

## 2. Livraison (→ Livraison et retours → Services de livraison)

> [!check] Saisi et enregistré dans GMC le 2026-11-02
> Politique `Livraison offerte France` : France seule, `All Products`, délais manuels (jamais « By carrier », qui exigerait un entrepôt et un contrat transporteur), cutoff `12:00 PM` `(GMT+01:00) Paris`, préparation `1` à `3`, acheminement `3` à `17`, `Mon – Fri` des deux côtés, frais `Free shipping` en EUR sans condition de montant. Google affiche `4-20 business days`.

| Champ GMC | Valeur |
|---|---|
| Pays de livraison | `France`, et rien d'autre. Un seul marché, une seule zone (profil Shopify contrôlé le 02/11 : zone `France`, méthode `Standard` à 0,00 €) |
| Service unique | nom `Livraison offerte`, frais `0,00 €`, tous les produits |
| Heure limite de commande | `12:00`, fuseau `Europe/Paris` |
| Délai de préparation | `1 à 3 jours ouvrés` |
| Délai d'acheminement | `3 à 17 jours ouvrés` |
| Délai total annoncé | `4 à 20 jours ouvrés` à compter du paiement |

> [!warning] Délai fournisseur, pas constaté
> Même écart assumé que sur Chateliers : aucune commande réelle livrée, la décomposition vient des fenêtres relevées au sourcing. Le plafond de 30 jours du gate HALAL tient (20 j ouvrés ≈ 28 j calendaires). À rejouer dès la première commande livrée, dans GMC **et** sur `/pages/livraison`.

## 3. Retours (→ Livraison et retours → Règles de retour)

| Champ GMC | Valeur |
|---|---|
| URL de la politique | `https://calinuage.com/pages/retours` |
| Délai de retour | `14` jours à compter de la réception |
| Frais de retour | `Gratuits` (pris en charge par Calinuage, sans condition de montant) |
| Méthode | retour par transporteur, après validation par e-mail à `contact@calinuage.com` |
| Adresse de retour | `Raji Rahoui, entrepreneur individuel (EI), 178 Chemin des Postes, 59120 Loos, France` |
| Délai de remboursement | `14` jours au plus après réception de l'article retourné, ou preuve d'expédition si antérieure |
| Échanges | `Not accepted` dans GMC : le site rembourse (satisfait ou remboursé), l'échange n'est proposé que sur article défectueux, qui relève de la garantie et non de la politique de retour |
| Condition acceptée | `New only` : la page exige « état d'origine et complet », « état neuf, en état d'être remis sur le marché » |
| Exception | doudous brodés au prénom : ni repris ni échangés (art. L221-28), défaut couvert. Affiché avant l'achat |

> [!important] 14 et pas 30, pour l'instant
> Décision du 22/10 : `14` le temps de la validation Merchant Center, parce que les images de synthèse portent « Retours 14 jours ». Le jour du passage à 30 (`JOURS = 30` dans `build-theme/donnees/delai_retour.py`, relance, push, `legal.py`), **GMC se corrige le même jour** : un écart site/GMC sur le délai de retour est un motif de refus.

## 4. Domaine et flux

- Revendication du domaine : par l'app `Google & YouTube` si elle est installée, sinon balise HTML dans le thème. Sans revendication, aucun produit ne diffuse.
- Flux : pas encore branché. GTIN inexistant sur ce catalogue → `identifier_exists: false` (métachamp `mm-google-shopping.custom_product = true`), `condition = new`, `google_product_category` de la famille Jouets en peluche. À poser avant la première soumission.
- Images du flux : image principale = packshot produit seul. Exclure du flux toute image portant du texte incrusté (statiques Meta, cartes émotionnelles) et toute photo de scène avec une personne.

## 5. Ce qui reste à la main de Raji (hors API)

| Geste | Où | Valeur |
|---|---|---|
| **Cocher l'attestation de la politique de retour et enregistrer** | GMC → Return policies → formulaire déjà rempli (fenêtre Chrome de debug) | « I confirm the information I entered matches the return policy on my website » puis `Save`. Le formulaire est rempli et vérifié contre le live, seule la case d'attestation reste, elle engage Raji |
| Nom légal de l'entreprise | Paramètres → Général | `Raji Rahoui`, champ `company` de l'adresse de facturation **vide** au 02/11 |
| E-mail expéditeur des notifications | Paramètres → Notifications | `contact@calinuage.com`, à vérifier, c'est le geste le plus visible pour un examinateur |
| Shopify Payments | Paramètres → Paiements | actif sinon les fiches repassent « Épuisé » (les 5 ACTIVE contrôlées le 02/11 sont `availableForSale: true`) |
| Médiateur de la consommation | adhésion art. L612-1 | CGV en « désignation en cours » + plateforme ODR, comme Chateliers |

## 6. Contrôle

`python3 Niches/doudou-peluche/build-theme/outils/verif_legal.py` doit rester vert avant toute soumission, et après chaque changement de délai.
