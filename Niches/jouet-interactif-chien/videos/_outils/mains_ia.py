"""Plans « mains seules » refaits par l'IA avec les MAINS DE LA DAME (19/11, Raji) : « tu vas utiliser la méthode des agents
avec Grok, comme d'habitude » — le collage sans IA de mains_femme.py laissait un flou à la place des sous-titres.
Test validé par Raji le 19/11 (créa 6 P02 : « c'est bon, tu peux faire ça partout »).
Méthode des agents (créa 6 validée) :
- clés Codex sur les VRAIES images du concurrent, aux secondes entières du tirage : la main de la dame reste telle quelle, seuls
  les sous-titres partent (créa 3 S10-S11 : image de départ = notre composition de la nuit, où le dessin de la dame est habillé) ;
- UN tirage Grok 1.5 par plan, clé de début + clé de fin + repères aux secondes ENTIÈRES (les seuls que Grok respecte) ;
  plan > 150 images -> morceaux de 150 au plus (4 repères max chez kie) ; plan <= 11 images -> fondu entre ses 2 clés (gratuit) ;
- montage : la version femme validée, où seules les images de ces plans changent -> B00N-version-finale-femme-ia.mp4.
Les plans sont ceux des compositions de la nuit (mêmes bornes). Tout vit dans B00N-ardoise/_travail/femme/mains-ia/
(clés, clips, registre de dépense propre) ; les fichiers de la créa ne sont pas modifiés.
  python mains_ia.py B006 plans                         plans, clés, durées, devis
  python mains_ia.py B006 cles [P03 ...] [--paralleles 3]
  python mains_ia.py B006 grok [P03 ...] [--dry-run]    (PAYANT, 4,5 cr/s en 720p)
  python mains_ia.py B006 verif [P03 ...]               planches des rendus (images du plan)
  python mains_ia.py B006 assembler
"""
import math, sys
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
import b002, codex_cles, interp

F = m.T / 'femme' / 'mains-ia'
CLES, CLIPS, VERIF, BRUTS = F / 'cles', F / 'clips', F / 'verif', F / 'codex'
m.CLES, m.CLIPS, m.VERIF, m.BRUTS = CLES, CLIPS, VERIF, BRUTS
m.REGISTRE, m.PROJET = F / 'depenses.jsonl', f'TDN-{CREA}-mains-femme-ia'
# 19/11, Raji : « si c'est bon, tu feras tout » (devis annoncé ~500 cr pour les 5 créas, solde 516) ; puis « si besoin, tu peux
# utiliser plus de crédits, j'en ai encore » -> plafond par créa = devis + ~60 % pour refaire les plans ratés
m.PLAFOND = {'B003': 640.0, 'B004': 200.0, 'B005': 100.0, 'B006': 600.0, 'B008': 290.0}[CREA]   # 19/11 ~11h : passage à Wan (« fais un truc, corrige-moi ça ») ; ~19h B003 540 : « tu vas utiliser Wan, fais la créa 3 » (devis ~340 cr) ; 640 : S10 à refaire (dessin devenu photo) ; ~20h B006 600 / B008 290 : « refais tout pareil, enlève juste le flou dans les scènes où il faut » (21 scènes de la nuit, 747 cr)
BASE = D / (f'{CREA}-version-finale-femme-v2.mp4' if CREA == 'B003' else f'{CREA}-version-finale-femme.mp4')
SORTIE = D / f'{CREA}-version-finale-femme-ia.mp4'
COMPOS = (m.T / 'ziad-femme' / 'mains') if CREA == 'B003' else (m.T / 'femme' / 'mains')
EXCLUS = {'S15'}                                   # main qui tend la tablette à l'ado : l'ado est à l'image (pas « que des mains »)
DEPART_COMPO = {'B003': {'S10', 'S11'}}            # dessin de la dame habillé (le concurrent montre un nu)
DUREE_FORCEE = {'B006': {'P18': 5}, 'B008': {'P11': 2}}   # spirales dessinées en direct (créa 6 validée : P18 en 5 s)
MAX_IMAGES, FONDU_MAX, FPS = 150, 11, 30
# 19/11 : 267 (P05) — Codex a déplacé l'ardoise elle-même (recalage impossible) : pas donnée à Grok (repère sauté)
CLES_ECARTEES = {'B005': {267}}
# 19/11, 1er passage : descriptions des modules trompeuses -> Grok inventait le geste (P07 : main posée à plat sur l'ardoise alors
# qu'elle sort du cadre ; P08 : main qui garde les feutres longtemps alors qu'elle les lâche tout de suite). Mouvement relu sur la source.
DESC_FORCEE = {'B004': {
    'P07': ("A woman's hand at the bottom right edge of the frame slides out of the frame to the right and disappears; it never "
            "moves onto the board. The lit board with the SpongeBob colouring sheet, the candle, the plant and the desk stay still."),
    'P08': ("Seen from above: a woman's hand holding a handful of coloured markers above a lit board with a SpongeBob colouring "
            "sheet opens at once and lets them fall in the first quarter of a second, then moves up and out of the frame at the top "
            "right; the markers drop, scatter and roll on the board until they rest exactly as in the last keyframe."),
}}
# 19/11 : images parasites au début du rendu Grok (B005 P01 : 3 images d'une autre scène) -> refaites par flux optique entre
# les voisines saines (indices dans le plan, bornes incluses). Gratuit.
REPARER = {}   # 19/11 : B005 P01 réparé ainsi -> main fantôme (le geste bouge trop entre les voisines) ; retiré, P01 retiré à Grok
# 19/11 : B004 P07, Grok refait entrer une main (2 tirages) alors que dans la source elle est sortie à l'image 158 -> le rendu
# s'arrête quand la main sort, puis l'ardoise vide de la clé de fin (166) jusqu'à la coupe. (indice début, indice fin, clé)
FIGER = {'B004': {'P07': [(4, 12, 166)]}}


