import sys, time
sys.path.insert(0, "/Users/rajirahoui/Documents/Ecom Brain/_Scripts")
from cdp_headless import Chrome
S = "/private/tmp/claude-501/-Users-rajirahoui-Documents-Ecom-Brain/241d01ae-0251-470d-93a9-25fa58676d68/scratchpad/rendu/caps"
SC = [
 ("menu", "AccueilV2", 390, "document.querySelector('button[aria-label=\"Ouvrir le menu\"]').click()", 0),
 ("menu-bas", "AccueilV2", 390, "document.querySelector('button[aria-label=\"Ouvrir le menu\"]').click(); setTimeout(()=>{document.querySelector('.mdrawer').scrollTop=9999},600)", 0),
#("recherche", "FicheV2", 390, "document.querySelector('button[aria-label=\"Rechercher\"]').click()", 0),
 ("filtres", "CollectionV2", 390, "[...document.querySelectorAll('button')].find(b=>b.textContent.includes('Filtrer et trier')).click()", 0),
#("ajout", "CollectionPlatsV2", 390, "document.querySelector('button[aria-label^=\"Ajouter\"]').click()", 0),
#("pied", "SecuriteV2", 390, "[...document.querySelectorAll('.fcol-h')][0].click(); document.querySelector('footer').scrollIntoView()", 0),
#("fiche-sticky", "FicheV2", 390, "window.scrollTo(0, 1400)", 0),
 ("mega", "AccueilV2", 1440, "document.querySelector('.navd button').click()", 0),
 ("desk-coll", "CollectionV2", 1440, "0", 0),
]
c = Chrome(port=9342, profile=f"/tmp/cdp-cal-i-{int(time.time())}")
try:
    for nom, page, w, js, _ in SC:
        c.emulate(w, 844 if w < 800 else 900, dpr=1, mobile=False)
        c.goto(f"http://localhost:8765/{page}.dc.html", wait=5)
        r = c.js(f"(()=>{{try{{ {js}; return 'ok' }}catch(e){{return 'ERR '+e.message}}}})()")
        time.sleep(1.4)
        c.shot(f"{S}/I-{nom}.png")
        etat = c.js("JSON.stringify({menu:!!document.querySelector('.mdrawer'),sheet:!!document.querySelector('.sheet'),mega:!!document.querySelector('.mega'),search:!!document.querySelector('.spanel'),toast:(document.querySelector('.toast')||{}).textContent||'',pied:(document.querySelector('.fcol-body.on')||{}).textContent||'',sw:document.documentElement.scrollWidth})")
        print(nom, r, etat, flush=True)
finally:
    c.close()
