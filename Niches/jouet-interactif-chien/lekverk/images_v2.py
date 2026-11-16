"""Galerie v2 de l'ardoise (16/11) : nos mannequins à la place des personnes de la v1, demande de Raji.
- plus aucune femme ni fille : la fille devient NOTRE PETIT GARÇON (blond, celui de B001 v3 / B002, « le bébé »),
  la femme devient NOTRE HOMME (homme B des créas B003-B005) ;
- slide 7 (produit seul) : canapé d'une autre couleur ; slide 9 : les mots anglais (« Foot », « cocooning ») en français.
Base de chaque retouche = NOTRE image v1 (images/produit/), pas celle du concurrent : textes déjà en français, cadrage gardé.
Usage : python images_v2.py [g02 ...]   (sans id : toutes celles qui manquent ; 3 en parallèle)
Sorties : images/v2/brut/<id>.png (+ .log), puis images/v2/produit/ardoise-lumineuse-NN.jpg (JPEG 1254 px)."""
import os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from PIL import Image

ICI = Path(__file__).resolve().parent
RACINE = ICI.parents[2]
V1, V2 = ICI / 'images' / 'produit', ICI / 'images' / 'v2'
BRUT, BRIEFS, PROD = V2 / 'brut', V2 / 'briefs', V2 / 'produit'
VIDEOS = ICI.parent / 'videos'
GARCON = VIDEOS / 'B002-ardoise' / '_travail' / 'cles' / 'ancre-tete.png'            # « notre mannequin modèle »
HOMME = [VIDEOS / 'B004-ardoise' / '_travail' / 'mannequins' / 'tete-homme-P11-360.png',  # visage validé par Raji (B004, 16/11)
         VIDEOS / 'B003-ardoise' / '_travail' / 'mannequins' / 'homme-B.png']
CODEX = os.environ.get('CODEX_BIN', str(Path.home() / 'AppData/Local/OpenAI/Codex/bin/f71a721e0e6193a9/codex.exe'))

ENTETE = ("Image 1 is the photo to edit. Return the same photo with only the change described below. "
          "PRESERVE EXACTLY: the square 1:1 framing, the camera angle, the lighting and colour grading, the room, the furniture, "
          "the props and their places, the transparent acrylic LED drawing board (clear sheet, warm LED strip along the bottom edge, "
          "white stand), every glowing drawing on it, every marker, and every word already written in the photo, letter for letter. "
          "Photorealistic, natural, high detail. No logo, no brand name and no watermark anywhere. ")
P_GARCON = ("OUR LITTLE BOY is the child in image 2: about 4 years old, short golden-blond hair with exactly the cut and colour of image 2, "
            "fair skin with light freckles, the same face as image 2. ")
P_HOMME = ("OUR MAN is the man in images 3 and 4: about 45 years old, short dark-brown hair greying at the temples, short stubble beard, "
           "fair skin, the same face as images 3 and 4. ")

