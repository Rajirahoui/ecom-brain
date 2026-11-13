"""Images du clone lekverk (13/11) : une image Codex par photo du concurrent, l'image du concurrent en référence.
Consigne de Raji du 13/11 : « change juste la couleur des humains », il refera toutes les photos ensuite.
Usage : python images.py [id ...]   (sans id : toutes celles qui manquent ; 4 en parallèle au plus)
Sorties : lekverk/images/brut/<id>.png (PNG Codex), journal <id>.png.log à côté."""
import os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ICI = Path(__file__).resolve().parent
RACINE = ICI.parents[2]
REFS, BRUT, BRIEFS = ICI / 'refs', ICI / 'images' / 'brut', ICI / 'images' / 'briefs'
CODEX = os.environ.get('CODEX_BIN', str(Path.home() / 'AppData/Local/OpenAI/Codex/bin/f71a721e0e6193a9/codex.exe'))

COMMUN = ("Recreate the attached reference photo as faithfully as possible: same square 1:1 framing, same camera angle, "
          "same lighting and colour grading, same room, same furniture and props in the same places, same poses, gestures, "
          "expressions and clothes. The product is the same transparent acrylic LED drawing board (thin clear acrylic sheet, "
          "warm LED strip along the bottom edge, white plastic stand) with the same coloured drawings glowing on it, and the "
          "same set of felt-tip markers. Photorealistic, natural, high detail. No logo, no brand name and no watermark anywhere "
          "(if a logo appears on clothing or packaging in the reference, leave that area plain). ")

JOBS = {
    'g01': ('ref-01.png', "There are no people in this photo: keep everything identical (board, mountain and cabin drawing, sun, "
                          "LED base, 12 markers, grey microfiber cloth, beige background)."),
    'g02': ('ref-02.png', "Only change: the little girl now has medium-brown skin and dark brown curly hair tied in the same bun. "
                          "Keep the right-hand beige column with its four round icons in the same layout and style, but the captions "
                          "must read exactly, in French, in the same bold dark-green capitals: \"STIMULE LA CRÉATIVITÉ\", "
                          "\"RÉUTILISABLE\", \"JEU SANS ÉCRAN\", \"12 FEUTRES INCLUS\". No other text."),
    'g03': ('ref-03.png', "Only change: the girl now has dark brown skin and black hair in two braids, with the same pink hair clip "
                          "and the same lilac sweater. She draws the same glowing cat and heart."),
    'g04': ('ref-04.png', "Only change: the woman now has olive North-African skin and long dark brown wavy hair. Same green knit "
                          "sweater, same smile, she holds the same lit board and the same fan of markers."),
    'g05': ('ref-05.png', "Only change: the boy now has deep brown skin and short black curly hair. Same navy fleece but with no logo "
                          "or text on it. He draws the same glowing green dinosaur, trees and sun on the board lying flat on the table."),
    'g06': ('ref-06.png', "Only change: the mother and the daughter now both have light-brown skin and dark brown hair (same hairstyles). "
                          "Same clothes, same glowing bear, flower and heart drawings, same markers on the table."),
    'g07': ('ref-07.png', "There are no people in this photo: keep everything identical (empty lit board on its stand, grey cloth, "
                          "coiled white USB cable, row of 12 markers, living room background)."),
    'g08': ('ref-08.png', "Only change: the hands now have brown skin. The big glowing lettering on the board must read exactly "
                          "\"JOYEUX NOËL\" (instead of the Norwegian text), in the same red, orange and green neon style, with the same "
                          "stars, snowflakes, trees and red cabin. No other text."),
    'g09': ('ref-09.png', "There are no people in this photo. Translate every handwritten word into French, same neon handwriting "
                          "and colours, same layout. The board title reads \"MA SEMAINE ♡\". The five lines read exactly: "
                          "\"LUNDI : Foot 17h00\" ✓, \"MARDI : Devoir de maths\" ☐, \"MERCREDI : Dîner chez mamie\" ✓, "
                          "\"JEUDI : Dentiste 15h30\" ☐, \"VENDREDI : Soirée cocooning ♡\" ✓. The small note at the right reads "
                          "\"Pense à sourire\". The notebook in the foreground reads \"Liste de courses :\" then \"- Lait\", \"- Pain\", "
                          "\"- Fruits\", \"- Œufs\". The book spine shows no readable text."),
    's_dessin': ('ref-gif-image49.png', "This is a close-up of a hand drawing on the lit board with a white marker. Only change: the "
                          "hand now has fair, light pink skin with short natural nails. Keep the same glowing yellow-orange sun, "
                          "purple flower with peach petals and green leaves, same grey marble table and light streak."),
    's_noel': ('ref-noel.png', "There are no people in this photo. The big glowing lettering on the board must read exactly "
                          "\"JOYEUX NOËL\" (instead of the Norwegian text), same colourful neon style, same snowman, trees, mountains, "
                          "lake, red cabin, stars and heart, same Christmas living-room background and the same soft white vignette "
                          "around the edges. No other text."),
}

def generer(cle):
    ref, consigne = JOBS[cle]
    sortie = BRUT / f'{cle}.png'
    if sortie.exists(): return f'{cle} : déjà là'
    brief = BRIEFS / f'{cle}.txt'
    brief.write_text(COMMUN + consigne, encoding='utf-8')
    r = subprocess.run(['bash', str(RACINE / '_Scripts/codex_image_cli.sh'), str(sortie), str(brief), str(REFS / ref)],
                       env=dict(os.environ, CODEX_BIN=CODEX), capture_output=True, text=True, encoding='utf-8', errors='replace')
    return f"{cle} : {'OK' if sortie.exists() else 'ÉCHEC'} {(r.stdout + r.stderr).strip()[-300:]}"

if __name__ == '__main__':
    BRUT.mkdir(parents=True, exist_ok=True); BRIEFS.mkdir(parents=True, exist_ok=True)
    cles = sys.argv[1:] or list(JOBS)
    with ThreadPoolExecutor(4) as ex:
        for ligne in ex.map(generer, cles): print(ligne, flush=True)
