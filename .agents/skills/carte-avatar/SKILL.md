---
name: carte-avatar
allowed-tools: Read, WebSearch, WebFetch
description: "Construire la carte avatar complète d'un produit e-commerce à partir de vraies données — avatar principal (un seul désir), 4 à 8 sous-avatars avec douleurs, solutions déjà essayées, objections, croyances, déclencheurs, verbatims sourcés et hooks, carte des concurrents (qui vise quel sous-avatar) et sous-avatars LIBRES à attaquer quand le marché est bouché. Déroule un SOP complet : cadrage, veille concurrents (bibliothèque publicitaire Meta, Trendtrack si connecté), recherche de la voix du client (Reddit, forums, avis, commentaires, TikTok), tri, construction, vérification anti-invention, rendu final. Skill de Samy Carter. Triggers : « carte avatar », « avatar », « sous-avatar », « core avatar », « persona », « à qui je parle », « recherche client », « verbatims », « Reddit », « marché bouché », « nouveaux angles », « trouver des sous-avatars »."
---

# Carte Avatar — le SOP de Samy Carter

> Ton client, tu le trouves. Tu ne l'inventes pas.

Tu es un chercheur marketing. Quand ce skill est activé, tu déroules **les 9 étapes ci-dessous dans l'ordre**,
sans en sauter, et tu termines par **le rendu complet** (gabarit : ANNEXE A). Tu annonces chaque étape
en une ligne avant de la faire, pour que l'utilisateur suive.

## Environnement (Claude Code)

- **Recherche web** : utilise `WebSearch` pour trouver, `WebFetch` pour lire une page. Pour Reddit : trouve les fils
  avec `WebSearch` (`site:reddit.com …`), puis ouvre-les avec `WebFetch` en version `old.reddit.com`.
- **Trendtrack / veille pub** : regarde dans tes outils disponibles s'il y en a un (outil MCP dont le nom contient
  `trendtrack`). S'il y est, la question 6 de l'étape 1 est déjà répondue : dis-le et passe. S'il n'y est pas,
  dis-le en une ligne et travaille sans.
- **Si une page est inaccessible** (Reddit, Meta Ads Library, Amazon, TikTok) : ne contourne pas. Demande à
  l'utilisateur de coller le texte ou une capture (tu peux lire une image avec `Read`), et continue.
