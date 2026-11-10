# Design — Robot « fiche produit tous les 2 jours » (le-sac-chat)

Date : 2026-10-06 · Statut : v2, revue par 3 relecteurs indépendants (33 remarques intégrées). D1 tranchée (option a), exception « 10 images » confirmée, **D2 encore ouverte (§ 2.2)**. À relire par Raji · Mode : ATELIER (robot) + OPÉRATIONNEL (fiches le-sac-chat)

---

## 1. Le besoin

Raji veut que le robot google ajoute **un produit tous les 2 jours** sur `le-sac-chat.com`, sans intervention :

1. choisir un sac pour chat sur AliExpress ;
2. le nommer avec Ubersuggest pour le SEO ;
3. écrire la fiche ;
4. générer les photos **dans le même design que les autres fiches**, avec l'app ChatGPT (Codex) ;
5. la mettre en ligne, importer les avis, demander l'indexation.

**Critère de réussite, vérifiable.** Tous les 2 jours, une fiche neuve est en ligne. Elle a passé le contrôle HALAL du robot (§ 5.5), dont le verdict est écrit dans son dossier. Elle n'est pas un doublon du catalogue. Elle a le niveau de la fiche test du 2026-10-06 (`/products/valise-de-transport-a-roulettes-pour-chat`). Raji reçoit un rapport : lien de la fiche, lien AliExpress, coloris.

La chaîne a été jouée à la main le 2026-10-06 sur ce produit test. Cette spec reprend ce qui a marché, et chaque correction de Raji.

## 2. Décisions

### 2.1 Décisions de Raji (figées)

| Sujet | Décision | Source |
|---|---|---|
| Cadence | **une fiche tous les 2 jours** | chat du 2026-10-06 |
| Mise en ligne | **publication directe**, sauf si le contrôle HALAL du robot échoue (§ 5.5) : la fiche reste alors en brouillon, avec une alerte | option B |
| Prix | **prix de l'article seul sur AliExpress × 3**, arrondi au ,99 au-dessus, **aucun prix barré** sur la variante créée, **aucune limite** de prix | options A puis « pas de limite » |
| Livraison | jamais mentionnée dans **ce que le robot écrit** (description, méta, images, textes alternatifs). L'expédition passe par l'agent de Raji (Dianxiaomi). Le robot ne contrôle pas le délai AliExpress. | chat |
| Galerie | 1 **packshot généré** (le sac seul, de 3/4 face, fond blanc pur, sans chat, sans texte, sans décor), puis le gabarit d'infographies dans l'**ordre fixe** du § 5.3. La 2e image est toujours « Fini la lutte avant le vétérinaire ». On peut ajouter des infographies si le produit a de vraies caractéristiques en plus (« 8, tu as le droit »). | chat |
| Règle « 10 images » | **ne s'applique pas à le-sac-chat.** Ce store suit son gabarit de 7 images et plus (« exactement le même design que les autres fiches »). | confirmé par Raji le 2026-10-06 (« oui c'est bien ça ») |
| Gabarit Shopify (D1) | **gabarit propre réservé aux fiches du robot** : les fiches existantes ne changent pas | option a, 2026-10-06 |
| Le chat des images | réaliste, **petit et fin comme le chat du gabarit**, corps entier et cohérent, rien ne traverse le filet | chat, 2 corrections |
| Corrections d'images | seulement l'image en défaut. **1 essai, un 2e si le défaut est évident.** Un défaut **esthétique** vu seulement au zoom (texture du tissu ou du pelage) n'est **pas** corrigé : il est noté dans le rapport. Exception : un défaut HALAL, même vu au zoom, se traite toujours (§ 5.3). | « c'est trop long » |
| Avis | méthode de Raji : import Judge.me depuis le lien AliExpress, puis suppression des avis **sous 4 étoiles** et de ceux qui **ne parlent pas de chat**. Un avis qui ne cite aucun animal reste. Raji a choisi la suppression sous 4 étoiles en connaissant le risque (directive Omnibus). | choix B + « chat ou rien » |
| Dernière étape | **demande d'indexation Google** de la page | chat |
| Architecture | **option A** : une tâche de plus dans le robot google | chat |

