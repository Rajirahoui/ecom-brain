# Chasse aux sites de niche Google Shopping : design

Date : 2026-10-27 · Cerveau : 04 NICHE & SOURCING (étapes 0-1 du pipeline) · Modes : OPÉRATIONNEL (la chasse) et ATELIER (l'outil)

## But

Raji dit une phrase, par exemple « cherche-moi des sites de niche ». Claude cherche seul, comme Raji le ferait, des sites de niche français qui vendent sur Google Shopping. Il rend une liste où chaque site porte sa preuve. Raji vérifie ensuite la demande en France et décide s'il relance la niche.

Succès mesuré :
- chaque site rendu passe la règle de validation de Raji, et Raji peut le vérifier en un clic sur le lien de l'annonce ;
- aucun site n'est rendu deux fois d'une passe à l'autre ;
- aucun clic sur une publicité, aucune adresse IP bloquée ;
- Raji n'a rien à réexpliquer d'une session à l'autre.

## Décisions de Raji (2026-10-27)

- **Méthode.** Idées larges : maison, jardin, mode, ou autre si Claude a des idées. Claude tape le mot-clé du produit sur Google, relève les vendeurs des annonces Shopping et vérifie chacun sur le Centre de transparence publicitaire Google (Transparency).
- **Règle de validation.** Sur Transparency : région France, 7 derniers jours, format Shopping. Claude ouvre les annonces une à une. Un site est validé quand **une même annonce** tourne en France depuis au moins 3 à 4 mois, tourne encore cette semaine et affiche au moins 20 000 affichages (impressions) en France. Raji a fixé ce minimum le 27-10 au soir ; on lit la borne basse de la fourchette de Transparency. On ne combine jamais la date d'une annonce avec celle d'une autre : c'est l'erreur qui a fait valider thomaskent.co.uk à tort pendant l'essai.
- **Site de niche.** Un site dont on peut dire ce qu'il vend en un seul mot (miroirs, horloges murales, poufs). Il propose plusieurs modèles de la même chose. C'est un petit vendeur, pas une grande enseigne ni une marque connue. Une boutique de 1 à 3 produits reste dans la liste avec la mention « mono-produit ».
- **Gratuit.** Aucune API payante. Raji a refusé DataForSEO.
- **Pays.** Avant chaque passe, Claude demande le pays à Raji, qui active le VPN. Pour l'instant, c'est la France seulement. Un essai au Royaume-Uni a échoué : hors de l'UE, Transparency ne donne ni date de début par pays ni affichages, donc la règle est invérifiable.
- **Le VPN ne bouge pas pendant une passe.** Quand Google a bloqué l'adresse du VPN, Raji a refusé de changer de serveur : « non je garde le vpn, débrouille toi ». Claude ne lui demande donc jamais de changer de serveur.
- **Appels API seulement.** Raji, le 27-10 au soir : « fais des appels API stp », puis « okok » au plan de construction. L'outil durable ne fait aucune recherche Google et n'ouvre aucun navigateur visible. Il n'appelle que des API gratuites : Transparency, la base publique de Google et Shopify.
- **Livrable.** Une liste avec, pour chaque site : le site, la niche, le vendeur, la date de début des pubs Shopping en France, les affichages en France et le lien de l'annonce. Raji a validé ce format le 27-10 sur 4 sites (« ok c'est bien, tu peux continuer »).
- **Pas d'analyse.** Ni rentabilité, ni recherche de fournisseur, ni volume de recherche en France : c'est le travail de Raji.
- **Aucun clic sur une pub.** Un clic fait payer le concurrent, et des clics automatiques comptent comme de la fraude.

## Choix de Claude (Raji peut les corriger)

- **Deux sources de vendeurs, toutes deux en API.** Source A : la barre de recherche de Transparency, interrogée mot par mot. Elle trouve les boutiques dont le nom contient le produit (beaumiroir.fr, gaia-carillons.fr). Source B : la base publique de Google, où la règle de Raji est déjà appliquée annonce par annonce. Elle trouve aussi les boutiques à nom de marque, à condition de retrouver leur site (voir le pipeline). Google Search n'est plus une source : il demande un navigateur, et il a mis des captchas.
- **Rythme Transparency** : un appel toutes les 5 secondes, sur une seule page gardée ouverte. Au premier refus (HTTP 429), arrêt net.
- **Économie d'appels** : si l'annonce la plus ancienne d'un vendeur (tous pays) a moins de 90 jours, aucune annonce n'est ouverte. Sinon, Claude ouvre au plus les 2 plus anciennes.
- **Registre** : un fichier garde, pour chaque domaine, sa vérification (date, verdict, chiffres), sa date de livraison à Raji et la réponse de Raji. Il garde aussi les mots-clés et les mots déjà cherchés. Un domaine n'est pas revérifié avant 30 jours. Un site déjà rendu n'est jamais rendu une deuxième fois.
- **Ce qui compte comme « rendu »** : un site montré à Raji comme validé, dans une note de passe ou dans la conversation. Les listes des campagnes 1 à 18 ne comptent pas, car elles suivaient l'ancienne règle des 30 jours.
- **Départ du registre** : on importe les données de l'essai du 27-10 (campagne 18 revérifiée, recherches Google, recherches Transparency) en **réappliquant la règle**, sans se fier aux verdicts stockés. Exemple : l'essai marquait le-coussin.fr comme validé alors qu'il n'avait aucun affichage. La passe 1 rend tous les sites validés de l'essai. Les 6 déjà montrés à Raji (officieltimeora, casemira, beaumiroir, italpouf, gaia-carillons, carillonseoliens) y sont marqués « déjà vu ».
- **Petit vendeur ou marque** : les montres et les bijoux ramènent surtout des marques (Yema, Chopard, Fred). La liste de motifs n'y suffit pas : au contrôle niche, Claude juge sur le nom de l'annonceur, le site et le volume d'affichages, puis écrit son verdict en une ligne.
- **Gate HALAL dès la recherche** : Claude écarte les niches illicites et celles qu'on ne peut pas montrer sans femme (alcool, lingerie, contrefaçon, vêtements féminins portés).
- **Boucle d'apprentissage** : Raji répond dans la conversation, librement, sur les sites qu'il veut. Claude écrit chaque réponse dans le registre, face au site. Un « non » ne marque que ce site. Seul un ordre explicite comme « plus de miroirs » retire une niche (le mot qui la résume) des passes suivantes.