def plans():
    """[(id, a, n, plan_mere, D)] ; D = 0 : fondu sans Grok."""
    out = []
    for f in sorted(COMPOS.glob('compo-*.npz')):
        pid = f.stem[6:]
        if pid in EXCLUS: continue
        d = np.load(f); a, n = int(d['a0']), len(d['images'])
        k = math.ceil(n / MAX_IMAGES); bornes = [a + round(j * n / k) for j in range(k + 1)]
        for j in range(k):
            a_, b_ = bornes[j] if j == 0 else bornes[j] - 1, bornes[j + 1] - 1   # morceaux qui se partagent leur clé de raccord
            n_ = b_ - a_ + 1
            if n_ <= FONDU_MAX: dd = 0
            else: dd = DUREE_FORCEE.get(CREA, {}).get(pid) or max(1, math.ceil((n_ - 1) / FPS - 0.15))
            out.append((pid if j == 0 else f'{pid}-{j + 1}', a_, n_, pid, dd))
    return sorted(out, key=lambda p: p[1])


def cles_de(p):
    _, a, n, _, dd = p
    return [a, a + n - 1] if dd == 0 else [a + round(t * (n - 1) / dd) for t in range(dd + 1)]


K_MAIN = ("2) every hand and forearm stays EXACTLY as it is in this frame: the same woman's hands with the same skin, the same "
          "nails and nail polish, the same rings, sleeves and jewellery, the same fingers, grip and position, and whatever they hold; "
          "never change a hand into another hand, never add or remove a finger or a hand; also remove any blurry smudge, ghost or "
          "leftover trace of removed subtitle letters, rebuilding what is behind it; ")
K_HABILLEE = ("3) the black-and-white picture of the woman under the board and every glowing line or colour over it stay EXACTLY "
              "as they are in this frame: she is fully dressed in a long dress, never undressed; ")


def prompt_cle(k, mere):
    return (codex_cles.ENTETE + m.K_DEBUT + K_MAIN + (K_HABILLEE if mere in DEPART_COMPO.get(CREA, ()) else '') + m.K_FIN)


def images_depart(ks_par_mere):
    """{k: image de départ} : vraie image du concurrent, ou image de notre composition de la nuit (DEPART_COMPO)."""
    out, src = {}, set()
    for mere, ks in ks_par_mere.items():
        if mere in DEPART_COMPO.get(CREA, ()):
            d = np.load(COMPOS / f'compo-{mere}.npz'); a0 = int(d['a0'])
            for k in ks: out[k] = Image.fromarray(d['images'][k - a0])
        else: src |= set(ks)
    if src: out.update(m.images_source(sorted(src)))
    return out


def caler_brut(brut, orig):
    """19/11 : Codex rend parfois en 4:5 (1122 x 1402) au lieu de 9:16 ; le simple redimensionnement étirait l'image (5 clés
    décalées de 8 à 14 %). On cale l'image brute sur la vraie image (SIFT + affine RANSAC) ; les bandes qu'elle ne couvre pas
    (haut / bas) sont reprises de la vraie image, bords adoucis."""
    import cv2
    O = np.asarray(Image.open(orig).convert('RGB')); B = np.asarray(Image.open(brut).convert('RGB'))
    if abs(B.shape[1] / B.shape[0] - 9 / 16) < 0.01: return Image.fromarray(B).resize((720, 1280), Image.LANCZOS), 'format 9:16'
    sift = cv2.SIFT_create(nfeatures=5000)
    ko, do = sift.detectAndCompute(cv2.cvtColor(O, cv2.COLOR_RGB2GRAY), None); kb, db = sift.detectAndCompute(cv2.cvtColor(B, cv2.COLOR_RGB2GRAY), None)
    good = [a for a, b in cv2.BFMatcher().knnMatch(db, do, k=2) if a.distance < 0.7 * b.distance]
    A, inl = cv2.estimateAffine2D(np.float32([kb[g.queryIdx].pt for g in good]), np.float32([ko[g.trainIdx].pt for g in good]),
                                  method=cv2.RANSAC, ransacReprojThreshold=3)
    W = cv2.warpAffine(B, A, (720, 1280), flags=cv2.INTER_CUBIC, borderValue=0)
    M = cv2.warpAffine(np.full(B.shape[:2], 255, np.uint8), A, (720, 1280), flags=cv2.INTER_NEAREST, borderValue=0)
    M = cv2.GaussianBlur(cv2.erode(M, np.ones((9, 9), np.uint8)), (21, 21), 0)[..., None] / 255.0
    return Image.fromarray((W * M + O * (1 - M)).astype(np.uint8)), f'format {B.shape[1]}x{B.shape[0]} recalé ({int(inl.sum())} points)'


