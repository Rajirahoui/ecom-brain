---
type: recette
title: Recette — montage des flows email Klaviyo sur un store
cerveau: META
created: 2026-09-26
updated: 2026-09-27
tags: [email, klaviyo, flows, popup, retention, recette]
reference: raw/montages/2026-09-03-olyvor-setup-flows-email-klaviyo.md
---

# ✉️ Recette — montage des flows email Klaviyo

> **Quand on la lit** : Raji demande de « refaire le montage mail », « les flows », « Klaviyo » ou « le popup » pour un store.
> **Ce qu'elle produit** : 3 flows (Bienvenue, Abandon de checkout, Post-achat), 1 popup de capture et un code de bienvenue, sur un compte Klaviyo propre au store, avec un domaine d'envoi authentifié. Tout est créé en brouillon ; l'activation appartient à Raji.
> **D'où elle vient** : le montage d'Olyvor (olyvor.com, 2026-09-03, vault Obsidian Google Ads), rejoué ici sans ce qui était propre au produit. Snapshot intégral : `raw/montages/2026-09-03-olyvor-setup-flows-email-klaviyo.md`. Stratégie de départ : la vidéo de Tom Boeglin « 10 flows emailing indispensables » — transcript `raw/transcripts/2026-09-03-tom-boeglin-10-flows-emailing-klaviyo.md`, synthèse `wiki/sources/2026-09-03-tom-boeglin-10-flows-emailing-klaviyo`.
> **Le pourquoi** (RGPD, rétention, anti-patterns) : [[05_CERVEAU_META_ADS/Retention_Email_et_SMS]]. **Hub** : [[05_CERVEAU_META_ADS/00_Cerveau META]].

> [!warning] Lire le snapshot Olyvor avec ce filtre
> C'est un journal de chantier : plusieurs sections y sont **périmées par des décisions prises plus bas le même jour**. Ce qui fait foi : la règle « aucun délai de transit dans les mails » (§1 du snapshot), la décision images finale (second §10), la mise en service (second §11) et le popup (§12). Les textes de mails des §2 à §4 portent encore « 5 à 15 jours ouvrés », retiré ensuite. Le §4bis (9 visuels, dont 5 générés) a été annulé par la décision « packshot partout ».

## 1. Ce qu'on monte, et ce qu'on laisse pour plus tard

On monte trois flows sur les dix de la vidéo : ceux qui rapportent dès le premier visiteur. Les sept autres attendent des données (§8).

| Flow | Déclencheur | Pourquoi dès le lancement |
|---|---|---|
| Bienvenue | inscription à la liste via le popup | chaque inscrit reçoit le code tout de suite |
| Abandon de checkout | métrique `Checkout Started` | le flow le plus proche de l'achat ; il travaille dès le premier paiement avorté |
| Post-achat | métrique `Placed Order` | le taux d'ouverture dépasse 60 % entre la commande et la réception (Tom Boeglin, `asserted`) : c'est là que se gagne la confiance et que s'évitent les remboursements |

Coût : zéro sur le plan gratuit (§6). C'est ce qui justifie de monter dès le lancement, alors que la fiche Rétention plaçait le démarrage vers 5 000 € de CA par jour. La contradiction est consignée dans [[05_CERVEAU_META_ADS/Retention_Email_et_SMS]] §1.

## 2. Ce que seul Raji peut faire

Le reste se fait sans lui poser de question. Ces cinq gestes lui reviennent :

