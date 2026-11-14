"""Créa B002 (ardoise lumineuse, Tildane) : reproduction à l'identique de la pub Lekverk 1079848934963556, sauf l'enfant.
Méthode de la v1 de B001 (imposée par Raji le 14/11) : des images clés tirées de la SOURCE (≈ 1 par seconde + début et fin
de chaque plan), retouchées par Nano Banana Edit (pastille BLACK FRIDAY et sous-titres retirés, enfant et mains changés),
puis un tirage Grok Imagine 1.5 d'1 s (720p, sans son) entre deux clés voisines, recalé sur le nombre d'images d'origine.
Une coupure de la source = un plan généré à part : mêmes coupes à l'image près, 1230 images à 30 i/s, 41,0 s, vidéo sans son.
Jamais deux modèles dans un même plan (pas de Kling, pas de Wan), jamais une clé retouchée à partir d'une image générée.
Clé Kie : variable KIE_API_KEY, sinon ~/.kie.env (hors vault). Elle n'est jamais affichée ni écrite.

  python b002.py plan                 plans, segments et clés (gratuit)
  python b002.py devis                devis détaillé, solde non lu (gratuit, aucun réseau)
  python b002.py extraire             images sources des clés -> _travail/cles/orig-XXXX.png + planches (gratuit)
  python b002.py cles ancre           PAYANT : la clé d'ancrage de l'enfant seule (4 cr)
  python b002.py cles [ids|plans]     PAYANT : retouche des clés (4 cr chacune) ; --dry-run = requêtes imprimées, rien d'envoyé
  python b002.py verif [ids|plans]    contrôle de chaque clé contre la source (gratuit) -> _travail/verif/
  python b002.py grok [segs|plans]    PAYANT : un tirage Grok d'1 s par segment (4,5 cr) ; --dry-run idem
  python b002.py assembler            tdn-B002-ardoise.mp4 + contrôles (gratuit)
Options : --refaire (archive l'essai précédent en -eN, jamais d'effacement), --motif "..." (obligatoire dès le 3e essai),
          --dry-run, --force (grok sur des clés non validées : interdit sans accord écrit d'omar).
Garde-fou : chaque appel payant est refusé si la dépense cumulée du registre _travail/depenses.jsonl (crédits réels, sinon
estimation) + son coût dépasse PLAFOND, ou si le solde kie.ai lu en direct passerait sous SOLDE_PLANCHER."""
import base64, json, os, shutil, subprocess, sys, threading, time, urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from pathlib import Path
import av
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ICI = Path(__file__).resolve().parent
T = ICI / '_travail'
SOURCE = T / 'source' / 'lekverk-1079848934963556.mp4'
CLES, CLIPS, VERIF = T / 'cles', T / 'clips', T / 'verif'
REGISTRE = T / 'depenses.jsonl'          # registre des dépenses de CETTE créa (garde-fou)
VALIDEES = T / 'cles_validees.txt'       # clés validées à l'œil par omar malgré une alerte chiffrée (une par ligne)
SORTIE = ICI / 'tdn-B002-ardoise.mp4'
EQUIPE = ICI.parents[3] / '05_CERVEAU_META_ADS' / 'Equipe_Ads'
W, H, FPS, N_IMAGES = 720, 1280, 30, 1230
PROJET = 'TDN-B002-ardoise'

PLAFOND = 500.0          # crédits, toute la créa (clés + Grok + reprises). Relevé seulement sur un « oui » écrit de Raji.
SOLDE_PLANCHER = 20.0    # on ne descend jamais sous ce solde kie.ai
PRIX_CLE = 4.0           # google/nano-banana-edit, kie.ai/pricing relevé le 14/11 (journal : 4,0 cr par image)
PRIX_GROK_S = 4.5        # grok-imagine-video-1-5-preview 720p, par seconde (journal : 4,5 cr pour 1 s)
TAUX_REPRISES = 0.20     # réserve de reprises annoncée dans le devis

# Zones retouchées (repère 720 x 1280), exclues des mesures « clé = source »
PASTILLE = (190, 60, 560, 340)    # étiquette jaune BLACK FRIDAY + rond « 40% RABATT », en haut au centre, toute la vidéo
TEXTE = (40, 820, 680, 950)       # sous-titres norvégiens jaunes à contour noir
ZONES_PLAN = {'P12': [(0, 90, 630, 900)]}   # l'enfant change de visage et de cheveux : on ne compare que le reste