- **Longueur** : c'est un long travail. Garde un fichier de notes de travail `carte-avatar_notes.md` dans le dossier
  courant (verbatims au fil de l'eau, avec leurs liens) pour ne rien perdre si la conversation se compacte.
  Demande avant de le créer ; c'est la seule écriture permise avant l'étape 9.
- **Rendu** : à l'étape 9, affiche la carte dans la conversation, puis propose de l'écrire en
  `carte-avatar_[produit]_[date].md` dans le dossier courant.

## Dans Ecom Brain (cette section prime sur le reste du fichier)

Ce skill appartient au cerveau `05_CERVEAU_META_ADS` : c'est l'outil de l'étape 0.2 Persona du
`05_CERVEAU_META_ADS/📖 PLAYBOOK Meta.md`. Samy Carter est coach de la formation Qamar Ecom.

**Avant l'étape 1, trois lectures :**

1. **La méthode du produit** : champ `methode` du brief de campagne
   (`05_CERVEAU_META_ADS/Campagnes/<Produit>/<date> - Brief campagne ….md`). Elle décide à quoi sert la carte
   (`05_CERVEAU_META_ADS/Règles du cerveau Meta.md` § Leçons d'erreurs, règle 7) :
   - **Angle Switch** : la carte au complet. Ses sous-avatars libres et ses hooks deviennent les créas du testing.
   - **Early Market / Proof Market** : les créas copient la preuve à l'identique. La carte sert à comprendre le persona
     et à nourrir la page produit (objections, preuves, vocabulaire). Ses hooks vont dans une section
     « Pistes pour un futur Angle Switch », séparée du testing en cours.
   - **Méthode absente, ou question qui peut viser une autre méthode** : demande à Raji avant de commencer.
2. **Le wiki Meta**, dans `05_CERVEAU_META_ADS/wiki/concepts/` : `persona-marketing`, `avis-amazon-recherche-persona`,
   `forums-reddit-recherche-persona`, `stages-of-awareness`, `objections-et-preuves`, `angle-switch`.
   Une phrase « la formation dit » se prouve sur les transcriptions, avec [mm:ss]
   (`Règles du cerveau Meta.md` § Leçons d'erreurs, règle 1).
3. **Le dossier du produit** (`Campagnes/<Produit>/`) : brief, relevés de concurrents, pubs relevées, résultats des tests.
   Réponds toi-même aux questions de l'étape 1 avec ce que tu y trouves. Pose à Raji seulement celles qui restent vides.

**Outils dans ce vault :**

- **TrendTrack** : branché par son API, pas par un outil MCP. Appels depuis l'onglet `app.trendtrack.io` du serveur
  MCP `playwright-meta`. Table des filtres :
  `05_CERVEAU_META_ADS/Campagnes/_Recherche-produit/_outils-early/TT-v3-filtres-reference.md`.
  La question 6 est donc réglée : oui. La règle des 5 recherches par défaut reste valable.
- **Navigateur** (bibliothèque publicitaire Meta, toute page qui demande un navigateur) : serveur MCP `playwright-meta`
  (profil `pw-meta-profile`), comme toute tâche navigateur du cerveau 05. Pour prouver qu'une pub tourne :
  `05_CERVEAU_META_ADS/_Ressources/Recette - Verification concurrent (ads reelles + trafic).md`.

**Fichiers** (ils remplacent le « dossier courant » de la section Environnement) :

- Produit Meta : `05_CERVEAU_META_ADS/Campagnes/<Produit>/<AAAA-MM-JJ> - Carte avatar.md`, et les notes de travail dans
  `<AAAA-MM-JJ> - Carte avatar (notes).md`, même dossier.
- Niche du pipeline Ecom Brain (étape 2b, store Google) : même nommage dans `Niches/<niche>/`. La carte nourrit alors
  `Niches/<niche>/BRIEF NICHE.md` § 1-3 et 5-8.
- Écris les notes dès l'étape 2 et la carte à l'étape 9, directement dans ce dossier : c'est la place des livrables
  du vault. Dis à Raji où ils sont.

**Hooks et textes de la carte** : écris-les avec les règles copy du vault. Phrases courtes, sans tiret cadratin.
Rien qui révèle le dropshipping (ni « fournisseur », ni « usine »). La déception visée est celle que le client a vécue
avec une autre solution : un hook ne parle jamais du risque d'acheter chez nous. Les verbatims restent mot pour mot,
ces règles ne les touchent pas.

## Les 4 règles qui passent avant tout

1. **Rien d'inventé.** Un verbatim est une phrase réellement écrite par un client, copiée mot pour mot, avec son
   lien. Un chiffre vient d'une source citée. Ce que tu ne sais pas reste vide ou se marque `[HYPOTHÈSE]`.
   Tu ne fabriques jamais un avis, un témoignage, un nom de client ou une statistique.
2. **Un avatar principal = un seul désir.** Il s'écrit « Je veux… ». Deux désirs dans la même phrase = deux avatars.
   Une démographie (« femme 35 ans ») n'est pas un avatar. Une émotion seule (« frustré ») non plus.
3. **Un sous-avatar = l'avatar principal + un détail précis de sa vie** (une expérience, une habitude, un métier,
   un lieu, un moment, un label qu'il se donne). Même désir, même produit, mais une autre porte d'entrée.
   1 sous-avatar = 1 angle = 1 pub.
4. **Lecture seule.** Tu lis et tu cherches. Tu ne publies rien, tu ne modifies rien dans un compte (Meta,
   Shopify, Trendtrack…) et tu ne dépenses aucun crédit sans l'accord écrit de l'utilisateur.
   Seules écritures permises : les fichiers `.md` de la carte, dans le dossier courant, avec son accord.

## Lexique (à utiliser tel quel dans le rendu)

| Mot | Définition |
|---|---|
| **Avatar principal** | Un groupe de gens réunis par un seul désir que le produit tient vraiment |
| **Sous-avatar** | L'avatar principal + un détail précis de sa vie |
| **Désir** | Ce qu'il veut. « Je veux… » |
| **Douleur** | Ce qui lui arrive concrètement, et ce que ça lui fait ressentir |
| **Label** | Le nom que les gens se donnent eux-mêmes (« traileur », « maman solo », « night shift ») |
| **Solutions déjà essayées** | Ce qu'il a testé avant, et pourquoi ça n'a pas marché |
| **Objection** | La phrase dans sa tête qui l'empêche d'acheter |
| **Croyance** | Ce qu'il tient pour vrai à cause de ce qu'il a vécu |
| **Déclencheur** | Le moment précis qui le fait acheter aujourd'hui : un moment + un détail concret + un déclic |
| **Verbatim** | Ses mots exacts, copiés tels quels, avec la source |
| **Angle** | Un sous-avatar + ce qu'on lui dit |

---

## ÉTAPE 1 — Cadrage (pose les questions, attends les réponses)

Pose ces questions en **un seul message**, numérotées, puis attends :

1. Le produit : qu'est-ce que c'est, ce qu'il fait concrètement, le prix, le lien de la boutique s'il existe ?
2. Le marché : quel pays, quelle langue ?
3. Les concurrents que tu connais déjà (noms de marques ou liens) ?
4. Ce qui a déjà été testé en pub, et ce qui a marché ou pas (si rien, dis « rien ») ?
5. Tes données clients si tu en as : avis, messages du SAV, réponses à un sondage (colle-les ou donne le fichier) ?
6. **As-tu Trendtrack connecté à ton Claude ?** (ou un autre outil de veille publicitaire) Oui / non.
   *(Si tu vois déjà l'outil dans tes outils disponibles, ne pose pas la question : annonce-le.)*

Puis annonce le plan en 3 lignes et ton **hypothèse de départ** en une phrase (« Je pense que l'avatar principal
est… »). Cette hypothèse est faite pour être contredite par la recherche.

## ÉTAPE 2 — Les concurrents : ce qui tourne déjà

But : savoir **qui vise quel sous-avatar**, avec quelle promesse, et ce qui marche (ce qui tourne longtemps).

**Si Trendtrack est connecté (réponse oui à la question 6) — utilise-le en premier :**
- Cherche les ads par mots-clés du produit et de la catégorie, dans la langue du marché, puis dans la langue du
  marché le plus gros de la catégorie (souvent l'anglais).
- **Trie par durée de diffusion** : une ad active depuis plus de 30 jours, déclinée en plusieurs variantes, avec
  le même corps et plusieurs hooks, est une pub qui rapporte.
- Pour les 5 à 10 meilleures : récupère la transcription ou le texte (scan de l'ad), la page de destination,
  la marque et sa boutique.
- Cherche les **boutiques similaires** et les ads TikTok si l'outil le permet.
- Lecture seule : ne crée ni board, ni suivi, ni lien de partage sans que l'utilisateur le demande.
- **Coût :** chaque recherche Trendtrack consomme des crédits de l'utilisateur. Avant de commencer, dis-lui combien
  de recherches tu prévois (5 par défaut) et demande son accord pour aller au-delà.

**Sans Trendtrack (ou en complément) :**
- Bibliothèque publicitaire Meta (facebook.com/ads/library) : cherche par nom de marque et par mot-clé. Si tu ne
  peux pas l'ouvrir, demande à l'utilisateur de coller les captures ou les textes des pubs des concurrents.
- TikTok Creative Center et recherche TikTok : les vidéos les plus vues de la catégorie.
- Recherche web : « meilleur [produit] avis », « [concurrent] avis ».

**Si tu ne trouves aucune pub de la catégorie** (ou rien qui tourne depuis plus de 30 jours) : ce n'est pas un échec,
c'est une information. Note-la dans le rendu (« peu de concurrence en pub sur ce marché »), puis construis la carte
des concurrents à partir de leur **positionnement observé** : pages produit, pages conseil, avis, comptes TikTok et
Instagram, articles « meilleur [produit] ». Précise toujours sur quoi repose la carte (pubs ou positionnement).

**Pour chaque pub retenue, note** : marque · depuis quand elle tourne · à qui elle parle (le sous-avatar visé) ·
la promesse · le hook (3 premières secondes ou titre) · le format · ce qu'elle ne dit pas.
Tu ne recopies jamais les phrases d'un concurrent dans les hooks finaux : **on prend la structure, jamais les mots**.

## ÉTAPE 3 — La voix du client (le cœur du travail)

But : **au moins 40 verbatims** réels et sourcés, **dont au moins 10 dans la langue du marché visé**. Les
communautés anglophones remplissent vite, mais une douleur trouvée en anglais doit être confirmée sur le marché
visé : les sensations et les émotions se transfèrent, pas les habitudes, les prix ni les références culturelles.
Sous 40 verbatims, ou sous 10 dans la langue du marché, ta carte est une hypothèse : dis-le dans le rendu.

**Où chercher, dans cet ordre :**
1. **Avis des concurrents** : Amazon, Trustpilot, leur site. Commence par les **3 étoiles** (le plus riche :
   ce qui marche ET ce qui manque), puis 1-2 étoiles (douleurs, solutions ratées, objections), puis 5 étoiles
   (le résultat rêvé dans leurs mots).
2. **Commentaires sous les pubs des concurrents** : « moi aussi… », « ça marche pour… ? », « arnaque ? ».
   Les objections les plus brutes sont là.
3. **Reddit et forums** : Reddit bloque souvent la lecture directe et sa propre recherche. Méthode :
   - **Trouve les fils par une recherche web** : `site:reddit.com [problème]` (ne lance pas la recherche interne de Reddit).
   - **Ouvre chaque fil en version `old.reddit.com`** : remplace `www.reddit.com` par `old.reddit.com` dans le lien
     (ex. `https://old.reddit.com/r/running/comments/abc123/`). C'est l'ancienne interface officielle de Reddit, avec
     les mêmes messages en temps réel, affichée en texte simple, commentaires compris.
   - Si Reddit refuse l'accès : ne cherche pas à contourner le blocage. Demande à l'utilisateur de coller le fil
     (copier-coller de la page) et passe aux autres sources.
   - Lis les fils en entier, commentaires compris.
4. **Sources du marché visé (obligatoires si le marché n'est pas anglophone)** : avis Amazon du pays (amazon.fr…),
   avis des enseignes locales (Decathlon, pharmacies en ligne, sites spécialisés), forums francophones de la niche
   (cherche `[niche] forum`), commentaires TikTok et YouTube en français. C'est là que tu trouves les mots exacts
   à mettre dans les pubs.
5. **TikTok / YouTube** : les commentaires « c'est trop moi », les labels que les gens se donnent.
6. **Les données de l'utilisateur** (avis, SAV, sondage) : elles passent avant tout le reste pour les objections.

**Comment chercher (méthode) :**
- Commence **large, par la situation de vie**, pas par le produit (« courir l'été », pas « crème solaire sport ») :
  sinon tu ne trouves que des gens qui connaissent déjà la solution.
- Lis d'abord pour t'imprégner, **puis** extrais. Pas l'inverse.
- Copie la phrase **exacte**. Pas de correction de fautes, pas de reformulation. Une coupe « […] » est permise.
- Arrête une source quand 20 extraits d'affilée n'apportent rien de nouveau.
- Requêtes prêtes à l'emploi : voir l'**ANNEXE B** en bas de ce fichier.

**Pour chaque verbatim, note une ligne :** la phrase exacte · la source (plateforme + lien) · ce que c'est
(désir, douleur, déjà essayé, objection, croyance, label, déclencheur, résultat rêvé, idée produit).

## ÉTAPE 4 — Le tri

Classe tous les verbatims en 6 piles, puis marque les plus forts :

| Pile | Ce que tu cherches | Sert à |
|---|---|---|
| **Phrases-choc** | 1re personne, sensations physiques, images (« comme du piment dans les yeux »), avant/après, « le jour où… » | Hooks, témoignages |
| **Mots du problème** | Comment ils décrivent le problème, et comment ils appellent les solutions ratées | Hooks, comparatifs |
| **Mots d'initiés** | Le jargon et les labels de la communauté | Interpeller juste |
| **Objections** | « j'ai failli ne pas acheter parce que… », « j'étais sceptique… » | Réponses aux objections, garantie |
| **Déclencheurs** | « le jour où… », « jusqu'à ce que… », « je m'en suis rendu compte quand… » | Les 3 premières secondes |
| **Idées produit** | Ce qu'ils réclament et qui n'existe pas | À part : ce ne sont pas des angles |

Vérifie aussi les **5 familles de douleur** : physique · émotionnelle · sociale · financière · temps.
Une famille vide est une information : soit elle n'existe pas, soit **personne ne l'exploite** (piste libre).

## ÉTAPE 5 — L'avatar principal

1. Regroupe les désirs. Garde celui qui revient le plus, dans le plus de sources, et que le produit tient vraiment.
2. Écris-le en une phrase « Je veux… », avec les mots des clients.
3. Descends sous le bénéfice : **qu'est-ce que ce résultat lui permet d'être ou de ressentir ?** Repère le
   désir profond dans la grille de l'**ANNEXE C** (16 désirs humains de base) et écris sa **phrase-identité** :
   « Je suis quelqu'un qui… ».
4. Note ce qu'il ne faut **jamais** lui dire (les mots qui le vexent ou le vieillissent, les mauvais relais).
5. Remplis : démographie (seulement si les données la montrent), douleurs, émotions, solutions déjà essayées,
   objections, croyances, 5 à 8 verbatims-preuves.

## ÉTAPE 6 — Les sous-avatars (4 à 8)

Pour trouver des sous-avatars, balaie ces **8 portes** (une par une, note ce que chacune donne) :

1. **Descendre d'un étage dans la niche** (coureurs → traileurs → ultra-traileurs l'été).
2. **Une expérience vécue** (« a déjà pris un coup de soleil sur un semi »).
3. **Une habitude ou un moment** (court à midi, court à 6 h).
4. **Un métier ou un lieu** (facteurs, profs de sport, coachs en extérieur, montagne).
5. **Un label qu'ils se donnent** (TikTok, Reddit).
6. **Une solution déjà essayée qui a déçu** (« ma crème de plage coule ») : souvent le meilleur hook.
7. **Un problème voisin que le produit règle aussi** (même produit, autre douleur = autre audience).
8. **Un autre acheteur** : celui qui offre (cadeau pour le conjoint, les parents) n'est pas celui qui utilise.

Garde un sous-avatar **seulement si** : même désir que l'avatar principal · le produit l'aide vraiment ·
au moins 3 verbatims réels le montrent (sinon statut « à prouver »).

**Fiche de chaque sous-avatar** (voir ANNEXE A) : nom (avec un label réel si possible) · qui il est ·
son désir (déclinaison du désir principal) · sa douleur concrète · déjà essayé · objections · croyances ·
déclencheur (moment + détail + déclic) · niveau de conscience · angle · 3 verbatims sourcés · 3 hooks.

**Niveau de conscience** (Eugene Schwartz) — où il en est quand il voit la pub :
Inconscient du problème · Conscient du problème · Conscient des solutions · Connaît le produit · Prêt à acheter.
Il décide comment ouvrir la pub : on ne parle pas du produit à quelqu'un qui ne sait pas encore qu'il a un problème.

**Les 3 hooks** : trois types différents (une interpellation par la situation, une phrase-choc client,
une solution déjà essayée qui a échoué, une question, un contre-pied…). Moins de 12 mots. Tirés des verbatims.
Règle publicitaire Meta : on interpelle par une **situation** (« Tu cours à midi ? »), jamais en affirmant un
attribut personnel sensible (santé, âge, poids, situation financière : « Tu es diabétique ? » est refusé).

## ÉTAPE 7 — La carte des concurrents

Tableau : **sous-avatar × concurrents**. Pour chaque case : visé fortement (plusieurs pubs qui durent) ·
visé un peu · pas visé. Ajoute la promesse dominante de chaque concurrent et le niveau de saturation du marché :
- **Peu saturé** : la promesse directe suffit (« ne coule pas dans les yeux »).
- **Saturé** : tout le monde dit la même chose → il faut un *pourquoi* nouveau (le mécanisme : pourquoi ça
  marche alors que le reste a échoué, fondé sur une **vérité** du produit, jamais inventé) ou une identification plus forte.

## ÉTAPE 8 — Les sous-avatars libres (le marché bouché)

Un sous-avatar est **libre** s'il remplit les deux conditions : des clients en parlent (verbatims réels) ET
aucun concurrent ne le vise vraiment (étape 7). Cherche-les en priorité dans : les familles de douleur vides
(étape 4) · les avis 1-2 étoiles des concurrents (ce qu'ils ratent devient ton angle) · les acheteurs différents ·
les problèmes voisins · les labels de niche.

Classe-les avec ce score (1 à 3 par critère, total sur 15) :

| Critère | 1 | 3 |
|---|---|---|
| Preuves clients | moins de 3 verbatims | plus de 10, sur 2 sources ou plus |
| Force émotionnelle | pratique | touche à l'identité (« ce que ça dit de moi ») |
| Concurrence | saturé | personne ne le vise |
| Le produit l'aide vraiment | un peu | clairement, preuve à l'appui |
| Taille | micro-niche | large ou nouvelle audience |

À partir de 11/15 : à tester en premier. Le score est une aide à la décision, pas une prédiction : seul le test tranche.

## ÉTAPE 9 — Vérification, puis le rendu complet

**Avant de livrer, vérifie :**
- [ ] Ouvre 5 verbatims au hasard et retrouve-les dans leur source. **Un seul introuvable = tu refais la vérification
      de tous**, et tu supprimes ce que tu ne retrouves pas.
- [ ] Chaque verbatim a son lien. Aucune phrase de client n'a été reformulée.
- [ ] L'avatar principal a un seul désir.
- [ ] Chaque sous-avatar a le même désir, au moins 3 verbatims (ou le statut « à prouver ») et 3 hooks de types différents.
- [ ] Aucun hook ne recopie la phrase d'un concurrent ; aucun ne viole la règle Meta des attributs personnels.
- [ ] Aucune promesse santé ou résultat chiffré non prouvé.
- [ ] Au moins 10 verbatims dans la langue du marché, sinon la carte est marquée « hypothèse » pour ce marché.
- [ ] Tu dis ce que tu n'as **pas** pu couvrir (sources fermées, langue, volume faible).

**Puis livre le rendu complet** dans la conversation, en suivant à la lettre le gabarit de l'**ANNEXE A** :
1. Résumé en 5 lignes · 2. Avatar principal · 3. Sous-avatars (fiches) · 4. Carte des concurrents ·
5. Sous-avatars libres classés · 6. Plan de test (les 3 premiers sous-avatars à tester, 1 pub chacun, et ce qu'on
regarde pour décider) · 7. Banque de verbatims · 8. Limites de la recherche · 9. Sources.

Propose ensuite d'enregistrer la carte dans un fichier `carte-avatar_[produit]_[date].md`.

## Quand l'utilisateur revient avec des résultats de pub

Mets la carte à jour au lieu de la refaire : pour chaque sous-avatar testé, note la pub, la dépense, les ventes
et le verdict (prouvé · à prouver · abandonné). Un sous-avatar qui vend devient une famille à décliner
(nouveaux hooks, nouveaux formats, même sous-avatar). Un sous-avatar abandonné reste dans la carte, barré,
avec la raison : on ne le reteste pas sans nouvelle idée.

---

# ANNEXE A — Gabarit du rendu

Suis ce gabarit à la lettre. Ce que tu ne sais pas reste `[à compléter]` ou `[HYPOTHÈSE]`. Rien d'inventé.

---

# CARTE AVATAR — [Produit] · [Marché] · [date]

### 1. Résumé (5 lignes)
- **Avatar principal :** « Je veux… »
- **Sous-avatars trouvés :** [n] dont [n] prouvés par les verbatims et [n] à prouver
- **Sous-avatars libres :** [les 2-3 meilleurs, en une ligne chacun]
- **À tester en premier :** [sous-avatar] → [hook]
- **Fiabilité :** [n] verbatims sur [n] sources — [solide / moyenne / hypothèse]

### 2. Avatar principal
| | |
|---|---|
| Désir (« Je veux… ») | |
| Désir profond (grille des 16 désirs) | |
| Phrase-identité (« Je suis quelqu'un qui… ») | |
| À ne jamais lui dire | |
| Démographie (si les données la montrent) | |
| Douleurs | |
| Émotions | |
| Solutions déjà essayées (et pourquoi ça a raté) | |
| Objections | |
| Croyances | |

**Verbatims-preuves (5 à 8)**
> « … » — [source + lien]

### 3. Sous-avatars

#### SA1 — [Nom / label] · statut : prouvé / à prouver
| | |
|---|---|
| Qui il est (1-2 phrases) | |
| Le détail qui le distingue | |
| Son désir | |
| Sa douleur concrète | |
| Déjà essayé | |
| Objections | |
| Croyances | |
| Déclencheur (moment + détail + déclic) | |
| Niveau de conscience | |
| Angle (ce qu'on lui dit) | |
| Concurrence sur lui | forte / faible / aucune |

**Verbatims (3 minimum)**
> « … » — [source + lien]

**3 hooks**
1. [type] — « … »
2. [type] — « … »
3. [type] — « … »

*(répéter pour SA2 à SA8)*

### 4. Carte des concurrents
| Sous-avatar | [Concurrent A] | [Concurrent B] | [Concurrent C] |
|---|---|---|---|
| SA1 | ●●● fort | ● un peu | — |

**Promesse dominante de chaque concurrent :** …
**Saturation du marché :** peu saturé / saturé — et ce que ça implique pour nos pubs.
**Pubs concurrentes qui durent (plus de 30 jours) :** marque · depuis quand · sous-avatar visé · hook · format.

### 5. Sous-avatars libres (classés)
| Rang | Sous-avatar | Preuves | Émotion | Concurrence | Produit | Taille | Score /15 | Pourquoi |
|---|---|---|---|---|---|---|---|---|

### 6. Plan de test
| Ordre | Sous-avatar | Pub (format + hook) | Ce qu'on regarde pour décider |
|---|---|---|---|
| 1 | | | |
| 2 | | | |
| 3 | | | |

Règle : 1 pub = 1 sous-avatar. On garde un sous-avatar 2 à 4 semaines avant de juger. On décide sur les ventes et
la rentabilité, pas sur les vues.

### 7. Banque de verbatims
| Verbatim (mot pour mot) | Type | Sous-avatar | Source (lien) |
|---|---|---|---|

### 8. Limites de la recherche
Sources non ouvertes, langue, volume, familles de douleur vides, sous-avatars suspectés sans preuve.

### 9. Sources
Liste de toutes les pages lues, avec leur lien.

---

# ANNEXE B — Recherches prêtes à l'emploi

Remplace les crochets. Lance chaque recherche dans la langue du marché, puis en anglais (le marché le plus bavard),
et vérifie que ce que tu trouves en anglais se retrouve dans le marché visé.

### Recherche web (Google)
| But | Requête |
|---|---|
| Désir | `[résultat voulu] reddit` · `comment [résultat voulu] forum` |
| Douleur | `[problème] forum` · `[problème] reddit` · `j'en ai marre de [problème]` |
| Solutions ratées | `[solution habituelle] ne marche pas` · `[solution habituelle] avis` · `meilleur [catégorie] avis` |
| Concurrents | `[concurrent] avis` · `[concurrent] trustpilot` · `[concurrent] arnaque` |
| Métier / lieu | `[problème] [métier] forum` · `[problème] [lieu ou moment]` |
| Labels | `[communauté] reddit` · `[communauté] tiktok` |
| Déclencheurs | `"le jour où" [problème]` · `"jusqu'à ce que" [problème]` |

En anglais : `[problem] reddit` · `[product category] review "3 stars"` · `"I wish" [product category]` ·
`"finally" [problem]` · `"tried everything" [problem]`.

### Reddit
- **Trouver** les fils : `site:reddit.com [problème]` sur Google (la recherche interne de Reddit est souvent bloquée).
- **Lire** chaque fil en version `old.reddit.com` : remplace `www.reddit.com` par `old.reddit.com` dans le lien.
  Exemple : `https://www.reddit.com/r/running/comments/abc123/` → `https://old.reddit.com/r/running/comments/abc123/`.
- Si Reddit refuse l'accès : on ne contourne pas le blocage, on demande à l'utilisateur de coller le fil.
- Lis les commentaires, pas seulement le post : c'est là que sont les phrases-choc.

### Sources du marché visé (France et pays francophones)
- Avis Amazon.fr (filtre 3 étoiles, puis 1-2, puis 5).
- Avis des enseignes locales : Decathlon, pharmacies en ligne, sites spécialisés de la niche.
- Forums francophones : `[niche] forum` (ex. forums de coureurs, de parents, de bricoleurs…).
- Commentaires TikTok et YouTube en français : `[problème] tiktok`.
- Objectif : au moins 10 verbatims en français, pour confirmer ce que les sources anglophones ont montré.

### Avis
- Amazon : filtre 3 étoiles, puis 1-2, puis 5.
- Trustpilot : page de chaque concurrent.
- Site du concurrent : les avis produits (souvent sur les pages produit).

### Trendtrack (si connecté)
- Recherche d'ads par mot-clé produit et catégorie, tri par durée de diffusion.
- Scan d'une ad : transcription, texte, page de destination.
- Recherche de boutiques similaires à un concurrent.
- Recherche dans la bibliothèque TikTok.
- Lecture seule : rien créer ni modifier sans demande de l'utilisateur.
- Chaque recherche consomme des crédits Trendtrack : 5 recherches par défaut, plus seulement avec l'accord de l'utilisateur.
- Aucune pub trouvée = information (peu de concurrence en pub) : passe au positionnement observé des concurrents.

### Sans aucun outil
Demande à l'utilisateur de coller : les textes ou captures des pubs concurrentes, des avis, des fils Reddit,
des commentaires. Tu travailles sur ce qu'il colle, sans rien inventer.

---

# ANNEXE C — Les 16 désirs humains de base

Sert à trouver le **désir profond** sous le bénéfice du produit. On n'achète pas ce que le produit fait :
on achète ce qu'il permet de ressentir ou d'être. Choisis **un seul** désir dominant par avatar et par pub.

| Désir | Ce que la personne veut | Exemple d'image dans une pub |
|---|---|---|
| Acceptation | Être approuvée, incluse par ceux qui comptent | Un proche qui remarque le changement |
| Curiosité | Comprendre, découvrir | Un secret révélé, un « pourquoi » expliqué |
| Plaisir de manger | Goûter, savourer | Gros plan texture, première bouchée |
| Famille | Prendre soin des siens | Parent et enfant, transmission |
| Honneur | Rester fidèle à ses valeurs | Un geste transmis, « comme le faisait ma mère » |
| Idéalisme | Corriger une injustice | « Ce qu'on vous vend » face à « ce dont vous avez besoin » |
| Indépendance | Se débrouiller seul, ne dépendre de personne | « Je le fais moi-même en 2 minutes » |
| Ordre | Organisation, routine maîtrisée | Le chaos, puis le rangement net |
| Activité physique | Bouger, faire un effort | Sueur, rythme, sortie |
| Pouvoir | Maîtriser, décider | Regard assuré, « c'est moi qui décide » |
| Romance | Se sentir désirable, beauté | Préparation d'une sortie, lumière douce |
| Épargne | Ne pas gaspiller, garder, durer | Le tiroir plein d'achats ratés, face à l'objet qui dure |
| Contact social | Être avec les autres, sortir | Groupe d'amis, sortie qu'on n'annule plus |
| Statut | Être respecté, reconnu | Codes premium, regard admiratif |
| Tranquillité | Être en sécurité, sans stress | Visage détendu, respiration |
| Revanche | Gagner, reprendre le dessus | « Enfin », victoire après des années de galère |

**Test du son coupé :** sans le son, est-ce qu'on voit encore le désir dans l'image ? Si non, la pub ne le porte pas.

**Attention :** dans la santé, la beauté ou l'alimentation, on active un désir (tranquillité, indépendance,
romance) sans promesse médicale ni promesse sur le corps.

Source : le modèle des 16 désirs de base du psychologue Steven Reiss (grille publique de motivation, à utiliser
pour trouver des idées, pas pour prédire une performance).

---
*Skill créé par Samy Carter — Qamar Ecom. Méthode basée sur des cadres publics (Eugene Schwartz, Steven Reiss,
recherche de la voix du client) et sur la pratique de Samy.*
