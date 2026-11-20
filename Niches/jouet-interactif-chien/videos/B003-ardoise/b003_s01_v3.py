"""Créa 3 — S01 v3 (images 0-120, la femme qui parle face caméra dans la pièce violette).

20/11 ~01h, Raji : « la seule scène à refaire c'est celle du début : refais la mannequin de la première scène de la créa 3, de 0 à
4 s ». Sa capture « POUR MON FILS » = le modèle « qui ne fait pas du tout réel » ; le bon = la femme de la créa 4 (« COULEURS »).
Constat (planche `scratchpad/s01-cles-vs-grok.jpg`) : les 2 clés v2 (0, 120) tiennent à peu près, mais entre les deux Grok
invente un visage éclairé blanc et lissé (pièce violette autour), grand sourire de dessin animé, tête plus basse que la source.
v3 :
  - identité = la femme de la CRÉA 4 (`B004-ardoise/_travail/femme/ancre-tete.png`, validée par Raji) + mannequin A ;
  - lumière : la teinte lilas/violette et la pénombre de la pièce SUR sa peau, visage jamais plus clair que celui de la dame ;
  - 3 clés : 0, 60 (pause du « … » entre « pour mon fils » et « mais en fait », bouche fermée), 120 ; pas plus : un plan qui
    parle ne prend pas de repère à chaque seconde (la bouche norvégienne de la source empêcherait Grok de caler le français) ;
  - Codex (gratuit ; choix de Raji : « Codex à 10h52 »), planche montrée à Raji AVANT tout Grok.
  python b003_s01_v3.py cles [k ...] | planche | grok | assembler
"""
import json, sys
from pathlib import Path
ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI))
_argv, sys.argv = sys.argv[1:], ['x']
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
import b003_femme_v2 as v2
import b003_femme_grok as fg      # consignes Grok de S01 (femme A, réplique française, son natif)
import b003, codex_cles, b002

V3 = b003.T / 'ziad-femme' / 'v3'
CLES, BRUTS, CLIPS = V3 / 'cles', V3 / 'codex', V3 / 'clips'
ORIG = v2.ORIG
TETE_CREA4 = ICI.parent / 'B004-ardoise' / '_travail' / 'femme' / 'ancre-tete.png'
CLES_S01 = [0, 60, 120]
ANCRE = 120
ANCRE_TETE = V3 / 'ancre-tete-S01.png'

POSE = (" Her head is exactly as big and exactly at the same place in the frame as the original woman's head in the first image "
        "(same crop at the top right edge), turned exactly the same way. ")
LUMIERE = (
    "LIGHT, the most important point: this room is lit by a cool lilac-purple light (lilac walls, a dim room, a warm LED strip low "
    "on the desk). Exactly like the original woman's skin in THIS frame, her face, neck, ear and hands take the same lilac-pink "
    "colour cast, the same dimness and the same soft, low-contrast light, with the same shadows; her skin is NEVER warm beige, never "
    "neutral white, never brighter or more evenly lit than the original woman's face here. Same phone-video look as the rest of the "
    "frame: the same slight softness, noise and compression. She is a normal mum filmed at home by a friend, not a model: real skin "
    "with pores and freckles, never waxy, plastic, airbrushed or doll-like. ")
REFS = (" The other attached images, in order after the first one, are: a close crop of OUR WOMAN filmed in another video (this is "
        "exactly how she must look: her face, her skin, her freckles); OUR WOMAN in a third video. Use them ONLY for her identity "
        "(face shape, features, skin texture, freckles, eyes, hair colour and messy ponytail, pearl earrings); never copy their pose, "
        "head angle, expression, light, colours, clothes, framing or background: the first image decides all of that. ")
REF_ANCRE = (" The LAST attached image is a close crop of OUR WOMAN's head from another frame of this same shot, already edited: her "
             "face, hair and ponytail must look EXACTLY the same here, only seen from this frame's angle, pose, expression and light. ")


def prompt(k):
    return (codex_cles.ENTETE + b003.K_DEBUT + v2.IDENTITE + v2.BOUCHE + POSE + LUMIERE + REFS
            + (REF_ANCRE if k != ANCRE else '') + b003.K_FIN)


def refs(k):
    return [ORIG / f'orig-{k:04d}.png', TETE_CREA4, v2.MANNEQUIN_A] + ([ANCRE_TETE] if k != ANCRE else [])


def faire(k):
    brut = BRUTS / f'codex-{k:04d}.png'
    r = b003.codex(brut, prompt(k), refs(k))
    if not brut.exists(): return f'{k} : {r}'
    cible = CLES / f'cle-{k:04d}.png'; codex_cles.archiver(cible)
    Image.open(brut).convert('RGB').resize((720, 1280), Image.LANCZOS).save(cible)
    if k == ANCRE and not v2.tete(cible, ANCRE_TETE): Image.open(cible).save(ANCRE_TETE)
    return f'{k} : {r}'


def cles(choix):
    for d in (CLES, BRUTS, CLIPS): d.mkdir(parents=True, exist_ok=True)
    ids = choix or CLES_S01
    manq = [k for k in ids if not (ORIG / f'orig-{k:04d}.png').exists()]
    if manq:
        for k, im in b003.images_source(manq).items(): im.save(ORIG / f'orig-{k:04d}.png')
    if ANCRE in ids or not ANCRE_TETE.exists(): print(faire(ANCRE), flush=True)
    for k in ids:
        if k != ANCRE: print(faire(k), flush=True)


