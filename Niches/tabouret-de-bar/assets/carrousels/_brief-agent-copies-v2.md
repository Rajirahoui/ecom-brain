# Brief — l'image 1 des COPIES de fiches « Le Tabouret de Bar », pour un groupe de copies

Tu mets en ligne le carrousel v2 de plusieurs copies de fiches produits de la boutique Shopify « Le Tabouret de Bar ». Raji a demandé la génération automatique de tous les carrousels : tu n'as aucune question à lui poser. Décide selon ce brief et note tes décisions.

## 0. Ce qu'est une copie

Une copie est une seconde fiche du même tabouret, rangée dans une autre collection (registre `Niches/tabouret-de-bar/fiches-produits/_copies.md`, une fiche JSON par copie dans `fiches-produits/copies/`). Règle de Raji (16-11) : **la copie garde le carrousel de son original et ne change QUE l'image 1.** Même mise en page (deux tabourets côte à côte devant l'îlot ou le meuble du décor), mais un AUTRE décor de la rotation. Les images 2 à 12, carte d'avis comprise, sont celles de l'original, telles qu'elles sont en ligne.

Tes copies, avec leur décor déjà attribué, sont les lignes de ton groupe dans `/private/tmp/claude-501/-Users-redle-Desktop-Ecom-Brain/d6f86e86-f8d4-4578-bb6c-e27e1ccaca76/scratchpad/lot/copies.tsv`. Colonnes : n, groupe, original, décor de l'original, copie, handle de la copie, gid de la copie, décor de la copie. Ne change pas les décors attribués.

## 1. Lis d'abord

1. Le brief des originaux, pour les règles d'image (§ 3 et § 5 surtout) : `/private/tmp/claude-501/-Users-redle-Desktop-Ecom-Brain/d6f86e86-f8d4-4578-bb6c-e27e1ccaca76/scratchpad/lot/BRIEF-carrousel-v2.md`.
2. Pour chaque original de ton groupe, son dossier `Niches/tabouret-de-bar/assets/carrousels/<original>-v2/` :
   - `README.md` (références, décisions, défauts) ;
   - `01-*.png`, l'image 1 de l'original : la mise en page à reprendre ;
   - `prompts/01-*.txt`, le prompt de l'image 1 : tu ne changes que le bloc DÉCOR et le cadrage ;
   - `refs/` et `_travail/generer_codex.sh` : les références jointes pour l'image 1.
3. Le texte de chaque décor (bloc anglais) : `Niches/tabouret-de-bar/Décors — bibliothèque (d'après Maison Pavane).md`. La table d'attribution, en bas, montre les images 1 qui ont déjà servi ce décor : la tienne doit s'en distinguer (autre angle de caméra, autres objets sur le plan).

## 2. Pour chaque copie de ton groupe, dans l'ordre

1. **Prompt** : le prompt 01 de l'original ; remplace le bloc DÉCOR par celui du décor de la copie, en gardant les ajouts fixes :
   - « one white French wall socket (round, with two round holes, European style) » ;
   - deux objets au plus sur le plan ;
   - aucune nourriture.
   
   Si le décor n'a pas d'îlot, adapte la composition au meuble (table haute, comptoir), comme le gris avec D4. Écris-le dans `<scratchpad lot>/copies/<copie>/01.txt`.
2. **Génération** : Codex seul, avec les références de l'image 1 de l'original. Prends le script `assets/carrousels/tabouret-transparent-pieds-chromes-66-cm-v2/_travail/generer_codex.sh` : il travaille en chemins absolus, avec les sorties dans le scratchpad, à cause de la synchro git. Fais-en une version pour les copies, dans ton dossier `<scratchpad lot>/copies/` : une file au plus par copie, deux copies en parallèle au plus. Garde-temps de 7 min, une relance.
   - Si Codex répond « usage limit » : arrête-toi et rapporte où tu en es.
   - Ne passe jamais au web.
3. **Contrôle de l'image** (brief des originaux, § 5) : regarde-la, zoome sur la prise et sur le produit.
   - Le produit doit être fidèle à l'original : forme, couleur, matière, pieds, accoudoirs, repose-pieds. Compare-le à l'image 1 de l'original.
   - Deux tabourets entiers, environ 60 % de la largeur.
   - Décor habillé. Aucun dehors, aucune personne, aucun texte ni logo, aucune nourriture.
   - Prise française. Si deux essais ratent la prise, remplace-la en PIL par une prise française d'une autre image, comme le fait `prise_francaise.py` dans les `_travail/` des originaux. Pour les petites marques, utilise `prise_nettoyage.py`.
   - Refais l'image au plus 2 fois, en corrigeant le prompt.
4. **Texte alternatif de l'image 1** : sur le modèle de l'alt 1 de l'original. Décris les deux tabourets (matière, couleur) et le décor de la copie. Si le titre de la copie dit « chaise de bar », écris « Deux chaises de bar… ». Pas de bourrage de mots-clés.
5. **Mise en ligne** : `python3 /private/tmp/claude-501/-Users-redle-Desktop-Ecom-Brain/d6f86e86-f8d4-4578-bb6c-e27e1ccaca76/scratchpad/lot/copie_monter.py <n> <image1.png> "<alt 1>"`. Le script :
   - s'arrête si la copie a déjà 12 médias créés aujourd'hui (le PC Windows travaille aussi sur ce lot ; dans ce cas, n'insiste pas et note-le) ;
   - sauvegarde les médias actuels ;
   - reprend les images 2 à 12 et leurs textes alternatifs sur l'original en ligne ;
   - convertit l'image 1 en JPEG qualité 86, envoie, attend que tout soit prêt, retire les anciennes et vérifie par l'API Admin.
   
   Il finit par « VÉRIFIÉ » si tout va bien. Tu peux d'abord le lancer avec `--a-blanc` pour voir ce qu'il prépare.
6. **Dans le vault**, après la mise en ligne : copie l'image et son prompt dans `Niches/tabouret-de-bar/assets/carrousels/<original>-v2/copies/<copie>-01.png` et `…/<copie>-01.txt`. Mets à jour `…/<original>-v2/copies/README.md`, une ligne par copie :

   | Copie | Décor | Essais | Contrôle | En ligne |
   |---|---|---|---|---|

   Ne touche pas aux fiches JSON des copies ni à celle de l'original.

## 3. Interdits

- Ne touche pas au thème, aux prix, aux textes, ni à d'autres produits que tes copies. Ne modifie jamais l'original.
- Ne touche pas aux fichiers partagés : table des décors, `_production-v2.md`, `📜 Journal sessions.md`, `🗂️ DASHBOARD.md`, la mémoire. C'est l'agent principal qui les met à jour.
- Pas de git (la synchro est automatique). Ne lance pas d'autres agents. Aucun identifiant ni secret dans le vault.
- Réseau : le Mac est derrière un pare-feu Fortinet qui intercepte le site public (`curl` sur le-tabouret-de-bar.com échoue). Ne vérifie que par l'API Admin : `copie_monter.py` le fait.
- Si l'API Shopify répond 401, renouvelle le jeton : `SHOPIFY_ENV_FILE=~/.shopify-tabouret.env /Users/redle/Desktop/Ecom\ Brain/_Scripts/shopify_token.sh`.

## 4. Rapport final (ta dernière réponse, en français, court)

Une ligne par copie : n, copie, décor, essais (et pourquoi refaite), retouche PIL éventuelle, « VÉRIFIÉ » ou l'étape où ça a bloqué. Puis les défauts connus qui restent, le moteur, et si un quota a été touché.
