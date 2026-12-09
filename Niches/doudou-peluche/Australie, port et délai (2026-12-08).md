---
type: controle
niche: doudou-peluche
date: 2026-12-09
---

# Australie, port et délai (relevé du 09/12/2026)

**AU_OUVRABLE = vrai depuis le 09/12, décision de Raji : 8 à 15 jours ouvrés vers l'Australie.** Marché `gid://shopify/Market/120507400523` passé ACTIVE, sous-dossier /en-au, anglais publié.

Ce qui a changé le 09/12 :
- Option Standard de chaque marché : acheminement affiché au paiement aligné sur la page livraison, 5 à 8 jours ouvrés en Europe (il disait 3 à 5, plus court que le réel) et 7 à 13 vers l'Australie (`donnees/marches.py`, `ACHEMINEMENT`).
- Pages livraison et CGV, politique d'expédition : les six pays desservis, la ligne Australie (8 à 15 jours ouvrés) et les prix en AUD pour l'Australie (`donnees/legal.py`, `MARCHES_LIVRAISON`, `MARCHES_CGV`). Ces pages disaient encore « France métropolitaine » seule.
- Anglais (servi seulement sur /en-au) : « 8 to 15 business days » partout où le français dit 6 à 10 (`i18n/glossaire.py`).
- Reste à faire : une commande test vers l'Australie pour confirmer le délai réel.

Avant le 09/12 : **AU_OUVRABLE = faux**, marché laissé en brouillon.

Le site annonce « livrée en 6 à 10 jours ouvrés » (`build-theme/donnees/legal.py`). Raji a décidé le 08/12 d'annoncer les mêmes délais partout. Vers l'Australie, AliExpress estime 4 à 11 jours ouvrés à compter du jour de la commande fournisseur, et jusqu'à 13 pour l'oie personnalisée. Sur les 10 références, aucune ne tient le haut de la fourchette. Annoncer 6 à 10 jours vers l'Australie serait un délai non tenu (gate HALAL, délai annoncé et respecté).

Le port n'est pas le problème : livraison gratuite sur 9 références, 2,36 € sur l'oie personnalisée.

## Relevé

Chrome de debug, `aep_usuc_f` réglé sur `region=AU`, commande supposée le mercredi 09/12. Contrôle de la région : la même fiche (1005005829547122) donne 17 au 20/12 vers la France et 17 au 24/12 vers l'Australie.

| Référence AliExpress | Article | Port AU | Livraison estimée | Jours ouvrés |
|---|---|---|---|---|
| 1005013424256908 | peluches couchées (cochon allongé, vendu) | gratuit | 16 au 23/12 | 5 à 10 |
| 1005009974580291 | chats 25 cm (chat tricolore, vendu) | gratuit | 17 au 24/12 | 6 à 11 |
| 1005005829547122 | doudou plat mousseline (lapin arc-en-ciel, vendu) | gratuit | 17 au 24/12 | 6 à 11 |
| 1005010643961610 | oie personnalisée brodée | 2,36 € | 17 au 28/12 | 6 à 13 |
| 1005009384121474 | peluches kawaii | gratuit | 15 au 22/12 | 4 à 9 |
| 1005012527749707 | oies 50 cm | gratuit | 17 au 24/12 | 6 à 11 |
| 4001262967119 | couvertures doudou | gratuit | 16 au 23/12 | 5 à 10 |
| 1005004268406271 | tricératops | gratuit | 17 au 24/12 | 6 à 11 |
| 1005005574671611 | couvertures bébé | gratuit | 15 au 22/12 | 4 à 9 |
| 1005006991766794 | dinosaures | gratuit | 17 au 24/12 | 6 à 11 |

Sélection : les 3 articles des 3 commandes reçues depuis septembre, puis les 7 références qui portent le plus de fiches (`build-theme/avis/refs-2026-11-13.json`). Les estimations comptent depuis la commande fournisseur, avant les 1 à 2 jours de préparation.

## Ce qui débloque l'Australie (décision de Raji)

Annoncer pour l'Australie seulement un délai qui tient le relevé, par exemple « 8 à 15 jours ouvrés » (sous le plafond de 30 jours), puis le confirmer par une commande test. Il faut changer trois choses, propres au marché AU : l'option Standard du marché (transit), le texte de livraison du thème en anglais, la page livraison en anglais.