1. **Créer le compte Klaviyo** du store (connexion Google avec l'adresse officielle du store) et **installer l'intégration Shopify**.
2. **Créer la clé API privée**, avec les portées du §3.2. Klaviyo n'affiche sa valeur **qu'une fois**, à la création : elle se colle tout de suite dans le fichier `.env`, sinon il faut la supprimer et en refaire une.
3. **Poser les enregistrements DNS** chez le registrar (OVH pour Olyvor). Nous fournissons les valeurs exactes (§3.3).
4. **Choisir l'opt-in simple ou double** (§3.4). Olyvor : simple.
5. **Activer** : les flows par API sur son OK explicite, et **publier le popup** dans l'interface, car l'API ne sait pas publier un formulaire.

## 3. Le montage, dans l'ordre

### 3.1 Identifier le store et relever les faits

- `switch-shop` puis `get-shop-info` avant toute écriture Shopify (invariant de `CLAUDE.md`). Le mapping niche ↔ store vit dans `🗂️ DASHBOARD.md`.
- Remplir la **table des faits vérifiés**, lue sur le store le jour même. Rien d'autre n'entre dans un mail.

| Fait | Valeur | Lu où |
|---|---|---|
| Produit(s) mis en avant, variantes | | fiche produit |
| Caractéristiques citables (chiffres, contenu de la boîte, limites d'usage) | | fiche produit |
| Délai de **préparation** | | politique d'expédition |
| Délai de **transit** | hors des mails si la page donne un tableau par destination (règle ci-dessous) | politique d'expédition |
| Frais de port | | politique d'expédition |
| Suivi | | politique d'expédition |
| Retours (durée, conditions) | | politique de retour |
| Contact (email, téléphone, adresse) | | mentions légales |
| Voix, vocabulaire, objection n°1 | | `BRIEF NICHE` §0 et §1 |

**Interdits faute de source** tant que le store n'a pas de commandes : avis, note moyenne, « déjà X clients », comptes de réseaux sociaux qui n'existent pas.

> [!danger] Règle du délai — décidée sur Olyvor le 2026-09-03
> Un mail n'annonce **jamais** un délai plus court que la page d'expédition. Si la page donne un tableau par destination, les mails n'écrivent **aucun délai de transit** : ils donnent le délai de préparation et renvoient vers `https://<domaine>/policies/shipping-policy`. Si le délai réel change, on corrige la page d'abord, les mails ensuite.

### 3.2 Clé API et outillage

La clé privée s'appelle `claude-flows-api` et porte **11 portées restreintes** :

- écriture : flows, templates, lists, profiles, segments, subscriptions, forms, images, coupons ;
- lecture seule : metrics, events ;
- **aucune** portée sur les comptes, la facturation, les webhooks ou la configuration de l'expéditeur.

Elle vit dans `~/.claude/<store>-klaviyo.env`, en `chmod 600`, hors git, avec trois variables : `KLAVIYO_PUBLIC_KEY` (le Site ID), `KLAVIYO_PRIVATE_KEY` et `KLAVIYO_REVISION` (`2026-07-15` au montage Olyvor).

Les appels passent par un wrapper `curl` d'une vingtaine de lignes : `GET`, `POST`, `PATCH` ou `DELETE`, avec les en-têtes `Authorization: Klaviyo-API-Key …`, `accept: application/vnd.api+json` et `revision`. La version Olyvor, figée sur un seul compte, est dans `raw/montages/2026-09-03-olyvor-klaviyo-api.sh`. **Posé le 2026-09-27 pour Estrora, paramétré par store** : `_Scripts/klaviyo-api.sh <store> GET /api/lists/`. Il refuse un nom de store hors `[a-z0-9-]` et tout chemin qui ne commence pas par `/api/`, pour que la clé ne parte jamais vers un autre hôte. Tests : `python3 _Scripts/test_klaviyo_api.py`.

**Outillage du montage Estrora, à copier pour le store suivant** — `Niches/luminaires/emails/` :
- `build_emails.py` génère les 9 templates (HTML en tables, texte brut, `index.json`) à partir du fichier de montage du store, qui reste la seule source du texte ;
- `apercu.py` construit la page de relecture (les 9 mails, le popup sur ordinateur et sur mobile) ;
- `klaviyo_montage.py templates · image · flows · form` crée tout par API, cherche avant de créer et garde les identifiants dans `klaviyo-ids.json`. Il sert d'exemple complet du format `definition` des flows et des formulaires.

Si Raji préfère coller la clé dans le chat plutôt que dans le fichier, c'est possible : la ranger aussitôt dans le `.env`, sans la réafficher. Elle reste toutefois dans l'historique de la conversation. Le 2026-09-27, la clé fournie avait un accès complet : la remplacer par une clé restreinte une fois le montage fini.

### 3.3 Domaine d'envoi authentifié

Sans lui, les mails partent du domaine partagé de Klaviyo, et la délivrabilité souffre dès le départ.

| Type | Sous-domaine | Valeur | Rôle |
|---|---|---|---|
| NS ×4 | `envoi` | `ns1.klaviyo.com` à `ns4.klaviyo.com` | délègue `envoi.<domaine>` à Klaviyo (routage dynamique : DKIM et SPF gérés par eux) |
| TXT | racine | `klaviyo-site-verification=<SITE_ID>` | prouve que le domaine est à nous |
| TXT | `_dmarc` | `v=DMARC1; p=none` | DMARC en observation |

- Ne **rien** toucher d'autre : le SPF existant, les MX de la boîte de contact, le A de Shopify, le CNAME `www` et la vérification Google restent tels quels.
- `p=none` au départ. Passer à `p=quarantine`, puis `p=reject`, seulement après quelques semaines d'envois propres.
- Vérifier dans Klaviyo que le domaine passe **Actif** avant d'activer quoi que ce soit.

### 3.4 Liste et consentement

- La liste `Email List` est alimentée par le popup et déclenche le flow Bienvenue.
- Opt-in **simple** (choix de Raji sur Olyvor) : le code part immédiatement, sans mail de confirmation. C'est licite en France si la mention de consentement figure sous le bouton, **non pré-cochée**. Raji peut préférer le double opt-in sur un autre store.
- Politique de confidentialité : y mentionner Klaviyo comme sous-traitant (fiche Rétention §4).

### 3.5 Code de bienvenue

Le créer sur Shopify : `BIENVENUE10`, −10 %, **une utilisation par client**, **sans date d'expiration**. Une expiration inventée serait de la fausse urgence. Calculer sa valeur au prix réel et la noter : c'est ce que le flow Abandon sacrifie s'il donne le code trop tôt.

### 3.6 Direction artistique des mails

- Couleurs lues dans `config/settings_data.json` du thème, **jamais inventées**. Le bouton reprend la couleur exacte du bouton « Ajouter au panier », l'accent reprend `theme_color`, les encadrés et le texte reprennent les réglages du panier, l'encadré du code reprend la couleur « offre spéciale ».
- Le logo est le réglage `logo` du thème, servi par le CDN Shopify.
- **Images : le packshot sur fond blanc, et rien d'autre, dans les 9 mails** (décision finale Olyvor). Photos réelles uniquement : une image IA du produit inventerait des détails absents du produit livré. Elles sont hébergées sur le CDN Shopify (`stagedUploadsCreate` puis `fileCreate`), pas chez un tiers.
- **Post-achat : aucun bouton d'achat**, la personne a déjà payé. Seulement des liens texte (page Livraison, contact, désinscription).
- **Mode sombre — décidé sur Estrora le 2026-09-27, sur test réel.** L'app Gmail de l'iPhone inverse tout le mail : fond crème en noir, bouton foncé en blanc, et laisse les images telles quelles, d'où un pavé clair autour d'un logo opaque. Aucune balise ne l'en empêche. Trois parades, toutes dans `Niches/luminaires/emails/build_emails.py` :
  1. `<meta name="color-scheme" content="light only">` + `supported-color-schemes` + `:root{color-scheme:light only}` : Apple Mail garde la charte exacte ;
  2. **logo PNG transparent avec un halo de la couleur de la carte** : invisible sur la carte, il détoure les lettres quand le fond passe au sombre ;
  3. **bouton protégé** : fond doublé d'un `background-image:linear-gradient(C,C)` (Gmail n'inverse jamais une image de fond) et texte dans deux `span` de fusion (`u + .body .gm-screen{background:#000;mix-blend-mode:screen}` puis `.gm-difference` en `difference`, `<body class="body">` obligatoire). Cette astuce ne garde intact que le **texte clair**.
  Forcer tout le mail en crème dans Gmail (fonds en dégradé + contenu ré-inversé par `multiply` et `difference`) a été testé : Raji a préféré la version ci-dessus.

### 3.7 Les 9 templates

Les créer d'abord dans la **bibliothèque** de templates (`welcome-1` à `welcome-3`, `checkout-1` à `checkout-3`, `postachat-1` à `postachat-3`). Klaviyo les clone ensuite dans les flows. Leur contenu : §4.

### 3.8 Les 3 flows — créés par API, en brouillon

| Flow | Déclencheur | Filtre d'entrée | Séquence enregistrée |
|---|---|---|---|
| Bienvenue — popup 10 % | inscription à `Email List` | `Placed Order` = 0 depuis l'entrée | mail 1 → 2 j → mail 2 → 3 j → mail 3 |
| Abandon de checkout | `Checkout Started` | `Placed Order` = 0 depuis l'entrée | 1 h → mail 1 → 1 j → mail 2 → 2 j → mail 3 |
| Post-achat | `Placed Order` | aucun | 1 h → mail 1 → 3 j → mail 2 → 18 j → mail 3 |

- **Abandon, mail 3** : filtre supplémentaire. Le code ne part **qu'aux profils non inscrits** à la liste. Un inscrit a déjà le code : le lui « offrir » serait malhonnête.
- **Aucune réduction dans les 24 premières heures** d'un abandon (Tom Boeglin, `asserted`) : sinon on sacrifie la marge sur des gens qui auraient acheté au prix plein.
- **Post-achat, mail 1 à H+1** : il ne double pas la confirmation Shopify et ne répète pas le récapitulatif.
- **Post-achat, mail 3** : il tombe **après la réception la plus tardive possible**, soit préparation + transit maximal de la page d'expédition + une marge. Olyvor : 2 j + 15 j, donc J+21.
- Vérifier d'abord que les métriques Shopify remontent (`Placed Order`, `Checkout Started`, `Viewed Product`, `Fulfilled Order`…). `Added to Cart` n'existe pas sans un bout de code supplémentaire, inutile pour ces trois flows.

### 3.9 Le popup — créé par API, publié par Raji

| Réglage | Valeur |
|---|---|
| Titre | 10 % sur votre première commande |
| Sous-titre | le code tout de suite, plus deux faits vrais du store (livraison, retours…) |
| Champ / bouton | adresse e-mail / « Recevoir mon code » |
| Mention légale | sous le bouton, non pré-cochée : acceptation des e-mails, désinscription en un clic |
| Déclenchement | `delay` 10 s **ou** `scroll_percentage` 35 %, le premier des deux (`rule_based_trigger_evaluation: any`) |
| Fréquence | une fois par visiteur tous les 30 jours |
| Exclusions | tunnel de paiement, profils déjà inscrits |
| Étapes | 2 : la capture, puis une confirmation qui affiche `BIENVENUE10` |
| Objectif | ≥ 3 % de soumission ; en dessous, retravailler l'offre avant le design (seuil Tom Boeglin, `asserted`) |

**Pas d'affichage immédiat**, même si Raji le demande. Trois raisons :

1. Le trafic est payé : un panneau à 0 seconde fait fermer l'onglet, pas le popup.
2. « 10 % » sur un produit pas encore vu ne donne aucune raison de laisser son adresse.
3. Google pénalise les interstitiels qui masquent la page de destination : un risque à ne pas prendre sur un compte Ads neuf.

Le déclencheur au défilement touche le visiteur engagé avant les 10 secondes. Le live EcomBoss avec Rayan place le popup à 30-40 s (`wiki/sources/2026-08-20-ecom-boss-lives-redif-10-02-2025-e-mailing-klaviyo-avec-rayan`). Aucune des deux valeurs n'est mesurée : à A/B tester quand le trafic le permettra.

> [!important] Store avec bandeau cookies maison : 20 s après le choix des cookies — décision de Raji, Estrora, 2026-10-04
> À 10 s ou 35 % de défilement, le popup tombait juste après le bandeau : sur mobile, 35 % d'une fiche se parcourt en quelques secondes. Deux panneaux d'affilée, c'est trop. Le formulaire passe sur « Only show on custom trigger » (dans l'interface, piège 14) et le thème l'ouvre 20 s après le signal du bandeau, choix fait ou bandeau pas affiché. Code et règles : `Niches/luminaires/theme/snippets/estrora-popup-klaviyo.liquid` ; banc d'essai hors ligne : `Niches/luminaires/build-theme/test_popup_cookies.mjs`.

