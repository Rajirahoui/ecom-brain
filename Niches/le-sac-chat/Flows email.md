---
type: montage-email
niche: le-sac-chat
compte: Klaviyo « Le Sac Chat » (VWbHT8)
date: 2026-11-02
recette: 05_CERVEAU_META_ADS/Recette montage flows email Klaviyo
statut: brouillon, activation sur OK de Raji
---

# Flows email le-sac-chat

Demande de Raji, le 2026-11-02 : le flow d'abandon de panier, le post-achat, et l'envoi des cadeaux promis sur les fiches (ebook + code de 20 €). Pas de popup.

Ce fichier est la **seule source du texte** des mails. `emails/build_emails.py` le lit et écrit les templates ; `emails/klaviyo_montage.py` les envoie dans Klaviyo et crée les flows en brouillon.

## 1. Faits vérifiés sur le store le 2026-11-02

| Fait | Valeur | Lu où |
|---|---|---|
| Livraison | offerte sur tout le catalogue, tarif à 0 € pour France, Belgique, Suisse, Luxembourg, Andorre | profil de livraison Shopify, politique d'expédition |
| Préparation | expédition sous 2 jours ouvrables maximum | politique d'expédition §2 |
| Transit | « délai estimé : 1 à 2 semaines » ; les livraisons réelles ont pris 8 à 15 jours (doc offre du 29-10). Les mails ne donnent **pas** de délai de transit : ils renvoient à la page | politique d'expédition §3 |
| Suivi | numéro de suivi envoyé par e-mail à l'expédition | politique d'expédition §4 |
| Retours | 14 jours après réception ; l'étiquette de retour est fournie | politique de remboursement, FAQ des collections |
| Cadeaux d'un sac | ebook de 17 pages (le-sac-chat.com/ebook-offert), vraie carte cadeau Shopify de 20 € (solde réutilisable, sans date de fin), livraison offerte | Contenu > Fichiers, 150 cartes cadeaux Shopify créées le 2026-11-02, coupon Klaviyo `CARTE20` (codes des cartes) |
| Contact | chatsacofficiel@gmail.com · Rue des Eburons 66, 4000 Liège, Belgique | page Contact, compte Klaviyo |
| Conseil d'habituation | sac ouvert 2 à 3 jours, tee-shirt à votre odeur et friandise, fermé 5 minutes puis récompense, premier trajet court | texte de la collection « Sac à dos pour chat » |
| Taille | le chat doit se tenir debout, se retourner et s'allonger sans toucher les parois ; mesurer du museau à la base de la queue et ajouter 10 cm | texte de la collection « Sac à dos pour chat » |

Interdits faute de source : avis, note moyenne, nombre de clients, délai de transit chiffré.

## 2. Réglages des flows

| Flow | Déclencheur | Filtre | Séquence |
|---|---|---|---|
| Abandon de panier | `Checkout Started` | aucune commande depuis l'entrée | 1 h → abandon 1 → 1 j → abandon 2 → 2 j → abandon 3 |
| Post-achat | `Placed Order` | aucun | 1 h → post-achat 1 → 2 j → post-achat 2 → 19 j → post-achat 3 |
| Vos cadeaux | `Placed Order` dont une ligne appartient à une collection de sacs | aucun | 5 min → cadeaux |

Le post-achat 3 tombe à J+21 : 2 jours de préparation, 2 semaines de transit annoncées, une semaine d'usage.

## 3. Les 7 mails

### Abandon 1 — H+1

**Objet** : Votre sac vous attend
**Préheader** : Votre panier est gardé, vous pouvez reprendre où vous en étiez.

Bonjour{% if first_name %} {{ first_name }}{% endif %},

Vous avez commencé une commande sur Le Sac Chat sans la terminer. Votre panier est toujours là.

→ **[Reprendre ma commande]**

Avec chaque sac, la livraison est offerte, ainsi que notre ebook « 5 étapes simples pour garder votre chat calme pendant le voyage » et une carte cadeau de 20 € à utiliser sur le site.

Une question avant de valider ? Répondez simplement à ce mail.

L'équipe Le Sac Chat

### Abandon 2 — J+1

**Objet** : Livraison, retours, taille : nos réponses
**Préheader** : Les trois questions qu'on nous pose le plus avant de commander.

Bonjour{% if first_name %} {{ first_name }}{% endif %},

Voici les réponses aux trois questions qu'on nous pose le plus souvent avant une commande.

