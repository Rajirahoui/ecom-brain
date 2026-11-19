"""Génère une prise ElevenLabs (site web, Chrome CDP 9300) : python el_prise.py "<voix>" <texte.txt> <sortie.mp3>
La voix est choisie dans le panneau de droite (bibliothèque) ; une ligne du texte = une ligne de l'éditeur."""
import sys
from playwright.sync_api import sync_playwright
from pathlib import Path
voix, texte, sortie = sys.argv[1], sys.argv[2], sys.argv[3]
LIGNES = [l.strip() for l in Path(texte).read_text(encoding='utf-8').splitlines() if l.strip()]
with sync_playwright() as p:
    b = p.chromium.connect_over_cdp('http://127.0.0.1:9300'); pg = b.contexts[0].pages[0]
    if 'text-to-speech' not in pg.url:
        pg.goto('https://elevenlabs.io/app/speech-synthesis/text-to-speech', wait_until='domcontentloaded'); pg.wait_for_timeout(5000)
    pg.keyboard.press('Escape'); pg.wait_for_timeout(500)
    for lab in ('Passer',):
        x = pg.get_by_text(lab, exact=True).locator('visible=true')
        if x.count(): x.first.click(); pg.wait_for_timeout(800)
    champ = pg.get_by_placeholder('Commencez à taper pour rechercher...').locator('visible=true')
    if not champ.count():
        pos = pg.evaluate("""()=>{let best=null; const NL=String.fromCharCode(10); for(const e of document.querySelectorAll('span,p,div')){const t=(e.innerText||'').trim();
            if(t.indexOf(' - ')<1 || t.indexOf(NL)>=0 || t.length>100) continue; const r=e.getBoundingClientRect(); if(r.x<1000||r.width<50||r.height>60) continue;
            if(!best||r.width*r.height<best.a) best={x:r.x+r.width/2,y:r.y+r.height/2,a:r.width*r.height,t}} return best}""")
        if pos and voix in pos['t']: pos = None
        if pos:
            pg.mouse.click(pos['x'], pos['y']); pg.wait_for_timeout(2500)
            champ = pg.get_by_placeholder('Commencez à taper pour rechercher...').locator('visible=true')
    if champ.count():
        champ.first.fill(voix.split(' - ')[0]); pg.wait_for_timeout(3500)
        row = pg.get_by_text(voix, exact=True).locator('visible=true').first
        row.hover(); pg.wait_for_timeout(800)
        ry = row.bounding_box()['y']
        bts = [(abs((x.bounding_box() or {'y': 1e9})['y'] - ry), x) for x in pg.locator('button:visible').filter(has_text='Utiliser').all()]
        min(bts, key=lambda z: z[0])[1].click(); pg.wait_for_timeout(2500)
        pg.keyboard.press('Escape'); pg.wait_for_timeout(500)
    ed = pg.locator('[contenteditable=true]:visible').first
    ed.click(); pg.keyboard.press('Control+A'); pg.keyboard.press('Delete')
    for j, l in enumerate(LIGNES):
        if j: pg.keyboard.press('Shift+Enter')
        pg.keyboard.insert_text(l)
    pg.wait_for_timeout(800)
    audio = []
    pg.on('response', lambda r: audio.append(r) if 'audio' in r.headers.get('content-type', '') else None)
    pg.get_by_role('button', name=__import__('re').compile('n.rer (un|le) discours')).first.click()
    for _ in range(60):
        pg.wait_for_timeout(1000)
        if audio: break
    pg.wait_for_timeout(4000)
    if not audio: print('aucun audio capté'); pg.screenshot(path=sortie + '.png'); sys.exit(1)
    data = max((a.body() for a in audio), key=len)
    open(sortie, 'wb').write(data); print('ok', voix, len(data), 'octets')
