---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar en velours bleu canard, dossier demi-lune à coutures verticales, vérin noir réglable de 60 à 82 cm — lot de 2"
fournisseur: "Temu 609508654999146"
created: 2026-11-18
statut: en ligne (2026-11-18), génération automatique du lot, faite sur le PC
---

# Carrousel v2 — Tabouret de bar velours bleu canard réglable

Fait par la génération automatique lancée par Raji le 17-11 (modèle n° 28 du lot), le 18-11 au matin, **sur le PC Windows** (le Mac avait les modèles 22 à 25 en cours : le PC a pris la fin de la liste). Structure de prompts du chenille terracotta (`../tabouret-chenille-terracotta-65-cm-lot-4-v2/`, PC) ; le pied (vérin, manette, anneau, socle disque) et le guide à deux panneaux viennent du velours bordeaux réglable (`../tabouret-velours-bordeaux-reglable-v2/`, Mac).

**Décor :** D5 « Noyer et plan blanc », pour les images 1 et 12, 2e usage (la rotation reprend au plus ancien). Le 1er usage, le velours bleu à dossier haut (`../tabouret-velours-bleu-dossier-haut-v2/`), avait la péninsule vue de face, un vase d'eucalyptus, une carafe et le frigo à droite. Ici : appareil de biais, frigo à gauche, péninsule en noyer à plan blanc fin à 90 cm, plateau rond en noyer avec une cruche blanche, romarin en pot de terre cuite, prise française au-dessus du plan du fond.