def faire_cle(k, mere):
    cible = CLES / f'cle-{k:04d}.png'
    if cible.exists(): return f'{k} : déjà faite'
    brut = BRUTS / f'codex-{k:04d}.png'
    for essai in (1, 2):
        r = m.codex(brut, prompt_cle(k, mere), [CLES / f'orig-{k:04d}.png'])
        if brut.exists():
            im, note = caler_brut(brut, CLES / f'orig-{k:04d}.png'); im.save(cible); return f'{k} ({mere}) : {r} | {note}'
        if 'limite' in r: break
    return f'{k} ({mere}) : AUCUNE clé — {r}'


def planche_cles(p):
    ks = cles_dense(p) if dense(p) else cles_de(p); TW, TH = 180, 320
    pl = Image.new('RGB', (TW * len(ks), TH * 2), 'white'); d = ImageDraw.Draw(pl)
    for j, k in enumerate(ks):
        pl.paste(Image.open(CLES / f'orig-{k:04d}.png').resize((TW, TH)), (j * TW, 0))
        if (CLES / f'cle-{k:04d}.png').exists(): pl.paste(Image.open(CLES / f'cle-{k:04d}.png').resize((TW, TH)), (j * TW, TH))
        d.text((j * TW + 3, 3), str(k), fill='red')
    pl.save(VERIF / f'cles-{p[0]}.jpg', quality=85)


def cles(choix, par):
    ps = [p for p in plans() if not choix or p[0] in choix or p[3] in choix]
    besoin = {}
    for p in ps:
        for k in (cles_dense(p) if dense(p) else cles_de(p)): besoin.setdefault(k, p[3])
    manq = [k for k in besoin if not (CLES / f'orig-{k:04d}.png').exists()]
    par_mere = {}
    for k in manq: par_mere.setdefault(besoin[k], []).append(k)
    for k, im in images_depart(par_mere).items(): im.convert('RGB').resize((720, 1280), Image.LANCZOS).save(CLES / f'orig-{k:04d}.png')
    with ThreadPoolExecutor(par) as ex:
        for l in ex.map(lambda k: faire_cle(k, besoin[k]), sorted(besoin)): print(l, flush=True)
    for p in ps: planche_cles(p)
    print('planches :', VERIF)


def feminin(t):
    for a, b in (("A man's hands", "A woman's hands"), ("a man's hands", "a woman's hands"), ("A man's hand", "A woman's hand"),
                 ("a man's hand", "a woman's hand"), ("the man's hand", "the woman's hand"), ("The man's hand", "The woman's hand"),
                 (" in a royal-blue sleeve", ""), (", royal-blue sleeve", ""), (" royal-blue", ""), ("His ", "Her "), (" his ", " her "),
                 ("the man ", "the woman "), (" he ", " she ")):
        t = t.replace(a, b)
    return t


PERSONNE_F = (" The same woman's hand in every frame, exactly the hand of the reference frames: same skin, same nails and nail "
              "polish, same rings and sleeve; five fingers; no morphing.")
MAINS_TXT = (" Only hands and forearms are visible in this shot, exactly as in the reference frames: no head, no face, no hair and no "
             "other body part ever enters the frame.")
GARDE = (" The glowing drawings and the printed picture stay exactly those of the keyframes: same characters, same lines, same "
         "colours; only the hand moves and the drawing or colouring progresses as in the keyframes.")


def desc_genre(mere):
    desc6 = getattr(m, 'DESC_V6', {})
    try: _, _, _, _, genre, desc = m.plan(mere)
    except StopIteration: genre, desc = 'dessin', "Close-up: a woman's hand draws with a marker on a glowing transparent LED board."
    if mere in desc6: desc = desc6[mere]
    if mere[:3] in desc6 and mere not in desc6: desc = desc6[mere[:3]]
    desc = DESC_FORCEE.get(CREA, {}).get(mere, desc)
    return genre, feminin(desc)


def requete(p):
    genre, desc = desc_genre(p[3])
    prompt = (desc + m.INTRO + m.GENRE.get(genre, '') + PERSONNE_F + MAINS_TXT + (GARDE if genre == 'dessin' else '') + m.FIN)
    return prompt[:4096]


def tirer(p, dry=False):
    pid, a, n, mere, dd = p
    if dd == 0: return f'{pid} : fondu entre {cles_de(p)}, sans Grok'
    ks = cles_de(p); cout = dd * m.PRIX_GROK_S; sortie = CLIPS / f'{pid}-plan.mp4'
    if dry: return f'{pid} ({a}-{a + n - 1}, {n} im) : {dd} s, {cout:g} cr, clés {ks}\n    {requete(p)[:400]}…'
    if sortie.exists(): return f'{pid} : déjà tiré'
    absentes = [k for k in ks if not (CLES / f'cle-{k:04d}.png').exists()]
    if absentes: return f'{pid} : clés absentes {absentes}, rien envoyé'
    u = [b002.televerser(CLES / f'cle-{k:04d}.png') for k in ks]
    entree = {'prompt': requete(p), 'image_urls': [u[0]], 'first_frame_url': u[0], 'last_frame_url': u[-1], 'aspect_ratio': '9:16',
              'resolution': '720p', 'duration': dd, 'enable_audio': False}
    if dd > 1:
        entree['keyframes'] = [{'url': u[t], 'timestamp_s': t} for t in range(1, dd) if ks[t] not in CLES_ECARTEES.get(CREA, ())]
    t, err = m.lancer('grok-imagine-video-1-5-preview', entree, cout, f'{pid}-mains-femme')
    if err: return f'{pid} : {err}'
    return f'{pid} : ' + m.attendre(t, sortie)


