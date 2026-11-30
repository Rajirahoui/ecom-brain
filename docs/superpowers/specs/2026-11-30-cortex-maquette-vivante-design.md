# Cortex : maquette vivante du store, calque d'un concurrent, reformulation, Claude Code par défaut, titre /app

Spec du 2026-11-30. Repo : `ecom-cockpit`, base `origin/main` (39445b0). La branche `main` locale du clone `~/Documents/ecom-cockpit` est périmée (89a0a16) : partir d'`origin/main` dans un worktree `~/Dev/cortex-chantiers/<nom>`.
Maquette de référence : canvas https://claude.ai/artifact/43RTy34d8Fj2DRRxGphUQp, rangée « Maquette du store (30/11) » : `MaquetteVivanteA` (retenue), `MaquetteVivanteAMobile`, `MaquetteVivanteB` (écartée).

## 1. Intention

Raji n'aime pas la carte actuelle de la maquette du store : 5 pages figées, 10 captures webp dans un onglet (`GalerieMaquette.tsx`). Il veut voir la maquette comme il voit nos maquettes dans Claude Design : une toile avec **autant de planches que le store en demande**, où l'on clique dans une planche (menu, tiroir panier, galerie) et où l'on commente planche par planche. Une fois la maquette validée, le Mac code le store en `.liquid` (thème non publié, produits en DRAFT), comme pour Chateliers et Calinuage, et Cortex donne un aperçu.

Il veut aussi pouvoir **partir d'un concurrent qui convertit** : refaire le même site, avec le même angle marketing, le même argumentaire, la même mise en page et la même mise en scène des images. Il faut, dans la même passe, deux améliorations de l'Assistant et un nouveau titre pour la page /app.

## 2. Décisions de Raji (30/11, cochées)

| Sujet | Décision |
|---|---|
| Où voir la maquette | Dans Cortex, vivante (option A). Pas de canvas claude.ai : `claude -p` 2.1.169 n'a pas l'outil Artifact. |
| Nombre de planches | Pas de limite à 5 : toutes les planches du store, rangées par groupe, comme notre canvas. |
| Calquer un concurrent | Oui : même structure, même angle, même argumentaire, mêmes mises en scène d'images. Voir § 6 pour la limite. |
| Reformuler un message | Clic droit sur Envoyer (appui long au téléphone) : 3 versions au choix. Celle qu'on tape remplace le texte, sans l'envoyer. |
| Modèle de la reformulation | Le modèle choisi dans l'Assistant pour la conversation. |
| Modèle par défaut | Quand le Claude Code du Mac est connecté, il est choisi par défaut. |
| Titre /app | Variante C : « L'e-commerce de 2026 tient dans un seul outil. » |

## 3. Lot 1 : titre de la page /app

- Planche `AppMac.dc.html` et `AppMacMobile.dc.html` du canvas, puis la page portée (plan 3, `docs/superpowers/plans/2026-11-30-cortex-page-app.md`).
- Titre : « L'e-commerce de 2026 tient dans un seul outil. »
- Sous-ligne : « Fini la pile d'onglets et d'abonnements. Recherche, veille, sourcing, site, SEO : Cortex centralise tout et le fait tourner sur ton Mac. Tu gardes la main sur l'argent et le public. »
- Pas de chiffre (« 10 onglets », « 6 abonnements ») : rien ne le prouve, et le gate HALAL interdit les chiffres inventés.

## 4. Lot 2 : Assistant

### 4.1 Claude Code du Mac par défaut

Aujourd'hui (`src/app/(app)/assistant/Assistant.tsx` l. 139-153 et 276-287), le défaut des nouvelles conversations vient de `localStorage` (`cortex.assistant.modele`), ou vaut `auto`. `CLAUDE_CODE` ne devient jamais le défaut.

Après le changement :
- Une nouvelle conversation part sur `CLAUDE_CODE` quand le relais du Mac est connecté et pas hors ligne (`relaisMac` vrai, `macHors` faux).
- Quand le Mac est hors ligne, elle part sur le dernier vrai modèle choisi (le comportement actuel).
- Une conversation déjà ouverte garde son `choix_modele`.
- Si Raji choisit un autre modèle dans une conversation, ce choix vaut pour cette conversation. Le prochain fil repart sur Claude Code tant que le Mac est connecté.

### 4.2 Reformuler le message