## Hors périmètre et anti-buts

Hors périmètre : la rentabilité, le sourcing, la recherche AliExpress, le volume de recherche en France, les marchés hors UE, l'ouverture d'une niche en usine.

La passe est ratée, même si elle tourne, si elle :
- clique une pub ;
- fait bloquer l'adresse IP de Raji ;
- valide un site en combinant plusieurs annonces ;
- rend une enseigne, une place de marché, une marque connue ou un généraliste ;
- noie Raji sous l'analyse au lieu de lui rendre la liste.

## Le pipeline

Les étapes s'enchaînent avec un seul appel Transparency à la fois. Le registre est sauvé après chaque lot, donc une passe arrêtée (frein, coupure) reprend là où elle s'était arrêtée.

1. **Idées.** Pour chaque passe, Claude écrit environ 100 mots d'un seul terme dans les familles demandées (« miroir », « pouf », « hamac »), sans reprendre un mot déjà cherché (registre).
2. **Source A, barre de recherche Transparency.** `SearchService/SearchSuggestions` avec `{"1": mot, "2": 50, "3": 50}`, pour le mot puis son pluriel. Le service renvoie les annonceurs et les domaines dont le nom contient le mot (« miroir » donne lumiroir.fr, decomiroirs.fr, beaumiroir.fr…). On écarte les domaines en extension étrangère (.nl, .de, .hu…).
   **Source B, base publique de Google.** `https://storage.googleapis.com/ads-transparency-center/api-data/creative-stats/data-NNNNNNNNNNNN.json` : 5 000 fichiers JSON d'environ 171 Mo, mis à jour chaque jour, qui couvrent l'Espace économique européen. Une ligne = une annonce : annonceur (`advertiser_id`, `advertiser_disclosed_name`, `advertiser_location`), lien de l'annonce (`creative_page_url`) et, par pays (`region_stats`), `first_shown`, `last_shown` et les affichages par surface (`surface_serving_stats`, dont `SHOPPING`). On lit chaque fichier en flux, sans le stocker, et on garde les annonces qui ont, pour la France, plus de 1 000 affichages Shopping (borne haute), une première diffusion vieille d'au moins 90 jours et une dernière diffusion de moins de 7 jours. Un fichier se lit en 30 à 40 secondes environ, et chacun donne une vingtaine d'annonceurs. Un journal garde les fichiers déjà lus.
   **Retrouver le site d'un annonceur de la source B.** La base ne donne pas le domaine. Claude interroge la barre de recherche Transparency avec le nom de l'annonceur, débarrassé de sa forme juridique (SAS, SARL, LTD, GmbH…). Il vérifie ensuite chaque domaine proposé : une recherche d'annonces filtrée sur ce domaine doit renvoyer des annonces de **cet** annonceur (`c['1']` = `advertiser_id`). Sans domaine vérifié, l'annonceur reste « site introuvable » dans le registre, et on ne le rend pas. Plus tard, une piste possible : lire le nom de boutique affiché dans l'aperçu de l'annonce.
3. **Filtres.** Claude écarte les grandes enseignes, les places de marché et les marques connues (liste de motifs reprise de la campagne 18 et complétée), ainsi que les domaines déjà dans le registre.
4. **Transparency.** Claude applique la règle de Raji avec les appels internes de la page :
   - `SearchService/SearchCreatives` : France (`8:[2250]`), 7 derniers jours, Shopping (`14:[4]`), domaine (`12`). Les annonces sont triées de la plus ancienne à la plus récente (champ `6` = première diffusion, tous pays).
   - `LookupService/GetCreativeById` sur chaque annonce ouverte. Le champ `17` donne une entrée par pays. Pour la France : `7` = début, `5` = dernière diffusion, `2` et `3` = affichages minimum et maximum.
   - Le site est validé si une annonce a un début en France vieux d'au moins 90 jours, une dernière diffusion de moins de 7 jours et des affichages renseignés. `2023-03-01` est la date la plus ancienne que Transparency affiche pour la France : elle se lit « au moins depuis ».
   - Pour la source B, la base a déjà appliqué la règle sur l'annonce. L'appel qui vérifie le domaine (France, 7 derniers jours, Shopping) confirme en plus que l'annonceur tourne encore cette semaine. Le lien rendu à Raji est le `creative_page_url` de l'annonce, suivi de `?region=FR`.
