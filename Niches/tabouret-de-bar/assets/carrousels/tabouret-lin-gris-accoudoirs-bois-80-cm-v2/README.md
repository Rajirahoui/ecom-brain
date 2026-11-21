---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar en tissu aspect lin gris à accoudoirs, pieds en hêtre, assise fixe à 80 cm — lot de 2"
fournisseur: "Temu 603746419486250"
created: 2026-11-21
statut: sur la fiche en brouillon (2026-11-21), fait sur le PC
---

# Carrousel v2 — Tabouret de bar en tissu gris à accoudoirs, 80 cm

Brouillon B3 de `../_production-v2.md` (§ Brouillons). Fait le 21-11 sur le PC Windows. Raji : « fais les carrousels des produits en brouillon ».

Un agent a commencé ce modèle : il a choisi les références, écrit `_travail/ecrire_prompts.py` et préparé `_travail/carte_avis.py`. Il a été arrêté avant toute génération, à la demande de Raji (« laisser les agents faire ne fera que buger le processus »). La session principale a relu son travail et l'a gardé, puis a fait la génération, le contrôle, les retouches et la mise en ligne.

**Décor :** D27 « Table haute de salle à manger », pour les images 1 et 12. Pour se distinguer des images 1 qui ont déjà pris ce décor :
- appareil de biais ;
- table en chêne fumé à 106 cm ;
- affiche abstraite bleu nuit et gris ;
- suspension en papier plissé en dôme ;
- ficus lyrata dans un panier en jonc ;
- cruche d'eucalyptus et bougeoir en laiton.

**Références** (de `refs/temu-603746419486250/`) :

| Fichier | Rôle |
|---|---|
| `refs/1-produit-fournisseur.jpg` | galerie, deux tabourets de trois-quarts sur fond blanc : forme de la coque, accoudoirs, pieds en hêtre à embouts noirs, repose-pieds carré noir |
| `refs/2-client-trois-quarts.jpeg` | photo client, avis n° 1 : vraie couleur gris moyen, coussin épais |
| `refs/3-client-profil.jpeg` | photo client, avis n° 2 : profil de la coque et des accoudoirs |
| `refs/4-client-dos.jpeg` | photo client, avis n° 2 : vraie vue de trois-quarts arrière, d'où les images 9 et 10 |
| `refs/5-cotes-fournisseur.jpg` | cotes du fournisseur : 100, 80, 27 cm, coussin 39 × 37 cm, encombrement 55 × 48 cm |
| `refs/6-client-matiere.jpeg` | photo client, gros plan du coussin et de l'accoudoir : pour l'image 4 |

**Cas particuliers :**
- **Hauteur fixe à 80 cm** : guide à un panneau, « Table haute, plan de 104 à 109 cm ». C'est le plan conseillé de la fiche, et la table est dessinée à 106 cm.
- **Lot de 2** : l'image 1 montre deux tabourets.
- **Vraie vue de dos** (photo client) : les images 9 et 10 sont des vues de dos.

**Moteur :** Codex en ligne de commande, compte 1, par `../_outils/codex_carrousel.py`, deux générations en parallèle. Les 11 images sont passées au premier essai, en 84 à 321 s chacune. Journal : `_travail/generation-pc.log`. Le compte 1 a atteint sa limite de la semaine juste après la dernière image.

**Retouches :**
- **Prise de l'image 1, allemande** (point entre les trous, griffes en haut et en bas) : la plaque est remplacée par la prise française du n° 64 (`../_outils/prise_greffe.py`, boîte 42,684,86,726, `--teinte`). Avant : `_travail/01-table-haute-deux-tabourets-avant-prise.png`.
- **Prise du fond de l'image 12**, même défaut : même greffe (boîte 21,725,54,758). Avant : `_travail/12-fond-avis-avant-prise.png`.
- **Marges blanches** des images 6, 8, 9 et 11 (92 à 96 % de la hauteur) : ramenées à 80 % par `_travail/marges.py`. Originaux : `_travail/*-brut.png`.

| # | Fichier | Contrôle (21/11, PC) |
|---|---|---|
| 1 | `01-table-haute-deux-tabourets.png` | Deux tabourets entiers de trois-quarts devant la table haute en chêne fumé, sur un tapis en jute. Affiche bleu nuit, suspension plissée, ficus, cruche d'eucalyptus, bougeoir. Prise française (greffée). Ni dehors, ni personne, ni nourriture. Coque à accoudoirs grise, pieds en hêtre à embouts noirs, repose-pieds carré noir. |
| 2 | `02-fond-blanc-deux-angles.png` | Fond blanc : trois-quarts à gauche, presque de face à droite, 76 % de la hauteur. |
| 3 | `03-cotes.png` | `_travail/cotes.py` : 39 cm sur le coussin, puis 27 cm, 80 cm et 100 cm à droite. Pas de 37 cm ni de 55 × 48 cm : profondeurs illisibles de trois-quarts. |
| 4 | `04-macro-tissu.png` | Tissu gris chiné, trame visible, couture du coussin. |
| 5 | `05-guide-hauteurs.png` | `_travail/guide_hauteurs.py`, un panneau « Table haute, plan de 104 à 109 cm ». Silhouette tirée de `_travail/06-profil-brut.png` (SOL 1196, SEAT 395). |
| 6 | `06-profil.png` | Profil strict, dossier à gauche, deux pieds et la barre du repose-pieds. Marges remises. |
| 7 | `07-gros-plan-dossier-assise.png` | Coque et coussin de près, coupés à droite. |
| 8 | `08-face.png` | Face stricte, symétrique. Marges remises. |
| 9 | `09-dos.png` | Dos strict : coque arrondie, deux coutures verticales comme la photo client. Marges remises. |
| 10 | `10-gros-plan-dos.png` | Dos de près, de trois-quarts, coupé à gauche, embouts noirs. |
| 11 | `11-trois-quarts-avant.png` | Trois-quarts avant. Marges remises. |
| 12 | `12-avis-client.png` | Fond `_travail/12-fond-avis.png` : même pièce, les deux tabourets aux bords, centre vide. Carte posée par `_travail/carte_avis.py`. |

**Avis retenu :** n° 5 de `refs/temu-603746419486250/avis.md`, 5 étoiles, coloris gris foncé (le seul de la fiche) : « très bonne qualité identique à la photo ». Il est cité en entier, mots inchangés. Les avis écartés sont listés en tête de `_travail/carte_avis.py`.

## Sur la fiche Shopify (2026-11-21)

- Les 12 images remplacent les 9 du v1 sur `tabouret-de-bar-tissu-gris-accoudoirs-bois-80-cm-lot-de-2` (`gid://shopify/Product/16374019686725`). Le produit est **en brouillon et y reste**.
- Envoi par `../_outils/envoi_shopify.py` : sauvegarde des 9 médias du v1 dans `_travail/sauvegarde-medias-avant.json`, 12 JPEG qualité 86, attente des 12 READY, retrait des anciens.
- Vérifié par l'API Admin : 12 médias, ordre et textes alternatifs identiques à la fiche.
- Pas de vérification publique : un produit en brouillon renvoie 404.
- Les textes alternatifs sont dans `alts` de `fiches-produits/tabouret-lin-gris-accoudoirs-bois-80-cm.json`, qui pointe vers ce dossier (`carrousel`).