☪️ Pas de compte à rebours, pas de « plus que X en stock », pas de roue de la fortune.

### 3.10 Aperçu, test, activation

1. Publier un aperçu des 9 mails rendus (Artifact) pour que Raji les relise.
2. S'envoyer un test de chaque mail (Klaviyo → *Aperçu et test*) : rendu, variables, et surtout `{{ event.extra.checkout_url }}` dans les mails d'abandon, qui doit produire un vrai lien de reprise du panier. Par API : une liste « tests internes » avec la seule adresse de Raji, une campagne par variante (`send_options.use_smart_sending: false`, sinon la seconde ne part pas), puis `campaign-send-jobs`. Raji regarde **sur son téléphone, en mode sombre**. **Jamais par le connecteur Gmail** : il retire styles, fonds, classes et images avant l'envoi, et les variantes arrivent identiques.
3. Activer les flows **un par un**, par API, **sur OK explicite de Raji**. Raji publie le popup dans *Site web → Formulaires d'inscription → Publier*.

## 4. Les 9 mails — le rôle de chacun

Le texte se réécrit pour chaque store à partir de la table des faits (§3.1) et de la voix du BRIEF. Ce qui se reprend d'un store à l'autre, c'est le **rôle** de chaque mail. Les textes intégraux d'Olyvor sont aux §2 à §4 du snapshot, à lire avec le filtre de l'encadré du haut.

