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
  python b002.py apercu P04 [P14]     source | B002 côte à côte pour un plan, à regarder avant les autres tirages (gratuit)
  python b002.py assembler            tdn-B002-ardoise.mp4 + contrôles (gratuit) ; --mode proche|fondu (défaut fondu)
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

PLAFOND = 665.0  # 15/11 après-midi : 620 -> 665 sur le choix écrit de Raji « +45 crédits » (cheveux de P12, deux essais Grok). Avant : 15/11 nuit : 560 -> 620 sur l'autorisation écrite de Raji (« gaspille les crédits, je t'y autorise, fais juste la scène du bébé ») : réservé à P12. Avant : 560 (corrections produit + garçon). Ancien commentaire :          # crédits, toute la créa (clés + Grok + reprises). Relevé à 545 sur le « oui » écrit de Raji (14/11, 1A).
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
# Descriptions corrigées par omar le 14/11 (geste réel, objet colorié, sens du trait, entrées et sorties de main).
PLANS = [
    ('P01', 0, 34, 'fixe', "High-angle handheld phone shot of a white table: one adult hand at the bottom right holds the bottom corner of a printed black-and-white cartoon colouring sheet and slides it up under a clear acrylic drawing board; the board is switched off, no glow. Colourful markers lie at the top left, a white wooden planter box with green plants at the top left and two stacked books at the top right."),
    ('P02', 35, 69, 'fixe', "A clear acrylic LED drawing board lies on a white table, its edges glowing warm white, a black-and-white cartoon colouring sheet under it; an adult hand coming from the bottom left holds a handful of colourful markers in its open palm, tips them onto the board and pulls out of the frame at the bottom left; books at the top."),
    ('P03', 70, 140, 'dessin', "Close-up of the clear LED drawing board lying flat over the colouring sheet, with two glowing neon cartoon characters already drawn: a yellow sponge character with blue trousers on the left and a star character outlined in pale pink with purple shorts on the right; between them, an adult hand coming from the right holds a white marker with an orange cap and colours the small cup they share in glowing orange with small hatching strokes; unlit grey line drawings above, markers at the top, orange LED dots along the bottom edge."),
    ('P04', 141, 171, 'dessin', "Extreme close-up of the clear board over a black line drawing of an old bus; a white marker with a blue tip enters diagonally from the right, held by a hand that stays almost out of frame (only a fingertip at the right edge), and traces a glowing blue line upwards along the front edge of the bus on the left; a small round orange light reflection in the middle."),
    ('P05', 172, 222, 'dessin', "Close-up of the clear board over a black line drawing of a bus; an adult hand at the top right holds a white marker with a blue tip almost vertically and traces a glowing blue line along the bottom edge of the bus from left to right; a short glowing blue line already at the top left; the edge of the paper and a wooden floor at the bottom."),
    ('P06', 223, 256, 'dessin', "Close-up of the bus line drawing under the clear board; a white marker with a blue tip, entering from the bottom right, continues the glowing blue line along the bottom edge of the bus to the right, then leaves the frame at the right, so that at the end no marker and no hand are visible; a small orange light at the left and a big round warm orange light reflection near the bottom; wooden floor below."),
    ('P07', 257, 281, 'dessin', "Close-up from above of the bus line drawing under the clear board, its roof and bottom already outlined in glowing blue; an adult hand at the top holds the marker vertically and continues the glowing blue line along the top of the bus towards the left; wooden floor at the bottom left."),
    ('P08', 282, 318, 'dessin', "Close-up of a hot air balloon line drawing under the clear board, the left side of the balloon already outlined in glowing yellow; an adult hand at the top holds a white marker with a yellow tip vertically and traces the right side of the balloon downwards in glowing neon yellow; a glowing blue line at the bottom."),
    ('P09', 319, 342, 'dessin', "Close-up of the lower part of the hot air balloon, outlined in glowing yellow, over the gondola and a small plane drawing under the clear board; an adult hand at the right edge holds a white marker diagonally and traces a glowing yellow line straight down along one of the balloon's ropes; glowing blue line at the bottom, a small orange light reflection."),
    ('P10', 343, 371, 'dessin', "Close-up of the glowing yellow balloon outline under the clear board; an adult hand at the right edge holds a white marker diagonally and traces a glowing yellow line straight down along the balloon's right rope; small plane drawing at the left, glowing blue outline at the bottom, small orange light reflection."),
    ('P11', 372, 403, 'dessin', "Close-up of the clear board: an adult hand at the top right holds a white marker with a pink tip and colours the gondola hanging under the balloon in glowing neon pink with quick hatching strokes; the bottom of the balloon and its ropes glow yellow at the top, a glowing blue outline below."),
    ('P12', 404, 551, 'enfant', "Low handheld phone shot at floor level: a young boy about 4 years old with fair skin and short golden blond hair with a soft side-swept fringe (the haircut never changes shape), in a light grey long-sleeve sweater with a navy collar, lies on his stomach on a grey carpet behind a glowing clear LED drawing board lying on the floor, with blue and green neon drawings on it; behind him a fixed, tidy background: a plain light warm-white wall filling the whole upper part of the image (no ceiling, no slope, nothing at the top), one straight white vertical door-frame upright along the far right edge and a white skirting board above the carpet, nothing else; this background never changes, no shape appears in it and nothing in it moves. A big out-of-focus adult fingertip in the foreground at the bottom left. He moves only from his pose in the first frame to his pose in the last frame."),
    ('P13', 552, 608, 'dessin', "A clear LED drawing board on a white X-shaped stand on a white table, 'How cool is this??' handwritten on it in glowing neon yellow; an adult hand coming from the right draws a long slanted glowing yellow underline beneath the words from left to right, then a small zigzag under it, and leaves the frame to the right; behind the board only a plain, empty, light beige wall and the bare white table, nothing else; orange LED dots along the base, soft sunlight shadows on the table."),
    ('P14', 609, 672, 'effacement', "A clear LED drawing board on a white stand on a glass table in front of a plain, empty, light warm-white wall with nothing on it, with the glowing neon word 'Summer!', a blue cloud, yellow sun rays and a small yellow flower doodle; an adult hand coming from the left wipes the upper left part of the board with a small grey cloth; glowing letters there vanish under the cloth and that area stays clean, empty clear acrylic; the cloud, the sun rays, the flower and 'Summer!' stay."),
    ('P15', 673, 754, 'dessin', "Close-up of a clear LED drawing board with a glowing orange smiley face outline; an adult hand coming from the right holds a white marker with a pink cap and draws the second eye, then the smile, then leaves the frame to the right; 'COOL' in yellow neon at the top right; a takeaway coffee cup behind; markers lying in front of the glowing LED base with orange dots."),
    ('P16', 755, 810, 'dessin', "A clear LED drawing board on a white stand on a speckled white quartz kitchen counter, orange LED dots along its base, colourful markers lying in front, grey cabinets behind; an adult hand at the top left holds a white marker with a pink cap and writes a few small letters in thin glowing warm yellow neon near the top left of the board; the rest of the board stays blank."),
    ('P17', 811, 892, 'dessin', "Top-down shot of a clear LED drawing board lying on a wood-grain table, glowing warm white at the edges, the word 'Practice' written in neon green; an adult hand in a dark sleeve, coming from the left, writes '2x2' in neon green below it, then lifts away to the top left; another hand rests still at the bottom left edge; a white cable at the bottom right."),
    ('P18', 893, 951, 'dessin', "A clear LED drawing board on a white stand in front of a plain, empty, light warm-white wall, on a bare light table, nothing else behind it; an adult hand draws a glowing yellow spiral on the board; markers lying in front."),
    ('P19', 952, 1052, 'dessin', "Close-up of a clear LED drawing board on a white stand, a pink ledge and a window with blinds behind; an adult hand coming from the right holds a white marker with an orange cap and traces over a glowing yellow-orange pumpkin outline with a small curled stem; orange LED dots along the base, colourful markers at the bottom right."),
    ('P20', 1053, 1095, 'dessin', "Dark room: a clear LED drawing board on a stand on a marble table, its LED base glowing pink, covered with glowing neon drawings and words: a yellow sun, 'Visit MY showcase!' in blue, a blue smiley, 'Welcome!' in green, 'I love you!' in white and a blue heart; an adult hand writes the word 'Hello' in pink neon on the left, letter by letter along a line slanting upwards, then moves to the centre; another forearm rests at the bottom left; markers lying in front."),
    ('P21', 1096, 1125, 'dessin', "Close-up of a clear LED drawing board on a light grey table with a glowing purple flower, a yellow sun with orange rays and green leaves; an adult hand coming from the right holds a white marker with a green cap and draws a glowing green zigzag line going down to the right from the flower stem; another hand rests at the bottom with one finger on the board's edge; a potted plant at the top left."),
    ('P22', 1126, 1132, 'fixe', "Close-up of a clear LED drawing board with a glowing butterfly (white and yellow wings with orange dots, blue body), a yellow sun and green leaves; an adult hand with a marker at the right."),
    ('P23', 1133, 1194, 'dessin', "Close-up of the glowing butterfly on the clear LED drawing board (blue body lying horizontally, white and yellow wing outlines with orange and pink dots); an adult hand coming from the top right holds a marker with a purple cap and draws two curly glowing purple antennae at the left end of the blue body, one after the other; yellow sun at the top."),
    ('P24', 1195, 1229, 'dessin', "French hand lettering in three lines in glowing neon on a clear LED drawing board on a white stand: 'ARDOISE' / 'LUMINEUSE' in green outline with yellow glow and '7 COULEURS' in multicoloured letters; the lettering stays exactly the same in every frame, letter for letter; an adult hand coming from the right holds a green marker and a yellow marker together and draws two parallel wavy lines at once under '7 COULEURS', green above and yellow below, from left to right; markers lying on the white table in front."),
]
# Clés en plus au milieu des gestes de dessin les plus visibles (+1 clé et +1 segment = +8,5 cr chacune).
# P20 1074 demandée par omar : sans elle, 1 s de Grok s'étale sur 42 images et « Hello » (5 lettres) s'écrit d'une traite,
# le cas qui a fait naître les traits en fondu sur B001. Autres candidates si Raji relève le plafond : P04 156, P05 210,
# P17 851, P18 908, P24 1212.
# P14 625 et 656 (14/11, test pilote) : avec 2 segments, Grok faisait réapparaître « Happy » après l'avoir effacé.
CLES_EN_PLUS = {'P20': [1074], 'P14': [625, 656]}
# Phrase d'action propre à un segment (omar 14/11) : un segment d'1 s ne reçoit que le geste de SA seconde.
CONSIGNES_SEGMENT = {
    'P12s1': "He stays lying on his forearms, the white marker in his right hand, eyes down on the board, almost still.",
    'P12s2': "He pushes up a little, leans towards the board and stretches his right arm to point at the board with his index finger, eyes on the board.",
    'P12s3': "He keeps pointing; his finger moves slowly a little further across the board; eyes on the board, mouth closed.",
    'P12s4': "His arm stays stretched out; he turns his head and looks up towards the upper left of the frame.",
    'P12s5': "He pulls his arm back, sits up a little, holds the white marker upright in his right hand and purses his lips, looking forward.",
    # P14 (test pilote du 14/11) : Grok refaisait apparaître « Happy » après l'effacement ; on le dit segment par segment.
    'P14s1': "The cloth wipes the glowing letters above 'Summer!': they vanish only where the cloth passes and never come back.",
    'P14s2': "Above and to the left of 'Summer!' the board is now clean, empty clear acrylic: nothing is written there and nothing appears there, even when the hand moves away.",
    'P14s3': "Above and to the left of 'Summer!' the board stays clean, empty clear acrylic: no letter, no word, no line ever appears there, even when the hand and cloth move away.",
    'P14s4': "Above and to the left of 'Summer!' the board stays clean, empty clear acrylic: no letter, no word ever appears there.",
    # P20 (omar, 2e contrôle) : sur orig-1074, « Hel » est écrit et la main est encore au mot ; en 1095, « Hello » fini, main au centre.
    'P20s1': "During this second the hand writes only the first letters of 'Hello' that the last frame shows, from the bottom of the slanted line upwards; the hand stays at the word.",
    'P20s2': "The hand writes only the remaining letters of 'Hello' up to the end of the word, then moves to the centre of the board.",
}
ANCRE = 433                          # enfant de face, bien visible : référence du nouveau visage
# Tête seule, du haut des cheveux à sous le menton, oreilles comprises, SANS main ni feutre (omar : le cadre plus large
# reprenait les avant-bras, et une référence avec la pose a fait recopier la pose sur B001). À re-mesurer sur cle-0433.png.
ANCRE_TETE = (0, 130, 410, 710)
ORDRE_ENFANT = [433, 404, 551, 463, 492, 522]   # ordre de tirage et de validation des clés enfant, une à une

