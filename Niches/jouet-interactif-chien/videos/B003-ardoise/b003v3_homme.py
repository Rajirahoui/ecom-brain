"""Créa 3 (B003) v3 — 17/11 : l'homme de la créa 3 devient l'homme de la créa 4 (visage de 11 s, « très bien »).
Raji : « fais comme la créa 4, la vidéo est tellement parfaite », puis « ok lance ». Méthode de la créa 4, consignes reprises mot
pour mot (b004.py) :
- clés Codex sur les VRAIES images du concurrent, références de tête = tete-homme-P11-360 / -348 (B004), consigne « FACE : warm
  brown eyes, the same nose, jaw and face shape » ; plans qui parlent : clé de début et de fin, bouche fermée (K_BOUCHE) ;
- Grok 1.5, durée réelle du plan (parole), clés de début et de fin seulement, son natif qui dit la phrase française (lèvres) ;
- en plus (leçon B006, après la créa 4) : une clé ANCRE par plan, que les autres clés du plan recopient pour la tête ;
- S03 (il dessine, de profil, ne parle pas) : 5 clés aux secondes entières (tirage de 4 s), méthode de B008 v6.
Seuls S01, S03 et S20 changent ; le reste = B003-version-finale-v2.mp4. Dossier : _travail/v3homme (les clés de la v2 restent).
  python b003v3_homme.py cles | verif | grok [S01 S03 S20] | assembler | comparaison
"""
import subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI)); sys.path.insert(0, str(ICI.parent / 'B004-ardoise'))
import av
from PIL import Image, ImageDraw
import b003, b004

PLANS_V3 = ['S01', 'S02', 'S03', 'S20']   # S02 ajouté le 17/11 (fille de dos -> ado, ardoise réelle)
W3 = b003.T / 'v3homme'
b003.CLES, b003.CLIPS, b003.VERIF, b003.BRUTS = W3 / 'cles', W3 / 'clips', W3 / 'verif', W3 / 'codex'
b003.REGISTRE, b003.PLAFOND, b003.PROJET = W3 / 'depenses.jsonl', 100.0, 'TDN-B003-v3-homme'   # devis ~55 cr ; +22,5 pour S02 (17/11, Raji : « les crédits utilise selon ton besoin »)
b003.TETE_HOMME, b003.TETE_HOMME_2 = b004.TETE_HOMME, b004.TETE_HOMME_2
b003.PERSONNES['homme'] = b004.PERSONNES['homme']   # « same face with warm brown eyes… no morphing » (créa 4)
BASE = b003.ICI / 'B003-version-finale-v2.mp4'
SORTIE = b003.ICI / 'B003-version-finale-v3.mp4'
ANCRE = {'S01': 0, 'S03': 187, 'S20': 1131}
K_ANCRE = (" The LAST attached image is another frame of this same shot, already edited: the man in it must look EXACTLY the same "
           "here: the same face, the same haircut, hair colour and length, the same beard, the same hands and the same royal-blue "
           "top; only seen from this frame's camera angle, pose and expression. Copy nothing else from it: the framing, the drawings "
           "and the background come from the FIRST image. ")


def refs_et_texte(qui, pid=None):
    """Version de la créa 4 (b004.refs_et_texte) pour l'homme : deux vues de sa tête + sa main, ligne FACE."""
    if pid in b003.MAINS_SEULES or 'homme' not in qui:
        return _refs_b003(qui, pid)
    refs = [b004.TETE_HOMME, b004.TETE_HOMME_2, b003.MAIN_HOMME]
    noms = ["a close crop of OUR MAN's head (his exact face: warm brown eyes, full face, dark-brown hair greying at the temples, "
            "stubble)", "another view of OUR MAN's same head", "a close crop of OUR MAN's hand holding a marker"]
    txt = (" The other attached images, in order after the first one, are: " + '; '.join(noms) + ". Use them ONLY for the identity "
           "of these people (face, hair, skin, hands, clothes colour); never copy their pose, head angle, expression, framing, light or "
           "background: the first image decides all of that. FACE: the man has exactly the face of the head references: warm brown "
           "eyes, the same nose, jaw and face shape. ")
    return refs, txt


_refs_b003 = b003.refs_et_texte
b003.refs_et_texte = refs_et_texte
_prompt_b003, _refs_cle_b003, _duree_b003 = b003.prompt_cle, b003.refs_cle, b003.duree


def prompt_cle(k):
    pid = b003.plan_de(k)[0]
    return _prompt_b003(k) + (K_ANCRE if pid in ANCRE and k != ANCRE[pid] else '')


def refs_cle(k):
    pid = b003.plan_de(k)[0]
    return _refs_cle_b003(k) + ([b003.CLES / f'cle-{ANCRE[pid]:04d}.png'] if pid in ANCRE and k != ANCRE[pid] else [])


def duree(pid):
    if pid == 'S02': return 5   # S02 : 66 images, 6 clés (une toutes les 13 images) ; la v2 n'en avait que 3 -> lunettes, cheveux inventés
    return 4 if pid == 'S03' else _duree_b003(pid)   # S03 : 57 images, 5 clés aux secondes entières (une toutes les 14 images)


b003.prompt_cle, b003.refs_cle, b003.duree = prompt_cle, refs_cle, duree

