"""Tests de _Scripts/chrome_invisible.sh : lancer un Chrome pilotable SANS AUCUNE FENETRE.

Ordre de Raji du 2026-11-11 : tout ce que les robots ouvrent tourne en arriere-plan,
invisible. Ces tests lancent un vrai Chrome headless sur un profil jetable et un port
libre, puis l'arretent. Aucune fenetre ne s'ouvre pendant les tests.

Lancer : python3 _Scripts/test_chrome_invisible.py
Zero dependance externe.
"""
import json
import socket
import subprocess
import sys
import tempfile
import traceback
import urllib.request
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent / "chrome_invisible.sh"


def port_libre():
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


def lancer(*args):
    return subprocess.run(["sh", str(SCRIPT), *map(str, args)], capture_output=True, text=True, timeout=60)


def version(port):
    with urllib.request.urlopen(f"http://127.0.0.1:{port}/json/version", timeout=3) as r:
        return json.load(r)


def pid_principal(port):
    sortie = subprocess.run(["pgrep", "-f", f"remote-debugging-port={port}( |$)"], capture_output=True, text=True).stdout
    pids = []
    for p in sortie.split():
        cmd = subprocess.run(["ps", "-o", "command=", "-p", p], capture_output=True, text=True).stdout
        if "--type=" not in cmd:
            pids.append((p, cmd))
    return pids


class Banc:
    def __init__(self):
        self.port = port_libre()
        self.profil = Path(tempfile.mkdtemp(prefix="chrome-invisible-test-"))

    def fin(self):
        lancer("--arreter", self.port)


def test_lance_un_chrome_headless_sans_trace_headless_dans_l_ua():
    b = Banc()
    try:
        r = lancer(b.port, b.profil)
        assert r.returncode == 0, r.stdout + r.stderr
        ua = version(b.port)["User-Agent"]
        assert "HeadlessChrome" not in ua, ua
        assert "Chrome/" in ua, ua
        procs = pid_principal(b.port)
        assert len(procs) == 1, procs
        assert "--headless" in procs[0][1], procs[0][1]
    finally:
        b.fin()


def test_etat_dit_invisible_puis_absent_apres_arret():
    b = Banc()
    try:
        assert lancer(b.port, b.profil).returncode == 0
        e = lancer("--etat", b.port)
        assert e.stdout.strip() == "invisible", e.stdout
        assert lancer("--arreter", b.port).returncode == 0
        e = lancer("--etat", b.port)
        assert e.stdout.strip() == "absent", e.stdout
        assert e.returncode == 1
        assert pid_principal(b.port) == []
    finally:
        b.fin()


def test_second_appel_reutilise_le_meme_chrome():
    b = Banc()
    try:
        assert lancer(b.port, b.profil).returncode == 0
        avant = pid_principal(b.port)
        r = lancer(b.port, b.profil)
        assert r.returncode == 0, r.stdout + r.stderr
        assert pid_principal(b.port) == avant
    finally:
        b.fin()


def test_ne_touche_jamais_un_processus_qui_n_est_pas_chrome():
    # Bug du 2026-11-11 : une commande shell dont le TEXTE contenait « Google Chrome »
    # et « --remote-debugging-port=<port> » etait prise pour le Chrome du port, et tuee.
    b = Banc()
    leurre = subprocess.Popen(["perl", "-e", f'$0 = "zsh -c echo Google Chrome --remote-debugging-port={b.port}"; sleep 30'])
    try:
        e = lancer("--etat", b.port)
        assert e.stdout.strip() == "absent", e.stdout
        lancer("--arreter", b.port)
        assert leurre.poll() is None, "le leurre a ete tue"
    finally:
        leurre.kill()


def test_mode_visible_retire_headless_de_la_commande():
    b = Banc()
    r = lancer("--montrer-commande", "--visible", b.port, b.profil)
    assert r.returncode == 0, r.stderr
    assert "--headless" not in r.stdout, r.stdout
    assert f"--remote-debugging-port={b.port}" in r.stdout
    r = lancer("--montrer-commande", b.port, b.profil)
    assert "--headless=new" in r.stdout, r.stdout
    assert pid_principal(b.port) == []


if __name__ == "__main__":
    echecs = 0
    for nom, f in list(globals().items()):
        if nom.startswith("test_") and callable(f):
            try:
                f()
                print(f"OK    {nom}")
            except Exception:
                echecs += 1
                print(f"ECHEC {nom}")
                traceback.print_exc()
    sys.exit(1 if echecs else 0)
