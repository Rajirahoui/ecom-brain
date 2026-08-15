# Arc de retour wiki → cerveaux — Plan d'implémentation

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Faire remonter dans les cerveaux 00, 01 et 04 la méthode que l'ingest a déposée dans le wiki, sans créer une seule arête entre les deux lobes ni une seule duplication.

**Architecture :** Trois passes identiques, une par cerveau, de la plus petite à la plus grosse. Chaque passe produit d'abord une **fiche de réconciliation** (l'agent classe, il ne tranche pas), puis Raji arbitre les cas `contredit` en une fois, puis l'agent écrit les décisions datées dans le cerveau. Un garde-fou mécanique écrit en tout premier rend la faute principale — le wikilink cerveau → wiki — impossible à commettre sans que le contrôle échoue.

**Tech Stack :** Python 3 sans dépendance externe (le vault ne porte pas de venv de test), Markdown Obsidian, git.

**Spec :** `docs/superpowers/specs/2026-08-15-arc-retour-wiki-cerveaux-design.md`

## Global Constraints

- Un fichier de cerveau ne porte **jamais** de wikilink vers une page `wiki/`. Seule exception : un **hub** (`00_Cerveau*.md`) peut lier `[[wiki/index]]` et `[[wiki/_SCHEMA]]` — c'est l'anneau de relais de `CLAUDE.md` règle 3.
- Toute citation d'une page wiki depuis un cerveau se fait en **chemin en code inline** : `` `wiki/concepts/Volume de recherche` ``.
- Toute décision promue porte une **date `AAAA-MM-JJ`** et **au moins un chemin `wiki/…`** dans le même paragraphe.
- Le cas **`contredit` n'est jamais tranché par l'agent**. Il remonte à Raji, groupé, jamais au fil de l'eau.
- Périmètre : **`00_CERVEAU_MERE` (5 pages), `04_CERVEAU_NICHE_ET_SOURCING` (30), `01_CERVEAU_INTENTION_ET_VEILLE` (38)**. TECHNIQUE, META et CREATION sont hors périmètre.
- **Aucun contenu de `wiki/` n'est modifié.** Ni corps, ni frontmatter.
- `python3 _Scripts/graph_audit.py` doit rendre **0 violation** et **742 arêtes uniques** à la fin, comme au début.
- Le wiki dit ce qu'une source **affirme** ; le cerveau dit ce que le vault **décide**. Ne jamais recopier une phrase du wiki dans un cerveau.

## File Structure

| Fichier | Responsabilité |
|---|---|
| `_Scripts/check_frontiere.py` *(créé)* | Les deux règles mécaniques de la frontière. Sortie 0 ou 1. |
| `_Scripts/test_check_frontiere.py` *(créé)* | Tests du précédent, style `test_route.py`. |
| `docs/superpowers/reconciliation/2026-08-15-00-MERE.md` *(créé)* | Fiche : 5 lignes, une par page. |
| `docs/superpowers/reconciliation/2026-08-15-04-NICHE.md` *(créé)* | Fiche : 30 lignes. |
| `docs/superpowers/reconciliation/2026-08-15-01-INTENTION.md` *(créé)* | Fiche : 38 lignes. |
| `00_CERVEAU_MERE/04_Conformité HALAL.md` *(modifié)* | Reçoit les décisions de conformité datées. |
| `04_CERVEAU_NICHE_ET_SOURCING/Validation_Niche_Google_SEO/Criteres_Volumes_et_Intention.md` *(modifié)* | Les critères G1-G8 reçoivent leurs ancrages chiffrés. |
| `01_CERVEAU_INTENTION_ET_VEILLE/…` *(modifié)* | Fichiers désignés par la fiche 01. |
| `.claude/commands/concept-extract.md` *(modifié)* | La question obligatoire, pour que la dette ne se recrée pas. |
| `_Systeme/Recette Knowledge Brain.md` *(modifié)* | Le gate d'ingest documente la nouvelle étape. |
| `📜 Journal sessions.md`, `🗂️ DASHBOARD.md` *(modifiés)* | Clôture de session. |

`docs/` est exclu de `graph_audit.py` : les fiches ne polluent pas la mesure.

---

### Task 1 : Le garde-fou mécanique

