"""Créa 3 (B003) v3 — 17/11, Raji : « on avait pas un homme plus réel ? … refais les scènes du mannequin, juste du mannequin
de la créa 3 ». L'homme de la créa 3 = le 1er homme (yeux bleu-gris, visage anguleux) ; la référence depuis la créa 4 = l'homme
inventé par Grok à 11 s de la créa 4 (« très bien », Raji 16/11 : yeux marron, visage plus plein), `tete-homme-P11-360.png`.
Seules les scènes où l'on voit son VISAGE changent : S01 (parle), S03 (dessine à la table ronde), S20 (parle). Les plans de mains
restent tels quels. Méthode (leçon B008 v3 : un visage précis -> Wan 2.2 Animate Replace avec son image, pas Video Edit) :
Animate Replace sur NOTRE version finale v2 (sans sous-titres), gestes et bouche gardés. Crédits : « utilise selon ton besoin,
je recharge » (Raji, 16/11 soir). Registre propre : _travail/visage/depenses.jsonl.
  python b003_visage.py devis | lancer [V01 V03 V20] | assembler
"""
import base64, json, subprocess, sys, time, urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from pathlib import Path
import av
from PIL import Image
ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parent / 'B002-ardoise'))
import b002
V = ICI / '_travail' / 'visage'
BASE = ICI / 'B003-version-finale-v2.mp4'
SORTIE = ICI / 'B003-version-finale-v3.mp4'
REF = ICI.parent / 'B004-ardoise' / '_travail' / 'mannequins' / 'tete-homme-P11-360.png'
MORCEAUX = {'V01': (0, 120), 'V03': (187, 243), 'V20': (1131, 1254)}   # images de B003 (30 i/s)
FPS, W, H = 30, 720, 1280
PRIX_S, PLAFOND = 12.5, 170.0
REGISTRE = V / 'depenses.jsonl'


def depense():
    t = {}
    if REGISTRE.exists():
        for l in REGISTRE.read_text(encoding='utf-8').splitlines():
            d = json.loads(l); e = t.setdefault(d['tache'], {'estime': 0.0, 'reel': None})
            if 'estime' in d: e['estime'] = d['estime']
            if d.get('reel') is not None: e['reel'] = float(d['reel'])
    return sum(e['reel'] if e['reel'] is not None else e['estime'] for e in t.values())


def noter(l):
    with REGISTRE.open('a', encoding='utf-8') as f: f.write(json.dumps(l, ensure_ascii=False) + '\n')


def images(video, a, b):
    out = []
    with av.open(str(video)) as c:
        for i, f in enumerate(c.decode(video=0)):
            if i > b: break
            if i >= a: out.append(f.to_image().convert('RGB').resize((W, H), Image.LANCZOS))
    return out


def extraire(nom):
    a, b = MORCEAUX[nom]; p = V / f'avant-{nom}.mp4'
    with av.open(str(p), 'w') as out:
        st = out.add_stream('libx264', rate=FPS); st.width, st.height, st.pix_fmt = W, H, 'yuv420p'; st.options = {'crf': '17'}
        for im in images(BASE, a, b):
            for q in st.encode(av.VideoFrame.from_image(im)): out.mux(q)
        for q in st.encode(): out.mux(q)
    return p


def televerser_video(p):
    b64 = 'data:video/mp4;base64,' + base64.b64encode(p.read_bytes()).decode()
    return b002.api('https://kieai.redpandaai.co/api/file-base64-upload',
                    {'base64Data': b64, 'uploadPath': 'tildane', 'fileName': p.name})['data']['downloadUrl']