def images_plan(p):
    pid, a, n, _, dd = p; ks = cles_de(p)
    cle = lambda k: np.asarray(Image.open(CLES / f'cle-{k:04d}.png').convert('RGB'), dtype=np.float32)
    if dd == 0:
        A, B = cle(ks[0]), cle(ks[1])
        return [Image.fromarray(np.clip(interp.intermediaire(A, B, i / (n - 1)), 0, 255).astype(np.uint8)) for i in range(n)]
    with av.open(str(CLIPS / f'{pid}-plan.mp4')) as c:
        ims = [np.asarray(f.to_image().convert('RGB').resize((720, 1280), Image.LANCZOS), dtype=np.float32) for f in c.decode(video=0)]
    out = []
    for i in range(n):
        x = i * (len(ims) - 1) / (n - 1); j = int(x); f = x - j
        im = ims[j] if f == 0 or j + 1 >= len(ims) else interp.intermediaire(ims[j], ims[j + 1], f)
        out.append(Image.fromarray(np.clip(im, 0, 255).astype(np.uint8)))
    # 19/11 : la clé Codex collée en 1re image faisait un saut (clé -> image 1 : 3,6 contre 1,7 avec l'image de Grok, créa 8 P01) :
    # toutes les images, première et dernière comprises, sont celles de Grok.
    for i0, i1 in REPARER.get(CREA, {}).get(pid, []):
        A, B = np.asarray(out[i0 - 1], dtype=np.float32), np.asarray(out[i1 + 1], dtype=np.float32)
        for i in range(i0, i1 + 1):
            out[i] = Image.fromarray(np.clip(interp.intermediaire(A, B, (i - i0 + 1) / (i1 - i0 + 2)), 0, 255).astype(np.uint8))
    for i0, i1, k in FIGER.get(CREA, {}).get(pid, []):
        fixe = Image.open(CLES / f'cle-{k:04d}.png').convert('RGB')
        for i in range(i0, i1 + 1): out[i] = fixe
    return out


# 19/11 ~10h30, Raji : « il y a des endroits où ça bug, des tremblements… je lui demandais de carrément recopier en changeant
# juste la main ». Mesuré : la vidéo brute de Grok tremble déjà (saccade 0,92 contre 0,20 dans la source, créa 8 P03b ; 3,09
# contre 1,75, créa 6 P02) : Grok refabrique TOUTE l'image, décor compris. Or la main est déjà celle de la dame dans la source.
# -> HYBRIDE (méthode des agents, B008 composer.py) : la VRAIE image du concurrent partout ; seules les lettres des sous-titres
# sont remplies avec notre rendu IA recalé (homographie hors bande), là où il colle à la source autour ; sinon petit bouchage.
_MF = {}


def mf():
    if not _MF:
        import runpy
        av_, sys.argv = sys.argv, ['mains_femme.py', CREA]
        try: _MF.update(runpy.run_path(str(Path(__file__).with_name('mains_femme.py')), run_name='lib'))
        finally: sys.argv = av_
    return _MF


def hybride(p):
    """Images du plan : source partout, lettres des sous-titres remplies par le rendu IA recalé. Cache : F/hybride/<plan>.npz."""
    cache = F / 'hybride' / f'{p[0]}.npz'
    if cache.exists() and cache.stat().st_mtime > max((CLIPS / f'{p[0]}-plan.mp4').stat().st_mtime if (CLIPS / f'{p[0]}-plan.mp4').exists() else 0, Path(__file__).stat().st_mtime):
        return [Image.fromarray(x) for x in np.load(cache)['images']]
    g = mf(); ia = images_plan(p); src = m.images_source(range(p[1], p[1] + p[2])); out = []; stats = [0, 0]
    for i, G in enumerate(ia):
        S = np.asarray(src[p[1] + i].convert('RGB').resize((720, 1280))); st = g['masque_sous_titres'](S)
        if st.sum() == 0: out.append(S); continue
        G2 = g['recaler'](S, np.asarray(G.convert('RGB'))); out.append(g['boucher_bande'](S, G2, st))
    cache.parent.mkdir(exist_ok=True); np.savez_compressed(cache, images=np.stack(out))
    return [Image.fromarray(x) for x in out]


HYBRIDE = False   # 19/11 : essai raté (traces noires des cernes, feutres fantômes quand la main passe sous les lettres)

# 19/11 ~11h : méthode des agents qui marchait avec la main de l'homme sur les créas 3, 4, 5 = Wan 2.7 Video Edit (b00N_edit.py) :
# retouche de la VRAIE vidéo, mouvement gardé (saccade mesurée = source : créa 4 P12 0,95 / 0,90 ; P21 0,61 / 0,51), alors que
# Grok refabrique tout et tremble. Ici la consigne ne change QUE les sous-titres (la main de la dame reste). Pas de Codex.
WAN = F / 'wan'
PRIX_WAN_S = 16.0   # mesuré B008 (32 cr pour 2,0 s) ; B003 13,4
W_DEBUT = ("Edit this video. Keep the camera motion, the framing, the timing, every movement and gesture and every glowing drawing "
           "exactly as they are: whatever is drawn is traced by the marker tip exactly as in the original, stroke by stroke. Change "
           "only this: remove completely the big subtitle words with a thick black outline in the middle of the frame (white, "
           "yellow or blue letters) and show what is behind them. ")
W_MAIN = ("Every hand stays exactly as it is in the original: the same woman's hands, the same skin, nails and nail polish, rings, "
          "sleeves and jewellery, making exactly the same movements and holding the same things; exactly as many hands as in the "
          "original, in the same places. ")
