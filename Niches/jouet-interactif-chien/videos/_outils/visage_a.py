"""Remet la mannequin A (la femme de nos créas) dans un plan où l'IA a dérivé vers un autre visage.

20/11 ~00h45, Raji (captures de la créa 4 « COULEURS » et de la créa 3 « POUR MON FILS ») : « le modèle de la femme réelle
utilisée est celui-ci, mais toi des fois tu utilises un modèle IA qui n'est pas notre modèle et qui ne fait pas du tout réel ».
Scan SFace des 6 créas Lucie (contre mannequin-A + ses 2 captures) : plans face caméra 0,74-0,90 ; créa 3 S03 (profil) 0,31-0,42.
⚠️ Raji (20/11 ~01h) : « la créa 3 femme de profil, le mannequin est BON » -> un SFace bas de profil n'est pas une preuve ; c'est Raji
qui désigne les moments à corriger (page `videos/_revue-femme/index.html`). Ne pas toucher à la main d'homme de la créa 3.
Méthode = leçon du 16/11 (créa 8 E02) : visage d'UN mannequin précis -> Wan 2.2 Animate Replace avec SON image (Video Edit garde
le visage d'origine). Image = tete-A.png (aucun objet dedans : un objet dans la référence passe dans la scène, leçon du 15/11).

⛔ 20/11 ~01h, ÉCHEC du 1er essai (25 cr, `_travail-visage-a/ecarte-remplace-S03-scene-refaite.mp4`) : Animate Replace a
REFAIT TOUTE LA SCÈNE (autre pièce, l'ardoise devenue un bol, femme aux cheveux courts, SFace A 0,06-0,20 contre 0,35 avant).
Ne pas relancer tel quel : la femme de S03 est coupée au bord gauche et de profil, le modèle ne la suit pas.

    python visage_a.py B003 S03 lancer      # tirage Kie (~25 cr)
    python visage_a.py B003 S03 verif       # SFace image par image + planche
    python visage_a.py B003 S03 coller      # remplace les images dans B003 et B007 (-femme-ia.mp4), sauvegarde -avant-visageA
"""
import base64, json, sys, time, urllib.request
from datetime import datetime
from pathlib import Path

import av, cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont

VID = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(VID / 'B002-ardoise'))
import b002

FPS, W, H = 30, 720, 1280
REF_A = VID / 'B003-ardoise/_travail/ziad-femme/v2/mannequin/tete-A.png'
MOD = VID / 'B003-ardoise/_travail/v4femme/modeles'
T = VID / '_travail-visage-a'
REGISTRE = T / 'depenses.jsonl'
PLAFOND = 60.0           # 20/11 : S03 (25 cr) + un second essai au plus. Au-delà : demander à Raji.
PRIX_S = 12.5            # wan/2-2-animate-replace, 720p (kie.ai/wan-animate)
# plan -> (créa d'origine, première image, dernière image, [(autre créa qui reprend le plan, décalage d'images)])
PLANS = {'S03': ('B003', 187, 243, [('B007', 65 - 121)])}   # B007 = B004 869-933 (65 im.) puis B003 dès l'image 121


def video(crea): return VID / f'{crea}-ardoise' / f'{crea}-version-finale-femme-ia.mp4'


def lire(f):
    with av.open(str(f)) as c: return [x.to_image().convert('RGB') for x in c.decode(video=0)]


def ecrire(f, ims):
    with av.open(str(f), 'w') as out:
        st = out.add_stream('libx264', rate=FPS); st.width, st.height, st.pix_fmt = ims[0].size[0], ims[0].size[1], 'yuv420p'
        st.options = {'crf': '14'}
        for im in ims:
            for q in st.encode(av.VideoFrame.from_image(im)): out.mux(q)
        for q in st.encode(): out.mux(q)


def depense():
    if not REGISTRE.exists(): return 0.0
    return sum(float(d.get('reel') or d.get('estime') or 0) for d in map(json.loads, REGISTRE.read_text(encoding='utf-8').splitlines()) if 'tache' in d and 'estime' in d)


def noter(d):
    with open(REGISTRE, 'a', encoding='utf-8') as f: f.write(json.dumps(d, ensure_ascii=False) + '\n')


