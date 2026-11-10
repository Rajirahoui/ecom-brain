# Brief Codex — Estrora : l'icône « E » (favicon)

> Marque Estrora, niche luminaires, marché France. Boutique `sduiz1-1g.myshopify.com`, domaine `estrora.com`.

Tu travailles dans le vault `/Users/redle/Desktop/Ecom Brain`.

## CE QUI MANQUE, ET POURQUOI

Quand on tape « estrora » sur Google, le résultat n'a **aucun logo** : le thème n'a pas de favicon (`settings.favicon` est vide), Google affiche donc le globe gris générique.

Le mot-symbole `ESTRORA` existe déjà (`Niches/luminaires/assets/marque/README.md`), mais il est trop large pour une icône carrée de 16 à 48 px : illisible. Il faut une **icône carrée avec la seule lettre `E`**, dans l'ADN du site.

Google affiche le favicon **dans un petit rond**, sur fond blanc (mode clair) ou gris foncé (mode sombre). L'icône doit donc rester lisible une fois rognée en cercle et sur les deux fonds.

## L'ADN DU SITE (à respecter à la lettre)

Lu dans `Niches/luminaires/theme/assets/estrora.css` :

| token | valeur | rôle sur le site |
|---|---|---|
| `--e-serif` | **Marcellus** Regular | titres, logo |
| `--e-texte` | `#241F19` | brun presque noir, texte et bandeaux sombres |
| `--e-laiton` | `#8A6220` | laiton, accents et liens |
| crème clair | `#FAF6EF` | fonds clairs, texte sur sombre |
| `--e-fond` | `#E9E3D8` | crème du fond de page |

Police : `Niches/luminaires/assets/marque/Marcellus-Regular.ttf` (déjà archivée, SHA-256 dans le README du dossier).

## LA MÉTHODE — un rendu depuis la police, pas un dessin

**N'utilise aucun modèle d'image.** Même règle que pour le mot-symbole : un générateur redessine la lettre, et à 32 px le résultat devient flou. Écris un script Python (Pillow) versionné dans ce dossier, `render_estrora_favicon.py`, qui :

- charge `Marcellus-Regular.ttf` ;
- rend la lettre `E` capitale, Regular, sans faux gras, sans ombre, sans contour, sans dégradé ;
- centre la lettre **optiquement** sur sa boîte alpha réellement rendue (pas sur la boîte de la police) ;
- fait occuper à la lettre environ **58 % de la hauteur** du carré, pour qu'elle reste entière une fois le carré rogné en cercle ;
- rend à 4× puis réduit en Lanczos, comme `render_estrora_logo.py`.

## LES TROIS VARIANTES À PRODUIRE

Fond plein sur tout le carré (aucune transparence : sur Google le rond doit être rempli).

| variante | fond | lettre |
|---|---|---|
| `A-brun` | `#241F19` | `#FAF6EF` |
| `B-creme` | `#E9E3D8` | `#241F19` |
| `C-laiton` | `#8A6220` | `#FAF6EF` |

Pour chaque variante, dans `Niches/luminaires/assets/marque/favicon/` :

- `estrora-favicon-<variante>-512.png` — 512 × 512, le fichier à téléverser dans Shopify ;
- `estrora-favicon-<variante>-48.png` et `-32.png` et `-16.png` — pour juger la lisibilité réelle.

Puis une **planche de contrôle** `planche-favicons.png` : les trois variantes côte à côte, chacune montrée (1) en carré 512, (2) rognée en **cercle** à 48 px et 32 px sur fond **blanc** `#FFFFFF`, (3) rognée en cercle à 48 px et 32 px sur fond **gris foncé** `#202124`. Les petites tailles sont agrandies au plus proche voisin (×4) pour qu'on les voie, avec une étiquette `A`, `B`, `C` sous chaque colonne.

## CONTRAINTES NON NÉGOCIABLES

- Une seule lettre : `E`, capitale. Pas de point, pas de trait, pas d'ampoule, pas de cadre, pas de rayon de lumière.
- Couleurs exactes du tableau, rien d'autre.
- Net à 100 % : aucun flou, aucun crénelage visible.
- Aucune écriture dans Shopify. Tu produis des fichiers, c'est tout.

## QC

- [ ] 3 × 4 PNG aux bonnes tailles (`sips -g pixelWidth -g pixelHeight`) ;
- [ ] fonds opaques (PNG RGB, pas d'alpha) ;
- [ ] la lettre est entière dans le cercle inscrit du carré, sur les trois variantes ;
- [ ] `planche-favicons.png` existe et montre les 3 variantes sur fond blanc et gris foncé ;
- [ ] un `README.md` dans `favicon/` : statut, méthode, couleurs, commande de reproduction, empreintes SHA-256.

Quand tout est fait, réponds par une seule ligne : `FAVICON PRÊT — planche : Niches/luminaires/assets/marque/favicon/planche-favicons.png`.