| # | Délai | Rôle | Contenu |
|---|---|---|---|
| Bienvenue 1 | immédiat | livrer le code | le code, où le saisir, une utilisation par client ; deux faits rassurants et vrais (port, retours) ; bouton « Utiliser mon code » vers le lien de réduction Shopify `https://<domaine>/discount/BIENVENUE10?redirect=/collections/all`, qui applique le code tout seul |
| Bienvenue 2 | J+2 | **qualifier honnêtement** | pour qui le produit est fait, et pour qui il ne l'est pas, ce qui évite un retour ; rappel du code |
| Bienvenue 3 | J+5 | lever l'objection n°1 | répondre franchement à la question la plus posée (BRIEF §1), limites comprises ; « si vous préférez attendre, le code reste actif » |
| Abandon 1 | H+1 | rappel simple | « quelque chose vous a interrompu » ; lien de reprise ; répondre à ce mail pour toute question. Aucune remise |
| Abandon 2 | J+1 | les 3 questions d'avant-achat | livraison (préparation, puis renvoi à la page), retours, puis l'objection propre au produit (sécurité, taille, compatibilité…). Aucune remise |
| Abandon 3 | J+3 | la remise, pour qui ne l'a pas | le code (non-inscrits seulement), puis « si ce n'est pas le prix, dites-nous ce qui vous bloque ; on vous répondra honnêtement, quitte à vous dire que ce n'est pas pour vous » |
| Post-achat 1 | H+1 | le calendrier | ce qui va se passer et quand : préparation, mail de suivi, renvoi vers la page d'expédition ; « une question d'ici là ? répondez à ce mail ». Pas de récapitulatif |
| Post-achat 2 | J+3 | préparer l'arrivée | guide d'utilisation : la précaution qui évite la vraie erreur, l'usage prévu et ce qui en sort, le contenu de la boîte |
| Post-achat 3 | après réception | entretien et retour client | comment garder le résultat dans le temps (prépare le rachat des consommables) ; « vous êtes parmi nos premiers clients : le produit fait-il ce que vous attendiez ? Surtout si la réponse est non » |

