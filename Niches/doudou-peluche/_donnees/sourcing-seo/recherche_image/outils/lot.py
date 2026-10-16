"""Recherche par image en lot, une requete par minute, dans le Chrome du port 9223."""
import sys, time, json, base64, urllib.request, os
sys.path.insert(0, "/private/tmp/claude-501/-Users-rajirahoui-Documents-Ecom-Brain/241d01ae-0251-470d-93a9-25fa58676d68/scratchpad/imgsearch")
from cdp9223 import Tab
D = "/Users/rajirahoui/Documents/Ecom Brain/Niches/doudou-peluche/_donnees/sourcing-seo/recherche_image"
R = json.load(open(f"{D}/requetes.json"))

def cartes(t):
    t.cmd("Page.bringToFront")
    for _ in range(30):
        if (t.js("document.querySelectorAll('a[href*=\"/item/\"]').length") or 0) >= 8: break
        time.sleep(2)
    for _ in range(3):
        t.js("window.scrollBy(0, 1200)"); time.sleep(1.5)
    c = json.loads(t.js("""JSON.stringify([...document.querySelectorAll('a[href*="/item/"]')].map(a=>({url:a.href.split('?')[0], texte:(a.textContent||'').replace(/\\s+/g,' ').trim().slice(0,220), img:(a.querySelector('img')||{}).src||''})).filter(c=>c.texte))""") or "[]")
    vus, out = set(), []
    for x in c:
        if x["url"] in vus: continue
        vus.add(x["url"]); out.append(x)
    return out[:30]

for q in R:
    sortie = f"{D}/{q['id']}.json"
    if os.path.exists(sortie): continue
    img = f"{D}/{q['id']}_source.jpg"
    try:
        req = urllib.request.Request(q["image"].replace(".webp", ".jpg") if False else q["image"], headers={"User-Agent": "Mozilla/5.0"})
        data = urllib.request.urlopen(req, timeout=30).read()
        open(img, "wb").write(data)
        if data[:4] == b"RIFF":  # webp : convertir en png
            os.system(f'sips -s format png "{img}" --out "{img[:-4]}.png" >/dev/null 2>&1'); img = img[:-4] + ".png"
    except Exception as e:
        print(q["id"], "image KO", e, flush=True); continue
    t = Tab(); t.cmd("Page.bringToFront"); t.cmd("Emulation.setFocusEmulationEnabled", enabled=True); t.cmd("Page.navigate", url="https://fr.aliexpress.com/"); t.close(); time.sleep(9)
    t = Tab()
    t.js("(()=>{for(const b of document.querySelectorAll('button,div,span,a')){const s=(b.textContent||'').trim(); if((s==='Ne pas autoriser'||s==='Refuser les cookies')&&b.children.length<3) b.click()}})()")
    time.sleep(1.5)
    if not t.js("!!document.querySelector('input[type=file]')"):
        x, y = json.loads(t.js("(()=>{const r=document.querySelector('[class*=picture-search-btn]').getBoundingClientRect(); return JSON.stringify([r.x+r.width/2,r.y+r.height/2])})()"))
        for typ in ("mouseMoved", "mousePressed", "mouseReleased"):
            t.cmd("Input.dispatchMouseEvent", type=typ, x=x, y=y, button="left", clickCount=1)
        time.sleep(2.5)
    envoye = False
    for essai in range(3):
        try:
            t.js("document.querySelector('input[type=file]').id='calin-up'")
            doc = t.cmd("DOM.getDocument")["root"]["nodeId"]
            nd = t.cmd("DOM.querySelector", nodeId=doc, selector="#calin-up")["nodeId"]
            t.cmd("DOM.setFileInputFiles", nodeId=nd, files=[img]); envoye = True; break
        except Exception as e:
            print(q["id"], "reprise", essai, str(e)[:80], flush=True); time.sleep(4)
    t.close()
    if not envoye:
        continue
    u = ""
    for _ in range(15):
        time.sleep(3)
        t = Tab(); u = t.js("location.href") or ""; t.close()
        if "wholesale" in u: break
    if "punish" in u:
        print(q["id"], "CAPTCHA, arret", flush=True); break
    time.sleep(6)
    t = Tab(); res = cartes(t)
    open(f"{D}/{q['id']}.png", "wb").write(base64.b64decode(t.cmd("Page.captureScreenshot", format="png")["data"])); t.close()
    json.dump({**q, "url_resultats": u[:300], "resultats": res}, open(sortie, "w"), ensure_ascii=False, indent=1)
    print(q["id"], q["animal"], q["format"], len(res), "resultats", flush=True)
    time.sleep(45)
print("FIN", flush=True)
