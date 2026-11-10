---
type: montage
store: estrora.com
outil: Klaviyo
recette: "05_CERVEAU_META_ADS/Recette montage flows email Klaviyo"
created: 2026-09-27
updated: 2026-10-22
tags: [email, klaviyo, flows, estrora, table-basse]
---

# Flows email — Estrora (Klaviyo)

> Montage de la recette `05_CERVEAU_META_ADS/Recette montage flows email Klaviyo`, rejoué depuis Olyvor et croisé avec deux formations du wiki : le live EcomBoss avec Rayan (flows et délivrabilité) et le module Email marketing de La Meute (copywriting et DNS).
> **Depuis le 2026-10-22, les 9 mails parlent de la table basse relevable**, seul produit d'Estrora depuis le 2026-10-21. Les luminaires n'apparaissent plus nulle part. Le popup reste, avec le code de bienvenue ; son image montre la table depuis le même jour (§4).
> Pour qui et pourquoi : `Mining verbatims — table basse relevable (2026-10-18)` (persona de la table ; le [[BRIEF NICHE]] reste celui des luminaires).

## 0. État du montage

| Étape | Statut | Qui |
|---|---|---|
| Compte Klaviyo + intégration Shopify | ✅ fait le 2026-09-27 | Raji |
| Clé API dans `~/.claude/estrora-klaviyo.env` | ✅ compte `RKxHmY`. La clé a un **accès complet** (elle lit le compte), plus large que les 11 portées de la recette : la remplacer par une clé restreinte une fois le montage terminé | Raji |
| Intégration d'app Klaviyo activée dans le thème | ✅ `klaviyo.js?company_id=RKxHmY` servi sur estrora.com | Raji |
| Wrapper `_Scripts/klaviyo-api.sh estrora …` (testé : `python3 _Scripts/test_klaviyo_api.py`) | ✅ | Claude |
| Domaine d'envoi `envoi.estrora.com` (Klaviyo + Entri) | ⚠️ vérification Klaviyo et DMARC `p=none` en ligne le 2026-09-27 ; **les 4 NS de `envoi` pas encore visibles chez OVH** : tant qu'ils manquent, les mails partent par le domaine partagé de Klaviyo | Raji |
| Opt-in | ✅ simple, sur la liste `RdKb97` | Raji peut demander le double |
| Code `BIENVENUE10` sur Shopify | ✅ `gid://shopify/DiscountCodeNode/2092947145034`, −10 % sur tout le catalogue, une fois par client, sans fin, cumulable avec la livraison seulement (relu le 2026-10-22) | Claude |
| Klaviyo cité comme sous-traitant dans la politique de confidentialité | ✅ deux paragraphes ajoutés (fin de l'article 5, transferts hors UE) ; Klaviyo est certifiée DPF UE–États-Unis | Claude |
| Flows luminaires (v1 en ligne du 2026-09-27 au 2026-10-22, v2 jamais activée) | remplacés par les flows table basse, gardés en brouillon (§7) | Claude |
| **Popup : image de la table** (Raji, 2026-10-22) | ✅ le popup reste, avec le code `BIENVENUE10` (Raji a d'abord demandé de le retirer, puis s'est ravisé). Son image est la table dressée pour quatre (`emails/popup-table-basse.jpg`, image Klaviyo `387318814`), posée par le thème : l'API refuse de modifier un formulaire publié (`PATCH /api/forms/{id}` exclut les versions live). Vérifié en ligne sur ordinateur le 2026-10-22 | Claude |
| **Mails réécrits pour la table basse** (Raji, 2026-10-22) | voir §3 et §7 | Claude |

## 1. Faits vérifiés — lus sur estrora.com le 2026-10-22

Rien d'autre n'entre dans un mail.

| Fait | Valeur | Lu où |
|---|---|---|
| Produit | Table basse relevable et extensible avec coffre de rangement, seul produit en vente (`table-basse-relevable-extensible-rangement`) | fiche produit, Admin API |
| Dimensions | fermée : 90 cm de long, 47,8 cm de profondeur, 46 cm de haut ; plateau levé : 61,7 cm du sol | description, `custom.cote` |
| Usages | plateau qui monte à hauteur de repas pour manger depuis le canapé ; plateau en deux panneaux qui se déplie pour recevoir ; coffre sous le plateau ; sert aussi de petit bureau | description |
| Matière | panneau de bois d'ingénierie, décor bois brun, charnières en métal ; quatre pieds en métal noir ; étagère basse avec tiroir en tissu noir | description |
| Mécanisme | deux bras en métal, assistés par vérins à gaz (données constructeur) | description |
| Montage | livrée en kit, à monter soi-même. Étapes : panneaux à plat, notice à côté ; montage en suivant la notice, de préférence à deux ; lever puis rabaisser le plateau à vide une première fois avant de remplir le coffre | description, `custom.installation_etapes` |
| Délai | « Expédition sous 2 jours, puis livraison en 2 à 4 jours, soit 2 à 6 jours en tout. » au mot près, précédé de « Votre table est préparée sur commande. » (transparence HALAL) | `/policies/shipping-policy`, FAQ de la fiche |
| Livraison | offerte en France et en Belgique, sans minimum | `/policies/shipping-policy` |
| Suivi | mail de confirmation, puis mail d'expédition avec numéro de suivi | `/policies/shipping-policy` |
| Retours | 14 jours après réception, sans motif ; frais de retour à la charge d'Estrora ; article complet, neuf, dans son emballage d'origine, facture jointe | `/policies/refund-policy` |
| Remboursement | sous 14 jours au plus après réception et inspection de l'article | `/policies/refund-policy` |
| Défaut ou casse | échange ou remboursement, photos à contact@estrora.com | `/policies/refund-policy` |
| Garantie | « Garantie 2 ans » | fiche produit |
| Contact | contact@estrora.com · 0467079575 · du lundi au vendredi, de 9 h à 18 h | `/policies/contact-information` |
| Persona | appartement, souvent un 2 pièces ; pas la place d'une vraie table à manger ; mange devant la télé, dans le canapé ; reçoit de temps en temps | `Mining verbatims — table basse relevable` §3 |
| Objections | le montage (36 % des avis le citent), la place, la hauteur du plateau levé | `Mining verbatims — table basse relevable` §3-4 |

**Interdits faute de source** : avis, note, « déjà X clients », poids, charge maximale, durée de montage, comptes de réseaux sociaux, prix (un prix change, le mail resterait faux), toute date d'expiration du code, tout mot qui trahit le dropshipping (« fournisseur », Temu…).

## 2. Réglages

- **Liste** : `Email List` `RdKb97`, alimentée par le popup. Opt-in simple : le code part tout de suite ; mention de consentement sous le bouton, non pré-cochée.
- **Expéditeur** : Estrora `<contact@estrora.com>`, réponses sur la même adresse. Signature : « L'équipe Estrora ».
- **Code** : `BIENVENUE10`, −10 %, une utilisation par client, **sans date d'expiration**.
- **Boutons** : un mail mène soit au panier abandonné, soit au code. Abandon : « Reprendre ma commande » → `{{ event.extra.checkout_url }}`. Bienvenue : « Utiliser mon code » → `https://estrora.com/discount/BIENVENUE10?redirect=/products/table-basse-relevable-extensible-rangement`, qui pose le code dans le navigateur puis ouvre la fiche de la table. Post-achat : aucun bouton.
- **Images** : le logo seul. Les photos de la table sur le store sont générées : la recette n'admet dans un mail que des photos réelles.
- **Mode sombre** (2026-09-27, choix de Raji sur test réel) : `color-scheme: light only`, logo transparent à halo crème, bouton `#241F19` protégé par un fond en dégradé et deux couches de fusion. Détail dans la recette §3.6.
- **Texte** : aucun tiret long, aucune antithèse « pas X, c'est Y », aucune phrase qui nomme une déception, espaces insécables avant « : », « ? », « ! » et « % » (posées par `build_emails.py`).
- **Pied de chaque mail** : lien de désinscription Klaviyo et adresse postale.

| Flow | Déclencheur | Sortie | Séquence |
|---|---|---|---|
| Bienvenue | inscription à `Email List` | `Placed Order` **ou `Checkout Started`** depuis l'entrée | mail 1 → 2 j → mail 2 → 3 j → mail 3 |
| Abandon de checkout | `Checkout Started` | `Placed Order` depuis l'entrée | 1 h → mail 1 → 1 j → mail 2 → 2 j → mail 3 (non-inscrits seulement) |
| Post-achat | `Placed Order` | — | 1 h → mail 1 → 1 j → mail 2 → 13 j → mail 3 |

- La sortie du Bienvenue sur `Checkout Started` vient du live EcomBoss : un client en train de payer ne reçoit jamais deux séquences à la fois.
- Post-achat 2 passe de J+3 à **J+1** : la table peut arriver dès J+2, le guide de montage doit la précéder.
- Post-achat 3 passe de J+21 à **J+14** : livraison au plus tard à J+6, plus une semaine d'usage.

## 3. Les 9 mails

### Bienvenue 1 — immédiat

**Objet** : Votre code de bienvenue : BIENVENUE10
**Préheader** : 10 % sur votre table, et deux choses à savoir avant de commander.

Bonjour,

Merci de nous avoir laissé votre adresse. Voici votre code :

**BIENVENUE10** 10 % sur votre commande

Le bouton ci-dessous l'active : la remise s'applique toute seule au paiement. Vous pouvez aussi le saisir dans le champ « Code de réduction ». Il s'utilise une fois par client.

Deux choses bonnes à savoir dès maintenant :

- **La livraison est offerte** en France et en Belgique. Expédition sous 2 jours, puis livraison en 2 à 4 jours, soit 2 à 6 jours en tout.
- **Vous avez 14 jours** après réception pour changer d'avis. Le retour est à nos frais.

→ **[Utiliser mon code]**

À bientôt,
L'équipe Estrora

### Bienvenue 2 — J+2 : pour qui elle est faite

**Objet** : Une table basse qui devient table à manger
**Préheader** : Pour qui elle est faite, et les deux mesures à prendre avant de commander.

Bonjour,

Notre table basse relevable est faite pour les salons où il n'y a pas la place d'une table à manger.

Son plateau monte à hauteur de repas, juste devant vos genoux : vous dînez dans le canapé sans vous pencher, puis vous le rabaissez quand c'est fini. Déplié, il s'agrandit pour un apéritif ou un repas entre amis. Et sous le plateau, un coffre garde plaids, télécommandes et jeux de société.

Deux mesures à prendre avant de commander :

- **La place au sol.** Fermée, la table mesure 90 × 47,8 cm. Un carton découpé à cette taille, posé devant le canapé, vous montre la place qu'elle prendra.
- **La hauteur.** Fermée, elle fait 46 cm de haut. Plateau levé, il arrive à 61,7 cm du sol.

Une question sur vos mesures ? Répondez à ce mail avec les vôtres, on vous répond.

Votre code **BIENVENUE10** est toujours actif.

→ **[Utiliser mon code]**

L'équipe Estrora

### Bienvenue 3 — J+5 : le montage

**Objet** : Le montage de votre table, en trois étapes
**Préheader** : Comment elle se monte, et comment fonctionne le plateau.

Bonjour,

La table arrive en kit, à monter soi-même, avec sa notice. Voici comment ça se passe :

- Sortez les panneaux du carton et posez-les à plat, la notice ouverte à côté.
- Montez la table en suivant la notice, de préférence à deux.
- Levez puis rabaissez le plateau à vide une première fois avant de remplir le coffre.

Le plateau se lève sur deux bras en métal, assistés par des vérins à gaz (données constructeur). La table est garantie 2 ans.

Une question sur le montage ? Répondez à ce mail, on vous répond.

Si vous préférez attendre, votre code **BIENVENUE10** reste actif.

→ **[Utiliser mon code]**

L'équipe Estrora

### Abandon 1 — H+1 : rappel simple

**Objet** : Votre table vous attend
**Préheader** : Votre panier est toujours enregistré. Un clic pour reprendre là où vous en étiez.

Bonjour,

Vous étiez en train de commander votre table basse sur estrora.com, et quelque chose vous a interrompu. Ça arrive.

Votre panier est toujours enregistré :

→ **[Reprendre ma commande]**

Une question avant de valider ? Répondez simplement à ce mail, ou écrivez à contact@estrora.com.

L'équipe Estrora

### Abandon 2 — J+1 : les trois questions d'avant-achat

**Objet** : Trois questions avant de vous décider
**Préheader** : Livraison, retours, montage : les réponses, sans petites lignes.

Bonjour,

Votre panier vous attend toujours. Avant de trancher, voici les réponses aux trois questions qu'on se pose avant d'acheter une table basse relevable.

**« Quand vais-je la recevoir ? »**
Votre table est préparée sur commande. Expédition sous 2 jours, puis livraison en 2 à 4 jours, soit 2 à 6 jours en tout. La livraison est offerte en France et en Belgique, et le numéro de suivi vous arrive par mail dès l'expédition. Le détail est sur notre [page Livraison].

**« Et si elle ne me convient pas ? »**
Vous avez 14 jours après réception pour changer d'avis, sans avoir à vous justifier. Le retour est à nos frais. La table revient complète, dans son emballage d'origine, et vous êtes remboursé sous 14 jours au plus après sa réception.

**« Le montage est-il compliqué ? »**
La table arrive en kit avec sa notice, et se monte en suivant ses étapes, de préférence à deux. Elle est garantie 2 ans.

→ **[Reprendre ma commande]**

L'équipe Estrora

### Abandon 3 — J+3 : la remise, pour qui ne l'a pas

Filtre : profils **non inscrits** à `Email List`. Un inscrit a déjà reçu le code : le lui « offrir » serait malhonnête.

**Objet** : 10 %, si ça peut vous aider à trancher
**Préheader** : Le code s'applique à l'étape du paiement, une fois par client.

Bonjour,

Votre panier est toujours en attente. Si c'est le prix qui vous retient, voici 10 % :

**BIENVENUE10**

Il s'applique à l'étape du paiement, une fois par client.

Si c'est autre chose, la place, la hauteur ou le montage, dites-le-nous en répondant à ce mail. On vous répondra franchement.

→ **[Reprendre ma commande]**

L'équipe Estrora

### Post-achat 1 — H+1 : le calendrier

Pas de bouton d'achat dans ce flow : la personne a déjà payé.

**Objet** : Merci. Voici ce qui se passe maintenant
**Préheader** : Préparation, expédition, suivi : le calendrier de votre table.

Bonjour,

Merci pour votre commande. Votre table est préparée sur commande. Expédition sous 2 jours, puis livraison en 2 à 4 jours, soit 2 à 6 jours en tout.

Dès l'expédition, vous recevez un mail avec votre numéro de suivi. Le détail est sur notre [page Livraison].

Une question d'ici là ? Répondez simplement à ce mail, ou écrivez à contact@estrora.com.

L'équipe Estrora

### Post-achat 2 — J+1 : préparer l'arrivée

**Objet** : Avant l'arrivée de votre table
**Préheader** : Le montage en trois étapes, et ce qu'il faut regarder à la réception.

Bonjour,

Votre table arrive bientôt. Prenez deux minutes maintenant : ça vous évitera de chercher au moment d'ouvrir le carton.

**À la réception, regardez le colis.**
S'il est abîmé, ou si une pièce présente un défaut, prenez-le en photo et écrivez à contact@estrora.com. Nous vous proposerons un échange ou un remboursement.

**Le montage, en trois étapes.**

- Sortez les panneaux du carton et posez-les à plat, la notice ouverte à côté.
- Montez la table en suivant la notice, de préférence à deux.
- Levez puis rabaissez le plateau à vide une première fois avant de remplir le coffre.

**Gardez l'emballage d'origine pendant 14 jours.**
Si vous changez d'avis, la table doit revenir complète, dans son emballage.

Liens texte : [page Livraison] · [nous écrire]

L'équipe Estrora

### Post-achat 3 — J+14 : entretien et retour client

**Objet** : Un entretien simple, et une question
**Préheader** : Comment garder votre table comme au premier jour, et ce qu'on aimerait savoir.

Bonjour,

Votre table est chez vous depuis quelques jours. Deux choses.

**D'abord, l'entretien.**
Un chiffon doux, à peine humide, suffit pour le plateau et les pieds. Évitez les produits abrasifs sur le décor bois et sur le métal. Essuyez tout de suite un liquide renversé.

**Ensuite, une question.**
Votre table fait-elle dans votre salon ce que vous attendiez ? Répondez à ce mail en une ligne, quelle que soit la réponse : c'est ce qui nous aide à nous améliorer.

L'équipe Estrora

## 4. Le popup

| Réglage | Valeur |
|---|---|
| Formulaire | `VRC2kS` « Estrora — Popup bienvenue 10 % (v2) », publié le 2026-09-27, réglé sur « Uniquement sur un déclencheur personnalisé » |
| Titre | 10 % sur votre première commande |
| Sous-titre | aucun : retiré à la demande de Raji le 2026-09-27 |
| Image | `Niches/luminaires/emails/popup-table-basse.jpg` : la table dépliée et dressée pour quatre devant le canapé (image 3 de la fiche), recadrée en portrait 3:4 ; sur ordinateur seulement, à gauche du formulaire, masquée sur mobile. Depuis le 2026-10-22, à la place du salon au lampadaire Colonne 183 |
| Champ / bouton | Votre adresse e-mail / « Recevoir mon code » |
| Mention, sous le bouton, non pré-cochée | En vous inscrivant, vous acceptez de recevoir nos e-mails. Désinscription en un clic. Politique de confidentialité. |
| Étape 2 | « Votre code : BIENVENUE10 — à saisir à l'étape du paiement. Il vous attend aussi dans votre boîte mail. » |
| Ouverture | 20 s après le choix des cookies, par `theme/snippets/estrora-popup-klaviyo.liquid` |
| Fréquence | une fois par visiteur tous les 30 jours ; jamais sur le panier ni pour un profil déjà connu |
| Bandeau cookies | le popup passe **au-dessus** du bandeau, et un toucher sur le bandeau ne le ferme plus (recette, piège 13) |
| Fermeture | **à la croix seulement** (demande de Raji, 2026-09-27). Échap ferme toujours au clavier |
| Message d'erreur du champ | **en anglais** (« This email is invalid ») : à traduire dans l'interface Klaviyo |
| Objectif | ≥ 3 % de soumission ; en dessous, retravailler l'offre avant le design |

**Comment l'image est posée.** Le formulaire publié garde l'ancienne image : l'API ne modifie pas un formulaire en ligne. Le snippet `estrora-popup-klaviyo.liquid` (point 3) remplace l'image dès que le popup entre dans la page. Pour la changer proprement dans Klaviyo : *Formulaires d'inscription* → `VRC2kS` → modifier → cliquer l'image sur les deux étapes (Capture et Confirmation) → choisir `estrora-popup-table-basse` dans la bibliothèque → publier. Le bloc du thème ne trouve alors plus l'ancienne image et ne fait plus rien.

☪️ Ni compte à rebours, ni « plus que X en stock », ni roue de la fortune.

## 5. Ce que les formations ont apporté

| Source | Reprise | Écartée, et pourquoi |
|---|---|---|
| EcomBoss, Rayan | sortie du Bienvenue sur `Checkout Started` ; un seul code, à 10 % ; sous-domaine d'envoi dédié ; désinscription dans chaque mail ; pas de remise répétée ni d'emojis en rafale | « stocks, urgence » dans le Bienvenue : interdits sauf s'ils sont réels |
| EcomBoss, séquence retard proactive | le post-achat donne le calendrier à H+1 et prépare l'arrivée avant la livraison | 3 mails de retard : la page annonce 2 à 6 jours ; à ajouter si les délais réels s'allongent |
| La Meute, module Email | le mail est d'abord un exercice de copywriting ; procédure DNS identique à la recette | la partie WhatsApp : hors périmètre |
| Tom Boeglin (recette) | les 3 flows, les délais, aucune remise avant 24 h | les 7 autres flows : attendent des données (recette §9) |

## 6. Contrôle halal — passé le 2026-10-22

- [x] Chaque fait d'un mail est dans la table du §1.
- [x] Aucun avis, aucune note, aucun témoignage. Les avis de la fiche viennent d'acheteurs du modèle ailleurs : ils n'entrent pas dans un mail.
- [x] Aucun compte à rebours, aucun stock, code sans date d'expiration, aucun prix.
- [x] Délai au mot près de la page Livraison, avec « préparée sur commande ».
- [x] Les pages ciblées (fiche, page Livraison, politique de retour) disent la même chose que les mails.
- [x] Le logo seul ; aucune image générée du produit.
- [x] Aucun mot qui trahit le dropshipping.

## 7. Identifiants Klaviyo

La source machine est `Niches/luminaires/emails/klaviyo-ids.json`.

- **Compte** : Estrora, clé publique (Site ID) `RKxHmY`.
- **Liste** : `RdKb97` « Email List », opt-in simple, reliée au flow Bienvenue. Une liste jumelle `Xe3Shb` (« Email List », double opt-in) a été créée par l'intégration à la même minute : on n'y touche pas.
- **Métriques Shopify** : `Placed Order` `TKQmL8` · `Checkout Started` `T8Pj9v`.
- **Templates de la bibliothèque** : `welcome-1` Yrudew · `welcome-2` Srbw6s · `welcome-3` W23h7q · `checkout-1` XNtaBT · `checkout-2` TAAkYi · `checkout-3` Vp2euM · `postachat-1` YkQWT8 · `postachat-2` U8Y9fx · `postachat-3` XHPUgv. Texte table basse depuis le 2026-10-22. Klaviyo les clone dans les flows sous d'autres identifiants.
- **Flows table basse** : voir `klaviyo-ids.json`, clés suffixées « — table basse ».
- **Flows luminaires**, en brouillon, récupérables : v1 Bienvenue `TDcBbb` · Abandon `XLsatn` · Post-achat `U6X972` (en ligne du 2026-09-27 au 2026-10-22) ; v2 `WNzkdF` · `RkErkQ` · `VtTYD3` (jamais activés). Les supprimer demande l'accord de Raji.
- **Popup** : `VRC2kS`, en ligne ; image remplacée par le thème depuis le 2026-10-22 (§4). Image de la table dans la bibliothèque Klaviyo : `387318814`.
- **Logo des mails** : image Klaviyo `375966964`, transparente à halo crème (`emails/estrora-logo-mail-600-halo.png`).
- **Tests internes** : liste `SquKQ3` « Estrora — tests internes » (une seule adresse, celle de Raji). Campagne vers cette liste, *smart sending* coupé. Jamais par le connecteur Gmail.

Pour changer un mail, suivre la recette §5 : un flow créé par API ne se modifie pas par API. On corrige ici, on régénère (`build_emails.py`), on met à jour les templates de la bibliothèque (`klaviyo_montage.py maj-templates`), puis on recrée les flows avec un nouveau suffixe et on bascule les statuts.