**Un bouton mène soit au panier abandonné, soit au code** (décision de Raji, 2026-10-03). Abandon : « Reprendre ma commande » → `{{ event.extra.checkout_url }}`. Bienvenue : « Utiliser mon code » → le lien `/discount/<CODE>?redirect=…`, qui pose le code dans le navigateur avant d'ouvrir le catalogue. Jamais de bouton « Voir les produits » sans code ni panier. Post-achat : aucun bouton.

**Pas de phrase qui parle du mail lui-même** (« c'est une vraie adresse, quelqu'un la lit », « ce mail sert à… ») : Raji la trouve bizarre (2026-10-03). Inviter à répondre, simplement.

Signature : « L'équipe <Marque> ». Jamais « le fondateur » si ce n'est pas lui qui écrit (fiche Rétention §2). Aucun mail n'affiche le prix, pour que le contenu reste valable si le prix bouge.

## 5. Pièges de l'API Klaviyo — tous rencontrés sur Olyvor

1. **Un flow créé par API ne se modifie pas par API.** Toute retouche passe par l'interface.
2. **Les templates sont clonés dans chaque flow**, et ces copies ne se modifient pas par API (`PATCH /api/templates/` renvoie 404). Tant que le flow est en brouillon et sans historique : mettre à jour le template de la bibliothèque, puis **supprimer et recréer le flow**.
3. **Un formulaire créé par API reste en `draft`.** L'enum `status` de `FormCreateQueryResourceObject` n'accepte que `draft`, et `/api/forms/{id}` n'expose que GET et DELETE. Publier se fait dans l'interface. Modifier impose de supprimer et recréer (nouvel ID).
4. Noms des déclencheurs de popup : `delay` → `properties.seconds` · `scroll_percentage` → `properties.percentage` · `exit_intent` → sans propriétés.
5. **La valeur d'une clé API ne s'affiche qu'à sa création.** Une clé dont on n'a pas copié la valeur est inutilisable : la supprimer.
6. Les A/B tests ne passent pas par l'API, et n'existent pas sur le plan gratuit.
7. **Jamais deux sessions Claude sur le même compte Klaviyo.** Le 2026-09-03, une seconde session a créé et activé sa propre version des 3 flows pendant que la première travaillait : 6 flows au lieu de 3, dont 3 LIVE sur une version périmée. Aucun mail n'est parti, parce que la base n'avait que 2 profils. Avec des clients, chacun aurait tout reçu en double.
8. **Un formulaire exige au moins deux étapes**, et **toutes les étapes doivent avoir le même nombre de colonnes**. Avec une image latérale, chaque étape a donc deux colonnes, l'image répétée dans la seconde (erreurs 400 explicites, Estrora 2026-09-27).
9. **Le déclencheur `lists_and_segments` exige `allow_list: []` à côté de `deny_list`.** Sans lui, ou avec `null`, Klaviyo répond **500**, crée quand même le formulaire, et ce formulaire renvoie ensuite 500 à chaque `GET`. Trouvé par découpage le 2026-09-27. Après une 500, lister `/api/forms/` et supprimer les fantômes.
10. `GET /api/forms/{id}/` renvoie la définition sans paramètre ; `additional-fields[form]=definition` est refusé (400). Pour un flow, c'est l'inverse : `additional-fields[flow]=definition` est nécessaire.
11. La doc lisible de l'API est la spécification OpenAPI publiée par Klaviyo (`https://raw.githubusercontent.com/klaviyo/openapi/main/openapi/stable.json`, révision `2026-07-15`). Lire les schémas `FlowDefinition` et `FormDefinition` avant d'écrire un corps de requête, plutôt que de le deviner.
12. **Corriger un flow déjà en ligne** : sa copie de template renvoie 404 au `PATCH`, et la suppression d'un flow live est bloquée par le garde-fou de Claude Code sans accord explicite. Méthode réversible (Estrora, 2026-09-27) : `PATCH` des templates de la bibliothèque, `klaviyo_montage.py flows " — v2"` crée les flows à neuf en brouillon, vérifier chaque mail par `GET /api/flow-messages/{id}/template/`, puis **sur OK de Raji** passer les anciens en `draft` et les v2 en `live`. Les anciens restent récupérables.
13. **Un bandeau cookies maison tue le popup sur mobile.** Constaté sur Estrora le 2026-09-27, quand Raji ne voyait plus le popup sur téléphone.
    - **Le mécanisme.** Le popup Klaviyo (`[data-kl-scroll-locking-modal]`, z-index 90000) s'ouvre sous un bandeau placé plus haut (2147483000 sur Estrora). Il se ferme à tout clic hors de lui, même avec `click_outside_to_close: []`. Toucher « Tout accepter » compte donc comme un clic hors du popup. Klaviyo inscrit alors le formulaire dans `localStorage.klaviyoOnsite` → `disabledForms`, et la règle `after_close_or_submit_timeout` le fait taire 30 jours. Le visiteur ne l'a jamais vu.
    - **Le correctif**, dans le snippet du bandeau. Le popup passe au-dessus : `[data-kl-scroll-locking-modal]{z-index:2147483001 !important}`. Les événements `pointerdown`, `pointerup`, `mousedown`, `mouseup`, `touchstart`, `touchend` et `click` du bandeau ne remontent plus (`stopPropagation`).
    - **À ne pas faire : cacher le popup tant que le bandeau est ouvert.** Un toucher ailleurs sur la page le ferme quand même, invisible.
    - **Pour tester en visiteur neuf**, ouvrir une navigation privée. Un téléphone qui a déjà fermé le popup ne le reverra pas avant 30 jours.
    - **Fermeture à la croix seulement** (demande de Raji). Un simple toucher sur le fond sombre, ou un geste pour faire défiler, fermait aussi le popup. Garde côté thème : écouteurs en phase de capture sur `window` qui arrêtent tout événement pointer, mouse, touch ou click hors de `[data-testid="POPUP"]` tant que `[data-kl-scroll-locking-modal]` est ouvert. Code : `Niches/luminaires/theme/snippets/estrora-popup-klaviyo.liquid`.
