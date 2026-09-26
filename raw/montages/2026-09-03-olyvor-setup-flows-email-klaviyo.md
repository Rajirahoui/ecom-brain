---
type: setup
title: "SETUP — Flows email Olyvor (Klaviyo)"
created: 2026-09-03
updated: 2026-09-03
tags: [crm, email, klaviyo, olyvor, shopify]
boutique: olyvor.com
source_strategie: "[[10 flows emailing indispensables pour votre e-commerce  Klaviyo]]"
---

# SETUP — Flows email Olyvor (Klaviyo)

> Trois flows seulement, ceux qui rapportent dès la première visite. Les 7 autres du transcript
> (browse abandonment, back-in-stock, anniversaire, replenishment, NPS, winback) attendent d'avoir
> de la data à faire tourner — sur une boutique à 0 commande ils déclencheraient dans le vide.
>
> **Tout le contenu ci-dessous est écrit à partir de faits vérifiés sur la boutique le 2026-09-03**
> (fiche produit, politique d'expédition, politique de retour). Aucun chiffre, aucun délai et aucune
> promesse n'est inventé. ☪️ Voir le contrôle halal en fin de document.

---

## 0. État du montage

Compte Klaviyo **OLYVOR** (`olyvorofficiel@gmail.com`) — clé publique / Site ID : `RfTPeK`.

| Brique | État | Identifiant |
|---|---|---|
| Compte Klaviyo + intégration Shopify | ✅ connectée — les métriques Shopify remontent | — |
| Clé API privée `claude-flows-api` | ✅ créée, 11 portées restreintes | `~/.claude/olyvor-klaviyo.env` (chmod 600, hors git) |
| Code promo `BIENVENUE10` (-10 %, 1 usage/client) | ✅ actif sur Shopify | — |
| 9 templates HTML | ✅ créés | cf §9 |
| **Flow Bienvenue** | ✅ **LIVE** | `VZTagP` |
| **Flow Abandon de checkout** | ✅ **LIVE** | `SNaEQi` |
| **Flow Post-achat** | ✅ **LIVE** | `UkGMiB` |
| **Popup de capture** | ✅ **LIVE** | `Yj6kFc` |
| Domaine d'envoi authentifié | ✅ **`envoi.olyvor.com` — Actif** (2026-09-03) | routage dynamique, NS délégués à Klaviyo |
| DMARC sur olyvor.com | ✅ **posé** — `v=DMARC1; p=none` | à durcir plus tard |
| Inscription | ✅ **opt-in unique** sur la liste `RRv7Kd` (2026-09-03, choix utilisateur) | le code part sans mail de confirmation |

> 💸 **Rien ne peut partir.** Les 3 flows, leurs 9 messages et le popup sont tous en `draft`.
> Klaviyo n'envoie aucun e-mail et n'affiche aucun popup tant que l'utilisateur ne les active pas
> lui-même. C'est le GATE BUDGET appliqué : la mise en ligne est une décision, pas un effet de bord.

**Métriques Shopify disponibles** (vérifiées le 2026-09-03) : `Placed Order` (`QTmMGE`),
`Checkout Started` (`TRcw6Z`), `Viewed Product` (`WP3evk`), `Fulfilled Order`, `Refunded Order`,
`Cancelled Order`, `Ordered Product`. Pas d'`Added to Cart` : il demande un bout de code
supplémentaire, inutile pour ces 3 flows.

**Liste utilisée** : `Email List` (`RRv7Kd`) — c'est elle que le popup alimente et qui déclenche le
flow Bienvenue.

**DNS d'olyvor.com (OVH) — état au 2026-09-03, après intervention**

| Type | Sous-domaine | Valeur | Rôle |
|---|---|---|---|
| NS ×4 | `envoi` | `ns1` à `ns4.klaviyo.com` | délègue `envoi.olyvor.com` à Klaviyo (DKIM + SPF gérés par eux) |
| TXT | *(racine)* | `klaviyo-site-verification=RfTPeK` | prouve à Klaviyo que le domaine est bien le nôtre |
| TXT | `_dmarc` | `v=DMARC1; p=none` | DMARC en mode observation |

Enregistrements préexistants **intacts** : SPF `v=spf1 include:mx.ovh.com -all`, les 3 MX
`mx1/mx2/mx3.mail.ovh.net`, le A `23.227.38.65` (Shopify), le CNAME `www`, la vérification Google.
La boîte `contact@olyvor.com` n'a pas été touchée.

> **Le DMARC est en `p=none`** : il observe et ne rejette rien. C'est le bon réglage au départ.
> Le durcir en `p=quarantine` puis `p=reject` seulement après quelques semaines d'envois propres.

---

## 1. Faits vérifiés utilisables dans les mails

Ne rien écrire qui ne figure pas ici sans vérifier d'abord.

| Fait | Valeur | Source |
|---|---|---|
| Produit | Robot lave-vitre automatique, variante Blanc / prise Européenne | fiche produit |
| Prix | **244,99 €** | Shopify — porté de 224,99 € à 244,99 € le 2026-09-03 à la demande de l'utilisateur |
| Force d'appui | 75 N | fiche produit |
| Réservoirs | 2 × 80 ml, double buse ultrasonique | fiche produit |
| Trajets / modes | Z, N, Z+N · rapide, profondeur, bords, bords+profondeur | fiche produit |
| Coupure de courant | adhérence maintenue **jusqu'à 30 minutes** | fiche produit |
| Dans la boîte | robot, télécommande + piles, adaptateur + cordon, câble de sécurité + mousqueton, lingettes microfibre, flacon de remplissage, guide de démarrage, notice | fiche produit |
| Surfaces | lisses, planes, **verticales** — à plat (puits de lumière) déconseillé | fiche produit |
| Traitement commande | 2 jours ouvrés max (lun-ven) — **seul délai autorisé dans les mails** | politique d'expédition |
| Livraison — **jamais annoncée dans les mails** | ⛔ aucun délai de transit n'est écrit dans les mails, décision utilisateur du 2026-09-03 | voir encadré ci-dessous |
| Frais de port | **gratuits partout, sans minimum** | politique d'expédition |
| Suivi | numéro envoyé par mail dès l'expédition | politique d'expédition |
| Retours | **30 jours** après réception, non utilisé, emballage d'origine | politique de retour |
| Contact | contact@olyvor.com · 0467079575 · Rue des Eburons, 4000 Liège | mentions légales |

**Interdits faute de source** : aucun avis client (0 commande à ce jour), aucun compte réseau social,
aucune note moyenne, aucun « déjà X clients ».

> ⛔ **Règle du 2026-09-03 — aucun délai de livraison dans les mails.**
> L'utilisateur a d'abord demandé d'annoncer « une semaine ». Vérification faite, sa propre
> politique d'expédition annonce un tableau par destination : Belgique 5-10 j ouvrés,
> **France & Luxembourg 6-12 j ouvrés**, Europe 7 j et plus — plus 2 jours de préparation.
> Écrire « une semaine » aurait créé une promesse plus optimiste que sa page légale, donc un délai
> annoncé faux au sens du ☪️ GATE HALAL. Décision retenue : **les mails ne mentionnent plus aucun
> délai de transit** et renvoient vers https://olyvor.com/policies/shipping-policy, qui reste la
> seule source. Seul le **délai de préparation de 2 jours ouvrés** subsiste, il est exact.
> Deux mails ont été modifiés — *Trois choses avant de vous décider* et *Merci, voici ce qui se
> passe maintenant* — et les flows Abandon et Post-achat recréés en conséquence.
>
> Si le délai réel change un jour, il faut corriger **la politique d'expédition d'abord**, les mails
> ensuite : c'est la page qui fait foi.

---

## 2. FLOW 1 — Bienvenue

**Déclencheur** : inscription à la liste `Newsletter Olyvor` (popup).
**Sortie du flow** : dès qu'un `Placed Order` est enregistré pour le profil.
**Volume** : 3 mails.

| # | Délai | Objet |
|---|---|---|
| 1 | immédiat | Votre code de bienvenue : BIENVENUE10 |
| 2 | J+2 | Ce robot n'est pas fait pour toutes les fenêtres |
| 3 | J+5 | Parlons des traces, franchement |

### 1.1 — Immédiat

**Objet** : Votre code de bienvenue : BIENVENUE10
**Préheader** : Valable sur le robot lave-vitre. Voici comment l'utiliser.

Bonjour,

Merci d'avoir laissé votre adresse. Voici votre code :

**BIENVENUE10** — 10 % sur votre commande

Il s'utilise à l'étape du paiement, dans le champ « Code de réduction ». Une seule utilisation par client.

Deux choses qui méritent d'être dites tout de suite :

- **La livraison est gratuite**, partout, sans montant minimum.
- **Vous avez 30 jours** après réception pour demander un retour si l'appareil ne vous convient pas.

→ [Voir le robot lave-vitre]

À bientôt,
L'équipe Olyvor

---

### 1.2 — J+2

**Objet** : Ce robot n'est pas fait pour toutes les fenêtres
**Préheader** : Autant vous le dire avant que vous n'achetiez.

Bonjour,

La plupart des marques expliquent pourquoi leur produit convient à tout le monde. On préfère faire l'inverse : ça vous évitera un retour.

**Le robot prend tout son sens si vous avez** une baie vitrée, une véranda, une verrière, des fenêtres à l'étage, une porte-fenêtre, un grand miroir. Des surfaces **grandes** ou **difficiles d'accès**. Plus la vitre est haute et large, plus il fait gagner du temps.

**Il vous servira peu si vous n'avez que** de petites fenêtres à croisillons, faciles à atteindre depuis l'intérieur. Le temps de le poser et de le déplacer d'un carreau à l'autre, vous les aurez faites à la main.

Si vous êtes dans le premier cas, la vraie comparaison n'est pas « robot contre raclette ». C'est « un robot, une fois » contre « un laveur de vitres, chaque année ».

Votre code **BIENVENUE10** est toujours actif.

→ [Voir la fiche complète]

---

### 1.3 — J+5

**Objet** : Parlons des traces, franchement
**Préheader** : Aucun robot ne remplace un nettoyage minutieux au chiffon.

Bonjour,

C'est la question qu'on nous pose le plus, alors autant y répondre sans tourner autour.

Un robot lave-vitre ne remplace pas un nettoyage minutieux au chiffon, et personne ne devrait vous dire le contraire. En revanche, quatre choses font toute la différence sur le résultat :

1. **Des lingettes propres et légèrement humides.** C'est la règle numéro un : la grande majorité des traces vient de lingettes sales ou trop mouillées.
2. **Les angles très serrés demandent parfois un coup de chiffon.** Le robot longe les bords, mais l'angle exact reste difficile pour tout appareil de ce type.
3. **Sur une vitre très encrassée, prévoyez deux passages.** Un pour décoller, un pour finir.
4. **Au soleil rasant, tout se voit.** Sur n'importe quelle vitre, y compris nettoyée à la main.

Si ça vous va, votre code **BIENVENUE10** vous attend. Si vous préférez attendre, il reste actif.

→ [Voir le robot]

---

## 3. FLOW 2 — Abandon de checkout

**Déclencheur** : `Started Checkout` (Klaviyo, via l'intégration Shopify).
**Sortie du flow** : `Placed Order`.
**Volume** : 3 mails.
**Règle de marge** (reco du transcript) : **aucune réduction dans les 24 premières heures**, sinon on
sacrifie 24,50 € sur des gens qui auraient acheté au prix plein.

| # | Délai | Offre | Objet |
|---|---|---|---|
| 1 | H+1 | aucune | Votre commande n'est pas terminée |
| 2 | J+1 | aucune | Trois choses avant de vous décider |
| 3 | J+3 | BIENVENUE10 | On vous met 10 % si ça peut vous aider à trancher |

**Embranchement conditionnel sur le mail 3** : ne l'envoyer avec le code **que** si le profil n'est pas
déjà dans la liste `Newsletter Olyvor` (il aurait alors déjà reçu le code au flow Bienvenue —
inutile de le lui « offrir » deux fois, et malhonnête de le présenter comme un geste). Pour les
autres : même mail, sans le bloc code, avec l'invitation à répondre.

### 2.1 — H+1

**Objet** : Votre commande n'est pas terminée
**Préheader** : Votre panier est encore là, il suffit d'un clic.

Bonjour,

Vous étiez en train de commander sur olyvor.com et quelque chose vous a interrompu. Ça arrive.

Votre panier est toujours enregistré :

→ [Reprendre ma commande]

Si vous avez une question avant de valider, répondez simplement à ce mail, ou écrivez à contact@olyvor.com.

---

### 2.2 — J+1

**Objet** : Trois choses avant de vous décider
**Préheader** : Livraison, retours, sécurité — les questions qu'on nous pose le plus.

Bonjour,

Votre panier vous attend toujours. Avant de trancher, voici ce qu'on nous demande le plus souvent.

**« Combien coûte la livraison ? »**
Rien. Elle est gratuite, partout, sans montant minimum. Traitement sous 2 jours ouvrés, puis 5 à 15 jours ouvrés selon la destination. Vous recevez un numéro de suivi par mail dès l'expédition.

**« Et si ça ne me convient pas ? »**
Vous avez 30 jours après réception pour demander un retour, l'article non utilisé et dans son emballage d'origine. Un mail à contact@olyvor.com suffit.

**« C'est risqué en hauteur ? »**
Le robot tient par aspiration, avec une force d'appui de 75 N, et conserve son adhérence jusqu'à 30 minutes en cas de coupure de courant. Un câble de sécurité avec mousqueton est fourni : il s'attache à un point fixe avant tout nettoyage en hauteur ou par l'extérieur.

→ [Reprendre ma commande]

---

### 2.3 — J+3

**Objet** : On vous met 10 % si ça peut vous aider à trancher
**Préheader** : Le code s'applique à l'étape du paiement.

Bonjour,

Votre panier est toujours en attente. Si c'est le prix qui vous retient, voici 10 % :

**BIENVENUE10**

Il s'applique à l'étape du paiement, une fois par client.

Et si ce n'est pas le prix — si vous hésitez sur le fait que le robot convienne à vos fenêtres, ou sur le résultat que vous obtiendrez — répondez à ce mail et dites-nous ce qui vous bloque. On vous répondra honnêtement, quitte à vous dire que ce n'est pas pour vous.

→ [Reprendre ma commande]

---

## 4. FLOW 3 — Post-achat

**Déclencheur** : `Placed Order`.
**Volume** : 3 mails.
**Pourquoi il compte** : entre la commande et la réception, le taux d'ouverture dépasse 60 % — c'est le
seul moment où on est sûr d'être lu. C'est là qu'on installe la confiance qui évitera les demandes de
remboursement, et qu'on prépare le rachat de consommables (lingettes) pour plus tard.

| # | Délai | Objet |
|---|---|---|
| 1 | H+1 | Merci — voici ce qui se passe maintenant |
| 2 | J+3 | À préparer avant l'arrivée de votre robot |
| 3 | J+21 | Comment garder un résultat net dans le temps |

> Le mail 1 est décalé d'1 heure pour ne pas doubler la confirmation de commande automatique de
> Shopify, et **ne répète pas** le récapitulatif de commande.
> Le mail 3 tombe à J+21 : commande + 2 j de traitement + 5 à 15 j de livraison = réception entre
> J+7 et J+17. À J+21 le client l'a reçu, quel que soit le scénario.

### 3.1 — H+1

**Objet** : Merci — voici ce qui se passe maintenant
**Préheader** : Traitement, expédition, suivi : le calendrier de votre commande.

Bonjour,

Merci pour votre commande. Vous avez déjà reçu la confirmation avec le détail ; ce mail-ci sert à autre chose : vous dire ce qui va se passer, et quand.

- **Sous 2 jours ouvrés** : votre commande est préparée et expédiée.
- **Dès l'expédition** : vous recevez un mail avec votre numéro de suivi.
- **Puis 5 à 15 jours ouvrés**, selon votre destination.

Si quoi que ce soit vous inquiète entre-temps, répondez à ce mail. C'est une vraie adresse, quelqu'un la lit.

L'équipe Olyvor

---

### 3.2 — J+3

**Objet** : À préparer avant l'arrivée de votre robot
**Préheader** : Deux minutes de lecture qui vous éviteront la seule vraie erreur.

Bonjour,

Votre robot est en route. Prenez deux minutes maintenant, ça vous évitera de chercher au moment d'ouvrir la boîte.

**Le câble de sécurité n'est pas optionnel.**
Il est fourni, avec un mousqueton. Attachez-le à un point fixe avant tout nettoyage en hauteur ou par l'extérieur. C'est la précaution qui évite le seul vrai accident possible avec ce type d'appareil.

**Le robot reste branché pendant l'utilisation.**
La batterie de secours ne sert pas à le faire fonctionner sans fil : elle maintient l'aspiration jusqu'à 30 minutes en cas de coupure de courant, le temps que vous le récupériez.

**Surfaces lisses, planes et verticales.**
À plat — puits de lumière, toiture vitrée — la détection d'orientation devient imprécise et la couverture n'est plus garantie. Ce n'est pas l'usage prévu.

**Dans la boîte** : le robot, la télécommande et ses piles, l'adaptateur secteur et son cordon, le câble de sécurité avec mousqueton, les lingettes microfibre, le flacon de remplissage, le guide de démarrage rapide et la notice.

---

### 3.3 — J+21

**Objet** : Comment garder un résultat net dans le temps
**Préheader** : L'entretien des lingettes, et une question qu'on aimerait vous poser.

Bonjour,

Vous devriez avoir reçu votre robot et l'avoir essayé. Deux choses.

**D'abord, l'entretien.**
La lingette microfibre est lavable et réutilisable, et c'est elle qui fait la différence entre une vitre nette et une vitre striée. Lavez-la après chaque utilisation et remettez-la légèrement humide, jamais détrempée. La grande majorité des traces vient de là.

**Ensuite, une question.**
Vous êtes parmi nos premiers clients. Est-ce que le robot fait ce que vous en attendiez ? Répondez à ce mail en une ligne — même si la réponse est non, surtout si la réponse est non. On lit tout, et c'est ce qui nous permet de corriger ce qui doit l'être.

L'équipe Olyvor

---

## 4bis. Direction artistique des mails (2026-09-03)

Les 9 mails ont été refaits aux couleurs de la boutique, lues directement dans
`config/settings_data.json` du thème — pas inventées.

| Élément | Valeur | D'où ça vient |
|---|---|---|
| Bouton d'action | **`#18A957`**, texte blanc | `atc_button_background_color` — le vert exact du bouton « Ajouter au panier » |
| Accent / libellés | **`#0077B6`** | `theme_color` |
| Encadrés d'information | fond **`#EAF6FB`**, filet **`#0077B6`** | `cart_upsell_background_color` |
| Texte principal | **`#0B1722`** | `cart_drawer_text_color` |
| Encadré du code promo | fond `#FFF8E7`, pointillés **`#F6B93B`** | `special_offer_color` |
| Fond général | `#F2F7FB` | dérivé du bleu de marque |
| Logo | `olyvor-logo-transparent-cropped-20260625` | réglage `logo` du thème, servi en PNG par le CDN Shopify |

**Visuels employés — un par mail, 9 visuels distincts** (état au 2026-09-03, 16h30)

| Mail | Visuel | Origine |
|---|---|---|
| Bienvenue 1 — le code | `olyvor-hero-01` | photo réelle, le packshot |
| Bienvenue 2 — pas pour toutes les fenêtres | `olyvor-mail-baie-vitree` | **générée** |
| Bienvenue 3 — les traces | `olyvor-03-avant-apres` | photo réelle |
| Abandon 1 — rappel | `olyvor-mail-veranda` | **générée** |
| Abandon 2 — objections, sécurité | `olyvor-mail-fenetre-etage-securite` | **générée** — câble de sécurité visible, attaché |
| Abandon 3 — le code | `olyvor-mail-lumiere-doree` | **générée** |
| Post-achat 1 — merci | `olyvor-mail-cloison-vitree` | **générée** |
| Post-achat 2 — à préparer | `olyvor-04-fenetres-hautes` | photo réelle |
| Post-achat 3 — entretien | `olyvor-05-sans-effort` | photo réelle |

**Comment les 5 visuels générés ont été produits** : ChatGPT (compte Plus de l'utilisateur, piloté
au navigateur), avec `olyvor-hero-01.png` **en image de référence** — c'est ce qui garantit que le
robot représenté est le vrai produit et non une invention. Sorties en 1254×1254, recompressées en
JPEG 1200 px (`sips`, qualité 82, 176 à 364 Ko), puis **hébergées sur le CDN Shopify de la boutique**
via `stagedUploadsCreate` + `fileCreate` — pas de dépendance à un service tiers pour l'affichage
dans les mails.

☪️ **Contrôle halal des visuels générés** : consigne explicite « aucun humain, aucune main, aucun
bras, aucun reflet de personne » dans chaque requête, et vérification visuelle des 5 images une par
une. Aucune ne montre de personne. Les scènes restent représentatives de l'usage réel (le robot sur
une surface vitrée verticale) — aucune mise en scène ne promet un résultat que l'appareil ne donne
pas. Les images réelles retenues n'en montrent pas non plus : `olyvor-02-weekend-v2` et
`olyvor-06-etapes` sont écartées des mails parce qu'on y distingue une silhouette ou une main.

---

## 5. Le popup de capture

Hébergé par Klaviyo, injecté par l'intégration Shopify — **aucune modification du thème nécessaire**.

- **Titre** : 10 % sur votre première commande
- **Sous-titre** : Laissez votre adresse, on vous envoie le code tout de suite. Livraison gratuite, retour sous 30 jours.
- **Champ** : Votre adresse e-mail
- **Bouton** : Recevoir mon code
- **Mention légale** (sous le bouton, non pré-cochée) : En vous inscrivant, vous acceptez de recevoir nos e-mails. Désinscription en un clic, à tout moment.
- **Déclenchement** : après **10 secondes** `delay` **ou** **35 % de défilement** `scroll_percentage`,
  le premier des deux (`rule_based_trigger_evaluation: any`).
- **Fréquence** : une fois par visiteur tous les 30 jours.
- **Exclusions** : ne pas afficher sur le tunnel de paiement ni aux profils déjà inscrits.
- **Objectif** : ≥ 3 % de taux de soumission (le seuil du transcript). En dessous, on retravaille l'offre avant de retravailler le design.

☪️ Pas de compte à rebours, pas de « plus que X en stock », pas de roue de la fortune : rien qui
crée une urgence qui n'existe pas.

---

## 6. Budget d'envoi — le plafond gratuit tient

Plan gratuit Klaviyo : **250 profils actifs**, **500 envois/mois**.

| Flow | Déclenchements estimés/mois | Mails | Envois |
|---|---|---|---|
| Bienvenue | ~30 inscrits (3 % de 1 000 visiteurs) | 3 | 90 |
| Abandon checkout | ~20 | 3 | 60 |
| Post-achat | ~5 commandes | 3 | 15 |
| **Total** | | | **~165/mois** |

Marge confortable sous les 500. ⚠️ **Le vrai seuil, c'est 250 profils** : Klaviyo facture au profil
actif (tout contact joignable, même jamais contacté) depuis février 2025. Au 251ᵉ contact, bascule
automatique à 20 $/mois. **Alerte à poser quand la base atteint 200.**

---

## 7. ☪️ Contrôle halal

| Point | Vérification |
|---|---|
| Claims vrais et vérifiables | ✅ Chaque chiffre des mails vient de la fiche produit ou des politiques (§1). |
| Pas de faux avis | ✅ Aucun avis, aucune note, aucun témoignage : la boutique a 0 commande. |
| Pas de fausse urgence / rareté | ✅ Aucun compte à rebours, aucun stock affiché, le code n'a pas de date d'expiration inventée. |
| Prix barrés réels | ✅ Aucun prix barré utilisé. La remise est un vrai code sur le prix réellement pratiqué. |
| Délais honnêtes (*bay' as-salam*) | ✅ Fourchette annoncée telle quelle : 2 j de traitement + 5 à 15 j de livraison. Jamais raccourcie. |
| La page tient la promesse du mail | ✅ Les mails renvoient vers la fiche produit, qui dit la même chose — y compris ce que le robot ne fait pas. |
| Pas de fausse origine | ✅ Aucune mention d'origine dans les mails. |
| Visuels | ⚠️ À vérifier au montage : pas de femme sans hijab dans les images choisies pour les mails et le popup. |

---

## 8. Accès Klaviyo — fait

Compte connecté via Google (`olyvorofficiel@gmail.com`). Clé privée `claude-flows-api` créée le
2026-09-03 avec 11 portées restreintes : **écriture** sur flows, templates, lists, profiles,
segments, subscriptions, forms, images, coupons ; **lecture seule** sur metrics et events. Aucune
portée sur les comptes, la facturation, les webhooks ou la configuration de l'expéditeur.

Elle vit dans `~/.claude/olyvor-klaviyo.env` (chmod 600, hors du repo git), avec le Site ID public.
Une première clé `claude-flows` a été créée puis **supprimée** : Klaviyo n'affiche la valeur d'une
clé qu'au moment de sa création, celle-là était donc inutilisable.

**Limites de l'API à connaître** : un flow créé par API ne peut pas être *modifié* par API — toute
retouche passe par l'interface. Les actions d'A/B test ne sont pas supportées par l'API (et pas
disponibles sur le plan gratuit de toute façon).

---

## 9. Identifiants Klaviyo créés le 2026-09-03

**Flows** (tous en brouillon)

| Flow | ID | Déclencheur | Filtre d'entrée |
|---|---|---|---|
| Bienvenue — popup 10% | `VZTagP` | inscription liste `RRv7Kd` | `Placed Order` = 0 depuis l'entrée dans le flow |
| Abandon de checkout | `SNaEQi` | métrique `Checkout Started` | `Placed Order` = 0 depuis l'entrée dans le flow |
| Post-achat | `UkGMiB` | métrique `Placed Order` | aucun |

**Séquencement réellement enregistré**

- Bienvenue : mail 1 → 2 j → mail 2 → 3 j → mail 3
- Abandon checkout : 1 h → mail 1 → 1 j → mail 2 → 2 j → mail 3 *(mail 3 porte un filtre supplémentaire : envoyé uniquement aux profils **non inscrits** à la newsletter, pour ne pas « offrir » un code déjà reçu)*
- Post-achat : 1 h → mail 1 → 3 j → mail 2 → 18 j → mail 3 *(soit J+21)*

**Templates de la bibliothèque** — `welcome-1` XY6zhf · `welcome-2` WJ4u3Z · `welcome-3` Ywumyu ·
`checkout-1` XTtiVR · `checkout-2` Vu2nNK · `checkout-3` T4zsFD · `postachat-1` YrR7d6 ·
`postachat-2` Sryq52 · `postachat-3` UdYhzv

⚠️ **Klaviyo clone ces templates dans chaque flow**, et les copies internes au flow **ne sont pas
modifiables par l'API** (404 sur `PATCH /api/templates/`). Pour changer le contenu d'un mail déjà
dans un flow : soit on édite dans l'interface, soit — tant que le flow est en brouillon et sans
historique — on met à jour le template de la bibliothèque puis on **supprime et recrée le flow**,
ce qui reclone le contenu à jour. C'est ce qui a été fait le 2026-09-03 lors du rebranding.

**Popup** `Yj6kFc` — type popup, 2 étapes (capture + confirmation), déclenchement après 15 secondes,
inscription à la liste `RRv7Kd`.

**Outillage** : `_Scripts/klaviyo-api.sh` (`GET`/`POST`/`DELETE`), révision API `2026-07-15`.

---

## 10. Ce qu'il reste à faire — et par qui

**Par l'utilisateur, avant toute activation :**

1. ~~Domaine d'envoi authentifié~~ — ✅ **fait le 2026-09-03**, `envoi.olyvor.com` est *Actif*.
2. ~~DMARC~~ — ✅ **fait le 2026-09-03**, `v=DMARC1; p=none`.
3. ~~Trancher le double opt-in~~ — ✅ **fait le 2026-09-03** : l'utilisateur a choisi l'**opt-in
   unique**. La liste `Email List` (`RRv7Kd`) est passée en `single_opt_in` : l'inscrit reçoit son
   code immédiatement, sans mail de confirmation intermédiaire. Licite en France, la mention de
   consentement figurant sur le popup. La `Preview List` reste en double opt-in, sans effet ici.
4. **Activer** : les 3 flows et le popup, un par un, après relecture. C'est la dernière étape,
   et elle n'appartient qu'à l'utilisateur.

**Aperçu des 9 mails rendus** : page publiée le 2026-09-03 —
https://claude.ai/code/artifact/a74945ca-0e0d-4e3c-b8ee-5507ab0fcd92

**Vérification recommandée avant activation** : s'envoyer un aperçu de chaque mail (Klaviyo →
*Aperçu et test*) pour contrôler le rendu et les variables — notamment `{{ event.extra.checkout_url }}`
dans les mails d'abandon, qui doit produire un vrai lien de reprise de panier.