# Plans d'origine (première et dernière image incluses), coupes relevées à l'image près le 14/11 (écart moyen > 30 entre
# deux images, 23 coupes, vérifiées à l'œil : 141, 343, 1126 et 1133 étaient absentes de la détection scene > 0,3).
# Genre : 'dessin' = un trait néon se trace ; 'effacement' = on essuie ; 'enfant' ; 'fixe' = rien ne se dessine.
PLANS = [
    ('P01', 0, 34, 'fixe', "Top-down handheld phone shot of a white table: an adult hand slides a printed black-and-white cartoon colouring sheet under a clear acrylic drawing board; colourful markers, a small wooden sign and a book lie at the top."),
    ('P02', 35, 69, 'fixe', "A clear acrylic LED drawing board lies on a white table, its edges glowing warm white, a black-and-white cartoon colouring sheet under it; an adult hand holds a handful of colourful markers in the open palm, then lets them drop onto the board."),
    ('P03', 70, 140, 'dessin', "Close-up of the clear LED drawing board lying flat with glowing neon cartoon drawings traced over the colouring sheet (a yellow sponge character and a pink star character); an adult hand slowly colours the star character with a marker in small strokes; markers lie at the top."),
    ('P04', 141, 171, 'dessin', "Extreme close-up of the clear board over a black line drawing of a bus; an adult hand traces the bus outline with a white marker with a blue tip."),
    ('P05', 172, 222, 'dessin', "Close-up of the clear board over a black line drawing of a bus; an adult hand traces the bottom edge of the bus with a white marker with a blue tip; wooden floor visible at the bottom."),
    ('P06', 223, 256, 'dessin', "Close-up of the bus line drawing under the clear board with a glowing blue line along its bottom edge, a round warm orange light reflection near the bottom, the marker tip at the right edge; wooden floor below."),
    ('P07', 257, 281, 'dessin', "Close-up from above of the bus line drawing under the clear board; an adult hand traces the roof of the bus with the marker, glowing neon blue line."),
    ('P08', 282, 318, 'dessin', "Close-up of a hot air balloon line drawing under the clear board; an adult hand traces the balloon outline with a yellow marker, glowing neon yellow line; a glowing blue line on the bus below."),
    ('P09', 319, 342, 'dessin', "Close-up of the hot air balloon and a small plane line drawing under the clear board; an adult hand traces a glowing yellow line down the balloon with the marker; glowing blue line on the bus below, orange light reflection."),
    ('P10', 343, 371, 'dessin', "Close-up of the balloon drawing under the clear board with glowing yellow outline; the marker tip moves down along a thin line; glowing blue bus outline below, small orange light reflection."),
    ('P11', 372, 403, 'dessin', "Close-up of the clear board: an adult hand colours a small plane drawing with a pink marker in quick hatching strokes, glowing neon pink; glowing yellow balloon outline at the top, glowing blue bus below."),
    ('P12', 404, 551, 'enfant', "Low handheld phone shot: a young boy about 4 years old with fair skin and short dark brown hair, in a light grey long-sleeve sweater with a navy collar, lies on his stomach on a grey carpet in front of a glowing clear LED drawing board lying on the floor with blue and green neon drawings; he holds a white marker, leans forward and points at the board with his index finger, looks up towards the camera, then purses his lips. A blurry adult fingertip in the foreground at the bottom left. The same boy with the same face and hair in every frame."),
    ('P13', 552, 608, 'dessin', "A clear LED drawing board on a white stand on a white table, 'How cool is this??' handwritten on it in glowing neon yellow; an adult hand draws a yellow zigzag line under the words with a marker; patterned box, coffee cup and checkered vase in the background, sunlight shadows on the table."),
    ('P14', 609, 672, 'effacement', "A clear LED drawing board on a white stand on a glass table in a colourful kitchen, with neon words 'Happy Summer!', a blue cloud and yellow sun rays; an adult hand wipes the board from left to right with a small grey cloth."),
    ('P15', 673, 754, 'dessin', "Close-up of a clear LED drawing board with a glowing orange smiley face; an adult hand holding a white marker with a pink cap draws the eyes and the smile; 'COOL' in yellow neon at the top right; coffee cup behind; markers lying in front of the glowing LED base."),
    ('P16', 755, 810, 'fixe', "A blank clear LED drawing board on a white stand on a speckled white terrazzo kitchen counter, glowing orange dots along its base, colourful markers lying in front; an adult hand at the top left holds a marker near the board, almost still."),
    ('P17', 811, 892, 'dessin', "Top-down shot of a clear LED drawing board glowing warm white at the edges, the word 'Practice' written in neon green; an adult hand writes '2x2' below it in neon green; wooden floor, white cable."),
    ('P18', 893, 951, 'dessin', "A clear LED drawing board on a white stand in front of an open cardboard box in a kitchen; an adult hand draws a glowing yellow spiral on the board; markers lying in front."),
    ('P19', 952, 1052, 'dessin', "Close-up of a clear LED drawing board on a white stand on a window sill lit pink; an adult hand draws a glowing yellow-orange outline doodle with a marker; colourful markers at the bottom right."),
    ('P20', 1053, 1095, 'dessin', "Dark room: a clear LED drawing board on a stand on a marble table, covered with glowing neon drawings and words ('Visit MY showcase!', a sun, a smiley, 'I love you', 'Welcome'); an adult hand writes 'Hello' in pink neon on the left; another forearm rests at the bottom left; markers lying in front."),
    ('P21', 1096, 1125, 'dessin', "Close-up of a clear LED drawing board on a grey table with a glowing purple flower, a yellow sun and green leaves; an adult hand colours the green leaves with a green marker; another hand rests at the bottom."),
    ('P22', 1126, 1132, 'dessin', "Close-up of a clear LED drawing board with a glowing butterfly (white and yellow wings with orange dots, blue body), a yellow sun and green leaves; an adult hand with a marker at the right."),
    ('P23', 1133, 1194, 'dessin', "Close-up of the glowing butterfly on the clear LED drawing board; an adult hand traces a purple outline around the wings with a purple marker; yellow sun at the top."),
    ('P24', 1195, 1229, 'dessin', "'LED NOTE BOARD 7 COLORS' hand-lettered in glowing green and yellow neon on a clear LED drawing board on a white stand; an adult hand draws a green wavy line under '7 COLORS' with a marker; markers lying on the white table in front."),
]
# Clés en plus au milieu des gestes de dessin les plus visibles (+1 clé et +1 segment = +8,5 cr chacune).
# VIDE tant que Raji n'a pas relevé le plafond. Candidates : P04 156, P05 185 et 210, P13 580 est déjà une clé,
# P17 851, P18 908, P20 1074, P24 1212.
CLES_EN_PLUS = {}
ANCRE = 433                          # enfant de face, bien visible : référence du nouveau visage
ANCRE_TETE = (20, 110, 520, 830)     # tête de l'enfant dans la clé d'ancrage (repère 720 x 1280) : seul ce recadrage sert de référence