def planche():
    """Lignes : source | actuel (créa 3 v2) | v3 ; colonne de droite : la femme de la créa 4 (le bon modèle)."""
    TW, TH = 300, 533; F = ImageFont.truetype('arial.ttf', 22)
    base = ICI / 'B003-version-finale-femme-ia.mp4'; cap = cv2.VideoCapture(str(base)); act = {}
    for k in CLES_S01:
        cap.set(cv2.CAP_PROP_POS_FRAMES, k); ok, b = cap.read(); act[k] = Image.fromarray(cv2.cvtColor(b, cv2.COLOR_BGR2RGB))
    pl = Image.new('RGB', (TW * (len(CLES_S01) + 1), TH * 3), 'white'); d = ImageDraw.Draw(pl)
    for j, k in enumerate(CLES_S01):
        for r, im in enumerate([Image.open(ORIG / f'orig-{k:04d}.png'), act[k], Image.open(CLES / f'cle-{k:04d}.png') if (CLES / f'cle-{k:04d}.png').exists() else None]):
            if im is not None: pl.paste(im.convert('RGB').resize((TW, TH)), (j * TW, r * TH))
        d.text((j * TW + 6, 6), f'source {k / 30:.0f} s', fill='yellow', font=F)
        d.text((j * TW + 6, TH + 6), 'actuel', fill='red', font=F); d.text((j * TW + 6, 2 * TH + 6), 'NOUVEAU', fill='lime', font=F)
    c4 = Image.open(TETE_CREA4).convert('RGB'); c4.thumbnail((TW, TH)); pl.paste(c4, (len(CLES_S01) * TW, TH))
    d.text((len(CLES_S01) * TW + 6, TH - 30), 'créa 4 (modèle)', fill='black', font=F)
    pl.save(V3 / 'planche-s01-v3.jpg', quality=90); print(V3 / 'planche-s01-v3.jpg')


# Grok : registre et plafond propres à cette correction (devis ~20 cr par tirage, 2 au plus)
b003.REGISTRE, b003.PLAFOND, b003.PROJET = V3 / 'depenses.jsonl', 45.0, 'TDN-B003-S01-v3'
b003.depense_cumulee = lambda: sum(float(d.get('reel') or d.get('estime') or 0) for d in
                                   (json.loads(l) for l in (b003.REGISTRE.read_text(encoding='utf-8').splitlines() if b003.REGISTRE.exists() else []))
                                   if 'estime' in d)
GROK_LUMIERE = (" The light stays exactly that of the reference frames all along: dim lilac-purple room light on her face, her skin "
                "keeps the same lilac cast and the same brightness as in the frames, never a brighter, whiter or smoother face. She "
                "speaks calmly and naturally with small, real facial movements, never an exaggerated grin; her head keeps the same "
                "size and place in the frame.")


def grok():
    ks, D, p = b003.requete('S01')
    p = p + GROK_LUMIERE
    sortie = CLIPS / 'S01-plan.mp4'; codex_cles.archiver(sortie)
    u = {k: b002.televerser(CLES / f'cle-{k:04d}.png') for k in CLES_S01}
    entree = {'prompt': p[:4096], 'image_urls': [u[0]], 'first_frame_url': u[0], 'last_frame_url': u[120],
              'aspect_ratio': '9:16', 'resolution': '720p', 'duration': D, 'enable_audio': True,
              'keyframes': [{'url': u[60], 'timestamp_s': 2}]}
    t, err = b003.lancer('grok-imagine-video-1-5-preview', entree, D * b003.PRIX_GROK_S, 'S01-plan-v3')
    print('S01 v3 :', err or b003.attendre(t, sortie))


def assembler():
    """Remplace les images 0-120 de la créa 3 (base v2 et version -ia), anciennes gardées en -avant-s01v3."""
    import av
    b003.CLES, b003.CLIPS = CLES, CLIPS
    _cp = b003.cles_plan; b003.cles_plan = lambda pid: CLES_S01 if pid == 'S01' else _cp(pid)
    a, ims = b003.images_plan('S01')
    for f in (ICI / 'B003-version-finale-femme-v2.mp4', ICI / 'B003-version-finale-femme-ia.mp4'):
        sauve = f.with_name(f.stem + '-avant-s01v3.mp4')
        if not sauve.exists(): sauve.write_bytes(f.read_bytes())
        with av.open(str(sauve)) as c, av.open(str(f), 'w') as out:
            st = out.add_stream('libx264', rate=b003.FPS); st.width, st.height, st.pix_fmt = b003.W, b003.H, 'yuv420p'; st.options = {'crf': '16'}
            for i, fr in enumerate(c.decode(video=0)):
                im = ims[i - a] if a <= i < a + len(ims) else fr.to_image().convert('RGB')
                for q in st.encode(av.VideoFrame.from_image(im.convert('RGB').resize((b003.W, b003.H)))): out.mux(q)
            for q in st.encode(): out.mux(q)
        print('remplacé :', f.name, '(ancienne :', sauve.name + ')')


if __name__ == '__main__':
    cmd, reste = (_argv[0] if _argv else ''), _argv[1:]
    if cmd == 'cles': cles([int(x) for x in reste])
    elif cmd == 'planche': planche()
    elif cmd == 'prompt': print(prompt(int(reste[0]))); print(refs(int(reste[0])))
    elif cmd == 'grok': grok()
    elif cmd == 'assembler': assembler()
    else: print(__doc__)
