"""Robot blog du store tabouret, lancé par une tâche planifiée Windows (Raji, 2026-12-04 : « fais en sorte qu'il ne
dépende pas d'une conversation VS Code ; si le PC redémarre, la tâche continue quand le PC se rallume »).

Une passe = ce que la tâche « Robot blog tabouret » lance à 10 h 47, puis toutes les heures, et à l'ouverture de session :
  1. étapes 1 à 12 de `Niches/tabouret-de-bar/blog/Recette robot blog.md` (article + produit du jour) par `claude -p`
     en mode auto, seulement si l'un des deux manque, à partir de 10 h 47 et 3 essais par jour au plus ;
  2. étape 13 (indexation Google) sans IA, dès que 24 h sont passées depuis la fournée précédente.
Le jugement (écrire, choisir, contrôler) reste à Claude : ce script ne décide que s'il faut le lancer.

usage : python _Scripts/robot_blog_tabouret.py passe [--a-blanc]
  --a-blanc : journalise les décisions sans lancer Claude, ni Chrome, ni le robot Search Console.
Journal : ~/.claude/robot-blog/AAAA-MM-JJ.log (hors vault : rien à synchroniser).
Design : docs/superpowers/specs/2026-12-04-robot-blog-tache-windows-design.md
"""
from __future__ import annotations

import ctypes
import json
import os
import re
import shutil
import subprocess
import sys
import time
import urllib.request
from datetime import datetime, time as heure, timedelta
from pathlib import Path
from typing import Callable

VAULT = Path(__file__).resolve().parents[1]
DOSSIER = Path.home() / ".claude" / "robot-blog"
DEPART = heure(10, 47)
MAX_ESSAIS = 3
DUREE_VERROU = timedelta(hours=4)
DELAI_CLAUDE = 2 * 3600
DELAI_INDEXATION = 2 * 3600

CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
BASH = r"C:\Program Files\Git\bin\bash.exe"
PORT_CHATGPT, PROFIL_CHATGPT = 9282, Path.home() / ".claude" / "chrome-robot-blog"
PORT_GSC, PROFIL_GSC = 9260, Path.home() / ".claude" / "pw-shopify-profile"
URL_GSC = "https://search.google.com/search-console?resource_id=sc-domain%3Ale-tabouret-de-bar.com"
REGISTRE = "Niches/tabouret-de-bar/indexation-google.tsv"
SANS_FENETRE = getattr(subprocess, "CREATE_NO_WINDOW", 0)

PROMPT = (
    "Robot blog du store tabouret de bar (ordres de Raji des 23/11, 24/11 et 25/11), lancé par la tâche planifiée "
    "Windows « Robot blog tabouret » : tu tournes seul, personne ne te répond, donc ne pose aucune question et ne "
    "t'arrête pas pour demander un accord que la recette ne demande pas. Suis `Niches/tabouret-de-bar/blog/Recette "
    "robot blog.md` de l'étape 1 à l'étape 12, depuis la racine du vault Ecom Brain : d'abord l'article du jour, puis "
    "le produit du jour (étape 12, `_Scripts/tb_produit_du_jour.py`), même si l'article a échoué. Ne fais PAS l'étape "
    "13 (indexation) : le script `_Scripts/robot_blog_tabouret.py` la lance lui-même. Un seul article et un seul "
    "produit par jour, jamais de rattrapage. Si une étape est impossible (ChatGPT déconnecté, Chrome absent, "
    "permission refusée), note-le dans le `📜 Journal sessions` avec la cause, sans rien publier de bancal. "
    "Écris en français."
)


# ---------- décisions (sans effet de bord, testées) ----------

def doit_lancer_claude(article_fait: bool, produit_fait: bool, essais: int, maintenant: datetime) -> tuple[bool, str]:
    if article_fait and produit_fait:
        return False, "article et produit du jour déjà faits"
    if maintenant.time() < DEPART:
        return False, "avant 10 h 47"
    if essais >= MAX_ESSAIS:
        return False, f"{MAX_ESSAIS} essais Claude déjà faits aujourd'hui"
    manque = " et ".join(x for x, fait in (("l'article", article_fait), ("le produit", produit_fait)) if not fait)
    return True, f"il manque {manque} du jour (essai {essais + 1}/{MAX_ESSAIS})"


def essais_du_jour(etat: dict, jour: str) -> int:
    return int(etat.get("essais", 0)) if etat.get("jour") == jour else 0


def noter_essai(etat: dict, jour: str) -> dict:
    return {"jour": jour, "essais": essais_du_jour(etat, jour) + 1}


