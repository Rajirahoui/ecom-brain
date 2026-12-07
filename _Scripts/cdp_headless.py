# Mini client CDP : websocket RFC6455 en stdlib, juste ce qu'il faut pour Runtime.evaluate.
import base64, json, os, socket, ssl, struct, subprocess, tempfile, time, urllib.request
from pathlib import Path

CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

class WS:
    def __init__(self, url):
        assert url.startswith("ws://")
        rest = url[5:]
        hostport, path = rest.split("/", 1)
        host, port = hostport.split(":")
        self.s = socket.create_connection((host, int(port)))
        key = base64.b64encode(os.urandom(16)).decode()
        req = (f"GET /{path} HTTP/1.1\r\nHost: {hostport}\r\nUpgrade: websocket\r\n"
               f"Connection: Upgrade\r\nSec-WebSocket-Key: {key}\r\nSec-WebSocket-Version: 13\r\n\r\n")
        self.s.sendall(req.encode())
        buf = b""
        while b"\r\n\r\n" not in buf:
            buf += self.s.recv(4096)
        self.buf = buf.split(b"\r\n\r\n", 1)[1]

    def _read(self, n):
        while len(self.buf) < n:
            bout = self.s.recv(65536)
            if not bout:
                raise ConnectionResetError("le pair a ferme le websocket")
            self.buf += bout
        out, self.buf = self.buf[:n], self.buf[n:]
        return out

    def _trame(self, op, data=b""):
        """Emet une trame masquee, opcode libre (1 texte, 9 ping, 10 pong)."""
        n = len(data)
        hdr = bytes([0x80 | op])
        if n < 126:
            hdr += bytes([0x80 | n])
        elif n < 65536:
            hdr += bytes([0x80 | 126]) + struct.pack(">H", n)
        else:
            hdr += bytes([0x80 | 127]) + struct.pack(">Q", n)
        mask = os.urandom(4)
        self.s.sendall(hdr + mask + bytes(b ^ mask[i % 4] for i, b in enumerate(data)))

    def send(self, text):
        self._trame(1, text.encode())

    def recv(self):
        """Rend le prochain message TEXTE complet.

        Trois choses que la premiere version ne faisait pas, et chacune a coute
        une generation d'image le 2026-09-25 :
          - un PING sans PONG fait fermer la connexion par Chrome au bout de
            quelques minutes, ce qui sortait en ConnectionResetError au milieu
            d'une attente ;
          - un message fragmente (FIN a 0 puis opcode 0) ne se lit pas en une
            trame : n'en rendre que le premier morceau donnait un JSON tronque ;
          - une trame CLOSE doit se dire, pas se boucler en silence.
        """
        morceaux = []
        op_message = None
        while True:
            b1, b2 = self._read(2)
            fin = b1 & 0x80
            op = b1 & 0x0F
            n = b2 & 0x7F
            if n == 126:
                n = struct.unpack(">H", self._read(2))[0]
            elif n == 127:
                n = struct.unpack(">Q", self._read(8))[0]
            payload = self._read(n)
            if op == 0x9:                      # ping : repondre, sinon on est coupe
                self._trame(0xA, payload)
                continue
            if op == 0xA:                      # pong
                continue
            if op == 0x8:                      # close
                raise ConnectionResetError("le pair a ferme le websocket (trame close)")
            if op in (1, 2):
                op_message = op
                morceaux = [payload]
            elif op == 0:                      # continuation
                morceaux.append(payload)
            if fin and op_message == 1:
                return b"".join(morceaux).decode()
            if fin and op_message == 2:        # binaire : pas notre usage
                morceaux, op_message = [], None

