#!/usr/bin/env python3
"""Applique la discipline de liens de CLAUDE.md : degrade en texte simple tout
wikilink qui la viole.

Le graph Obsidian ne forme des amas que si les liens restent dans leur cerveau.
Ce script ne supprime aucune information : il retire les doubles crochets et
garde le libelle lisible. `[[03_.../design]]` devient `design`, et
`[[X|libelle]]` devient `libelle`.

Topologie visee (celle de la capture de reference) :
    orchestrateur  <->  les 5 hubs de cerveaux        (etoile centrale)
    chaque hub     <->  les fichiers de son cerveau   (un pissenlit par cerveau)

Autorise :
  1. lier un fichier du meme cerveau
  2. lier le BRIEF NICHE (seul artefact partage, cf CLAUDE.md regle 5)
  3. pour un HUB seulement : lier l'orchestrateur et les autres hubs

  python3 _Scripts/delink.py --dry-run   # voir sans rien changer
  python3 _Scripts/delink.py             # appliquer
"""

import argparse
import collections
import re
from pathlib import Path

VAULT = Path(__file__).resolve().parent.parent
EXCLUDE = {".git", ".obsidian", ".venv-brain", "node_modules", ".trash", ".claude", "archi"}

ARTEFACT = "02_CERVEAU_CREATION_ET_CONVERSION/BRIEF NICHE (template).md"
ORCHESTRATEUR = "00_CERVEAU_MERE/00_Orchestrateur.md"

# capture : 1=prefixe ![[ ou [[ , 2=cible , 3=ancre eventuelle , 4=alias eventuel
# le pipe s'ecrit \| dans un tableau markdown : l'antislash appartient au separateur.
LINK = re.compile(r"(!?\[\[)([^\[\]|#^\\]+)((?:[#^][^\[\]|\\]*)?)(?:\\?\|([^\[\]]*))?\]\]")


def lobe(path):
    return path.split("/")[0] if "/" in path else "RACINE"


def is_cerveau(l):
    return len(l) > 2 and l[:2].isdigit() and "CERVEAU" in l


def is_hub(path):
    name = path.split("/")[-1]
    return path == ORCHESTRATEUR or name.startswith("00_Cerveau ")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    files = [p for p in VAULT.rglob("*.md")
             if not any(part in EXCLUDE for part in p.parts)]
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
        if not is_cerveau(ls):
            return True                      # la regle ne contraint que les cerveaux
        if ls == ld:
            return True                      # meme cerveau : libre
        if dst == ARTEFACT:
            return True                      # artefact partage
        if is_hub(src) and (dst == ORCHESTRATEUR or is_hub(dst)):
            return True                      # etoile centrale hub <-> hub
        return False

    total = 0
    per_file = collections.Counter()
    for p in files:
        src = p.relative_to(VAULT).as_posix()
        text = p.read_text(encoding="utf-8")
        cuts = []

        def repl(m):
            prefix, target, anchor, alias = m.groups()
            if "<" in target or ">" in target or "YYYY" in target:
                return m.group(0)                      # placeholder de gabarit
            dst = resolve(target)
            if dst is None or dst == src or allowed(src, dst):
                return m.group(0)
            label = alias if alias else target.split("/")[-1]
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
