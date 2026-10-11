---
date: 2026-10-11
tache: A2 du plan de lancement Calinuage, demande des certificats
envoi: par Raji, depuis son compte AliExpress, messagerie vendeur (pas le formulaire)
---

# Demande de certificats aux vendeurs

Lié : [[BRIEF NICHE]]

## Message à envoyer (anglais, à coller tel quel)

> Hello,
>
> I run a baby shop in France and I would like to sell your product [PRODUCT LINK].
> Because it is a toy for babies, I need these documents before ordering:
>
> 1. The CE Declaration of Conformity for this exact product.
> 2. The EN 71-1, EN 71-2 and EN 71-3 test reports (lab name, report number, date).
> 3. The minimum age written on the test report (0+ months, 3+ months, 3+ years...).
> 4. The exact material composition and the size in cm.
> 5. The washing instructions.
> 6. Real photos of the product (product only, no people), from your warehouse.
>
> Do you also have a flat baby comforter (a soft square blanket with a small animal head) in the same style?
>
> Can you ship in a neutral package, with no price, no invoice and no advertising inside?
>
> Thank you very much.

## Traduction pour Raji

Bonjour, je tiens une boutique bébé en France et je voudrais vendre votre produit [lien]. Comme c'est un jouet pour bébé, il me faut avant de commander : la déclaration CE de ce produit précis ; les rapports de test EN 71-1, 71-2 et 71-3 (labo, numéro, date) ; l'âge minimum écrit sur le rapport ; la composition exacte et la taille en cm ; les consignes de lavage ; de vraies photos du produit seul. Avez-vous aussi un doudou plat (carré tout doux avec une petite tête d'animal) dans le même style ? Pouvez-vous expédier en colis neutre, sans prix, sans facture et sans publicité ? Merci.

## Fiches à contacter

| Produit | Fiche |
|---|---|
| Doudou lapin (peluche) | https://fr.aliexpress.com/item/1005007892428372.html |

Les plaids bébé et langes (1005005574671611, 1005008471756525) sont du textile : pas de certificat jouet, seulement la composition, la taille et l'entretien (questions 4, 5, 6).

La liste des doudous est courte parce qu'AliExpress n'a presque pas de vrai doudou plat dans ses meilleures ventes : la question « flat baby comforter » sert à en trouver chez les vendeurs qui répondent.

## Ce qui compte comme « transmis »

Un certificat est `transmis` seulement si :
- le document est reçu (PDF ou photo lisible), pas promis ;
- il porte un nom de laboratoire, un numéro de rapport et une date ;
- le nom ou la référence du produit correspond à la fiche ;
- l'âge minimum y est écrit.

Sinon le statut reste `promis` ou `absent`, et le doudou ne peut pas entrer au catalogue (valeur 4 du BRIEF). Une réponse « CE ok » sans document ne vaut rien.

## Après les réponses

1. Reporter chaque statut dans `_donnees/sourcing.json` et le tableau produits.
2. Verdict A4 : GO si au moins 3 doudous ont un certificat `transmis`, un coefficient ≥ 2,5 et un coffret à 100 € ou plus ; sinon NO-GO avec la colonne qui tue.
3. Sur GO seulement : création du store par Raji, puis tâches C3 à C5.