14. **Le déclencheur `custom_javascript` ne passe pas par l'API.** Il figure dans le schéma `Version` de l'OpenAPI, mais l'API le jette sans erreur à la création (essai Estrora du 2026-10-04 : le formulaire relu n'avait plus aucun déclencheur de timing). « Only show on custom trigger » se règle dans l'interface : *Ciblage et comportement* → onglet *Affichage* → *Timing* → « Afficher le formulaire » : « Uniquement sur un déclencheur personnalisé ». Relu par `GET` ensuite, la version live garde `delay` et `scroll_percentage` à côté de `custom_javascript` : le mode d'affichage les neutralise (mesuré, rien à 25 s). `click_outside_to_close` se lit à l'envers de l'interface : cases décochées = `["mobile","desktop"]`, cases cochées = `[]`. Un formulaire ouvert par `_klOnsite.push(['openForm', id])` passe outre son ciblage (doc Klaviyo) : le thème doit refaire lui-même les exclusions (fermé il y a moins de 30 jours, déjà inscrit, panier). `klaviyoOnsite` se lit ainsi : `viewedForms.modal.disabledForms[<id>].lastCloseTime`, en secondes.

15. **Changer l'image d'un popup publié sans passer par l'interface.** `PATCH /api/forms/{id}` existe depuis la révision `2026-10-15`, mais il refuse de toucher une version live. Sur Estrora, le 2026-10-22, la nouvelle image a été importée dans la bibliothèque (`POST /api/images/`), puis le snippet du popup remplace l'ancienne `<img>` dès que le formulaire entre dans la page (`MutationObserver` sur l'adresse de l'ancienne image). Le popup Klaviyo rend son image de côté en `<img>`, pas en fond CSS. Code : `Niches/luminaires/theme/snippets/estrora-popup-klaviyo.liquid`, point 3. Le changement propre reste celui de l'interface ; le bloc du thème devient alors inerte.

