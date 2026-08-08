#!/usr/bin/env python3
"""SRT -> transcript markdown horodate, deduplique.

Normalise les deux voies de _Scripts/transcribe.sh (sous-titres auto YouTube,
Whisper local) vers un seul format : paragraphes prefixes [HH:MM:SS].

Les sous-titres auto YouTube sont "roulants" : chaque cue reprend la fin de la
precedente. On reconstruit le flux de mots en supprimant le recouvrement.

Usage : srt2md.py <fichier.srt> [--gap SECONDES] [--chars N]
Sortie : stdout (corps du transcript, sans frontmatter).
"""

import argparse
import html
import re
import sys

TAG = re.compile(r"<[^>]+>")
TIME = re.compile(
    r"(\d{2}):(\d{2}):(\d{2})[,.](\d{3})\s*-->\s*(\d{2}):(\d{2}):(\d{2})[,.](\d{3})"
)


def parse_srt(text):
    """-> [(start_seconds, texte_du_cue)]"""
    cues = []
    for block in re.split(r"\n\s*\n", text.replace("\r\n", "\n").strip()):
        lines = [l for l in block.split("\n") if l.strip()]
        if not lines:
            continue
        idx = 0
        if lines[0].strip().isdigit():
            idx = 1
        if idx >= len(lines):
            continue
        m = TIME.search(lines[idx])
        if not m:
            continue
        h, mn, s, ms = (int(x) for x in m.groups()[:4])
        start = h * 3600 + mn * 60 + s + ms / 1000
        body = " ".join(lines[idx + 1 :])
        body = html.unescape(TAG.sub("", body))
        body = re.sub(r"\s+", " ", body).strip()
        if body:
            cues.append((start, body))
    return cues


def dedupe(cues):
    """Supprime le recouvrement des sous-titres roulants.

    Pour chaque cue, on cherche le plus grand k tel que les k premiers mots du
    cue soient deja la fin du flux emis, et on n'ajoute que le reste.
    """
    words = []          # mots emis (normalises pour comparaison)
    raw = []            # mots emis (forme originale)
    stamps = []         # timestamp du mot
    for start, body in cues:
        new = body.split()
        norm = [w.lower().strip(".,!?;:\"'()[]") for w in new]
        maxk = min(len(norm), len(words), 40)
        k = 0
        for cand in range(maxk, 0, -1):
            if words[-cand:] == norm[:cand]:
                k = cand
                break
        for i in range(k, len(new)):
            raw.append(new[i])
            words.append(norm[i])
            stamps.append(start)
    return raw, stamps


def hhmmss(sec):
    sec = int(sec)
    return f"{sec // 3600:02d}:{(sec % 3600) // 60:02d}:{sec % 60:02d}"


def paragraphs(raw, stamps, gap, chars):
    """Regroupe en paragraphes horodates.

    Coupe : (a) avant le mot qui depasse `gap` secondes depuis le debut du bloc
    — ainsi le timestamp affiche est bien celui du 1er mot du paragraphe ;
    (b) a la fin de phrase une fois `chars` atteint ; (c) en secours a 1.8x
    `chars` (les sous-titres auto n'ont souvent aucune ponctuation).
    """
    out, buf, bufstart, buflen = [], [], None, 0

    def flush():
        nonlocal buf, bufstart, buflen
        if buf:
            out.append((bufstart, " ".join(buf)))
        buf, bufstart, buflen = [], None, 0

    for word, ts in zip(raw, stamps):
        if buf and ts - bufstart >= gap:
            flush()
        if bufstart is None:
            bufstart = ts
        buf.append(word)
        buflen += len(word) + 1
        if buflen >= chars and word.endswith((".", "!", "?", "…")):
            flush()
        elif buflen >= chars * 1.8:
            flush()
    flush()
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("srt")
    ap.add_argument("--gap", type=float, default=45.0,
                    help="duree max d'un paragraphe en secondes (defaut 45)")
    ap.add_argument("--chars", type=int, default=420,
                    help="taille cible d'un paragraphe en caracteres (defaut 420)")
    args = ap.parse_args()

    with open(args.srt, encoding="utf-8", errors="replace") as fh:
        cues = parse_srt(fh.read())
    if not cues:
        sys.exit(f"srt2md: aucun cue lisible dans {args.srt}")

    raw, stamps = dedupe(cues)
    if not raw:
        sys.exit(f"srt2md: transcript vide apres dedup ({args.srt})")

    for start, text in paragraphs(raw, stamps, args.gap, args.chars):
        print(f"**[{hhmmss(start)}]** {text}\n")


if __name__ == "__main__":
    main()