### 2.2 Décisions ouvertes, à trancher par Raji avant le premier run autonome

**D1 — Ce que le gabarit Shopify affiche autour de la fiche. Tranchée le 2026-10-06 : option a.** Le contexte est gardé ci-dessous pour mémoire.

Le robot ne contrôle que ce qu'il produit. Or le gabarit de page (`transport-extensible`, comme toutes les fiches du store) affiche **sur chaque fiche** des blocs qui ratent le gate HALAL. Ils sont vus sur la fiche test en ligne :
- compte à rebours « OFFRE DE BIENVENUE / OFFRE DU MOMENT » qui se relance toutes les 23 h ;
- « Stock limité » écrit en dur, alors que le robot crée la fiche sans suivi de stock ;
- statistiques « 100 % / 90 % / 80 % / 90 % » attribuées aux clients, sans source ;
- liste d'avantages commune (« Votre chat reste attaché, même à l'ouverture »), FAQ et points clés communs, faux pour certains sacs (zips auto-bloquants, laisse intérieure, armature rigide, tapis lavable) ;
- prix barré du spray dans le « Kit Premier Voyage » (24,99 € → 19,99 €) ;
- deux garanties contradictoires (« 2 ans » et « à vie ») ;
- bloc « Expéditions et retours » (5 à 15 jours ouvrés), et la bannière globale « TOUT À -20 % CET ÉTÉ ».

Options :
- **a. Gabarit propre réservé aux fiches du robot** *(recommandé)*. Nouveau `templates/product.fiche-robot.json`, copie de `transport-extensible` sans les blocs à risque. Les fiches existantes ne changent pas. La bannière globale reste un sujet à part (§ 11).
- **b. Nettoyer `transport-extensible`** : touche aussi les fiches existantes qui l'utilisent.
- **c. Exception assumée** : publication avec le gabarit actuel, contre la règle « critère HALAL raté = brouillon ».

**Retenu : a.** Le gabarit `templates/product.fiche-robot.json` part de `transport-extensible`, sans les blocs suivants :
- le compte à rebours ;
- « Stock limité » ;
- les stats sans source ;
- la liste d'avantages, la FAQ et les points clés communs ;
- le prix barré du kit.

Il garde une seule garantie, la vraie. Toute fiche du robot l'utilise. Tant qu'il n'existe pas, le robot crée ses fiches en **brouillon**.

**D2 — Comment les avis importés sont présentés.**

L'importeur Judge.me, tel qu'utilisé le 2026-10-06, présente les avis autrement qu'ils sont réellement :
- il **invente des noms complets** à consonance française (« Alexandrine Michel »), alors qu'AliExpress n'affiche que des noms masqués ;
- il met la **date de l'import** à la place de la date d'origine ;
- le badge de provenance (« avis collecté d'un autre fournisseur ») est **désactivé**.

Le vault range cette forme parmi les faux avis : la recette carrousel, § « Gate sur les avis », impose le nom masqué d'origine et la vraie date.

Options :
- **a. Garder la méthode telle quelle** (exception assumée).
- **b. Régler l'importeur** *(recommandé si l'app le permet)* : garder le nom masqué et la date d'origine, et activer le badge de provenance avec un texte sans « fournisseur », par exemple « Avis collecté sur une autre plateforme ».
- **c. Import CSV** depuis `_Scripts/avis_aliexpress.mjs` (avis bruts, rien de réécrit), si l'importeur ne permet pas b.

## 3. Architecture — une tâche de plus dans le robot google

### 3.1 Ce qui existe déjà