FIN_GROK = (" The camera goes smoothly from the framing of the first frame to the framing of the last frame with slight natural "
            "handheld phone shake; no zoom, no cut, no extra camera move. Only what differs between the first and the last frame "
            "changes; no hand, person, marker or object enters or leaves the frame unless the last frame shows it. Realistic adult "
            "hands with five fingers, light skin, short natural unpolished nails, no rings, no bracelets, no watch. No text overlay, "
            "no captions, no subtitles, no sticker, no logo added, no watermark.")
# 15/11 : sur les plans où la caméra de la source est quasi fixe, « slight natural handheld phone shake » faisait bouger le fond
# (Raji : « les scènes où le fond bouge, c'est trop bizarre »). Ces plans reçoivent une caméra fixe.
PLANS_CAMERA_FIXE = {'P07', 'P08', 'P12', 'P22', 'P13', 'P14', 'P16', 'P18'}
FIN_GROK_FIXE = FIN_GROK.replace(
    " The camera goes smoothly from the framing of the first frame to the framing of the last frame with slight natural "
    "handheld phone shake; no zoom, no cut, no extra camera move.",
    " Static, locked-off camera: the camera does not move at all, no shake, no zoom, no push-in, no pan, no tilt, no cut; the "
    "background, the room and the framing stay perfectly still and identical in every frame.")
