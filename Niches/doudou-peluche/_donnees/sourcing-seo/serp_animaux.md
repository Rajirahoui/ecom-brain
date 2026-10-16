# SERP « doudou + animal » : fiche ou collection (relevé du 2026-10-15)

Source : Ubersuggest MCP (`match_keywords` + `serp_analysis`), langue fr, locId 2250, mots-clés sans accents. Détail des URL classées : `serp_animaux.json` (même dossier).

Règles appliquées :
- top 5 = les 5 premières URL organiques **distinctes** (Ubersuggest renvoie souvent la même URL deux fois, doublons retirés) ;
- colonne C/P/A/M = nombre de COLLECTION / PRODUIT / ARTICLE / MARKETPLACE dans ce top 5 (le reste = AUTRE : YouTube, Pinterest, TikTok, banque d'images) ;
- MARKETPLACE = page de liste d'une place de marché ou d'un comparateur (amazon `/s?k=`, cdiscount `/r-` `/l-`, ebay `/b/`, rakuten, aliexpress, idealo, cherchons). Une fiche amazon `/dp/`, fnac, etsy = PRODUIT ;
- verdict = FICHE si PRODUIT > COLLECTION + MARKETPLACE dans le top 5, COLLECTION sinon ; égalité = type du 1er résultat organique ;
- DA mini top 5 = l'autorité la plus basse présente dans le top 5 (jouabilité : 30 ou moins = un petit site y est).

| Requête retenue | Volume | sd | C/P/A/M (top 5) | Shopping | DA mini top 5 | Verdict | Cache |
|---|---|---|---|---|---|---|---|
| doudou loutre | 3600 | 23 | 0/3/0/2 | oui | 82 (cultura.com) | FICHE | 2026-10-04 |
| doudou renard | 2900 | 16 | 4/1/0/0 | oui | 11 (maisonsyann.fr) | COLLECTION | 2026-10-04 |
| doudou ours | 2900 | 21 | 1/1/0/3 | non | 59 (shop-orchestra.com) | COLLECTION | 2026-10-04 |
| doudou chat | 2400 | 14 | 2/3/0/0 | oui | 11 (maisonsyann.fr) | FICHE (serré) | 2026-10-05 |
| vache doudou | 2400 | 15 | 2/2/0/1 | oui | 11 (maisonsyann.fr) | COLLECTION (serré) | 2026-10-15 |
| doudou chien | 2400 | 23 | 0/3/0/2 | oui | 59 (shop-orchestra.com) | FICHE | 2026-10-05 |
| doudou rose lapin (SERP lue sur « doudou lapin rose ») | 2400 | 17 | 2/2/0/1 | oui | 29 (mailou-tradition.com) | COLLECTION (serré) | 2026-10-05 |
| elephant doudou | 1900 | 16 | 3/1/0/1 | non | 21 (peluche-suteki.com) | COLLECTION | 2026-09-27 |
| souris doudou | 1900 | 15 | 3/1/0/1 | oui | 28 (moulinroty-maboutique.com) | COLLECTION | 2026-10-15 |
| mouton doudou | 1900 | 15 | 2/2/0/1 | oui | 17 (sosdoudoubebe.com) | COLLECTION (serré) | 2026-10-15 |
| doudou girafe | 1900 | 17 | 3/1/0/1 | oui | 17 (babynat.fr) | COLLECTION | 2026-10-05 |
| koala doudou | 1600 | 15 | 1/3/0/1 | oui | 9 (millepeluches.fr) | FICHE | 2026-10-15 |
| doudou singe | 1600 | 14 | 1/4/0/0 | oui | 8 (sublimtout.com) | FICHE | 2026-10-15 |
| doudou oie | 1600 | 15 | 0/5/0/0 | oui | 11 (maisonsyann.fr) | FICHE | 2026-09-11 |
| doudou lion | 1600 | 17 | 3/1/0/1 | oui | 34 (doudoumalin.com) | COLLECTION | 2026-10-05 |
| doudou dinosaure | 1600 | 14 | 4/1/0/0 | non | 19 (manufacturedesbebesfrancais.fr) | COLLECTION | 2026-09-11 |
| doudou panda | 1300 | 14 | 3/2/0/0 | oui | 17 (babynat.fr) | COLLECTION | 2026-09-12 |
| tortue doudou | 1300 | 13 | 3/1/0/1 | oui | 19 (univers-tortue.com) | COLLECTION | 2026-10-15 |
| doudou plat lapin (SERP lue sur « doudou lapin plat ») | 720 | 20 | 2/2/0/0 | oui | 29 (mailou-tradition.com) | FICHE (égalité, 1er = fiche) | 2026-09-10 |
| doudou nuage | 140 | 16 | n.d. | n.d. | n.d. | non tranché | n.d. |

## Formes retenues (variante inverse)

- mouton doudou 1900 contre doudou mouton 1600 : forme inverse retenue.
- doudou rose lapin 2400 contre doudou lapin rose 1900 : volume pris sur « doudou rose lapin », mais sa SERP plante côté MCP ; SERP lue sur « doudou lapin rose » (même intention).
- doudou girafe 1900 (sd 17) contre girafe doudou 1900 (sd 49, intention non calculée) : égalité de volume, forme « doudou girafe » gardée.
- doudou ours 2900 (sd 21) contre ours doudou 2900 (sd 48, intention non calculée) : idem.
- souris doudou 1900 contre doudou souris 1600 ; tortue doudou 1300 contre doudou tortue 1000 ; doudou chat 2400 contre chat doudou 880 ; doudou loutre 3600 contre loutre doudou 480 ; doudou chien 2400 contre chien doudou 320 ; doudou singe 1600 contre singe doudou 390.
- elephant doudou : Ubersuggest liste la forme accentuée « éléphant doudou » à 1900 ; « doudou elephant » n'apparaît pas.
- doudou plat lapin 720 (forme demandée) ; SERP lue sur « doudou lapin plat », la forme demandée plante côté MCP.
- doudou nuage 140 : `serp_analysis` en erreur de schéma trois fois (« doudou nuage », « nuage doudou »), puis 504. Volume trop faible pour justifier une page dédiée de toute façon.

## Recoupement doudou contre peluche (top 10 organique, URL distinctes)

| Paire | URL communes | Domaines communs | Verdict |
|---|---|---|---|
| doudou loutre / peluche loutre | 1 (cdiscount `/r-peluche+loutre+qui+respire`) | amazon, cdiscount, cultura, darty | pages séparées |
| doudou renard / peluche renard | 2 (doudouetcompagnie `/catalogue/renard`, histoiredours `recherche?search=renard`) | doudouetcompagnie, histoiredours, kaloo, youtube | pages séparées |

Les mêmes enseignes rankent sur les deux requêtes, mais avec des pages différentes : Google sert une page « doudou » et une page « peluche » distinctes. Kaloo le fait explicitement (`/95-doudou-renard` contre `/84-peluche-renard`).

## Lecture

- **COLLECTION (12)** : renard, ours, vache, lapin rose, éléphant, souris, mouton, girafe, lion, dinosaure, panda, tortue. Le top est tenu par des pages animal des marques (doudouetcompagnie `/catalogue/<animal>`, doudoumalin `d_<n>_<animal>`, kaloo, vertbaudet `/lnd/`, orchestra `/lp/`).
- **FICHE (7)** : loutre, chat, chien, koala, singe, oie, plat lapin. Le top montre des fiches d'un modèle précis (doudou loutre « qui respire », Nattou Charlie, Little Dutch oie…).
- Bloc Shopping présent sur 16 SERP sur 19 lues : Merchant Center compte autant que l'organique sur ces requêtes.
- Marges serrées (3 contre 2 ou égalité) : chat, vache, mouton, lapin rose, plat lapin. Une collection animal qui ne contient qu'un produit ressemble de toute façon à une fiche : le choix y est réversible.