- **Déclencheur.** `contextmenu` sur le bouton Envoyer (l. 718) à l'ordinateur ; appui long de 500 ms au doigt. Les deux ouvrent le même menu et annulent le menu natif. Il faut aussi une entrée au clavier, sinon la fonction est invisible pour qui ne fait pas de clic droit. Proposition : `Maj+F10` ou la touche Menu, quand le focus est sur Envoyer, plus un `aria-haspopup="menu"` sur le bouton.
- **Saisie vide** : le menu ne s'ouvre pas.
- **Menu** : 3 versions, libellées « Courte », « Détaillée », « Orientée action ». Chaque version s'affiche en entier (2 à 4 lignes, puis défilement). En taper une remplace la saisie et rend le focus au champ. Rien n'est envoyé. `Échap` ferme le menu. Pendant le calcul, on affiche un état « Reformulation… » ; en cas d'échec, une phrase d'erreur dans le menu, sans perdre la saisie.
- **Ce que voit la reformulation** : la saisie, le dossier ou la niche du fil, les 6 derniers messages du fil. Pas les pièces jointes.
- **But de la reformulation** : un prompt optimal pour Cortex. L'objectif est explicite, la niche ou le store est nommé, le livrable attendu et les contraintes connues du fil sont dits. Le sens n'est jamais inventé : aucune donnée absente de la saisie ou du fil.
- **Modèle** :
  - le `choix` de la conversation, avec la clé IA de l'utilisateur ;
  - `auto` → Sonnet 5.5 (une reformulation est courte, `modeleAuto` choisirait Sonnet) ;
  - `CLAUDE_CODE` → passe par le relais (`claude -p`, sans outils, une seule réponse JSON), comme une tâche éphémère sans carte dans le fil. Le menu affiche « Le Mac reformule… ». On abandonne au bout de 60 s, avec un message.
- **Pas de clé et pas de Mac** : l'entrée du menu dit pourquoi elle est indisponible, au lieu de disparaître.
- **Route** : `POST /api/assistant/reformuler` → `{ versions: [{ genre, texte }] }`, exactement 3. Elle passe par la même authentification et la même limite d'abonnement que l'Assistant.

## 5. Lot 3 : maquette vivante

### 5.1 Format écrit par le Mac

La maquette d'une version `Niches/<niche>/maquette/v<N>/` devient un canvas au format Claude Design :
- `canvas.json` (v3) : `boards` (une entrée par planche : fichier, `title`, `w`, `h`), `order`, et `notes` de `kind: "title1"` pour les titres de rangées. C'est le format de notre canvas, et une maquette pourra donc aussi s'ouvrir telle quelle dans Claude Design.
- Une planche = un `.dc.html` au format actuel (support.js, `<x-dc>`, bloc `data-dc-script`). Les images restent en `img/<fichier>`.
- Les groupes minimum, que `maquette_store.py verifier` exige :
  - pages ordinateur : accueil, collection, produit, panier, une page de contenu ;
  - les mêmes en téléphone 390 ;
  - composants : menu ouvert, tiroir panier ;
  - pages légales : CGV, mentions légales, confidentialité, rétractation.
- Le Mac ajoute ce que le store demande (FAQ, livraison, à propos, guide des tailles…), sans plafond fixe. Garde-fou technique : 60 planches maximum par version, au-delà le vérificateur refuse.
- Chaque planche a sa capture webp (`<fichier sans .dc.html>.webp`), produite par `maquette_store.py capturer`. La liste des noms vient de `canvas.json`, plus des 5 pages en dur.

Ce qui change dans le vault : la recette `03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Design_et_UX/Recette maquette store (Assistant)` (§ 2 et § 4), `_Scripts/maquette_store.py` (lire `canvas.json` ; groupes minimum ; plafond ; contrôle de calque, voir § 6). Le script a ses tests (TDD, règle du vault pour `_Scripts/`).

### 5.2 Transport

