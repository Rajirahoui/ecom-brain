"""Créa 3 / créa 7 — S02 (images 121-186 de la créa 3 = 65-130 de la créa 7), 17/11. Raji : « il y a une scène qui bug […]
remplace la fille par le mannequin sans que ça bug, juste dans cette scène ; utilise Wan, qui permet de rien changer à la vidéo
et de juste remplacer par le mannequin qu'on veut ».
Historique : Grok (version en place) invente cheveux, lunettes et main ; Wan 2.7 Video Edit gardait les cheveux de la fille
(15/11, deux fois) ; Wan 2.2 Animate Replace (15/11) a changé l'ardoise en LIVRE, parce que la photo de référence de l'ado
(ado-de-dos-833.png) contenait une ardoise avec un dessin, recopiée par Wan.
Méthode : Wan 2.2 Animate Replace sur la vraie vidéo sans sous-titres (edit/avant-remplace-S02.mp4 : gestes, caméra et ardoise
d'origine), avec une référence PROPRE de l'ado (Codex : même ado de dos, fond gris uni, aucun objet).
  python b003_s02.py lancer | monter
"""
import json, sys, time, urllib.request
from datetime import datetime
from pathlib import Path
import av
from PIL import Image
ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI))
import b003_visage as bv   # televerser_video, images, registre propre (_travail/visage/depenses.jsonl), b002
b002 = bv.b002
ENTREE = ICI / '_travail' / 'edit' / 'avant-remplace-S02.mp4'
REF = ICI / '_travail' / 'mannequins' / 'ado-de-dos-ref-propre-720.jpg'
SORTIE = ICI / '_travail' / 'v3homme' / 'S02-remplace.mp4'
A, B = 121, 186
bv.PLAFOND = 220.0   # registre commun aux corrections de la créa 3 du 17/11 (112,5 Animate Replace visage + ~37,5 ici)


def lancer():
    cout = 37.5
    if bv.depense() + cout > bv.PLAFOND: return f'REFUS budget ({bv.depense():g} + {cout:g} > {bv.PLAFOND:g})'
    entree = {'video_url': bv.televerser_video(ENTREE), 'image_url': b002.televerser(REF), 'resolution': '720p', 'nsfw_checker': False}
    rep = b002.api('https://api.kie.ai/api/v1/jobs/createTask', {'model': 'wan/2-2-animate-replace', 'input': entree})
    if rep.get('code') != 200: return f'REFUS kie {rep.get("code")} {rep.get("msg")}'
    t = rep['data']['taskId']
    bv.noter({'date': datetime.now().isoformat(timespec='seconds'), 'tache': t, 'quoi': 'S02', 'estime': cout})
    b002.journaliser({'date': datetime.now().isoformat(timespec='seconds'), 'taskId': t, 'alias': 'wan/2-2-animate-replace',
                      'model': 'wan/2-2-animate-replace', 'type': 'video', 'cout_estime': cout, 'projet': 'TDN-B003-v3', 'plan': 'S02'})
    for _ in range(240):
        time.sleep(30)
        d = b002.api(f'https://api.kie.ai/api/v1/jobs/recordInfo?taskId={t}')['data']
        if d.get('state') == 'success':
            urllib.request.urlretrieve(json.loads(d['resultJson'])['resultUrls'][0], SORTIE)
            bv.noter({'tache': t, 'reel': d.get('creditsConsumed')}); return f"S02 : OK {d.get('creditsConsumed')} cr"
        if d.get('state') == 'fail':
            bv.noter({'tache': t, 'reel': d.get('creditsConsumed')}); return f"S02 : ÉCHEC {d.get('failMsg')}"
    return 'S02 : délai dépassé'


def images_s02():
    """Résultat (25 i/s) ramené aux 66 images du plan (30 i/s) par flux optique."""
    import numpy as np
    sys.path.insert(0, str(ICI.parent / 'B002-ardoise')); import interp
    ims = [np.asarray(x, dtype=np.float32) for x in bv.images(SORTIE, 0, 10 ** 6)]
    n = B - A + 1; out = []
    for i in range(n):
        x = i * (len(ims) - 1) / (n - 1); j = int(x); f = x - j
        im = ims[j] if f < 1e-6 or j + 1 >= len(ims) else interp.intermediaire(ims[j], ims[j + 1], f)
        out.append(Image.fromarray(np.clip(im, 0, 255).astype(np.uint8)))
    return out


