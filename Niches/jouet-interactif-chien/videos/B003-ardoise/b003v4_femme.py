"""Créa 3 (B003) v4 — 18/11 soir : l'homme devient la FEMME de Raji (`_mannequin-femme/mannequin-femme-raji.png`).
Raji : « toutes les scènes avec l'homme, je veux que ce soit une femme… et même la voix », « fais un à un les corrections, tu ne
modifies que la scène avec le mannequin homme », « tout d'abord créer les scènes de la première créa qui a l'homme qui parle.
Utilise Kie » (vidéo Grok), puis « utilise Codex pour générer les images ». Plans de MAINS SEULES : on remet les mains de femme de la vidéo du concurrent, sans IA (étape séparée).
Méthode = v3 (b003v3_homme.py), mais tout passe par Kie :
- clés : Codex (gratuit ; Raji : « utilise Codex pour générer les images ») sur les VRAIES images du concurrent ; seuls le visage et les cheveux de la dame deviennent ceux de
  notre femme. Ses vêtements (haut bleu), ses mains, sa montre et sa bague restent ceux de la source : les plans de mains seules,
  repris tels quels de la source, restent donc cohérents avec elle ;
- une clé ANCRE par plan (la plus de face), que les autres clés du plan recopient pour la tête (leçon B006) ;
- tri des essais : cadrage et dessins (b003.score) puis ressemblance au mannequin (YuNet + SFace) ;
- Grok 1.5 (Kie), plans qui parlent : clé de début et de fin seulement, son natif qui dit la phrase française (lèvres).
  python b003v4_femme.py cles [S01 S03 S20 | 120 ...] [--essais 2] | verif | grok [S01 ...] | dry | prompt k | assembler | comparaison
"""
import subprocess, sys, json
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from pathlib import Path
ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI)); sys.path.insert(0, str(ICI.parent / 'B004-ardoise'))
import av, cv2, numpy as np
from PIL import Image, ImageDraw
import b003, b002, codex_cles

PLANS_V4 = ['S01', 'S03', 'S20']
W4 = b003.T / 'v4femme'
b003.CLES, b003.CLIPS, b003.VERIF, b003.BRUTS = W4 / 'cles', W4 / 'clips', W4 / 'verif', W4 / 'codex'
b003.REGISTRE, b003.PLAFOND, b003.PROJET = W4 / 'depenses.jsonl', 150.0, 'TDN-B003-v4-femme'   # Raji 18/11 : « utilise Kie »
MANNEQUIN = ICI.parent / '_mannequin-femme' / 'mannequin-femme-raji.png'
TETE_FEMME = W4 / 'tete-femme.png'
MODELES = W4 / 'modeles'
BASE = ICI / 'B003-version-finale-v3.mp4'
SORTIE = ICI / 'B003-version-finale-v4.mp4'
ANCRE = {'S01': 120, 'S03': 187, 'S20': 1131}
MODELE_CLE, PRIX_CLE = 'nano-banana-pro', 18.0   # plus utilisé (une clé test 1131 envoyée le 18/11, 18 cr)
PARALLELES = 2   # RAM libre ~0,6 Go : 2 Codex au plus

FEMME = ("a woman about 40 years old with blond hair pulled back in a high ponytail, green-blue eyes and light freckles, in a "
         "blue long-sleeve top")
DESC = {
    'S01': ("Handheld phone video in a cosy room lit in purple: " + FEMME + " sits at a wooden desk and draws on a glowing "
            "transparent LED drawing board standing on its white stand, then turns her head to the camera, smiles and talks to the "
            "camera, exactly as the reference frames show."),
    'S03': (FEMME[0].upper() + FEMME[1:] + " sits at a round wooden dining table and traces a picture on a glowing transparent LED "
            "drawing board on its white stand; a framed drawing, a green plant and a sideboard behind; handheld."),
    'S20': ("Handheld phone video: " + FEMME + " sits at a wooden table at home with a glowing transparent LED drawing board on its "
            "white stand in front of her, a marker in her hand, and talks to the camera, exactly as the reference frames show."),
}
b003.PLANS = [(p[0], p[1], p[2], {'femme'}, p[4], DESC[p[0]]) if p[0] in DESC else p for p in b003.PLANS]

