#!/usr/bin/env python3
"""Demande l'indexation d'URL dans la Search Console via le Chrome debug (port 9222), compte authuser=2.

Le compte loris09890 (authuser=2 dans ~/.chrome-debug-claude) est le seul à voir sc-domain:calinuage.com.
La propriété visée est déduite du domaine de la première URL passée, une seule boutique par appel.
Passe par le champ « Inspecter n'importe quelle URL » (l'URL inspect?id= directe rend une 404), bouton
« DEMANDER UNE INDEXATION ». Quota Google : environ 10 demandes par jour et par propriété ; s'arrête au
premier « Quota dépassé ». Lancer toutes les URL dans UN appel, sinon l'arrêt au quota ne joue pas.

  python3 _Scripts/gsc_indexer.py https://calinuage.com/products/a https://calinuage.com/products/b
"""
import json
import os
import sys
import time
import urllib.parse
import urllib.request

sys.path.insert(0, str(__import__("pathlib").Path(__file__).parent))
from cdp_headless import WS
# la propriete se deduit du domaine des URL passees : une seule boutique par appel
_hote = urllib.parse.urlsplit(sys.argv[1]).hostname if len(sys.argv) > 1 else "calinuage.com"
_user = os.environ.get("GSC_AUTHUSER", "2")
url = ("https://search.google.com/u/" + _user + "/search-console?resource_id="
       + urllib.parse.quote("sc-domain:" + _hote, safe="") + "&hl=fr")
print("propriete :", _hote, "| authuser", _user)
t=json.load(urllib.request.urlopen(urllib.request.Request("http://127.0.0.1:9222/json/new?"+urllib.parse.quote(url,safe=""),method="PUT")))
ws=WS(t["webSocketDebuggerUrl"]); i=[0]
def cmd(m, **p):
    i[0]+=1; ws.send(json.dumps({"id":i[0],"method":m,"params":p}))
    while True:
        r=json.loads(ws.recv())
        if r.get("id")==i[0]: return r.get("result",{})
def ev(js): return cmd("Runtime.evaluate", expression=js, returnByValue=True).get("result",{}).get("value")
time.sleep(10)
for u in sys.argv[1:]:
    box=ev("""(()=>{const i=[...document.querySelectorAll('input')].find(e=>e.offsetParent&&/Inspecter/i.test(e.getAttribute('aria-label')||''));if(!i)return null;i.value='';const r=i.getBoundingClientRect();return [r.x+r.width/2,r.y+r.height/2]})()""")
    if not box: print(u, "champ absent"); break
    for typ in ("mousePressed","mouseReleased"):
        cmd("Input.dispatchMouseEvent", type=typ, x=box[0], y=box[1], button="left", clickCount=1)
    cmd("Input.insertText", text=u)
    cmd("Input.dispatchKeyEvent", type="rawKeyDown", key="Enter", code="Enter", windowsVirtualKeyCode=13, nativeVirtualKeyCode=13)
    cmd("Input.dispatchKeyEvent", type="char", key="Enter", code="Enter", text="\r", unmodifiedText="\r", windowsVirtualKeyCode=13)
    cmd("Input.dispatchKeyEvent", type="keyUp", key="Enter", code="Enter", windowsVirtualKeyCode=13, nativeVirtualKeyCode=13)
    etat=""; 
    for _ in range(20):
        time.sleep(4)
        txt=ev("document.body.innerText") or ""
        if "DEMANDER UNE INDEXATION" in txt.upper() or "REDEMANDER" in txt.upper(): etat="inspectee"; break
    if not etat:
        txt=ev("document.body.innerText") or ""; k=txt.find("Inspection de l'URL", 200)
        print(u.rsplit('/',1)[1], "| inspection pas affichee |", ev("location.href")); print(txt[txt.find("Conditions d'utilisation"):][:1500]); continue
    sur = "indexée" if "Cette URL est sur Google" in txt else "hors index"
    if "Indexation demandée" in txt:
        print(u.rsplit('/',1)[1], "|", sur, "| déjà en file"); continue
    clic=ev("""(()=>{const b=[...document.querySelectorAll('*')].filter(e=>e.offsetParent&&e.children.length<3&&/^demander une indexation$/i.test((e.innerText||'').trim()));if(!b.length)return 'bouton absent';b[b.length-1].click();return 'clic'})()""")
    fin=""
    if clic=="clic":
        for _ in range(30):
            time.sleep(4)
            txt=ev("document.body.innerText") or ""
            for m in ("Indexation demandée","Quota dépassé","Échec","Impossible de demander"):
                if m in txt: fin=m; break
            if fin: break
        ev("""(()=>{const b=[...document.querySelectorAll('*')].filter(e=>e.offsetParent&&/^(OK|FERMER|IGNORER)$/i.test((e.innerText||'').trim()));b.length&&b[b.length-1].click()})()""")
    print(u.rsplit('/',1)[1], "|", sur, "|", clic, "|", fin or "pas de confirmation lue"); time.sleep(3)
    if fin=="Quota dépassé": break
urllib.request.urlopen("http://127.0.0.1:9222/json/close/"+t["id"])
