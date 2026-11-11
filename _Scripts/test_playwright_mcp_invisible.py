"""Tests de _Scripts/playwright_mcp_invisible.sh : le serveur MCP Playwright des sessions
Claude, branche sur un Chrome INVISIBLE lance par chrome_invisible.sh.

Pourquoi (2026-11-11) : `@playwright/mcp --headless` lance un Chromium a part qui
s'annonce « HeadlessChrome ». Le lanceur commun donne le Chrome installe, sans fenetre.

Lancer : python3 _Scripts/test_playwright_mcp_invisible.py   (reseau requis, ~1 min)
"""
import json
import os
import socket
import subprocess
import sys
import tempfile
import traceback
from pathlib import Path

ICI = Path(__file__).resolve().parent
SCRIPT = ICI / "playwright_mcp_invisible.sh"
CHROME_INVISIBLE = ICI / "chrome_invisible.sh"


def port_libre():
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


class ClientMCP:
    def __init__(self, env):
        self.p = subprocess.Popen(["sh", str(SCRIPT)], stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                                  stderr=subprocess.DEVNULL, env=env, text=True)
        self.n = 0
        self.appel("initialize", {"protocolVersion": "2025-06-18", "capabilities": {},
                                  "clientInfo": {"name": "test", "version": "1"}})
        self.p.stdin.write(json.dumps({"jsonrpc": "2.0", "method": "notifications/initialized"}) + "\n")
        self.p.stdin.flush()

    def appel(self, methode, params):
        self.n += 1
        self.p.stdin.write(json.dumps({"jsonrpc": "2.0", "id": self.n, "method": methode, "params": params}) + "\n")
        self.p.stdin.flush()
        while True:
            ligne = self.p.stdout.readline()
            assert ligne, "le serveur MCP s'est arrete"
            try:
                m = json.loads(ligne)
            except ValueError:
                raise AssertionError("sortie standard polluee (le protocole MCP casse) : " + ligne[:200])
            if m.get("id") == self.n:
                return m

    def outil(self, nom, args):
        r = self.appel("tools/call", {"name": nom, "arguments": args})
        assert "error" not in r, r
        return "\n".join(c.get("text", "") for c in r["result"].get("content", []))

    def fin(self):
        self.p.kill()


def test_navigue_dans_un_chrome_invisible_du_lanceur_commun():
    port = port_libre()
    profil = tempfile.mkdtemp(prefix="pw-mcp-invisible-test-")
    env = {**os.environ, "PW_MCP_PORT": str(port), "PW_MCP_PROFIL": profil}
    c = ClientMCP(env)
    try:
        page = c.outil("browser_navigate", {"url": "https://le-sac-chat.com/"})
        assert "Page URL: https://le-sac-chat.com/" in page, page[:300]
        ua = c.outil("browser_evaluate", {"function": "() => navigator.userAgent"})
        assert "HeadlessChrome" not in ua, ua
        etat = subprocess.run(["sh", str(CHROME_INVISIBLE), "--etat", str(port)], capture_output=True, text=True)
        assert etat.stdout.strip() == "invisible", etat.stdout
    finally:
        c.fin()
        subprocess.run(["sh", str(CHROME_INVISIBLE), "--arreter", str(port)])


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