W_FIN = "Nothing else changes: same room, same board, same drawing, same light, same colours."
W_NEGATIF = ("subtitles, captions, text overlay, letters, words, extra fingers, extra hand, deformed hands, blurry, flicker, "
             "photograph of a woman, realistic face, different drawing, colour change")


# 19/11 ~19h, Raji : « j'en ai marre de me casser la tête, tu vas utiliser Wan comme pour la créa 4, fais la créa 3, juste les
# scènes avec les mains ». Les plans de la créa 3 cachent des COUPES (S04-2 : 346 ; S05 : 445, 462 ; S10 : 657, 707) que Grok
# transformait en morphing. Wan : UN tirage par prise (de coupe à coupe), donc chaque coupe tombe pile sur l'image du concurrent.
# S10-S11 : l'entrée est notre composition de la nuit (dessin habillé, robe bleue ; la vraie vidéo montre un nu, et Wan garde
# ce qu'il voit) ; Wan y efface la trace floue des sous-titres.
_COUPES = {}


def coupes(p):
    """Images de la vraie vidéo où une nouvelle prise commence, à l'intérieur du plan."""
    if p[0] not in _COUPES:
        a, n = p[1], p[2]; src = m.images_source(range(a, a + n))
        g = [np.asarray(src[i].convert('L').resize((90, 160)), dtype=np.float32) for i in range(a, a + n)]
        d = [float(np.abs(g[i] - g[i - 1]).mean()) for i in range(1, n)]
        med = float(np.median(d)) if d else 0.0
        _COUPES[p[0]] = [a + 1 + i for i, x in enumerate(d) if x > 12 and x > 5 * max(med, 0.5)]
    return _COUPES[p[0]]


def wan_fichiers(p):
    """[(début, nb d'images, fichier Wan)] : un par prise. Ancien rendu d'un seul tenant (edit-<plan>.mp4) gardé tel quel."""
    seul = WAN / f'edit-{p[0]}.mp4'
    if seul.exists(): return [(p[1], p[2], seul)]
    b = [p[1]] + coupes(p) + [p[1] + p[2]]
    if len(b) == 2: return [(p[1], p[2], seul)]
    return [(x, y - x, WAN / f'edit-{p[0]}-c{j}.mp4') for j, (x, y) in enumerate(zip(b, b[1:]))]


W_DEBUT_COMPO = ("Edit this video. Keep the camera motion, the framing, the timing, every movement and gesture and every glowing "
                 "drawing exactly as they are, stroke by stroke. Change only this: remove completely any blurry, smeared or ghostly "
                 "patch in the middle of the frame where words used to be, and show cleanly what is behind it (the board, the glowing "
                 "lines, the hand), consistent with the frames before and after; remove any flicker. ")


def images_entree(p, a, n):
    """Images données à Wan : vraie vidéo, ou notre composition de la nuit (DEPART_COMPO) réparée (image cassée -> la précédente)."""
    if p[3] not in DEPART_COMPO.get(CREA, ()):
        src = m.images_source(range(a, a + n)); return [src[i].convert('RGB').resize((720, 1280)) for i in range(a, a + n)]
    d = np.load(COMPOS / f'compo-{p[3]}.npz'); a0 = int(d['a0']); ims = list(d['images'][a - a0:a - a0 + n])
    noir = [float((x.max(2) < 12).mean()) for x in ims]; med = float(np.median(noir))
    for i in range(n):
        if noir[i] > 0.3 and noir[i] > 2 * med + 0.1: ims[i] = ims[i - 1] if i else ims[i + 1]
    return [Image.fromarray(x).convert('RGB').resize((720, 1280)) for x in ims]


# 19/11 ~19h20 : S10 avec K_HABILLEE_W (« the black-and-white picture of a woman… ») -> Wan a fait du dessin lumineux une PHOTO
# de femme (visage) et a retiré le bleu de la robe (rendus mis de côté : wan/ecarte-S10-c*-dessin-devenu-photo.mp4). L'entrée
# (notre composition) montre déjà le dessin habillé : la consigne interdit seulement d'y toucher.
K_DESSIN_FIXE = ("Every glowing drawing and every picture on or under the board stays exactly as it is in the original video, frame "
                 "by frame: same pose, same shape, same lines, same colours (the blue stays blue, the white lines stay white); never "
                 "replace it, never turn it into a photograph, never add a face. ")


