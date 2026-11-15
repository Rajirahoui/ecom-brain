"""Créa B001 v3 (15/11) : l'enfant devient le garçon blond de B002 (« notre mannequin modèle », Raji), en pyjama bleu clair.
Méthode qui a marché sur B002 (scène P12 validée par Raji le 15/11) :
- clés retouchées par Codex (gratuit, abonnement ChatGPT) avec la tête de référence du garçon (B002 ancre-tete.png) ;
- chaque clé est contrôlée : ardoise calée sur la source (échelle à +-2 %, décalage <= 10 px) et dessins lumineux fidèles
  à la source ; sinon nouvel essai Codex, le meilleur est gardé (essais conservés en cle-XXX-candidatN.png) ;
- UN tirage Grok continu par plan, clés posées aux secondes ENTIÈRES exactes du plan (leçon B002 P14 : une clé arrondie
  à la mauvaise seconde décale l'action), rendu étiré sur les images d'origine par flux optique (interp.py).
P1 et P7 (mains d'adulte, pas d'enfant) restent ceux de la v1 gardée par Raji (tdn-B001-ardoise.mp4, jamais écrasée).
Plafond : 160 crédits, choix écrit de Raji du 15/11. Registre : _travail/v3/depenses.jsonl. Clé Kie : ~/.kie.env, jamais affichée.
  python b001v3.py devis
  python b001v3.py cles [P3 | 224 ...] [--essais 3] [--paralleles 3]   (Codex, gratuit)
  python b001v3.py verif                       contrôle chiffré de toutes les clés + planche
  python b001v3.py grok P2 ... [--dry-run]     (PAYANT, 4,5 cr par seconde)
  python b001v3.py assembler                   tdn-B001-ardoise-v3.mp4 (v1 + plans v3) + contrôle des coupes
  python b001v3.py apercu P3 ...               source | v3 côte à côte, joué deux fois
  python b001v3.py comparaison                 ORIGINAL | V3 avec le son d'origine
"""
import json, math, os, shutil, subprocess, sys, threading, time, urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from pathlib import Path

import av
import cv2
import numpy as np
from PIL import Image, ImageDraw

ICI = Path(__file__).resolve().parent
B002 = ICI.parent / 'B002-ardoise'
sys.path.insert(0, str(B002))
import b002, codex_cles, interp, recaler   # outils génériques 720 x 1280 (b002 : api, televerser, solde, journal d'équipe)

T = ICI / '_travail' / 'v3'
CLES, CLIPS, VERIF, BRUTS = T / 'cles', T / 'clips', T / 'verif', T / 'codex'
SOURCE = ICI / '_travail' / 'source' / 'lekverk-1092338343698191.mp4'
V1 = ICI / 'tdn-B001-ardoise.mp4'
SORTIE = ICI / 'tdn-B001-ardoise-v3.mp4'
REGISTRE = T / 'depenses.jsonl'
TETE = CLES / 'ancre-tete.png'
W, H, FPS, N_IMAGES = 720, 1280, 25, 645
PROJET = 'TDN-B001-ardoise-v3'
PLAFOND = 160.0          # 15/11 : choix écrit de Raji « 160 crédits » pour refaire B001 avec le garçon blond
SOLDE_PLANCHER = 20.0
PRIX_GROK_S = 4.5        # grok-imagine-video-1-5-preview 720p, par seconde

GARCON = ("a small boy about 4 years old with fair skin and short golden blond tousled hair, wearing plain light sky-blue "
          "long-sleeve pajamas")
