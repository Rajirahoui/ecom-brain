"""Plans « mains seules » refaits par l'IA avec les MAINS DE LA DAME (19/11, Raji) : « tu vas utiliser la méthode des agents
avec Grok, comme d'habitude » — le collage sans IA de mains_femme.py laissait un flou à la place des sous-titres.
Méthode des agents : clés Codex sur les VRAIES images du concurrent (la main de la dame reste telle quelle, seuls les
sous-titres partent), puis UN tirage Grok par plan entre ces clés (repères aux secondes entières, comme b00N.tirer).
Tout vit dans B00N-ardoise/_travail/femme/mains-ia/ (clés, clips, registre de dépense propre, plafond PLAFOND ci-dessous) ;
les fichiers de la créa ne sont pas modifiés.
  python mains_ia.py B006 cles P02 [P03 ...] [--essais 2]
  python mains_ia.py B006 grok P02 [...] [--dry-run]       (PAYANT, 4,5 cr/s en 720p)
  python mains_ia.py B006 apercu P02 [...]                 nuit (sans IA) | IA, côte à côte, pour le téléphone
  python mains_ia.py B006 assembler                        B006-version-finale-femme.mp4 avec les plans IA déjà tirés
"""
import json, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

VID = Path(__file__).resolve().parents[1]
CREA = sys.argv[1]
D = VID / f'{CREA}-ardoise'
for p in (D, VID / 'B002-ardoise', VID / 'B003-ardoise', VID / 'B004-ardoise'): sys.path.insert(0, str(p))
_args, sys.argv = sys.argv[2:], ['x']
import importlib
import av
import numpy as np
from PIL import Image, ImageDraw
m = importlib.import_module(CREA.lower())
import codex_cles

F = m.T / 'femme' / 'mains-ia'
m.CLES, m.CLIPS, m.VERIF, m.BRUTS = F / 'cles', F / 'clips', F / 'verif', F / 'codex'
m.REGISTRE, m.PROJET = F / 'depenses.jsonl', f'TDN-{CREA}-mains-femme-ia'
# 19/11 : test d'une main validé d'abord par Raji (4,5 cr), puis « si c'est bon, tu feras tout » (devis ~500 cr pour les 5 créas)
m.PLAFOND = 10.0
BASE = D / f'{CREA}-version-finale-femme.mp4'      # version de la nuit (mains collées sans IA)

K_MAIN = ("2) every hand and forearm stays EXACTLY as it is in this frame: the same woman's hands with the same skin, the same "
          "nails and nail polish, the same rings, sleeves and jewellery, the same fingers, grip and position, and whatever they hold; "
          "never change a hand into another hand, never add or remove a finger or a hand; ")


def prompt_cle(k):
    return codex_cles.ENTETE + m.K_DEBUT + K_MAIN + m.K_FIN


def feminin(t):
    return (t.replace("A man's hands", "A woman's hands").replace("a man's hands", "a woman's hands")
             .replace("A man's hand", "A woman's hand").replace("a man's hand", "a woman's hand").replace("the man's hand", "the woman's hand"))


PERSONNE_F = (" The same woman's hand in every frame, exactly the hand of the reference frames: same skin, same nails and nail "
              "polish, same rings and sleeve; five fingers; no morphing.")


def requete(pid):
    _, a, b, qui, genre, desc = m.plan(pid)
    consigne = feminin(getattr(m, 'CONSIGNES_' + CREA, {}).get(pid, ''))
    prompt = (feminin(desc) + m.INTRO + m.GENRE[genre] + PERSONNE_F + (m.MAINS_TXT if pid in m.MAINS_SEULES else '')
              + consigne + m.FIN)
    return m.cles_plan(pid), m.duree(pid), prompt


m.requete = requete
m.prompt_cle = prompt_cle
m.refs_cle = lambda k: [m.CLES / f'orig-{k:04d}.png']   # aucune référence : la main de la vraie image reste


def apercu(pids):
    base = {}
    with av.open(str(BASE)) as c:
        for i, f in enumerate(c.decode(video=0)): base[i] = f
    for pid in pids:
        a, ims = m.images_plan(pid)
        cible = F / 'verif' / f'apercu-{pid}.mp4'
        with av.open(str(cible), 'w') as out:
            st = out.add_stream('libx264', rate=m.FPS); st.width, st.height, st.pix_fmt = 720, 640, 'yuv420p'; st.options = {'crf': '20'}
            for _ in range(3):
                for j, im in enumerate(ims):
                    duo = Image.new('RGB', (720, 640)); dr = ImageDraw.Draw(duo)
                    duo.paste(base[a + j].to_image().convert('RGB').resize((360, 640)), (0, 0)); duo.paste(im.resize((360, 640)), (360, 0))
                    dr.text((6, 6), 'NUIT (sans IA)', fill='red'); dr.text((366, 6), 'IA (Codex + Grok)', fill='red')
                    for q in st.encode(av.VideoFrame.from_image(duo)): out.mux(q)
            for q in st.encode(): out.mux(q)
        print('aperçu :', cible)


def assembler():
    neuf, faits = {}, []
    for p in m.PLANS:
        if (m.CLIPS / f'{p[0]}-plan.mp4').exists():
            a, ims = m.images_plan(p[0]); neuf.update({a + i: im for i, im in enumerate(ims)}); faits.append(p[0])
    tmp = F / 'video.mp4'
    with av.open(str(BASE)) as c, av.open(str(tmp), 'w') as out:
        st = out.add_stream('libx264', rate=m.FPS); st.width, st.height, st.pix_fmt = 720, 1280, 'yuv420p'; st.options = {'crf': '18'}
        for i, f in enumerate(c.decode(video=0)):
            im = neuf.get(i) or f.to_image().convert('RGB').resize((720, 1280))
            for q in st.encode(av.VideoFrame.from_image(im.convert('RGB'))): out.mux(q)
        for q in st.encode(): out.mux(q)
    sortie = D / f'{CREA}-version-finale-femme-ia.mp4'
    codex_cles.archiver(sortie); tmp.replace(sortie); print('vidéo :', sortie, '| plans IA :', faits)


if __name__ == '__main__':
    for d in (m.CLES, m.CLIPS, m.VERIF, m.BRUTS): d.mkdir(parents=True, exist_ok=True)
    essais = 2
    if '--essais' in _args: j = _args.index('--essais'); essais = int(_args[j + 1]); del _args[j:j + 2]
    dry = '--dry-run' in _args; _args = [x for x in _args if x != '--dry-run']
    cmd, reste = (_args[0] if _args else ''), _args[1:]
    if cmd == 'cles': m.cles(reste, essais, 4); m.verif()
    elif cmd == 'grok':
        with ThreadPoolExecutor(3) as ex:
            for l in ex.map(lambda p: m.tirer(p, dry), reste): print(l, flush=True)
        print('dépense mains IA', CREA, ':', m.depense_cumulee(), '/', m.PLAFOND)
    elif cmd == 'apercu': apercu(reste)
    elif cmd == 'assembler': assembler()
    else: print(__doc__)
