---
description: Accueille un nouvel opérateur dans le vault partagé — questions cochables, branche git dédiée, profil et prochaine action
argument-hint: (aucun argument)
allowed-tools: Bash(git status:*), Bash(git config:*), Bash(git branch:*), Bash(git checkout:*), Bash(git pull:*), Bash(git add:*), Bash(git commit:*), Bash(ls:*), Read, Write, Glob
---

Mode **ATELIER**. Cette commande ne fait avancer aucune niche : elle installe une personne dans le vault. Elle ne touche ni `_Scripts/`, ni `00_CERVEAU_MERE/`, ni `Niches/`, ni `wiki/`. Elle écrit **un seul fichier** et crée **une seule branche**.

Public : quelqu'un à qui Raji a partagé ce vault pour monter **son** store avec la méthode. Les niches `arbre-a-chat` et `doudou-peluche` restent en place — ce sont les seuls exemples remplis du vault, elles servent de référence, pas de terrain de jeu.

## Étape 1 — Garde-fous (avant toute question)

```bash
git status --porcelain
ls "👤 OPÉRATEUR.md" 2>/dev/null
git config user.name
```

- **Arbre sale** → s'arrêter. Lister les fichiers modifiés et dire : « committe ou remise ces changements, puis relance `/setup` ». Ne jamais créer une branche par-dessus du travail non committé.
- **`👤 OPÉRATEUR.md` existe déjà** → s'arrêter. Le lire, l'afficher, et demander si on le met à jour (mêmes questions, même fichier réécrit, pas de nouvelle branche) plutôt que d'ouvrir une seconde branche. Un opérateur = une branche = un profil.
- **`git config user.name` vide** → demander le prénom, et le dire : sans identité git, les commits seront anonymes.

Le prénom vient de `git config user.name` (premier mot, en kebab-case, accents retirés). Ne pas le demander si git le donne.

## Étape 2 — Questions (cochables, jamais ouvertes)

Deux appels `AskUserQuestion`. Toute réponse est un choix dans une liste — l'opérateur coche, il ne rédige pas.

**Premier appel (4 questions)**

| Question | Options |
|---|---|
| Où tu en es en e-commerce ? | jamais vendu · quelques ventes · déjà rentable · revendeur ou agence |
| Objectif à 90 jours ? | premier store en ligne · scaler un store existant · apprendre la méthode sans lancer |
| Canal visé ? | Google / SEO (la demande existe déjà) · Meta / TikTok (créer la demande) · les deux |
| Temps par semaine ? | moins de 5 h · 5 à 15 h · 15 à 30 h · plein temps |

**Second appel (2 questions)**

| Question | Options |
|---|---|
| Budget de départ ? | 0 à 200 € · 200 à 1 000 € · 1 000 à 5 000 € · plus de 5 000 € |
| Niche en tête ? | j'ai une idée · à trouver |

Rédiger chaque option avec une description d'une phrase qui dit ce que le choix **change**, pas ce qu'il signifie. Exemple pour « jamais vendu » : « on démarre à l'étape 0 du PLAYBOOK, et le cerveau 05 (Meta Ads) reste fermé tant qu'aucun store n'est live ».

## Étape 3 — Branche dédiée

```bash
git checkout main
git pull --ff-only   # non bloquant : si le remote est injoignable ou en lecture seule, continuer et le dire
git checkout -b operateur/<prenom>
```

Si `operateur/<prenom>` existe déjà, suffixer `-2`, `-3`… et le signaler. Ne jamais écraser une branche existante, ne jamais travailler sur `main`.

## Étape 4 — Écrire `👤 OPÉRATEUR.md` à la racine

Frontmatter :

```yaml
type: operateur
prenom: <prenom>
niveau: <jamais-vendu | quelques-ventes | rentable | revendeur>
objectif_90j: <premier-store | scaler | apprendre>
canal: <google | meta | les-deux>
temps_semaine: <-5h | 5-15h | 15-30h | plein-temps>
budget: <0-200 | 200-1000 | 1000-5000 | 5000+>
niche_en_tete: <oui | non>
branche: operateur/<prenom>
cree_le: <AAAA-MM-JJ>
```

Corps, dans cet ordre :