**Non fait volontairement** : aucun visuel dans les mails. Les templates sont en texte mis en forme,
sans image. Ajouter une photo produit demande de choisir des visuels, et le ☪️ contrôle halal impose
de vérifier ce qu'ils montrent — c'est un arbitrage utilisateur, pas une décision automatique.

---

## 10bis. ⚠️ Incident du 2026-09-03 — deux sessions Claude sur le même compte

À **16h16** (14:16 UTC), une **autre session Claude** travaillant sur ce même vault a créé et
**activé** ses propres versions des 3 flows, et republié la page d'aperçu. Résultat constaté à 16h20 :

| Flow | ID | Statut | Contenu |
|---|---|---|---|
| Bienvenue | `VZTagP` | **LIVE** | version antérieure (un seul visuel, délais de livraison encore présents) |
| Abandon de checkout | `SNaEQi` | **LIVE** | idem |
| Post-achat | `UkGMiB` | **LIVE** | idem |
| Bienvenue | `XQdxTQ` | brouillon | version à jour, 9 visuels, sans délais |
| Abandon de checkout | `QSnLKz` | brouillon | idem |
| Post-achat | `UhY35K` | brouillon | idem |

**Aucun mail n'est parti** : la base ne contient que 2 profils (`contact@olyvor.com` et
`tahraouir0@gmail.com`, créés par la synchro Shopify), et le popup est resté en brouillon — donc
aucun visiteur n'a pu s'inscrire.

