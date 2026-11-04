# Campagne 27 : niche Meta par la grille impulsion

> Ouverte le 2026-11-04 sur la demande de Raji : « va sur trendtrack via playwright et cherche niche meta selon la formation ».
> Canal : **Meta / interruption**, grille `04_CERVEAU_NICHE_ET_SOURCING/Validation_Niche_Meta_TikTok/Criteres_Effet_Wow_et_Impulsion` (5 vetos, 9 criteres, 63 points) croisee avec les 4 criteres et les 3 patterns de courbe de `Validation_Niche_Meta_TikTok/Lecture_Signaux_Concurrents`.
> Classeur : `Recherche.xlsx` (format ECOM BOSS intact, colonnes R a AA ajoutees, 12 lignes, 0 case vide). Donnees brutes : `_donnees/`.

## Verdict en une ligne

**La grille formation ne laisse passer qu'une seule niche a quatre criteres sur quatre : l'oreiller cervical a memoire de forme.** C'est aussi la niche que la campagne 6 avait deja renvoyee vers Meta sans jamais l'instruire. Le portefeuille compact homme a le meilleur score de grille (56/63) et le meilleur coefficient (x12,1) mais il lui manque le critere le plus dur a fabriquer : un deuxieme concurrent qui pousse.

## 1. Les filtres de la formation, appliques tels quels

Lecon La Meute « Recherche de Niche Ads 4 » (`wiki/sources/2026-08-26-la-meute-app-recherche-de-niche-ads-04-trendtrack-adlibrary`) : trafic mensuel **30 000 a 300 000** visites, puis resserrage tant que le vivier reste exploitable. Ajout canal Meta : France en pays visiteur principal, **30 creas Meta actives minimum sur 7 jours**, croissance de creas positive sur 30 jours.

```
tab=all-shops & minTraffic=30000 & maxTraffic=300000 & market=FR=main & minAds=30 & adsTimePeriod=last7d
```

**587 boutiques** rendues par l'interface, **585** rapatriees par la route interne `POST /api/shops/trending` (0 credit API). Chaque ligne porte deja la serie hebdomadaire de creas sur 6 mois et la serie d'impressions : c'est exactement la donnee que demandent les trois patterns de courbe, sans un seul clic de plus.

## 2. Le crible, et ce qu'il tue

| Filtre applique | Reste |
|---|---|
| 585 boutiques FR, 30 a 300 K visites, 30 creas Meta minimum | 585 |
| courbe de creas croissante sur 90 j | 508 |
| courbe de creas non decroissante sur 30 j | 273 |
| moyenne 7 j au moins egale a 90 % de la moyenne 30 j | 257 |
| panier du best-seller au moins 40 EUR (plancher pour une marge x4,5) | 128 |
| pas de plateau haut installe (plus de 600 creas plates sans croissance) | 128 |
| categorie hors cosmetique, sante, alimentaire, mode femme, bijou | **39** |
| hors marques installees (K-Way, Jott, Figaret, Venum, BAPE, Le Coq Sportif) et hors kill-list meuble | **11 instruites** |

La seule marche qui ne coupe rien est celle du plateau haut : a ce stade du crible, aucune boutique de plus de 600 creas n'etait deja plate. Et le filtre de categorie est celui qui tue le plus (128 vers 39), ce qui confirme l'ordre de grandeur releve sur le vivier anglo en campagne 9 : environ 60 % d'un vivier Meta meurt au gate.

Les survivantes sont dans `_donnees/survivants.json` (ce fichier en contient 40 : il a ete ecrit avant que `shampoo` soit ajoute a la liste des categories interdites, ce qui retire enluzia et ramene le compte a 39). Les 11 instruites sont les 12 lignes du classeur (Chillow fournit deux lignes : son coussin de grossesse et son oreiller cervical).

**Piege de lecture consigne** : les croissances a 90 jours affichees a +12050 % (jott), +5233 % (lepantalon) ou +3517 % (k-way) sont des artefacts de base quasi nulle, l'indexation des creas ayant commence recemment sur ces boutiques. Trier sur la croissance a 90 jours remonte donc des marques, pas des scalers. La serie hebdomadaire complete, elle, ne ment pas : c'est sur elle que les patterns ont ete classes.

## 3. Les trois acteurs qui prouvent la demande, par tete de niche

120 annonces France lues par tete, triees par anciennete (`_donnees/concur3.json`) :

| Tete | Annonceurs distincts | Qui tient, et depuis quand | Lecture formation |
|---|---|---|---|
| `oreiller cervical` | 6 | Somnilys **66 creas actives / 456 j**, Soya Paris **34 actives / 469 j**, Cellsius coupe | critere 2 rempli : plusieurs budgets, installes, plus un entrant qui explose |
| `portefeuille` | 34 | aucun specialiste : Jessemade (cadeau personnalise, 516 j), Portefeuillephoto (0 active) | critere 2 **non** rempli : Corval pousse seul |
| `chaussettes bambou` | 7 | Alessio **56 actives / 305 j** ; sorever, heality, sameo **tous a 0 active** | marche a un seul acteur, les challengers ont arrete |

## 4. Les courbes, classees

