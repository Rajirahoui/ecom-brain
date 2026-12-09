#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Recolte les « Autres questions posees » (PAA) de Google FR pour une ou plusieurs requetes.

Le Chrome headless prend un captcha a la premiere requete (constate le 2026-09-09). Ce script
ouvre donc un Chrome VISIBLE, profil neuf, pilote en CDP par le websocket stdlib de cdp_headless.
Il accepte le consentement, lit les attributs data-q, deplie les quatre premieres questions pour
en faire apparaitre d'autres, et ecrit paa.json dans le repertoire courant.

Usage :
    python3 _Scripts/paa_google.py "mon chat s'ennuie" "déménagement chat"
    python3 _Scripts/paa_google.py --sortie /chemin/paa.json "requête"
    python3 _Scripts/paa_google.py "de:geschenk zur geburt" "nl:kraamcadeau" "au:baby shower gift ideas"
    (préfixe de marché : fr, de, nl, au ; la clé du résultat reste la requête sans préfixe)

Espacer les requetes (8 s ici), rester sous une dizaine par session : Google soft-banne vite.
Quand il a serre, la recherche rend /sorry/index et l'accueil pose un cookie
GOOGLE_ABUSE_EXEMPTION : l'IP est sous challenge, seule l'attente le leve. Relancer
l'entretient. Un `erreur: captcha` dans la sortie veut dire pause, pas nouvelle tentative.
La fenetre s'ouvre sur l'ecran : prevenir si la session est partagee.
"""
import json
import shutil
import subprocess
import sys
import tempfile
import time
import urllib.parse
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from cdp_headless import WS  # noqa: E402

CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
PORT = 9423
PAUSE = 25
PAUSE_CAPTCHA = 300
# marché -> (domaine Google, hl, gl)
MARCHES = {"fr": ("www.google.fr", "fr", "fr"), "de": ("www.google.de", "de", "de"),
           "nl": ("www.google.nl", "nl", "nl"), "au": ("www.google.com.au", "en", "au")}


class ChromeVisible:
    def __init__(self, port=PORT):
        self.profil = tempfile.mkdtemp(prefix="chrome-paa-")
        self.proc = subprocess.Popen(
            [CHROME, f"--remote-debugging-port={port}", f"--user-data-dir={self.profil}", "--no-first-run",
             "--no-default-browser-check", "--disable-blink-features=AutomationControlled",
             "--window-size=1280,900", "--window-position=40,40", "about:blank"],
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        for _ in range(60):
            try:
                json.load(urllib.request.urlopen(f"http://127.0.0.1:{port}/json/version"))
                break
            except Exception:
                time.sleep(0.5)
        else:
            raise RuntimeError("chrome pas pret")
        tabs = json.load(urllib.request.urlopen(f"http://127.0.0.1:{port}/json/list"))
        page = [t for t in tabs if t["type"] == "page"][0]
        self.ws = WS(page["webSocketDebuggerUrl"])
        self.id = 0

    def cmd(self, method, **params):
        self.id += 1
        self.ws.send(json.dumps({"id": self.id, "method": method, "params": params}))
        while True:
            m = json.loads(self.ws.recv())
            if m.get("id") == self.id:
                if "error" in m:
                    raise RuntimeError(m["error"])
                return m.get("result", {})

    def js(self, expr):
        return self.cmd("Runtime.evaluate", expression=expr, returnByValue=True,
                        awaitPromise=True).get("result", {}).get("value")

    def close(self):
        try:
            self.proc.terminate()
        finally:
            shutil.rmtree(self.profil, ignore_errors=True)


def consentement(c):
    c.js("(function(){var b=document.querySelector('#L2AGLb')||[...document.querySelectorAll('button')]"
         ".find(x=>/Tout accepter|Accepter tout|J'accepte|Alle akzeptieren|Alles accepteren|Accept all/i"
         ".test(x.textContent)); if(b){b.click();}})()")


def chauffe(c, marche="fr"):
    """Ouvre l'accueil et accepte le consentement avant toute recherche.

    Attaquer directement /search? sur un profil neuf se fait captcher a la premiere
    requete (constate le 2026-09-25). Passer par l'accueil fait passer les premieres.
    """
    domaine, hl, gl = MARCHES[marche]
    c.cmd("Page.navigate", url=f"https://{domaine}/?hl={hl}&gl={gl}")
    time.sleep(6)
    consentement(c)
    time.sleep(3)
    return c.js("location.href")


def chercher(c, requete, marche="fr"):
    """Tape la requete dans le champ de la page courante plutot que de recharger une URL.

    Une session qui reste sur la meme page et enchaine les recherches par le champ passe
    beaucoup mieux qu'une suite de /search? rechargees : c'est le parcours d'un humain.
    Retombe sur la navigation directe quand le champ n'est pas la (premiere requete).
    """
    js = """(function(q){
      var i = document.querySelector('textarea[name=q], input[name=q]');
      if (!i) return false;
      var proto = Object.getPrototypeOf(i);
      var set = Object.getOwnPropertyDescriptor(proto, 'value').set;
      set.call(i, q);
      i.dispatchEvent(new Event('input', {bubbles: true}));
      var f = i.form;
      if (!f) return false;
      f.submit();
      return true;
    })(%s)""" % json.dumps(requete)
    # Hors France, le champ ne porterait pas gl : on navigue avec hl et gl explicites.
    if marche == "fr" and c.js(js):
        return True
    domaine, hl, gl = MARCHES[marche]
    c.cmd("Page.navigate", url=f"https://{domaine}/search?q=" + urllib.parse.quote(requete)
          + f"&hl={hl}&gl={gl}")
    return False


def recolter(c, requete, marche="fr"):
    chercher(c, requete, marche)
    time.sleep(6)
    consentement(c)
    time.sleep(2.5)
    if "/sorry/" in (c.js("location.href") or ""):
        return {"q": requete, "erreur": "captcha"}

    def paa():
        return c.js("[...document.querySelectorAll('[data-q]')].map(e=>e.getAttribute('data-q')).filter(Boolean)") or []

    # Le bloc PAA se monte apres coup : descendre dans la page et relire jusqu'a 4 fois.
    # Un zero apres ces quatre lectures signifie vraiment que la SERP n'en porte pas.
    avant = []
    for _ in range(4):
        c.js("window.scrollBy(0, 900)")
        time.sleep(3)
        avant = paa()
        if avant:
            break
    c.js("window.scrollTo(0, 0)")
    time.sleep(1)
    for i in range(min(4, len(avant))):
        c.js(f"(function(){{var e=document.querySelectorAll('[data-q]')[{i}]; "
             f"var b=e&&(e.querySelector('[role=button]')||e); if(b) b.click();}})()")
        time.sleep(2)
    vues = []
    for x in avant + paa():
        if x not in vues and x.lower() != requete.lower():
            vues.append(x)
    # Liens bleus du haut de page : sert a caler la longueur d'un texte sur le top 3 (Jotaro 9.7).
    top = c.js("[...document.querySelectorAll('#search a h3')].map(h=>h.closest('a').href)"
               ".filter(u=>!u.includes('google.')).slice(0,5)") or []
    return {"q": requete, "paa": vues, "top": top}


def main(argv):
    sortie = Path("paa.json")
    if "--sortie" in argv:
        i = argv.index("--sortie")
        sortie = Path(argv[i + 1])
        argv = argv[:i] + argv[i + 2:]
    requetes = [a for a in argv if not a.startswith("--")]
    if not requetes:
        print(__doc__)
        return 2
    c = None
    for essai in range(3):
        try:
            c = ChromeVisible()
            break
        except Exception as exc:
            print(f"chrome essai {essai + 1} : {exc}")
            time.sleep(10)
    if c is None:
        sortie.write_text(json.dumps({q: {"q": q, "erreur": "chrome"} for q in requetes},
                                     ensure_ascii=False, indent=1), encoding="utf-8")
        return 2
    resultats = {}
    try:
        c.cmd("Page.enable")
        marche_courant = None
        for n, brute in enumerate(requetes):
            marche, _, q = brute.partition(":") if brute.split(":", 1)[0] in MARCHES else ("fr", "", brute)
            if marche != marche_courant:
                print("chauffe :", chauffe(c, marche))
                marche_courant = marche
            r = recolter(c, q, marche)
            if "erreur" in r:
                # Un captcha ne tue plus la session : on laisse retomber, on retente une
                # fois la meme requete, puis on passe a la suivante sans tout abandonner.
                print(f"{q} : captcha, pause de {PAUSE_CAPTCHA} s")
                time.sleep(PAUSE_CAPTCHA)
                r = recolter(c, q, marche)
            resultats[q] = r
            if "erreur" in r:
                print(f"{q} : captcha encore, on passe")
            else:
                print(f"{q} : {len(r['paa'])} PAA")
                for x in r["paa"]:
                    print("   -", x)
            sortie.write_text(json.dumps(resultats, ensure_ascii=False, indent=1),
                              encoding="utf-8")
            if n < len(requetes) - 1:
                time.sleep(PAUSE)
    except Exception as exc:
        for brute in requetes:
            q = brute.split(":", 1)[1] if brute.split(":", 1)[0] in MARCHES else brute
            resultats.setdefault(q, {"q": q, "erreur": f"exception: {exc}"})
        print("exception :", exc)
    finally:
        c.close()
        sortie.write_text(json.dumps(resultats, ensure_ascii=False, indent=1), encoding="utf-8")
        print("ecrit :", sortie)
    return 1 if any("erreur" in r for r in resultats.values()) else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