def wan_un(p, a, n, sortie):
    import base64, json, time, urllib.request
    nom = sortie.stem[5:]
    if sortie.exists(): return f'{nom} : déjà retouché'
    total = max(n, 2 * FPS); src = WAN / f'src-{nom}.mp4'; ims = images_entree(p, a, n)
    with av.open(str(src), 'w') as out:
        st = out.add_stream('libx264', rate=FPS); st.width, st.height, st.pix_fmt = 720, 1280, 'yuv420p'; st.options = {'crf': '16'}
        for i in range(total):
            for q in st.encode(av.VideoFrame.from_image(ims[min(i, n - 1)])): out.mux(q)
        for q in st.encode(): out.mux(q)
    b64 = 'data:video/mp4;base64,' + base64.b64encode(src.read_bytes()).decode()
    url = b002.api('https://kieai.redpandaai.co/api/file-base64-upload', {'base64Data': b64, 'uploadPath': 'tildane', 'fileName': src.name})['data']['downloadUrl']
    compo = p[3] in DEPART_COMPO.get(CREA, ())
    prompt = (W_DEBUT_COMPO if compo else W_DEBUT) + W_MAIN + (K_DESSIN_FIXE if compo else '') + W_FIN
    entree = {'video_url': url, 'prompt': prompt, 'negative_prompt': W_NEGATIF, 'resolution': '720p',
              'duration': 0, 'audio_setting': 'origin', 'prompt_extend': False, 'watermark': False}
    t, err = m.lancer('wan/2-7-videoedit', entree, max(32.0, round(total / FPS * PRIX_WAN_S, 1)), f'wan-{nom}')
    if err: return f'{nom} : {err}'
    for _ in range(240):
        time.sleep(30)
        d = b002.api(f'https://api.kie.ai/api/v1/jobs/recordInfo?taskId={t}')['data']
        if d.get('state') == 'success':
            urllib.request.urlretrieve(json.loads(d['resultJson'])['resultUrls'][0], sortie)
            m.noter({'tache': t, 'reel': d.get('creditsConsumed')}); return f"{nom} : OK {d.get('creditsConsumed')} cr"
        if d.get('state') == 'fail':
            m.noter({'tache': t, 'reel': d.get('creditsConsumed')}); return f"{nom} : ÉCHEC {d.get('failMsg')}"
    return f'{nom} : délai dépassé (2 h)'


def wan_lancer(p):
    return '\n'.join(wan_un(p, a, n, f) for a, n, f in wan_fichiers(p))


K_HABILLEE_W = ("The black-and-white picture of a woman under the board and every glowing line over it show her fully dressed in a "
                "long, loose, modest dress with long sleeves; no nudity at all. ")


def wan_images(p):
    """Images retouchées, prise par prise, ramenées aux images de la prise ; les images ajoutées pour atteindre 2 s sont retirées."""
    out = []
    for a, n, f in wan_fichiers(p):
        with av.open(str(f)) as c:
            ims = [x.to_image().convert('RGB').resize((720, 1280), Image.LANCZOS) for x in c.decode(video=0)]
        total = max(n, 2 * FPS); utiles = max(1, round(len(ims) * n / total))
        pr = [ims[min(utiles - 1, round(i * (utiles - 1) / max(1, n - 1)))] for i in range(n)]
        # 19/11 ~14h : les 1res images de Wan « se posent » (créa 4 P09 : saut de 9,4 entre ses images 0 et 1, contre 2,3 dans la
        # source ; déjà là dans la version homme). Une image de début qui bouge 2,5 fois plus que la source est remplacée par la
        # suivante (3 au plus, juste après la coupe : invisible).
        if n > 6:
            g = lambda im: np.asarray(im.convert('L').resize((180, 320)), dtype=np.float32)
            src = m.images_source(range(a, a + 4))
            k0 = 0
            while k0 < 3 and (lambda dw, ds: dw > 3 and dw > 2.5 * max(ds, 0.8))(
                    float(np.abs(g(pr[k0 + 1]) - g(pr[k0])).mean()), float(np.abs(g(src[a + k0 + 1]) - g(src[a + k0])).mean())):
                k0 += 1
            for i in range(k0): pr[i] = pr[k0]
        out += pr
    return out


# 19/11 ~14h, Raji : « ça bug encore ». Créa 4 P07 : Grok fait revenir la main (2 tirages) et FIGER la faisait disparaître d'un
# coup à l'image 158 (saut 9,4 contre 1,7). Or ici la main est DÉJÀ celle de la dame et l'ardoise ne bouge pas : la VRAIE vidéo
# du concurrent partout (main et caméra réelles) ; seule la zone du sous-titre est prise sur la clé Codex sans lettres (clé k,
# ramenée à la lumière de la source, recalée image par image), la main passe devant. Gratuit.
PLAQUE = {'B004': {'P07': 166}}


def plaque_images(p):
    import cv2
    a, n, k = p[1], p[2], PLAQUE[CREA][p[0]]
    src = {i: np.asarray(im.convert('RGB').resize((720, 1280), Image.LANCZOS)) for i, im in m.images_source(range(a, max(a + n, k + 1))).items()}
    P = np.asarray(Image.open(CLES / f'cle-{k:04d}.png').convert('RGB')).astype(np.float32); O = src[k]
    d = np.abs(P - O).sum(2); lettres = np.zeros(d.shape, np.uint8); lettres[640:940] = d[640:940] > 60
    v = 1 - cv2.dilate(lettres, np.ones((9, 9), np.uint8)).astype(np.float32)
    Dc = cv2.GaussianBlur((O - P) * v[..., None], (0, 0), 20) / np.maximum(cv2.GaussianBlur(v, (0, 0), 20), 1e-3)[..., None]
    P = np.clip(P + Dc, 0, 255).astype(np.uint8)
    zone = cv2.morphologyEx(cv2.dilate(lettres, np.ones((25, 25), np.uint8)), cv2.MORPH_CLOSE, np.ones((41, 41), np.uint8))
    sift = cv2.SIFT_create(4000); masque = np.full((1280, 720), 255, np.uint8); masque[680:900] = 0
    ko, do = sift.detectAndCompute(cv2.cvtColor(O, cv2.COLOR_RGB2GRAY), masque); out = []
    for i in range(a, a + n):
        S = src[i]; ks, ds = sift.detectAndCompute(cv2.cvtColor(S, cv2.COLOR_RGB2GRAY), masque)
        g = [q[0] for q in cv2.BFMatcher().knnMatch(do, ds, k=2) if len(q) == 2 and q[0].distance < 0.75 * q[1].distance]
        Hm, _ = cv2.findHomography(np.float32([ko[x.queryIdx].pt for x in g]), np.float32([ks[x.trainIdx].pt for x in g]), cv2.RANSAC, 3.0)
        Pw, Ow = (cv2.warpPerspective(x, Hm, (720, 1280), borderMode=cv2.BORDER_REPLICATE) for x in (P, O))
        Z = cv2.warpPerspective(zone, Hm, (720, 1280), flags=cv2.INTER_NEAREST)
        main = (cv2.GaussianBlur(np.abs(S.astype(np.int16) - Ow).sum(2).astype(np.float32), (9, 9), 0) > 90).astype(np.uint8)
        main = cv2.dilate(cv2.morphologyEx(main, cv2.MORPH_OPEN, np.ones((7, 7), np.uint8)), np.ones((5, 5), np.uint8))
        M = (cv2.GaussianBlur(Z.astype(np.float32), (31, 31), 0) * (1 - cv2.GaussianBlur(main.astype(np.float32), (15, 15), 0)))[..., None]
        out.append(Image.fromarray((Pw * M + S * (1 - M)).astype(np.uint8)))
    return out


