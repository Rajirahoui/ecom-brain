# Pipeline pages légales — Estrora

Généré le 2026-09-07. Reproduit les 7 pages légales du store `sduiz1-1g.myshopify.com`.

## Ce que fait le pipeline

1. `build_legal.py` lit les gabarits verbatim de `raw/pages-legales-fr/`, applique les 4 corrections
   du § 2 de `03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Configuration_Shopify/Pages légales (gabarits FR).md`,
   applique l'adaptation entité belge, substitue la table de variables, écrit `pages/*.html`.
2. `push_legal.py` crée les pages et branche les policies checkout (première passe).
3. `push_update.py` met à jour des pages déjà créées (passes suivantes).

Les deux scripts de push lisent le jeton dans un fichier `.tok` du répertoire courant, en mode 600,
obtenu par `client_credentials` — jamais commité.

## Table de remplissage au 2026-09-07

| Variable | Valeur | Source |
|---|---|---|
| Nom du site | Estrora | domaine estrora.com |
| Exploitant | Reda Tahraoui, personne physique | Raji, 2026-09-07 |
| Adresse | Rue des Eburons 66, Boîte 01, 4000 Liège, Belgique | Raji, 2026-09-07 |
| Téléphone | 0467079575 (`+32467079575`) | Raji, 2026-09-07 |
| Horaires SAV | du lundi au vendredi, de 9h à 18h | Raji, 2026-09-07 |
| Pays livrés | France, Belgique | zone de livraison du store |
| Rétractation | 14 jours | plancher légal |
| Délai de préparation | 1 à 2 jours ouvrés | Raji, 2026-09-07 |
| Délai d'acheminement | 1 à 7 jours ouvrés | Raji, 2026-09-07 |
| Délai total | 2 à 9 jours ouvrés | somme des deux |
| Heure de coupure | aucune | Raji, 2026-09-07 — la ligne est retirée de la page Expédition |
| Quantité max par commande | aucune | Raji, 2026-09-07 — clause réécrite sans chiffre |
| Frais de retour | à notre charge, sans condition de montant | Raji, 2026-09-07 |
| Frais de port | offerts, 0 €, sans condition | tarif réellement paramétré |
| Adresse de retour | = adresse de l'exploitant | par défaut, aucun fournisseur sourcé |

## Ce qui reste en variable, et pourquoi

| Variable | Débloquée par |
|---|---|
| `NUMERO_ENTREPRISE_BCE`, `NUMERO_TVA` | immatriculation à la BCE — non engagée |
| `MEDIATEUR` | adhésion à un médiateur de la consommation — non souscrite |
| `MOYENS_PAIEMENT` | supprimé le 2026-09-07 : la CGV renvoie désormais aux moyens affichés au règlement |

Aucune de ces valeurs ne doit être inventée : gate HALAL § 3.
