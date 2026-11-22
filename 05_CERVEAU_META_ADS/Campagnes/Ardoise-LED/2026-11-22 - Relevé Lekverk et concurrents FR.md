---
type: campagne
produit: "Ardoise lumineuse LED + feutres (Magic Sketch / Lystavle)"
boutique: Tildane
concurrent: "Lekverk (lekverk.no), page Meta 1427476283774522"
created: 2026-11-22
tags: [meta-ads, analyse-concurrentielle, qamar-v2]
---

# Relevé du 22-11 : Lekverk six jours après, et les concurrents en France

Hub : [[05_CERVEAU_META_ADS/00_Cerveau META|META]] · relevé précédent : [[2026-11-16 - Relevé complet Lekverk (textes, tests, angles)]] · campagne : [[2026-11-22 - Brief campagne Ventes testing]].

Demande de Raji (22-11, soir) : « Est-ce qu'il continue, est-ce qu'il a changé quelque chose, est-ce que ça marche toujours ? », et regarder les autres concurrents.

## Comment le relevé a été fait

- Bibliothèque publicitaire Meta **sans compte Facebook**, dans le Chrome d'un second profil piloté par l'extension Playwright. Le navigateur `playwright-meta` était occupé par une autre session.
- Même méthode que le 16-11 : page Lekverk, tous pays, tri par impressions décroissantes, pubs actives puis inactives. Les données viennent de la réponse brute de la Bibliothèque.
- Fichiers dans `_donnees-2026-11-22/` :
  - `brut-lekverk-active.json` et `lekverk-active.json` : les 82 pubs actives, dans l'ordre du tri ;
  - `brut-mots-cles-fr.json` et `concurrents-fr.json` : la recherche par mots-clés en France, regroupée par annonceur ;
  - `brut-pages-concurrents.json` et `pages-concurrents.json` : la page complète des 9 principaux concurrents, pubs actives et coupées ;
  - `concurrents.py` (regroupement par annonceur) et `pages.py` (résumé par page). L'extraction des pubs reprend `_donnees-2026-11-16/extraire.py` ;
  - `mcp-ext.cjs`, `multi.js` et `decoder.py` : la capture. Le jeton de l'extension se passe par la variable `TOK`, il n'est écrit dans aucun fichier.

## Lekverk : il continue, et il a changé une chose

### Les chiffres

- **82 pubs actives**, comme le 16-11. Une pub a disparu, une autre est arrivée.
- **Il dépense toujours** : 48 pubs ont diffusé aujourd'hui, contre 39 le 16-11. Le champ « fin » d'une pub active donne son dernier jour de diffusion.
- 34 pubs sont encore « actives » mais n'ont rien diffusé depuis 1 à 14 jours. Ce sont surtout des pubs du lot du 01-10 placées au milieu ou en bas du classement, et les pubs Halloween.
- **L'offre n'a pas changé** : 449 kr (barré 599), 2 pour 799 kr, 3 pour 1 099 kr, +49 kr pour 7 feutres en plus, Black Month. La fiche affiche 4,9/5 sur 25 avis.

⚠️ **Correction du relevé du 16-11.** « 0 pub inactive » ne voulait pas dire que Lekverk n'avait rien coupé. Lekverk ne diffuse qu'en Norvège, hors Union européenne : une pub coupée **disparaît** de la Bibliothèque au lieu de passer dans les inactives. La seule façon de voir ce qu'il coupe est de comparer deux relevés.

### Ce qui a changé depuis le 16-11

