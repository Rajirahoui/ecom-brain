"""Génère des images d'un carrousel v2 avec Codex (_Scripts/codex_image_cli.sh, sans fenêtre). Mac et PC.

Remplace les `_travail/generer_codex.sh` de chaque modèle, écrits avec des chemins du Mac (PC, 18-11).

Usage :
  python -I codex_carrousel.py <dossier du carrousel> <nom> [<nom> ...] [--compte 1|2] [--paralleles N]
                               [--refs nom=fichier,fichier ...]
  <nom> = nom d'un prompt sans .txt (prompts/<nom>.txt), ex. 01-ilot-deux-tabourets, 12-fond-avis.

Références jointes (convention du lot, comme les generer_codex.sh du Mac) :
  - par défaut : refs/1-*, refs/2-*, refs/3-* ;
  - 09-dos et 10-gros-plan-dos : les mêmes plus refs/4-* (seulement si une vraie vue de dos existe) ;
  - 04-macro-* : refs/6-* puis refs/2-* ;
  - --refs nom=a,b remplace la liste pour ce nom (chemins relatifs au dossier du carrousel).
Sorties : 03-cotes-base et 12-fond-avis vont dans _travail/, les autres à la racine du carrousel.
Garde-temps de 7 min 30 par essai ; à l échéance, l image est reprise dans generated_images si Codex est resté bloqué après l avoir faite, une relance. Quota atteint (« usage limit ») : bascule sur l'autre compte.
Compte 1 = ~/.codex, compte 2 = ~/.codex-compte2 (CODEX_HOME). Code de sortie 3 si les deux comptes sont à sec.
"""
from __future__ import annotations

import os
import re
import shutil
import subprocess
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

RACINE = Path(__file__).resolve().parents[5]          # Ecom Brain
CLI = RACINE / "_Scripts/codex_image_cli.sh"
HOME = Path.home()
COMPTES = {1: None, 2: str(HOME / ".codex-compte2")}
if os.name == "nt":
    CODEX = os.environ.get("CODEX_BIN", str(HOME / "AppData/Local/OpenAI/Codex/bin/f71a721e0e6193a9/codex.exe"))
else:
    CODEX = os.environ.get("CODEX_BIN", "/Applications/ChatGPT.app/Contents/Resources/codex-cli/CodexCLI.app/Contents/MacOS/codex")
DANS_TRAVAIL = {"03-cotes-base", "12-fond-avis"}

etat = {"compte": 2, "sec": set()}
verrou = threading.Lock()


def ref(d: Path, prefixe: str) -> list[str]:
    return sorted(p.relative_to(d).as_posix() for p in (d / "refs").glob(prefixe + "-*"))


def refs_pour(d: Path, nom: str, forcees: dict[str, list[str]]) -> list[str]:
    if nom in forcees:
        return forcees[nom]
    r3 = ref(d, "1") + ref(d, "2") + ref(d, "3")
    if nom in ("09-dos", "10-gros-plan-dos"):
        return r3 + ref(d, "4")
    if nom.startswith("04-macro"):
        return ref(d, "6") + ref(d, "2")
    return r3


def tuer(p: subprocess.Popen) -> None:
    if os.name == "nt":
        subprocess.run(["taskkill", "/T", "/F", "/PID", str(p.pid)], capture_output=True)
    else:
        p.kill()


def generer(d: Path, nom: str, forcees: dict[str, list[str]]) -> str:
    sortie = d / ("_travail" if nom in DANS_TRAVAIL else "") / f"{nom}.png"
    tmp = Path(str(sortie) + ".codex.png")
    journal = Path(str(tmp) + ".log")
    refs = refs_pour(d, nom, forcees)
    for essai in (1, 2, 3):
        with verrou:
            if len(etat["sec"]) == len(COMPTES):   # les deux comptes à sec : ne plus rien lancer (PC, 21-11)
                return f"{nom} QUOTA"
            k = etat["compte"]
        env = dict(os.environ, CODEX_BIN=CODEX)
        if COMPTES[k]:
            env["CODEX_HOME"] = COMPTES[k]
        else:
            env.pop("CODEX_HOME", None)
        t0 = time.time()
        with open(d / "_travail" / f"codex-{nom}.out", "w", encoding="utf-8") as out:
            p = subprocess.Popen(["bash", CLI.as_posix(), tmp.as_posix(), f"prompts/{nom}.txt", *refs],
                                 cwd=d, env=env, stdout=out, stderr=subprocess.STDOUT)
            try:
                code = p.wait(timeout=450)
            except subprocess.TimeoutExpired:
                tuer(p)
                code = 124
        duree = int(time.time() - t0)
        print(f"{nom} essai {essai} compte {k} code {code} ({duree}s)", flush=True)
        if code == 0 and tmp.exists() and tmp.stat().st_size:
            os.replace(tmp, sortie)
            return f"{nom} OK"
        texte = journal.read_text(encoding="utf-8", errors="replace").lower() if journal.exists() else ""
        if code == 124:   # Codex garde parfois la main après avoir fini l'image (compte 2, 21-11) : on la reprend dans son dossier
            m = re.search(r'"thread_id":"([0-9a-f-]+)"', texte)
            base = Path(COMPTES[k]) if COMPTES[k] else HOME / ".codex"
            images = sorted((base / "generated_images" / m.group(1)).glob("*.png")) if m else []
            if images:
                shutil.copy2(images[-1], sortie)
                print(f"{nom} image reprise dans generated_images/{m.group(1)} (Codex bloqué après la génération)", flush=True)
                return f"{nom} OK"
        if "usage limit" in texte or "quota" in texte:
            with verrou:
                etat["sec"].add(k)
                autres = [c for c in COMPTES if c not in etat["sec"]]
                if not autres:
                    return f"{nom} QUOTA"
                etat["compte"] = autres[0]
            print(f"QUOTA compte {k} -> compte {etat['compte']}", flush=True)
    return f"{nom} ECHEC"


def main(argv: list[str]) -> int:
    d = Path(argv[0]).resolve()
    noms, forcees, paralleles = [], {}, 2
    i = 1
    while i < len(argv):
        a = argv[i]
        if a == "--compte":
            etat["compte"] = int(argv[i + 1]); i += 2
        elif a == "--paralleles":
            paralleles = int(argv[i + 1]); i += 2
        elif a == "--refs":
            nom, liste = argv[i + 1].split("=", 1)
            forcees[nom] = liste.split(","); i += 2
        else:
            noms.append(a.removesuffix(".txt")); i += 1
    (d / "_travail").mkdir(exist_ok=True)
    for n in noms:
        if not (d / "prompts" / f"{n}.txt").exists():
            print(f"prompt introuvable : prompts/{n}.txt"); return 1
    with ThreadPoolExecutor(max_workers=paralleles) as ex:
        res = list(ex.map(lambda n: generer(d, n, forcees), noms))
    print("\n".join(res))
    if any(r.endswith("QUOTA") for r in res):
        return 3
    return 0 if all(r.endswith("OK") for r in res) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