# 17/11 ~01h45 : avec la référence propre, l'ado est bon (cheveux, sweat), mais Wan invente encore le contenu de l'ardoise (une
# feuille blanche à fleurs au lieu du dessin bleu). On ne garde donc du rendu que la PERSONNE (silhouette de l'ado ∪ silhouette
# de la fille), posée sur la vraie vidéo ; la lumière du rendu (plus claire, plus froide) est ramenée à celle de la scène par
# un gain par couleur mesuré sur le décor commun. Ardoise, décor et caméra = vidéo d'origine.
def compo():
    import numpy as np, cv2
    neuf = images_s02(); avant = bv.images(ENTREE, 0, B - A)
    out = []
    for n_, a_ in zip(neuf, avant):
        sn, sa = bv.silhouette(n_), bv.silhouette(a_)
        N, O = np.asarray(n_, np.float32), np.asarray(a_, np.float32)
        decor = cv2.erode(((sn | sa) == 0).astype(np.uint8), np.ones((25, 25), np.uint8)).astype(bool)
        gain = (O[decor].mean(0) + 1) / (N[decor].mean(0) + 1) if decor.sum() > 5000 else np.ones(3)
        m = cv2.GaussianBlur(cv2.dilate(sn | sa, np.ones((7, 7), np.uint8)).astype(np.float32), (0, 0), 3)[..., None]
        out.append(Image.fromarray(np.clip(N * gain * m + O * (1 - m), 0, 255).astype(np.uint8)))
    np.savez_compressed(ICI / '_travail' / 'v3homme' / 'S02-compo.npz', a0=A, images=np.stack([np.asarray(x) for x in out]))
    return out


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else ''
    if cmd == 'lancer': print(lancer()); print('engagé', bv.depense(), '/', bv.PLAFOND)
    elif cmd == 'compo': print(len(compo()), 'images')
    else: print(__doc__)


# 17/11 ~02h : Raji : « la scène est très bien, le seul problème est que le produit a changé ; il ne faut pas que la scène réelle
# change, juste le mannequin ». Collages (personne sur la vraie scène, puis vraie ardoise sur Wan) ratés : scène trop sombre,
# détourage qui déborde. -> Wan 2.7 Video Edit (l'outil qui garde la vidéo et ne change que la personne), sur la vraie vidéo
# sans sous-titres, avec la référence PROPRE de l'ado (de dos, cheveux visibles) et la consigne ADO3 de la créa 3.
SORTIE_EDIT = ICI / '_travail' / 'v3homme' / 'S02-videoedit.mp4'


def lancer_edit():
    import b003_edit as be
    cout = 48.0
    if bv.depense() + cout > bv.PLAFOND: return f'REFUS budget ({bv.depense():g} + {cout:g} > {bv.PLAFOND:g})'
    consigne = (be.DEBUT + be.ADO3 + " The LED drawing board, its stand, its glowing frame and the drawing on it are the real product: "
                "they stay exactly as in the original video, never replaced by paper, a book or another drawing." + be.FIN)
    entree = {'video_url': bv.televerser_video(ENTREE), 'prompt': consigne, 'negative_prompt': be.NEGATIF, 'resolution': '720p',
              'duration': 0, 'audio_setting': 'origin', 'prompt_extend': False, 'watermark': False,
              'reference_image': b002.televerser(REF)}
    rep = b002.api('https://api.kie.ai/api/v1/jobs/createTask', {'model': 'wan/2-7-videoedit', 'input': entree})
    if rep.get('code') != 200: return f'REFUS kie {rep.get("code")} {rep.get("msg")}'
    t = rep['data']['taskId']
    bv.noter({'date': datetime.now().isoformat(timespec='seconds'), 'tache': t, 'quoi': 'S02-videoedit', 'estime': cout})
    b002.journaliser({'date': datetime.now().isoformat(timespec='seconds'), 'taskId': t, 'alias': 'wan/2-7-videoedit',
                      'model': 'wan/2-7-videoedit', 'type': 'video', 'cout_estime': cout, 'projet': 'TDN-B003-v3', 'plan': 'S02'})
    for _ in range(240):
        time.sleep(30)
        d = b002.api(f'https://api.kie.ai/api/v1/jobs/recordInfo?taskId={t}')['data']
        if d.get('state') == 'success':
            urllib.request.urlretrieve(json.loads(d['resultJson'])['resultUrls'][0], SORTIE_EDIT)
            bv.noter({'tache': t, 'reel': d.get('creditsConsumed')}); return f"S02 Video Edit : OK {d.get('creditsConsumed')} cr"
        if d.get('state') == 'fail':
            bv.noter({'tache': t, 'reel': d.get('creditsConsumed')}); return f"S02 Video Edit : ÉCHEC {d.get('failMsg')}"
    return 'S02 Video Edit : délai dépassé'


if __name__ == '__main__' and sys.argv[1:2] == ['edit']:
    print(lancer_edit()); print('engagé', bv.depense(), '/', bv.PLAFOND)