**Références jointes au moteur** (toutes viennent de `refs/temu-609508654999146/` ; aucun avis, aucune photo client ; le fournisseur n'a que des rendus) :

| Fichier | Source | Rôle |
|---|---|---|
| `refs/1-produit-fournisseur.jpg` | `galerie/05.jpg`, entière | forme et vraie couleur : deux tabourets sur fond blanc |
| `refs/2-fournisseur-deux-angles.jpg` | `galerie/01.jpg`, entière | même paire, autres angles |
| `refs/3-fournisseur-dossier.jpg` | `galerie/05.jpg`, recadrée sur le dossier et l'assise du tabouret de gauche | coutures verticales du dossier, velours |
| `refs/4-fournisseur-dos.jpg` | `galerie/02.jpg`, recadrée sur le tabouret de droite vu de trois-quarts arrière, sans les personnes (un bout de jambe reste au bord gauche : le prompt dit de l'ignorer) | dos lisse du dossier ; images 9 et 10 seulement |
| `refs/6-fournisseur-matiere.jpg` | `galerie/05.jpg`, recadrée plus serré sur le dossier | matière, pour l'image 4 (avec la 3) |

Cotes : `refs/5-cotes-fournisseur.jpg` (`galerie/04.jpg`).

**Produit (bloc PRODUIT des prompts) :** velours ras bleu canard ; dossier en demi-lune, bord supérieur en arc continu, côtés qui enveloppent l'arrière de l'assise, trois coutures verticales sur la face avant (quatre panneaux), dos lisse ; coussin d'assise séparé, 43 × 40 cm, avant arrondi ; dessous noir mat : platine, manette, vérin, anneau repose-pieds rond posé vers l'avant et fixé par deux bras, socle disque bombé de 38,5 cm. Assise de 60 à 82 cm, hauteur totale de 84 à 106 cm, dossier de 26 cm. Ni pieds, ni accoudoirs, ni chrome.

**Cas particuliers du brief appliqués :**
- **⛔ Pivot 360°** annoncé par le fournisseur : jamais repris (règle de Raji), ni dans les prompts ni dans les textes alternatifs.
- **Vue de dos réelle** : le tabouret de droite de `galerie/02.jpg`, vu de trois-quarts arrière. Les images 9 et 10 restent des vues de dos.
- **Réglable** : guide à deux panneaux, comme le gris et le bordeaux : îlot de 90 cm (assise de 62 à 65 cm), table haute de 105 cm (assise de 75 à 80 cm), « Ce tabouret se règle de 60 à 82 cm : il convient aux deux. » Le profil généré montre le vérin réglé bas (assise vers 64 cm, mesurée avec les 26 cm du dossier) : pour la table haute, la colonne est rallongée (tranche de colonne nue répétée sous l'anneau, qui monte avec l'assise comme l'indique le fournisseur, repose-pieds de 21 à 43 cm).
- **Cotes (image 3)** : base générée vérin au plus bas ; cotes du fournisseur (`galerie/04.jpg`) : assise de 43 cm, hauteur d'assise 60 à 82 cm, hauteur totale 84 à 106 cm, socle de 38,5 cm. Pas tracés : 40 cm de profondeur d'assise et 48 cm de profondeur totale (illisibles de face), 26 cm de dossier, repose-pieds à 21-43 cm (troisième plage, planche trop chargée). Pas de « Ø ».
- **Avis** : la fiche Temu n'a aucun avis (`avis.md` : 0 annoncé). Pas de carte : l'image 12 devient une 2e photo en situation, sans aucun texte.

**Moteur :** Codex en ligne de commande, compte 2 (`~/.codex-compte2`), par `../_outils/codex_carrousel.py`, deux générations en parallèle, de 77 s à 125 s par image, toutes au premier essai. Incident : pendant le 1er lancement, la synchro git du vault est restée bloquée au milieu d'un rebase (deux synchros lancées en même temps), ce qui a retiré du disque les références et les prompts du modèle en pleine génération ; 5 images étaient faites (01, 02, 03, 04, 07), les 6 autres ont été relancées après réparation du dépôt. Journal : `_travail/generation-pc.log`. Prompts : `_travail/ecrire_prompts.py`.

**Retouches après génération :**
- **Prise de l'image 1** : un point entre les trous, une marque en bas et une encoche à droite (prise allemande, brief § 5), effacés par `_travail/prise_nettoyage.py`. Avant : `_travail/01-ilot-deux-tabourets-avant-prise.png`. La prise de l'image 12, floue, n'a aucune marque : laissée telle quelle.
- **Marges blanches** : images 6, 8, 9 et 11 cadrées trop serré (95 à 98 % de la hauteur) ; réduites et recentrées à 80 % par `_travail/marges.py`. Originaux : `_travail/*-brut.png`.

| # | Fichier | Contrôle (18/11, PC) |
|---|---|---|
| 1 | `01-ilot-deux-tabourets.png` | 2 tabourets entiers devant la péninsule en noyer à plan blanc, frigo blanc à gauche, meubles bas en noyer à poignées laiton, plateau en noyer avec cruche blanche, romarin en terre cuite, carrelage gris clair ; prise française au-dessus du plan du fond (retouchée). Velours bleu canard, coutures verticales, vérin et socle noirs fidèles. Ni dehors, ni personne, ni nourriture. |
| 2 | `02-fond-blanc-deux-angles.png` | Fond blanc ; à gauche de trois-quarts, à droite presque de face. |
| 3 | `03-cotes.png` | `_travail/cotes.py` sur `_travail/03-cotes-base.png` : 43 cm sur l'assise, 60 à 82 cm et 84 à 106 cm à droite, 38,5 cm sous le socle. Police DM Sans Medium. |
| 4 | `04-macro-velours.png` | Couture verticale nette entre deux panneaux, velours bleu canard, bord de l'assise en bas. |
| 5 | `05-guide-hauteurs.png` | `_travail/guide_hauteurs.py ../_polices _travail/06-profil-brut.png 05-guide-hauteurs.png` : deux panneaux, colonne rallongée pour la table haute. |
| 6 | `06-profil.png` | Profil strict, dossier à gauche, anneau vers l'avant, manette. Marges remises. |
| 7 | `07-gros-plan-dossier-assise.png` | Dossier à coutures et assise de près, coupé à droite, manette. |
| 8 | `08-face.png` | Face stricte, symétrique. Marges remises. |
| 9 | `09-dos.png` | Dos lisse du dossier, sans couture. Marges remises. |
| 10 | `10-gros-plan-dos.png` | Trois-quarts arrière de près : dos lisse, assise au-delà, manette, coupé à gauche. |
| 11 | `11-trois-quarts-avant.png` | Trois-quarts avant. Marges remises. |
| 12 | `12-situation.png` | Même cuisine, appareil de biais par la droite : un tabouret proche contre la péninsule, le second plus loin contre la même péninsule, frigo à gauche, plateau et romarin sur le plan. Aucun texte. |

## En ligne sur Shopify (2026-11-18)

Ces 12 images remplacent les 9 du v1 sur `tabouret-de-bar-velours-bleu-canard-reglable-lot-de-2` (`gid://shopify/Product/16371323994437`, ACTIVE). Le v1 contenait en image 9 une carte « avis client, tabouret de bar velours marron », qui ne parlait pas de ce modèle : elle disparaît avec lui.
- Envoi par `../_outils/envoi_shopify.py` (PC) : JPEG qualité 86, nommés `tabouret-de-bar-velours-bleu-canard-reglable-lot-de-2-<NN-nom>.jpg`.
- Sauvegarde des 9 médias du v1 avant l'envoi : `_travail/sauvegarde-medias-avant.json`.
- Ordre : nouvelles images ajoutées, attente des 12 READY, puis retrait des 9 anciennes du produit (`fileUpdate`, `referencesToRemove`).
- Vérifié par l'Admin API (12 médias, ordre et textes alternatifs de la fiche) et sur la boutique (`/products/tabouret-de-bar-velours-bleu-canard-reglable-lot-de-2.json` : 12 images).
- Textes alternatifs : clé `alts` de `fiches-produits/tabouret-velours-bleu-canard-reglable.json`, qui pointe désormais vers ce dossier (`carrousel`).

Les copies de ce produit (registre `fiches-produits/_copies.md`) gardent le v1 pour l'instant.

Planche : `planche-contact.jpg`.
