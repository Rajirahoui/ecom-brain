---
name: chasse-sites-niche
description: Chasse aux sites de niche qui vendent sur Google Shopping en France, prouvés annonce par annonce sur Transparency. Use when Raji asks for « sites de niche », « concurrents qui vendent », or the next « passe » of the hunt.
---

# Chasse aux sites de niche

Raji veut des sites de niche français dont une annonce Shopping tourne depuis au moins 90 jours, avec au moins 20 000 impressions en France. Toi, tu rends la liste et sa preuve. Lui juge la demande en France et décide de relancer. La règle, les deux sources et les pièges sont dans `04_CERVEAU_NICHE_ET_SOURCING/Methode — Chasse sites de niche Google Shopping.md` : lis-la avant la première passe d'une session.

Tout passe par les scripts de `_Scripts/chasse_niche/`, en appels API (Transparency dans une page sans fenêtre, base publique de Google, Shopify). Le VPN reste tel que Raji l'a réglé. Garde-fou dur : aucune recherche Google, aucun clic sur une publicité.

## Une passe

1. **Pays.** Demande à Raji dans quel pays chercher : c'est sa règle, il règle son VPN en conséquence. L'outil ne couvre que la France pour l'instant. Si Raji en nomme un autre, dis-le et propose la France.
2. **Dossier.** Lis `derniere_passe` dans `04_CERVEAU_NICHE_ET_SOURCING/Recherches/_registre-chasse-niche.json`. La passe N vaut cette valeur plus 1. Crée `04_CERVEAU_NICHE_ET_SOURCING/Recherches/<AAAA-MM-JJ> — Chasse sites de niche FR (passe N)/_donnees/`.
3. **Mots.** Écris 250 à 300 mots de produits **neufs**, des objets, d'un seul terme (« miroir », « pouf », « hamac »). Ce sont deux règles de Raji : à chaque passe, des mots jamais cherchés, et beaucoup de mots pour beaucoup de sites (2026-11-01). Lis d'abord `mots` et `niches_exclues` dans le registre, puis cherche des produits que la liste n'a pas encore couverts, dans les familles demandées, sinon maison, jardin, mode et autres. Écris le tout dans `_donnees/mots.txt`. Prends des objets de la vie de tous les jours, dans toutes les familles (bébé, maison, déco, cuisine, vêtements, animaux), en puisant dans la liste des catégories de Google Shopping citée dans la note de méthode. Prends surtout des noms simples d'un seul mot, de 6 lettres au moins, en français et dans d'autres langues (anglais, allemand, néerlandais, espagnol, italien) : les boutiques étrangères qui font de la pub en France comptent. Mesure du 2026-11-02 : les mots simples ramènent presque tous les domaines, les mots composés très peu, mais bien ciblés. Un mot composé s'écrit deux fois, attaché et avec des tirets (« lit-bebe », « litbebe ») : la recherche lit le nom de domaine tel qu'il est écrit. Seul le même mot compte comme déjà cherché : « lampe » et « lampes » sont un seul mot, « lampe de chevet » en est un autre (Raji, 2026-11-01). L'étape est finie quand aucun mot ne figure déjà dans le registre, sous aucune forme (accent, singulier ou pluriel). Le script écarte de toute façon les déjà cherchés, mais un mot écarté est une place perdue dans la passe.
4. **Collecte.** Lance, en arrière-plan : `caffeinate -i python3 _Scripts/chasse_niche/passe.py collecte --mots <_donnees>/mots.txt --fichiers-base 100 --dossier <_donnees>`. Une passe dure plusieurs heures, et rien ne tourne capot fermé : si elle doit tourner pendant l'absence de Raji, dis-lui de laisser le capot ouvert. Les sorties possibles :
   - **0** : la collecte est finie et `candidats.json` est écrit.
   - **3** : Transparency freine ou bloque encore après 12 h : la passe a déjà attendu sur place et réessayé toutes les 30 min. Relance plus tard, la passe reprend où elle s'est arrêtée. Chaque lancement lit `--fichiers-base` fichiers neufs de la base publique : en reprise, passe seulement ceux qui manquent à la passe (0 si ses 50 fichiers sont lus).
   - **1** : erreur inattendue. Lis `collecte.log` avant de relancer.
   - **4** : réponse illisible. Arrête-toi et préviens Raji.
   - **6** : des domaines attendent le tri, passe à l'étape 5.