class Chrome:
    def __init__(self, port=9333, profile="/tmp/cdp-profile", visible=False):
        # visible=True : AliExpress sert un captcha au headless, pas au Chrome affiche.
        self.port = port
        self.proc = subprocess.Popen(
            [CHROME, *([] if visible else ["--headless=new"]), "--disable-gpu", "--hide-scrollbars",
             f"--remote-debugging-port={port}", f"--user-data-dir={profile}",
             "--no-first-run", "--window-size=390,900", "about:blank"],
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        for _ in range(60):
            try:
                v = json.load(urllib.request.urlopen(f"http://127.0.0.1:{port}/json/version"))
                break
            except Exception:
                time.sleep(0.5)
        else:
            raise RuntimeError("chrome pas prêt")
        tabs = json.load(urllib.request.urlopen(f"http://127.0.0.1:{port}/json/list"))
        page = [t for t in tabs if t["type"] == "page"][0]
        self.ws = WS(page["webSocketDebuggerUrl"])
        self.id = 0

    @classmethod
    def attacher(cls, port):
        """Un onglet neuf dans un Chrome déjà lancé sur `port` (le Chrome du relais) : aucun processus lancé ni tué."""
        self = cls.__new__(cls)
        self.port, self.proc, self.id = port, None, 0
        try:
            req = urllib.request.Request(f"http://127.0.0.1:{port}/json/new?about:blank", method="PUT")
            cible = json.load(urllib.request.urlopen(req, timeout=5))
        except Exception as e:
            raise ConnectionError(f"aucun Chrome sur le port {port}") from e
        self.cible, self.ws = cible["id"], None
        try:
            self.ws = WS(cible["webSocketDebuggerUrl"])
        except Exception as e:
            self.close()  # l'onglet ouvert ne reste pas derrière
            raise ConnectionError(f"onglet injoignable sur le port {port}") from e
        return self

    def cmd(self, method, **params):
        self.id += 1
        self.ws.send(json.dumps({"id": self.id, "method": method, "params": params}))
        while True:
            msg = json.loads(self.ws.recv())
            if msg.get("id") == self.id:
                if "error" in msg:
                    raise RuntimeError(msg["error"])
                return msg.get("result", {})

    def goto(self, url, wait=4.0):
        self.cmd("Page.enable")
        r = self.cmd("Page.navigate", url=url)
        time.sleep(wait)
        return r  # errorText si la page n'a pas pu être chargée

    def emulate(self, w, h, dpr=2, mobile=True):
        self.cmd("Emulation.setDeviceMetricsOverride", width=w, height=h,
                 deviceScaleFactor=dpr, mobile=mobile)

    def js(self, expr):
        r = self.cmd("Runtime.evaluate", expression=expr, returnByValue=True, awaitPromise=True)
        return r.get("result", {}).get("value")

    def shot(self, path, full=False):
        r = self.cmd("Page.captureScreenshot", format="png", captureBeyondViewport=full)
        open(path, "wb").write(base64.b64decode(r["data"]))
        return path

    def close(self):
        if self.proc is None:  # onglet attaché : on ne ferme que lui, jamais le Chrome d'un autre
            try:
                urllib.request.urlopen(f"http://127.0.0.1:{self.port}/json/close/{self.cible}", timeout=5)
            except Exception:
                pass
            if self.ws:
                self.ws.s.close()
            return
        try:
            self.proc.terminate()
        except Exception:
            pass


def imprimer_pdf(url, sortie, largeur_po=8.27, hauteur_po=11.69, attente=4.0, port=9334):
    """Imprime une page en PDF et rend le chemin ecrit.

    Attend `document.fonts.ready` avant le tir : une page imprimee trop tot sort
    en police de secours, sans erreur et sans rien qui le signale.
    Profil neuf a chaque appel (un profil persistant epingle un ancien apercu).
    `preferCSSPageSize` laisse la regle @page de la page decider du format.
    """
    c = Chrome(port=port, profile=tempfile.mkdtemp(prefix="cdp-pdf-"))
    try:
        c.goto(url, wait=attente)
        for _ in range(40):
            if c.js("document.fonts.ready.then(() => document.fonts.status)") == "loaded":
                break
            time.sleep(0.5)
        r = c.cmd("Page.printToPDF", printBackground=True, preferCSSPageSize=True,
                  paperWidth=largeur_po, paperHeight=hauteur_po,
                  marginTop=0, marginBottom=0, marginLeft=0, marginRight=0)
        Path(sortie).write_bytes(base64.b64decode(r["data"]))
        return Path(sortie)
    finally:
        c.close()