def lancer(nom):
    a, b = MORCEAUX[nom]; cout = round((b - a + 1) / FPS * PRIX_S, 1)
    if depense() + cout > PLAFOND: return f'{nom} : REFUS budget ({depense():g} + {cout:g} > {PLAFOND:g})'
    src = extraire(nom)
    entree = {'video_url': televerser_video(src), 'image_url': b002.televerser(REF), 'resolution': '720p', 'nsfw_checker': False}
    rep = b002.api('https://api.kie.ai/api/v1/jobs/createTask', {'model': 'wan/2-2-animate-replace', 'input': entree})
    if rep.get('code') != 200: return f'{nom} : REFUS kie {rep.get("code")} {rep.get("msg")}'
    t = rep['data']['taskId']
    noter({'date': datetime.now().isoformat(timespec='seconds'), 'tache': t, 'quoi': nom, 'estime': cout})
    b002.journaliser({'date': datetime.now().isoformat(timespec='seconds'), 'taskId': t, 'alias': 'wan/2-2-animate-replace',
                      'model': 'wan/2-2-animate-replace', 'type': 'video', 'cout_estime': cout, 'projet': 'TDN-B003-v3', 'plan': nom})
    for _ in range(240):
        time.sleep(30)
        d = b002.api(f'https://api.kie.ai/api/v1/jobs/recordInfo?taskId={t}')['data']
        if d.get('state') == 'success':
            urllib.request.urlretrieve(json.loads(d['resultJson'])['resultUrls'][0], V / f'apres-{nom}.mp4')
            noter({'tache': t, 'reel': d.get('creditsConsumed')}); return f"{nom} : OK {d.get('creditsConsumed')} cr"
        if d.get('state') == 'fail':
            noter({'tache': t, 'reel': d.get('creditsConsumed')}); return f"{nom} : ÉCHEC {d.get('failMsg')}"
    return f'{nom} : délai dépassé'


def morceau(nom):
    """Images du résultat (25 i/s chez kie) ramenées au nombre exact d'images du morceau (30 i/s) : les positions
    intermédiaires sont faites par flux optique (interp.py de B002), pas en doublant des images (saccade une image sur cinq)."""
    import numpy as np, interp
    a, b = MORCEAUX[nom]; n = b - a + 1
    ims = [np.asarray(x, dtype=np.float32) for x in images(V / f'apres-{nom}.mp4', 0, 10 ** 6)]
    out = []
    for i in range(n):
        x = i * (len(ims) - 1) / (n - 1); j = int(x); f = x - j
        im = ims[j] if f < 1e-6 or j + 1 >= len(ims) else interp.intermediaire(ims[j], ims[j + 1], f)
        out.append(Image.fromarray(np.clip(im, 0, 255).astype(np.uint8)))
    return out


# 17/11 : Animate Replace a CHANGÉ LE PRODUIT (V20 : l'ardoise est devenue un verre de boisson verte ; V03 : feutres disparus
# de la table, tracé effacé). Leçon B003 du 15/11 confirmée : contrôler le produit. On ne prend donc du résultat que la TÊTE
# (visage, cheveux, cou), suivie image par image (YuNet), collée avec un bord fondu sur notre v2 : produit, mains, décor = v2.
MODELES = Path('C:/Users/redle/AppData/Local/Temp/claude/0b7b92acb4967c66/ce84658e-d764-4a58-a84c-5fc880a1b7e0/scratchpad/b006/modeles')


def boites(ims):
    import cv2, numpy as np
    det = cv2.FaceDetectorYN.create(str(MODELES / 'yunet.onnx'), '', (W, H), 0.5)
    bx = []
    for im in ims:
        _, f = det.detect(cv2.cvtColor(np.asarray(im), cv2.COLOR_RGB2BGR))
        bx.append(None if f is None else max(f, key=lambda r: r[2] * r[3])[:4].astype(float))
    ok = [i for i, b in enumerate(bx) if b is not None]
    for i in range(len(bx)):   # trous : boîte de l'image détectée la plus proche
        if bx[i] is None: bx[i] = bx[min(ok, key=lambda j: abs(j - i))]
    arr = np.array(bx)
    return [arr[max(0, i - 2):i + 3].mean(0) for i in range(len(arr))]   # lissage sur 5 images (pas de tremblement du masque)


_SEG = {}


def silhouette(im):
    """Masque de la personne (rembg u2net_human_seg), comme b008.masque_personnes."""
    import numpy as np
    from rembg import new_session, remove
    if 's' not in _SEG: _SEG['s'] = new_session('u2net_human_seg')
    return (np.asarray(remove(im, session=_SEG['s'], only_mask=True)) > 40).astype(np.uint8)