PLANS = [   # (id, première image, dernière image, genre, description) — coupes de la source, inchangées
    ('P2', 44, 175, 'enfant', "A glowing transparent LED drawing board covered with yellow, purple and blue neon doodles stands on a "
     "grey striped blanket in a warmly lit room. At first nobody is in the frame; then " + GARCON + " comes in at the right edge, "
     "only his blond head and one small hand visible, gently touches the board, and goes out of the frame again, exactly as the "
     "reference frames show."),
    ('P3', 176, 295, 'dessin', GARCON[0].upper() + GARCON[1:] + " sits on a grey striped blanket at the left of a glowing "
     "transparent LED drawing board and draws on it with a marker; colourful markers lie in front of the board; wooden furniture "
     "behind."),
    ('P4', 296, 387, 'effacement', GARCON[0].upper() + GARCON[1:] + " sits on a grey striped blanket at the left of a glowing "
     "transparent LED drawing board, wipes the glowing drawings off with a small grey cloth until the board is clean, then picks "
     "up a blue marker and starts drawing a new blue line."),
    ('P5', 388, 475, 'dessin', GARCON[0].upper() + GARCON[1:] + " sits on a grey striped blanket at the left of a glowing "
     "transparent LED drawing board and draws a glowing neon rainbow with clouds on it; many colourful markers lie in front of "
     "the board; a wooden sideboard behind."),
    ('P6', 476, 572, 'enfant', "The glowing transparent LED drawing board with neon doodles stands on a grey striped blanket near a "
     "large dark plant pot, a warm beam of light on the wall; " + GARCON + " is at the right edge of the frame, only partly "
     "visible; the camera moves slowly exactly as the reference frames show."),
]
# Zone de l'ardoise par plan (repère 720 x 1280) : sert au contrôle du cadrage et des dessins des clés.
ZONES = {'P2': (0, 360, 520, 860), 'P3': (100, 300, 680, 740), 'P4': (160, 150, 700, 820), 'P5': (120, 260, 700, 780),
         'P6': (60, 300, 660, 900)}

# ---------------------------------------------------------------- consignes des clés (Codex)
K_DEBUT = (
    "Minimal local edit of this video frame (the first image). The composition must not change at all: same camera framing, every "
    "person, arm, hand, finger, marker, cloth and object keeps exactly the same position, size, pose and cropping as in the "
    "original, including anything cut off at the edge of the frame. Do not add, remove or move any person, arm, hand, marker, "
    "object or drawing. Change ONLY these things: "
    "1) remove completely every text overlay: the white subtitle words with a black outline in the middle or lower part of the "
    "frame, and any white label box with black text (such as 'Helt uten skjerm' or '7 fargepenner inkludert'); in those areas "
    "rebuild only what continues from around them (striped blanket, wooden floor, wall, furniture, the board and its glowing lines, "
    "markers, and the child's sleeve, hand or hair if they are visibly cut by the text), in the simplest natural way; never add "
    "inside these areas a line, drawing, letter, hand, finger or object that does not visibly continue from outside them; ")
K_ENFANT = (
    "2) ONLY IF a toddler or any part of a toddler is visible (head, hair, arm, hand, leg): that child becomes our boy: about 4 "
    "years old, fair skin, with the face and the short golden blond tousled haircut of the second image. He keeps exactly the same "
    "place in the frame, the same size, body pose, head angle, gaze direction, arms, hands, fingers, legs and whatever he holds "
    "(marker or cloth) as the child in the original; where only part of the child is visible (cut by the edge of the frame, only "
    "the back of the head, or only one hand), show only that same part. His clothes become plain light sky-blue long-sleeve "
    "pajamas (top and trousers), with no pattern, same folds and fit. He looks like a real child photographed with an iPhone: real "
    "skin, fine baby hair, never waxy, plastic or doll-like. If no child is visible, do not add one; ")
K_REF = (
    " The second image is a close crop of the boy's head: use it ONLY for his face, eyes, eyebrows, skin and haircut (same golden "
    "blond colour, same length, same tousled side fringe), so that he is exactly the same child in every frame. Never copy its head "
    "angle, gaze, expression, framing, light or background, and never copy anything below his chin: the first image decides all of "
    "that. ")
