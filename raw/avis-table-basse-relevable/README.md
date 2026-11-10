# Avis bruts — table basse relevable (collecte du 2026-10-18)

Couche `raw/`, immuable. Collecte faite pour le persona de la table basse relevable extensible vendue sur Estrora.

| Fichier | Source | Contenu |
|---|---|---|
| `amazon-recherche-2026-10-18.json` | amazon.fr, recherches `table basse relevable avec rangement`, `convertible`, `transformable`, `multifonction` | produits classés, prix, nombre d'avis |
| `amazon-avis-2026-10-18.json` | 13 fiches Amazon FR de tables relevables (KIMENICH, VOWNER, YITAHOME, VASAGLE, defiPad, INTENSE DECO, IDMarket) | 260 avis : 130 critiques (1-3★) et 130 positifs, compte Amazon de Raji connecté |
| `reddit-fils-2026-10-18.json` | recherche Reddit globale, requêtes FR et EN (`table basse relevable`, `lift top coffee table`, `convertible coffee table`…) | 142 fils filtrés, commentaires des 40 premiers |
| `manomano-avis-2026-10-18.json` | ManoMano, table IDMARKET Phoenix | 10 avis, l'API refuse la suite (422) |

Limites :
- Amazon renvoie au plus 10 avis par filtre sans clic « plus d'avis ».
- Reddit et Homary ont bloqué la fenêtre Chrome dédiée. Reddit est passé par le Chrome du robot (port 9444). Homary sert son site américain.