## 6. Budget — le plan gratuit tient

Plan gratuit Klaviyo : **250 profils actifs et 500 envois par mois** (relevé du 2026-09-03). Estimation Olyvor : ~165 envois par mois pour 1 000 visiteurs. Le vrai plafond, ce sont les **250 profils**. Depuis février 2025, Klaviyo facture au profil actif, c'est-à-dire tout contact joignable, même jamais contacté. Au 251ᵉ, le compte bascule à 20 $ par mois. **Poser une alerte à 200 profils.**

## 7. Definition of done

- [ ] Table des faits remplie, datée, chaque ligne sourcée sur le store.
- [ ] Domaine d'envoi **Actif**, DMARC `p=none` posé, aucun enregistrement existant modifié.
- [ ] Clé API dans `~/.claude/<store>-klaviyo.env` (chmod 600, hors git).
- [ ] `BIENVENUE10` actif sur Shopify, sans expiration, une utilisation par client.
- [ ] 9 templates dans la bibliothèque, packshot seul, couleurs lues dans le thème.
- [ ] 3 flows créés avec les déclencheurs, filtres et délais du §3.8 ; un test envoyé pour chaque mail, lien de reprise vérifié.
- [ ] Popup créé, réglages du §3.9 relus par un `GET`.
- [ ] Aperçu relu par Raji.
- [ ] Flows activés sur OK de Raji ; popup publié par Raji.
- [ ] IDs (flows, templates, popup, liste, métriques) consignés dans `Niches/<niche>/Flows email.md`, un fichier par store.