K_FIN = (
    "Everything else stays pixel-identical: same framing and camera angle, same warm lighting and colours, the clear acrylic LED "
    "board, its stand and its glowing edge, and every glowing neon drawing on it exactly as it is (same strokes, same shapes, same "
    "colours, same positions; nothing completed, nothing erased, nothing redrawn, nothing simplified), same markers, same grey "
    "striped blanket, same wooden floor, furniture, plant pot and wall. Photorealistic phone video frame, no added text, no logo, "
    "no watermark.")

# ---------------------------------------------------------------- consignes de Grok
INTRO = (" This is one continuous shot. The extra reference images are exact checkpoints of this same shot at their timestamps: "
         "the video passes through each of them exactly. The room, the blanket, the furniture and the board stay solid and "
         "consistent the whole time: no warping, no breathing, no wobble; nothing in the background moves, falls or changes shape.")
GENRE = {
    'dessin': (" Only the strokes that are in a later reference frame and not in the earlier one get drawn, by the marker tip, in "
               "the marker's colour: the glowing neon line appears only exactly where the tip touches the board and grows "
               "continuously behind it, like real ink. No line or drawing fades in, fades out or moves by itself; every other "
               "glowing drawing stays exactly unchanged."),
    'effacement': (" The glowing drawings disappear only exactly where the cloth passes over them, as the cloth moves; drawings the "
                   "cloth has not touched stay exactly as they are, and nothing that was wiped ever reappears; a new line appears "
                   "only under the tip of the marker, growing behind it like real ink."),
    'enfant': " The glowing drawings on the board stay exactly unchanged; nothing is drawn or erased.",
}
BOY = (" Same boy in every frame: same face, same short golden blond tousled hair, same plain light sky-blue pajamas; his face "
       "and body keep their shape while he moves, no morphing; small child's hands with five fingers. No other person, no extra "
       "arm or hand.")
FIN = (" The camera goes smoothly from the framing of each reference frame to the next exactly as they show, with no extra shake, "
       "no zoom and no camera move that the reference frames do not show. Natural realistic motion. No text overlay, no captions, "
       "no subtitles, no sticker, no logo, no watermark.")


def plan(pid):
    return next(p for p in PLANS if p[0] == pid)


def plan_de(i):
    return next(p for p in PLANS if p[1] <= i <= p[2])


def duree(pid):
    _, a, b, *_ = plan(pid)
    return max(1, min(15, math.ceil((b - a) / FPS - 1e-6)))


def cles_plan(pid):
    """Clé t = image de la source à la seconde t du rendu Grok (D secondes étirées sur le plan) : t = 0..D."""
    _, a, b, *_ = plan(pid); D = duree(pid)
    return [a + round(t * (b - a) / D) for t in range(D + 1)]


def toutes_cles():
    return [k for p in PLANS for k in cles_plan(p[0])]


def prompt_cle(k):
    return codex_cles.ENTETE + K_DEBUT + K_ENFANT + K_REF + K_FIN


def images_source(indices):
    voulu, out = set(indices), {}
    with av.open(str(SOURCE)) as c:
        for i, f in enumerate(c.decode(video=0)):
            if i in voulu: out[i] = f.to_image().convert('RGB').resize((W, H), Image.LANCZOS)
            if i >= max(voulu): break
    return out


# ---------------------------------------------------------------- Codex (deux comptes ChatGPT, bascule sur « usage limit »)
_compte = {'i': 0}; _verrou = threading.Lock()


