# Cortex : rédaction façon PushRank, lettre d'intention, pages concurrentes (design)

Dépôt : `~/Documents/ecom-cockpit` (Cortex). Base : main 7e31fc7.

## Intention

Raji, 06/12, après « Recherche ✗ Rédaction échouée » : « regarde comment PushRank faisait […] ça prenait pas beaucoup de temps, il n'y avait pas de blocages, ça ne me posait pas de questions ». Puis : analyser les pages concurrentes qui rankent le plus, dire au client « cette page ranke telle position sur ce mot-clé », lui proposer la rédaction ; afficher l'intention « comme sur PushRank : une ligne intention, une lettre avec la couleur ».

Pour qui : Raji et ses clients (chaque espace Cortex = un client, un store, même neuf : Nouveau store choisit déjà ses concurrents).

Succès : un clic « Rédiger » mène à un article en relecture sans question, sauf interdit réel ; chaque mot-clé et chaque sujet montre sa lettre d'intention ; « Cortex propose » sort des sujets prouvés par une page concurrente classée.

## Buts, non-buts, anti-buts

- Buts : seuls les interdits bloquent ; une Recherche sans article concurrent rédige quand même ; un échec dit sa cause ; lettre d'intention I / C / T / N ; sujets nés des pages concurrentes, avec leur preuve.
- Non-buts : rapport concurrent séparé ou partageable (Raji a choisi « dans ses Sujets ») ; tableau page ↔ mot dans la fiche Veille ; nouvel outil payant (DataForSEO, Open SEO) ; mesure de durée contre PushRank dans ce chantier (mesurée après mise en ligne, à la main).
- Anti-buts : un interdit (licence, enseigne, âge de peluche) contournable ; une intention ou une position inventée quand Ubersuggest ne la donne pas (absente = pas de lettre, jamais une devinette) ; un appel Ubersuggest de plus par mot-clé.

## Contraintes

- Aucun état simulé (règle Cortex) ; copie en français, zéro cadratin.
- Budget Ubersuggest de « Proposer » inchangé : 12 rapports par passage (`MAX_RAPPORTS`), bail `ubersuggest_serp`.
- Migration Supabase : appliquée en prod par `supabase db push` seulement après le « go » de Raji pour ce chantier.
- Chaque lot passe `npx vitest run`, `npx next build`, puis fusion et déploiement sur « go » de Raji (recette `deploy-cortex-enchaine-sur-le-push`).

## Approches

1. **Intention et pages données par Ubersuggest** (retenue). L'intention est déjà dans les rapports que Cortex paie : `search_intent` (texte) dans `keyword_overview`, `searchIntent` (codes 1 à 4) dans `keyword_suggestions` ; Cortex la jette à la lecture. Les pages concurrentes viennent de `domain_keywords` (un rapport par domaine : mot, position, url, volume, difficulté, intention ; relevé le 21/11, `src/lib/veille/fixtures/ubersuggest-domain-keywords-chateliers.json`), qui remplace `competitors` dans la collecte concurrents, à coût égal.
2. Intention déduite du top 10 Google (proposée le 06/12 puis écartée) : une analyse SERP par mot, lente, souvent « Analyse Google occupée » ; Ubersuggest la donne gratis.
3. Pages via `domain_overview` déjà mesuré par la Veille : rend 3 mots sur 14 pour chateliers, trop maigre.

## Lot 1 : flux façon PushRank et lettre d'intention

### Écarts

- `interdits` reste bloquant. `brief` reste bloquant (garde technique : depuis `intentionDuType`, il ne se déclenche plus).
- `type_page`, `cannibalisation`, `doublon`, `mot_de_passe` : leur état « bloque » devient « avertissement » (le détail reste, mot pour mot). `statutDesEcarts` ne compte plus que `interdits` et `brief`.
- `redigerSujet(id)` : s'il reste des avertissements non acquittés, rend `{ statut: "pret", avertissements }` sans lancer. La fenêtre les liste avec « Rédiger quand même » (un clic, aucune raison à taper) et « Ouvrir la fiche ».
- « Rédiger quand même » → `redigerQuandMeme(id)` : écrit une levée par règle en avertissement, raison fixe « Rédigé quand même », puis lance. Les levées existantes servent déjà à la chaîne (`chaine.ts`, `typePage.leve`) : la porte qualité ne rebloque pas.
- Disparaît : le champ raison et `passerOutreEtRediger` (remplacé). `leverEcart` accepte les quatre règles en avertissement.
- Rédaction de nuit (`lib/nuit/etapes.ts`, qui lance tout sujet `pret`) : elle saute les sujets qui portent un avertissement non acquitté ; ils attendent « Rédiger quand même ». Décision de Raji, 06/12. Le filtre vit dans la sélection de la nuit, pas dans `statutDesEcarts` (`pret` garde son sens : aucun blocage).
- La porte qualité ne lit que la levée `type_page` (`gate.ts`, `chaine.ts`) ; les levées des trois autres règles sont une trace, aucun changement de porte pour elles. *Appel du concepteur.*
- Un sujet `pret` qui porte des avertissements non acquittés l'affiche partout où `pret` s'affiche (ligne Sujets, `ProposeIlot`, calendrier) : « N avertissement(s) » à côté du statut. *Appel du concepteur.*

### Recherche sans article concurrent