# ---------------------------------------------------------------- consignes des clés (Nano Banana Pro)
K_FEMME = (
    "2) the woman in this frame becomes OUR WOMAN, the woman of the reference photo: her exact face (green-blue eyes, light "
    "freckles, the same eyebrows, nose, lips, jaw and face shape, about 40 years old) and her blond hair pulled back in a high "
    "ponytail. ONLY her face and her hair change. She keeps exactly the original woman's position, size, pose, head angle, gaze "
    "direction, mouth opening and expression, and she keeps exactly the original's clothes (the same blue long-sleeve top), the "
    "same hands, the same watch and the same ring, exactly as in the first image. Where the original's long dark hair covered the "
    "background or her top, show what is naturally behind it (the room, her blue top). Where only part of her is visible, only "
    "that part changes; ")
K_BOUCHE = ("4) MOUTH: her lips are closed and relaxed, as just before she starts talking or just after she has finished her "
            "sentence; same head angle, gaze and expression otherwise; ")
K_REFS = (" The other attached images, in order after the first one, are: a photo of OUR WOMAN; a close crop of OUR WOMAN's face. "
          "Use them ONLY for her identity (face, eyes, skin, freckles, hair colour and ponytail); never copy their pose, head angle, "
          "expression, clothes, framing, light or background: the first image decides all of that. FACE: she has exactly the face of "
          "the reference photo. ")
K_ANCRE = (" The LAST attached image is another frame of this same shot, already edited: the woman in it must look EXACTLY the same "
           "here: the same face, the same blond ponytail, the same hair colour, only seen from this frame's camera angle, pose and "
           "expression. Copy nothing else from it: the framing, the drawings and the background come from the FIRST image. ")


def prompt_cle(k):
    pid, _, _, _, genre, _ = b003.plan_de(k)
    return (codex_cles.ENTETE + b003.K_DEBUT + K_FEMME + (K_BOUCHE if genre == 'parole' else '') + K_REFS
            + (K_ANCRE if k != ANCRE[pid] else '') + b003.K_FIN)


def refs_cle(k):
    pid = b003.plan_de(k)[0]
    return ([b003.CLES / f'orig-{k:04d}.png', MANNEQUIN, TETE_FEMME]
            + ([b003.CLES / f'cle-{ANCRE[pid]:04d}.png'] if k != ANCRE[pid] else []))


# ---------------------------------------------------------------- ressemblance (YuNet + SFace, modèles opencv_zoo)
_fr = {}


def empreinte(bgr):
    h, w = bgr.shape[:2]
    if 'rec' not in _fr: _fr['rec'] = cv2.FaceRecognizerSF.create(str(MODELES / 'sface.onnx'), '')
    det = cv2.FaceDetectorYN.create(str(MODELES / 'yunet.onnx'), '', (w, h), 0.6); det.setInputSize((w, h))
    _, faces = det.detect(bgr)
    if faces is None or not len(faces): return None, None
    f = max(faces, key=lambda r: r[2] * r[3])
    return _fr['rec'].feature(_fr['rec'].alignCrop(bgr, f)), f


def ressemblance(im):
    if 'ref' not in _fr: _fr['ref'] = empreinte(cv2.imread(str(MANNEQUIN)))[0]
    e, _ = empreinte(cv2.cvtColor(np.asarray(im.convert('RGB')), cv2.COLOR_RGB2BGR))
    return None if e is None else float(_fr['rec'].match(_fr['ref'], e, cv2.FaceRecognizerSF_FR_COSINE))


def preparer_tete():
    if TETE_FEMME.exists(): return
    bgr = cv2.imread(str(MANNEQUIN)); _, f = empreinte(bgr)
    x, y, w, h = [int(v) for v in f[:4]]; m = int(0.45 * max(w, h))
    crop = bgr[max(0, y - m):y + h + m, max(0, x - m):x + w + m]
    cv2.imwrite(str(TETE_FEMME), crop)


# ---------------------------------------------------------------- clés par Kie
def lancer_image(entree, quoi):
    with b003.VERROU:
        deja = b003.depense_cumulee()
        if deja + PRIX_CLE > b003.PLAFOND:
            raise SystemExit(f"REFUS budget : {deja:g} + {PRIX_CLE:g} > plafond {b003.PLAFOND:g}. Il faut le « oui » de Raji.")
        s = b002.solde()
        if s - PRIX_CLE < b003.SOLDE_PLANCHER: raise SystemExit(f'REFUS solde : {s:g}')
        rep = b002.api('https://api.kie.ai/api/v1/jobs/createTask', {'model': MODELE_CLE, 'input': entree})
        if rep.get('code') != 200: return None, f'REFUS kie {rep.get("code")} {rep.get("msg")}'
        t = rep['data']['taskId']
        b003.noter({'date': datetime.now().isoformat(timespec='seconds'), 'tache': t, 'quoi': quoi, 'modele': MODELE_CLE,
                    'estime': PRIX_CLE})
    b002.journaliser({'date': datetime.now().isoformat(timespec='seconds'), 'taskId': t, 'alias': MODELE_CLE, 'model': MODELE_CLE,
                      'type': 'image', 'prompt': entree.get('prompt'), 'cout_estime': PRIX_CLE, 'projet': b003.PROJET, 'plan': quoi})
    return t, None