Il vient en premier parce qu'il rend la faute principale détectable **avant** qu'on écrive la première décision.

**Files:**
- Create: `_Scripts/check_frontiere.py`
- Test: `_Scripts/test_check_frontiere.py`

**Interfaces:**
- Consomme : rien.
- Produit : `liens_interdits(texte: str, noms: set[str], hub: bool) -> list[str]`, `citations_sans_date(texte: str) -> list[str]`, `pages_wiki() -> set[str]`, `main() -> int`. Les tâches 3, 5, 7 et 9 appellent `python3 _Scripts/check_frontiere.py` et exigent le code 0.

- [ ] **Step 1 : Écrire le test qui échoue**

```python
#!/usr/bin/env python3
"""Tests de _Scripts/check_frontiere.py — la frontiere wiki <-> cerveaux.

Lancer : python3 _Scripts/test_check_frontiere.py
Zero dependance externe : ce vault ne porte pas de venv de test.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import check_frontiere as cf  # noqa: E402

FAILED = []


def check(nom, condition, detail=""):
    if condition:
        print(f"  ok   {nom}")
    else:
        print(f"  FAIL {nom} {detail}")
        FAILED.append(nom)


NOMS = {
    "Validation de niche",
    "wiki/concepts/Validation de niche",
    "index",
    "wiki/index",
    "_SCHEMA",
    "wiki/_SCHEMA",
}


def main():
    print("regle 1 — aucun wikilink cerveau -> wiki")
    check("un wikilink vers une page wiki est refuse",
          cf.liens_interdits("voir [[Validation de niche]] pour le detail", NOMS, hub=False)
          == ["Validation de niche"])
    check("le meme contenu cite en chemin inline passe",
          cf.liens_interdits("voir `wiki/concepts/Validation de niche`", NOMS, hub=False) == [])
    check("un hub garde le droit de lier wiki/index (anneau de relais)",
          cf.liens_interdits("relais vers [[wiki/index]]", NOMS, hub=True) == [])
    check("un hub garde le droit de lier wiki/_SCHEMA",
          cf.liens_interdits("[[wiki/_SCHEMA]]", NOMS, hub=True) == [])
    check("un fichier non-hub ne peut pas lier wiki/index",
          cf.liens_interdits("[[wiki/index]]", NOMS, hub=False) == ["wiki/index"])
    check("un lien vers un fichier hors wiki n'est pas concerne",
          cf.liens_interdits("[[02_CERVEAU_CREATION_ET_CONVERSION/BRIEF NICHE (template)]]",
                             NOMS, hub=False) == [])

    print("regle 2 — toute citation wiki vit dans un paragraphe date")
    check("une citation datee passe",
          cf.citations_sans_date(
              "Plancher retenu : 30 000. Decision du 2026-08-15. "
              "Sources : `wiki/concepts/Volume de recherche`.") == [])
    check("une citation sans date est signalee",
          cf.citations_sans_date("Plancher 30 000, cf `wiki/concepts/Volume de recherche`.")
          == ["wiki/concepts/Volume de recherche"])
    check("la date doit etre dans le meme paragraphe",
          cf.citations_sans_date(
              "Decision du 2026-08-15.\n\nPlancher, cf `wiki/concepts/Volume de recherche`.")
          == ["wiki/concepts/Volume de recherche"])
    check("un paragraphe sans citation wiki n'est jamais signale",
          cf.citations_sans_date("Un paragraphe ordinaire, sans citation.") == [])

    print("le vault reel")
    check("pages_wiki trouve les pages du wiki", len(cf.pages_wiki()) > 100)
    check("le vault passe le controle aujourd'hui", cf.main() == 0)

    print()
    if FAILED:
        print(f"{len(FAILED)} test(s) en echec : {', '.join(FAILED)}")
        return 1
    print("tous les tests passent")
    return 0


if __name__ == "__main__":
    sys.exit(main())
```

- [ ] **Step 2 : Lancer le test pour vérifier qu'il échoue**

Run : `python3 _Scripts/test_check_frontiere.py`
Attendu : `ModuleNotFoundError: No module named 'check_frontiere'`

- [ ] **Step 3 : Écrire l'implémentation minimale**

