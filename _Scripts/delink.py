#!/usr/bin/env python3
"""Applique la discipline de liens de CLAUDE.md : degrade en texte simple tout
wikilink qui la viole.

Le graph Obsidian ne forme des amas que si les liens restent dans leur lobe.
Ce script ne supprime aucune information : il retire les doubles crochets et
garde le chemin complet en code inline. `[[03_.../design]]` devient
`` `03_.../design` ``, et `[[X|libelle]]` devient `libelle`.

Un lien SORTANT colle exactement autant qu'un lien entrant : le graph d'Obsidian
n'est pas oriente. C'est pour ca que la regle vaut aussi pour les index (fichiers
racine, _Systeme), qui pointaient l'interieur des cerveaux et recousaient tout.

Topologie visee (celle de la capture de reference) :
    orchestrateur  <->  les 5 hubs de cerveaux        (etoile centrale)
    chaque hub     <->  les fichiers de son cerveau   (un pissenlit par cerveau)
    wiki/index     <->  les pages du wiki             (un pissenlit de plus)

Autorise :
  1. lier un fichier du meme lobe
  2. lier le BRIEF NICHE (seul artefact partage, cf CLAUDE.md regle 5)
  3. pour un HUB seulement : lier l'orchestrateur et les autres hubs
  4. pour un fichier racine ou _Systeme : lier un hub ou un autre fichier racine

  python3 _Scripts/delink.py --dry-run   # voir sans rien changer
  python3 _Scripts/delink.py             # appliquer
"""

import argparse
import collections
import re
from pathlib import Path

VAULT = Path(__file__).resolve().parent.parent
# meme filtre que graph_audit.py : Obsidian ignore tout dossier commencant par un point
EXCLUDE = {"node_modules", "archi"}

ARTEFACT = "02_CERVEAU_CREATION_ET_CONVERSION/BRIEF NICHE (template).md"
ORCHESTRATEUR = "00_CERVEAU_MERE/00_Orchestrateur.md"
# le wiki a deux portes d'entree : le catalogue et le schema. CLAUDE.md route vers
# _SCHEMA des qu'on entre en mode INTELLIGENCE — le rendre non cliquable casserait le routage.
WIKI_HUBS = {"wiki/index.md", "wiki/_SCHEMA.md"}

# fichiers de navigation : ils indexent le vault entier, donc ils le recousent.
# Un lien sortant colle exactement autant qu'un lien entrant — le graph d'Obsidian
# n'a pas de sens. Ils ne gardent que les hubs.
NAVIGATION = {
    "CLAUDE.md", "📖 PLAYBOOK.md", "🗂️ DASHBOARD.md",
    "🚀 START HERE.md", "📜 Journal sessions.md",
}
# outillage transverse : meme probleme, meme traitement
OUTILLAGE = {"_Systeme"}

# capture : 1=prefixe ![[ ou [[ , 2=cible , 3=ancre eventuelle , 4=alias eventuel
# le pipe s'ecrit \| dans un tableau markdown : l'antislash appartient au separateur.
LINK = re.compile(r"(!?\[\[)([^\[\]|#^\\]+)((?:[#^][^\[\]|\\]*)?)(?:\\?\|([^\[\]]*))?\]\]")

# un wikilink entre backticks est deja une citation, pas un lien : Obsidian ne le
# resout pas et le degrader une seconde fois mangerait l'exemple ecrit dans CLAUDE.md.
CODE = re.compile(r"```.*?```|~~~.*?~~~|`[^`\n]*`", re.S)


def lobe(path):
    return path.split("/")[0] if "/" in path else "RACINE"


def is_cerveau(l):
    return len(l) > 2 and l[:2].isdigit() and "CERVEAU" in l


def is_hub(path):
    name = path.split("/")[-1]
    return (path == ORCHESTRATEUR or path in WIKI_HUBS
            or name.startswith("00_Cerveau "))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    def visible(p):
        rel = p.relative_to(VAULT)
        return not any(part.startswith(".") or part in EXCLUDE for part in rel.parts)

    files = [p for p in VAULT.rglob("*.md") if visible(p)]
    by_rel = {p.relative_to(VAULT).as_posix()[:-3]: p.relative_to(VAULT).as_posix()
              for p in files}
    by_base = collections.defaultdict(list)
    for p in files:
        by_base[p.stem].append(p.relative_to(VAULT).as_posix())

    def resolve(t):
        t = t.strip()
        if t.endswith(".md"):
            t = t[:-3]
        if t in by_rel:
            return by_rel[t]
        return by_base[t][0] if t in by_base else None

    def allowed(src, dst):
        ls, ld = lobe(src), lobe(dst)
        if ls == ld:
            return True                      # meme lobe : libre, c'est ce qui fait le pissenlit
        if dst == ARTEFACT:
            return True                      # artefact partage (CLAUDE.md regle 5)

        if is_cerveau(ls):
            if is_hub(src) and is_hub(dst):
                return True                  # etoile centrale hub <-> hub
            return False

        if ls == "RACINE" or ls in OUTILLAGE:
            # un index qui pointe 15 fichiers de cerveaux recoud 15 lobes.
            # il ne garde que les hubs et les autres fichiers de navigation.
            return is_hub(dst) or dst in NAVIGATION

        return True                          # wiki, raw, Niches : hors perimetre

    total = 0
    per_file = collections.Counter()
    for p in files:
        src = p.relative_to(VAULT).as_posix()
        text = p.read_text(encoding="utf-8")
        spans = [(c.start(), c.end()) for c in CODE.finditer(text)]
        cuts = []

        def repl(m):
            prefix, target, anchor, alias = m.groups()
            if any(a <= m.start() < b for a, b in spans):
                return m.group(0)                      # deja cite en code inline
            if "<" in target or ">" in target or "YYYY" in target:
                return m.group(0)                      # placeholder de gabarit
            dst = resolve(target)
            if dst is None or dst == src or allowed(src, dst):
                return m.group(0)
            # Obsidian suit un wikilink au renommage, jamais un texte simple. On degrade
            # donc vers le chemin COMPLET en code inline : la cible reste retrouvable au
            # quick-switcher et au grep, et un `design` nu ne se perd pas dans la prose.
            label = alias if alias else f"`{target}`"
            cuts.append((target, label))
            return label

        new = LINK.sub(repl, text)
        if cuts:
            per_file[src] = len(cuts)
            total += len(cuts)
            for target, label in cuts:
                print(f"  {src}\n      [[{target}]] -> {label}")
            if not args.dry_run:
                p.write_text(new, encoding="utf-8")

    verb = "seraient degrades" if args.dry_run else "degrades en texte simple"
    print(f"\n{total} liens {verb} dans {len(per_file)} fichiers.")
    if per_file:
        print("\nplus gros contributeurs :")
        for f, n in per_file.most_common(8):
            print(f"  {n:3d}  {f}")
    print("\nverifier ensuite : python3 _Scripts/graph_audit.py")


if __name__ == "__main__":
    main()