assert FIN_GROK_FIXE != FIN_GROK


def fin_grok(pid):
    return FIN_GROK_FIXE if pid in PLANS_CAMERA_FIXE else FIN_GROK


GROK_GENRE = {
    'dessin': (" Only the strokes that are in the last frame and not in the first frame get drawn during this second, by the marker "
               "tip, in the marker's colour: the glowing neon line appears only exactly where the tip touches the board and grows "
               "continuously behind it, like real ink. No line, letter or drawing fades in, fades out or moves by itself; every other "
               "glowing drawing stays exactly unchanged."),
    'effacement': (" The glowing letters disappear only exactly where the cloth passes over them, as the cloth moves; letters the "
                   "cloth has not touched stay exactly as they are and nothing reappears; nothing else fades in or out; every other "
                   "glowing drawing stays exactly unchanged."),
    # 15/11 : l'ancienne consigne disait « very dark brown hair » alors que le garçon est blond depuis la v3 : Grok recevait
    # deux coiffures à la fois (Raji : « ses cheveux bougent, impression de déformation »). Coiffure verrouillée.
    'enfant': (" Same boy in every frame: same face, same short golden blond hair with the same soft side-swept fringe, same light "
               "grey sweater with navy collar. HAIR: the haircut keeps exactly the same shape, length, volume and fringe in every "
               "frame and only moves rigidly together with his head; no strand grows, shrinks, waves, flickers or changes shape; "
               "his face and head keep their shape while he moves, no morphing. The glowing drawings on the board stay exactly "
               "unchanged."),
    'fixe': " Nothing is drawn or erased: every line on the board stays exactly unchanged.",
}

