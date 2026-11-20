"""Galerie v3 de l'ardoise (20/11) : le carrousel du concurrent avec NOS mannequins, demande de Raji.
- garçon -> notre petit garçon blond (déjà fait en v2 : slides 2, 3, 5, gardées telles quelles) ;
- femme avec une fille (slide 6) -> la femme = NOTRE FEMME (mannequin A des créas), la fille -> notre petit garçon
  (consigne Tildane du 18/11 toujours valable : enfants = garçons blancs) ;
- l'homme B de la v2 (slides 4 et 6) -> notre femme A.
Base de chaque retouche = la photo DU CONCURRENT (refs/ref-0N.png) : pose, vêtements, expression et lumière de la source,
la femme se crée dans la vraie scène (mémoire creas-femme-realiste-dans-la-scene).
Usage : python images_v3.py [g04 g06] [--essai=N]   (sans id : toutes ; 2 en parallèle ; bascule de compte Codex au quota)
Sorties : images/v3/brut/<id>.png (+ .log), images/v3/produit/ardoise-lumineuse-NN.jpg (JPEG 1254 px) via jpeg()."""
import os, subprocess, sys, threading
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from PIL import Image

ICI = Path(__file__).resolve().parent
RACINE = ICI.parents[2]
REFS, V3 = ICI / 'refs', ICI / 'images' / 'v3'
BRUT, BRIEFS, PROD = V3 / 'brut', V3 / 'briefs', V3 / 'produit'
VIDEOS = ICI.parent / 'videos'
GARCON = VIDEOS / 'B002-ardoise' / '_travail' / 'cles' / 'ancre-tete.png'                      # notre petit garçon blond
FEMME = [VIDEOS / 'B003-ardoise' / '_travail' / 'ziad-femme' / 'v2' / 'mannequin' / 'tete-A.png',   # mannequin A (Raji 20/11)
         VIDEOS / 'B004-ardoise' / '_travail' / 'femme' / 'ancre-tete.png']                       # femme de la créa 4, validée
CODEX = os.environ.get('CODEX_BIN', str(Path.home() / 'AppData/Local/OpenAI/Codex/bin/f71a721e0e6193a9/codex.exe'))
COMPTES = [None, str(Path.home() / '.codex-compte2')]
_compte = {'i': 0}; _verrou = threading.Lock()

ENTETE = ("Image 1 is the photo to edit. Return the same photo with only the change described below. "
          "PRESERVE EXACTLY: the square 1:1 framing, the camera angle, the lighting and colour grading, the room, the furniture, "
          "the props and their places, the transparent acrylic LED drawing board (clear sheet, warm LED strip along the bottom edge, "
          "white stand), every glowing drawing on it, every marker, the poses, gestures and clothes. "
          "Photorealistic, natural, high detail. No logo, no brand name, no text and no watermark anywhere. ")
P_FEMME = ("OUR WOMAN is the woman in images {a} and {b}: about 45 years old, dark-blonde hair pulled back in a loose, slightly "
           "messy ponytail with a few loose strands around the face (never long loose hair), blue-grey eyes, fair skin, small "
           "pearl stud earrings, the same face as images {a} and {b}. She is an ordinary real mother, not a model: visible pores, "
           "fine lines around the eyes, light under-eye shadows, very little make-up, slightly asymmetric features. Her face, skin "
           "and hair get exactly the same window light, colour temperature, shadows, grain and softness as the rest of image 1, "
           "so she looks photographed in this room, never pasted in. ")
P_GARCON = ("OUR LITTLE BOY is the child in image {c}: about 4 years old, short golden-blond hair with exactly the cut and colour "
            "of image {c}, fair skin with light freckles, the same face as image {c}. ")

JOBS = {
    'g04': ('ref-04.png', 'f', "CHANGE ONLY the woman: she becomes OUR WOMAN, in the same place on the same sofa, same pose, same "
            "warm open smile at the camera, holding the same lit board in one hand and the same fan of markers in the other, same "
            "moss-green chunky knit sweater, same cream trousers, same ring. Only her face and hair change."),
    'g06': ('ref-06.png', 'fg', "CHANGE ONLY the two people: the mother becomes OUR WOMAN and the little girl becomes OUR LITTLE "
            "BOY, same places, same poses and same expressions: the boy draws on the board with the marker, the woman leans in "
            "beside him, smiling, pointing at the drawing. The woman keeps the same oatmeal knit sweater. The boy wears a plain "
            "cream knit sweater instead of the floral top, with his short blond hair instead of the girl's long hair. Nothing "
            "remains of the girl, even at the edges. The glowing bear, flower and heart drawings stay exactly the same."),
}