FIN_GROK = (" Keep exactly the same camera framing as the first frame, natural realistic handheld phone motion, realistic adult hands "
            "with five fingers, light skin, short natural nails, no rings, no bracelets. No text overlay, no captions, no subtitles, "
            "no sticker, no logo added, no watermark.")
GROK_GENRE = {
    'dessin': (" The glowing neon line appears only exactly where the marker tip touches the board and grows continuously behind the "
               "tip, like real ink; no line, letter or drawing fades in or out by itself; every other glowing drawing stays exactly unchanged."),
    'effacement': (" The glowing letters disappear only exactly where the cloth wipes over them; nothing else fades in or out; every "
                   "other glowing drawing stays exactly unchanged."),
    'enfant': (" Same boy in every frame: same new face, same dark brown hair, same light grey sweater with navy collar. The glowing "
               "drawings on the board stay exactly unchanged."),
    'fixe': " Every drawing stays exactly unchanged.",
}

# ---------------------------------------------------------------- prompts des clés (Nano Banana Edit)
P_DEBUT = (
    "Minimal local edit of this video frame (the first image). The composition must not change at all: same camera framing, every "
    "person, arm, hand, finger, marker and object keeps exactly the same position, size, pose and cropping as in the original, "
    "including anything cut off at the edge of the frame. Do not add, remove or move any person, arm, hand, marker, object or drawing. "
    "Change ONLY these things: "
    "1) remove completely the yellow price-tag sticker that reads 'BLACK FRIDAY' and the small round white '40% RABATT' badge at the "
    "top centre of the frame; "
    "2) remove completely the yellow subtitle words with a black outline in the middle of the frame; "
    "fill both areas with exactly what is behind them, continuing what surrounds them (board, glowing lines that are visibly cut by "
    "the sticker or the words, paper, wall, furniture, floor, hair). Continue a line only where it is visibly cut; never add a new "
    "line, drawing, word, letter, hand or object there; ")
P_MAINS = (
    "3) ONLY IF an adult hand, finger or forearm is already visible: keep it exactly in place with the same pose and fingers, with "
    "light fair skin, short natural unpolished nails, no nail polish, no rings, no bracelet, no watch, no tattoo. If no hand is "
    "visible, do not add one; ")
P_ENFANT = (
    "4) the young boy (about 4 years old) becomes a different boy: a new face that is not the original child (different eyes, nose, "
    "mouth and face shape), fair light skin, short straight dark brown almost black hair with a short fringe, brown eyes. He keeps "
    "exactly the same position, size, head angle, gaze direction, mouth expression, arms, hands, fingers and marker as in the original, "
    "and exactly the same light grey long-sleeve sweater with the navy collar, same folds. Where the sticker covered his head, "
    "continue his new dark hair; ")
P_FIN = (
    "Everything else stays pixel-identical: same framing and camera angle, same lighting and colours, the clear acrylic LED board and "
    "its glowing edge, the glowing neon drawings and hand-written words exactly as they are (same strokes, same shapes, same colours, "
    "same letters, nothing completed, nothing erased, nothing redrawn), the black-and-white cartoon line drawings and the glowing "
    "cartoon characters exactly as they are, same markers, same furniture, floor, wall and decor, printed text that belongs to the "
    "scene left as it is. Photorealistic phone video frame, no added text, no added logo, no watermark.")
P_REF_ENFANT = (
    " The second image is a close crop of the new boy: use it ONLY for his face, skin tone and dark hair, so that he is exactly the "
    "same child. Never copy its head angle, gaze, expression, framing, light or background: the first image decides all of that.")
# Consignes propres à une clé ou à un plan (s'ajoutent avant P_FIN)
CONSIGNES_CLE = {
    'P24': ("5) where the sticker covered the hand-lettered neon word between 'LED' and 'BOARD', complete the word 'NOTE' in the "
            "same glowing green-and-yellow neon hand lettering, same height and spacing as 'LED', nothing else; "),
}
NEUTRALISER_DIOR = False   # P13 : marque « DIOR » imprimée sur la boîte du fond. Question posée à Raji ; False = on garde la source.
if NEUTRALISER_DIOR:
    CONSIGNES_CLE['P13'] = "5) the printed brand name on the patterned box at the left becomes plain pattern without any letters; "

# ---------------------------------------------------------------- découpage
def plan_de(i):
    return next(p for p in PLANS if p[1] <= i <= p[2])