- `longueurCible` sans article mesurable rend la longueur par défaut au lieu de null : 1 200 mots × facteur de la niche (courte, standard, longue), plancher 800, 4 H2. *Appel du concepteur : 1 200 mots, valeur non mesurée, à corriger si Raji en veut une autre.*
- Dégradation ajoutée : « Longueur par défaut : aucun article concurrent mesurable ». `RAISON_SANS_CIBLE` et la sortie `echec_redaction` de l'étape recherche disparaissent.

### Cause d'un échec

- `POST /api/articles/avancer` (seule méthode existante) rend aussi `raison` (déjà en base sur l'article) ; `Suivi` la porte ; la fenêtre « Rédaction échouée » et la ligne de sujet l'affichent telle quelle.

### Lettre d'intention

- Valeurs : le type `Intention` existant de `lib/niches/ubersuggest.ts` (`information`, `navigation`, `comparaison`, `achat`). Lettres : **I** information (bleu), **C** comparaison (ambre), **T** achat (vert, « transactionnel »), **N** navigation (gris). Couleurs prises dans les jetons Cortex existants ; texte complet en `title` et pour les lecteurs d'écran.
- Stockage : colonne `intention text null` sur `cortex_mots_cles` (migration). Remplie par la lecture de `keyword_suggestions`, de `keyword_overview` (`apercuMotCle`, dans `completerVolumes`) et de `domain_keywords` (lot 2). `google_suggestions` n'en donne pas : ces mots la reçoivent par `keyword_overview` quand leur volume est complété.
- Lecture *(appel du concepteur)* : codes `searchIntent` par `CODES` existant ; un seul code → sa valeur, plusieurs codes → null (l'ordre d'Ubersuggest n'est pas documenté, absent vaut mieux que deviné). Texte `search_intent` sans casse, par préfixe : `inform` → information, `navig` → navigation, `commerc` → comparaison, `transac` → achat ; autre → null. Fixtures vues : « Transactional » ; l'appel en lecture du lot 2 relève les autres valeurs.
- Mot déjà en base : un nouveau rapport qui donne une intention remplit la colonne si elle est null (mise à jour, `ajouterMots` ne fait aujourd'hui qu'insérer) ; une valeur présente n'est jamais écrasée par null.
- Sujet : à sa création depuis un mot-clé (plan du mois, `creerSujetDepuisMotCle`), `sujet.intention` prend la correspondance information → informationnel, comparaison → comparatif, achat → transactionnel. Sinon, comme aujourd'hui (`intentionDuType`). La lettre d'un sujet se lit sur `sujet.intention` (I, C, T).
- `navigation` : le plan du mois ne propose pas de sujet sur ce mot (raison d'écart « Recherche de marque »).
- Affichage : colonne « Intention » dans Mots-clés et dans la liste des Sujets ; sans valeur, rien (pas de lettre grise par défaut).

## Lot 2 : pages concurrentes dans Sujets

- Avant de coder (première tâche du lot 2) : un appel `domain_keywords` en lecture sur un gros concurrent suivi (zooplus.fr ou wanimo.com), par le serveur MCP Ubersuggest, 1 rapport, pour fixer la forme réelle : arguments de limite ou de tri, ordre des lignes, valeurs de `search_intent` (même règle que la mémoire `shopify-graphql-valider-sur-le-vrai-schema`). La réponse devient la fixture de test. Si la réponse n'est pas triée par position, le filtre ≤ 10 s'applique sur ce qu'elle rend, sans appel de plus.
- `OutilLecture` gagne `domain_keywords`. `collecterConcurrents` l'appelle à la place de `competitors` : 1 rapport par domaine, `MAX_CONCURRENTS` 2 → 5, toujours dans les 12 rapports.
- Réponse gardée 30 jours par domaine (même durée que `cortex_veille_trafic`). *Appel du concepteur :* la réserve de rapports faite avant les suggestions (`demarrage.ts`, `MAX_RAPPORTS - domaines.length`) ne compte que les domaines sans réponse fraîche ; premier passage à 5 domaines neufs : 7 rapports aux suggestions, accepté.
- Les 5 domaines : les boutiques suivies de la niche, triées par visites Google mesurées (`cortex_veille_trafic`, décroissant ; non mesurées en dernier), puis par nom. *Appel du concepteur : « les concurrents qui rankent le plus ».*
- Filtre : position ≤ 10, intention ≠ navigation, mot passé par `lireSaisie` (mêmes refus qu'aujourd'hui).
- Preuve : colonne `preuve jsonb null` sur `cortex_mots_cles`, `{ domaine, url, position, volume, le }` ; la meilleure position gagne si plusieurs concurrents classent le mot ; un mot déjà en base reçoit la preuve si elle est meilleure ou si l'ancienne a plus de 30 jours.
- Sujets : un sujet dont le mot-clé porte une preuve l'affiche sous son titre, « zooplus.fr/… · 3ᵉ · 2 400/mois » (url raccourcie au chemin, lien externe `rel="noopener noreferrer"`). La fenêtre de Proposer compte ces idées dans « Chercher des idées chez Ubersuggest », sans étape nouvelle.

## Laissé au constructeur

Noms de fonctions et de classes, découpage des composants, forme exacte du retour `{ statut, avertissements }`, emplacement de la fixture, nom de la table de cache `domain_keywords` (ou réutilisation d'une table existante si une convient).