5. **Tri.** Règles de Raji : un site se juge sur ses produits, jamais sur son seul nom, et avant qu'on regarde ses campagnes. La collecte a lu le plan du site (sitemap) de chaque domaine. Chaque ligne de `_donnees/a_trier.txt` donne le domaine, son nombre de produits et leurs noms ; sans plan lisible, le titre de l'accueil. Lis le fichier en entier. Écris dans un fichier de `_donnees/`, un par ligne, chaque domaine qui n'est pas une boutique de niche. Le pays et la langue ne comptent pas : Raji veut tout site qui a des campagnes en France, et la collecte les vérifie ensuite. Écarte un domaine quand :
   - ses produits couvrent plusieurs familles : généraliste, enseigne, place de marché ;
   - ses produits ne sont pas ceux du mot cherché (« arrangement » pour « rangement ») ;
   - c'est un service, un commerce local, un média, un blog ou une marque connue ;
   - il ne vend pas d'objet, ou il vend de la nourriture (Raji, 2026-11-01) ;
   - le site est mort.

   Un site sans plan lisible se juge sur le titre de son accueil ; un site « non lu » (Shopify freinait) se garde ; dans le doute, garde-le. Lance `python3 _Scripts/chasse_niche/passe.py tri --ecarter <fichier>`, puis relance la collecte avec `--fichiers-base 0`. L'étape est finie quand la collecte ne sort plus en 6.
6. **Jugement.** Pour chaque site de `candidats.json`, regarde le catalogue (les produits du plan du site), le nom de l'annonceur et, au besoin, la page d'accueil. Nomme la niche d'après les noms des produits, pas d'après le domaine : coconberceau.com vendait 76 gigoteuses et aucun berceau. Écris `_donnees/decisions.json`, au format `[{"domaine", "garde", "niche", "vendeur", "raison"}]`. On garde un site quand :
   - sa niche tient en un mot (miroirs, horloges murales, poufs) ;
   - c'est un petit vendeur, pas une marque connue, une enseigne ou une place de marché ;
   - il vend des produits, des objets, pas de la nourriture. Un fournisseur pour professionnels, un fabricant, un artisan ou un revendeur de marques se garde aussi : Raji a retiré la règle « sites de drop » le 2026-11-01 ;
   - la niche est licite et se montre sans femme (gate HALAL) ;
   - sa niche n'est pas dans `niches_exclues` du registre (au singulier comme au pluriel) ;
   - sinon, s'il a 3 produits ou moins, il est noté « mono-produit » dans `niche`.

   `vendeur` porte le nom de l'annonceur et les indices de dropshipping en quelques mots (« Timeora, entreprise individuelle », « WENCHENG ECOMMERCE EMPIRE LTD, société chinoise »). L'étape est finie quand chaque candidat a sa décision.
7. **Note.** Lance `python3 _Scripts/chasse_niche/passe.py note --decisions <_donnees>/decisions.json`. Elle écrit la note et, à côté, une page « liens à vérifier » : le site et l'annonce qui le prouve, un clic chacun. Ouvre la page dans le Chrome de Raji avec `"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --profile-directory="Profile 2" "<url file://>"` : `open` l'enverrait dans un Chrome robot. Rends à Raji le lien de la note. Donne la liste et ses preuves, sans analyse de rentabilité : la rentabilité, c'est le travail de Raji.
8. **Réponses de Raji.** Note chaque avis avec `passe.py reponse <domaine> "<texte>"`. Pendant une collecte, le registre est réécrit par la passe et effacerait l'avis : garde-le dans `<_donnees>/reponses-raji.tsv`, puis inscris-le à la pause suivante. Lance `passe.py exclure <mot>` seulement sur un ordre explicite comme « plus de miroirs ».