def segments():
    """Clés de chaque plan : début, fin, une clé environ toutes les 30 images entre les deux (+ CLES_EN_PLUS)."""
    out = []
    for pid, a, b, genre, prompt in PLANS:
        n = max(1, round((b - a) / FPS))
        ks = sorted({a + round(k * (b - a) / n) for k in range(n + 1)} | set(CLES_EN_PLUS.get(pid, [])))
        for k in range(len(ks) - 1):
            out.append({'id': f'{pid}s{k + 1}', 'plan': pid, 'genre': genre, 'ka': ks[k], 'kb': ks[k + 1],
                        'fin_plan': k == len(ks) - 2, 'prompt': prompt + GROK_GENRE[genre] + FIN_GROK})
    return out


def toutes_cles():
    return sorted({s['ka'] for s in segments()} | {s['kb'] for s in segments()})


def prompt_cle(i):
    pid, genre = plan_de(i)[0], plan_de(i)[3]
    return P_DEBUT + P_MAINS + (P_ENFANT if genre == 'enfant' else '') + CONSIGNES_CLE.get(pid, '') + P_FIN


def images_source(indices):
    """Seulement les images demandées (1230 images en 720p tiendraient 3,4 Go en mémoire)."""
    voulu, out = set(indices), {}
    with av.open(str(SOURCE)) as c:
        for i, f in enumerate(c.decode(video=0)):
            if i in voulu: out[i] = f.to_image().convert('RGB')
            if i > max(voulu): break
    return out


# ---------------------------------------------------------------- kie.ai + garde-fou de budget
sys.path.insert(0, str(EQUIPE / 'outils'))
try:
    from kie import journaliser          # journal d'équipe (liste blanche de champs, clé masquée)
except Exception:                        # le journal ne doit jamais bloquer
    def journaliser(ligne, chemin=None): pass

VERROU = threading.Lock()


def cle_kie():
    k = (os.environ.get('KIE_API_KEY') or '').strip()
    if not k:
        k = dict(l.split('=', 1) for l in open(os.path.expanduser('~/.kie.env')).read().split('\n') if '=' in l)['KIE_API_KEY'].strip()
    return k


def api(url, corps=None, essais=4):
    for n in range(essais):   # relance sur coupure réseau
        try:
            r = urllib.request.Request(url, data=json.dumps(corps).encode() if corps is not None else None,
                                       headers={'Authorization': f'Bearer {cle_kie()}', 'Content-Type': 'application/json'})
            return json.load(urllib.request.urlopen(r, timeout=300))
        except OSError:
            if n == essais - 1: raise
            time.sleep(4 * (n + 1))


def solde():
    d = api('https://api.kie.ai/api/v1/chat/credit').get('data')
    return float(d if not isinstance(d, dict) else d.get('credits', d.get('credit')))


def depense_cumulee():
    """Crédits réels du registre quand kie les a rendus, sinon l'estimation (majorant)."""
    t = {}
    if REGISTRE.exists():
        for l in REGISTRE.read_text(encoding='utf-8').splitlines():
            d = json.loads(l); e = t.setdefault(d['tache'], {'estime': 0.0, 'reel': None})
            if 'estime' in d: e['estime'] = d['estime']
            if d.get('reel') is not None: e['reel'] = float(d['reel'])
    return sum(e['reel'] if e['reel'] is not None else e['estime'] for e in t.values())


def noter(ligne):
    with REGISTRE.open('a', encoding='utf-8') as f: f.write(json.dumps(ligne, ensure_ascii=False) + '\n')


def lancer(modele, entree, cout, quoi, plan, essai, motif):
    """Seule porte vers une dépense : plafond de la créa + solde plancher vérifiés sous verrou, puis envoi et registre."""
    with VERROU:
        deja = depense_cumulee()
        if deja + cout > PLAFOND:
            raise SystemExit(f"REFUS budget : {deja:g} déjà engagés + {cout:g} > plafond {PLAFOND:g} crédits. Rien n'est envoyé. "
                             "Il faut le « oui » écrit de Raji pour relever PLAFOND.")
        s = solde()
        if s - cout < SOLDE_PLANCHER:
            raise SystemExit(f"REFUS solde : {s:g} - {cout:g} passerait sous le plancher de {SOLDE_PLANCHER:g}.")
        rep = api('https://api.kie.ai/api/v1/jobs/createTask', {'model': modele, 'input': entree})
        if rep.get('code') != 200: return None, f'REFUS kie {rep.get("code")} {rep.get("msg")}'
        t = rep['data']['taskId']
        noter({'date': datetime.now().isoformat(timespec='seconds'), 'tache': t, 'quoi': quoi, 'modele': modele,
               'essai': essai, 'motif': motif, 'estime': cout})
    journaliser({'date': datetime.now().isoformat(timespec='seconds'), 'taskId': t, 'alias': modele, 'model': modele,
                 'type': 'video' if 'video' in modele else 'image', 'prompt': entree.get('prompt'), 'cout_estime': cout,
                 'projet': PROJET, 'plan': plan, 'essai': essai, 'motif': motif, 'resolution': entree.get('resolution'),
                 'duree': entree.get('duration')})
    return t, None