- `launchd` (`com.lesacchat.robot-google`) lance `~/.claude/lesacchat/robot-google.sh` toutes les 30 min et 5 fois par jour. La section 2 du script remplit `$TACHES`. Une session Claude unique s'ouvre (cwd Ecom Brain), reçoit la consigne `PROMPT` et enchaîne les tâches.
- Réparé le 2026-10-06 (déployé 18h13) : verrou posé après le contrôle du CLI, session reconnue par `claude --add-dir ~/.claude/lesacchat` (le verrou porte enfin `pid=`), lancement raté sans blocage de 5 h.
- **Déployer** : la source est `Obsidian Google/_Scripts/robot-google.sh`. **Attention : toute écriture dans cette source part en production à la prochaine session du vault Google**, car `sync-git.sh refresh_robot` la copie sans contrôle de syntaxe. Méthode :
  1. préparer le bloc dans une copie de travail ;
  2. l'écrire dans la source en une seule fois ;
  3. lancer aussitôt `sh "Obsidian Google/_Scripts/deploie-robot.sh"` (contrôle `sh -n`, diff, sauvegarde `.avant-*`).

### 3.2 Ce qu'on ajoute au robot

**Historique : la seule preuve qu'une fiche est faite.** Fichier `~/.claude/lesacchat/fiches-historique.txt`, une ligne par fiche **créée**, brouillon compris :

```
<AAAA-MM-JJ> <handle> <id_aliexpress> etat=<complet|brouillon|avis-KO|inacheve>
```

Règles de la ligne :
- la ligne `etat=inacheve` s'écrit dès la création Shopify (étape 9) ;
- elle passe à `complet` seulement après la publication, les avis et l'indexation (étape 13) ;
- **amorçage** avant le premier run : `2026-10-06 valise-de-transport-a-roulettes-pour-chat 1005007635558390 etat=complet`.

**Détection** : un bloc inséré dans la section 2, entre 2c (fin l. 536) et 2d (l. 538). La tâche est due dans trois cas :
1. **date la plus récente du fichier ≥ 2 jours.** Seules comptent les lignes au format AAAA-MM-JJ, comme dans la boucle D1 de 2c : une ligne vide ou un commentaire ne doit jamais rendre la tâche due tous les jours ;
2. **une ligne porte `etat=inacheve` ou `etat=avis-KO`.** La session reprend alors cette fiche à l'étape manquante, sans en créer une nouvelle ;
3. **un produit Shopify porte `sourcing.aliexpress_ref` sans ligne d'historique.** La section 2 ajoute `<createdAt> <handle> <id> etat=inacheve` (rattrapage).

**Témoin `fiche-produit-<jour>.txt`** :
- posé en fin de passe pour un **blocage durable** (captcha, aucun candidat, contrôle HALAL raté) : on réessaie le lendemain ;
- **pas** posé pour un **blocage passager** (écran verrouillé, Raji au clavier, ChatGPT sans fenêtre) : la tâche revient au réveil suivant.

Ces trois conditions passagères se vérifient **avant** les étapes 1 à 7, pour ne pas consommer Ubersuggest et AliExpress pour rien.

**Ordre d'exécution** : `article backlink-paye fiche-produit pinterest instagram correction`. L'ordre doit être écrit partout où la consigne le décrit :
- dans `$TACHES` ;
- la section `FICHE-PRODUIT -> …` s'insère dans `PROMPT` entre BACKLINK-PAYE et PINTEREST ;
- les lignes 544, 677, 679 et 733 deviennent « article -> backlink -> fiche -> Pinterest -> Instagram -> correction ».

**Quota d'indexation.** La ligne 735 de la consigne et le § 2 de la recette correction deviennent : « au plus 10 demandes par session, moins celles déjà faites dans la session (article du jour, fiche) ». Les jours de fiche, cela fait 8 demandes pour la correction.

**Mode dégradé** (`claude -p`) : la tâche en est **retirée**, comme Instagram. Il faut regarder les images et piloter l'app ChatGPT.

**Budget de temps** : environ 45 à 60 min par fiche (mesuré le 2026-10-06). Le verrou de 300 min reste suffisant.

### 3.3 La recette, source unique de la méthode