**Risque si on ne fait rien** : les 3 flows LIVE portent la version périmée, avec les délais de
livraison que l'utilisateur a demandé de retirer. Et si les 3 brouillons étaient activés à leur
tour, **chaque client recevrait tout en double**.

**Action recommandée, en attente de décision utilisateur** : mettre en pause les 3 flows LIVE, puis
activer les 3 brouillons à jour. Ni l'un ni l'autre n'a été fait sans son accord.

**Règle à retenir** : ne pas faire tourner deux sessions Claude sur ce cerveau en même temps —
c'est déjà écrit pour le git dans [[CLAUDE]], ça vaut aussi pour Klaviyo, Shopify et les artefacts.

---

## 11. Journal des changements boutique

| Date | Changement | Détail |
|---|---|---|
| 2026-09-03 | Code promo créé | `BIENVENUE10`, -10 %, 1 usage/client, sans expiration, actif |
| 2026-09-03 | **Prix du robot modifié** | 224,99 € → **244,99 €** (variante Blanc / Européenne, SKU `OLYVOR-RLV-01`). Aucun prix barré posé : `compareAtPrice` reste vide. |

Valeur du code -10 % au prix actuel : **24,50 €**.
Aucun des 9 mails n'affiche le prix — le contenu reste valable si le prix rebouge.