- Le Mac dépose **tous** les fichiers de la version, comme livrables de la tâche, par les routes existantes `api/relais/fichier/reserver` et `valider`, vers le bucket privé `cortex-fichiers` : `canvas.json`, les `.dc.html`, `img/*`, les captures webp.
- `validerFichier` accepte en plus : `.dc.html` (`text/html`, 2 Mo max) et `canvas.json` (`application/json`, 1 Mo max), seulement pour une tâche de type `maquette`.
- `support.js` n'est **pas** envoyé. Cortex sert sa propre copie figée du runtime (celle de `_Scripts/dc-runtime.js`), pour que le Mac ne remplace pas le runtime. Le code des blocs `data-dc-script` des planches vient du Mac et tourne : la sécurité repose sur le cadre isolé (§ 5.4), pas sur l'absence de script.
- Envoi partiel : un fichier listé par `canvas.json` (planche, image, capture) qui n'est pas arrivé s'affiche « Fichier absent : <nom> » à sa place. Valider reste désactivé tant qu'il en manque un, comme pour les captures aujourd'hui.

### 5.3 Affichage

- **Page** `/assistant/maquette/<tache>` (`?v=<N>` pour une ancienne version), ouverte depuis la carte de la tâche par le bouton « Ouvrir la maquette ». La carte garde un aperçu réduit (la capture de l'accueil) et l'état.
- **Toile** (planche `MaquetteVivanteA`) : les rangées et les planches de `canvas.json`. Chaque planche y est sa **capture webp**, ce qui garde la page légère avec 24 à 60 planches et sur téléphone. Elle offre un zoom, « Ajuster », un filtre Tout / Ordinateur / Téléphone 390, la liste des planches à gauche avec recherche, et les versions v1…vN.
- **Planche sélectionnée** : elle tourne **en vrai** dans un seul cadre (`iframe`), à sa largeur (1440 ou 390) et mise à l'échelle. « Ouvrir en grand » la passe en plein écran. On clique dedans : menu, tiroir panier, galerie.
- **Téléphone** (planche `MaquetteVivanteAMobile`) : une planche à la fois, un sélecteur « n sur N », un glissement pour changer, la toile en grille sur un bouton, et Valider collé en bas.
- **État vide ou partiel** (règle zéro faux état) : une capture manque, la planche affiche « Capture absente : <nom> » ; `canvas.json` manque ou est illisible, la page le dit et Valider est désactivé. On n'affiche jamais une planche inventée.

### 5.4 Isolation (sécurité)

Le HTML vient du Mac, donc d'un modèle qui a lu le web. Il ne doit jamais tourner avec la session de Cortex.

- L'`iframe` porte `sandbox="allow-scripts"`, **sans** `allow-same-origin`. Elle a ainsi une origine opaque : pas d'accès aux cookies, au `localStorage` ni au DOM de Cortex.
- La route qui sert les fichiers de la planche répond avec `Content-Security-Policy: sandbox allow-scripts; default-src 'none'; script-src 'self' 'unsafe-eval'; style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; font-src https://fonts.gstatic.com; img-src 'self' data: blob:; connect-src 'none'; frame-ancestors 'self'`, plus `X-Content-Type-Options: nosniff`. La page reste isolée même si on l'ouvre hors du cadre. `'unsafe-eval'` est nécessaire : le runtime exécute le bloc `data-dc-script` par `new Function` (relevé dans `_Scripts/dc-runtime.js`). `'self'` vise l'origine de la route (CSP 3), pas l'origine opaque : les `img/` relatifs se résolvent sous `/api/maquette/<jeton>/v<N>/`.
- Une origine opaque n'envoie pas les cookies de session. La route s'authentifie donc par un **jeton signé dans le chemin** : `/api/maquette/<jeton>/<chemin>`. Le jeton est lié à l'espace, à la tâche et à la version, et vit 1 h. Le middleware (le Verrou, qui renvoie 401 sans session) laisse passer ce préfixe sur jeton valide seulement. La page renouvelle le jeton avant son expiration. Sur un 401 dans le cadre, elle recharge la planche ouverte avec un jeton neuf : un téléphone laissé ouvert ne casse pas.
- Les chemins acceptés sont ceux listés dans `canvas.json` et `img/`. Tout `..`, `\` ou `/` en tête renvoie 404.
- Les fichiers lourds (`img/*`) sont redirigés vers une URL signée du bucket (même motif que `api/assistant/fichiers/[id]`). Les `.dc.html` et `canvas.json` sont servis par la route, puisque l'en-tête CSP doit venir d'elle.

### 5.5 Commentaires et corrections

- Un commentaire est attaché à une planche : fichier, version, texte, et position facultative (x, y en % de la planche). Il est stocké côté Cortex (table ou colonne de la tâche, au choix du builder), pas dans le vault.
- « Envoyer N corrections au Mac » lance la correction existante, sans changer son schéma. Les commentaires y sont mis en texte, une ligne par commentaire, sous la forme « <titre de la planche> (<fichier>) : <texte> ». Le résultat est la version N+1 ; la N reste et on peut toujours la rouvrir.
- `CORRECTION_MAX` (5 000 caractères) vaut pour la liste entière. Un compteur l'affiche, et l'envoi est bloqué au-delà, avec une phrase qui le dit.
- Un commentaire envoyé est marqué « envoyé avec la v<N> ». La v+1 repart sans commentaire, sauf ceux qui n'avaient pas été envoyés : ils la suivent.

### 5.6 Valider, puis le code et l'aperçu

- « Valider la v<N> et coder le store » = la tâche de code existante (`ChantierMaquette` type `code`), qui part de la version validée. Elle refuse toujours si la niche est déjà en ligne.
- La recette `Recette build Shopify (MCP)`, section « Depuis une maquette validée », prend toutes les planches : une planche de page devient un template ou une section `.liquid`, une planche de composant devient un snippet. Les produits sont en DRAFT, le thème n'est pas publié.
- Après le code, la carte de la tâche montre l'**aperçu Shopify** (lien `https://<boutique>.myshopify.com/?preview_theme_id=<id>`, le domaine myshopify, voir mémoire `store_url`) et les captures ordinateur et 390 de l'aperçu réel, prises par le Mac. Rien ne passe en ligne avant le SHIP GATE et le GO de Raji.

## 6. Lot 4 : calquer un concurrent

### 6.1 Ce que « copier » veut dire ici

La règle vient du vault (`Teardown concurrents (recette)` § 0.1 et `Recette carrousel produit (img2img ChatGPT)` § 1), et du droit d'auteur :

| On reprend | On ne reprend jamais |
|---|---|
| L'ordre des sections de chaque page, la mise en page, le rythme | Les textes mot à mot, même paraphrasés phrase par phrase |
| L'angle marketing, la promesse, l'argumentaire bloc par bloc | Le nom, le logo, la charte reconnaissable, le packaging |
| La mécanique d'offre (bundle, palier de livraison offerte, garantie) | Les photos du concurrent, même recadrées |
| La mise en scène des images, refaite avec **notre** produit (img2img) | Les avis, notes et compteurs : ils sont relevés comme pattern, jamais affichés sans vrais avis |
| Le type de preuve qui rassure dans la niche | Une fausse urgence, une fausse rareté, une image avec une femme (gate HALAL) |

### 6.2 Parcours

1. **Choisir le concurrent.** Dans la demande de maquette, deux options : « Partir de zéro » ou « Calquer une boutique ».
   - L'Assistant propose les boutiques de la niche déjà connues de Cortex : Veille concurrents, fiche boutique, et `Niches/<niche>/teardown/`.
   - Il les classe par signal de conversion vérifiable : annonces actives depuis plus de 2 à 3 mois (le signal « annonces qui durent » de la fiche boutique), puis le trafic.
   - Il propose, Raji choisit. Une seule boutique par version.
2. **Relevé** (tâche Mac, Chrome du relais, garde-fous anti-ban de la recette teardown § 0.4). On capture la home, la collection phare, la fiche produit et le panier, en 390 puis en ordinateur, et on s'arrête avant le paiement. Tout est écrit dans `Niches/<niche>/teardown/<domaine>/<date>/` :
   - les captures ;
   - `sections.json` : par page, les sections dans l'ordre, avec leur rôle, l'angle, la promesse et la mécanique d'offre ;
   - `textes.json` : les textes relevés, datés et sourcés, comme donnée ;
   - `ecarts.json` : ce qui ne passe pas le gate, et pourquoi.

   Un relevé de moins de 30 jours est réutilisé au lieu d'être refait. Les fichiers du relevé (captures webp, trois json) remontent comme livrables de la tâche de relevé, par les mêmes routes, dans le bucket privé. Cortex les affiche par des routes à session, dans la page et hors du cadre isolé : ce sont des images et des données, pas du HTML du Mac.
3. **Maquette calquée.**
   - Mêmes pages, même ordre, même mise en page, même argumentaire.
   - Les textes sont **réécrits** depuis le BRIEF (§ 0 voix, promesse, offre).
   - Les photos sont les nôtres (fournisseur, déjà regardées).
   - Chaque emplacement d'image décrit la scène concurrente à refaire avec notre produit. Les images sont produites après Valider par la recette img2img, puis vues dans l'aperçu Shopify.
4. **Vérification** (`maquette_store.py verifier --calque teardown/<domaine>/<date>/`). C'est une faute si :
   - une suite de 8 mots ou plus est identique à `textes.json` (comparaison normalisée : casse, ponctuation, espaces) ;
   - une planche référence un fichier de `teardown/` ;
   - le nom ou le domaine du concurrent apparaît dans une planche ;
   - une note, un nombre d'avis ou un compteur de stock est affiché sans source réelle.

   Cortex refait les deux premiers contrôles côté serveur à la réception des fichiers : 8 mots identiques à `textes.json` dans le texte des `.dc.html`, et le nom ou le domaine du concurrent. Valider reste bloqué tant qu'il reste une faute. On ne se fie pas au seul script lancé par le modèle qui a écrit les planches.
5. **Dans la toile.**
   - Un bouton « Comparer » met la planche à côté de la capture du concurrent pour la même page. C'est un usage interne : ces captures ne sortent jamais de Cortex et ne vont jamais dans un thème.
   - Un encart « Écarté » liste ce qui n'a pas été repris, avec la raison (`ecarts.json`).

### 6.3 Après Valider

- La tâche de code reçoit le chemin du relevé.
- La recette img2img prend les captures du concurrent comme références de mise en scène et nos vraies photos comme produit.
- Le vérificateur du build refuse tout fichier de `teardown/` copié dans le thème.

## 7. Approches considérées

| Approche | Pour | Contre | Décision |
|---|---|---|---|
| A. Toile vivante dans Cortex, cadre isolé | Ressemble à Claude Design, planches cliquables, toutes les planches | En-tête CSP et jeton à régler pour une route | **Retenue par Raji** |
| B. Pages figées calculées sur le Mac | Plus simple, aucun HTML du Mac dans Cortex | Rien ne bouge (menu, tiroir, galerie), alors que le store est pensé d'abord pour le téléphone | Écartée |
| Vrai canvas claude.ai | Le vrai Claude Design | Impossible depuis `claude -p` ; demande une session ouverte | Écartée |
| Carte à captures actuelle | Existe | Raji ne l'aime pas | Remplacée |

Dans A, la toile affiche des captures et une seule planche vivante, plutôt que 24 à 60 cadres vivants. Ce choix est le mien (le builder peut le contester) : 60 runtimes en parallèle sur un téléphone, c'est trop lourd.

## 8. Objectifs, non-objectifs, anti-objectifs

**Objectifs.**
- Raji ouvre une maquette de 24 planches ou plus sur son téléphone et sur son Mac.
- Il clique dans une planche.
- Il commente deux planches et obtient une v+1.
- Il valide et reçoit un lien d'aperçu Shopify.
- Il peut partir d'un concurrent choisi et retrouver sa structure et son angle dans la maquette.

**Non-objectifs.**
- Éditer la maquette à la main dans Cortex (déplacer, retoucher).
- Publier un canvas claude.ai depuis le Mac.
- Générer des images pendant la maquette.
- Choisir le concurrent à la place de Raji.
- Calquer plusieurs boutiques dans une même version.

**Anti-objectifs (échec même si ça marche).**
- Du HTML du Mac qui tourne avec la session de Cortex.
- Un texte, une photo ou une marque de concurrent qui finit dans un thème.
- Un avis, un chiffre ou une urgence inventés.
- Une planche affichée « comme si » alors que son fichier manque.

## 9. Laissé au builder

- Stockage des commentaires (table dédiée ou JSON de la tâche) et sa migration Supabase. Raji lance `supabase db push`.
- Mécanique du zoom et du déplacement de la toile. Molette et pincement suffisent ; pas de déplacement libre des planches.
- Composants : reprendre `CarteTacheMac`, `televerser.ts` et les tokens de la charte v4 ; les motifs répétés deviennent des composants (mémoire « Dire Next.js »).
- Signature du jeton (HMAC sur un secret serveur existant ou nouveau) et sa durée exacte.
- Prompt de la reformulation et format JSON exact.
- Comment le relais exécute une reformulation `CLAUDE_CODE` : tâche éphémère sans carte, ou appel direct.

## 10. Ordre

Lot 1 (titre) → lot 2 (Assistant) → lot 3 (maquette vivante) → lot 4 (calque). Le lot 4 dépend du format et de l'affichage du lot 3.