# ---------------------------------------------------------------- prompts des clés (Nano Banana Edit), corrigés par omar le 14/11
P_DEBUT = (
    "Minimal local edit of this video frame (the first image). The composition must not change at all: same camera framing, every "
    "person, arm, hand, finger, marker and object keeps exactly the same position, size, pose and cropping as in the original, "
    "including anything cut off at the edge of the frame. Do not add, remove or move any person, arm, hand, marker, object or drawing. "
    "Change ONLY these things: "
    "1) remove completely the yellow price-tag sticker that reads 'BLACK FRIDAY' at the top centre of the frame, together with the "
    "thin black circle drawn at its left end and the small round white '40% RABATT' badge at its top right; "
    "2) if present, remove completely the yellow subtitle words with a thick black outline in the lower middle of the frame; "
    "in both areas, rebuild only what continues from around them: the board, wall, furniture and floor, the black lines of the "
    "drawing and the glowing neon lines that are visibly cut at the edge of the area, and any hand, finger, arm, sleeve, hair or "
    "marker that is visibly cut by it (same pose, five fingers, same colours). Continue each of them in the simplest natural way; "
    "never add inside these areas a line, drawing, word, letter, hand, finger or object that does not visibly continue from outside "
    "them; ")
P_MAINS = (
    "3) ONLY IF an adult hand, finger or forearm is already visible: keep it exactly in place with the same pose, the same fingers "
    "and the same sleeve, with light fair skin, short natural unpolished nails, no nail polish, no rings, no bracelet, no chain, no "
    "watch, no tattoo; an out-of-focus hand stays out of focus. If no adult hand is visible, do not add one; ")