def compo(nom):
    # 17/11 : 1re version (ellipse large) : en V01 le fond à gauche de la tête venait du rendu Wan, qui a remplacé le haut du
    # meuble en bois par un arceau doré -> masque = zone de la tête ∩ silhouette (ancienne ∪ nouvelle) : le décor reste celui de la v2.
    import cv2, numpy as np
    a, b = MORCEAUX[nom]
    neuf, avant = morceau(nom), images(BASE, a, b)
    bn, ba = boites(neuf), boites(avant)
    out = []
    for i in range(len(neuf)):
        zone = np.zeros((H, W), np.uint8)
        for (x, y, w, h) in (bn[i], ba[i]):   # union des deux têtes : ni l'ancienne coiffure ni la nouvelle ne dépassent
            cx, cy = x + w / 2, y + h / 2
            cv2.ellipse(zone, (int(cx), int(cy - 0.15 * h)), (int(0.85 * w), int(1.3 * h)), 0, 0, 360, 1, -1)
            cv2.rectangle(zone, (int(cx - 0.4 * w), int(cy)), (int(cx + 0.4 * w), int(cy + 1.2 * h)), 1, -1)   # cou
        pers = cv2.dilate(silhouette(neuf[i]) | silhouette(avant[i]), np.ones((9, 9), np.uint8))
        m = cv2.GaussianBlur((zone & pers).astype(np.float32), (0, 0), 4)[..., None]
        out.append(Image.fromarray(np.clip(np.asarray(neuf[i], np.float32) * m + np.asarray(avant[i], np.float32) * (1 - m), 0, 255).astype(np.uint8)))
    return out


def assembler():
    neuf = {}
    for nom, (a, b) in MORCEAUX.items():
        cache = V / f'compo-{nom}.npz'   # compo() calculé une fois (rembg ~5 min), relu ensuite
        if cache.exists():
            import numpy as np
            neuf.update({a + i: Image.fromarray(x) for i, x in enumerate(np.load(cache)['images'])})
        elif (V / f'apres-{nom}.mp4').exists(): neuf.update({a + i: im for i, im in enumerate(compo(nom))})
    tmp = V / 'video-sans-son.mp4'
    with av.open(str(BASE)) as c, av.open(str(tmp), 'w') as out:
        st = out.add_stream('libx264', rate=FPS); st.width, st.height, st.pix_fmt = W, H, 'yuv420p'; st.options = {'crf': '18'}
        for i, f in enumerate(c.decode(video=0)):
            im = neuf.get(i) or f.to_image().convert('RGB').resize((W, H), Image.LANCZOS)
            for q in st.encode(av.VideoFrame.from_image(im)): out.mux(q)
        for q in st.encode(): out.mux(q)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(tmp), '-i', str(BASE), '-map', '0:v', '-map', '1:a?', '-c', 'copy',
                    str(SORTIE)], check=True)
    print('vidéo :', SORTIE, '| morceaux remplacés :', sorted(n for n in MORCEAUX if (V / f'apres-{n}.mp4').exists()))


if __name__ == '__main__':
    V.mkdir(parents=True, exist_ok=True)
    cmd, reste = (sys.argv[1] if len(sys.argv) > 1 else ''), sys.argv[2:]
    if cmd == 'devis':
        for n, (a, b) in MORCEAUX.items(): print(n, a, b, f'{(b - a + 1) / FPS:.2f} s', round((b - a + 1) / FPS * PRIX_S, 1), 'cr')
        print('engagé', depense(), '/', PLAFOND, '| solde kie', b002.solde())
    elif cmd == 'lancer':
        with ThreadPoolExecutor(3) as ex:
            for l in ex.map(lancer, reste or list(MORCEAUX)): print(l, flush=True)
        print('engagé', depense(), '/', PLAFOND)
    elif cmd == 'assembler': assembler()
    else: print(__doc__)