5. **Niche.** Pour chaque site validé : `products.json` si c'est une boutique Shopify (10 secondes entre deux boutiques, la limite de Shopify est globale par IP), sinon le titre de la page d'accueil. Claude juge si le site tient en un mot, puis note les indices de dropshipping en une ligne (société, pays, forme juridique).
6. **Livraison.** Une note datée par passe dans `04_CERVEAU_NICHE_ET_SOURCING/Recherches/`, au format validé par Raji, avec un résumé dans la conversation. Le registre est mis à jour.

## Pièces et emplacements

| Pièce | Rôle | Emplacement |
|---|---|---|
| Méthode | la règle de Raji, le pipeline et les pièges, en prose | `04_CERVEAU_NICHE_ET_SOURCING/Methode — Chasse sites de niche Google Shopping.md` (lie seulement son hub, discipline de liens) |
| Scripts | lecture de la base publique, barre de recherche et contrôle Transparency, contrôle niche, orchestration | `_Scripts/chasse_niche/`, avec tests écrits d'abord (TDD) et sans dépendance externe, comme les autres tests du vault |
| Registre | domaines vus, verdicts, mots-clés cherchés, réponses de Raji | `04_CERVEAU_NICHE_ET_SOURCING/Recherches/_registre-chasse-niche.json` |
| Livrable | une note par passe | `04_CERVEAU_NICHE_ET_SOURCING/Recherches/<date> — Chasse sites de niche FR (passe N).md` |
| Déclencheur | un skill : la phrase de Raji fait demander le pays, puis lance la passe | `.claude/skills/chasse-sites-niche/SKILL.md` |
| Route | une ligne dans la table de routage, mode OPÉRATIONNEL | `00_CERVEAU_MERE/00_Orchestrateur.md` § 3A |

Base de départ : les scripts de l'essai du 27-10 (`serp_fr_cdp.mjs`, `suggest_n.mjs`, `fr_check.mjs`, `niche.py`, `orchestre_fr2.py`). Ils ont tourné, mais sans tests. Ils sont copiés avec leurs données dans `04_CERVEAU_NICHE_ET_SOURCING/Recherches/2026-10-27 — Chasse sites de niche FR (passe 1)/_donnees/`.

## Contraintes

- Aucune fenêtre visible. Les appels Transparency passent par une page Chrome sans fenêtre (headless), parce qu'un appel direct est refusé (429) après une quinzaine de requêtes. Le Chrome du robot (port 9444) n'est plus utilisé.
- Le VPN agit sur tout le Mac : pendant une passe, toute la connexion de Raji sort par la France.
- Bande passante : un fichier de la base publique pèse environ 171 Mo. Une passe en lit 50 par défaut, soit environ 8,5 Go, et le journal évite de relire un fichier déjà lu.
- Transparency n'a pas d'API officielle. Les appels internes peuvent changer sans prévenir : le contrôle doit échouer bruyamment si un champ attendu manque, et ne jamais conclure « non validé » sur une réponse illisible.
- Les chiffres de Transparency sont ceux de Google : on les recopie, sans arrondir ni extrapoler.

## Laissé au constructeur

Le découpage exact des scripts, le format du registre, les noms de fichiers, le choix des cas de test, la façon d'enchaîner les étapes.

## Résultats de l'essai (2026-10-27)

- 87 sites de niche de la campagne 18 revérifiés avec la règle de Raji : 45 validés. Exemples : officieltimeora.com (horloges, 7 mois, 900 000 à 1 000 000 d'affichages), casemira.com (tapis, 4 mois), beaumiroir.fr (miroirs, 3 mois), gaia-carillons.fr (carillons, 14 mois).
- Google : 14 recherches au Royaume-Uni sans captcha à 30-45 s. En France, un captcha à la 3e recherche, puis un autre après 3 recherches sur un nouveau serveur, au rythme de 60 à 90 s. Un Chrome neuf, avec un profil vide, a eu lui aussi un captcha : c'est l'adresse du VPN que Google repère, pas le navigateur.
- 5 recherches Google en France (montres, bijoux, maroquinerie) : 53 vendeurs vérifiés, 39 validés, surtout des marques. D'où le jugement « petit vendeur ou marque » au contrôle niche.
- Transparency : plusieurs centaines d'appels à 5-6 s d'écart, sans aucun refus. La barre de recherche a pris le relais de Google sans captcha.
- Piège : un Chrome lancé par `open -g -n` passe quand même au premier plan, et un onglet ouvert par `/json/new` aussi. Il faut réutiliser un onglet existant et rendre la main à l'application de Raji.