P_ENFANT = (   # 15/11 : garçon BLOND, très réaliste (Raji) ; nouveau visage, jamais l'enfant de la source ni d'une photo réelle
    # 15/11 après-midi : « tousled » et « flyaway » retirés, ils faisaient varier la coiffure d une clé à l autre (P12).
    "4) the young boy (about 4 years old) becomes a different, very real-looking boy, never recognisable as the original child: a "
    "new face with a soft round face, full cheeks, a small nose, light eyebrows, light hazel-brown eyes, fair skin with natural "
    "texture, a few faint freckles allowed; his hair is golden blond and short, a little longer on top with a soft side-swept "
    "fringe, neat and close to the head, no gel. He looks like a real child photographed with an iPhone: real skin pores and "
    "fine baby hair, natural light on the face, no airbrushed, waxy, plastic or doll-like skin, no cartoon or CGI look. He keeps "
    "exactly the same position, size, head angle, gaze direction, mouth expression, arms, hands, fingers and white marker as in the "
    "original, and exactly the same light grey long-sleeve sweater with the navy collar, same folds. Where the sticker covered his "
    "head, continue the same blond hair close to the head; where the subtitle words covered his arms, hands, fingers or marker, "
    "rebuild them as a small child's arm and hand with five fingers in exactly the same pose; ")
P_FIN = (
    "Everything else stays pixel-identical: same framing and camera angle, same lighting and colours, the clear acrylic LED board and "
    "its glowing edge, the glowing neon drawings and hand-written words exactly as they are outside the cleaned areas (same strokes, "
    "same shapes, same colours, same letters; nothing completed, nothing erased, nothing redrawn), the black-and-white cartoon line "
    "drawings and the glowing cartoon characters exactly as they are, same markers, same furniture, floor, wall and decor, printed "
    "text that belongs to the scene left as it is unless an instruction above says otherwise. Photorealistic phone video frame, no "
    "added text, no added logo, no watermark.")
P_REF_ENFANT = (
    " The second image is a close crop of the new boy's head: use it ONLY for his face, eyes, eyebrows, skin and haircut (same golden "
    "blond colour, same length, same volume, same soft side-swept fringe), so that he is exactly the same child in every frame. Never copy its head "
    "angle, gaze, expression, framing, light or background, and never copy anything below his chin: the first image decides all of "
    "that. He must look like a real child photographed with an iPhone, never waxy, plastic or doll-like.")
# Consignes propres à un plan (s'ajoutent avant P_FIN) : elles disent ce qu'il y a sous la pastille, pour que toutes les clés
# d'un même plan reconstruisent LA MÊME chose (sinon Grok fait clignoter le trait inventé, leçon B001).
_BALLON = ("4) under the removed sticker, the glowing yellow outline of the hot air balloon continues as one smooth curve of the "
           "same width and the thin black lines of the balloon continue straight; nothing else; ")
_SOLEIL = "4) under the removed sticker, the glowing yellow-orange sun continues with the same short straight rays; nothing else; "
CONSIGNES_CLE = {
    'P08': _BALLON, 'P09': _BALLON, 'P11': _BALLON,
    # P10 (14/11) : Codex perdait deux fois la ligne bleue lumineuse en bas à gauche, juste sous les sous-titres retirés.
    'P10': _BALLON + ("5) at the bottom of the frame, the thick glowing neon blue outline along the top edge of the bus "
                      "runs continuously from the left edge of the frame to the right, exactly as bright and as long as in the "
                      "original, also under the removed subtitle words; "),
    'P12': ("5) behind the removed sticker there is only the plain light wall, the white door frame and, where it covered him, the "
            "boy's short dark hair; 6) the big blurry out-of-focus adult fingertip in the foreground at the bottom left corner MUST "
            "stay exactly where it is, same size, same blur, light fair skin; the blue and green glowing neon drawings on the board "
            "keep exactly the same strokes as in the original, none added, none removed; "),
    'P22': _SOLEIL, 'P23': _SOLEIL,
    'P24': ("4) the first line of hand lettering reads 'LED NOTE': the word 'NOTE', to the right of 'LED', is partly hidden by the "
            "sticker and only its lower part is visible; redraw only the hidden upper parts of its letters so that it reads 'NOTE', "
            "in the same glowing green outline with warm yellow inner glow, same letter height, stroke width and slant as 'LED', "
            "joining exactly the visible lower strokes; the visible strokes, 'LED', 'BOARD' and '7 COLORS' stay untouched; "),
}
NEUTRALISER_DIOR = False   # P13 : « DIOR » imprimé sur la boîte du fond. omar conseille True ; décision de Raji. False = source gardée.
if NEUTRALISER_DIOR:
    CONSIGNES_CLE['P13'] = ("4) the printed letters 'DIOR' on the patterned box at the top left disappear: the box surface continues "
                            "with the same beige-and-brown printed pattern, without any letters; ")

