# Cartes de collection — packshots fond blanc

Images lues par le métachamp `custom.photo_carte`, que seule la carte produit des pages collection affiche. La fiche produit et le flux Merchant Center gardent leur première photo.

Demande de Raji du 2026-10-04 : en collection, chaque carte est sur fond blanc pur. Un fond beige ou une scène en décor au milieu de packshots blancs fait moins sérieux.

| Produit | Fichier | Source |
|---|---|---|
| Trait | `carte-trait.png` | Barre de 60 cm du visuel « Tailles disponibles » (galerie n° 8). La cote et ses taquets sont effacés, et le fond beige est ramené au blanc par balance des niveaux. |
| Pivot 350 | `carte-pivot-350.png` | Vue rapprochée (galerie n° 7), détourée par Vision, avec une ombre douce. |
| Nébuleuse 32 | `carte-nebuleuse-32.png` | Ancienne couverture beige (galerie n° 0), détourée par Vision. Cordon compris, à la même position. |
| Galet | aucun fichier | Le packshot de la variante « Strié ambre » existe déjà dans sa galerie (n° 12). Le métachamp pointe dessus. |

Pour refaire les images :

1. Compile le détoureur : `swiftc -O detoure.swift -o detoure`. Il utilise Vision (`VNGenerateForegroundInstanceMaskRequest`), intégré à macOS 14 et plus. Il n'y a rien à installer.
2. Télécharge les photos sources de la galerie Shopify sous les noms attendus par `compose.py` (`trait-8.png`, `pivot-7.png`, `nebuleuse-0.png`).
3. Lance `./detoure pivot-7.png pivot-7-cut.png`, puis la même commande pour `nebuleuse-0`.
4. Lance `python3 compose.py`.

Pose sur Shopify : `python3 Niches/luminaires/build-media/poser_cartes_collection.py`.