def codex(brut, prompt, refs, delai=1200):
    brief = brut.with_name(brut.stem + '-brief.txt'); brief.write_text(prompt, encoding='utf-8')
    codex_cles.archiver(brut)
    while True:
        with _verrou: k = _compte['i']
        if k >= len(codex_cles.COMPTES): return 'ÉCHEC tous les comptes ChatGPT sont à leur limite'
        env = dict(os.environ, CODEX_BIN=codex_cles.CODEX)
        if codex_cles.COMPTES[k]: env['CODEX_HOME'] = codex_cles.COMPTES[k]
        else: env.pop('CODEX_HOME', None)
        try:
            r = subprocess.run(['bash', str(codex_cles.SCRIPT), str(brut), str(brief)] + [str(x) for x in refs], env=env,
                               capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=delai)
            sortie = (r.stdout + r.stderr).strip()[-200:]
        except subprocess.TimeoutExpired:
            sortie = f'délai de {delai} s dépassé'
        if brut.exists(): return f'OK Codex (compte {k + 1})'
        journal = Path(str(brut) + '.log')
        limite = journal.exists() and 'usage limit' in journal.read_text(encoding='utf-8', errors='replace')
        if not limite: return f'ÉCHEC {sortie}'
        with _verrou:
            if _compte['i'] == k: _compte['i'] = k + 1; print(f'compte {k + 1} à sa limite, passage au compte {k + 2}', flush=True)


# ---------------------------------------------------------------- contrôle d'une clé
_rembg = {}


def masque_enfant(im):
    """Silhouette humaine (rembg u2net_human_seg), dilatée : exclue de la comparaison des dessins."""
    if 's' not in _rembg:
        from rembg import new_session
        _rembg['s'] = new_session('u2net_human_seg')
    from rembg import remove
    m = (np.asarray(remove(im, session=_rembg['s'], only_mask=True)) > 40).astype(np.uint8)
    return cv2.dilate(m, np.ones((31, 31), np.uint8)) > 0


def neon(im):
    h = cv2.cvtColor(np.asarray(im.convert('RGB')), cv2.COLOR_RGB2HSV)
    return (h[..., 1] > 110) & (h[..., 2] > 200)


def score(k, im):
    """(pire écart de cadrage en %, fidélité des dessins 0..1, (s, dx, dy)). Cadrage : ardoise de la clé vs source.
    Fidélité : part des traits lumineux de la source retrouvés à moins de 7 px dans la clé, et réciproquement (le minimum),
    hors silhouette de l'enfant (source et clé) et hors bande des sous-titres."""
    pid = plan_de(k)[0]; box = ZONES[pid]
    src = Image.open(CLES / f'orig-{k:03d}.png').convert('RGB')
    (s, dx, dy), _ = recaler.estimer(src, im, box, fenetre=60)
    pire = max(abs(s - 1) * 100, abs(dx) / 5, abs(dy) / 5)
    zone = np.zeros((H, W), bool); zone[box[1]:box[3], box[0]:box[2]] = True
    zone &= ~(masque_enfant(src) | masque_enfant(im))
    a, b = neon(src) & zone, neon(im) & zone
    if a.sum() < 200: return pire, 1.0, (s, dx, dy)
    noyau = np.ones((15, 15), np.uint8)
    rappel = (a & cv2.dilate(b.astype(np.uint8), noyau).astype(bool)).sum() / max(1, a.sum())
    precision = (b & cv2.dilate(a.astype(np.uint8), noyau).astype(bool)).sum() / max(1, b.sum())
    return pire, float(min(rappel, precision)), (s, dx, dy)


SEUIL_FIDELITE = 0.60   # calibré le 15/11 sur la clé 224 (visuellement fidèle : 0,67)


