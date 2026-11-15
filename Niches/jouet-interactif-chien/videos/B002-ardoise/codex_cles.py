"""Clés B002 par Codex (gratuit, abonnement ChatGPT) au lieu de Nano Banana Edit (Kie, 4 cr).
Décision du 14/11 : Nano Banana gardait les cheveux clairs de l'enfant réel à contre-jour (404, 492, 551, deux essais) ;
le test Codex de la clé 404 a donné le bon enfant (cheveux très foncés, visage de l'ancre), même cadrage, doigt flou gardé.
Mêmes consignes que b002.py (prompt_cle + P_REF_ENFANT), mêmes images de référence. Sortie recadrée en 720 x 1280.
Un essai précédent n'est jamais effacé : cle-XXXX.png est renommée cle-XXXX-eN.png avant d'écrire la nouvelle.
Une même clé n'est jamais mélangée : un plan est fait entièrement par Codex ou entièrement par Kie.
  python codex_cles.py 404 433 P12 P04 ...   (ids de clés ou plans)   [--paralleles 3]
Exécutable Codex : variable CODEX_BIN, sinon le chemin Windows ci-dessous."""
import os, subprocess, sys, threading
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from PIL import Image

import b002

ICI = Path(__file__).resolve().parent
CODEX = os.environ.get('CODEX_BIN', str(Path.home() / 'AppData/Local/OpenAI/Codex/bin/f71a721e0e6193a9/codex.exe'))
SCRIPT = ICI.parents[3] / '_Scripts' / 'codex_image_cli.sh'
BRUTS = b002.T / 'codex'
# Deux comptes ChatGPT (14/11 23h) : compte 1 = ~/.codex (défaut), compte 2 = ~/.codex-compte2. Quand un compte renvoie
# « usage limit », on passe au suivant pour toute la suite du lot.
COMPTES = [None, str(Path.home() / '.codex-compte2')]
_compte = {'i': 0}; _verrou = threading.Lock()
ENTETE = ("The result must be a vertical 9:16 photo with exactly the same framing as the first attached image (a frame of a "
          "720x1280 phone video): same camera position, same crop, same sizes and positions of everything. ")


def archiver(p):
    if not p.exists(): return
    n = 1
    while p.with_name(f'{p.stem}-e{n}{p.suffix}').exists(): n += 1
    p.rename(p.with_name(f'{p.stem}-e{n}{p.suffix}'))


def faire(i):
    pid, genre = b002.plan_de(i)[0], b002.plan_de(i)[3]
    orig = b002.CLES / f'orig-{i:04d}.png'
    refs = [orig]
    prompt = ENTETE + b002.prompt_cle(i)
    if genre == 'enfant' and (b002.CLES / 'ancre-tete.png').exists():   # 15/11 : visage blond figé, recopié par toutes les clés (ancre comprise)
        prompt += b002.P_REF_ENFANT; refs.append(b002.CLES / 'ancre-tete.png')
    if pid == 'P24' and i != 1195:   # même lettrage français sur les deux clés de P24 (sinon Grok fait fondre les lettres)
        refs.append(b002.CLES / 'cle-1195.png')
        prompt += (" The SECOND attached image is the first frame of the same shot with the final French lettering: copy its "
                   "three lines 'ARDOISE', 'LUMINEUSE', '7 COULEURS' exactly, same letter shapes, colours, sizes and positions; use it "
                   "ONLY for the lettering, the first image decides everything else (hand, markers, wavy lines, framing).")
    ref_prod = getattr(b002, 'PRODUIT_REF', {}).get(pid)
    ref_fond = getattr(b002, 'FOND_REF', {}).get(pid)
    if ref_prod and i != ref_prod:   # 15/11 : produit identique sur toutes les clés du plan (clé modèle)
        refs.append(b002.CLES / f'cle-{ref_prod:04d}.png')
        prompt += (" The LAST attached image is the MASTER frame of this same shot. Copy from it, exactly and unchanged, the clear "
                   "LED drawing board (its outline, size, thickness and position in the frame), its stand (same legs, same angles, same "
                   "shape), the LED base, the table, the markers lying on the table and the whole background: pixel-identical "
                   "geometry, same camera position. From the FIRST image take ONLY the adult hand, the marker it holds and the glowing "
                   "drawing on the board, placed on the board exactly where they are on the board in the first image.")
    elif getattr(b002, 'FOND_IMAGE', {}).get(pid):   # 15/11 : fond figé dans un fichier, valable aussi pour la clé modèle
        refs.append(b002.CLES / b002.FOND_IMAGE[pid])
        prompt += (" The LAST attached image is another frame of this same shot with the final plain neutral background: copy its "
                   "background (wall colour, door-frame upright, skirting board, carpet, light) exactly; use it ONLY for the "
                   "background, never for the boy, his hair or his pose.")
    elif ref_fond and i != ref_fond:   # même fond neutre sur toutes les clés du plan
        refs.append(b002.CLES / f'cle-{ref_fond:04d}.png')
        prompt += (" The LAST attached image is another frame of this same shot with the final plain neutral background: copy its "
                   "background (wall colour, light, empty surfaces) exactly; use it ONLY for the background.")
    BRUTS.mkdir(parents=True, exist_ok=True)
    brief, brut = BRUTS / f'brief-{i:04d}.txt', BRUTS / f'codex-{i:04d}.png'
    brief.write_text(prompt, encoding='utf-8')
    archiver(brut)
    while True:
        with _verrou: k = _compte['i']
        if k >= len(COMPTES): return f'{i} ({pid}) : ÉCHEC tous les comptes ChatGPT sont à leur limite'
        env = dict(os.environ, CODEX_BIN=CODEX)
        if COMPTES[k]: env['CODEX_HOME'] = COMPTES[k]
        else: env.pop('CODEX_HOME', None)
        r = subprocess.run(['bash', str(SCRIPT), str(brut), str(brief)] + [str(x) for x in refs],
                           env=env, capture_output=True, text=True, encoding='utf-8', errors='replace')
        if brut.exists(): break
        journal = Path(str(brut) + '.log')
        limite = journal.exists() and 'usage limit' in journal.read_text(encoding='utf-8', errors='replace')
        if not limite: return f'{i} ({pid}) : ÉCHEC {(r.stdout + r.stderr).strip()[-200:]}'
        with _verrou:
            if _compte['i'] == k: _compte['i'] = k + 1; print(f'compte {k + 1} à sa limite, passage au compte {k + 2}', flush=True)
    sortie = b002.CLES / f'cle-{i:04d}.png'
    archiver(sortie)
    Image.open(brut).convert('RGB').resize((b002.W, b002.H), Image.LANCZOS).save(sortie)
    return f'{i} ({pid}) : OK Codex (compte {k + 1})'


if __name__ == '__main__':
    args = sys.argv[1:]
    par = 3
    if '--paralleles' in args:
        j = args.index('--paralleles'); par = int(args[j + 1]); del args[j:j + 2]
    plans = {p[0]: (p[1], p[2]) for p in b002.PLANS}
    ids = []
    for a in args:
        if a in plans: ids += [k for k in b002.toutes_cles() if plans[a][0] <= k <= plans[a][1]]
        else: ids.append(int(a))
    ids = sorted(set(ids))
    if not ids: print(__doc__); sys.exit(0)
    with ThreadPoolExecutor(par) as ex:
        for ligne in ex.map(faire, ids): print(ligne, flush=True)