## 8. Les 7 flows reportés — quand et comment

Source : la vidéo de Tom Boeglin (`asserted`). À monter quand le store a les données qui les déclenchent.

| Flow | Déclencheur | Condition pour le monter | Reco de la source | Garde-fou |
|---|---|---|---|---|
| Browse abandonment | `Viewed Product` | du trafic récurrent de profils connus (cookies) | **un seul mail** : l'intérêt est faible, plus serait intrusif | coupé dès qu'un flow plus profond se déclenche |
| Abandon de panier | `Added to Cart` | poser le bout de code Klaviyo sur le thème | contenu proche de l'abandon de checkout | coupe le browse abandonment |
| Back-in-stock | retour en stock (code supplémentaire) | des produits qui tombent réellement en rupture | produit en haut du mail, nom dans l'objet ; 2ᵉ mail à J+2-3 pour les non-ouvreurs | rupture réelle uniquement |
| Anniversaire | date d'anniversaire | collecter la date (2ᵉ étape du popup ou formulaire après commande) | un mail une semaine avant, un le jour J ; offre différente pour les meilleurs clients | — |
| Replenishment | fin estimée d'un consommable | un produit consommable dont la durée d'usage est connue | une incitation au premier réachat, pour créer l'habitude | durée d'usage vraie |
| NPS | ~30 j après l'achat | des commandes livrées | 1ʳᵉ question intégrée au mail (Typeform ou équivalent), puis packaging, délais… | les réponses nourrissent le wiki ; jamais de faux avis |
| Winback | inactivité prolongée | une base de clients de plusieurs mois | les offres convainquent rarement : **enquête** sur la raison du non-réachat, incitation à la fin | — |

Deux pistes post-achat de la même source, à ajouter quand il y aura des données : un mail au **délai moyen entre la 1ʳᵉ et la 2ᵉ commande** (c'est là qu'on perd le plus de clients), et un guide d'entretien pour les produits qui en demandent un.