def faire_cle(k, essais=3):
    pid = plan_de(k)[0]
    cible = CLES / f'cle-{k:03d}.png'
    cands = []
    for _ in range(essais):
        n = 1
        while (CLES / f'cle-{k:03d}-candidat{n}.png').exists(): n += 1
        brut = BRUTS / f'codex-{k:03d}.png'
        r = codex(brut, prompt_cle(k), [CLES / f'orig-{k:03d}.png', TETE])
        if not brut.exists():
            print(f'{k} ({pid}) essai {n} : {r}', flush=True)
            if 'limite' in r: break
            continue
        cand = CLES / f'cle-{k:03d}-candidat{n}.png'
        im = Image.open(brut).convert('RGB').resize((W, H), Image.LANCZOS); im.save(cand)
        pire, fid, geo = score(k, im)
        cands.append((pire > 2, -fid if pire <= 2 else pire, cand))
        print(f'{k} ({pid}) essai {n} : {r} | cadrage {geo} écart {pire:.1f} | dessins {fid:.2f}', flush=True)
        if pire <= 2 and fid >= SEUIL_FIDELITE: break
    if not cands: return f'{k} ({pid}) : AUCUNE clé'
    best = min(cands)[2]
    if not cible.exists() or best.read_bytes() != cible.read_bytes():
        codex_cles.archiver(cible); shutil.copy2(best, cible)
    return f'{k} ({pid}) : gardée {best.name}'


def cles(choix, essais, par):
    for d in (CLES, CLIPS, VERIF, BRUTS): d.mkdir(parents=True, exist_ok=True)
    if not TETE.exists(): shutil.copy2(B002 / '_travail' / 'cles' / 'ancre-tete.png', TETE)
    ids = []
    for c in choix:
        ids += cles_plan(c) if c.startswith('P') else [int(c)]
    ids = sorted(set(ids or toutes_cles()))
    manquantes = [k for k in ids if not (CLES / f'orig-{k:03d}.png').exists()]
    if manquantes:
        for k, im in images_source(manquantes).items(): im.save(CLES / f'orig-{k:03d}.png')
    with ThreadPoolExecutor(par) as ex:
        for l in ex.map(lambda k: faire_cle(k, essais), ids): print(l, flush=True)


def verif():
    lignes, ks = [], [k for k in toutes_cles() if (CLES / f'cle-{k:03d}.png').exists()]
    for k in ks:
        pire, fid, geo = score(k, Image.open(CLES / f'cle-{k:03d}.png').convert('RGB'))
        ok = pire <= 2 and fid >= SEUIL_FIDELITE
        lignes.append(f"{k} ({plan_de(k)[0]}) {'OK ' if ok else 'ALERTE'} cadrage {geo} écart {pire:.1f} dessins {fid:.2f}")
    print('\n'.join(lignes))
    TW, TH = 135, 240
    p = Image.new('RGB', (TW * len(ks), TH * 2), 'white'); d = ImageDraw.Draw(p)
    for j, k in enumerate(ks):
        p.paste(Image.open(CLES / f'orig-{k:03d}.png').resize((TW, TH)), (j * TW, 0))
        p.paste(Image.open(CLES / f'cle-{k:03d}.png').resize((TW, TH)), (j * TW, TH)); d.text((j * TW + 2, 2), str(k), fill='red')
    p.save(VERIF / 'cles-v3.jpg', quality=85)
    print('planche :', VERIF / 'cles-v3.jpg')


# ---------------------------------------------------------------- dépense (garde-fou)
VERROU = threading.Lock()


def noter(ligne):
    with REGISTRE.open('a', encoding='utf-8') as f: f.write(json.dumps(ligne, ensure_ascii=False) + '\n')


def depense_cumulee():
    t = {}
    if REGISTRE.exists():
        for l in REGISTRE.read_text(encoding='utf-8').splitlines():
            d = json.loads(l); e = t.setdefault(d['tache'], {'estime': 0.0, 'reel': None})
            if 'estime' in d: e['estime'] = d['estime']
            if d.get('reel') is not None: e['reel'] = float(d['reel'])
    return sum(e['reel'] if e['reel'] is not None else e['estime'] for e in t.values())


