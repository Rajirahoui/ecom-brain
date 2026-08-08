#!/usr/bin/env python3
"""Reecrit les wikilinks apres un deplacement de fichiers.

Obsidian repare les liens quand ON deplace DANS l'app. Une migration faite en
ligne de commande (git mv) ne beneficie pas de ca : tout lien de la forme
[[ancien/chemin]] casse. Ce script applique une table de correspondance a
l'ensemble du vault.

Formes gerees :  [[cible]]  [[cible|alias]]  [[cible#titre]]  [[cible#^bloc]]
                 ![[cible]]  et les memes dans le frontmatter YAML.

Usage :
  relink.py mapping.json [--dry-run] [--vault CHEMIN]

mapping.json = {"ancien/chemin sans .md": "nouveau/chemin sans .md", ...}

Sortie : un rapport par fichier, puis une verification finale listant tout
wikilink qui ne resout vers aucun fichier existant.
"""

import argparse
import json
import re
import sys
from pathlib import Path

EXCLUDE = {".git", ".obsidian", ".venv-brain", "node_modules", ".trash"}


def md_files(vault):
    return [p for p in vault.rglob("*.md")
            if not any(part in EXCLUDE for part in p.parts)]


def build_pattern(old):
    """[[old]] / [[old|alias]] / [[old\\|alias]] / [[old#ancre]] — bords tolerants.

    Le pipe s'ecrit \\| dans un tableau markdown : la lookahead accepte donc
    l'antislash, sinon les liens en tableau ne sont pas reecrits.
    """
    return re.compile(
        r"(!?\[\[)\s*" + re.escape(old) + r"\s*(?=[\]|#\\])",
        re.UNICODE,
    )


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("mapping", help="JSON {ancien: nouveau} (chemins sans .md)")
    ap.add_argument("--vault", default=str(Path(__file__).resolve().parent.parent))
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--strict", action="store_true",
                    help="sortir en erreur si un lien ne resout pas (par defaut : simple avertissement, "
                         "car les gabarits et les exemples de doc contiennent des liens fictifs legitimes)")
    args = ap.parse_args()

    vault = Path(args.vault)
    mapping = json.loads(Path(args.mapping).read_text(encoding="utf-8"))

    # les cibles longues d'abord : evite que "a/b" morde sur "a/b/c"
    pairs = sorted(mapping.items(), key=lambda kv: -len(kv[0]))
    patterns = [(build_pattern(o), n, o) for o, n in pairs]

    total = 0
    touched = 0
    for p in md_files(vault):
        text = original = p.read_text(encoding="utf-8")
        per_file = 0
        for pat, new, old in patterns:
            text, n = pat.subn(lambda m: m.group(1) + new, text)
            if n:
                per_file += n
                print(f"  {p.relative_to(vault)}: {n}x  [[{old}]] -> [[{new}]]")
        if per_file:
            touched += 1
            total += per_file
            if not args.dry_run:
                p.write_text(text, encoding="utf-8")

    verb = "seraient reecrits" if args.dry_run else "reecrits"
    print(f"\n{total} liens {verb} dans {touched} fichiers.")

    # --- verification : tout lien doit resoudre ---
    by_rel, by_base = {}, {}
    for p in md_files(vault):
        rel = p.relative_to(vault).as_posix()[:-3]
        by_rel[rel] = True
        by_base.setdefault(p.stem, []).append(rel)

    WIKILINK = re.compile(r"!?\[\[([^\[\]|#^]+)(?:[#^][^\[\]|]*)?(?:\|[^\[\]]*)?\]\]")
    broken = {}
    for p in md_files(vault):
        for m in WIKILINK.finditer(p.read_text(encoding="utf-8")):
            t = m.group(1).strip()
            if "<" in t or ">" in t or "YYYY" in t or t.startswith("slug"):
                continue  # placeholder de gabarit, normal
            if t.endswith(".md"):
                t = t[:-3]
            if t in by_rel or t in by_base:
                continue
            broken.setdefault(t, []).append(p.relative_to(vault).as_posix())

    if broken:
        print(f"\n⚠️  {len(broken)} cibles non resolues apres reecriture "
              f"(verifier lesquelles sont des exemples de doc et lesquelles sont de vraies casses) :")
        for t, srcs in sorted(broken.items(), key=lambda kv: -len(kv[1])):
            print(f"  [[{t}]]  <- {len(srcs)} fichier(s) : {', '.join(srcs[:3])}"
                  + (" …" if len(srcs) > 3 else ""))
        if args.strict:
            sys.exit(1)
    else:
        print("\n✓ Tous les wikilinks resolvent.")


if __name__ == "__main__":
    main()
