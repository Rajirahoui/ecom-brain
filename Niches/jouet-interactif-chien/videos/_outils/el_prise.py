"""Génère une prise ElevenLabs (site web, Chrome CDP 9300) : python el_prise.py "<voix>" <texte.txt> <sortie.mp3>
Une ligne du texte = une ligne (un paragraphe) de l'éditeur.

20-11 : l'éditeur a changé (« Eleven v4 », une voix PAR PARAGRAPHE, bouton « Adam - Dominant, Firm » au-dessus de chacun).
L'ancien choix dans le panneau de droite ne touchait plus les paragraphes : les 16 prises de la nuit du 19 au 20-11 (hooks
+ créas 1-2) sont sorties avec Adam, une voix d'homme, alors que le script affichait « ok Lucie ». Désormais : la voix est
réglée sur CHAQUE paragraphe, puis relue ; si un seul paragraphe n'a pas la voix demandée, on ne génère rien (sortie 2)."""
import re
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright

voix, texte, sortie = sys.argv[1], sys.argv[2], sys.argv[3]
LIGNES = [l.strip() for l in Path(texte).read_text(encoding='utf-8').splitlines() if l.strip()]


def boutons_voix(pg):
    """Le bouton de voix de chaque paragraphe de l'éditeur (à gauche du panneau de droite)."""
    out = []
    for x in pg.locator('button:visible').filter(has_text=' - ').all():
        bb, t = x.bounding_box(), x.inner_text().strip()
        # 28-11 : fenêtre plus étroite, le bouton de voix du panneau de droite tombait sous x=900 et comptait pour un paragraphe
        if (x.get_attribute('aria-label') or '').startswith('Sélectionner une voix'):
            continue
        if bb and bb['x'] < 900 and bb['height'] <= 45 and '\n' not in t and len(t) < 80:
            out.append((x, t))
    return out


def choisir(pg, bouton):
    bouton.click(); pg.wait_for_timeout(1200)
    dlg = pg.locator('[role=dialog]:visible').filter(has=pg.locator('input[placeholder="Rechercher des voix..."]')).first
    opt = dlg.locator('[role=option]').filter(has_text=voix)      # « En cours d'utilisation » / « Récents »
    if not opt.count():
        dlg.locator('input[placeholder="Rechercher des voix..."]').fill(voix.split(' - ')[0]); pg.wait_for_timeout(4500)
        opt = dlg.locator('[role=option]').filter(has_text=voix)
    if not opt.count():
        pg.keyboard.press('Escape'); return False
    opt.first.click(); pg.wait_for_timeout(1200)
    if pg.locator('[role=dialog]:visible input[placeholder="Rechercher des voix..."]').count():
        pg.keyboard.press('Escape'); pg.wait_for_timeout(400)
    return True


def regler_voix(pg):
    for _ in range(40):
        faux = [b for b, t in boutons_voix(pg) if t != voix]
        if not faux: break
        if not choisir(pg, faux[0]): break
    return boutons_voix(pg)


with sync_playwright() as p:
    b = p.chromium.connect_over_cdp('http://127.0.0.1:9300'); pg = b.contexts[0].pages[0]
    if 'text-to-speech' not in pg.url:
        pg.goto('https://elevenlabs.io/app/speech-synthesis/text-to-speech', wait_until='domcontentloaded'); pg.wait_for_timeout(5000)
    pg.keyboard.press('Escape'); pg.wait_for_timeout(500)
    x = pg.get_by_text('Passer', exact=True).locator('visible=true')
    if x.count(): x.first.click(); pg.wait_for_timeout(800)
    def vider():
        # un seul Ctrl+A ne sélectionne que le paragraphe courant ; deux Ctrl+A = tout l'éditeur (vérifié 20-11)
        for _ in range(8):
            ed = pg.locator('[contenteditable=true]:visible').first
            ed.click(); pg.wait_for_timeout(300)
            for _ in range(3): pg.keyboard.press('Control+A'); pg.wait_for_timeout(200)
            pg.keyboard.press('Backspace'); pg.wait_for_timeout(800)
            if len(boutons_voix(pg)) <= 1 and not texte_editeur().strip(): return True
        return False

    def texte_editeur():
        """Texte des paragraphes seul : sans le libellé des boutons de voix, l'aide (éditeur vide), « Ajouter un locuteur »."""
        t = pg.evaluate("() => [...document.querySelectorAll('[contenteditable=true]')].filter(e => e.offsetParent)"
                        ".map(e => e.innerText).join(' ')")
        for x in {voix, 'Ajouter un locuteur'} | {b for _, b in boutons_voix(pg)}:
            t = t.replace(x, ' ')
        return re.sub(r'Tapez votre texte[^\n]*', ' ', t)

    lettres = lambda t: re.sub(r'\W+', '', re.sub(r'\[[^\]]*\]', '', t)).lower()
    # 20-11 après-midi : 4 prises de hooks sont sorties avec 4 à 7 paragraphes (les textes des hooks précédents étaient
    # restés dans l'éditeur, le vidage échouait en silence) : le hook était dit en 2e position. Désormais l'éditeur doit
    # contenir EXACTEMENT nos lignes (un paragraphe par ligne, même texte), sinon on vide et on recommence ; jamais de prise sinon.
    for essai in range(3):
        vider()
        regler_voix(pg)                       # le paragraphe vide d'abord : les suivants héritent souvent de sa voix
        ed = pg.locator('[contenteditable=true]:visible').first
        ed.click()
        for j, l in enumerate(LIGNES):
            if j: pg.keyboard.press('Shift+Enter')
            pg.keyboard.insert_text(l)
        pg.wait_for_timeout(800)
        lus = [t for _, t in regler_voix(pg)]
        if len(lus) == len(LIGNES) and lettres(texte_editeur()) == lettres(''.join(LIGNES)): break
        print(f'éditeur pas propre (essai {essai + 1}) : {len(lus)} paragraphe(s) pour {len(LIGNES)} ligne(s)', flush=True)
    else:
        pg.screenshot(path=sortie + '.png')
        print(f'ÉDITEUR PAS PROPRE, rien généré : {len(lus)} paragraphe(s) pour {len(LIGNES)} ligne(s)'); sys.exit(2)
    if not lus or any(t != voix for t in lus):
        pg.screenshot(path=sortie + '.png')
        print(f'VOIX NON RÉGLÉE, rien généré : {lus}'); sys.exit(2)
    audio = []
    pg.on('response', lambda r: audio.append(r) if 'audio' in r.headers.get('content-type', '') else None)
    pg.get_by_role('button', name=re.compile('n.rer (un|le) discours')).first.click()
    for _ in range(90):
        pg.wait_for_timeout(1000)
        if audio: break
    pg.wait_for_timeout(4000)
    if not audio: print('aucun audio capté'); pg.screenshot(path=sortie + '.png'); sys.exit(1)
    data = max((a.body() for a in audio), key=len)
    open(sortie, 'wb').write(data)
    # 20-11 : une nouvelle prise rend caduques les découpes de l'ancienne (même nom) ; on les écarte, decouper.py les refait
    for suf in ('-mots.json', '-morceaux.json'):
        v = Path(sortie).with_name(Path(sortie).stem + suf)
        if v.exists(): v.replace(v.with_name(Path(sortie).stem + suf.replace('.json', '.perime.json')))
    print('ok', voix, f'sur {len(lus)} paragraphe(s) relus', len(data), 'octets')
