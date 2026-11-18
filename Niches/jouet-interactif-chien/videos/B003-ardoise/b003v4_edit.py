"""Créa 3 v4 — 18/11 soir, test demandé par Raji : « couper la scène dans la vidéo originale du concurrent, puis demander à l'IA
d'enlever les textes et de remplacer la madame par le mannequin, fais cette méthode avec une scène ».
= retouche vidéo à vidéo, Wan 2.7 Video Edit (Kie), méthode de b003_edit.py (15/11), avec NOTRE FEMME en image de référence.
Registre et plafond : ceux de la v4 (b003v4_femme.py, _travail/v4femme/depenses.jsonl).
  python b003v4_edit.py lancer S03 | devis | apercu S03
"""
import sys
from pathlib import Path
ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI))
_argv, sys.argv = sys.argv[1:], ['x']
import b003v4_femme as v4
import b003, b003_edit as ed
import av
from PIL import Image

ed.E = v4.W4 / 'edit'
FEMME = ("(2) the woman becomes the woman of the reference image: her exact face (green-blue eyes, light freckles, the same eyebrows, "
         "nose, lips and face shape) and her blond hair pulled back in a high ponytail; ONLY her face and hair change: she keeps "
         "exactly the same clothes (the same blue long-sleeve top), the same hands, the same watch and the same ring, and she makes "
         "exactly the original's movements, with the same head angle, gaze and expression.")
ed.MORCEAUX = {
    'S03': (187, 243, ed.DEBUT + FEMME + ed.FIN, v4.MANNEQUIN),
    'S20': (1131, 1254, ed.DEBUT + FEMME + ed.FIN, v4.MANNEQUIN),
    'S01': (0, 120, ed.DEBUT + FEMME + ed.FIN, v4.MANNEQUIN),
}
ed.NEGATIF = "subtitles, captions, text, letters, words, dark hair, brown hair, black hair, extra fingers, deformed hands, blurry"


def apercu(nom):
    """source | retouche, côte à côte, joué deux fois."""
    a, ims = ed.images_morceau(nom)
    src = b003.images_source(range(a, a + len(ims)))
    cible = v4.W4 / f'apercu-edit-{nom}.mp4'
    with av.open(str(cible), 'w') as out:
        st = out.add_stream('libx264', rate=b003.FPS); st.width, st.height, st.pix_fmt = b003.W * 2, b003.H, 'yuv420p'; st.options = {'crf': '18'}
        for _ in range(2):
            for j, im in enumerate(ims):
                duo = Image.new('RGB', (b003.W * 2, b003.H)); duo.paste(src[a + j], (0, 0)); duo.paste(im, (b003.W, 0))
                for q in st.encode(av.VideoFrame.from_image(duo)): out.mux(q)
        for q in st.encode(): out.mux(q)
    print('aperçu :', cible)


if __name__ == '__main__':
    ed.E.mkdir(parents=True, exist_ok=True)
    cmd, reste = (_argv[0] if _argv else ''), _argv[1:]
    if cmd == 'devis': ed.devis()
    elif cmd == 'lancer':
        for nom in reste: print(ed.lancer(nom), flush=True)
        print('dépense v4 :', b003.depense_cumulee(), '/', b003.PLAFOND)
    elif cmd == 'apercu':
        for nom in reste: apercu(nom)
    else: print(__doc__)