# 17/11 ~02h30 — S02 (la fille de dos -> l'ado). Raji : « la vidéo doit être la même avec le même produit… aide-toi de Codex ».
# Wan (Animate Replace puis Video Edit) redessinait l'ardoise (feuille à fleurs, visage au trait). Ici : clés Codex sur 6 vraies
# images (l'ado seul change, ardoise au pixel près), ancre 121, référence de l'ado PROPRE (de dos, aucun objet), puis Grok.
ANCRE['S02'] = 121
b003.ADO_DE_DOS['S02'] = b003.T / 'mannequins' / 'ado-de-dos-ref-propre-720.jpg'
K_PRODUIT = (" The LED drawing board, its white frame, its LED strip, the paper under it and the glowing blue drawing on it are the "
             "real product: they stay pixel-identical to the first image, never replaced by a sheet, a book or another drawing. ")
_prompt_v3 = prompt_cle


def prompt_cle(k):
    return _prompt_v3(k) + (K_PRODUIT if b003.plan_de(k)[0] == 'S02' else '')


b003.prompt_cle = prompt_cle
b003.CONSIGNES_GROK['S02'] += (" The board, its frame, its LED strip and the drawing on it are never redrawn: they stay exactly those of the "
                               "reference frames the whole time.")


def cles(plans=None):
    ids = sorted({k for p in (plans or PLANS_V3) for k in b003.cles_plan(p)})
    manquantes = [k for k in ids if not (b003.CLES / f'orig-{k:04d}.png').exists()]
    for k, im in b003.images_source(manquantes).items(): im.save(b003.CLES / f'orig-{k:04d}.png')
    for lot in ([k for k in ids if k in ANCRE.values()], [k for k in ids if k not in ANCRE.values()]):
        with ThreadPoolExecutor(8) as ex:
            for l in ex.map(lambda k: b003.faire_cle(k, 2), lot): print(l, flush=True)


def verif():
    for p in PLANS_V3:
        ks = b003.cles_plan(p); TW, TH = 240, 427
        pl = Image.new('RGB', (TW * len(ks), TH * 2), 'white'); d = ImageDraw.Draw(pl)
        for j, k in enumerate(ks):
            pl.paste(Image.open(b003.CLES / f'orig-{k:04d}.png').resize((TW, TH)), (j * TW, 0))
            pl.paste(Image.open(b003.CLES / f'cle-{k:04d}.png').resize((TW, TH)), (j * TW, TH)); d.text((j * TW + 3, 3), str(k), fill='red')
        pl.save(W3 / f'cles-{p}.jpg', quality=88)
        print(p, 'clés', ks, 'durée', b003.duree(p), 's')


def assembler():
    neuf = {}
    for p in PLANS_V3:
        if (b003.CLIPS / f'{p}-plan.mp4').exists():
            a, ims = b003.images_plan(p)
            # Leçon B008 (16/11) : la DERNIÈRE image = celle de Grok, pas la clé Codex de fin (S01 : saut de 7,7 à l'image 120
            # avant la coupe, contre 4,3 dans la source).
            with av.open(str(b003.CLIPS / f'{p}-plan.mp4')) as c:
                for f in c.decode(video=0): der = f
            ims[-1] = der.to_image().convert('RGB').resize((b003.W, b003.H), Image.LANCZOS)
            neuf.update({a + i: im for i, im in enumerate(ims)})
    tmp = W3 / 'video.mp4'
    with av.open(str(BASE)) as c, av.open(str(tmp), 'w') as out:
        st = out.add_stream('libx264', rate=b003.FPS); st.width, st.height, st.pix_fmt = b003.W, b003.H, 'yuv420p'; st.options = {'crf': '18'}
        for i, f in enumerate(c.decode(video=0)):
            im = neuf.get(i) or f.to_image().convert('RGB').resize((b003.W, b003.H), Image.LANCZOS)
            for q in st.encode(av.VideoFrame.from_image(im.convert('RGB'))): out.mux(q)
        for q in st.encode(): out.mux(q)
    tmp.replace(SORTIE)
    print('vidéo :', SORTIE, '| plans refaits :', [p for p in PLANS_V3 if (b003.CLIPS / f'{p}-plan.mp4').exists()])


def comparaison():
    cible = b003.ICI / 'B003-comparaison-finale-v3.mp4'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(b003.SOURCE), '-i', str(SORTIE), '-filter_complex',
                    '[0:v]scale=720:1280,setsar=1,fps=30[a];[1:v]scale=720:1280,setsar=1[b];[a][b]hstack=inputs=2[v]',
                    '-map', '[v]', '-map', '0:a?', '-c:v', 'libx264', '-crf', '20', '-pix_fmt', 'yuv420p', '-c:a', 'aac',
                    '-shortest', str(cible)], check=True)
    print('comparaison :', cible)


if __name__ == '__main__':
    for d in (b003.CLES, b003.CLIPS, b003.VERIF, b003.BRUTS): d.mkdir(parents=True, exist_ok=True)
    cmd, reste = (sys.argv[1] if len(sys.argv) > 1 else ''), sys.argv[2:]
    if cmd == 'cles': cles(reste or None)
    elif cmd == 'verif': verif()
    elif cmd == 'grok':
        with ThreadPoolExecutor(3) as ex:
            for l in ex.map(b003.tirer, reste or PLANS_V3): print(l, flush=True)
        print('dépense :', b003.depense_cumulee(), '/', b003.PLAFOND)
    elif cmd == 'dry':
        for p in PLANS_V3: print(b003.tirer(p, True))
    elif cmd == 'prompt':
        k = int(reste[0]); print(b003.prompt_cle(k)); print([str(x) for x in b003.refs_cle(k)])
    elif cmd == 'assembler': assembler()
    elif cmd == 'comparaison': comparaison()
    else: print(__doc__)