def lancer(pid):
    crea, a, b, _ = PLANS[pid]; n = b - a + 1; total = max(n, 2 * FPS)
    sortie = T / f'remplace-{pid}.mp4'
    if sortie.exists(): return f'{pid} : déjà fait ({sortie.name})'
    cout = round(total / FPS * PRIX_S, 1)
    if depense() + cout > PLAFOND: raise SystemExit(f'REFUS budget : {depense():g} + {cout:g} > {PLAFOND:g}')
    s = b002.solde()
    if s < cout + 1: raise SystemExit(f'REFUS solde Kie : {s} < {cout}')
    ims = lire(video(crea))[a:b + 1]
    src = T / f'src-{pid}.mp4'; ecrire(src, [ims[min(i, n - 1)] for i in range(total)])
    b64 = 'data:video/mp4;base64,' + base64.b64encode(src.read_bytes()).decode()
    url = b002.api('https://kieai.redpandaai.co/api/file-base64-upload', {'base64Data': b64, 'uploadPath': 'tildane', 'fileName': src.name})['data']['downloadUrl']
    entree = {'video_url': url, 'image_url': b002.televerser(REF_A), 'resolution': '720p', 'nsfw_checker': False}
    rep = b002.api('https://api.kie.ai/api/v1/jobs/createTask', {'model': 'wan/2-2-animate-replace', 'input': entree})
    if rep.get('code') != 200: return f'{pid} : REFUS kie {rep.get("code")} {rep.get("msg")}'
    t = rep['data']['taskId']
    noter({'date': datetime.now().isoformat(timespec='seconds'), 'tache': t, 'quoi': f'visageA-{pid}', 'estime': cout})
    b002.journaliser({'date': datetime.now().isoformat(timespec='seconds'), 'taskId': t, 'alias': 'wan/2-2-animate-replace',
                      'model': 'wan/2-2-animate-replace', 'type': 'video', 'cout_estime': cout, 'projet': 'TDN-visage-A', 'plan': pid})
    print(f'{pid} : tâche {t} ({cout} cr estimés), attente…', flush=True)
    for _ in range(240):
        time.sleep(30)
        d = b002.api(f'https://api.kie.ai/api/v1/jobs/recordInfo?taskId={t}')['data']
        if d.get('state') == 'success':
            urllib.request.urlretrieve(json.loads(d['resultJson'])['resultUrls'][0], sortie)
            noter({'tache': t, 'reel': d.get('creditsConsumed')}); return f"{pid} : OK {d.get('creditsConsumed')} cr"
        if d.get('state') == 'fail':
            noter({'tache': t, 'reel': d.get('creditsConsumed')}); return f"{pid} : ÉCHEC {d.get('failMsg')}"
    return f'{pid} : délai dépassé'


def images_plan(pid):
    """Images rendues, ramenées au nombre d'images du plan (les images de remplissage jusqu'à 2 s sont retirées)."""
    crea, a, b, _ = PLANS[pid]; n = b - a + 1; total = max(n, 2 * FPS)
    ims = [x.resize((W, H), Image.LANCZOS) for x in lire(T / f'remplace-{pid}.mp4')]
    utiles = max(1, round(len(ims) * n / total))
    return [ims[min(utiles - 1, round(i * (utiles - 1) / max(1, n - 1)))] for i in range(n)]


def sface():
    rec = cv2.FaceRecognizerSF.create(str(MOD / 'sface.onnx'), '')
    def emp(im):
        b = cv2.cvtColor(np.asarray(im), cv2.COLOR_RGB2BGR); h, w = b.shape[:2]
        det = cv2.FaceDetectorYN.create(str(MOD / 'yunet.onnx'), '', (w, h), 0.6); det.setInputSize((w, h))
        _, f = det.detect(b)
        if f is None or not len(f): return None
        return rec.feature(rec.alignCrop(b, max(f, key=lambda r: r[2] * r[3])))
    ref = emp(Image.open(REF_A).convert('RGB'))
    return lambda im: (lambda e: None if e is None else float(rec.match(e, ref, cv2.FaceRecognizerSF_FR_COSINE)))(emp(im))


def verif(pid):
    crea, a, b, _ = PLANS[pid]
    avant = lire(video(crea))[a:b + 1]; apres = images_plan(pid); s = sface()
    sa = [s(x) for x in avant[::4]]; sb = [s(x) for x in apres[::4]]
    print('SFace A avant :', [None if x is None else round(x, 2) for x in sa])
    print('SFace A après :', [None if x is None else round(x, 2) for x in sb])
    f = ImageFont.truetype('arial.ttf', 26); idx = list(range(0, len(avant), max(1, len(avant) // 5)))[:6]
    pl = Image.new('RGB', (360 * len(idx), 1280), 'white'); d = ImageDraw.Draw(pl)
    for k, i in enumerate(idx):
        pl.paste(avant[i].resize((360, 640)), (360 * k, 0)); pl.paste(apres[i].resize((360, 640)), (360 * k, 640))
        d.text((360 * k + 6, 6), f'avant {a + i}', fill='red', font=f); d.text((360 * k + 6, 646), f'après {a + i}', fill='lime', font=f)
    pl.save(T / f'verif-{pid}.jpg', quality=88); print('planche', T / f'verif-{pid}.jpg')


def coller(pid):
    crea, a, b, autres = PLANS[pid]; neuf = images_plan(pid)
    for c, dec in [(crea, 0)] + autres:
        f = video(c); sauve = f.with_name(f.stem + '-avant-visageA.mp4')
        if not sauve.exists(): sauve.write_bytes(f.read_bytes())
        ims = lire(sauve)
        for i, im in enumerate(neuf): ims[a + dec + i] = im
        ecrire(f, ims); print(f'{c} : images {a + dec}-{b + dec} remplacées ({f.name}, ancienne : {sauve.name})')


if __name__ == '__main__':
    T.mkdir(exist_ok=True)
    crea, pid, cmd = sys.argv[1:4]
    assert PLANS[pid][0] == crea
    print({'lancer': lancer, 'verif': verif, 'coller': coller}[cmd](pid) or '')