# ---------------------------------------------------------------- découpage
# ---- Corrections du contrôle final d'omar (14/11, 21h40) : 10 défauts bloquants + 2 visibles. Textes d'omar mot pour mot.
CONSIGNES_CLE['P02'] = ("4) the book spine at the top right reads exactly 'LOUIS I. KAHN' as in the original; under the removed sticker "
                        "only the letters of 'KAHN' continue; never write any other word or brand; ")
CONSIGNES_CLE['P08'] = _BALLON + ("5) the glowing yellow line on the right side of the balloon ends exactly at the marker tip, as in the "
                                  "original: below the tip the outline is only the thin black line, no glow; ")
CONSIGNES_CLE['P11'] = _BALLON + ("5) the yellow glowing grid of the balloon at the top (ropes and horizontal bands) keeps exactly the same "
                                  "lines, number and positions as in the original: no line removed, none merged into one curve; ")
CONSIGNES_CLE['P15'] = ("4) under the removed sticker there is only the clear board, the coffee cup behind it and the end of the yellow "
                        "underline: no vertical stroke, no letter, no mark; ")
CLES_EN_PLUS['P13'] = [588]
CLES_EN_PLUS['P17'] = [868]
CONSIGNES_SEGMENT.update({
    'P02s1': "The hand tips the markers onto the board: each marker stays solid and opaque, falls once and lands; no marker is duplicated, transparent or fades. The book text 'LOUIS I. KAHN' never changes.",
    'P03s1': "The hand and the white marker stay solid and fully opaque the whole second; the marker never becomes transparent; the tip stays on the cup and colours it with small hatching strokes.",
    'P07s1': "The camera stays still as in the first and last frames: no swing, no tilt; the wooden floor never enters the frame.",
    'P08s1': "The yellow line ends exactly at the marker tip in every frame; below the tip the outline stays a thin black line. The camera keeps the same distance: no zoom in, no zoom out.",
    'P11s1': "The yellow glowing grid of the balloon at the top stays exactly unchanged the whole second: same lines, same shapes.",
    'P13s2': "The hand draws only a small zigzag of three short strokes directly under the underline, then leaves the frame to the right.",
    'P13s3': "No hand is visible; nothing is drawn, nothing appears or disappears on the board.",
    'P15s1': "The marker works only on the second eye; the smile is NOT drawn: the lower half of the face circle stays empty.",
    'P15s2': "The marker finishes the second eye only; no smile is drawn this second; nothing appears at the top left of the board.",
    'P15s3': "The smile is drawn from left to right only under the marker tip, then the hand leaves to the right.",
    'P16s1': "The hand writes only small thin letters at the marker tip, the same size and thickness as the letters already written; no large letter, no outline letter, no loop appears anywhere.",
    'P17s1': "The hand in the dark sleeve stays on the board writing the '2' the whole second; it never lifts and never leaves the frame.",
    'P17s3': "The hand lifts off the board and leaves the frame to the top left.",
    'P17s4': "No hand is visible; nothing is written, nothing appears or disappears.",
    'P23s1': "The marker draws only ONE small curly antenna, the size and shape of the curl in the last frame, at the left end of the blue body; no big loop; the white and yellow wing outlines stay unchanged.",
})


# P24 en français (Raji, 14/11 22h30) : « LED NOTE / BOARD / 7 COLORS » devient « ARDOISE / LUMINEUSE / 7 COULEURS ».
CONSIGNES_CLE['P24'] = ("4) the hand lettering on the board is in FRENCH: on three lines it reads exactly 'ARDOISE' (line 1), 'LUMINEUSE' "
                        "(line 2) and '7 COULEURS' (line 3), spelled exactly like this, instead of the English words of the original. "
                        "Same hand-drawn bubbly style as the original: lines 1 and 2 in glowing green outline with warm yellow inner glow, "
                        "'7 COULEURS' with each letter in a different neon colour like the original '7 COLORS'; same overall size, same "
                        "position, slant and spacing on the board, all letters fully inside the board; no English word anywhere; the two "
                        "wavy lines under the third line stay exactly as in the original; ")