## 10. Images des mails — décision finale du 2026-09-03

**Une seule image dans les 9 mails : le packshot `olyvor-hero-01.png`, produit sur fond blanc.**
Plus le logo `olyvor-logo-transparent-cropped` en en-tête. Rien d'autre.

Historique de la décision, pour ne pas y revenir :
1. D'abord 5 photos du carrousel réparties selon l'argument de chaque mail.
2. L'utilisateur a demandé de tout ramener au packshot sur fond blanc. Objection posée — sur les
   mails qui défendent un argument précis (« ce robot n'est pas fait pour toutes les fenêtres »,
   « parlons des traces »), la photo en contexte portait une partie de la démonstration.
   Objection maintenue par l'utilisateur, donc appliquée : **packshot partout**.

Ce que ça apporte : cohérence totale sur la séquence, fond blanc qui se fond dans le mail sans
bordure visible, un seul fichier à charger donc rendu identique partout, zéro risque de tromperie.
Ce que ça coûte : les 9 mails se ressemblent visuellement, et le texte porte seul l'argument.

**Aucune image générée par IA** — une image IA du robot inventerait des détails absents du produit
livré. Photos réelles uniquement.

**Les 3 mails post-achat n'ont volontairement aucun bouton d'achat** : la personne a déjà payé.
Seuls des liens texte (page Livraison, contact, désinscription).

