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
# Obsidian ignore tout dossier commencant par un point : le script doit voir le meme
# vault que le graph view, sinon il compte des fichiers qui n'y figurent jamais
# (.claude/skills, .agents/skills…) et le nombre de fichiers annonce ment.
# "docs" porte les specs de conception (docs/superpowers/specs/) : ce sont des
# artefacts de processus, pas de la connaissance du vault. Les compter ajouterait
# un orphelin par spec et ferait deriver Q — or Q est justement le critere de
# verification de ces specs. On mesure le vault, pas le journal de bord.
EXCLUDE = {"node_modules", "archi", "docs"}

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

# Obsidian n'interprete pas un wikilink dans un bloc de code ni entre backticks.
# Depuis que la discipline impose de citer en code inline, ignorer ces zones n'est
# plus un detail : sans ca chaque citation conforme est comptee comme un lien casse.
CODE = re.compile(r"```.*?```|~~~.*?~~~|`[^`\n]*`", re.S)


def code_spans(text):
    return [(m.start(), m.end()) for m in CODE.finditer(text)]


def in_code(pos, spans):
    return any(a <= pos < b for a, b in spans)


def is_cerveau(lobe):
    return len(lobe) > 2 and lobe[:2].isdigit() and "CERVEAU" in lobe


def is_hub(path):
    """Les hubs sont les seuls points de franchissement autorises entre lobes.

    Ils forment l'anneau de relais du pipeline (04 -> 02 -> 03 -> 01 -> 05 -> wiki -> 04)
    en plus des rayons vers l'orchestrateur. Sans cette exception, l'audit contredirait
    delink.py, qui l'autorise depuis toujours.
    """
    name = path.split("/")[-1]
    return (path == ORCHESTRATEUR
            or path in ("wiki/index.md", "wiki/_SCHEMA.md")
            or name.startswith("00_Cerveau "))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--strict", action="store_true")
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

    # une Base est une cible de wikilink valide pour Obsidian : sans ca, les 7 liens
    # vers Niches.base sont comptes non resolus alors qu'ils fonctionnent.
    for p in VAULT.rglob("*.base"):
        if visible(p):
            rel = p.relative_to(VAULT).as_posix()
            by_rel[rel] = rel
            by_base[p.name] = [rel]
            by_base[p.stem] = [rel]

    # Obsidian resout un wikilink par alias. Les ignorer fait passer pour casses des
    # liens qui fonctionnent — et depuis que les hubs portent des alias, la mesure
    # deraille completement. Deux syntaxes en circulation : inline et bloc.
    by_alias = {}
    for p in files:
        rel = p.relative_to(VAULT).as_posix()
        lines = p.read_text(encoding="utf-8", errors="replace").split("\n")
        if not lines or lines[0].strip() != "---":
            continue
        try:
            end = lines.index("---", 1)
        except ValueError:
            continue
        for i, line in enumerate(lines[1:end], start=1):
            if not line.startswith("aliases:"):
                continue
            raw = line.split(":", 1)[1].strip()
            names = []
            if raw.startswith("["):
                names = [a.strip().strip("\"'") for a in raw.strip("[]").split(",")]
            else:
                for nxt in lines[i + 1:end]:
                    if not nxt.startswith("  - "):
                        break
                    names.append(nxt[4:].strip().strip("\"'"))
            for a in names:
                if a and "<" not in a and ">" not in a:
                    by_alias.setdefault(a, rel)
            break

    def resolve(t):
        t = t.strip()
        if t in by_rel:
            return by_rel[t]
        if t.endswith(".md"):
            t = t[:-3]
        if t in by_rel:
            return by_rel[t]
        if t in by_base:
            return by_base[t][0]
        return by_alias.get(t)

    def lobe(n):
        return n.split("/")[0] if "/" in n else "RACINE"

    edges, unresolved, violations = [], collections.Counter(), []
    for p in files:
        src = p.relative_to(VAULT).as_posix()
        text = p.read_text(encoding="utf-8", errors="replace")
        spans = code_spans(text)
        for m in WIKILINK.finditer(text):
            if in_code(m.start(), spans):
                continue  # citation en code inline : Obsidian n'en fait pas un lien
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
            elif is_hub(src) and is_hub(dst):
                pass                                  # anneau de relais hub <-> hub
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

    # un noeud sans arete flotte au bord du graph : c'est le ring d'orphelins
    orphans = sorted(n for n in by_rel.values() if deg[n] == 0)
    print(f"\n=== orphelins (degre 0) : {len(orphans)} ===")
    for n in orphans:
        print(f"  {n}")

    # une cible non resolue n'est pas toujours un bug : cote wiki elle marque une page
    # a ecrire (cf wiki/_SCHEMA). Ailleurs, c'est un lien casse. Les lister permet de trancher.
    # Q pénalise un lobe dominant : Q = intra/m - somme((degre_lobe / 2m)^2). Quand un
    # lobe passe la barre des ~35% des noeuds, Q peut baisser alors que la structure
    # s'ameliore. C'est alors intra-lobe qu'il faut lire, pas Q.
    print("\n=== poids des lobes (part du degre total) ===")
    weight = collections.Counter()
    for n, d in deg.items():
        weight[lobe(n)] += d
    dominant = None
    for L, d in weight.most_common():
        share = 100 * d / (2 * m)
        flag = "  <- dominant, lire intra-lobe plutot que Q" if share >= 35 else ""
        if share >= 35:
            dominant = L
        print(f"  {share:5.1f}%  {L}{flag}")
    if dominant:
        print(f"\n  note : {dominant} concentre le graph. Une page de plus dans ce lobe")
        print("         fait mecaniquement baisser Q sans rien degrader.")

    print(f"\n=== cibles non resolues : {len(unresolved)} ===")
    for t, n in unresolved.most_common():
        print(f"  {n:2d}x  {t}")

    # les aretes inter-lobes sont le seul truc qui empeche les pissenlits de se separer
    print("\n=== colle inter-lobes (aretes qui traversent) ===")
    bridges = collections.Counter()
    for a, b in uniq:
        if lobe(a) != lobe(b):
            bridges[tuple(sorted((lobe(a), lobe(b))))] += 1
    for (x, y), n in bridges.most_common(10):
        print(f"  {n:3d}  {x}  <->  {y}")

    if args.strict and violations:
        sys.exit(1)


if __name__ == "__main__":
    main()