def faire_cle(k, essais=2):
    pid = b003.plan_de(k)[0]
    cible = b003.CLES / f'cle-{k:04d}.png'
    cands = []
    for _ in range(essais):
        n = 1
        while (b003.CLES / f'cle-{k:04d}-candidat{n}.png').exists(): n += 1
        # 18/11, Raji : « utilise Codex pour générer les images » -> clés par Codex (gratuit), Kie seulement pour Grok.
        brut = b003.BRUTS / f'codex-{k:04d}.png'
        r = b003.codex(brut, prompt_cle(k), refs_cle(k))
        if not brut.exists():
            print(f'{k} ({pid}) essai {n} : {r}', flush=True)
            if 'limite' in r: break
            continue
        cand = b003.CLES / f'cle-{k:04d}-candidat{n}.png'
        im = Image.open(brut).convert('RGB').resize((b003.W, b003.H), Image.LANCZOS); im.save(cand)
        pire, fid, geo = b003.score(k, im); sim = ressemblance(im)
        ok = pire <= 2 and fid >= b003.SEUIL_FIDELITE
        cands.append((not ok, -(sim or 0), pire, cand))
        print(f'{k} ({pid}) essai {n} : {r} | écart {pire:.1f} | dessins {fid:.2f} | ressemblance {sim}', flush=True)
        if ok and (sim or 0) >= 0.5: break
    if not cands: return f'{k} ({pid}) : AUCUNE clé'
    best = min(cands)[3]
    if not cible.exists() or best.read_bytes() != cible.read_bytes():
        codex_cles.archiver(cible); cible.write_bytes(best.read_bytes())
    return f'{k} ({pid}) : gardée {best.name}'


def cles(choix, essais):
    preparer_tete()
    ids = sorted({k for c in (choix or PLANS_V4) for k in (b003.cles_plan(c) if c.startswith('S') else [int(c)])})
    manquantes = [k for k in ids if not (b003.CLES / f'orig-{k:04d}.png').exists()]
    if manquantes:
        for k, im in b003.images_source(manquantes).items(): im.save(b003.CLES / f'orig-{k:04d}.png')
    ancres = [k for k in ids if k in ANCRE.values()]
    for lot in (ancres, [k for k in ids if k not in ancres]):
        with ThreadPoolExecutor(PARALLELES) as ex:
            for l in ex.map(lambda k: faire_cle(k, essais), lot): print(l, flush=True)


_duree_b003 = b003.duree
b003.duree = lambda pid: 4 if pid == 'S03' else _duree_b003(pid)   # S03 : 57 images, 5 clés aux secondes entières (v3)


def verif():
    for p in PLANS_V4:
        ks = b003.cles_plan(p); TW, TH = 240, 427
        pl = Image.new('RGB', (TW * len(ks), TH * 2), 'white'); d = ImageDraw.Draw(pl)
        for j, k in enumerate(ks):
            pl.paste(Image.open(b003.CLES / f'orig-{k:04d}.png').resize((TW, TH)), (j * TW, 0))
            c = b003.CLES / f'cle-{k:04d}.png'
            if c.exists():
                im = Image.open(c).convert('RGB'); pl.paste(im.resize((TW, TH)), (j * TW, TH))
                pire, fid, _ = b003.score(k, im); sim = ressemblance(im)
                d.text((j * TW + 3, TH + 3), f'{k} ec {pire:.1f} des {fid:.2f} vis {sim if sim is None else round(sim, 2)}', fill='red')
            d.text((j * TW + 3, 3), str(k), fill='red')
        pl.save(W4 / f'cles-{p}.jpg', quality=88)
        print(p, 'clés', ks, 'durée', b003.duree(p), 's ->', W4 / f'cles-{p}.jpg')