def source_de(p):
    """Qui fait les images du plan : 'plaque' (vraie vidéo + zone du sous-titre nettoyée) > 'wan' (retouche de la vraie vidéo)
    > 'grok' (clés + tirage, ou fondu) > None (nuit)."""
    if p[0] in PLAQUE.get(CREA, {}) and (CLES / f'cle-{PLAQUE[CREA][p[0]]:04d}.png').exists(): return 'plaque'
    if all(f.exists() for _, _, f in wan_fichiers(p)): return 'wan'
    if dense(p) and all((CLIPS / f'{p[0]}-d{j}.mp4').exists() for j in range(len(morceaux_dense(p)))): return 'dense'
    if (p[4] == 0 and all((CLES / f'cle-{k:04d}.png').exists() for k in cles_de(p))) or (CLIPS / f'{p[0]}-plan.mp4').exists():
        return 'grok'
    return None


# 19/11 ~18h30, Raji : « tu ne respectes pas exactement ce que fait le concurrent… avant tu prenais énormément d'images ». Vrai :
# créas 7-8 (b008.py, B008 v4, 16/11) = une clé toutes les ~15 images, tirage Grok étiré (durée = images / 15) pour garder des
# repères aux SECONDES ENTIÈRES (Grok ne respecte pas les fractions, mesuré le 16/11). Ici on avait repris la créa 6 : une clé
# toutes les ~30 images -> Grok inventait 2 fois plus entre deux clés. DENSE : clés d'origine + une clé au MILIEU de chaque
# intervalle ; tirages de 4 pas au plus (4 s, 3 repères), donc 2 s de tirage par seconde de plan (9 cr par seconde de plan).
DENSE = {'B003': {'S10'}}   # test validé par Raji avant de l'étendre
PAS_MORCEAU = 4


def dense(p):
    return p[4] > 0 and p[0] in DENSE.get(CREA, ())


def cles_dense(p):
    ks = cles_de(p); out = [ks[0]]
    for x, y in zip(ks, ks[1:]): out += [round((x + y) / 2), y]
    return out


def morceaux_dense(p):
    F = cles_dense(p); pas = len(F) - 1
    return [F[s:min(s + PAS_MORCEAU, pas) + 1] for s in range(0, pas, PAS_MORCEAU)]


def tirer_dense(p, dry=False):
    pid = p[0]; ms = morceaux_dense(p); msgs = []
    for j, ks in enumerate(ms):
        D = len(ks) - 1; cout = D * m.PRIX_GROK_S; sortie = CLIPS / f'{pid}-d{j}.mp4'
        if dry: msgs.append(f'{pid}-d{j} : {D} s, {cout:g} cr, clés {ks}'); continue
        if sortie.exists(): msgs.append(f'{pid}-d{j} : déjà tiré'); continue
        absentes = [k for k in ks if not (CLES / f'cle-{k:04d}.png').exists()]
        if absentes: msgs.append(f'{pid}-d{j} : clés absentes {absentes}'); continue
        u = [b002.televerser(CLES / f'cle-{k:04d}.png') for k in ks]
        entree = {'prompt': requete(p), 'image_urls': [u[0]], 'first_frame_url': u[0], 'last_frame_url': u[-1], 'aspect_ratio': '9:16',
                  'resolution': '720p', 'duration': D, 'enable_audio': False}
        if D > 1: entree['keyframes'] = [{'url': u[t], 'timestamp_s': t} for t in range(1, D)]
        t, err = m.lancer('grok-imagine-video-1-5-preview', entree, cout, f'{pid}-d{j}-mains-femme')
        msgs.append(f'{pid}-d{j} : ' + (err or m.attendre(t, sortie)))
    return '\n'.join(msgs)


def images_dense(p):
    out = []
    for j, ks in enumerate(morceaux_dense(p)):
        with av.open(str(CLIPS / f'{p[0]}-d{j}.mp4')) as c:
            ims = [np.asarray(f.to_image().convert('RGB').resize((720, 1280), Image.LANCZOS), dtype=np.float32) for f in c.decode(video=0)]
        n = ks[-1] - ks[0] + 1
        for i in range(1 if j else 0, n):   # 1re image d'un morceau suivant = dernière du précédent (même clé)
            x = i * (len(ims) - 1) / (n - 1); a = int(x); f = x - a
            im = ims[a] if f == 0 or a + 1 >= len(ims) else interp.intermediaire(ims[a], ims[a + 1], f)
            out.append(Image.fromarray(np.clip(im, 0, 255).astype(np.uint8)))
    return out