1. **La page article « 8 raisons » commence à percer, mais reste un test à côté.** ⚠️ **Les pubs gagnantes vont toujours vers la fiche produit** : 78 pubs sur 82, dont tout le top 20 sauf le rang 6. Seules 4 pubs mènent à l'article. C'est le test de tunnel lancé le 16-11 : la pub mène d'abord à un article, puis à la fiche produit. Le 16-11 il était trop tôt pour juger ; aujourd'hui, ces 4 pubs montent :
   - l'image du **contenu de la boîte** (« Klar for neste tegneidé » : ardoise, feutres, câble USB, chiffon, avec le texte gagnant T02) passe du **rang 77 au rang 6** en 6 jours, et elle diffuse aujourd'hui. C'est exactement la même image que la pub du 12-11 vers la fiche produit, qui n'a diffusé qu'un jour. Lekverk a donc gardé l'image et changé la destination ;
   - la vidéo « problème » T16 (l'enfant se lasse de chaque activité en 5 minutes) passe du **rang 79 au rang 30** ;
   - la vidéo T18 (« les parents remplacent le temps d'écran par CECI ») passe du rang 81 au rang 63 ;
   - nouvelle vidéo du 16-11, même tunnel : « **Voilà comment mon enfant de 3 ans a fini par trouver ça amusant d'apprendre les lettres** ». Elle est au rang 76 et ne diffuse plus depuis le 20-11. C'est probablement un test perdu.
2. **Une pub du haut du classement a été coupée** : la vidéo **1079848934963556** (rang 2 le 16-11, lancée le 01-10, « dessin sur papier, pastille Black Friday »). Son dernier jour de diffusion était le 16-11 ; elle n'est plus dans la Bibliothèque. ⚠️ **C'est la source de notre B002.**
3. Le haut du classement ne bouge presque pas : la pub n°1 (T01, vidéo du 12-10) reste n°1, et le texte T02 occupe toujours la quasi-totalité du top 25.

### Nos 8 vidéos sources, une par une

| Notre créa | Pub Lekverk | Rang 16-11 | Rang 22-11 | Dernier jour de diffusion |
|---|---|---|---|---|
| B001 | 1092338343698191 | 1 | **1** | 22-11 ✅ |
| B002 | 1079848934963556 | 2 | **disparue** | 16-11 ❌ |
| B003 | 1820992266006842 | 3 | 2 | 22-11 ✅ |
| B004 | 2082712205711650 | 5 | 4 | 22-11 ✅ |
| B005 | 2373107846840581 | 7 | 7 | 22-11 ✅ |
| B006 | 1803990384275543 | 9 | 10 | 22-11 ✅ |
| B007 | 4575817132735418 | 11 | 11 | 20-11 ⚠️ plus de diffusion depuis 2 jours |
| B008 | 998841653226228 | 13 | 15 | 22-11 ✅ |

Six sources sur huit tournent encore normalement. B002 reste une pub qui a dépensé (rang 2 après 6 semaines), mais Lekverk l'a coupée ; ce peut être la pastille Black Friday plutôt que la pub elle-même. On ne connaît pas la raison.

## Les concurrents en France

### Comment on les a trouvés

- Recherche par mots-clés, **France, pubs actives, tri par impressions**, sur 7 requêtes : « ardoise lumineuse », « tableau lumineux », « tableau led enfant », « tablette dessin lumineuse », « dessin lumineux », « magic sketch », « tableau magique lumineux ».
- Puis la page complète (actives et coupées) des 9 annonceurs principaux. Eux diffusent dans l'UE, donc leurs pubs coupées restent visibles avec leur durée de vie.
- ⚠️ Limite : sans compte, la Bibliothèque ne charge que les **30 premières pubs** d'une recherche ou d'une page. Lumizou est complet (64 pubs sur 65). Les autres boutiques vendent plusieurs produits : on ne voit que leurs 30 pubs les plus vues, et on retrouve leurs pubs ardoise par la recherche par mots-clés.

### Lumizou (lumizou.fr) : le concurrent direct n°1

Boutique d'un seul produit, l'« Ardoise Lumizou ». Fiche `lumizou.fr/products/ardoise-lumizou`. Première pub le 24-10.

- **65 pubs en 4 semaines** : 27 actives (24 ont diffusé aujourd'hui) et 37 coupées. Il dépense toujours.
- **Offre** : « Black Friday : jusqu'à −50 % », livraison suivie offerte, satisfait ou remboursé 30 jours, « prenez-en deux ». Format 30 × 20 cm, 7 feutres fluo, support, chiffon et câble USB.
- **Méthode** : le 24-10, environ 15 angles différents, une pub par angle. Ensuite il coupe les perdants et duplique le gagnant.

Ce qui a **gagné** (encore actif après un mois, en haut du tri) :

| Rang | Titre | Angle | Pubs | En ligne depuis |
|---|---|---|---|---|
| 1 | « Essaie, tu ne voudras plus poser le feutre » | **pour les grands aussi** : dessiner, calquer, faire du lettrage | 1 vidéo | 30 jours |
| 2 | « Le cadeau qu'ils n'oublieront pas » | **cadeau qui ne finit pas au placard** | 16 (11 vidéos, 5 images), le texte qu'il duplique | 15 à 27 jours |
| 3 | « Une idée cadeau originale pour Noël » | cadeau + **contenu du colis** en liste | 4 images | 14 à 30 jours |
| 11 | « Si t'es maman, lis ça 😅 » | la maman qui souffle (« qu'ils te laissent un peu tranquille ») | 1 vidéo | 27 jours |
| 19 | « L'ardoise lumineuse pour Noël » | cadeau + néon dans le noir | 1 vidéo | 29 jours |

Ce qui a **perdu** (coupé après 12 à 28 jours) :
- **Tous les titres « écran »** : « Et si ce soir, c'était sans tablette ? », « Fini l'écran, place à la lumière », « Il ne s'ennuie plus », « Le cadeau qui change des écrans », « Des heures de dessin au lieu de l'écran ».
- « Comment ça marche » (brancher, dessiner, effacer), « Créatif, sans écran » (témoignage), les **grands-parents** (« papi, mamie, parrain ou marraine », coupé à 23 jours ; « Le cadeau de tes petits-enfants » est actif mais ne diffuse plus).
- Depuis le 12-11, un texte « Offre Black Friday » à la 1re personne (« Je cherchais exactement ça pour Noël… pendant ce temps, toi, tu respires ») : 19 pubs, 12 déjà coupées en 1 à 8 jours. Il teste beaucoup de visuels dessus.

Nouveaux tests du 20-11 :
- « **L'originale, pas une copie** » : « il y a l'originale… et plein de copies pas chères qui brillent à peine ». Il réagit à l'arrivée des concurrents.
- « Son dessin s'allume comme un vrai néon » : c'est le script « elle dessine un chat un peu tout tordu… », voir plus bas.
- « Le cadeau qui ne finira pas au fond du placard » (« ils ouvrent le 25, le 27 la moitié dort au placard » ; « le soir, elle fait même veilleuse »).

👉 **Ce que Lumizou apprend sur la France : l'angle cadeau de Noël bat l'angle écran.** C'est l'inverse de Lekverk en Norvège, où la « pause écran » porte 57 pubs. Mais Lumizou lance pendant la saison des cadeaux, et Lekverk a commencé le 01-10. On le note sans conclure : notre test le dira.

### Un script qui circule : « elle dessine un chat tout tordu »

- Source probable : **HeyWondr** (heywondr.com, « GlowSketch », en anglais), pub du 21-10 qui diffuse encore : « She draws a wobbly cat. You flick one switch. Now it's glowing on her desk like a real neon sign. »
- Repris en français le **20-11** par trois boutiques : **Genial Ideas** (genialtoy.com, 6 vidéos), **Lumizou** (« Son dessin s'allume comme un vrai néon ») et **Kidipilo** (« elle éteint la lumière, et là ses yeux s'écarquillent »).
- Trois copies le même jour : c'est un script que le marché considère comme gagnant. ⚖️ On peut en reprendre la **structure** (petit dessin raté → interrupteur → effet néon → l'enfant fasciné), jamais le texte mot pour mot.

### Les autres annonceurs de l'ardoise en France

| Annonceur | Pubs ardoise vues | Depuis | Ce qu'il fait |
|---|---|---|---|
| **Belle Enfance / mondeenfants.fr** | 10 | **08-08-2025** | « #1 Planche à dessin » : vidéos lancées il y a **15 mois qui diffusent encore**. C'est la preuve la plus longue du marché français. Boutique jouets multi-produits. Relance sur belleenfance.fr les 10-12/11. |
| **Journal Bien-être (Kidy™)** | 4 | 15-09 | Page article (`landing.modabox4.com`), « Maman, regarde ce que j'ai dessiné ! », **13,99 € au lieu de 27,99 €**. Il diffuse encore et relance le 22-11. |
| **Colody.fr** | 6 | 10-11 | Vidéos « votre enfant se lasse vite des feuilles », les 6 diffusent. |
| **petittoon** | 4 | 31-10 | Tablette lumineuse, ton doux, Noël (« un jour, ils seront trop grands pour croire au Père Noël »). |
| **Melivens (Lumi'Draw)** | 2 actives, 24 pubs | 09-11 | Variante à **décalquer** (« glisse un coloriage sous le tableau »). Presque tout est coupé en 2 à 12 jours, relance le 19-11. Il cherche encore. |
| **Mon petit Chéri (Drawing Light)** | 4 | 17-11 | « Faites briller chaque dessin ». |
| **LilleGet** | 2 | 12-11 | « La paix des **grands-parents** ». |
| **Bluromi, Buiqei, Growarcx, Boutiqueeur** | 1 chacun | 01-08 à 22-10 | Petites pubs isolées qui diffusent encore. |
| **Nouveaux du 20 au 22-11** | 2 à 6 | 20-11 → 22-11 | Genial Ideas, Kidipilo, Pantemo, Lovendi, Qualifyative (« LED note board −50 % »), **Lumi** (monlumi.fr, lancé aujourd'hui). |
| Grandir avec Nathan (Dessinéo) | 4 | 16-11 | Grande marque, mais autre produit : tablette lumineuse pour **décalquer** des mangas. |

### Ce qu'il faut en retenir

1. **Le marché français n'est plus vierge.** Le 16-11, la même recherche montrait surtout Lumizou. Depuis, **au moins 9 nouvelles boutiques** ont lancé l'ardoise en France entre le 17 et le 22-11. La formation Qamar v2 vise 0 concurrent direct dans le pays : on en est loin. C'est cependant la saison des cadeaux, tout le monde arrive en même temps, et la plupart de ces boutiques ont 1 à 6 pubs de quelques jours.
2. **La demande française est prouvée** :
   - Lumizou dépense depuis un mois et duplique ses gagnants ;
   - Belle Enfance tient la même vidéo depuis 15 mois ;
   - Kidy tient sa page article depuis 2 mois.
3. **Angles qui marchent en France (Lumizou)** :
   - le cadeau qui ne finit pas au placard ;
   - le contenu du colis ;
   - « pour les grands aussi » (lettrage, calque) ;
   - la maman qui souffle.

   Angles qui ont perdu chez lui : l'écran, les grands-parents, le « comment ça marche ».
4. **Pour notre CBO** (8 créas tirées de Lekverk, angle écran et créativité) :
   - la source de B002 a été coupée par Lekverk et celle de B007 ne diffuse plus depuis le 20-11 ;
   - les 6 autres sources tournent encore ;
   - les pistes de créas suivantes, si le test le demande : l'angle cadeau de Lumizou, l'image « contenu de la boîte » (gagnante chez Lekverk et chez Lumizou), le script « chat tout tordu ».
