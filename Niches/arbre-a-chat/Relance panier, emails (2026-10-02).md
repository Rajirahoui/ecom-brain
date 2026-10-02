---
type: copy
niche: arbre-a-chat
created: 2026-10-02
statut: valide
tags: [ecom, email, relance, copy, arbre-a-chat]
---

# Relance panier abandonné, les deux emails

Automatisation Messaging (Shopify Email), champ « À » sur Tous les clients. Spec : `docs/superpowers/specs/2026-10-02-offre-fiche-et-relance-panier-design.md` § 4.

Faits repris, tous vérifiables sur le site : livraison offerte en France métropolitaine, retours sous 30 jours transport offert, code `OCTOBRE10` (10 %, une utilisation par client, fin le 7 novembre 2026 à 23 h 59, non cumulable). Aucun délai de livraison cité : il n'est pas encore constaté.

## Email 1, envoyé 10 minutes après l'abandon (sans code)

- Objet : Votre panier est toujours là
- Pré-en-tête : Il est enregistré tel quel. Livraison offerte en France métropolitaine.
- Corps :

  > Bonjour,
  >
  > Vous avez commencé une commande sur Chateliers sans la terminer. Votre panier est enregistré tel quel :
  >
  > *[bloc articles de Messaging]*
  >
  > Une question sur les dimensions ou le montage ? Répondez à cet email, nous vous répondons.
  >
  > - Livraison offerte en France métropolitaine
  > - Retours sous 30 jours, transport offert
  >
  > **[ Reprendre ma commande ]**

- Signature : L'équipe Chateliers

## Email 2, envoyé 24 heures après l'abandon (code 10 %)

- Objet : 10 % sur votre panier avec le code OCTOBRE10
- Pré-en-tête : Une utilisation, valable jusqu'au 7 novembre 2026 à 23 h 59.
- Corps :

  > Bonjour,
  >
  > Votre panier vous attend toujours. Voici 10 % de remise sur votre commande, si cela peut vous décider.
  >
  > **Code : OCTOBRE10**
  >
  > - 10 % sur toute la commande
  > - Une utilisation par client
  > - Valable jusqu'au 7 novembre 2026 à 23 h 59
  > - Non cumulable avec les autres remises en cours
  >
  > Le bouton ci-dessous applique le code pour vous. Sinon, saisissez-le au paiement, dans le champ du code de réduction.
  >
  > **[ Utiliser mon code ]**
  >
  > Livraison offerte en France métropolitaine. Retours sous 30 jours, transport offert.
  >
  > Une question avant de commander ? Répondez à cet email.

- Signature : L'équipe Chateliers

## Ce qui a été écarté, et pourquoi

- « La remise la plus avantageuse est gardée » : faux dans un cas. Sur un arbre avec le griffoir à moitié prix, Shopify refuse le code même s'il rapportait plus (panier réel du 02/10). On dit seulement « non cumulable ».
- Toute mention de stock, de « derniers articles » ou de date autre que la fin réelle du code : gate HALAL.

## Entretien mensuel

Le 1er de chaque mois : `python3 code_relance.py --mois <AAAA-MM> --ecrire` (depuis `build-theme/`), puis remplacer dans l'email 2 le code et la date (objet, pré-en-tête, corps, bouton). Messaging n'a pas d'API.