def verrou_libre(verrou: dict | None, pid_vivant: Callable[[int], bool], maintenant: datetime) -> bool:
    if not verrou:
        return True
    try:
        pid, depuis = int(verrou["pid"]), datetime.fromisoformat(verrou["depuis"])
    except (KeyError, TypeError, ValueError):
        return True
    return not pid_vivant(pid) or maintenant - depuis > DUREE_VERROU


def indexation_a_lancer(code_liste: int, sortie_liste: str) -> bool:
    m = re.search(r"(\d+) page\(s\) à traiter", sortie_liste)
    return code_liste == 0 and bool(m) and int(m.group(1)) > 0


# ---------- effets de bord ----------

def journal(msg: str) -> None:
    DOSSIER.mkdir(parents=True, exist_ok=True)
    with open(DOSSIER / f"{datetime.now():%Y-%m-%d}.log", "a", encoding="utf-8") as f:
        f.write(f"{datetime.now():%H:%M:%S} {msg}\n")


def pid_vivant(pid: int) -> bool:
    k = ctypes.windll.kernel32
    h = k.OpenProcess(0x1000, False, pid)  # PROCESS_QUERY_LIMITED_INFORMATION
    if not h:
        return False
    code = ctypes.c_ulong()
    k.GetExitCodeProcess(h, ctypes.byref(code))
    k.CloseHandle(h)
    return code.value == 259  # STILL_ACTIVE


