"""B003 — retouche de la VRAIE vidéo source au lieu de la régénérer (15/11, après le refus de Raji : « plein de scènes buguent,
ça ne remplace pas réellement avec les mannequins, ça ne se dessine pas réellement »).
Outil : Wan 2.7 Video Edit (kie, `wan/2-7-videoedit`) : vidéo source 2 à 10 s + consigne (+ une image de référence facultative).
Gestes, dessin qui se trace et décor viennent de la vraie vidéo ; le modèle change la personne et retire les sous-titres.
Même garde-fou de budget que b003.py (registre _travail/depenses.jsonl, PLAFOND de b003.py).
  python b003_edit.py tester MORCEAU            ex. S07-S09
"""
import base64, json, sys
from pathlib import Path
import b003

E = b003.T / 'edit'
PRIX_EDIT_S = 16.0   # kie.ai/wan-2-7-video : 16 cr/s en 720p (tarif du modèle Wan 2.7 ; celui du mode edit n'est pas affiché à part)

MORCEAUX = {   # nom : (première image, dernière image, consigne, image de référence ou None)
    'S07-S09': (539, 610, (
        "Edit this video. Keep the camera motion, the framing, the timing, every movement and the glowing drawing exactly as they are: "
        "the blue cat outline is traced by the marker exactly as in the original. Change only these things: (1) remove completely the "
        "big subtitle words with a thick black outline in the middle of the frame, and show what is behind them; (2) the person is a "
        "slim teenage boy: his hands are a boy's hands with fair skin and short natural nails, with NO nail polish (no red nails), no "
        "rings; his knees and legs wear light-grey sweatpants instead of white trousers; his long light-brown hair, seen from behind, "
        "stays long. Nothing else changes."), None),
}
NEGATIF = "subtitles, captions, text, letters, words, red nail polish, painted nails, rings, extra fingers, deformed hands, blurry"


def televerser_video(p):
    b64 = 'data:video/mp4;base64,' + base64.b64encode(p.read_bytes()).decode()
    return b002_api('https://kieai.redpandaai.co/api/file-base64-upload', {'base64Data': b64, 'uploadPath': 'tildane', 'fileName': p.name})['data']['downloadUrl']


def b002_api(url, corps):
    return b003.b002.api(url, corps)


def tester(nom):
    a, b, consigne, ref = MORCEAUX[nom]
    src = E / f'src-{nom}.mp4'
    duree = (b - a + 1) / b003.FPS
    cout = round(duree * PRIX_EDIT_S, 1)
    entree = {'video_url': televerser_video(src), 'prompt': consigne, 'negative_prompt': NEGATIF, 'resolution': '720p',
              'duration': 0, 'audio_setting': 'origin', 'prompt_extend': False, 'watermark': False}
    if ref: entree['reference_image'] = b003.b002.televerser(ref)
    sortie = E / f'edit-{nom}.mp4'
    b003.codex_cles.archiver(sortie)
    t, err = b003.lancer('wan/2-7-videoedit', entree, cout, f'edit-{nom}')
    if err: return f'{nom} : {err}'
    return f'{nom} : ' + b003.attendre(t, sortie)


if __name__ == '__main__':
    if len(sys.argv) > 2 and sys.argv[1] == 'tester':
        print(tester(sys.argv[2]), flush=True)
        print('dépense cumulée B003 :', b003.depense_cumulee(), '/', b003.PLAFOND)
    else:
        print(__doc__)