# ---------------------------------------------------------------- Grok (Kie)
PAROLE_F = (" The glowing drawings stay exactly unchanged. She speaks French with natural, clearly articulated lip movements that "
            "match every syllable of her words; when she has finished her sentence she closes her mouth and keeps looking at the camera.")
PERSONNE_F = (" Same woman in every frame: same face with green-blue eyes and light freckles, same blond hair in a high ponytail, "
              "same blue long-sleeve top, same watch; a woman's hands with five fingers; her face keeps its shape while she moves, "
              "no morphing.")


def requete(pid):
    _, a, b, _, genre, desc = b003.plan(pid)
    prompt = desc + b003.INTRO + (PAROLE_F if genre == 'parole' else b003.GENRE[genre]) + PERSONNE_F + b003.FIN
    if pid in b003.REPLIQUES:
        prompt += (f' She says in French, in a warm, natural, conversational female voice, exactly these words and nothing else: '
                   f'"{b003.REPLIQUES[pid]}" Only her voice: no music, no other sound.')
    return b003.cles_plan(pid), b003.duree(pid), prompt


b003.requete = requete   # b003.tirer lit b003.requete : clés, durée, prompt de la femme


def assembler():
    neuf = {}
    for p in PLANS_V4:
        if (b003.CLIPS / f'{p}-plan.mp4').exists():
            a, ims = b003.images_plan(p)
            with av.open(str(b003.CLIPS / f'{p}-plan.mp4')) as c:   # dernière image = celle de Grok (leçon B008)
                for f in c.decode(video=0): der = f
            ims[-1] = der.to_image().convert('RGB').resize((b003.W, b003.H), Image.LANCZOS)
            neuf.update({a + i: im for i, im in enumerate(ims)})
    tmp = W4 / 'video.mp4'
    with av.open(str(BASE)) as c, av.open(str(tmp), 'w') as out:
        st = out.add_stream('libx264', rate=b003.FPS); st.width, st.height, st.pix_fmt = b003.W, b003.H, 'yuv420p'; st.options = {'crf': '18'}
        for i, f in enumerate(c.decode(video=0)):
            im = neuf.get(i) or f.to_image().convert('RGB').resize((b003.W, b003.H), Image.LANCZOS)
            for q in st.encode(av.VideoFrame.from_image(im.convert('RGB'))): out.mux(q)
        for q in st.encode(): out.mux(q)
    codex_cles.archiver(SORTIE); tmp.replace(SORTIE)
    print('vidéo :', SORTIE, '| plans refaits :', [p for p in PLANS_V4 if (b003.CLIPS / f'{p}-plan.mp4').exists()])


def comparaison():
    cible = ICI / 'B003-comparaison-finale-v4.mp4'
    codex_cles.archiver(cible)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(b003.SOURCE), '-i', str(SORTIE), '-filter_complex',
                    '[0:v]scale=720:1280,setsar=1,fps=30[a];[1:v]scale=720:1280,setsar=1[b];[a][b]hstack=inputs=2[v]',
                    '-map', '[v]', '-map', '0:a?', '-c:v', 'libx264', '-crf', '20', '-pix_fmt', 'yuv420p', '-c:a', 'aac',
                    '-shortest', str(cible)], check=True)
    print('comparaison :', cible)


if __name__ == '__main__':
    for d in (b003.CLES, b003.CLIPS, b003.VERIF, b003.BRUTS): d.mkdir(parents=True, exist_ok=True)
    args = sys.argv[1:]
    essais = 2
    if '--essais' in args:
        j = args.index('--essais'); essais = int(args[j + 1]); del args[j:j + 2]
    cmd, reste = (args[0] if args else ''), args[1:]
    if cmd == 'cles': cles(reste, essais)
    elif cmd == 'verif': verif()
    elif cmd == 'grok':
        with ThreadPoolExecutor(3) as ex:
            for l in ex.map(b003.tirer, reste or PLANS_V4): print(l, flush=True)
        print('dépense v4 :', b003.depense_cumulee(), '/', b003.PLAFOND)
    elif cmd == 'dry':
        for p in reste or PLANS_V4: print(b003.tirer(p, True))
    elif cmd == 'prompt':
        k = int(reste[0]); print(prompt_cle(k)); print([str(x) for x in refs_cle(k)])
    elif cmd == 'tete': preparer_tete(); print(TETE_FEMME)
    elif cmd == 'assembler': assembler()
    elif cmd == 'comparaison': comparaison()
    else: print(__doc__)
