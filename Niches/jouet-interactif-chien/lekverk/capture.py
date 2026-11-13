"""Capture d'une page concurrente (clone lekverk du 13/11) par Chrome sans fenêtre.
Sorties dans <dossier>/<nom>/ : page.html (rendu), ordi.jpg, mobile.jpg, structure.json
(sections dans l'ordre, textes, images, styles calculés), images/NN_<fichier> (dans l'ordre de la page).
Usage : python capture.py <url> <nom> <dossier_sortie>"""
import json, re, sys, time, random
from pathlib import Path
from urllib.parse import urlparse
from playwright.sync_api import sync_playwright

URL, NOM, SORTIE = sys.argv[1], sys.argv[2], Path(sys.argv[3]) / sys.argv[2]
(SORTIE / 'images').mkdir(parents=True, exist_ok=True)

STRUCTURE_JS = r"""() => {
  const css = el => { const s = getComputedStyle(el); return {font: s.fontFamily, size: s.fontSize, weight: s.fontWeight, color: s.color, bg: s.backgroundColor}; };
  const big = srcset => (srcset || '').split(',').map(x => x.trim().split(' ')).filter(x => x[0]).map(([u, w]) => [u, parseInt(w) || 0]).sort((a, b) => b[1] - a[1])[0];
  const imgs = root => {
    const out = [];
    root.querySelectorAll('img, video, source, [style*="background"]').forEach(el => {
      let u = null;
      if (el.tagName === 'IMG') { const b = big(el.getAttribute('srcset') || el.getAttribute('data-srcset')); u = (b && b[0]) || el.currentSrc || el.src || el.getAttribute('data-src'); }
      else if (el.tagName === 'VIDEO') u = el.currentSrc || el.src || el.getAttribute('poster');
      else if (el.tagName === 'SOURCE') u = el.src || (big(el.srcset) || [])[0];
      else { const m = (el.getAttribute('style') || '').match(/url\(['"]?([^'")]+)/); u = m && m[1]; }
      if (u) out.push({tag: el.tagName, url: u, alt: el.getAttribute('alt') || '', w: el.naturalWidth || el.clientWidth, h: el.naturalHeight || el.clientHeight});
    });
    return out;
  };
  const blocs = [];
  const racines = document.querySelectorAll('[id^="shopify-section"]');
  racines.forEach(sec => {
    const enfants = sec.querySelectorAll(':scope > * > section, :scope section, :scope > div > div[class]');
    blocs.push({id: sec.id, classes: sec.className, hauteur: sec.offsetHeight, texte: sec.innerText.trim().slice(0, 6000),
                titres: [...sec.querySelectorAll('h1,h2,h3,h4')].map(h => ({tag: h.tagName, texte: h.innerText.trim(), style: css(h)})),
                boutons: [...sec.querySelectorAll('a.button, button, .btn, [class*=button]')].slice(0, 12).map(b => ({texte: b.innerText.trim().slice(0, 80), style: css(b)})),
                images: imgs(sec),
                sous_blocs: [...sec.querySelectorAll('[class*="section"], section')].slice(0, 80).map(x => ({cls: (x.className && x.className.baseVal === undefined ? x.className : '').toString().slice(0, 120), h: x.offsetHeight, bg: getComputedStyle(x).backgroundColor}))});
  });
  const fonts = [...document.querySelectorAll('link[href*="font"], style')].map(x => x.href || (x.textContent.match(/@font-face[^}]+}/g) || []).join('\n')).filter(Boolean).join('\n').slice(0, 20000);
  return {titre: document.title, theme: window.Shopify && Shopify.theme, body: css(document.body),
          vars: [...document.styleSheets].length, polices: fonts, sections: blocs};
}"""

def defiler(page):
    page.evaluate("""async () => { for (let y = 0; y < document.body.scrollHeight; y += 400) { window.scrollTo(0, y); await new Promise(r => setTimeout(r, 180)); } window.scrollTo(0, 0); }""")
    page.wait_for_timeout(2000)

with sync_playwright() as p:
    b = p.chromium.launch(channel='chrome', headless=True)
    # ordinateur
    ctx = b.new_context(viewport={'width': 1440, 'height': 900}, locale='nb-NO')
    page = ctx.new_page()
    page.goto(URL, wait_until='load', timeout=90000); page.wait_for_timeout(2500)
    for sel in ['button:has-text("Godta")', 'button:has-text("Accept")', '[aria-label*="lukk" i]', '[aria-label*="close" i]']:
        try:
            el = page.locator(sel).first
            if el.count() and el.is_visible(): el.click(timeout=2000); page.wait_for_timeout(500)
        except Exception: pass
    defiler(page)
    (SORTIE / 'page.html').write_text(page.content(), encoding='utf-8')
    page.screenshot(path=str(SORTIE / 'ordi.jpg'), type='jpeg', quality=75, full_page=True)
    st = page.evaluate(STRUCTURE_JS)
    if '/products/' in URL:
        handle = urlparse(URL).path.rstrip('/').split('/')[-1]
        st['produit'] = page.evaluate(f"fetch('/products/{handle}.js').then(r => r.json())")
    (SORTIE / 'structure.json').write_text(json.dumps(st, ensure_ascii=False, indent=1), encoding='utf-8')
    # images, dans l'ordre de la page, par le navigateur, avec des pauses
    vus, n = set(), 0
    urls = [i['url'] for s in st['sections'] for i in s['images']]
    if st.get('produit'): urls = ['https:' + m if m.startswith('//') else m for m in st['produit'].get('images', [])] + urls
    for u in urls:
        if u.startswith('//'): u = 'https:' + u
        if u.startswith('data:') or not u.startswith('http'): continue
        cle = re.sub(r'[?&](width|height|crop|v)=[^&]*', '', u)
        if cle in vus: continue
        vus.add(cle); n += 1
        nom = f"{n:02d}_" + re.sub(r'[^\w.-]', '_', urlparse(u).path.split('/')[-1])[:80]
        try:
            u_hd = re.sub(r'([?&])width=\d+', r'\1width=2000', u)
            r = ctx.request.get(u_hd, timeout=60000)
            if r.status == 429: time.sleep(20); r = ctx.request.get(u_hd, timeout=60000)
            if r.ok: (SORTIE / 'images' / nom).write_bytes(r.body())
            print(n, r.status, nom)
        except Exception as e: print(n, 'ERREUR', nom, e)
        time.sleep(random.uniform(0.6, 1.4))
    ctx.close()
    # mobile
    ctx = b.new_context(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True, device_scale_factor=2, locale='nb-NO')
    page = ctx.new_page()
    page.goto(URL, wait_until='load', timeout=90000); page.wait_for_timeout(2500)
    defiler(page)
    page.screenshot(path=str(SORTIE / 'mobile.jpg'), type='jpeg', quality=70, full_page=True)
    ctx.close(); b.close()
print('fini', SORTIE)