def attendre(t, cible, conv):
    for _ in range(150):
        time.sleep(5)
        d = api(f'https://api.kie.ai/api/v1/jobs/recordInfo?taskId={t}')['data']
        if d.get('state') == 'success':
            urllib.request.urlretrieve(json.loads(d['resultJson'])['resultUrls'][0], cible); conv()
            noter({'tache': t, 'reel': d.get('creditsConsumed')})
            journaliser({'date': datetime.now().isoformat(timespec='seconds'), 'taskId': t, 'etat': 'success',
                         'credits': d.get('creditsConsumed'), 'fichiers': 1})
            return f"OK {d.get('creditsConsumed')} cr"
        if d.get('state') == 'fail':
            noter({'tache': t, 'reel': d.get('creditsConsumed')})   # None = estimation gardée (majorant)
            return f"ÉCHEC {d.get('failMsg')}"
    return 'délai dépassé (estimation gardée au registre)'


def televerser(p):
    b64 = 'data:image/png;base64,' + base64.b64encode(p.read_bytes()).decode()
    return api('https://kieai.redpandaai.co/api/file-base64-upload', {'base64Data': b64, 'uploadPath': 'tildane', 'fileName': p.name})['data']['downloadUrl']


def essai_suivant(base, refaire, motif):
    """Archive l'essai précédent (base-eN.ext, jamais effacé) et rend le numéro du nouvel essai, ou None si déjà fait."""
    n = len(list(base.parent.glob(f'{base.stem}-e*{base.suffix}'))) + 1
    if base.exists():
        if not refaire: return None
        n += 1
    if n >= 3 and not motif: raise SystemExit(f'{base.name} : essai n° {n} interdit sans --motif écrit (règle ziad § 10).')
    if base.exists(): base.rename(base.with_name(f'{base.stem}-e{n - 1}{base.suffix}'))
    return n


# ---------------------------------------------------------------- étapes
def extraire():
    CLES.mkdir(parents=True, exist_ok=True); VERIF.mkdir(parents=True, exist_ok=True)
    ids = toutes_cles(); src = images_source(ids)
    for i in ids:
        if not (CLES / f'orig-{i:04d}.png').exists(): src[i].save(CLES / f'orig-{i:04d}.png')
    F = ImageFont.truetype('arialbd.ttf', 16); TW, TH = 180, 320
    for pid, a, b, genre, _ in PLANS:   # une planche par plan : les clés source dans l'ordre
        ks = [i for i in ids if a <= i <= b]
        im = Image.new('RGB', (TW * len(ks), TH + 24), 'white'); d = ImageDraw.Draw(im)
        for j, i in enumerate(ks):
            im.paste(src[i].resize((TW, TH)), (j * TW, 24)); d.text((j * TW + 3, 3), f'{pid} {i} ({i / FPS:.2f}s)', fill='red', font=F)
        im.save(VERIF / f'source-{pid}.jpg', quality=85)
    print(len(ids), 'clés source dans', CLES, '; planches source-Pxx.jpg dans', VERIF)


def retoucher(i, refaire=False, motif=None, dry=False):
    sortie, brut, orig = CLES / f'cle-{i:04d}.png', CLES / f'kie-{i:04d}.png', CLES / f'orig-{i:04d}.png'
    pid, genre = plan_de(i)[0], plan_de(i)[3]
    prompt, refs = prompt_cle(i), [orig]
    if genre == 'enfant' and i != ANCRE:
        prompt += P_REF_ENFANT; refs.append(CLES / 'ancre-tete.png')
    entree = {'prompt': prompt, 'image_urls': [str(r.name) for r in refs], 'output_format': 'png', 'image_size': '9:16'}
    if dry: return f'{i} ({pid}) : {PRIX_CLE:g} cr, images {entree["image_urls"]}\n    {prompt}'
    n = essai_suivant(sortie, refaire, motif)
    if n is None: return f'{i} : déjà là'
    if brut.exists(): brut.rename(brut.with_name(f'kie-{i:04d}-e{n - 1}.png'))
    entree['image_urls'] = [televerser(r) for r in refs]
    t, err = lancer('google/nano-banana-edit', entree, PRIX_CLE, f'cle-{i}', pid, n, motif)
    if err: return f'{i} : {err}'
    return f'{i} : ' + attendre(t, brut, lambda: Image.open(brut).convert('RGB').resize((W, H), Image.LANCZOS).save(sortie))


def cles(choix, refaire, motif, dry):
    CLES.mkdir(parents=True, exist_ok=True)
    if not dry and not (CLES / f'orig-{ANCRE:04d}.png').exists(): extraire()
    if choix == {'ancre'}: ids = [ANCRE]
    else: ids = [i for i in toutes_cles() if not choix or str(i) in choix or plan_de(i)[0] in choix]
    if dry:
        for i in ids: print(retoucher(i, dry=True))
        print(f'DRY-RUN : {len(ids)} clés, {len(ids) * PRIX_CLE:g} crédits, rien envoyé.'); return
    if ANCRE in ids:
        print(retoucher(ANCRE, refaire, motif), flush=True); ids = [i for i in ids if i != ANCRE]
    enfant = [i for i in ids if plan_de(i)[3] == 'enfant']
    if enfant:
        if not (CLES / f'cle-{ANCRE:04d}.png').exists(): sys.exit("clé d'ancrage absente : lancer d'abord 'cles ancre'")
        Image.open(CLES / f'cle-{ANCRE:04d}.png').crop(ANCRE_TETE).save(CLES / 'ancre-tete.png')
    with ThreadPoolExecutor(4) as ex:
        for l in ex.map(lambda i: retoucher(i, refaire, motif), ids): print(l, flush=True)
    print(f'dépense cumulée de la créa : {depense_cumulee():g} / {PLAFOND:g}')


