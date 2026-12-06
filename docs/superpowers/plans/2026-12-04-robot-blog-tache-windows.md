# Robot blog tabouret en tâche Windows — plan

> Exécution : native, par Claude dans la session (mémoire « pas de sous-agents pour la production »).

**Goal:** le robot blog (étapes 1 à 13 de `Niches/tabouret-de-bar/blog/Recette robot blog.md`) tourne chaque jour par une tâche planifiée Windows, sans VS Code, et reprend après un redémarrage.

**Architecture:** `_Scripts/robot_blog_tabouret.py passe` décide sans IA ce qu'il reste à faire, lance `claude -p` pour les étapes 1 à 12 et fait lui-même l'étape 13. Une tâche planifiée (10 h 47 + toutes les heures + ouverture de session) l'appelle par `pythonw.exe`.

**Tech Stack:** Python 3.12 (pytest), PowerShell 5.1 (`Register-ScheduledTask`), Claude Code CLI 2.1.

**Spec:** `docs/superpowers/specs/2026-12-04-robot-blog-tache-windows-design.md`

## Global Constraints

- Heure de départ de la partie Claude : 10 h 47 (heure locale). 3 essais Claude par jour au plus.
- `claude -p … --permission-mode auto`, jamais `--dangerously-skip-permissions`.
- Prompt limité aux étapes 1 à 12 ; l'étape 13 est faite par le script.
- Journaux et état hors vault : `~/.claude/robot-blog/`.
- Un seul `gsc_indexer.mjs` à la fois ; une seule passe à la fois (verrou, 4 h).

## Review Focus

- Verrou laissé par une passe tuée (PID mort) : la passe suivante doit le reprendre.
- Changement de jour : le compteur d'essais repart à 0 le lendemain.
- Avant 10 h 47 (ouverture de session à 8 h) : pas de Claude, mais l'indexation peut partir.
- `tb_blog.py etat` en échec (jeton expiré, réseau) : ne pas lancer Claude sur une lecture ratée ? Si, compter comme « pas fait » : Claude refait l'étape 1 (jeton) lui-même.
- Chrome 9260 sans onglet Search Console : l'ouvrir avant le robot.

---

### Task 1: décisions pures + tests

**Files:** Create `_Scripts/robot_blog_tabouret.py`, `_Scripts/test_robot_blog_tabouret.py`

**Interfaces (produces):**
- `doit_lancer_claude(article_fait: bool, produit_fait: bool, essais: int, maintenant: datetime) -> tuple[bool, str]`
- `essais_du_jour(etat: dict, jour: str) -> int` ; `noter_essai(etat: dict, jour: str) -> dict` (ne garde que le jour courant)
- `verrou_libre(verrou: dict | None, pid_vivant: Callable[[int], bool], maintenant: datetime) -> bool`
- `indexation_a_lancer(code_liste: int, sortie_liste: str) -> bool`

- [ ] Tests : les deux faits → False ; 10 h 46 → False « avant 10 h 47 » ; 10 h 47 + article pas fait → True ; 3 essais → False ; essais d'hier ignorés ; verrou None → libre, PID mort → libre, PID vivant < 4 h → pris, PID vivant > 4 h → libre ; liste code 4 → False, « 0 page(s) » → False, « 5 page(s) » code 0 → True.
- [ ] `python -m pytest _Scripts/test_robot_blog_tabouret.py -q` : échec, puis code, puis vert.

### Task 2: la passe (effets de bord) + essai réel à blanc

**Files:** Modify `_Scripts/robot_blog_tabouret.py` (commande `passe`, `--a-blanc` qui journalise les décisions sans lancer Claude ni le robot GSC).

- [ ] `chrome_pret(port, profil, url) -> bool` (relance si `/json/version` ne répond pas, 30 s d'attente) ; onglet Search Console ouvert s'il manque.
- [ ] `python _Scripts/robot_blog_tabouret.py passe --a-blanc` : journal du jour montre article/produit pas faits, « avant 10 h 47 », indexation code 4.
- [ ] Vérifier `claude -p "Réponds juste OK" --permission-mode auto` depuis la racine du vault : sortie « OK », code 0.

### Task 3: tâche planifiée + bascule

**Files:** Create `_Scripts/robot_blog_tabouret_installer.ps1`.

- [ ] Tâche « Robot blog tabouret » : déclencheur quotidien 10:47 répété 1 h pendant 12 h, déclencheur ouverture de session (délai 5 min), `StartWhenAvailable`, `MultipleInstances IgnoreNew`, limite 4 h, action `pythonw.exe <vault>\_Scripts\robot_blog_tabouret.py passe`, dossier de travail = racine du vault.
- [ ] `Get-ScheduledTask "Robot blog tabouret"` : Ready, prochain déclenchement 10:47.
- [ ] Demander à la session `ecom-brain-reda-3f` (7270d7a8) de supprimer son cron `43ae6c5a`.
- [ ] Recette (bandeau + étape 13), mémoires `blog-tabouret-un-article-par-jour` et `produit-du-jour-apres-blog`, journal de session. Commit.