**La livraison.** Elle est offerte. Votre commande est préparée et expédiée sous 2 jours ouvrés, puis vous recevez un numéro de suivi par e-mail. Le délai de livraison est indiqué sur notre [page Livraison].

**Les retours.** Vous avez 14 jours après la réception pour nous retourner le sac. Nous vous envoyons l'étiquette de retour.

**La taille.** Votre chat doit pouvoir se tenir debout, se retourner et s'allonger sans toucher les parois. Mesurez-le du museau à la base de la queue, ajoutez 10 cm, puis comparez avec les dimensions de la fiche.

→ **[Reprendre ma commande]**

L'équipe Le Sac Chat

### Abandon 3 — J+3

**Objet** : Besoin d'aide pour choisir ?
**Préheader** : Donnez-nous le poids de votre chat, on vous répond.

Bonjour{% if first_name %} {{ first_name }}{% endif %},

Votre panier est toujours enregistré.

Vous hésitez entre deux modèles ? Répondez à ce mail avec le poids de votre chat et l'usage prévu : voiture, train, avion ou vétérinaire. Nous vous indiquons le sac qui lui convient.

→ **[Reprendre ma commande]**

Pour chaque sac : livraison offerte, ebook offert et carte cadeau de 20 €.

L'équipe Le Sac Chat

### Post-achat 1 — H+1

**Objet** : Merci pour votre commande
**Préheader** : Voici ce qui se passe maintenant.

Bonjour{% if first_name %} {{ first_name }}{% endif %},

Merci pour votre commande. Voici les prochaines étapes.

- **Sous 2 jours ouvrés** : votre commande est préparée et confiée au transporteur.
- **Dès l'expédition** : vous recevez un e-mail avec votre numéro de suivi.
- **La livraison** : son délai est indiqué sur notre [page Livraison].

Une question d'ici là ? Répondez à ce mail.

L'équipe Le Sac Chat

### Post-achat 2 — J+2

**Objet** : Préparer votre chat à son sac
**Préheader** : Trois gestes simples à faire dès l'arrivée du sac.

Bonjour{% if first_name %} {{ first_name }}{% endif %},

Votre sac arrive bientôt. Un chat l'accepte mieux quand il le découvre sans contrainte. Dès qu'il est là :

- Posez-le ouvert dans la pièce où votre chat passe ses journées, et laissez-le l'explorer 2 à 3 jours.
- Glissez à l'intérieur un tee-shirt qui porte votre odeur, et une friandise.
- Fermez-le 5 minutes avec votre chat dedans, puis récompensez-le à la sortie. Faites un premier trajet court, dans un endroit calme.

Toutes les étapes, jusqu'au jour du départ, sont dans notre guide gratuit : [lire le guide].

L'équipe Le Sac Chat

### Post-achat 3 — J+21

**Objet** : Votre sac vous convient ?
**Préheader** : Dites-nous ce qui va, et surtout ce qui ne va pas.

Bonjour{% if first_name %} {{ first_name }}{% endif %},

Votre sac est arrivé depuis quelques jours. Pour qu'il reste propre et solide :

- Si votre modèle a un coussin amovible, lavez-le en suivant son étiquette.
- Passez un chiffon humide sur le tissu et les filets, puis laissez sécher le sac ouvert.
- Rangez-le ouvert, à la portée de votre chat : il reste un endroit familier pour lui.

Et vous, le sac fait-il ce que vous attendiez ? Répondez à ce mail, surtout si la réponse est non.

L'équipe Le Sac Chat

### Cadeaux — 5 min

**Objet** : Vos cadeaux : l'ebook et votre carte cadeau de 20 €
**Préheader** : Merci pour votre commande, voici ce qui l'accompagne.

Bonjour{% if first_name %} {{ first_name }}{% endif %},

Merci pour votre commande. Comme promis sur la page de votre sac, voici vos deux cadeaux.

**1. Votre ebook « 5 étapes simples pour garder votre chat calme pendant le voyage »**
17 pages pour préparer votre chat, du premier essai du sac au jour du départ.

→ **[Télécharger mon ebook]**

**2. Votre carte cadeau de 20 €**

**CODE** Carte cadeau Le Sac Chat de 20 €, sans date de fin

Saisissez ce code au moment du paiement, dans le champ « Code de réduction ou carte-cadeau ». Si vous ne dépensez pas tout, le reste du solde reste sur la carte pour une prochaine commande.

La livraison de votre commande est offerte, comme pour toutes nos commandes.

L'équipe Le Sac Chat