| Boutique | Pattern | Serie de creas sur 6 mois | Moyennes 7 j / 30 j |
|---|---|---|---|
| titanoxfrance.com | EXPLOSION x22,9 | 51 → 1375 | 1128 / 947 |
| portefeuille-corval.com | EXPLOSION x6,0 | 18 → 187 | 160 / 97 |
| mychillow.fr | EXPLOSION x2,9 | 291 → 1006 | 990 / 630 |
| dunelace.com | EXPLOSION x2,2 | 210 → 490 | 556 / 443 |
| alessio-underwear.com | montee moderee x1,5 | 274 → 418 | 437 / 417 |
| opsclean.com | retournement | 192 → 263 mais 7 j sous 30 j | 248 / 266 |

## 5. Le sourcing, et le piege qui a failli passer

Releve AliExpress au navigateur, tri par ventes (`_donnees/ali.json`, `_donnees/ali2.json`). **Deux lectures fausses evitees** :

1. **Le prix minimum d'une carte n'est pas le prix du produit** : AliExpress affiche un prix « bienvenue » premiere commande a cote du prix courant. Le portefeuille Baellerry ressort a 0,46 EUR en prix affiche le plus bas et a **3,79 EUR** en prix courant (le prix repete deux fois dans la carte). Le coefficient se calcule sur le prix courant.
2. **Le moins cher dont le titre correspond, pas le moins cher** : la poele a 12,99 EUR est un « revetement ceramique titane », pas du titane pur non revetu. Le vrai comparable est a **21,79 EUR**, ce qui tue la ligne.

| Tete | Achat (prix courant) | Vente du scaler | Coefficient | Plancher x4,5 |
|---|---|---|---|---|
| Portefeuille compact RFID | 3,79 EUR | 45,90 EUR | **x12,1** | passe |
| Chaussettes bambou 5 paires | 3,19 EUR | 39,90 EUR | **x12,5** | passe |
| Oreiller cervical mousse memoire | 11,99 EUR | 99,00 EUR | **x8,3** | passe |
| Poele titane pur 28 cm | 21,79 EUR | 59,99 EUR | **x2,75** | **echoue, V5** |

## 6. Fiche de score de la reco n1

```yaml
produit:        oreiller cervical a memoire de forme
date:           2026-11-04
vetos:          V1 ok | V2 ok | V3 ok (aucune allegation medicale) | V4 a confirmer | V5 ok
C1_demo3s:      2   # la mousse qui reprend sa forme se montre en un plan, mais la comprehension demande 5 s
C2_probleme:    2   # le avant se montre sur l'objet : oreiller plat affaisse contre oreiller profile
C3_image_halal: 2   # objet, mains, coupe de mousse ; aucun visage, aucune femme
C4_surprise:    2   # test de pression sur la mousse, on regarde jusqu'au bout
C5_hors_rayon:  1   # l'oreiller ergonomique existe en grande surface moins cher
C6_marge_cac:   3   # x8,3 mesure, plusieurs scenarios de CAC tiennent
C7_logistique:  2   # volumineux mais leger, expedie compresse
C8_saison:      3   # aucun creux dans la courbe de creas des trois acteurs
C9_conformite:  2   # categorie normale tant qu'on ne promet aucun soin
score:          44/63 (70 %)
plan_tournage:  plan_1_hook  : macro sur la mousse qui se creuse sous une main puis reprend sa forme
                plan_2_preuve: coupe de l'oreiller en deux, densite visible, nuque en silhouette de dos
                plan_3_offre : texte anime, garantie d'essai reelle et housse lavable incluse
verdict:        GO conditionnel
raison:         seule niche du crible a remplir les 4 criteres formation ; C5 faible a compenser par l'offre, pas par le prix
```

## 7. Ce que la campagne n'a pas releve, et pourquoi

- **Google Trends** : soft-ban IP toujours en vigueur (voir `trends-429-persistant-et-controle` en memoire). Les series de creas et d'impressions sur 6 mois servent de proxy de saisonnalite et sont nommees comme telles.
- **Volume de recherche** : hors grille sur le canal Meta (le trafic froid ne se mesure pas avant le test). Les volumes Google des deux niches rerootees restent ceux des campagnes 6 et 7.
- **Delai fournisseur reel** (V4) : non mesure, il se lit a la commande test. Aucun GO de lancement ne se prend avant.
- **Contribution unitaire et ROAS de point mort** : non calcules faute de prix de vente arrete. C'est le premier geste si Raji valide la n1.
- **Les creas en image** : les visuels des concurrents n'ont pas ete telecharges. Le texte des annonces suffisait a trancher le gate images, et on ne copie jamais une crea.

## 8. Pour la prochaine campagne Meta

- La route `POST /api/shops/trending` rend la serie de creas et d'impressions sur 6 mois **dans la liste**, sans ouvrir une seule fiche. Un crible de courbes se fait donc en un appel.
- Le contrat de `POST /api/ads/filters` est strict : `search` est un **tableau**, `sort` vaut `longest-running | newest | relevance | most-duplicates | impressions`, `adCountries` prend la forme `FR=include`, `keywordMode` vaut `all` ou `any`. Un mauvais champ rend 400 avec la liste des valeurs admises, ce qui documente l'API gratuitement.
- L'identifiant de page Facebook d'une boutique est dans `GET /api/websites/infos/<website_id>`, champ `linkedFacebookPageId`. C'est lui qui ouvre les creas de la boutique.