CONSIGNES_SEGMENT['P24s1'] = ("The three lines of lettering 'ARDOISE', 'LUMINEUSE', '7 COULEURS' stay perfectly identical the whole second: "
                              "no letter changes, appears or disappears; only the two wavy lines are drawn under the marker tips.")

# ---- Fond neutre (Raji, 15/11 : « des choses derrière tombent et se déforment, même le petit ») : sur ces plans, tout le
# décor derrière est remplacé par un mur uni ; la 1re clé du plan fixe le fond, les autres le recopient (codex_cles.py).
FOND_NEUTRE = {
    'P12': "a calm, tidy background that stays exactly the same in every frame: a plain light warm-white painted wall that fills the whole upper part of the image right up to the top edge (no ceiling, no ceiling corner, no slope, no top of a door, no light fixture visible), one straight white vertical door-frame upright running from the top edge down to the floor along the far right edge of the image, a white skirting board running horizontally along the bottom of the wall just above the carpet, and nothing else: no wardrobe, no clothes, no basket, no shelf, no toy, no object; the grey carpet he lies on stays",
    'P13': "a plain, empty, light beige painted wall behind the board and the bare white table, no box, no cup, no figurine, no wallpaper pattern, no object; the soft sunlight shadows on the table stay",
    'P14': "a plain, empty, light warm-white painted wall behind the board, no kitchen, no shelves, no plates, no clock, no sign, no plant, no orange object, no object at all; the glass table stays",
    'P18': "a plain, empty, light warm-white painted wall behind the board, no cardboard box, no bag, no kitchen object; a bare light table under the board and the markers",
}
FOND_REF = {'P12': 433, 'P13': 552, 'P14': 609, 'P18': 893}
CONSIGNES_CLE['P12'] = ("5) the big blurry out-of-focus adult fingertip in the foreground at the bottom left corner MUST stay exactly where it "
                        "is, same size, same blur, light fair skin; the blue and green glowing neon drawings on the board keep exactly the "
                        "same strokes as in the original, none added, none removed; ")
for _p, _f in FOND_NEUTRE.items():
    CONSIGNES_CLE[_p] = CONSIGNES_CLE.get(_p, '') + f"BACKGROUND: replace everything behind the subject with {_f}; same light direction and colour temperature as the original; "

# P14 (15/11) : avec le fond neutre, Codex réécrivait les lettres déjà effacées (625, 656). Les restes de lettres sont copiés tels quels.
CONSIGNES_CLE['P14'] += ("ERASED LETTERS: at the top left of the board the first word has already been partly or fully wiped off by the "
                         "cloth: copy exactly the faint fragments that remain in the original (or empty clear acrylic where nothing remains); "
                         "never write, restore or complete any wiped letter; only 'Summer!', the cloud, the sun rays and the flower stay intact; ")
# 15/11 : le produit (ardoise, pied, base LED) se tordait parce que Codex le redessinait un peu différemment sur chaque clé.
# Une clé « modèle » par plan : toutes les autres clés du plan en recopient exactement le produit, la table et le fond ;
# seuls la main, le feutre et le dessin viennent de leur image source (codex_cles.py).
PRODUIT_REF = {'P13': 552, 'P14': 609, 'P16': 755, 'P18': 893}

# P12 (15/11 nuit) : Codex rapprochait la caméra (~15 % de zoom) en refaisant le décor ; cadrage imposé noir sur blanc.
CONSIGNES_CLE['P12'] += ("FRAMING: exactly the same camera position, distance and lens as the first image: do NOT zoom in, do NOT crop "
                         "closer; the glowing board, the blurry fingertip and the boy keep exactly the same size and position in the "
                         "frame as in the first image (the top edge of the board at the same height, the boy's head the same size); ")
# P12 (15/11) : chaque clé avait une coiffure différente (volume, hauteur, mèche) -> Grok faisait « bouger » les cheveux.
# Coiffure verrouillée sur la tête de référence (ancre-tete.png), et fond figé sur une copie de l'ancienne clé 433.
CONSIGNES_CLE['P12'] += ("HAIR LOCK: his hair is EXACTLY the hair of the second image: same short haircut, same length, same low "
                         "volume close to the head (not puffy, not spiky, not messy), same soft side-swept fringe falling to the same "
                         "side over the forehead, same parting, same strands; it only turns with his head angle. No extra volume, no "
                         "flyaway strands that are not in the second image; ")