JOBS = {
    'g02': ('g', "CHANGE: the little girl becomes OUR LITTLE BOY, in the same place, same pose, same hand drawing on the board, "
                 "same cream sweater and green corduroy overalls, his short blond hair instead of the bun. "
                 "The right-hand beige column keeps its four round icons and its captions in the same bold dark-green capitals, "
                 "exactly: \"STIMULE LA CRÉATIVITÉ\", \"RÉUTILISABLE\", \"JEU SANS ÉCRAN\", \"12 FEUTRES INCLUS\"."),
    'g03': ('g', "CHANGE: the girl becomes OUR LITTLE BOY, same pose, same smile, same hand holding the marker on the glowing cat. "
                 "He wears a plain light-blue knit sweater instead of the lilac one, and nothing in his hair."),
    'g04': ('h', "CHANGE: the woman becomes OUR MAN, same place on the same sofa, same pose: he smiles at the camera, holds the lit "
                 "board in one hand and the same fan of markers in the other. He wears a plain navy-blue knit sweater."),
    'g05': ('g', "CHANGE: the boy becomes OUR LITTLE BOY, same pose, drawing the same glowing green dinosaur on the board lying flat "
                 "on the table, same plain navy fleece with no logo."),
    'g06': ('gh', "CHANGE: the mother becomes OUR MAN and the daughter becomes OUR LITTLE BOY, same places and same poses: the boy draws "
                  "on the board with a marker, the man leans in beside him, smiling and pointing at the drawing. The man wears a plain "
                  "grey knit sweater, the boy a plain cream knit sweater. Nothing remains of the woman or the girl, even at the edges."),
    'g07': ('', "CHANGE ONLY the colour of the sofa in the background: it is now upholstered in deep sage-green fabric instead of beige, "
                "same shape, same folds, same cream cushions and throw on it. Nothing else moves or changes."),
    'g08': ('', "CHANGE ONLY the two hands: they become the hands of a young boy with fair skin, in exactly the same positions, coming "
                "out of the same Nordic knit sleeves, one hand holding the same white marker. The lettering stays exactly "
                "\"JOYEUX NOËL\"."),
    'g09': ('', "CHANGE ONLY two handwritten entries on the board, same neon handwriting, same colours, same places: "
                "\"Foot 17h00\" becomes \"Piscine 17h00\" and \"Soirée cocooning ♡\" becomes \"Soirée pyjama ♡\". "
                "Every other word stays exactly: \"MA SEMAINE ♡\", \"LUNDI :\", \"MARDI : Devoir de maths\", \"MERCREDI : Dîner chez mamie\", "
                "\"JEUDI : Dentiste 15h30\", \"VENDREDI :\", \"Pense à sourire\", and on the notebook \"Liste de courses :\", "
                "\"Lait\", \"Pain\", \"Fruits\", \"Œufs\". The ticks and boxes stay where they are."),
}

def refs_et_texte(cle):
    qui, consigne = JOBS[cle]
    refs, texte = [V1 / f'ardoise-lumineuse-{int(cle[1:]):02d}.jpg'], ENTETE
    if 'g' in qui: refs.append(GARCON); texte += P_GARCON
    if 'h' in qui:
        refs += HOMME
        # numéros d'image du prompt alignés sur l'ordre réel des pièces jointes
        texte += P_HOMME if 'g' in qui else P_HOMME.replace('images 3 and 4', 'images 2 and 3')
    return refs, texte + consigne

def generer(cle, essai=''):
    refs, texte = refs_et_texte(cle)
    sortie = BRUT / f'{cle}{essai}.png'
    if sortie.exists(): return f'{cle}{essai} : déjà là'
    brief = BRIEFS / f'{cle}{essai}.txt'
    brief.write_text(texte, encoding='utf-8')
    r = subprocess.run(['bash', str(RACINE / '_Scripts/codex_image_cli.sh'), str(sortie), str(brief), *map(str, refs)],
                       env=dict(os.environ, CODEX_BIN=CODEX), capture_output=True, text=True, encoding='utf-8', errors='replace')
    return f"{cle}{essai} : {'OK' if sortie.exists() else 'ÉCHEC'} {(r.stdout + r.stderr).strip()[-300:]}"

def jpeg(cle, source=None):
    """PNG Codex -> JPEG 1254 px de la galerie (même taille que la v1)."""
    PROD.mkdir(parents=True, exist_ok=True)
    im = Image.open(source or BRUT / f'{cle}.png').convert('RGB').resize((1254, 1254), Image.LANCZOS)
    cible = PROD / f'ardoise-lumineuse-{int(cle[1:]):02d}.jpg'
    im.save(cible, quality=88, optimize=True, progressive=True)
    return cible

if __name__ == '__main__':
    for d in (BRUT, BRIEFS): d.mkdir(parents=True, exist_ok=True)
    assert GARCON.exists() and all(h.exists() for h in HOMME), 'références des mannequins introuvables'
    args = sys.argv[1:]
    essai = ''
    if args and args[0].startswith('--essai='): essai = '-' + args.pop(0).split('=', 1)[1]
    cles = args or list(JOBS)
    with ThreadPoolExecutor(3) as ex:
        for ligne in ex.map(lambda c: generer(c, essai), cles): print(ligne, flush=True)