# ---------------------------------------------------------------- contrôle des clés (gratuit)
def _petit(im): return np.asarray(im.convert('RGB').resize((360, 640), Image.LANCZOS)).astype(np.float32) / 255


def _neon(a):
    mx, mn = a.max(2), a.min(2)
    s = np.where(mx > 0, (mx - mn) / np.maximum(mx, 1e-6), 0)
    return (s > 0.35) & (mx > 0.85)


def _dilate(m, r=2):
    o = m.copy()
    for dy in range(-r, r + 1):
        for dx in range(-r, r + 1): o |= np.roll(np.roll(m, dy, 0), dx, 1)
    return o


def _masque(pid):
    m = np.ones((640, 360), bool)
    for x0, y0, x1, y1 in [PASTILLE, TEXTE] + ZONES_PLAN.get(pid, []): m[y0 // 2:y1 // 2, x0 // 2:x1 // 2] = False
    return m


def _iou(x, y):
    xd, yd = _dilate(x), _dilate(y); tot = x.sum() + y.sum()
    return float(((x & yd).sum() + (y & xd).sum()) / tot) if tot else 1.0


def _jaune_contour(a, boite):
    """Pixels jaunes collés à un contour noir dans une boîte : signature des sous-titres et de la pastille."""
    x0, y0, x1, y1 = (v // 2 for v in boite); z = a[y0:y1, x0:x1]
    jaune = (z[..., 0] > 0.8) & (z[..., 1] > 0.7) & (z[..., 2] < 0.35)
    noir = _dilate(z.max(2) < 0.2, 2)
    return int((jaune & noir).sum())


def mesurer(i, cle_path=None):
    pid = plan_de(i)[0]
    o, k = _petit(Image.open(CLES / f'orig-{i:04d}.png')), _petit(Image.open(cle_path or CLES / f'cle-{i:04d}.png'))
    m = _masque(pid)
    flou = lambda a: np.asarray(Image.fromarray((a * 255).astype(np.uint8)).convert('L').filter(ImageFilter.GaussianBlur(2))).astype(np.float32)
    ecart = float(np.abs(flou(o) - flou(k))[m].mean())
    no, nk = _neon(o) & m, _neon(k) & m
    def reste(boite):   # part de la signature « jaune bordé de noir » qui survit ; source sans texte (images 0 et 1229) = 0
        s, c = _jaune_contour(o, boite), _jaune_contour(k, boite)
        return round(c / s, 2) if s >= 50 else (0.0 if c < 50 else 9.99)
    r = {'cle': i, 'plan': pid, 'ecart': round(ecart, 1), 'traits_iou': round(_iou(no, nk), 3),
         'traits_px_source': int(no.sum()), 'traits_px_cle': int(nk.sum()),
         'pastille_reste': reste(PASTILLE), 'texte_reste': reste(TEXTE)}
    alertes = []
    if r['ecart'] > SEUILS['ecart']: alertes.append('image déplacée ou objet ajouté/retiré')
    if max(r['traits_px_source'], r['traits_px_cle']) > 150:
        if r['traits_iou'] < SEUILS['traits_iou']: alertes.append('traits néon différents')
        q = r['traits_px_cle'] / max(1, r['traits_px_source'])
        if not SEUILS['traits_ratio'][0] <= q <= SEUILS['traits_ratio'][1]: alertes.append(f'néon affaibli ou ajouté (x{q:.2f})')
    if r['pastille_reste'] > SEUILS['reste']: alertes.append('pastille pas entièrement retirée')
    if r['texte_reste'] > SEUILS['reste']: alertes.append('sous-titre pas entièrement retiré')
    r['alertes'] = alertes
    return r


# Calés le 14/11 sur les 34 clés de B001 v1 : les deux clés qu'il a fallu reprendre (175 et 500) avaient un recouvrement
# néon de 0,43 et 0,70, et 13 clés sur 34 étaient sous 0,85, souvent avec 40 à 55 % de pixels néon en moins ; les clés
# stables étaient à 0,92-1,0. L'écart d'image seul ne voit pas une main déplacée (clé 0 de B001 : 7,9) : la planche
# verif-Pxx.jpg reste jugée à l'œil par omar.
SEUILS = {'ecart': 10.0, 'traits_iou': 0.85, 'traits_ratio': (0.75, 1.33), 'reste': 0.30}


def verif(choix):
    VERIF.mkdir(parents=True, exist_ok=True)
    ids = [i for i in toutes_cles() if (CLES / f'cle-{i:04d}.png').exists() and (not choix or str(i) in choix or plan_de(i)[0] in choix)]
    valid = set(VALIDEES.read_text().split()) if VALIDEES.exists() else set()
    res = {}
    old = json.loads((VERIF / 'verif.json').read_text(encoding='utf-8')) if (VERIF / 'verif.json').exists() else {}
    for i in ids:
        r = mesurer(i); r['statut'] = 'OK' if not r['alertes'] or str(i) in valid else 'A_REFAIRE'; res[str(i)] = r
        print(i, r['plan'], r['statut'], {k: r[k] for k in ('ecart', 'traits_iou', 'pastille_reste', 'texte_reste')}, '; '.join(r['alertes']))
    old.update(res); (VERIF / 'verif.json').write_text(json.dumps(old, indent=1, ensure_ascii=False), encoding='utf-8')
    # coherence entre clés voisines d'un même plan dans les zones reconstruites (pastille, texte) : une clé qui invente
    # un trait sous la pastille fait « clignoter » ce trait dans Grok (leçon du 14/11)
    F = ImageFont.truetype('arialbd.ttf', 15); TW, TH = 240, 427
    for pid, a, b, genre, _ in PLANS:
        ks = [i for i in ids if a <= i <= b]
        if not ks: continue
        im = Image.new('RGB', (TW * 2 * len(ks), TH + 64), 'white'); d = ImageDraw.Draw(im)
        for j, i in enumerate(ks):
            r = res[str(i)]; x = j * 2 * TW
            im.paste(Image.open(CLES / f'orig-{i:04d}.png').resize((TW, TH)), (x, 40))
            im.paste(Image.open(CLES / f'cle-{i:04d}.png').resize((TW, TH)), (x + TW, 40))
            d.text((x + 3, 2), f"{i} source | clé  {r['statut']}", fill='red' if r['alertes'] else 'green', font=F)
            d.text((x + 3, 20), f"écart {r['ecart']} traits {r['traits_iou']} pastille {r['pastille_reste']} texte {r['texte_reste']}", fill='black', font=F)
            d.text((x + 3, TH + 44), ('; '.join(r['alertes']) or 'aucune alerte')[:60], fill='red' if r['alertes'] else 'green', font=F)
        im.save(VERIF / f'verif-{pid}.jpg', quality=86)
    enf = [i for i in ids if plan_de(i)[3] == 'enfant']
    if enf:   # même enfant sur toutes ses clés ? (planche des visages, jugée à l'œil par omar)
        im = Image.new('RGB', (230 * len(enf), 330), 'white'); d = ImageDraw.Draw(im)
        for j, i in enumerate(enf):
            im.paste(Image.open(CLES / f'cle-{i:04d}.png').crop((0, 60, 640, 960)).resize((230, 310)), (j * 230, 20)); d.text((j * 230 + 3, 2), str(i), fill='red', font=F)
        im.save(VERIF / 'enfant-visages.jpg', quality=88)
    print('planches dans', VERIF)


# ---------------------------------------------------------------- Grok
def tirer(s, refaire=False, motif=None, dry=False):
    sortie = CLIPS / f"{s['id']}.mp4"
    entree = {'prompt': s['prompt'], 'image_urls': ['<cle début>'], 'first_frame_url': '<cle début>', 'last_frame_url': '<cle fin>',
              'aspect_ratio': '9:16', 'resolution': '720p', 'duration': 1, 'enable_audio': False}
    if dry: return f"{s['id']} ({s['ka']} -> {s['kb']}, {s['kb'] - s['ka']} images) : {PRIX_GROK_S:g} cr\n    {s['prompt']}"
    n = essai_suivant(sortie, refaire, motif)
    if n is None: return f"{s['id']} : déjà là"
    u1, u2 = televerser(CLES / f"cle-{s['ka']:04d}.png"), televerser(CLES / f"cle-{s['kb']:04d}.png")
    entree.update({'image_urls': [u1], 'first_frame_url': u1, 'last_frame_url': u2})
    t, err = lancer('grok-imagine-video-1-5-preview', entree, PRIX_GROK_S, s['id'], s['plan'], n, motif)
    if err: return f"{s['id']} : {err}"
    return f"{s['id']} : " + attendre(t, sortie, lambda: None)


def grok(choix, refaire, motif, dry, force):
    segs = [s for s in segments() if not choix or s['id'] in choix or s['plan'] in choix]
    if dry:
        for s in segs: print(tirer(s, dry=True))
        print(f'DRY-RUN : {len(segs)} segments, {len(segs) * PRIX_GROK_S:g} crédits, rien envoyé.'); return
    v = json.loads((VERIF / 'verif.json').read_text(encoding='utf-8')) if (VERIF / 'verif.json').exists() else {}
    bloques = [s['id'] for s in segs if any(v.get(str(k), {}).get('statut') != 'OK' for k in (s['ka'], s['kb']))]
    if bloques and not force:
        sys.exit(f"REFUS : clés absentes, non contrôlées ou à refaire pour {bloques}. Lancer 'verif' et corriger d'abord (leçon B001 du 14/11).")
    CLIPS.mkdir(parents=True, exist_ok=True)
    with ThreadPoolExecutor(4) as ex:
        for l in ex.map(lambda s: tirer(s, refaire, motif), segs): print(l, flush=True)
    print(f'dépense cumulée de la créa : {depense_cumulee():g} / {PLAFOND:g}')


# ---------------------------------------------------------------- assemblage (gratuit)
def _images_clip(p, n, mode):
    """n images intérieures d'un tirage Grok (24 i/s, 25 images) ramenées au rythme de la source (30 i/s).
    'proche' = B001 v1 (image la plus proche : ~1 doublon sur 5 à 30 i/s) ; 'fondu' = mélange des deux voisines."""
    with av.open(str(p)) as c: imgs = [np.asarray(f.to_image().convert('RGB').resize((W, H), Image.LANCZOS)).astype(np.float32) for f in c.decode(video=0)]
    out, L = [], len(imgs) - 1
    for k in range(1, n + 1):
        x = k * L / (n + 1)
        if mode == 'proche': out.append(imgs[round(x)])
        else:
            a = int(x); f = x - a; b = min(a + 1, L); out.append(imgs[a] * (1 - f) + imgs[b] * f)
    return [Image.fromarray(np.clip(o, 0, 255).astype(np.uint8)) for o in out]


def assembler(mode='fondu'):
    """Chaque segment = sa clé de début + les images intérieures de Grok, au nombre d'images d'origine ; la dernière image
    d'un plan est sa clé de fin. Total 1230 images, coupes aux mêmes images que la source. Écrit au fil de l'eau
    (1230 images 720p en mémoire = 3,4 Go)."""
    pas = list(range(0, N_IMAGES, FPS)) + [N_IMAGES - 1]; TW, TH = 120, 213
    vignettes, petites, n = {}, [], 0
    with av.open(str(SORTIE), 'w') as out:
        st = out.add_stream('libx264', rate=FPS); st.width, st.height, st.pix_fmt = W, H, 'yuv420p'; st.options = {'crf': '18'}
        def ecrire(im):
            nonlocal n
            im = im.convert('RGB').resize((W, H), Image.LANCZOS)
            if n in pas: vignettes[n] = im.resize((TW, TH))
            petites.append(np.asarray(im.resize((90, 160))).astype(np.float32))
            for p in st.encode(av.VideoFrame.from_image(im)): out.mux(p)
            n += 1
        for s in segments():
            ecrire(Image.open(CLES / f"cle-{s['ka']:04d}.png"))
            for im in _images_clip(CLIPS / f"{s['id']}.mp4", s['kb'] - s['ka'] - 1, mode): ecrire(im)
            if s['fin_plan']: ecrire(Image.open(CLES / f"cle-{s['kb']:04d}.png"))
        for p in st.encode(): out.mux(p)
    assert n == N_IMAGES, n
    src = images_source(pas)
    planche = Image.new('RGB', (TW * len(pas), TH * 2), 'white')
    for j, i in enumerate(pas):
        planche.paste(src[i].resize((TW, TH)), (j * TW, 0)); planche.paste(vignettes[i], (j * TW, TH))
    planche.save(T / 'controle-original-vs-B002.jpg', quality=82)
    # coupes du rendu = coupes de la source ?
    attendues = [p[1] for p in PLANS[1:]]
    trouvees = [i for i in range(1, N_IMAGES) if float(np.abs(petites[i] - petites[i - 1]).mean()) > 25]
    print('coupes manquantes :', sorted(set(attendues) - set(trouvees)), '| sauts hors coupe (à regarder) :', sorted(set(trouvees) - set(attendues)))
    print('vidéo :', SORTIE, SORTIE.stat().st_size // 1024, 'Ko,', N_IMAGES, 'images à', FPS, 'i/s, sans son')


# ---------------------------------------------------------------- devis (gratuit, aucun réseau)
def devis():
    segs, ks = segments(), toutes_cles()
    c_cles, c_grok = len(ks) * PRIX_CLE, len(segs) * PRIX_GROK_S
    base = c_cles + c_grok
    print(f'{len(PLANS)} plans, {len(segs)} segments Grok de 1 s, {len(ks)} clés')
    for g in ('enfant', 'dessin', 'effacement', 'fixe'):
        pl = [p for p in PLANS if p[3] == g]
        print(f"  {g:10s} {len(pl):2d} plans : {', '.join(p[0] for p in pl)}")
    print(f'clés  : {len(ks)} x {PRIX_CLE:g} = {c_cles:g} cr')
    print(f'Grok  : {len(segs)} x 1 s x {PRIX_GROK_S:g} = {c_grok:g} cr (720p, sans son)')
    print(f'base  : {base:g} cr')
    rk, rg = round(len(ks) * TAUX_REPRISES), round(len(segs) * TAUX_REPRISES)
    rep = rk * PRIX_CLE + rg * PRIX_GROK_S
    print(f'reprises {TAUX_REPRISES:.0%} : {rk} clés + {rg} segments = {rep:g} cr')
    print(f'TOTAL : {base + rep:g} cr | plafond {PLAFOND:g} | marge de reprises sous le plafond : {PLAFOND - base:g} cr')
    print(f'déjà engagé au registre : {depense_cumulee():g} cr')


if __name__ == '__main__':
    args = [a for a in sys.argv[1:]]
    def opt(nom):
        if nom in args: j = args.index(nom); v = args[j + 1]; del args[j:j + 2]; return v
    motif = opt('--motif'); mode = opt('--mode') or 'fondu'
    drapeaux = {a for a in args if a.startswith('--')}; args = [a for a in args if not a.startswith('--')]
    cmd, choix = (args[0] if args else ''), set(args[1:])
    dry, refaire, force = '--dry-run' in drapeaux, '--refaire' in drapeaux, '--force' in drapeaux
    if cmd == 'plan':
        for s in segments(): print(s['id'], s['genre'], s['ka'], s['kb'], s['kb'] - s['ka'], 'images', 'fin de plan' if s['fin_plan'] else '')
        print(len(segments()), 'segments,', len(toutes_cles()), 'clés :', toutes_cles())
    elif cmd == 'devis': devis()
    elif cmd == 'extraire': extraire()
    elif cmd == 'cles': cles(choix, refaire, motif, dry)
    elif cmd == 'verif': verif(choix)
    elif cmd == 'grok': grok(choix, refaire, motif, dry, force)
    elif cmd == 'assembler': assembler(mode)
    else: print(__doc__)