def images_finales(p):
    s = source_de(p)
    return (plaque_images(p) if s == 'plaque' else wan_images(p) if s == 'wan' else images_dense(p) if s == 'dense'
            else images_plan(p))


def prets():
    return [p for p in plans() if source_de(p)]


def verif(choix):
    for p in prets():
        if choix and p[0] not in choix and p[3] not in choix: continue
        ims = images_finales(p); idx = list(range(0, len(ims), max(1, len(ims) // 8)))[:9]
        TW, TH = 180, 320; pl = Image.new('RGB', (TW * len(idx), TH)); d = ImageDraw.Draw(pl)
        for j, i in enumerate(idx): pl.paste(ims[i].resize((TW, TH)), (j * TW, 0)); d.text((j * TW + 3, 3), str(p[1] + i), fill='red')
        pl.save(VERIF / f'rendu-{p[0]}.jpg', quality=85)
    print('planches :', VERIF)


def assembler():
    neuf, faits = {}, []
    for p in prets():
        neuf.update({p[1] + i: im for i, im in enumerate(images_finales(p))}); faits.append(f'{p[0]}:{source_de(p)}')
    tmp = F / 'video.mp4'; petites = []
    with av.open(str(BASE)) as c, av.open(str(tmp), 'w') as out:
        st = out.add_stream('libx264', rate=FPS); st.width, st.height, st.pix_fmt = 720, 1280, 'yuv420p'; st.options = {'crf': '18'}
        for i, f in enumerate(c.decode(video=0)):
            im = neuf.get(i) or f.to_image().convert('RGB').resize((720, 1280))
            petites.append(np.asarray(im.convert('L').resize((90, 160)), dtype=np.float32))
            for q in st.encode(av.VideoFrame.from_image(im.convert('RGB'))): out.mux(q)
        for q in st.encode(): out.mux(q)
    codex_cles.archiver(SORTIE); tmp.replace(SORTIE)
    manquants = [p[0] for p in plans() if not source_de(p)]
    sauts = [(i, round(float(np.abs(petites[i] - petites[i - 1]).mean()), 1)) for i in sorted(neuf) if i > 0
             and float(np.abs(petites[i] - petites[i - 1]).mean()) > 20]
    print('vidéo :', SORTIE, '| plans IA :', faits, '| encore de la nuit :', manquants, '| sauts > 20 :', sauts)


if __name__ == '__main__':
    for d in (CLES, CLIPS, VERIF, BRUTS): d.mkdir(parents=True, exist_ok=True)
    par = 3
    if '--paralleles' in _args: j = _args.index('--paralleles'); par = int(_args[j + 1]); del _args[j:j + 2]
    dry = '--dry-run' in _args; _args = [x for x in _args if x != '--dry-run']
    cmd, reste = (_args[0] if _args else ''), _args[1:]
    if cmd == 'plans':
        tot = 0
        for p in plans():
            tot += p[4] * m.PRIX_GROK_S; print(p[0], f'{p[1]}-{p[1] + p[2] - 1}', f'{p[2]} im', f'{p[4]} s' if p[4] else 'fondu', cles_de(p))
        print(f'{CREA} : {len(plans())} plans, {len({k for p in plans() for k in cles_de(p)})} clés, Grok {tot:g} cr | plafond {m.PLAFOND:g} | engagé {m.depense_cumulee():g}')
    elif cmd == 'cles': cles(reste, par)
    elif cmd == 'grok':
        ps = [p for p in plans() if not reste or p[0] in reste or p[3] in reste]
        with ThreadPoolExecutor(3) as ex:
            for l in ex.map(lambda p: tirer_dense(p, dry) if dense(p) else tirer(p, dry), ps): print(l, flush=True)
        print('dépense mains IA', CREA, ':', m.depense_cumulee(), '/', m.PLAFOND)
    elif cmd == 'refaire':   # rendu raté : l'ancien clip est archivé (-eN), puis nouveau tirage
        ps = [p for p in plans() if p[0] in reste]
        for p in ps: codex_cles.archiver(CLIPS / f'{p[0]}-plan.mp4')
        with ThreadPoolExecutor(3) as ex:
            for l in ex.map(lambda p: tirer(p), ps): print(l, flush=True)
        print('dépense mains IA', CREA, ':', m.depense_cumulee(), '/', m.PLAFOND)
    elif cmd == 'wan':   # PAYANT ~16 cr/s (2 s minimum par plan)
        WAN.mkdir(exist_ok=True); ps = [p for p in plans() if p[0] in reste or p[3] in reste]
        travaux = [(p, a, n, f) for p in ps for a, n, f in wan_fichiers(p)]
        for p, a, n, f in travaux: print(f.stem, f'{a}-{a + n - 1}', f'{n} im', flush=True)
        with ThreadPoolExecutor(6) as ex:
            for l in ex.map(lambda x: wan_un(*x), travaux): print(l, flush=True)
        print('dépense mains IA', CREA, ':', m.depense_cumulee(), '/', m.PLAFOND)
    elif cmd == 'verif': verif(reste)
    elif cmd == 'assembler': assembler()
    else: print(__doc__)