def lancer(modele, entree, cout, quoi):
    with VERROU:
        deja = depense_cumulee()
        if deja + cout > PLAFOND:
            raise SystemExit(f"REFUS budget : {deja:g} déjà engagés + {cout:g} > plafond {PLAFOND:g} crédits. Rien n'est envoyé. "
                             "Il faut le « oui » écrit de Raji pour relever PLAFOND.")
        s = b002.solde()
        if s - cout < SOLDE_PLANCHER:
            raise SystemExit(f'REFUS solde : {s:g} - {cout:g} passerait sous le plancher de {SOLDE_PLANCHER:g}.')
        rep = b002.api('https://api.kie.ai/api/v1/jobs/createTask', {'model': modele, 'input': entree})
        if rep.get('code') != 200: return None, f'REFUS kie {rep.get("code")} {rep.get("msg")}'
        t = rep['data']['taskId']
        noter({'date': datetime.now().isoformat(timespec='seconds'), 'tache': t, 'quoi': quoi, 'modele': modele, 'estime': cout})
    b002.journaliser({'date': datetime.now().isoformat(timespec='seconds'), 'taskId': t, 'alias': modele, 'model': modele,
                      'type': 'video', 'prompt': entree.get('prompt'), 'cout_estime': cout, 'projet': PROJET, 'plan': quoi,
                      'resolution': entree.get('resolution'), 'duree': entree.get('duration')})
    return t, None


def attendre(t, cible):
    for _ in range(180):
        time.sleep(5)
        d = b002.api(f'https://api.kie.ai/api/v1/jobs/recordInfo?taskId={t}')['data']
        if d.get('state') == 'success':
            urllib.request.urlretrieve(json.loads(d['resultJson'])['resultUrls'][0], cible)
            noter({'tache': t, 'reel': d.get('creditsConsumed')})
            b002.journaliser({'date': datetime.now().isoformat(timespec='seconds'), 'taskId': t, 'etat': 'success',
                              'credits': d.get('creditsConsumed'), 'fichiers': 1})
            return f"OK {d.get('creditsConsumed')} cr"
        if d.get('state') == 'fail':
            noter({'tache': t, 'reel': d.get('creditsConsumed')})
            return f"ÉCHEC {d.get('failMsg')}"
    return 'délai dépassé (estimation gardée au registre)'


# ---------------------------------------------------------------- Grok : un tirage continu par plan
def requete(pid):
    _, a, b, genre, desc = plan(pid)
    ks, D = cles_plan(pid), duree(pid)
    prompt = desc + INTRO + GENRE[genre] + BOY + FIN
    return ks, D, prompt


MAX_REPERES = 4   # kie, 15/11 : « keyframes must contain at most 4 items » (refus de P2, 5 repères)


def reperes(pid):
    """Secondes intermédiaires gardées comme repères Grok (au plus MAX_REPERES). Si trop, on retire tour à tour la clé que ses
    deux voisines gardées prédisent le mieux (moyenne des deux) : P2, la clé 66 entre deux images d'ardoise vide ; la dernière
    image vide avant l'arrivée du garçon (88) reste, sinon Grok le fait entrer trop tôt (défaut de la v1)."""
    ks, D = cles_plan(pid), duree(pid)
    ts = list(range(1, D))
    petite = {t: np.asarray(Image.open(CLES / f'cle-{ks[t]:03d}.png').convert('L').resize((90, 160)), dtype=np.float32) for t in range(D + 1)}
    while len(ts) > MAX_REPERES:
        g = [0] + ts + [D]
        ecart = {t: float(np.abs(petite[t] - (petite[g[j]] + petite[g[j + 2]]) / 2).mean()) for j, t in enumerate(ts)}
        ts.remove(min(ts, key=ecart.get))
    return ts


