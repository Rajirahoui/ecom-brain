---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar à dossier en cannage, assise en chenille noire, structure en métal noir — lot de 2"
fournisseur: "Temu 609503017822342"
created: 2026-11-21
statut: sur la fiche en brouillon (2026-11-21), fait sur le PC
---

# Carrousel v2 — Tabouret de bar cannage et chenille noire

Brouillon B1 de `../_production-v2.md` (§ Brouillons), fait le 21-11 sur le PC dans la session principale. Un agent avait choisi les références avant d'être arrêté. Prompts : `_travail/ecrire_prompts.py`.

**Décor :** D22 « Enduit beige et rotin », images 1 et 12. Pour se distinguer des autres images 1 dans ce décor : appareil à 25° à gauche, cruche noire d'olivier, petit bol en travertin, lumière de droite.

**Références** (`refs/temu-609503017822342/`, photos du fournisseur ; la fiche n'a aucun avis) :

| Fichier | Rôle |
|---|---|
| `refs/1-produit-fournisseur.jpg` | le tabouret seul de trois-quarts sur fond blanc |
| `refs/2-fournisseur-trois-quarts.jpg` | le même tabouret dans une pièce |
| `refs/3-fournisseur-gros-plan.jpg` | le dossier en cannage et le coussin de près |
| `refs/4-fournisseur-dos.jpg` | deux tabourets vus de dos : vraie vue arrière, d'où les images 9 et 10 |
| `refs/6-fournisseur-matiere.jpg` | le cannage de près, pour l'image 4 |

**Cas particuliers :**
- **Hauteur d'assise inconnue chez le fournisseur.** La fiche l'estime à environ 60 cm d'après les photos. Le guide dit donc « environ 60 cm » et l'îlot de 85 à 90 cm (plan conseillé de la fiche).
- **Cotes :** seule la hauteur totale du titre Temu est tracée (96,5 cm). On ne sait pas laquelle des deux autres cotes, 46,2 ou 59,8 cm, est la largeur.
- **Aucun avis :** l'image 12 est une 2e photo en situation, sans texte.
- **Lot de 2** : l'image 1 montre deux tabourets.

**Moteur :** Codex, comptes 1 puis 2, par `../_outils/codex_carrousel.py`.
- Images 1 à 3 : compte 1, jusqu'à sa limite de la semaine.
- Les 8 autres : compte 2, à partir de 23h06.
- Images 7 et 10 : passées au 2e et au 3e essai, après des dépassements du délai de 7 min.

**Retouches :**
- Prise de l'image 1 : point entre les trous et marque à droite effacés (`../_outils/prise_nettoyage.py --vertical`). Avant : `_travail/01-ilot-deux-tabourets-avant-prise.png`.
- Prise de l'image 12, allemande : remplacée par la plaque française du n° 64 (`../_outils/prise_greffe.py`, boîte 1089,165,1140,217, `--teinte`). Avant : `_travail/12-situation-avant-prise.png`.
- Marges blanches des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`). Originaux : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées une à une.
- Produit fidèle : dossier rectangulaire en cannage dans un cadre noir, coussin épais en chenille noire, quatre pieds et repose-pieds carré noirs.
- Dos : tube en U derrière le dossier, comme sur la photo du fournisseur.
- Décor habillé, ni dehors, ni personne, ni texte.

## Sur la fiche Shopify (2026-11-21)

- Les 12 images remplacent les 9 du v1 sur `tabouret-de-bar-cannage-chenille-noire-lot-de-2` (`gid://shopify/Product/16374003171653`), **en brouillon**.
- Envoi par `../_outils/envoi_shopify.py`, avec sauvegarde du v1 dans `_travail/sauvegarde-medias-avant.json`.
- Vérifié par l'API Admin : 12 médias, ordre et textes alternatifs identiques à `fiches-produits/tabouret-cannage-chenille-noire.json`.
