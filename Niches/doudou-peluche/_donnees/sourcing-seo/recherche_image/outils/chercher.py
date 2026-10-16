"""Recherche par image AliExpress dans le Chrome visible du port 9223 (compte de Raji). Une image par appel."""
import sys, time, json, base64
sys.path.insert(0, "/private/tmp/claude-501/-Users-rajirahoui-Documents-Ecom-Brain/241d01ae-0251-470d-93a9-25fa58676d68/scratchpad/imgsearch")
from cdp9223 import Tab

def chercher(img, sortie_png=None, n=24):
    t = Tab()
    t.cmd("Page.navigate", url="https://fr.aliexpress.com/"); t.close(); time.sleep(7)
    t = Tab()
    t.js("(()=>{for(const b of document.querySelectorAll('button,div,span,a')){const s=(b.textContent||'').trim(); if((s==='Ne pas autoriser'||s==='Refuser les cookies')&&b.children.length<3) b.click()}})()")
    time.sleep(1.5)
    x, y = json.loads(t.js("(()=>{const r=document.querySelector('[class*=picture-search-btn]').getBoundingClientRect(); return JSON.stringify([r.x+r.width/2,r.y+r.height/2])})()"))
    for typ in ("mouseMoved", "mousePressed", "mouseReleased"):
        t.cmd("Input.dispatchMouseEvent", type=typ, x=x, y=y, button="left", clickCount=1)
    time.sleep(2.5)
    if not t.js("!!document.querySelector('input[type=file]')"):
        t.close(); return {"erreur": "pas de champ fichier"}
    t.js("document.querySelector('input[type=file]').id='calin-up'")
    doc = t.cmd("DOM.getDocument")["root"]["nodeId"]
    nd = t.cmd("DOM.querySelector", nodeId=doc, selector="#calin-up")["nodeId"]
    t.cmd("DOM.setFileInputFiles", nodeId=nd, files=[img]); t.close()
    u = ""
    for _ in range(20):
        time.sleep(3)
        t = Tab(); u = t.js("location.href") or ""; t.close()
        if u.rstrip("/") != "https://fr.aliexpress.com": break
    if "punish" in u:
        return {"erreur": "captcha", "url": u[:120]}
    time.sleep(5)
    t = Tab()
    for _ in range(3):
        t.js("window.scrollBy(0, 1200)"); time.sleep(1.5)
    cartes = json.loads(t.js("""JSON.stringify([...document.querySelectorAll('a[href*="/item/"]')].map(a=>({url:a.href.split('?')[0], texte:(a.innerText||'').replace(/\\s+/g,' ').trim().slice(0,220), img:(a.querySelector('img')||{}).src||''})).filter(c=>c.texte))""") or "[]")
    vus, res = set(), []
    for c in cartes:
        if c["url"] in vus: continue
        vus.add(c["url"]); res.append(c)
    if sortie_png:
        open(sortie_png, "wb").write(base64.b64decode(t.cmd("Page.captureScreenshot", format="png")["data"]))
    t.close()
    return {"url_resultats": u[:200], "cartes": res[:n]}

if __name__ == "__main__":
    print(json.dumps(chercher(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None), ensure_ascii=False, indent=1)[:4000])
