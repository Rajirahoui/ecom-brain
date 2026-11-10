"""Range les pages de vocabulaire exportées par le panneau dans 06_ETUDES/anglais/series/.

L'hôte lancé par Chrome n'a pas le droit d'écrire sur le Bureau (TCC) : il dépose ses exports dans
~/Library/Application Support/VocabSeries/exports/. Ce script, lancé depuis le vault (Claude Code,
terminal), les déplace à leur place. Déclencheur côté Raji : « range mon vocab ».

    python3 _Scripts/vocab-series/ranger.py
"""
import shutil
import sys
from pathlib import Path

SOURCE = Path.home() / "Library" / "Application Support" / "VocabSeries" / "exports"
DESTINATION = Path(__file__).resolve().parents[2] / "06_ETUDES" / "anglais" / "series"


def ranger(source=SOURCE, destination=DESTINATION):
    source, destination = Path(source), Path(destination)
    if not source.is_dir():
        return []
    deplaces = []
    for page in sorted(source.glob("*.md")):
        destination.mkdir(parents=True, exist_ok=True)
        cible = destination / page.name
        shutil.move(str(page), str(cible))
        deplaces.append(cible)
    return deplaces


if __name__ == "__main__":
    pages = ranger()
    for p in pages:
        print("rangé :", p)
    if not pages:
        print("rien à ranger dans", SOURCE, file=sys.stderr)