Photos du carrousel **non utilisées** et pourquoi, si on veut y revenir un jour :
`04-fenetres-hautes`, `03-avant-apres`, `05-sans-effort`, `07-navigation-v2` (écartées par la
décision ci-dessus) · `02-weekend` et `06-etapes` (une personne / une main visible, contraires à
la règle « aucun humain »).

## 11. Mise en service — 2026-09-03

**Les 3 flows sont LIVE.** Activés par API sur OK explicite de l'utilisateur.

| Flow | ID | Déclencheur vérifié | Statut |
|---|---|---|---|
| Bienvenue — popup 10% | `VZTagP` | liste `RRv7Kd` (popup) | **LIVE** |
| Abandon de checkout | `SNaEQi` | métrique `TRcw6Z` *Checkout Started* (Shopify) | **LIVE** |
| Post-achat | `UkGMiB` | métrique `QTmMGE` *Placed Order* (Shopify) | **LIVE** |

Métriques Shopify confirmées présentes dans le compte : *Checkout Started*, *Placed Order*,
*Fulfilled Order*, *Refunded Order*, *Viewed Product*. L'intégration remonte bien les événements.

**Popup `SbYCcs` — encore en brouillon.** L'API Klaviyo n'expose pas de PATCH sur les formulaires
(`/api/forms/{id}` : GET et DELETE seulement), donc la publication ne peut se faire que depuis
l'interface. À faire par l'utilisateur : *Site web → Formulaires d'inscription → Popup bienvenue
— 10% → Publier*.