1. **Une ligne** qui résume le profil en français courant.
2. **⏭️ Prochaine action** — une seule ligne, l'étape exacte du pipeline (étape 5 ci-dessous).
3. **Ce qui est fermé** — les portes que ses réponses referment, une puce chacune, avec la raison. Règles de dérivation :
   - `niveau: jamais-vendu` → cerveau 05 (Meta Ads) fermé tant qu'aucun store n'est live. Payer pour du trafic avant d'avoir une page qui convertit, c'est acheter la preuve qu'elle ne convertit pas.
   - `canal: meta` → grille de validation **impulsion** du cerveau 04, pas la grille Google. Un produit qui marche en recherche ne marche pas forcément en interruption.
   - `canal: google` → grille Google du cerveau 04 (volume, plancher détail FR, sourçabilité).
   - `temps_semaine: -5h` ou `5-15h` → une seule niche ouverte à la fois. Deux niches en parallèle à ce rythme, aucune n'arrive au SHIP GATE.
   - `objectif_90j: apprendre` → pas d'intake niche. Lecture du PLAYBOOK puis du wiki, rien à construire.
   - `budget: 0-200` → pas de budget publicitaire. Canal organique seulement, quel que soit le canal coché.
4. **Les trois règles qui ne se négocient pas**, citées en une ligne chacune avec leur chemin en code inline : gate HALAL (`00_CERVEAU_MERE/04_Conformité HALAL`), SHIP GATE (`00_CERVEAU_MERE/05_SHIP GATE`), anti-doublon avant d'ouvrir une niche.
5. **Comment reprendre** — « où en sommes-nous » relit ce fichier puis `🗂️ DASHBOARD.md`.

**Discipline de liens** : ce fichier est à la racine, il ne lie donc **que des hubs** (les 6 cerveaux, `wiki/index`, `wiki/_SCHEMA`) et les autres fichiers racine. `📖 PLAYBOOK`, `🗂️ DASHBOARD`, `CLAUDE.md` se citent en **chemin simple en code inline**, jamais en `[[wikilink]]` — voir `CLAUDE.md` § Discipline de liens.

## Étape 5 — Dériver la prochaine action

Une seule ligne, lue directement des réponses :

| Réponses | Prochaine action |
|---|---|
| `apprendre` (quel que soit le reste) | Lire `📖 PLAYBOOK.md` en entier, puis `wiki/index.md`. Ne rien construire avant d'avoir une niche en tête. |
| `niche_en_tete: non` | PLAYBOOK étape 0 (anti-doublon contre `🗂️ DASHBOARD.md`) puis étape 1, intake niche avec le cerveau `04_CERVEAU_NICHE_ET_SOURCING`. |
| `niche_en_tete: oui` | PLAYBOOK étape 0 (anti-doublon) puis étape 1, passer la niche à la grille du cerveau 04 — canal coché. Elle peut mourir là, c'est le but du filtre amont. |
| `scaler` | Pas d'intake. Ouvrir `Niches/<niche>/_index.md`, lire le statut, reprendre à l'étape marquée. Si la niche n'existe pas encore dans le vault, la créer depuis `04_CERVEAU_NICHE_ET_SOURCING/Niche — index (template)`. |

## Étape 6 — Commit

```bash
git add "👤 OPÉRATEUR.md"
git commit -m "chore(setup): profil opérateur <prenom>"
```

## Étape 7 — Rendre compte (court)

Trois lignes, pas plus :

1. Branche créée, son nom.
2. La prochaine action, mot pour mot.
3. Ce qui est fermé, en une phrase.

Puis s'arrêter. `/setup` n'enchaîne jamais sur l'étape suivante du pipeline — c'est une session à part, et le pré-vol de `CLAUDE.md` § 1 s'applique à elle.

## Ce que cette commande ne fait pas

- Elle ne verrouille rien techniquement. L'interdiction du cerveau 05 est une consigne écrite dans le profil, pas un garde-fou dans `_Scripts/route.py`.
- Elle ne vide pas `🗂️ DASHBOARD.md` : ses tables lisent le frontmatter de `Niches/*/_index.md` via la Base, elles se repeupleraient toutes seules. Le DASHBOARD reste l'historique de Raji, le profil est le tracker de l'opérateur.
- Elle ne pousse pas la branche. Si l'opérateur a un accès en écriture au remote, `git push -u origin operateur/<prenom>` est son geste, pas le nôtre.