```python
#!/usr/bin/env python3
"""Verifie la frontiere wiki <-> cerveaux.

Spec : docs/superpowers/specs/2026-08-15-arc-retour-wiki-cerveaux-design.md

Deux regles mecaniques :
  1. un fichier de cerveau ne wikilinke jamais une page wiki — sinon les deux
     lobes se recousent et le graph refait une boule par un autre chemin.
     Exception : un hub (00_Cerveau*.md) porte l'anneau de relais vers
     wiki/index et wiki/_SCHEMA, autorise par CLAUDE.md regle 3.
  2. toute citation d'un chemin wiki/... depuis un cerveau vit dans un
     paragraphe qui porte une date — une decision sans date n'est pas une
     decision, c'est une recopie.

Lancer : python3 _Scripts/check_frontiere.py
Zero dependance externe.
"""

import re
import sys
from pathlib import Path

VAULT = Path(__file__).resolve().parent.parent

CERVEAUX = [
    "00_CERVEAU_MERE",
    "01_CERVEAU_INTENTION_ET_VEILLE",
    "02_CERVEAU_CREATION_ET_CONVERSION",
    "03_CERVEAU_TECHNIQUE_ET_EXPERIENCE",
    "04_CERVEAU_NICHE_ET_SOURCING",
    "05_CERVEAU_META_ADS",
]

# l'anneau de relais : seul un hub franchit son lobe vers le wiki
ANNEAU = {"index", "wiki/index", "_SCHEMA", "wiki/_SCHEMA"}

WIKILINK = re.compile(r"\[\[([^\]|#]+)")
CHEMIN_WIKI = re.compile(r"`(wiki/[^`]+)`")
DATE = re.compile(r"\b20\d\d-\d\d-\d\d\b")


def pages_wiki():
    """Noms sous lesquels Obsidian peut resoudre une page wiki."""
    noms = set()
    for p in (VAULT / "wiki").rglob("*.md"):
        noms.add(p.stem)
        noms.add(str(p.relative_to(VAULT)).removesuffix(".md"))
    return noms


def liens_interdits(texte, noms, hub):
    trouves = []
    for cible in WIKILINK.findall(texte):
        cible = cible.strip()
        if hub and cible in ANNEAU:
            continue
        if cible in noms or cible.startswith("wiki/"):
            trouves.append(cible)
    return trouves


def citations_sans_date(texte):
    fautes = []
    for para in re.split(r"\n\s*\n", texte):
        if DATE.search(para):
            continue
        fautes.extend(CHEMIN_WIKI.findall(para))
    return fautes


def main():
    noms = pages_wiki()
    erreurs = 0
    for dossier in CERVEAUX:
        for p in sorted((VAULT / dossier).rglob("*.md")):
            texte = p.read_text(encoding="utf-8")
            rel = p.relative_to(VAULT)
            hub = p.name.startswith("00_Cerveau")
            for cible in liens_interdits(texte, noms, hub):
                print(f"  LIEN INTERDIT       {rel} -> [[{cible}]]")
                erreurs += 1
            for chemin in citations_sans_date(texte):
                print(f"  CITATION SANS DATE  {rel} -> `{chemin}`")
                erreurs += 1
    if erreurs:
        print(f"\n{erreurs} violation(s) de la frontiere")
        return 1
    print("frontiere respectee : 0 wikilink cerveau->wiki, 0 citation sans date")
    return 0


if __name__ == "__main__":
    sys.exit(main())
```

- [ ] **Step 4 : Lancer le test pour vérifier qu'il passe**

Run : `python3 _Scripts/test_check_frontiere.py`
Attendu : `tous les tests passent`

Si `le vault passe le controle aujourd'hui` échoue, **ne pas relâcher la règle** : lire la violation. Soit c'est un vrai franchissement préexistant à corriger, soit c'est une exception d'anneau non prévue — dans ce cas ajouter le cas au test avant de toucher au script.

- [ ] **Step 5 : Commit**

```bash
git add _Scripts/check_frontiere.py _Scripts/test_check_frontiere.py
git commit -m "Make the wiki/brain boundary mechanically checkable before writing any decision"
```

---

### Task 2 : Fiche de réconciliation — `00_CERVEAU_MERE` (5 pages)

Le plus petit périmètre, et le plus grave : ces 5 pages touchent le gate HALAL, qui a valeur de veto. On valide la méthode ici avant de la lancer sur 38 pages.

**Files:**
- Create: `docs/superpowers/reconciliation/2026-08-15-00-MERE.md`
- Lire (sans modifier) : `wiki/concepts/Délai de livraison annoncé.md`, `wiki/concepts/Fausse urgence.md`, `wiki/concepts/PBN.md`, `wiki/concepts/Preuve invérifiable.md`, `wiki/concepts/Rétractation 14 jours.md`, `00_CERVEAU_MERE/04_Conformité HALAL.md`, `00_CERVEAU_MERE/01_Constantes_Operateur.md`

**Interfaces:**
- Consomme : rien du code.
- Produit : une fiche au format ci-dessous. Les tâches 4 et 6 réutilisent **exactement** ce format ; la tâche 3 la consomme.

- [ ] **Step 1 : Lister les 5 pages du périmètre**

Run :
```bash
cd "/Users/rajirahoui/Documents/Ecom Brain" && python3 - <<'PY'
import re, pathlib
for p in sorted(pathlib.Path("wiki/concepts").glob("*.md")) + sorted(pathlib.Path("wiki/entities").glob("*.md")):
    t = p.read_text(encoding="utf-8")
    m = re.search(r"^cerveaux:\s*\[(.*?)\]\s*$", t, re.M)
    if m and "MERE" in m.group(1):
        print(p.stem)
PY
```
Attendu : exactement 5 lignes — `Délai de livraison annoncé`, `Fausse urgence`, `PBN`, `Preuve invérifiable`, `Rétractation 14 jours`.

- [ ] **Step 2 : Lire les 5 pages wiki et les 2 fichiers du cerveau**

Lire intégralement, pas en diagonale : l'issue se décide sur ce que la page **affirme** contre ce que le cerveau **décide déjà**.

- [ ] **Step 3 : Écrire la fiche**

Format imposé, une ligne par page, aucune page omise :

```markdown
# Réconciliation — 00_CERVEAU_MERE

**Spec :** `docs/superpowers/specs/2026-08-15-arc-retour-wiki-cerveaux-design.md`
**Périmètre :** 5 pages portant `cerveaux: [… MERE …]`
**Règle :** l'agent classe, il ne tranche pas. Toute ligne `contredit` remonte à Raji.

| Page wiki | Issue | Ce que le cerveau gagne (ou pourquoi rien) | Fichier cible | Arbitrage Raji |
|---|---|---|---|---|
| `Délai de livraison annoncé` | précise | … | `00_CERVEAU_MERE/04_Conformité HALAL.md` | non |
| `Fausse urgence` | … | … | … | … |
| `PBN` | … | … | … | … |
| `Preuve invérifiable` | … | … | … | … |
| `Rétractation 14 jours` | … | … | … | … |

## Arbitrages à poser à Raji

1. **[titre court]** — ce que dit la source A, ce que dit la source B, ce que le cerveau décide aujourd'hui, et la question exacte posée à Raji.
```

Les `…` de ce gabarit sont à **remplir**, jamais à laisser. Les issues autorisées sont exactement : `confirme`, `précise`, `contredit`, `ajoute`.

- [ ] **Step 4 : Vérifier que la fiche est exhaustive et bien formée**

Run :
```bash
cd "/Users/rajirahoui/Documents/Ecom Brain" && python3 - <<'PY'
import re, pathlib
t = pathlib.Path("docs/superpowers/reconciliation/2026-08-15-00-MERE.md").read_text(encoding="utf-8")
lignes = [l for l in t.splitlines() if l.startswith("| `")]
issues = [l.split("|")[2].strip() for l in lignes]
print("lignes de page :", len(lignes))
print("issues hors liste :", [i for i in issues if i not in ("confirme", "précise", "contredit", "ajoute")])
print("cellules laissees vides :", sum(l.count("| … |") for l in lignes))
PY
```
Attendu : `lignes de page : 5`, `issues hors liste : []`, `cellules laissees vides : 0`.

- [ ] **Step 5 : Commit**

```bash
git add docs/superpowers/reconciliation/2026-08-15-00-MERE.md
git commit -m "Reconcile the five HALAL-gate concepts against what the mother brain already decides"
```

---

### Task 3 : Arbitrage Raji, puis écriture des décisions MERE

**Files:**
- Modify: `00_CERVEAU_MERE/04_Conformité HALAL.md`
- Modify: `00_CERVEAU_MERE/01_Constantes_Operateur.md` (seulement si la fiche le désigne)

**Interfaces:**
- Consomme : la fiche de la tâche 2, et `python3 _Scripts/check_frontiere.py` de la tâche 1.
- Produit : le précédent de forme que les tâches 5 et 7 recopient.

- [ ] **Step 1 : Poser les arbitrages à Raji, groupés**

Présenter la section « Arbitrages à poser à Raji » de la fiche, en une seule fois. **Ne pas continuer sans réponse** : un veto tranché par l'agent est la faute que le § 9 de la spec nomme comme second risque.

- [ ] **Step 2 : Écrire les décisions dans le cerveau**

Forme imposée de chaque décision — la date et le chemin dans **le même paragraphe**, jamais de `[[…]]` :

```markdown
> [!check] Décision du 2026-08-15 — délai annoncé
> Le vault annonce un délai décomposé et constaté par commande test, jamais déclaré à l'avance.
> Sources et divergences : `wiki/concepts/Délai de livraison annoncé`.
```

Ne recopier **aucune** phrase du wiki : le wiki dit ce qu'une source affirme, le cerveau écrit ce que le vault décide.

- [ ] **Step 3 : Vérifier la frontière**

Run : `python3 _Scripts/check_frontiere.py`
Attendu : `frontiere respectee : 0 wikilink cerveau->wiki, 0 citation sans date`, code de sortie 0.

- [ ] **Step 4 : Vérifier que le graph n'a pas bougé**

Run : `python3 _Scripts/graph_audit.py`
Attendu : `742` arêtes uniques, `violations de la discipline de liens : 0`.

- [ ] **Step 5 : Commit**

```bash
git add "00_CERVEAU_MERE"
git commit -m "Write the arbitrated HALAL decisions into the mother brain, dated and sourced by path"
```

---

### Task 4 : Fiche de réconciliation — `04_CERVEAU_NICHE_ET_SOURCING` (30 pages)

**Files:**
- Create: `docs/superpowers/reconciliation/2026-08-15-04-NICHE.md`
- Lire (sans modifier) : les 30 pages wiki du périmètre, `04_CERVEAU_NICHE_ET_SOURCING/Validation_Niche_Google_SEO/Criteres_Volumes_et_Intention.md`, `04_CERVEAU_NICHE_ET_SOURCING/00_Cerveau NICHE.md`, `04_CERVEAU_NICHE_ET_SOURCING/Validation_Niche_Meta_TikTok/`

**Interfaces:**
- Consomme : le format de fiche de la tâche 2.
- Produit : la fiche 04, consommée par la tâche 5.

- [ ] **Step 1 : Lister les 30 pages du périmètre**

Run :
```bash
cd "/Users/rajirahoui/Documents/Ecom Brain" && python3 - <<'PY'
import re, pathlib
for p in sorted(pathlib.Path("wiki/concepts").glob("*.md")) + sorted(pathlib.Path("wiki/entities").glob("*.md")):
    t = p.read_text(encoding="utf-8")
    m = re.search(r"^cerveaux:\s*\[(.*?)\]\s*$", t, re.M)
    if m and "NICHE" in m.group(1):
        print(p.stem)
PY
```
Attendu : exactement 30 lignes.

- [ ] **Step 2 : Cartographier les critères G1-G8 contre les chiffres du wiki**

Le cœur de la tâche. Pour chacun des 8 critères pondérés du cerveau, dire quel(s) concept(s) wiki lui donne(nt) un ancrage chiffré, ou aucun. Cas déjà identifiés dans la spec : G1 ← `Volume de recherche` + `Validation de niche` · G3 ← `Keyword difficulty` · G7 ← `CPC` · G8 ← `Panier moyen`.

- [ ] **Step 3 : Écrire la fiche au format de la tâche 2**

30 lignes, colonnes identiques. Ajouter une section « Ancrage des critères » sous la table :

```markdown
## Ancrage des critères G1-G8

| Critère | Bande qualitative actuelle | Ancrage chiffré proposé | Concept source | Arbitrage ? |
|---|---|---|---|---|
| G1 Volume FR réel | « 3 : tête solide + traîne large » | … | `wiki/concepts/Volume de recherche` | oui — plancher et outil |
```

- [ ] **Step 4 : Vérifier l'exhaustivité**

Run :
```bash
cd "/Users/rajirahoui/Documents/Ecom Brain" && python3 - <<'PY'
import re, pathlib
t = pathlib.Path("docs/superpowers/reconciliation/2026-08-15-04-NICHE.md").read_text(encoding="utf-8")
lignes = [l for l in t.splitlines() if l.startswith("| `")]
issues = [l.split("|")[2].strip() for l in lignes]
print("lignes de page :", len(lignes))
print("issues hors liste :", [i for i in issues if i not in ("confirme", "précise", "contredit", "ajoute")])
print("cellules laissees vides :", sum(l.count("| … |") for l in lignes))
PY
```
Attendu : `lignes de page : 30`, `issues hors liste : []`, `cellules laissees vides : 0`.

- [ ] **Step 5 : Commit**

```bash
git add docs/superpowers/reconciliation/2026-08-15-04-NICHE.md
git commit -m "Map the niche brain's qualitative bands onto the numbers the wiki actually holds"
```

---

### Task 5 : Arbitrage Raji, puis écriture des décisions 04

**Files:**
- Modify: `04_CERVEAU_NICHE_ET_SOURCING/Validation_Niche_Google_SEO/Criteres_Volumes_et_Intention.md`
- Modify: les autres fichiers de `04_` désignés par la fiche

**Interfaces:**
- Consomme : la fiche 04, la forme de décision de la tâche 3.
- Produit : une grille applicable — c'est le prérequis de l'ouverture de la première niche.

- [ ] **Step 1 : Poser l'arbitrage bloquant n° 1**

Le formuler exactement ainsi, parce que c'est celui sans lequel la grille reste inapplicable :

> Les sources divergent d'un facteur 2 sur le plancher de volume (15 000 contre 30 000), et Semrush sous-estime d'environ un tiers face à Google Keyword Planner (3 600 contre 5 400 sur le même mot-clé). Un seuil de 30 000 posé sur Semrush vaut ~45 000 en données Google.
> **Deux nombres à trancher : le plancher retenu, et l'outil de référence sur lequel il se mesure.**

Puis les autres arbitrages de la fiche, dans le même message.

- [ ] **Step 2 : Écrire les ancrages chiffrés dans la grille**

Chaque bande 0-3 concernée gagne son nombre, dans la forme de la tâche 3 (date + chemin, même paragraphe, jamais de `[[…]]`). Le libellé qualitatif reste : le chiffre l'**ancre**, il ne le remplace pas.

- [ ] **Step 3 : Vérifier la frontière**

Run : `python3 _Scripts/check_frontiere.py`
Attendu : code 0.

- [ ] **Step 4 : Vérifier qu'aucun critère couvert ne reste sans ancrage**

Run :
```bash
cd "/Users/rajirahoui/Documents/Ecom Brain" && grep -c "Décision du 2026-08-15" "04_CERVEAU_NICHE_ET_SOURCING/Validation_Niche_Google_SEO/Criteres_Volumes_et_Intention.md"
```
Attendu : un nombre égal au nombre de lignes « oui » ou « ancrage proposé » de la section « Ancrage des critères » de la fiche.

- [ ] **Step 5 : Commit**

```bash
git add "04_CERVEAU_NICHE_ET_SOURCING"
git commit -m "Anchor the niche validation grid on arbitrated numbers, with the reference tool fixed"
```

---

### Task 6 : Fiche de réconciliation — `01_CERVEAU_INTENTION_ET_VEILLE` (38 pages)

**Files:**
- Create: `docs/superpowers/reconciliation/2026-08-15-01-INTENTION.md`
- Lire (sans modifier) : les 38 pages wiki du périmètre et l'ensemble de `01_CERVEAU_INTENTION_ET_VEILLE/`

**Interfaces:**
- Consomme : le format de fiche de la tâche 2.
- Produit : la fiche 01, consommée par la tâche 7.

- [ ] **Step 1 : Lister les 38 pages du périmètre**

Run :
```bash
cd "/Users/rajirahoui/Documents/Ecom Brain" && python3 - <<'PY'
import re, pathlib
for p in sorted(pathlib.Path("wiki/concepts").glob("*.md")) + sorted(pathlib.Path("wiki/entities").glob("*.md")):
    t = p.read_text(encoding="utf-8")
    m = re.search(r"^cerveaux:\s*\[(.*?)\]\s*$", t, re.M)
    if m and "INTENTION" in m.group(1):
        print(p.stem)
PY
```
Attendu : exactement 38 lignes.

- [ ] **Step 2 : Écrire la fiche au format de la tâche 2**

38 lignes, colonnes identiques. Deux blocs thématiques attendus, à traiter séparément dans la fiche : l'autorité et le netlinking (`Backlink`, `Domaine référent`, `Authority Score`, `Ratio backlinks-trafic`, `PBN`, `Empreinte SEO`, `Exact match domain`) d'une part, l'acquisition Google (`CPC`, `ROAS`, `Stratégie d'enchère`, `Flux produit`, `Shopping Standard vs Performance Max`…) d'autre part.

- [ ] **Step 3 : Vérifier l'exhaustivité**

Run :
```bash
cd "/Users/rajirahoui/Documents/Ecom Brain" && python3 - <<'PY'
import re, pathlib
t = pathlib.Path("docs/superpowers/reconciliation/2026-08-15-01-INTENTION.md").read_text(encoding="utf-8")
lignes = [l for l in t.splitlines() if l.startswith("| `")]
issues = [l.split("|")[2].strip() for l in lignes]
print("lignes de page :", len(lignes))
print("issues hors liste :", [i for i in issues if i not in ("confirme", "précise", "contredit", "ajoute")])
print("cellules laissees vides :", sum(l.count("| … |") for l in lignes))
PY
```
Attendu : `lignes de page : 38`, `issues hors liste : []`, `cellules laissees vides : 0`.

- [ ] **Step 4 : Commit**

```bash
git add docs/superpowers/reconciliation/2026-08-15-01-INTENTION.md
git commit -m "Reconcile the 38 search-intent concepts against the intention brain"
```

---

### Task 7 : Arbitrage Raji, puis écriture des décisions 01

**Files:**
- Modify: les fichiers de `01_CERVEAU_INTENTION_ET_VEILLE/` désignés par la fiche

**Interfaces:**
- Consomme : la fiche 01, la forme de décision de la tâche 3.
- Produit : le cerveau 01 aligné, prérequis de l'étape 7a du pipeline.

- [ ] **Step 1 : Poser les arbitrages de la fiche 01, groupés**

Y figure au minimum le `Ratio backlinks-trafic` — c'est l'apport que le journal du 14/08 désigne comme principal (« dit si un concurrent est battable au lieu de mesurer sa taille ») et le cerveau 01 l'ignore totalement.

- [ ] **Step 2 : Écrire les décisions**

Forme de la tâche 3 : date et chemin dans le même paragraphe, jamais de `[[…]]`, aucune phrase recopiée du wiki.

- [ ] **Step 3 : Vérifier la frontière**

Run : `python3 _Scripts/check_frontiere.py`
Attendu : code 0.

- [ ] **Step 4 : Commit**

```bash
git add "01_CERVEAU_INTENTION_ET_VEILLE"
git commit -m "Give the intention brain the competitor-beatability ratio it never had"
```

---

### Task 8 : Verrouiller le gate d'ingest

Sans cette tâche, le module 09 recrée la dette qu'on vient de payer.

**Files:**
- Modify: `.claude/commands/concept-extract.md`
- Modify: `_Systeme/Recette Knowledge Brain.md`

**Interfaces:**
- Consomme : la forme de fiche de la tâche 2.
- Produit : la contrainte d'ingest que tout ingest ultérieur applique.

- [ ] **Step 1 : Ajouter la question obligatoire à `/concept-extract`**

Texte à insérer, après l'étape d'extraction et avant l'écriture :

```markdown
## Réconciliation (obligatoire — un ingest n'est pas terminé sans elle)

Pour chaque concept extrait, répondre : **est-ce que ça change ce qu'un cerveau DÉCIDE ?**

- non → le concept est simplement classé, rien de plus.
- oui → une ligne dans la fiche de réconciliation du cerveau que `cerveaux:` désigne, avec l'une des quatre issues : `confirme` · `précise` · `contredit` · `ajoute`.

Le wiki dit ce qu'une source **affirme**. Le cerveau dit ce que le vault **décide**, daté, en citant le chemin `wiki/…` en code inline — **jamais** en `[[wikilink]]`, ce qui recoudrait les deux lobes.

Un cas `contredit` ne se tranche **jamais** ici : il remonte à Raji.
```

- [ ] **Step 2 : Documenter l'étape dans la recette**

Ajouter la même contrainte, en une ligne, à la séquence d'ingest de `_Systeme/Recette Knowledge Brain.md`, avec un renvoi en chemin vers la spec.

- [ ] **Step 3 : Vérifier que le routage connaît l'étape**

Run : `python3 _Scripts/route.py --test "ingest du module 09"`
Attendu : la route INTELLIGENCE sort. Si elle ne mentionne pas la réconciliation, ajouter le mot-clé à la table § 3B de `00_CERVEAU_MERE/00_Orchestrateur.md`, puis `python3 _Scripts/test_route.py`.

- [ ] **Step 4 : Commit**

```bash
git add .claude/commands/concept-extract.md "_Systeme/Recette Knowledge Brain.md" "00_CERVEAU_MERE/00_Orchestrateur.md"
git commit -m "Make reconciliation part of the ingest gate so module 09 cannot rebuild the debt"
```

---

### Task 9 : Vérification finale et clôture de session

**Files:**
- Modify: `📜 Journal sessions.md`
- Modify: `🗂️ DASHBOARD.md`

**Interfaces:**
- Consomme : tout ce qui précède.
- Produit : l'état vérifié, et la prochaine action pointée sur l'ouverture de la première niche.

- [ ] **Step 1 : Lancer les trois contrôles**

Run :
```bash
cd "/Users/rajirahoui/Documents/Ecom Brain" \
  && python3 _Scripts/test_check_frontiere.py \
  && python3 _Scripts/check_frontiere.py \
  && python3 _Scripts/test_route.py \
  && python3 _Scripts/graph_audit.py | head -8
```
Attendu : tous les tests passent · frontière respectée · `742` arêtes uniques · `violations de la discipline de liens : 0`.

Une arête en plus signifie qu'un wikilink cerveau → wiki est passé : le retrouver avec `check_frontiere.py` avant de continuer.

- [ ] **Step 2 : Vérifier qu'aucun contenu wiki n'a été modifié**

Run : `git diff --stat <sha-de-depart> -- wiki/`
Attendu : **sortie vide**. La spec l'exige au § 8 ; toute ligne ici est une violation de périmètre à annuler.

- [ ] **Step 3 : Écrire l'entrée de journal**

Une entrée datée du 2026-08-15 : ce qui a été réconcilié, les arbitrages que Raji a tranchés avec leurs valeurs, et ce qui reste différé (TECHNIQUE, META, CREATION).

- [ ] **Step 4 : Repointer la Prochaine action du DASHBOARD**

Elle passe de l'ingest du module 09 à **l'ouverture de la première niche** (décision de Raji du 2026-08-15), avec la mention que la grille 04 est désormais chiffrée et applicable.

- [ ] **Step 5 : Commit**

```bash
git add "📜 Journal sessions.md" "🗂️ DASHBOARD.md"
git commit -m "Close the reconciliation session and point the vault at its first niche"
```

---

## Ce que ce plan ne fait pas

- Les cerveaux TECHNIQUE, META et CREATION (48 rattachements) : différés jusqu'à leur étape de pipeline.
- Le squelette de 6 topics et `Wiki.base` : **plan séparé**, à écrire après celui-ci, sur la spec `2026-08-15-wiki-topics-design.md` déjà validée.
- L'ingest des modules 09 et 13.
- La promotion `asserted → verified` : elle n'existe que par la boucle de feedback d'un store réel.