def _lire_json(f: Path) -> dict | None:
    try:
        return json.loads(f.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None


def _python() -> str:
    exe = Path(sys.executable)
    console = exe.with_name("python.exe")  # pythonw (tâche sans fenêtre) → python pour les sous-scripts
    return str(console if console.exists() else exe)


def _env() -> dict:
    return {**os.environ, "PYTHONIOENCODING": "utf-8",
            "SHOPIFY_ENV_FILE": (Path.home() / ".shopify-tabouret.env").as_posix()}


def lancer(cmd: list[str], delai: int = 600, sortie: Path | None = None) -> tuple[int, str]:
    """Lance une commande depuis la racine du vault, sans fenêtre. Sortie dans `sortie` si donné, sinon rendue."""
    try:
        if sortie:
            with open(sortie, "a", encoding="utf-8") as f:
                p = subprocess.run(cmd, cwd=VAULT, env=_env(), stdout=f, stderr=subprocess.STDOUT,
                                   stdin=subprocess.DEVNULL, timeout=delai, creationflags=SANS_FENETRE)
            return p.returncode, ""
        p = subprocess.run(cmd, cwd=VAULT, env=_env(), capture_output=True, stdin=subprocess.DEVNULL,
                           timeout=delai, creationflags=SANS_FENETRE, text=True, encoding="utf-8", errors="replace")
        return p.returncode, (p.stdout or "") + (p.stderr or "")
    except subprocess.TimeoutExpired:
        return 124, f"délai de {delai} s dépassé"
    except OSError as e:
        return 127, str(e)


def _cdp(port: int, chemin: str = "/json/version", methode: str = "GET"):
    req = urllib.request.Request(f"http://127.0.0.1:{port}{chemin}", method=methode)
    with urllib.request.urlopen(req, timeout=3) as r:
        return json.loads(r.read().decode("utf-8"))


def chrome_pret(port: int, profil: Path, url: str) -> bool:
    try:
        _cdp(port)
        return True
    except OSError:
        pass
    journal(f"Chrome {port} fermé : relance ({profil.name})")
    subprocess.Popen([CHROME, f"--remote-debugging-port={port}", f"--user-data-dir={profil}", "--no-first-run",
                      "--lang=fr-FR", url],
                     creationflags=getattr(subprocess, "DETACHED_PROCESS", 0) | getattr(subprocess, "CREATE_NEW_PROCESS_GROUP", 0))
    for _ in range(30):
        time.sleep(1)
        try:
            _cdp(port)
            time.sleep(8)  # laisser la page se charger
            return True
        except OSError:
            continue
    journal(f"Chrome {port} ne répond toujours pas après 30 s")
    return False


def onglet_gsc_pret() -> bool:
    try:
        onglets = _cdp(PORT_GSC, "/json/list")
        if any(t.get("type") == "page" and "search.google.com/search-console" in t.get("url", "")
               and "/sitemaps" not in t.get("url", "") for t in onglets):
            return True
        _cdp(PORT_GSC, f"/json/new?{URL_GSC}", "PUT")
        time.sleep(10)
        return True
    except OSError as e:
        journal(f"onglet Search Console impossible à ouvrir : {e}")
        return False


def indexer_en_route() -> bool:
    code, sortie = lancer(["powershell", "-NoProfile", "-Command",
                           "Get-CimInstance Win32_Process -Filter \"Name='node.exe'\" | ForEach-Object { $_.CommandLine }"], 60)
    return "gsc_indexer" in sortie


def partie_claude(a_blanc: bool) -> None:
    maintenant = datetime.now()
    jour = f"{maintenant:%Y-%m-%d}"
    code, s = lancer([_python(), "-X", "utf8", "_Scripts/tb_blog.py", "etat"], 120)
    article = code == 0 and bool((_lire_json_texte(s) or {}).get("publie_aujourdhui"))
    code, s = lancer([_python(), "-X", "utf8", "-I", "_Scripts/tb_produit_du_jour.py", "etat"], 120)
    produit = code == 0 and bool((_lire_json_texte(s) or {}).get("fait_aujourdhui"))
    f_essais = DOSSIER / "essais.json"
    etat = _lire_json(f_essais) or {}
    ok, raison = doit_lancer_claude(article, produit, essais_du_jour(etat, jour), maintenant)
    journal(f"article fait={article} produit fait={produit} → Claude {'oui' if ok else 'non'} : {raison}")
    if not ok or a_blanc:
        return
    if not chrome_pret(PORT_CHATGPT, PROFIL_CHATGPT, "https://chatgpt.com/"):
        journal("Chrome 9282 absent : Claude lancé quand même (il notera l'échec de l'image)")
    f_essais.write_text(json.dumps(noter_essai(etat, jour)), encoding="utf-8")
    claude = shutil.which("claude") or str(Path.home() / ".local" / "bin" / "claude.exe")
    sortie = DOSSIER / f"{jour}-claude.log"
    journal(f"lancement de Claude (sortie : {sortie.name})")
    code, _ = lancer([claude, "-p", PROMPT, "--permission-mode", "auto"], DELAI_CLAUDE, sortie)
    journal(f"Claude terminé, code {code}")


def _lire_json_texte(s: str) -> dict | None:
    debut = s.find("{")
    try:
        return json.loads(s[debut:]) if debut >= 0 else None
    except ValueError:
        return None


def partie_indexation(a_blanc: bool) -> None:
    code, s = lancer([BASH, "_Scripts/shopify_token.sh"], 120)
    if code:
        journal(f"jeton Shopify non renouvelé (code {code}) : {s.strip()[-200:]}")
    urls = DOSSIER / "urls-du-jour.txt"
    code, s = lancer([_python(), "-X", "utf8", "-I", "_Scripts/tb_indexation.py", "liste", str(urls)], 300)
    go = indexation_a_lancer(code, s)
    journal(f"indexation : liste code {code} « {s.strip().splitlines()[-1] if s.strip() else ''} » → {'oui' if go else 'non'}")
    if not go or a_blanc:
        return
    if indexer_en_route():
        journal("un gsc_indexer.mjs tourne déjà : rien lancé")
        return
    if not (chrome_pret(PORT_GSC, PROFIL_GSC, URL_GSC) and onglet_gsc_pret()):
        return
    sortie = DOSSIER / f"{datetime.now():%Y-%m-%d}-indexation.log"
    code, _ = lancer(["node", "_Scripts/gsc_indexer.mjs", str(urls), REGISTRE, "--demander"], DELAI_INDEXATION, sortie)
    journal(f"gsc_indexer terminé, code {code}")
    code, s = lancer([_python(), "-X", "utf8", "-I", "_Scripts/tb_indexation.py", "bilan"], 300)
    journal(f"bilan : {s.strip()}")


def passe(a_blanc: bool = False) -> int:
    DOSSIER.mkdir(parents=True, exist_ok=True)
    f_verrou = DOSSIER / "verrou.json"
    if not verrou_libre(_lire_json(f_verrou), pid_vivant, datetime.now()):
        journal("une passe tourne déjà : sortie")
        return 0
    f_verrou.write_text(json.dumps({"pid": os.getpid(), "depuis": datetime.now().isoformat()}), encoding="utf-8")
    journal(f"--- passe{' à blanc' if a_blanc else ''} (pid {os.getpid()})")
    try:
        for partie in (partie_claude, partie_indexation):
            try:
                partie(a_blanc)
            except Exception as e:  # une partie en panne ne bloque pas l'autre
                journal(f"ERREUR {partie.__name__} : {e!r}")
    finally:
        f_verrou.unlink(missing_ok=True)
    return 0


if __name__ == "__main__":
    if sys.argv[1:2] == ["passe"]:
        sys.exit(passe("--a-blanc" in sys.argv[2:]))
    print(__doc__)
    sys.exit(2)