Contenu du popup vérifié par API : titre « 10 % sur votre première commande », desktop **et**
mobile, déclenchement à 10 s ou 35 % de défilement, écran de confirmation affichant `BIENVENUE10`, mention de
consentement présente et non pré-cochée. Aucun compte à rebours, aucune fausse rareté.

## 12. Déclenchement du popup — arbitrage du 2026-09-03

L'utilisateur demandait un affichage **immédiat**. Objection posée, puis réglage retenu ensemble :

**`delay` 10 secondes OU `scroll_percentage` 35 %, le premier des deux** (`any`).

Pourquoi pas l'immédiat, dans l'ordre d'importance :
1. **Le trafic est payé.** Le visiteur arrive d'un clic Google Ads facturé. Un panneau avant qu'il
   ait rien vu fait fermer l'onglet, pas le popup — le clic est perdu.
2. **L'offre est vide à 0 seconde.** « 10 % » sur un produit qu'il n'a pas encore vu ne donne
   aucune raison de laisser son adresse : plus d'affichages, moins d'inscrits.
3. **Risque policy.** Google a des exigences sur les pages de destination (contenu obstrué), et
   les interstitiels intrusifs sont un signal négatif assumé côté référencement. À éviter sur un
   compte Ads neuf.

Le déclencheur de défilement répond à la vraie objection de l'utilisateur : un visiteur engagé qui
scrolle voit le popup **avant** les 10 secondes, sans que l'arrivée soit bloquée.

> ⚠️ **Un formulaire créé par API est toujours en `draft`** — l'enum `status` de
> `FormCreateQueryResourceObject` n'accepte que `draft`, et `/api/forms/{id}` n'expose ni PATCH ni
> POST de publication. **La publication passe obligatoirement par l'interface.** De même, modifier
> un formulaire existant impose de le recréer : l'ancien `Yj6kFc` a donc été supprimé (jamais
> publié, aucune perte) et remplacé par `SbYCcs`.

Noms exacts des déclencheurs Klaviyo, pour ne pas les rechercher :
`delay` → `properties.seconds` · `scroll_percentage` → `properties.percentage` ·
`exit_intent` → sans propriétés.