FOND_IMAGE = {'P12': 'fond-P12.png'}   # fichier dans CLES : référence de fond pour TOUTES les clés du plan (433 comprise)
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
                        'fin_plan': k == len(ks) - 2,
                        'prompt': prompt + ''.join(' ' + c for c in [CONSIGNES_SEGMENT.get(f'{pid}s{k + 1}')] if c) + GROK_GENRE[genre] + fin_grok(pid)})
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
    for i in sorted(enfant, key=ORDRE_ENFANT.index):   # une à une, dans l'ordre d'omar ; 'verif P12' entre deux
        print(retoucher(i, refaire, motif), flush=True)
    with ThreadPoolExecutor(4) as ex:
        for l in ex.map(lambda i: retoucher(i, refaire, motif), [i for i in ids if i not in enfant]): print(l, flush=True)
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
        # zone reconstruite sous la pastille, clés du plan côte à côte, agrandie x2 : toutes doivent montrer la même chose
        x0, y0, x1, y1 = PASTILLE; zw, zh = (x1 - x0) * 2 // 3, (y1 - y0) * 2 // 3
        zp = Image.new('RGB', (zw * len(ks), zh * 2 + 24), 'white'); d = ImageDraw.Draw(zp)
        for j, i in enumerate(ks):
            zp.paste(Image.open(CLES / f'orig-{i:04d}.png').crop(PASTILLE).resize((zw, zh)), (j * zw, 24))
            zp.paste(Image.open(CLES / f'cle-{i:04d}.png').crop(PASTILLE).resize((zw, zh)), (j * zw, 24 + zh))
            d.text((j * zw + 3, 3), f'{i} : source (haut) | clé (bas)', fill='red', font=F)
        zp.save(VERIF / f'zone-pastille-{pid}.jpg', quality=88)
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
            a = int(x); f = x - a; b = min(a + 1, L)
            if mode == 'flux':   # 15/11 : image intermédiaire par flux optique (plus de double image au mouvement rapide)
                import interp; out.append(interp.intermediaire(imgs[a], imgs[b], f))
            else: out.append(imgs[a] * (1 - f) + imgs[b] * f)
    return [Image.fromarray(np.clip(o, 0, 255).astype(np.uint8)) for o in out]


def images_rendu(segs, mode):
    """Images finales d'une suite de segments : clé de début + intérieur Grok recalé ; clé de fin en dernière image du plan."""
    for s in segs:
        yield Image.open(CLES / f"cle-{s['ka']:04d}.png")
        yield from _images_clip(CLIPS / f"{s['id']}.mp4", s['kb'] - s['ka'] - 1, mode)
        if s['fin_plan']: yield Image.open(CLES / f"cle-{s['kb']:04d}.png")


def apercu(plans, mode='fondu'):
    """Plan par plan, source | B002 côte à côte à 30 i/s (_travail/apercu-Pxx.mp4) : on regarde si le trait suit le feutre
    avant de tirer les autres plans (gratuit)."""
    for pid, a, b, genre, _ in [p for p in PLANS if p[0] in plans]:
        src = images_source(range(a, b + 1)); cible = T / f'apercu-{pid}.mp4'
        with av.open(str(cible), 'w') as out:
            st = out.add_stream('libx264', rate=FPS); st.width, st.height, st.pix_fmt = W, H // 2, 'yuv420p'; st.options = {'crf': '18'}
            for j, im in enumerate(images_rendu([s for s in segments() if s['plan'] == pid], mode)):
                duo = Image.new('RGB', (W, H // 2)); duo.paste(src[a + j].resize((W // 2, H // 2)), (0, 0))
                duo.paste(im.convert('RGB').resize((W // 2, H // 2)), (W // 2, 0))
                for q in st.encode(av.VideoFrame.from_image(duo)): out.mux(q)
            for q in st.encode(): out.mux(q)
        assert j == b - a, (pid, j, b - a)
        print('aperçu :', cible, b - a + 1, 'images')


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
        for im in images_rendu(segments(), mode): ecrire(im)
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
    motif = opt('--motif'); mode = opt('--mode') or 'flux'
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
    elif cmd == 'apercu': apercu(choix, mode)
    else: print(__doc__)
