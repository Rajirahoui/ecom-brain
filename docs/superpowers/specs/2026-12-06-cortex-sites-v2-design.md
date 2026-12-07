# Cortex : page Sites v2 (design)

Date : 06/12/2026. Maquette validée par Raji le même jour sur le canvas « Cortex : page Sites v2 » (https://claude.ai/artifact/8GJTaV2CFYB2aSWrY3TvxD). Planches :
- `Main` (Mes sites), `AVoir` (À aller voir), `Calquer` ;
- `Atelier` (Retravailler), `Sections`, `Marque` ;
- `Controles`, `EnLigne` ;
- `SitesMobile`, `AtelierMobile` (390 px).

Les boutiques A à F et les chiffres de la maquette sont fictifs.

Remplace la spec `2026-11-30-cortex-sites-design.md` pour la page Sites. Le moteur de maquette qu'elle décrit reste en place :
- le script `__retravail.js` ;
- le lot de changements envoyé au Mac ;
- les colonnes `cible` et `avant`.

## Intention

Raji veut que la page Sites redevienne l'endroit où l'on fait et suit un site, pas seulement deux liens. Il demande :
- que le site soit **modulable et modifiable quand Claude le fait** : changer l'ordre des sections, en masquer, en essayer une autre version, toucher aux couleurs et aux polices ;
- de pouvoir **rentrer le site d'un concurrent** et en reprendre ce qui marche ;
- que Cortex **propose des sites à aller voir** ;
- le reste du chemin jusqu'en ligne et après : contrôles avant publication, puis ce qui convertit une fois le site en ligne.

Le 06/12, sur proposition en 8 blocs, il a coché les 8 :
1. liste enrichie ;
2. atelier au clic ;
3. sections en blocs ;
4. marque ;
5. calquer un concurrent ;
6. sites à aller voir ;
7. contrôles SHIP GATE ;
8. vie après la mise en ligne.

## Ce qui existe (main 99c0c64)

- **`/sites`** : une carte par niche non abandonnée, « Ouvrir le site » et « Ouvrir la maquette » (`maquette_url`, canvas Claude Design). Raji l'a réduite à ça le 01/12 (8c95c2a), en supprimant :
  - `/sites/[niche]` et `/sites/nouveau` ;
  - `src/lib/sites/etat.ts` et `vignette.ts`.

  Leur dernière version est dans `8c95c2a^`.
- **Moteur de maquette** (`/assistant/maquette/[tache]`) :
  - la toile est servie par jeton dans un cadre `sandbox="allow-scripts"` sous CSP_TOILE ;
  - `Toile` accepte déjà `mode="site"`, `retour`, `retourLibelle`, `baseVersion` et `bandeau` ;
  - `chargerToile(u, tache)` charge une version ;
  - `__retravail.js` (`src/lib/maquette/retravail.ts`) renvoie `{cortex:"clic"}`, revalidé par `lireClic` et `CIBLE` ;
  - les changements vont dans `cortex_maquette_commentaires` (`cible`, `avant`), puis partent au Mac en lot : la correction crée la version suivante.
- **Calque** :
  - le métier `releve` écrit `sections.json`, `textes.json` et `ecarts.json`, avec les sections par page, leur rôle, leur angle, leur promesse et leur mécanique d'offre ;
  - `boutiquesACalquer()` (`src/lib/maquette/calque.ts`) classe les boutiques de la niche connues de la Veille et des teardowns par annonces durables puis par trafic ;
  - le contrôle de copie s'appelle `maquette_store.py verifier --calque` et `verifier-theme` (règle des 8 mots) ;
  - le relevé est réutilisé s'il a moins de 30 jours.
- **Veille** : `cortex_veille_boutiques` par niche, relevés d'annonces Google (Centre de transparence), trafic. La recherche du relais sait lire la bibliothèque publicitaire Meta (`src/lib/relais/recherche.ts`).
- **Shopify** :
  - ShopifyQL sur `sessions` (scope `read_reports`) : totaux seulement, sans regroupement (`src/lib/integrations/shopify.ts`) ;
  - `themePublish` et le passage d'un produit en ACTIVE sont déjà en carte de garde-fou (`src/lib/relais/gardefous.ts`) ;
  - écrire un thème non publié passe seul.
- **Recette maquette** (`03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Design_et_UX/Recette maquette store (Assistant)`) :
  - toile `canvas.json` v3 et un `.dc.html` par planche ;
  - pages téléphone en enveloppe `dc-import` ;
  - aucune marque de section ni variable de couleur imposée aujourd'hui.

## Approches

**A. Chaque geste est un changement du lot, Claude fait la version suivante (retenue).**
- Déplacer, masquer, prendre une variante, changer une couleur ou une police : le geste se voit tout de suite dans la planche, puis il s'ajoute au lot comme un texte réécrit.
- « Envoyer » fait faire la v+1 au Mac.
- Le vault reste la seule source, les contrôles de copie et le gate HALAL restent valables, la v précédente reste intacte.
- Coût : un geste n'est réel qu'après la nouvelle version, quelques minutes.
- Raji l'a validée avec la maquette.

**B. Édition directe de la planche dans Cortex, réécrite dans le vault.**
- Instantané, mais Cortex écrirait du HTML venu d'un cadre qui a lu le web (anti-objectif de la spec du 30/11).
- Les contrôles devraient tourner côté serveur à chaque geste.
- Écartée.

**C. Un schéma de sections propre à Cortex (JSON), rendu par Cortex.**
- Vrai éditeur de blocs.
- Mais il faut réécrire le moteur de maquette, le format Claude Design et le passage au thème Liquid.
- Écartée : trop gros pour ce que ça apporte.

## Objectifs

Par bloc, dans l'ordre de la maquette :

1. **Mes sites** (`/sites`). Une carte par niche non abandonnée, avec :
   - la vignette : capture de la première planche de la dernière version ;
   - l'état : vide, Claude dessine, vN à relire, Claude code, codé, en ligne ;
   - le nombre de changements pas encore envoyés ;
   - les 5 voyants du SHIP GATE, dès le lot 4 ;
   - un bouton principal selon l'état, plus les liens « Ouvrir le site » et « Ouvrir dans Claude Design » s'ils existent.

   Les niches arrêtées sont repliées en bas. Onglets de page : « Mes sites » et « À aller voir », plus un bouton « Calquer une boutique ».
2. **Atelier** (`/sites/<niche>`), la dernière version de la maquette. En-tête :
   - retour « Sites » ;
   - marque et version ;
   - les versions ;
   - largeur Ordinateur / Téléphone 390 ;
   - « Aperçu Shopify » une fois codé.

   Onglets : **Retravailler**, **Sections**, **Marque**, **Contrôles**, **En ligne** (seulement si la niche est en ligne). Un onglet n'apparaît que lorsque son lot est livré : aucun onglet factice.
3. **Retravailler** : le geste du 30/11, inchangé.
   - Clic sur un texte : éditeur prérempli.
   - Clic sur le reste : commentaire.
   - La liste des changements est à droite. « Envoyer N changements » fait la v+1. « Valider la vN et coder le store » reste.
4. **Sections** : le plan de la page choisie, la liste de ses sections dans l'ordre. Gestes :
   - glisser pour réordonner ;
   - masquer ou afficher ;
   - dupliquer ;
   - **3 variantes** d'une section, en choisir une ;
   - **ajouter une section** depuis la bibliothèque.

   La planche montre le résultat tout de suite.
5. **Marque** : couleurs (fond, texte, bouton, accent), police des titres, police du texte, arrondis. Les valeurs de départ viennent du BRIEF (§ 0 et direction artistique). La planche les montre tout de suite, avec une bascule Avant / Après. « Ajouter au lot ».
6. **Calquer** (`/sites/calquer?niche=&url=`) :
   - une adresse collée lance le relevé, ou réutilise celui de moins de 30 jours ;
   - à gauche, sa page découpée en sections ;
   - à droite, une case par section : ce qu'on reprend (structure, angle, offre) et la page de notre maquette qui la reçoit ;
   - « Calquer N sections » fait la v+1 ;
   - un lien vers la fiche Veille du domaine.
7. **À aller voir** (`/sites/voir`). Par niche, des boutiques suggérées avec leur raison :
   - pub Meta active ;
   - rang Google sur le mot-clé principal ;
   - suivie en Veille.

   Filtre par source. Actions : Ouvrir, Calquer (vers 6), Suivre (ajout à la Veille). Un champ pour ajouter une adresse vue ailleurs mène à Calquer.
8. **Contrôles** : les 5 portes du SHIP GATE dans l'ordre HALAL > Brand > CRO > SEO > Perf, chacune « bon », « N à corriger » ou « après le code ». Chaque faute a :
   - « Voir dans la planche », qui ouvre Retravailler sur l'élément ;
   - « Corriger avec Claude », qui l'ajoute au lot.

   Panneau « Mise en ligne » : état des 5 portes et du GO de Raji. « Mettre en ligne » est grisé tant qu'il n'y a pas 5 sur 5.
9. **En ligne** (niche en ligne) :
   - les pages d'arrivée sur 28 jours, avec sessions et conversion lues dans Shopify ;
   - sur la page choisie, les chiffres de comportement de Microsoft Clarity et un lien vers sa carte de chaleur ;
   - une proposition « Cortex propose » ;
   - la **retouche** : mêmes onglets, sur une copie non publiée du thème, aperçu, SHIP GATE refait, puis publication avec carte de garde-fou. L'ancien thème est gardé et se remet en un geste.
10. **Téléphone 390** : chaque page marche à 390 px.
    - Liste en une colonne.
    - Atelier : pages en bande défilante, panneau sous la planche, éditeur de texte en feuille du bas comme le 30/11.

## Non-objectifs

- Écrire dans la planche ou dans Shopify depuis Cortex sans passer par une version du Mac (approche B).
- Éditer à la souris les images, les espacements ou la mise en page fine : on les commente.
- Une carte de chaleur dessinée dans Cortex. L'API de Clarity ne la donne pas (voir Écarts).
- Des tests A/B.
- Un suivi des clics fait maison : il faudrait un script dans le thème, le consentement RGPD et un stockage.

## Anti-objectifs

- Un message du cadre cru sans contrôle :
  - chaque nouveau message (`plan`, `apercu-plan`, `marque`) est typé, borné et revalidé côté parent comme `lireClic` ;
  - rien n'est injecté en HTML.
- Un geste perdu ou envoyé deux fois.
- Un état ou un chiffre inventé à l'écran (`cortex-zero-faux-etat`) : un voyant ou un chiffre qu'on ne sait pas lire s'affiche « inconnu » avec sa raison, jamais « bon » ni zéro.
- Une niche qui en nourrit une autre : la bibliothèque ne copie jamais un texte, une image ni une couleur d'un autre store (voir § Sections).
- Une publication sans 5 sur 5 et sans le GO de Raji, ou une fausse urgence, un faux avis ou une femme sur une image qui passerait le gate.

## Le design

### 1. Mes sites

- Reprendre `etatSite` et `vignetteDe` depuis `8c95c2a^`, avec leurs tests.
- `enAttente` = changements de la dernière version non encore envoyés (il était passé et mort en v1 : le brancher).
- Bouton principal :

  | État | Bouton |
  |---|---|
  | vide | Faire le site avec l'IA (Assistant guidé, partir de zéro ou calquer) |
  | Claude dessine | Suivre |
  | vN à relire | Relire la vN |
  | Claude code | Suivre |
  | codé | Contrôles |
  | en ligne | Voir ce qui convertit |

- « Ouvrir dans Claude Design » si `maquette_url`.
- **Une niche qui n'a qu'un canvas Claude Design** (pas de toile Cortex) affiche le lien et « Reprendre dans l'atelier ». Ce bouton lance une maquette v1 dont la consigne demande de redessiner le canvas au format de la recette.

### 2. Atelier

- `/sites/[niche]` reprend la page de `8c95c2a^` : `Toile` en `mode="site"`, bandeau d'aperçu Shopify une fois codé.
- Les onglets sont des segments de route, chacun sa page serveur :
  - `/sites/<niche>` pour Retravailler ;
  - `/sites/<niche>/sections`, `/marque`, `/controles`, `/en-ligne`.

  C'est la règle « une page = une info » (23/11).
- Les gestes Sections et Marque passent par la même liste de changements que Retravailler : un seul lot par version, un seul bouton « Envoyer ».

### 3. Sections

**Contrat de planche** (recette maquette, vérifié par `maquette_store.py verifier`) :
- chaque section de premier niveau d'une page ordinateur porte `data-section="<id>"` (`[a-z0-9-]{1,40}`, unique dans la planche) et `data-section-nom="<libellé court>"` ;
- les pages téléphone importent la page ordinateur et n'ont rien à porter.

Une version sans `data-section` (antérieure) affiche, dans l'onglet : « Cette version n'a pas de sections repérées : la prochaine en aura. » Aucune déduction.

**Messages du cadre**, ajoutés à `__retravail.js` :
- **`{cortex:"plan", sections:[{id, nom}]}`**
  - envoyé après `pret`, dans l'ordre du document ;
  - 40 sections au plus ;
  - `id` doit valider `[a-z0-9-]{1,40}` ;
  - `nom` est coupé à 60 caractères ;
  - revalidé par une fonction `lirePlan`.
- **`{cortex:"apercu-plan", ordre:[id], masquees:[id]}`**
  - envoyé par le parent ;
  - le cadre déplace les nœuds `[data-section]` existants et pose `hidden` sur les masqués ;
  - aucun nœud créé, aucun HTML reçu ;
  - perdu au rechargement : la liste des changements fait foi et le parent le renvoie au chargement.

**Gestes**, un changement chacun :
- déplacer : « section X après Y » ;
- masquer, afficher ;
- dupliquer ;
- prendre la variante V ;
- ajouter la section S après Y.

Plusieurs déplacements de la même section se fusionnent en un seul (l'ordre final).

**Variantes** :
- « 3 variantes » lance une tâche Mac courte, chantier `variantes` : niche, version, planche, section ;
- le Mac écrit 3 planches autonomes `Niches/<niche>/maquette/v<N>/variantes/<section>/A|B|C.dc.html` et leurs captures webp ;
- Cortex n'affiche que les captures, jamais le HTML ;
- choisir = un changement « remplacer la section X par la variante B (fichier) » ;
- « 3 autres » relance.

**Bibliothèque** :
- **Faites dans nos stores** : un catalogue de *types* de section, `03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Design_et_UX/Sections (catalogue).md`.
  - Chaque entrée : nom, rôle, disposition, store où on l'a vue.
  - Ni texte, ni image, ni couleur.
  - Le Mac la dessine neuve pour la niche, avec son BRIEF, ses variables et ses images. C'est la règle « niches jamais croisées » : rien n'est lu dans le dossier d'une autre niche.
- **Relevée chez une boutique** : les sections des relevés de la niche (`sections.json`), structure seule, contrôle de calque actif.
- **Neuve** : une description libre de 500 caractères au plus. Le Mac la dessine.

### 4. Marque

**Contrat de planche** : chaque page déclare, dans `<helmet><style>`, sur `:root`, ces variables, et s'en sert :

| Variable | Rôle |
|---|---|
| `--cx-fond` | fond |
| `--cx-texte` | texte |
| `--cx-bouton` | bouton |
| `--cx-accent` | accent |
| `--cx-police-titre` | police des titres |
| `--cx-police-texte` | police du texte |
| `--cx-rayon` | arrondis |

Le vérificateur exige les 7.

**Message `{cortex:"marque", variables:{...}}`** (parent vers cadre) :
- noms pris dans cette liste fermée ;
- couleurs `#RRGGBB` ;
- polices prises dans une liste fermée de 6 familles libres ;
- rayon de 0 à 32 px ;
- le cadre fait `setProperty` sur `document.documentElement`, rien d'autre.

**Polices** : la CSP coupe le réseau du cadre. Les 6 familles sont donc servies en woff2 par Cortex, en même origine, sous la route à jeton (`font-src 'self'`). Le thème Liquid les reprend ensuite (bibliothèque de polices Shopify ou fichiers du thème).

**Données** :
- valeurs de départ : le BRIEF (direction artistique) si les variables y sont, sinon celles lues dans la planche ;
- « Ajouter au lot » = un changement par variable modifiée ;
- le BRIEF est mis à jour par le Mac quand Raji valide la version qui les porte, pas avant.

### 5. Calquer

- Route `/sites/calquer?niche=&url=`. Sans niche, un sélecteur de niche en boutons (pas de `<select>`).
- **Relevé** : le métier `releve` existant, réutilisé s'il a moins de 30 jours (`releveRecent`).
- **Une case par section de `sections.json`**, avec ce qu'on reprend (structure, angle, offre) et la page de notre maquette qui la reçoit.
- **Avis clients** : une section dont le rôle est « avis » ou « témoignages » est décochée et grisée, avec la raison. Elle est remplacée par « l'avis du fournisseur, cité mot pour mot » si le vault en a un, sinon retirée. C'est le veto « zéro avis inventé ».
- « Calquer N sections » fait la v+1 sur la dernière version, chantier `maquette` avec `calque` et la liste des sections.
- Le contrôle de copie existant tourne tel quel : 8 mots identiques, nom et domaine, aucune photo.
- « Comparer avec la vN » reprend `comparer.ts`.

### 6. À aller voir

Route `/sites/voir?niche=&source=`. Sources :

| Source | D'où | Raison affichée | Lot |
|---|---|---|---|
| Veille | `cortex_veille_boutiques` de la niche (déjà dans `boutiquesACalquer`) | « Suivie en Veille », nouveautés depuis la dernière visite | 3 |
| Google | top 10 organique du mot-clé principal du BRIEF (`seo`), même lecture que la rédaction (Ubersuggest), places de marché et sites d'info retirés | « N-e sur « mot-clé » » | 3 |
| Meta | recherche du relais limitée à la bibliothèque publicitaire Meta pour le mot-clé, lancée par « Chercher sur Meta » ; résultat gardé 7 jours | « N pubs actives sur Meta » | 3 |

- Une boutique vue par plusieurs sources = une carte, plusieurs pastilles.
- Les vignettes sont la capture d'accueil que le relevé ou la recherche a déjà faite. Sinon un cadre neutre, jamais une capture inventée.
- « Suivre » réutilise l'action d'ajout de la Veille.

### 7. Contrôles et mise en ligne

**Rapport** :
- en fin de version, le Mac écrit `controles.json` à côté des captures ;
- `maquette_store.py controler <dossier>` produit la partie mesurable ;
- le Mac complète la partie jugée, chaque point avec sa planche, sa cible (chemin CSS comme `CIBLE`) et son texte.

**Les 5 portes**, selon `00_CERVEAU_MERE/05_SHIP GATE`, chacune avec ses règles mesurées et ses jugements :

- **HALAL** :
  - mesuré : urgence, rareté, compteurs, faux avis (règles de `fautes()`), délai annoncé ≤ 30 jours, transparence sur commande ;
  - jugé : chaque image regardée par le Mac, aucune femme.
- **Brand** :
  - jugé : nom, voix et promesse conformes au BRIEF § 0.
- **CRO** :
  - jugé : la checklist § 2 du SHIP GATE, page par page, téléphone d'abord.
- **SEO** :
  - mesuré : un seul H1 par page, `alt` sur chaque image, texte d'introduction de collection, longueur des titres.
- **Perf** :
  - mesuré sur l'aperçu Shopify une fois codé, par PageSpeed Insights mobile, côté serveur Cortex ;
  - avant le code : « après le code ».

**Affichage** :
- « Voir dans la planche » ouvre Retravailler avec la cible soulignée ;
- « Corriger avec Claude » ajoute au lot le changement « Contrôle CRO : … [cible] : corriger » ;
- « Tout corriger avec Claude (N) » ajoute toutes les fautes.

**Mise en ligne** :
- après le code, 5 sur 5 et clic de Raji ;
- une tâche Mac publie le thème, passe les produits en ACTIVE et retire le mot de passe ;
- chaque geste de publication passe déjà par la carte de garde-fou : c'est le GO ;
- le statut de la niche passe à `live` dans le vault.

### 8. En ligne

- **Pages d'arrivée** : ShopifyQL `FROM sessions` groupé par page d'arrivée, sessions et conversion sur 28 jours. À valider en lecture sur le vrai schéma avant tout code (mémoire « vrai schéma »).
- **Clarity** :
  - connexion dans Réglages (jeton Data Export du projet Clarity, une ligne « Microsoft Clarity » façon MCP) ;
  - un appel par jour et par store : `project-live-insights`, `numOfDays=1`, dimension URL ;
  - les métriques sont stockées (défilement, clics morts, clics de rage, retours rapides) : l'historique se construit jour après jour ;
  - lien « Voir la carte de chaleur dans Clarity ».
  - Le script Clarity dans le thème démarre en mode consentement : rien n'est collecté avant l'accord du bandeau cookies.
- **Cortex propose** : une règle simple et affichée. Exemple : page à fort trafic dont la conversion est sous la moyenne du store et dont la profondeur de défilement est faible. Elle donne une raison en une ligne et « Retoucher cette page ».
- **Retouche** :
  - `themeDuplicate` du thème publié, puis la chaîne habituelle (version de maquette, code sur ce thème non publié, aperçu, Contrôles) ;
  - « Publier la retouche » passe par la carte de garde-fou ;
  - l'ancien thème est gardé, « Remettre l'ancien » le republie (carte aussi) ;
  - Shopify limite à 20 thèmes : la retouche refuse de démarrer à 19 et le dit.

### 9. Image du site (lot 6, ajouté le 07/12)

**Pourquoi.** Sur Mes sites, la carte d'une niche dont le store existe reste vide tant qu'aucune maquette n'est dans l'atelier (Calinuage, Douce Veillée le 07/12). Raji veut reconnaître chaque site d'un coup d'œil : le haut de sa page d'accueil.

**Approches pesées le 07/12, choix de Raji : la capture par le Mac.**
- **Capture par le Chrome du relais (retenue).** C'est une vraie image de l'en-tête, mot de passe compris, grâce à la session admin du Chrome du relais. Coût : une courte tâche Claude Code par prise, Mac en ligne.
- **Image lue sur l'accueil public (écartée).** Calinuage n'a aucune image de partage et sa première image est une photo produit. Douce Veillée, sous mot de passe, resterait vide.
- **Le store dans un cadre (impossible).** Shopify envoie `frame-ancestors 'none'` et `X-Frame-Options: DENY` (relevé le 07/12).
- **Chrome sans tête sur le serveur (écartée).** Il ne passe pas le mot de passe et alourdit les fonctions.

**Le design.**
- **L'image** : le haut de l'accueil vu sur ordinateur, 1440 × 900, webp de 1 Mo au plus. Le bandeau de cookies Shopify est masqué, jamais accepté : Clarity ne compte pas Raji.
- **Qui la prend** : un nouveau métier relais `capture_site`, une tâche dans son propre fil comme les boutiques Meta. Claude Code lance `maquette_store.py capturer-site` dans le Chrome du relais et dépose `site.webp` dans la toile de la tâche. Sur la page de mot de passe, il tape le mot de passe du store dans ce Chrome et relance une fois.
- **Quand** : au bouton de la carte, et à la fin de `publier_theme` et de `mise_en_ligne`, avec la même commande. Une prise ratée ne défait pas la publication.
- **La carte** : image du site s'il y en a une, sinon vignette de la maquette, sinon vide.
  - Sous l'image : « Image du JJ/MM » et « Reprendre l'image ».
  - Store relié sans image : « Prendre l'image du site » dans le cadre.
  - Prise en cours : « Claude Code prend l'image du site. »
  - Dernière prise arrêtée : « La dernière prise de l'image s'est arrêtée. » et « Reprendre l'image ». L'image d'avant reste, avec sa date.
  - Sans store : rien ne change.
- **Stockage** : `site.webp` dans la toile de la tâche (bucket `cortex-maquettes`), servi par la route à jeton des vignettes. Aucune migration.

## Données

Migration unique par lot, jamais en même temps qu'une autre (mémoire « db push »).

- **`cortex_maquette_commentaires`**, colonnes ajoutées :
  - `geste` : `texte`, `element`, `planche`, `section`, `marque`, `controle` ; défaut déduit pour les lignes existantes ;
  - `valeur` : jsonb borné à 2 Ko, par exemple `{section, apres}`, `{variable, de, a}`, `{porte, regle}`.

  Un changement de section ou de marque garde `texte` comme libellé lisible.
- **`chantier.type`** gagne `variantes` (lot 2) et `mise_en_ligne` (lot 4), dans le registre du relais avec leurs garde-fous.
- **`cortex_clarity_jours`** (lot 5) : store, jour, url, métriques ; unique (store, jour, url).
- **Suggestions Meta** (lot 3) : la sortie de la tâche de recherche, lue comme les autres résultats de tâche ; pas de table.

## Lignes envoyées au Mac

Une ligne par changement, dans la forme de `corrections.ts` :

- **section** : `Accueil (Accueil.dc.html), section « Coffrets » [coffrets] : la placer après « Hero » [hero].` (de même pour masquer, afficher, dupliquer, variante B `variantes/pourquoi-laine/B.dc.html`, ajouter le type « Réassurance en 4 pictos » du catalogue après [hero]) ;
- **marque** : `Marque, --cx-bouton : #8C6E54 → #6F4E37, sur toutes les planches.` ;
- **contrôle** : `Contrôle CRO, Produit (Produit.dc.html) [cible] : le bouton Ajouter sort de l'écran au défilement : corriger.`

## Lots, dans cet ordre

1. **Atelier rapatrié et liste enrichie**. `/sites` refait, `/sites/[niche]` en Retravailler seul. Aucun onglet tant qu'il n'y en a qu'un. Téléphone 390. Aucune migration.
2. **Sections et Marque** :
   - côté vault : contrat de planche (recette + `verifier`), catalogue de sections, chantier `variantes` ;
   - côté Cortex : messages `plan`, `apercu-plan` et `marque`, onglets, polices servies, migration `geste`/`valeur`.
3. **Calquer et À aller voir** : relevé par section, avis écartés, sources Veille, Google et Meta.
4. **Contrôles et mise en ligne** : `controles.json`, `maquette_store.py controler`, onglet, voyants sur la liste, PageSpeed, tâche `mise_en_ligne`.
5. **En ligne** : ShopifyQL par page, Clarity (Réglages, stockage, consentement), Cortex propose, retouche sur thème dupliqué.
6. **Image du site** (ajouté le 07/12) : métier `capture_site`, `capturer-site` dans le vault, image sur la carte de Mes sites, prise reprise à la fin des publications. Aucune migration.

Chaque lot :
- passe en production seul ;
- est vérifié comme un client neuf (mémoire « client neuf ») ;
- a sa migration poussée sur GO de Raji.

## Écarts avec la maquette validée

- **Carte de chaleur** : la planche `EnLigne` la dessinait sur la page. L'API Data Export de Clarity ne donne que des métriques (1 à 3 derniers jours, 10 appels par jour et par projet). Cortex montre donc ces chiffres et un lien vers la carte dans Clarity.
- **Bibliothèque « faites dans nos stores »** : la planche nommait des sections de Calinuage et de Chateliers. Ce sont des *types* de section décrits dans un catalogue, redessinés pour la niche. Le store d'origine reste un libellé.

## Précisions après relecture (06/12, choix de Claude, à contester par Raji)

1. **Perf avant la mise en ligne.**
   - PageSpeed Insights ne passe pas le mot de passe du store. La Perf est donc mesurée **par le Mac** : Lighthouse mobile lancé sur son Chrome, où la session admin Shopify ouvre l'aperçu du thème non publié sans la page de mot de passe.
   - Le résultat va dans `controles.json`.
   - À vérifier au lot 4 : si l'aperçu tombe quand même sur la page de mot de passe, Perf reste « à mesurer ». Taper le mot de passe passe par la carte de garde-fou existante. Rien n'est jamais marqué « bon » par défaut.
2. **Sorties du Mac vers Cortex.** Variantes, captures, `controles.json` et résultats de recherche passent par le dossier de sortie de la tâche (`$CORTEX_RELAIS_SORTIE`), comme les planches aujourd'hui :
   - les variantes sont la sortie de la tâche `variantes` ;
   - `controles.json` fait partie de la version de maquette ;
   - les boutiques Meta sont la sortie de la tâche de recherche.

   Aucune nouvelle voie d'envoi.
3. **Versions d'avant les contrats** : même règle que pour les sections, un message en une ligne et aucune déduction.
   - Marque : « Cette version n'a pas de variables de marque : la prochaine en aura. »
   - Contrôles : « Pas de rapport de contrôle pour cette version : la prochaine en aura. »
4. **Clarity** :
   - un projet Clarity par store, donc un jeton par store et par espace ;
   - l'appel du jour se fait dans la tâche de nuit existante (`/api/cron/nuit`, 3 h) ;
   - si une réponse ne couvre pas toutes les pages, Cortex garde ce qu'elle donne et le dit (« N pages lues sur M »), sans deuxième appel au-delà du quota.
5. **ShopifyQL refusé ou sans regroupement par page.** Repli :
   - le nombre de commandes par page d'arrivée, lu sur les commandes (parcours client) ;
   - les sessions s'affichent alors « inconnu », avec la raison ;
   - jamais une conversion calculée sur un dénominateur inventé.
6. **Meta vers boutiques.**
   - Le domaine est celui du lien de destination des pubs. Une pub sans lien vers une boutique est ignorée.
   - « Chercher sur Meta » demande Claude Code connecté : sinon le bouton est grisé avec la raison, comme les autres actions qui passent par l'ordinateur.
7. **Espaces.**
   - Tout se lit et s'écrit dans l'espace courant (`tables(espace)`, vault de l'espace), comme le reste de Cortex. Chaque client a son relais et ses stores.
   - Les tâches `variantes` et `mise_en_ligne` tournent sur le relais de l'espace.
8. **Mise en ligne, ordre et reprise**, en trois gestes dans cet ordre :
   1. publier le thème : le store reste sous mot de passe ;
   2. passer les produits en ACTIVE ;
   3. retirer le mot de passe, c'est le seul geste qui rend le store public.

   - Chaque geste passe par sa carte de garde-fou (une par geste, le mécanisme existant).
   - Un échec arrête la tâche : le store n'est pas public tant que le 3 n'est pas fait.
   - « Reprendre » relance depuis le geste raté, et chaque geste est sans effet s'il est déjà fait.
   - Le statut `live` est écrit dans le vault seulement après le 3.

## Laissé au constructeur

- Classes CSS, découpage des composants.
- Le glisser-déposer (pointeur et clavier : flèches haut et bas sur l'élément choisi).
- La liste exacte des 6 polices (libres de droits, servies en woff2).
- Le texte des raisons de « Cortex propose », dans la règle.