# 20/11 (Raji) : « si le concurrent a une fille, tu mets une fille » -> NOTRE fille, créée dans la photo 3 du concurrent
# (face caméra), 3 propositions ; Raji choisit, puis la même fille va sur les slides 2, 3 et 6.
P_PROP = ("CHANGE ONLY the girl: she becomes a different little girl, OUR GIRL, about 5 years old, fair skin, an ordinary real "
          "child photographed at home, not a child model: natural skin texture, slightly rosy cheeks, a few flyaway baby hairs, "
          "natural unstyled hair, no make-up. Same place, same pose, same happy smile, same hand holding the marker on the glowing "
          "cat, same lilac sweater. Her face and hair get exactly the same window light, colour temperature, shadows, grain and "
          "softness as the rest of image 1. She must clearly be a different child from the one in image 1: different face shape, "
          "eyes, nose and hair. Her look: ")
FILLE_PROPS = {
    'A': "dark-blonde straight hair falling just past the shoulders, held back on one side with a small pink clip, blue-grey "
         "eyes, a few light freckles on the nose.",
    'B': "light-brown hair in two loose low braids with a short straight fringe, hazel-green eyes, a slightly round face.",
    'C': "honey-blonde wavy shoulder-length hair, half tied up in a small top-knot, blue eyes, a small gap between her front teeth.",
}
for _k, _v in FILLE_PROPS.items(): JOBS[f'fille-{_k}'] = ('ref-03.png', '', P_PROP + _v)


def refs_et_texte(cle):
    ref, qui, consigne = JOBS[cle]
    refs, texte = [REFS / ref], ENTETE
    if 'f' in qui:
        refs += FEMME; texte += P_FEMME.format(a=2, b=3)
    if 'g' in qui:
        refs.append(GARCON); texte += P_GARCON.format(c=len(refs))
    return refs, texte + consigne


def generer(cle, essai=''):
    refs, texte = refs_et_texte(cle)
    sortie = BRUT / f'{cle}{essai}.png'
    if sortie.exists(): return f'{cle}{essai} : déjà là'
    brief = BRIEFS / f'{cle}{essai}.txt'
    brief.write_text(texte, encoding='utf-8')
    while True:
        with _verrou: i = _compte['i']
        if i >= len(COMPTES): return f'{cle}{essai} : ÉCHEC, tous les comptes Codex sont au quota'
        env = dict(os.environ, CODEX_BIN=CODEX)
        if COMPTES[i]: env['CODEX_HOME'] = COMPTES[i]
        else: env.pop('CODEX_HOME', None)
        r = subprocess.run(['bash', str(RACINE / '_Scripts/codex_image_cli.sh'), str(sortie), str(brief), *map(str, refs)],
                           env=env, capture_output=True, text=True, encoding='utf-8', errors='replace')
        sortie_txt = (r.stdout + r.stderr)
        journal = sortie.with_name(sortie.name + '.log')
        if journal.exists(): sortie_txt += journal.read_text(encoding='utf-8', errors='replace')
        if sortie.exists(): return f'{cle}{essai} : OK (compte {i + 1})'
        if 'usage limit' in sortie_txt.lower():
            with _verrou:
                if _compte['i'] == i: _compte['i'] = i + 1
            continue
        return f"{cle}{essai} : ÉCHEC (compte {i + 1}) {sortie_txt.strip()[-300:]}"


def jpeg(cle, source=None):
    """PNG Codex -> JPEG 1254 px de la galerie (même taille que v1 et v2)."""
    PROD.mkdir(parents=True, exist_ok=True)
    im = Image.open(source or BRUT / f'{cle}.png').convert('RGB').resize((1254, 1254), Image.LANCZOS)
    cible = PROD / f'ardoise-lumineuse-{int(cle[1:]):02d}.jpg'
    im.save(cible, quality=88, optimize=True, progressive=True)
    return cible


if __name__ == '__main__':
    for d in (BRUT, BRIEFS): d.mkdir(parents=True, exist_ok=True)
    assert GARCON.exists() and all(f.exists() for f in FEMME), 'références des mannequins introuvables'
    args = sys.argv[1:]
    essai = ''
    if args and args[0].startswith('--essai='): essai = '-' + args.pop(0).split('=', 1)[1]
    cles = args or list(JOBS)
    with ThreadPoolExecutor(3) as ex:
        for ligne in ex.map(lambda c: generer(c, essai), cles): print(ligne, flush=True)