La recette `Niches/le-sac-chat/Recette — fiche produit automatique (robot).md` porte les § 4 à 6. Elle renvoie :
- à la recette carrousel (`03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Design_et_UX/Recette carrousel produit (img2img ChatGPT)`), pour ses § 0 (produit identique), § 4 (QC), § 13 (jamais d'extérieur), § 14 (objets du décor) et § 15 (animal) ;
- au gabarit `Niches/le-sac-chat/gabarit-pack-6/`.

**Exception écrite à trois endroits** (cette recette, le § 13 de la recette carrousel, la mémoire `carrousel-produit-regles-fixes`) :

> « le-sac-chat suit gabarit-pack-6 : packshot et cases du gabarit, même salon, coloris choisi par le robot, un seul exemplaire du sac, aucune question à Raji. Le contrôle des 10 images, les décors neufs par produit et la question du nombre d'exemplaires ne s'appliquent pas à cette niche. »

Sans cette exception, la session du robot, ouverte dans Ecom Brain avec sa mémoire, produirait 10 images ou s'arrêterait pour attendre Raji.

## 4. La chaîne, étape par étape

| # | Étape | Comment | Existe ? |
|---|---|---|---|
| 0 | **Conditions passagères** | écran déverrouillé, HIDIdleTime ≥ 30 s, ChatGPT avec une fenêtre. Sinon : report, sans témoin. | à écrire |
| 1 | **Type de sac** | `match_keywords` / `keyword_suggestions` sur « sac transport chat » (fr, `locId` 2250). On retient un modificateur demandé qu'aucun **titre de produit ni collection** ne porte déjà. Un article de blog informatif ne bloque pas : la fiche prend l'intention d'achat, l'article renverra vers elle. | MCP ok |
| 2 | **Candidats AliExpress** | `fr.aliexpress.com/w/wholesale-<requête>.html?SortType=total_tranpro_desc`, cookie `aep_usuc_f=site=fra&c_tp=EUR&region=FR&b_locale=fr_FR`. Filtre par défaut : note ≥ 4,8, ≥ 50 ventes, un vrai sac pour chat (pas un siège auto pour chien), aucun logo ni lettrage visible sur le sac. | prototype `ae_search.mjs` |
| 3 | **Anti-doublon** | 1) ID AliExpress absent de l'historique et des `sourcing.aliexpress_ref` ; 2) **comparaison visuelle** avec les packshots du catalogue (`products.json`). C'est ce contrôle qui a écarté, le 2026-10-06, un sac quasi identique à « Sac de transport robuste pour chat ». | à construire |
| 4 | **Fiche fournisseur** | `node _Scripts/dl_product_images.mjs <url> Niches/le-sac-chat/refs/ae-<id>`. Lecture du prix **par coloris** sur la page. Une page « punish » (captcha) ou une `fiche.json` sans specs ni variantes donne un code de sortie ≠ 0, traité comme « captcha ». | script ok, détection punish à ajouter, prix par coloris en prototype `ae_info.mjs` |
| 5 | **Coloris et prix** | un coloris = une fiche (règle du store). Prix = prix du coloris × 3, arrondi au ,99 au-dessus (63,39 € donne 190,99 €). Aucun `compareAtPrice`. | à construire (fonction pure, testée) |
| 6 | **Nom SEO** | `keyword_suggestions` puis `serp_analysis` sur 2-3 finalistes. On garde une SERP marchande sans URL du site. Titre `<Type> <attribut> pour chat`, ≤ 46 car. (le thème ajoute « - Le Sac Chat »). Handle = slug translittéré (`à` → `a`, jamais supprimé). | MCP ok |
| 7 | **Description** | structure du store : `h2`, `p` (~80 mots, 1-2 `strong`), `h3` + `p`, `h3 Caractéristiques` + `ul` « **Libellé :** valeur », `p` avec 2 liens vers des URL finales (une fiche sœur, une collection), vérifiés en HTTP 200. Méta 120-155 car., avec accents. | modèle : `fiches-auto/valise…/description.html` |
| 8 | **Photos** | brief `PROMPT-CODEX.md` dans `Niches/le-sac-chat/fiches-auto/<handle>/`. Les photos fournisseur **du coloris vendu** sont jointes à chaque génération. Envoi par **une ligne** dans un chat neuf (§ 5.3), puis contrôle par Claude (§ 5.3). | prototype éprouvé le 2026-10-06 |
| 9 | **Création Shopify en brouillon** | `productCreate` (statut DRAFT) avec les médias en `stagedUploads`. Puis la variante (prix, `taxable:false`, `tracked:false`), les collections (« tous-nos-sacs » + celle de la famille), les métachamps (`mm-google-shopping.custom_product`, `sourcing.aliexpress_ref`, `sourcing.aliexpress_coloris`) et le gabarit `fiche-robot` (D1). Ligne d'historique `etat=inacheve`. | prototype `creer_fiche.py` |
| 10 | **Avis** | Chrome du robot (port 9444), page `admin.shopify.com/store/lechatofficiel-2/apps/aliexpress-review-importer/extensions/aliexpress_review_importer/reviews`, bouton « Importer des avis » (« Import reviews » en anglais). Saisir l'**ID numérique** du produit (la recherche par titre échoue avant la synchro) puis cocher « Entrer l'URL AliExpress ». Le script **règle puis relit** « Nombre d'avis à importer » = 15 et « Traduction » = French. Présentation selon D2. Puis lister les avis du produit (note, texte, uuid) et supprimer ceux du § 5.4. Contrôle : `reviews.rating` et `reviews.rating_count`. **À vérifier au premier run :** l'import marche sur un produit en DRAFT. Sinon, faire l'étape 10 juste après l'étape 12 (repli du § 6). | prototypes `c3.js`, `c9.js`, `d2.js` |
| 11 | **Contrôle HALAL (§ 5.5)** | verdict écrit dans `fiches-auto/<handle>/controle-halal.json`. Sans verdict GO, l'étape 12 refuse de tourner. | à construire |
| 12 | **Mise en ligne** | `productUpdate(status: ACTIVE)` **puis** `publishablePublish` sur les 5 canaux. Ensuite : vérification de `resourcePublications`, HEAD 200 sur la page, badge `data-average-rating` présent. | prototype `mise_en_ligne.py` |
| 13 | **Indexation** | `node ~/.claude/lesacchat/correction-outils/gsc-indexer.mjs <dossier> <url>`. Quota dépassé : ligne `A_FAIRE indexer https://le-sac-chat.com/products/<handle>` insérée en tête de `correction-file.txt`, et type `indexer` ajouté à la recette correction (« demander l'indexation seulement, ne rien modifier »). | script ok |
| 14 | **Rapport** | historique `etat=complet`, témoin du jour, entrée au Journal et au DASHBOARD. Contenu : lien de la fiche, **lien AliExpress + coloris** (pour l'agent de Raji), prix, nombre d'images et d'avis, **défauts esthétiques vus au zoom et non corrigés**. | à écrire dans la consigne |

## 5. Règles de contenu

### 5.1 Vérité (gate HALAL)

- **Ce qui s'affiche vient de la fiche fournisseur ou d'une image du fournisseur :**
  - dimensions, toujours de la fiche ;
  - charge, arrondie vers le bas : 35 lbs devient « jusqu'à 15 kg » ;
  - matière et fonctions.

  Une valeur absente est **omise**, jamais remplacée par « non précisé ».
- **Le sac de chaque image est celui des photos fournisseur du coloris vendu,** packshot compris : forme, couleur, poches, fermetures, roulettes. Aucun élément ajouté.
- **Aucun chiffre, avis ou témoignage inventé :**
  - pas de prix barré ;
  - pas d'urgence ;
  - **aucune slide de témoignage**, ni « Camille » ni une autre. Pas de carte d'avis, d'étoiles, de citation ni de prénom, même tirés d'un avis importé.
- **Un texte du gabarit faux pour ce sac est remplacé** par une vraie caractéristique, avec la même typographie :
  - « Attache harnais intégrée » seulement si le sac a une attache ;
  - « Lavable en machine » seulement si c'est écrit chez le fournisseur.
- **Mots interdits partout :** « fournisseur », « fabricant », « Chine », « dropshipping », « garantie légale », livraison, délai. Aucun bloc du type « ce que cette fiche ne dit pas encore ».

### 5.2 Texte

Accents en NFC, apostrophe typographique, aucun tiret long, aucun « pas X, c'est Y », aucune phrase qui nomme une déception pour rassurer ensuite.

### 5.3 Images

- **Galerie, dans cet ordre :**
  1. packshot ;
  2. « Fini la lutte avant le vétérinaire » ;
  3. dimensions (cotes du fournisseur uniquement) ;
  4. case « harnais » ;
  5. « Air frais constant » ;
  6. case « coussin » ;
  7. décor de l'ancienne case « témoignage », avec une vraie caractéristique.

  Une vraie caractéristique prend la case du texte faux qu'elle remplace. Infographies en plus si le produit en justifie.
- **Gabarit :** `Niches/le-sac-chat/gabarit-pack-6/`. Même salon crème, même typo (serif, filet corail), même chat. Seul le sac change.
- **Chat :**
  - réaliste, petit, fin, comme le modèle (un modèle joint à chaque demande où il apparaît) ;
  - un seul corps continu : si la tête sort, le corps se voit derrière le filet, ou un rideau baissé le cache ;
  - rien ne traverse les mailles.
- **HALAL :**
  - aucune femme, aucun visage d'homme ;
  - une main seule (manche beige) autorisée ;
  - aucun extérieur visible ;
  - aucun logo ni lettrage ;
  - aucun personnage, même dessiné, dans un cadre, une figurine ou une sculpture ;
  - aucune bouteille d'alcool.

  **Ces défauts se traitent même s'ils ne se voient qu'au zoom** : retouche locale, sinon image retirée, sinon fiche en brouillon.
- **Défauts esthétiques** (texture du tissu ou du pelage vue seulement au zoom) : pas de correction, une ligne dans le rapport.
- **Envoi à Codex** (`_Scripts/codex_envoyer.sh`) :
  - le **brief** part dans un **chat neuf** (un produit = un chat) ;
  - une **correction** part dans le **même fil** (mode « suite »). Elle est écrite dans un fichier qui nomme le défaut exact, l'image à refaire et **les fichiers à ne plus toucher** ;
  - tout part en **une seule ligne** qui pointe vers le fichier. Le 2026-10-06, une consigne longue sur plusieurs lignes est restée bloquée dans le champ de saisie ;
  - **preuve d'envoi** : la ligne exacte apparaît, par `grep -F` et sans charger le fichier, dans le plus récent des `~/.codex/sessions/AAAA/MM/JJ/rollout-*.jsonl` (plus de 250 Mo par fichier). Sans preuve : un nouvel essai, puis report.
- **Contrôle de fin :**
  - `md5` sans doublon ;
  - 1254 × 1254 ;
  - chaque fichier montre ce que son nom annonce ;
  - ordre et cases conformes ;
  - fidélité du sac ;
  - grille HALAL ci-dessus.

### 5.4 Avis

- **Gardés :** 4 ou 5 étoiles **et** (le chat est cité, ou aucun animal n'est cité).
- **Supprimés :** les autres. Cas typiques : chien, chiot, chihuahua, « maltaise », « animaux » ou « animaux de compagnie » en général, un chat cité avec un autre animal, un avis qui parle d'une autre taille ou d'une autre variante.
- **Avis qui dit que le produit reçu ne correspond pas aux cotes :** il n'est **pas** supprimé en silence. Le contrôle HALAL échoue, la fiche reste en brouillon, et Raji reçoit le texte de l'avis. On revérifie les cotes sur les images fournisseur avant de publier.
- Claude lit chaque texte avant de supprimer. Une liste de mots ne sert que de premier filtre.

### 5.5 Contrôle HALAL (étape 11)

`controle-halal.json` porte un verdict `GO` ou `STOP`, avec la liste des points vérifiés :
1. chaque valeur du titre, de la méta, de la description et des textes d'images se retrouve dans `fiche.json` ou sur une image fournisseur ;
2. aucun mot interdit (§ 5.1), aucune tournure interdite (§ 5.2) ;
3. les 3 questions de relecture du SHIP GATE (`00_CERVEAU_MERE/05_SHIP GATE`, l. 22) passent ;
4. les images tiennent le § 5.3, fidélité du sac comprise ;
5. les avis restants tiennent le § 5.4 ;
6. la page rendue (aperçu de la fiche en brouillon) ne contient aucun bloc interdit par la décision D1.

Un seul point raté donne `STOP` : la fiche reste en brouillon, avec une alerte qui donne la raison.

## 6. Échecs et reprises

| Situation | Réaction |
|---|---|
| Écran verrouillé, Raji au clavier (HIDIdleTime < 30 s), ChatGPT sans fenêtre | report au réveil suivant, **sans témoin**. Rien n'est consommé : vérifié à l'étape 0. |
| Aucun candidat AliExpress valable, ou doublon partout | rien n'est créé. Rapport avec les raisons, témoin posé : un autre modificateur sera essayé le lendemain. |
| Captcha AliExpress (page « punish ») | arrêt de l'étape, rapport, témoin posé. Pas d'essai en boucle. |
| Codex ne livre pas une image après 1 essai (2 si le défaut est évident) | **packshot (1) et « Fini la lutte » (2) ne se retirent jamais** : s'ils manquent, brouillon + alerte. Une image 3 et suivantes est retirée si la galerie reste cohérente, sinon brouillon + alerte. |
| Contrôle HALAL `STOP` | brouillon + alerte, avec la raison. Ligne d'historique `etat=brouillon`. |
| Interruption après la création (session fermée au bout de 300 min, crash) | la ligne `etat=inacheve` rend la tâche due au réveil suivant. La session reprend la fiche à l'étape manquante (avis, contrôle, mise en ligne, indexation). |
| Tri des avis raté ou interrompu, fiche déjà en ligne (repli de l'étape 10) | `productUpdate(status: DRAFT)` + alerte, ligne `etat=avis-KO`. |
| Judge.me ne trouve pas le produit | ligne `etat=avis-KO`. La tâche revient au réveil suivant, pour **l'import des avis seulement**, sans nouvelle fiche. |
| Écriture Shopify refusée (permission, API) | arrêt et rapport. La fiche reste en brouillon ou n'existe pas : rien en ligne à moitié. |
| Quota d'indexation dépassé | ligne `A_FAIRE indexer <url>` en tête de `correction-file.txt`. |

## 7. Ce qui est à construire

Code dans `_Scripts/` d'Ecom Brain, avec ses tests (règle CLAUDE.md : TDD pour `_Scripts/`). Chaque script accepte `--dry-run`.

| Composant | Rôle | Interface |
|---|---|---|
| `lsc_ae_recherche.mjs` | recherche triée par ventes, région FR, détection « punish » | `<requête> <sortie.json>` : liste `{id, titre, prix, ventes, note, image}` |
| `lsc_ae_coloris.mjs` | prix et stock par coloris d'une fiche, détection « punish » | `<id> <sortie.json>` |
| `dl_product_images.mjs` (existant) | ajouter : code ≠ 0 sur « punish » ou `fiche.json` vide | inchangée |
| `lsc_doublons.py` | registre + similarité visuelle (hash perceptuel) avec les packshots du catalogue | `<image_candidat>` : `{doublon, proche, score}` |
| `lsc_prix.py` | × 3, arrondi au ,99 au-dessus | fonction pure, testée |
| `lsc_shopify.py` | `creer` (DRAFT complet), `controler` (lit `controle-halal.json`), `publier` (refuse sans GO : ACTIVE puis 5 canaux, puis vérification), `brouillon` | `creer <dossier>` / `publier <id>` / `brouillon <id>` |
| `codex_envoyer.sh` | modes `neuf` et `suite`, une ligne, preuve d'envoi, contrôles de l'étape 0 | `neuf <fichier>` / `suite <fichier>` : code 0 = reçu |
| `lsc_judgeme.mjs` | import par ID + URL (Chrome 9444, `lechatofficiel-2`, champs réglés puis relus), liste (note, texte, uuid), suppression par uuid | `importer <id> <url_ae>` / `lister <handle>` / `supprimer <uuid…>` |
| Gabarit `templates/product.fiche-robot.json` | copie de `transport-extensible` sans les blocs de D1 ; écrit dans le thème publié par l'API Admin (`themeFilesUpsert`), après une copie de sauvegarde ; relu sur la page rendue d'une fiche brouillon | prérequis du premier run |
| Recette robot + exceptions | § 3.3 | — |
| Bloc robot | § 3.2, déployé selon le § 3.1 | — |

Prototypes du 2026-10-06, conservés comme référence : `Niches/le-sac-chat/fiches-auto/valise-de-transport-a-roulettes-pour-chat/prototypes/`. On y trouve `creer_fiche.py`, `mise_en_ligne.py`, `gql.py`, `ae_search.mjs`, `ae_info.mjs`, `pw.mjs`, ainsi que `c3.js` (import), `c9.js` (liste) et `d2.js` (suppression), et les scripts d'envoi Codex.

Le dossier `final/` porte la galerie dans l'ordre fixe. Il a été renommé le 2026-10-06.

## 8. Permissions

Ce qu'on sait :
- Le 2026-10-06, le mode auto a refusé la création Shopify, puis le déploiement du robot. Les commandes refusées étaient lancées depuis un dossier temporaire, hors de toute règle.
- Les règles d'Ecom Brain couvrent déjà `python3 _Scripts/*`, `node _Scripts/*` et `osascript:*`.
- Les sessions du robot lancent déjà `gsc-indexer.mjs` sans refus.

Donc :
1. la recette impose la **forme exacte** de chaque commande : chemin relatif depuis Ecom Brain, sans `cd … &&` ;
2. chaque script est essayé en `--dry-run` depuis une session du robot ;
3. une règle ne s'ajoute que pour un refus constaté. On attend `Bash(sh _Scripts/codex_envoyer.sh:*)`. Raji la valide.

## 9. Ce qui reste à Raji

- **Avant le premier run autonome :** trancher D2, puis valider les règles de permission manquantes. D1 et l'exception « 10 images » sont tranchées.
- **À chaque fiche :** la relier chez son agent (Dianxiaomi). Le rapport donne le lien AliExpress et le coloris.
- **S'il le souhaite :** un coup d'œil à la fiche en ligne. Une correction porte sur l'élément signalé seulement.

## 10. Risques connus

**Toutes les fiches du store**, hors de cette tâche :
- prix barré permanent × 1,25 sur 75 des 79 variantes du catalogue (la variante créée par le robot n'en a pas) ;
- slide « Camille » sur 60 fiches.

**Fragilités techniques :**
- pilotage de l'app ChatGPT (focus, fenêtre, envoi) ;
- lenteur de Codex quand il s'auto-corrige ;
- quota Ubersuggest (100 rapports par jour, partagé avec le blog et la correction) ;
- délai de synchro des produits dans Judge.me ;
- `sync-git.sh`, qui déploie la source sans contrôle de syntaxe (§ 3.1).

## 11. Hors périmètre

- Remettre le robot en arrière-plan (session `screen`), demande de Raji du 2026-10-02, écrasée le 2026-10-04 : chantier séparé.
- La bannière globale « -20 % CET ÉTÉ » et les gabarits des fiches existantes, sauf si D1 retient l'option b.

## 12. Vérification

1. **Tests unitaires** des fonctions pures : prix, doublons, détection de l'historique (dates, états, rattrapage), construction des requêtes Shopify, verdict HALAL. Puis chaque script en `--dry-run`, depuis une session du robot (§ 8).
2. **Premier run supervisé :** le robot fait une fiche pendant que Raji regarde. Contrôles :
   - `controle-halal.json` = GO, point par point ;
   - aucun bloc D1 sur la page ;
   - avis conformes à D2 et au § 5.4 ;
   - statut ACTIVE, 5 canaux, page 200 ;
   - galerie dans l'ordre et fidèle ;
   - prix ;
   - indexation demandée ;
   - historique `complet`.
3. **Ensuite seulement**, cadence autonome tous les 2 jours. Les quatre premières fiches sont relues dans le rapport.
