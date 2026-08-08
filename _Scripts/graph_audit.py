#!/usr/bin/env python3
"""Mesure la sante du graph Obsidian et le respect de la discipline de liens.

Sert a verifier que la regle posee dans CLAUDE.md § Discipline de liens tient
encore. Un lien navigationnel de plus = un lobe de moins : ce script le dit
avec des chiffres au lieu d'un avis.

  python3 _Scripts/graph_audit.py            # rapport complet
  python3 _Scripts/graph_audit.py --strict   # sortie 1 si la discipline est violee

Indicateur principal : la modularite de Newman (Q), calculee en prenant chaque
dossier de premier niveau comme communaute.
  Q <= 0.10  le graph est une pelote, indiscernable du hasard
  Q >= 0.35  les amas se voient a l'oeil dans le graph view
"""

import argparse
import collections
import re
import sys
from pathlib import Path

VAULT = Path(__file__).resolve().parent.parent
EXCLUDE = {".git", ".obsidian", ".venv-brain", "node_modules", ".trash", ".claude", "archi"}

# fichiers racine : les citer en wikilink depuis un cerveau est ce qui recolle le graph
NAVIGATION = {
    "CLAUDE.md", "📖 PLAYBOOK.md", "🗂️ DASHBOARD.md",
    "🚀 START HERE.md", "📜 Journal sessions.md",
}
# artefact partage : seul lien inter-cerveaux tolere (cf CLAUDE.md regle 5)
ARTEFACT = "02_CERVEAU_CREATION_ET_CONVERSION/BRIEF NICHE (template).md"
ORCHESTRATEUR = "00_CERVEAU_MERE/00_Orchestrateur.md"

# le pipe s'ecrit \| dans un tableau markdown : l'antislash fait partie du separateur,
# pas de la cible — sans ca toute cible en tableau est comptee non resolue.
WIKILINK = re.compile(r"!?\[\[([^\[\]|#^\\]+)(?:[#^][^\[\]|\\]*)?(?:\\?\|[^\[\]]*)?\]\]")


def is_cerveau(lobe):
    return len(lobe) > 2 and lobe[:2].isdigit() and "CERVEAU" in lobe


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--strict", action="store_true")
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

    def lobe(n):
        return n.split("/")[0] if "/" in n else "RACINE"

    edges, unresolved, violations = [], collections.Counter(), []
    for p in files:
        src = p.relative_to(VAULT).as_posix()
        for m in WIKILINK.finditer(p.read_text(encoding="utf-8", errors="replace")):
            target = m.group(1)
            if "<" in target or ">" in target or "YYYY" in target:
                continue  # placeholder de gabarit
            dst = resolve(target)
            if dst is None:
                unresolved[target] += 1
                continue
            if dst == src:
                continue
            edges.append((src, dst))

            ls, ld = lobe(src), lobe(dst)
            if not is_cerveau(ls):
                continue                              # regle ne s'applique qu'aux cerveaux
            if dst in NAVIGATION:
                violations.append((src, dst, "lien navigationnel"))
            elif dst == ARTEFACT or dst == ORCHESTRATEUR:
                pass                                  # exceptions prevues
            elif ls != ld and is_cerveau(ld):
                violations.append((src, dst, "lien vers un autre cerveau"))

    uniq = [tuple(e) for e in {frozenset(e) for e in edges} if len(e) == 2]
    m = len(uniq)
    deg = collections.Counter()
    for a, b in uniq:
        deg[a] += 1
        deg[b] += 1

    intra = sum(1 for a, b in uniq if lobe(a) == lobe(b))
    q = 0.0
    if m:
        q = intra / m
        tot = collections.Counter()
        for n, d in deg.items():
            tot[lobe(n)] += d
        q -= sum((d / (2 * m)) ** 2 for d in tot.values())

    print(f"fichiers            : {len(files)}")
    print(f"aretes uniques      : {m}")
    print(f"intra-lobe          : {intra} ({100*intra/m:.0f}%)" if m else "")
    print(f"liens non resolus   : {len(unresolved)} cibles")
    verdict = ("PELOTE — aucun amas visible" if q <= 0.10
               else "partiel" if q < 0.35 else "AMAS VISIBLES")
    print(f"\nmodularite Q        : {q:+.3f}   -> {verdict}")

    print(f"\n=== violations de la discipline de liens : {len(violations)} ===")
    if violations:
        grouped = collections.Counter((s, r) for s, _, r in violations)
        for (src, reason), n in grouped.most_common(20):
            print(f"  {n:3d}x  {reason:28s}  {src}")
    else:
        print("  aucune — la discipline tient.")

    print("\n=== degre le plus eleve (un hub sain a un centre, pas dix) ===")
    for n, d in deg.most_common(8):
        print(f"  {d:3d}  {n}")

    if args.strict and violations:
        sys.exit(1)


if __name__ == "__main__":
    main()