def tirer(pid, dry=False):
    ks, D, prompt = requete(pid)
    cout = D * PRIX_GROK_S
    if dry: return f'{pid} : {D} s, {cout:g} cr, clés {ks}, repères (seconde: clé) {[(t, ks[t]) for t in reperes(pid)]}\n    {prompt[:400]}…'
    absentes = [k for k in ks if not (CLES / f'cle-{k:03d}.png').exists()]
    if absentes: return f'{pid} : clés absentes {absentes}, rien envoyé'
    sortie = CLIPS / f'{pid}-plan.mp4'
    codex_cles.archiver(sortie)
    u = [b002.televerser(CLES / f'cle-{k:03d}.png') for k in ks]
    entree = {'prompt': prompt[:4096], 'image_urls': [u[0]], 'first_frame_url': u[0], 'last_frame_url': u[-1],
              'aspect_ratio': '9:16', 'resolution': '720p', 'duration': D, 'enable_audio': False}
    if D > 1: entree['keyframes'] = [{'url': u[t], 'timestamp_s': t} for t in reperes(pid)]
    t, err = lancer('grok-imagine-video-1-5-preview', entree, cout, f'{pid}-plan')
    if err: return f'{pid} : {err}'
    return f'{pid} : ' + attendre(t, sortie)


# 15/11 : P2, Grok faisait apparaître la tête du garçon vers l'image 68 puis la retirait (personne dans la source avant ~95).
# Sur 44-88 la source ne montre que l'ardoise immobile : ces images sont refaites entre les clés 44, 66 et 88 (gratuit) ;
# raccord à 88 vérifié (rendu Grok à 2,9 de la clé, comme un pas d'image normal).
CLES_SEULES = {'P2': [(44, 88)]}


def images_plan(pid):
    _, a, b, *_ = plan(pid); ks = cles_plan(pid)
    with av.open(str(CLIPS / f'{pid}-plan.mp4')) as c:
        imgs = [np.asarray(f.to_image().convert('RGB').resize((W, H), Image.LANCZOS), dtype=np.float32) for f in c.decode(video=0)]
    n = b - a + 1; out = []
    for i in range(n):
        x = i * (len(imgs) - 1) / (n - 1); j = int(x); f = x - j
        im = imgs[j] if f == 0 or j + 1 >= len(imgs) else interp.intermediaire(imgs[j], imgs[j + 1], f)
        out.append(Image.fromarray(np.clip(im, 0, 255).astype(np.uint8)))
    out[0] = Image.open(CLES / f'cle-{ks[0]:03d}.png').convert('RGB')
    out[-1] = Image.open(CLES / f'cle-{ks[-1]:03d}.png').convert('RGB')
    for d0, d1 in CLES_SEULES.get(pid, []):   # passages refaits par flux optique entre les clés, sans Grok
        cs = [k for k in ks if d0 <= k <= d1]
        for i in range(d0, d1 + 1):
            j = max(n for n in range(len(cs)) if cs[n] <= i)
            if cs[j] == i: out[i - a] = Image.open(CLES / f'cle-{i:03d}.png').convert('RGB'); continue
            A = np.asarray(Image.open(CLES / f'cle-{cs[j]:03d}.png').convert('RGB'), dtype=np.float32)
            B = np.asarray(Image.open(CLES / f'cle-{cs[j + 1]:03d}.png').convert('RGB'), dtype=np.float32)
            out[i - a] = Image.fromarray(np.clip(interp.intermediaire(A, B, (i - cs[j]) / (cs[j + 1] - cs[j])), 0, 255).astype(np.uint8))
    return a, out


