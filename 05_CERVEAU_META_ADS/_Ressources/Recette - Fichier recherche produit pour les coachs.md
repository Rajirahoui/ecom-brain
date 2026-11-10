# Recette — Fichier de recherche produit à envoyer aux coachs

> Établie le 2026-07-26. Le fichier attendu par les coachs Qamar n'est pas un tableau libre : c'est **une copie d'un template officiel**.

## Le template officiel

**« Recherche produit - QAMAR ECOM V2 »** : https://docs.google.com/spreadsheets/d/1lBQrWVAhfw2tp1dIb17t3FOt2Bf8qFWpAzAF5Zp_MNw

La ligne 1 indique la marche à suivre : **Fichier > Créer une copie** (ou ouvrir directement l'URL du template suffixée par `/copy`).

## Structure exacte (onglet « Recherche produit »)

| Ligne | Contenu |
|---|---|
| 1 | « Pour modifier : Fichier > Créer une copie » |
| 2 | En-têtes : *(colonne A vide)* · Nom du produit · Url du site · Bibli publicitaire · Active Ads · Inactive Ads · Ads active + 1 mois · Date creation du prod' · Trafic / mois · Note |
| 3 | **MON TOP 3 PRODUITS** (bandeau vert) |
| 4-6 | `#1`, `#2`, `#3` — les trois produits défendus |
| 7 | **Méthode de recherche 1** (bandeau noir) |
| 8 | **Méthode de recherche 2** |
| 9 | **Méthode de recherche 3** |

Colonnes B à J pour chaque produit. Les autres onglets du template : **Liste de testeurs** et **Analyse**.

## Conventions de remplissage (observées sur le fichier validé par les coachs)

- **Bibli publicitaire** : un lien cliquable intitulé « Voir les ads » → `=HYPERLINK("https://www.facebook.com/ads/library/?active_status=active&ad_type=all&country=ALL&search_type=keyword_unordered&q=DOMAINE";"Voir les ads")`
- **Ads active + 1 mois** : format `OUI (nombre d'ads, la + ancienne du JJ mois)`. Se mesure avec le paramètre `&start_date[min]&start_date[max]=AAAA-MM-JJ` sur l'URL de la bibliothèque.
- **Trafic / mois** : le chiffre SimilarWeb brut (les coachs l'exigent). Récupérable via l'extension du profil : onglet `chrome-extension://hoklmmgfnpapgjgcpechhaamimifchmp/panel/panel.html` puis `chrome.runtime.sendMessage({action:'fetchData', domain:'X'}, cb)` → `Engagments.Visits` et `EstimatedMonthlyVisits` (la courbe sert à appliquer la règle du décollage).
- **Note** : bloc dense séparé par des « | » — ratio, règle du décollage avec la courbe, état du marché FR vérifié, funnel, prix et marge, réserves honnêtes. Les coachs répondent dans une colonne « commentaire coach » qu'ils ajoutent eux-mêmes.
- Une ligne par produit sous la méthode qui l'a trouvé.

## Pièges rencontrés

- **Insérer des lignes efface les libellés de section** (« Méthode de recherche 2 / 3 ») : les réécrire après insertion.
- Le collage d'un TSV multi-lignes fonctionne bien, mais **« OUI » en début de cellule peut se transformer en « JI »** (autocomplétion) → vérifier et recoller ces cellules une par une.
- Vérifier le contenu réel des cellules avec `gviz/tq?tqx=out:csv&gid=0&range=A1:J25` plutôt qu'à l'écran.

## Fichiers produits le 2026-07-26

- Copie remplie n°1 : https://docs.google.com/spreadsheets/d/1e2Qol7U2gap_7-pvESS3YV7coMeo1kcmCMTXwz8n-UU
- Données sources : `Campagnes/_Recherche-produit/2026-07-25 - Candidats valides Ads Library.md` et les 5 CSV `2026-07-26 - TOP 3 n1..n5.csv`