def assembler():
    remplace = {}
    for p in PLANS:
        if (CLIPS / f'{p[0]}-plan.mp4').exists():
            a, ims = images_plan(p[0]); remplace.update({a + i: im for i, im in enumerate(ims)})
    petites, n = [], 0
    with av.open(str(V1)) as c, av.open(str(SORTIE), 'w') as out:
        st = out.add_stream('libx264', rate=FPS); st.width, st.height, st.pix_fmt = W, H, 'yuv420p'; st.options = {'crf': '18'}
        for i, f in enumerate(c.decode(video=0)):
            im = remplace.get(i, f.to_image().convert('RGB')).resize((W, H))
            petites.append(np.asarray(im.resize((90, 160))).astype(np.float32))
            for pk in st.encode(av.VideoFrame.from_image(im)): out.mux(pk)
            n += 1
        for pk in st.encode(): out.mux(pk)
    assert n == N_IMAGES, n
    attendues = [44, 176, 296, 388, 476, 573]
    trouvees = [i for i in range(1, n) if float(np.abs(petites[i] - petites[i - 1]).mean()) > 25]
    print('plans v3 :', sorted({p[0] for p in PLANS if (CLIPS / f'{p[0]}-plan.mp4').exists()}),
          '| coupes manquantes :', sorted(set(attendues) - set(trouvees)), '| sauts hors coupe :', sorted(set(trouvees) - set(attendues)))
    print('vidéo :', SORTIE, SORTIE.stat().st_size // 1024, 'Ko,', n, 'images à', FPS, 'i/s, sans son')


def apercu(pids):
    for pid in pids:
        a, ims = images_plan(pid)
        src = images_source(range(a, a + len(ims)))
        cible = VERIF / f'apercu-{pid}.mp4'
        with av.open(str(cible), 'w') as out:
            st = out.add_stream('libx264', rate=FPS); st.width, st.height, st.pix_fmt = W, H // 2, 'yuv420p'; st.options = {'crf': '18'}
            for _ in range(2):
                for j, im in enumerate(ims):
                    duo = Image.new('RGB', (W, H // 2)); duo.paste(src[a + j].resize((W // 2, H // 2)), (0, 0))
                    duo.paste(im.resize((W // 2, H // 2)), (W // 2, 0))
                    for q in st.encode(av.VideoFrame.from_image(duo)): out.mux(q)
            for q in st.encode(): out.mux(q)
        print('aperçu :', cible)


def comparaison():
    cible = T / 'comparaison-original-vs-B001-v3.mp4'
    codex_cles.archiver(cible)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(SOURCE), '-i', str(SORTIE), '-filter_complex',
                    '[0:v]scale=720:1280,setsar=1,fps=25[a];[1:v]scale=720:1280,setsar=1[b];[a][b]hstack=inputs=2[v]',
                    '-map', '[v]', '-map', '0:a?', '-c:v', 'libx264', '-crf', '20', '-pix_fmt', 'yuv420p', '-c:a', 'aac',
                    '-shortest', str(cible)], check=True)
    print('comparaison :', cible)


def devis():
    tot = 0
    for p in PLANS:
        D = duree(p[0]); tot += D * PRIX_GROK_S
        print(f'{p[0]} : images {p[1]}-{p[2]}, {D} s, {D * PRIX_GROK_S:g} cr, clés {cles_plan(p[0])}')
    print(f'{len(toutes_cles())} clés Codex (gratuit) | Grok un passage : {tot:g} cr | plafond {PLAFOND:g} | engagé : {depense_cumulee():g}')


if __name__ == '__main__':
    args = sys.argv[1:]
    def opt(nom, defaut):
        if nom in args:
            j = args.index(nom); v = args[j + 1]; del args[j:j + 2]; return int(v)
        return defaut
    essais, par = opt('--essais', 3), opt('--paralleles', 3)
    dry = '--dry-run' in args; args = [x for x in args if x != '--dry-run']
    cmd, reste = (args[0] if args else ''), args[1:]
    for d in (CLES, CLIPS, VERIF, BRUTS): d.mkdir(parents=True, exist_ok=True)
    if cmd == 'devis': devis()
    elif cmd == 'cles': cles(reste, essais, par)
    elif cmd == 'verif': verif()
    elif cmd == 'grok':
        with ThreadPoolExecutor(3) as ex:
            for l in ex.map(lambda p: tirer(p, dry), reste or [p[0] for p in PLANS]): print(l, flush=True)
        print('dépense cumulée B001 v3 :', depense_cumulee(), '/', PLAFOND)
    elif cmd == 'assembler': assembler()
    elif cmd == 'apercu': apercu(reste or [p[0] for p in PLANS])
    elif cmd == 'comparaison': comparaison()
    else: print(__doc__)
