# Créa B008 (16/11 soir) : pub Lekverk 998841653226228 (créa n°8). Copie de b007.py ; le bloc « B008 » en fin de fichier
# remplace les plans (reprises de la créa 6 + parties neuves).
# Créa B007 (16/11 soir) : pub Lekverk 4575817132735418 (créa n°7 du relevé du 14/11). Copie de b006.py ; le bloc « B007 »
# en fin de fichier remplace les plans, les clés et les tirages (voir ses commentaires).
# Créa B006 (16/11 après-midi) : pub Lekverk 1803990384275543 (créa n°6 du relevé du 14/11). Copie de b005.py (« Mixte » validé :
# Raji, 16/11 « ok parfait fais la crea 6 »). Leçon de B005 : on GARDE les dessins et l'écriture d'origine (Bob l'éponge, Patrick,
# chiot, « Happy Summer! », « Practice 2x2 ») ; seules les personnes changent : mains de femme -> mains de notre homme (manche
# bleu roi), petit garçon -> notre petit garçon blond en pyjama bleu ciel. Voix off seulement (personne ne parle) : Grok sans son.
# PLAFOND à 0 tant que Raji n'a pas donné son accord chiffré : aucune dépense possible avant.
# Créa B005 (16/11 nuit) : pub Lekverk 2373107846840581 (créa n°5 du relevé du 14/11). Copie de b004.py (méthode validée).
# Raji, 16/11 : « fais la 5, tu as le droit d'utiliser les crédits demandés (500) ; la femme -> le mannequin homme, le petit garçon
# -> le mannequin petit garçon ». Personne ne parle à l'écran (voix off seulement) : Grok sans son. Les personnages connus des
# dessins (pub source : éponge, étoile de mer, Pokémon) deviennent des dessins INVENTÉS ; Halloween devient Noël et hiver ;
# « Click the basket to buy » devient « Clique sur le panier ». Plan « Practice 2x2 » (P05) : vraie vidéo retouchée (b005_edit.py).
# Créa B004 (15/11) : pub Lekverk 2082712205711650 (créa n°4 du relevé du 14/11). Copie de b003.py (méthode validée par Raji sur B003),
# mêmes mannequins (homme B, ado aux cheveux longs d'homme), lus dans B003-ardoise/_travail/mannequins. Raji, 15/11 : « valide-le toi, je
# t'autorise, fais-le au mieux… utilise les mêmes mannequins, ne me pose pas de questions ». Plans qui parlent : Grok + son natif ;
# plans avec l'ado : clés Codex (ado de dos) + Grok ; mains et produit : vraie vidéo retouchée (b004_edit.py, Wan 2.7 Video Edit).
"""Créa B003 (15/11) : pub Lekverk 1820992266006842 (créa n°3 du relevé du 14/11) refaite à l'identique avec nos mannequins.
Ordres de Raji : la dame devient l'HOMME B (mannequins/homme-B.png, même âge qu'elle), la fille devient l'ADO (garçon aux cheveux
longs, mannequins/ado-1.png) : son corps, ses jambes, ses mains aussi. « Fais attention au mouvement de la bouche » : les deux plans
face caméra (S01, S20) sont tirés AVEC le son natif de Grok, qui dit la phrase française de voix-off-FR.md ; ce son sert de voix
guide et ne va jamais sur la vidéo (la vraie voix sera posée par Raji).
Méthode qui a marché sur B001 v3 et B002 :
- clés par Codex (gratuit) aux secondes ENTIÈRES exactes de chaque plan, têtes de référence fixes (une par mannequin) ;
- contrôle de chaque clé : cadrage sur la source (±2 %, <= 10 px) et dessins lumineux fidèles ; sinon nouvel essai ;
- jamais d'objet ajouté dans une main cachée par les sous-titres (leçon B002 : le feutre inventé sous les mots) ;
- UN tirage Grok continu par plan, au plus 4 repères (limite kie), étirement par flux optique (interp.py).
Plafond : 300 crédits (choix écrit de Raji du 15/11). Registre : _travail/depenses.jsonl. Clé Kie : ~/.kie.env, jamais affichée.
  python b006.py devis
  python b006.py cles [S03 | 210 ...] [--essais 2] [--paralleles 3]   (Codex, gratuit)
  python b006.py verif                       contrôle chiffré des clés + planches
  python b006.py grok S01 ... [--dry-run]    (PAYANT, 4,5 cr par seconde en 720p)
  python b006.py assembler                   tdn-B003-ardoise.mp4 (sans son) + contrôle des coupes
  python b006.py apercu S01 ...              source | B003 côte à côte, joué deux fois
  python b006.py comparaison                 ORIGINAL | B003 avec le son d'origine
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

T = ICI / '_travail'
CLES, CLIPS, VERIF, BRUTS, MANNEQUINS = T / 'cles', T / 'clips', T / 'verif', T / 'codex', ICI.parent / 'B003-ardoise' / '_travail' / 'mannequins'
SOURCE = T / 'source' / 'lekverk-998841653226228.mp4'
SORTIE = ICI / 'tdn-B008-ardoise.mp4'
REGISTRE = T / 'depenses.jsonl'
W, H, FPS, N_IMAGES = 720, 1280, 30, 1022
PROJET = 'TDN-B008-ardoise'
PLAFOND = 730.0          # 16/11 soir : 230 (Grok) + ~490 accordés par Raji pour tout refaire sur la vraie vidéo (Wan 2.7 Video Edit)
SOLDE_PLANCHER = 20.0
PRIX_GROK_S = 4.5        # grok-imagine-video-1-5-preview 720p, par seconde
TETE_HOMME, MAIN_HOMME, TETE_ADO = MANNEQUINS / 'tete-homme.png', MANNEQUINS / 'main-homme.png', MANNEQUINS / 'tete-ado.png'
# 16/11, Raji : « le mannequin à 11 s est très bien », mais à 17, 21, 26 et 40 s « ce n'est plus le même ». Le visage de 11 s
# (P11, images 335-365) a été inventé par Grok, sans clé de face : yeux marron, visage plus plein. Les autres plans suivaient
# tete-homme.png (yeux bleu-gris, visage anguleux). Nouvelle référence du visage = P11 images 360 (la plus nette) et 348.
TETE_HOMME = ICI.parent / 'B004-ardoise' / '_travail' / 'mannequins' / 'tete-homme-P11-360.png'
TETE_HOMME_2 = ICI.parent / 'B004-ardoise' / '_travail' / 'mannequins' / 'tete-homme-P11-348.png'
# 16/11 : en P25, chaque clé Codex avait sa coiffure (1136 courte, 1181 plus volumineuse) -> les cheveux se transformaient en
# cours de plan. Une seule coiffure, recopiée par toutes les clés de P25 : celle de la clé 1159 (la plus proche de l'ado validé
# dans B003, ado-de-dos-833).
ANCRE_ADO = {}
# 16/11, Raji : « la tête du mannequin se déforme et change ». Mesure (SFace, similarité au mannequin modèle ancre-tete.png) :
# 0,95 à l'image 350 puis 0,75 dès 355, jusqu'à 0,51 vers 395-430 ; elle suit les clés (376 : 0,71 ; 402 : 0,56 ; 429 : 0,43 ;
# 455 : 0,77) : chaque clé Codex avait SON petit garçon (cheveux rabattus, plaqués en arrière, courts). Même cause que les cheveux
# de l'ado en B004. Ancre = clé 350 (0,97, frange sur le front) : toutes les autres clés de P12 recopient sa tête.
ANCRE_ENFANT = {'P12': (350, Path(__file__).resolve().parent / '_travail' / 'cles' / 'ancre-enfant-P12.png')}
K_ANCRE_ENFANT = (" The LAST attached image is another frame of this same shot: the little boy's head must be EXACTLY the head in it: "
                  "the same face (same eyes, eyebrows, nose, mouth, cheeks and face shape), the same haircut (the same golden blond "
                  "tousled locks, the same fringe falling on the forehead, the same length and volume), the same skin and the same "
                  "light sky-blue pajamas; only seen from this frame's camera angle and with this frame's expression and pose. Never "
                  "sweep the hair back or to the side, never make it shorter, neater, flatter or darker. ")
# 16/11 : le petit garçon = celui de B001 v3 et B002 (« notre mannequin modèle », Raji) : tête B002 ancre-tete.png, pyjama bleu clair.
TETE_ENFANT = ICI.parent / 'B002-ardoise' / '_travail' / 'cles' / 'ancre-tete.png'

HOMME = ("a man about 45 years old with short dark-brown hair greying at the temples and a short stubble beard, in a plain "
         "royal-blue long-sleeve top")
ENFANT = ("a little boy about 4 years old with short golden blond tousled hair, in plain light sky-blue long-sleeve pajamas")
ADO = ("a slim teenage boy about 15 years old with long straight light-brown hair past his shoulders, in a plain heather-grey "
       "hoodie and light-grey sweatpants")
REPLIQUES = {}   # B005 : personne ne parle à l'écran (voix off seulement)
# (id, première image, dernière image, qui, genre, description) — coupes de la source (S19 = 11 « coupes » du chiffon rapide, un seul plan)
# B006 : sauts mesurés (diffs.json) aux images 46, 76, 106, 112, 128, 143, 171, 228, 245, 315, 350, 456, 526, 591, 654, 700, 764,
# 822, 904, 929, 975, 1018, 1055. Les sauts 46, 112 et 128 sont des coupes cachées (vérifiées à l'œil : verif/coupes-cachees.jpg) :
# un plan par morceau, sinon Grok en fait des fondus (leçon B005).
_FEUILLE = " on a transparent LED board placed over a printed colouring sheet"
PLANS = [
    ('P01', 0, 45, {'homme'}, 'geste', "A man's hands lay a transparent LED board over a printed colouring sheet on a white table and hold it at its edges; the board lights up."),
    ('P02', 46, 75, {'homme'}, 'geste', "A man's hand puts down a handful of coloured acrylic markers on the lit LED board placed over a printed colouring sheet."),
    ('P03', 76, 105, {'homme'}, 'dessin', "Close-up: a man's hand colours a cartoon character in glowing yellow" + _FEUILLE + "."),
    ('P04', 106, 111, {'homme'}, 'dessin', "Close-up: a man's hand colours in glowing pink with a marker" + _FEUILLE + "."),
    ('P05', 112, 127, {'homme'}, 'dessin', "Close-up: a man's hand colours in glowing pink with a marker" + _FEUILLE + "."),
    ('P06', 128, 142, {'homme'}, 'dessin', "Close-up: a man's hand colours in glowing pink with a marker" + _FEUILLE + "."),
    ('P07', 143, 170, {'homme'}, 'dessin', "Close-up: a man's hand traces a cartoon character's outline in glowing yellow" + _FEUILLE + "."),
    ('P08', 171, 227, {'homme'}, 'dessin', "Close-up: a man's hand colours a cartoon character in glowing pink" + _FEUILLE + "."),
    ('P09', 228, 244, set(), 'geste', "A transparent LED board slides over a printed colouring sheet of a puppy and lights up; handheld."),
    ('P10', 245, 314, {'homme'}, 'dessin', "A man's hand traces the outline of a puppy drawing in glowing yellow" + _FEUILLE + "."),
    ('P11', 315, 349, {'homme'}, 'dessin', "Close-up: a man's hand traces the outline of a puppy drawing in glowing yellow" + _FEUILLE + "."),
    ('P12', 350, 455, {'enfant'}, 'dessin', "A little boy leans over a glowing LED board on a table and draws on it, his face lit by the board; handheld."),
    # 16/11 : clé 502, Codex a fait entrer la tête du petit garçon dans le cadre (l'original ne montre qu'une chose verte floue qui
    # tient le feutre). P13 = plan sans personne : seuls les sous-titres partent, la chose verte reste.
    ('P13', 456, 525, set(), 'dessin', "Close-up: a marker held by a blurry green object in the foreground draws in glowing green on an LED board covered with glowing neon drawings."),
    ('P14', 526, 590, {'homme'}, 'effacement', "On a dining table, a man's hand wipes the glowing neon words and drawings off a transparent LED board on its stand."),
    ('P15', 591, 653, {'homme'}, 'dessin', "A man's hand draws a glowing green line on a lit LED board on a table, coloured markers lying above it."),
    ('P16', 654, 699, {'homme'}, 'dessin', "Close-up: a man's hand writes in glowing yellow with a marker on the LED board."),
    ('P17', 700, 763, {'homme'}, 'dessin', "A man's hand writes the word Practice and 2x2 in glowing green on the LED board on a wooden table."),
    ('P18', 764, 821, {'homme'}, 'dessin', "A man's hand draws a glowing yellow spiral on a transparent LED board on its stand, a cardboard box behind."),
    ('P19', 822, 903, {'homme'}, 'dessin', "A man's hand draws a glowing yellow figure on a transparent LED board on its stand, by a window."),
    ('P20', 904, 928, {'homme'}, 'geste', "A man's hand drops coloured acrylic markers on a lit LED board placed over a printed colouring sheet."),
    ('P21', 929, 974, {'homme'}, 'dessin', "Close-up: a man's hand traces a cartoon character's outline in glowing yellow" + _FEUILLE + "."),
    ('P22', 975, 1017, {'homme'}, 'dessin', "Close-up: a man's hand traces a cartoon character's outline in glowing yellow" + _FEUILLE + "."),
    ('P23', 1018, 1054, {'homme'}, 'dessin', "Close-up: a man's hand colours a cartoon character in glowing blue" + _FEUILLE + "."),
    ('P24', 1055, 1065, {'homme'}, 'dessin', "Close-up: a man's hand colours a cartoon character in glowing blue" + _FEUILLE + "."),
]
ZONE = (40, 150, 680, 1150)   # zone de contrôle du cadrage et des dessins (repère 720 x 1280)

# ---------------------------------------------------------------- consignes des clés (Codex)
K_DEBUT = (
    "Minimal local edit of this video frame (the first image). The composition must not change at all: same camera framing, every "
    "person, arm, hand, finger, leg, marker, cloth, phone and object keeps exactly the same position, size, pose and cropping as in "
    "the original, including anything cut off at the edge of the frame. Do not add, remove or move any object or drawing. "
    "Change ONLY these things: "
    "1) remove completely the big subtitle words with a thick black outline in the middle of the frame (white, yellow or blue "
    "letters); rebuild only what continues from around them (table, floor, wall, furniture, board, glowing lines, clothes, skin) in "
    "the simplest natural way. NEVER put a marker, pen, cloth, phone or any object in a hand, nor anything else, in the area of the "
    "removed words unless it visibly continues from outside that area: a hand hidden by the words stays as it is outside them; ")
K_HOMME = (
    "2) the adult woman, or any part of her that is visible (face, hair, arms, adult hands), becomes OUR MAN: about 45 years old, with "
    "the face, the short dark-brown hair greying at the temples and the short stubble beard of the reference image of his head; he "
    "wears a plain royal-blue long-sleeve top. He keeps exactly her position, size, pose, head angle, gaze direction, mouth opening "
    "and expression, arms, hands and whatever they hold. His hands are a man's hands: fair skin, short natural nails, no nail polish, "
    "no rings, no bracelet, no watch. Where only part of her is visible (only a hand, only an arm), show only that same part, as his. "
    "In this frame, every adult hand that draws or holds the board is HIS hand; ")
K_ADO = (
    "3) the girl, or any part of her that is visible (long hair from behind, head, hands with red nails, arms, legs, body), becomes OUR "
    "TEENAGE BOY: about 15 years old, slim, with the face and the long straight light-brown hair (past the shoulders, parted in the "
    "middle) of the reference image of his head; soft features but clearly a boy: flat chest, boyish shoulders and arms. He wears a "
    "plain heather-grey hoodie, light-grey sweatpants and white socks. His hands are slim boy's hands: fair skin, short natural nails, "
    "NO nail polish, no rings. He keeps exactly her position, size, pose, head angle, arms, hands, legs and whatever they hold. Where "
    "only part of her is visible, show only that same part, as his. In this frame, the hands with red nails are HIS hands; ")
K_ENFANT = (
    "3) the toddler, or any part of him that is visible (head, hair, arm, hand, leg), becomes OUR LITTLE BOY: about 4 years old, fair "
    "skin, with the face and the short golden blond tousled haircut of the reference image of his head. He keeps exactly the same "
    "place in the frame, the same size, body pose, head angle, gaze direction, arms, hands, fingers, legs and whatever he holds as the "
    "toddler in the original; where only part of him is visible, show only that same part. His clothes become plain light sky-blue "
    "long-sleeve pajamas (top and trousers), with no pattern. He looks like a real child filmed with an iPhone: real skin, fine baby "
    "hair, never waxy, plastic or doll-like. If no child is visible, do not add one; ")
# 16/11 : les personnages de la pub source appartiennent à des dessins animés et à un jeu vidéo connus : on ne les recopie pas,
# on met à leur place des dessins INVENTÉS, de même taille, au même endroit, mêmes couleurs, même avancement du coloriage.
ORIGINAUX = ("These must be ORIGINAL drawings invented for this frame, in a simple cute children's colouring-book style: never a "
             "character, logo or design from any film, TV show, cartoon, comic or video game. ")
K_DESSINS = {
    'P01': ("4) the cartoon character printed in black outline on the colouring sheet under the board, and the glowing neon colouring "
            "over it, become ONE big friendly round octopus with big round eyes, a wide smile and eight curly tentacles, at the same "
            "place and size; the small shapes around it become bubbles and little fish. The glowing colouring keeps the same colours, "
            "the same line thickness and the same progress as in the original: the same areas are coloured, the others still show only "
            "the black outline. " + ORIGINAUX),
    'P02': ("4) every cartoon character printed in black outline on the colouring sheet under the board, and the glowing neon colouring "
            "over them, become cute sea animals at the same places and sizes: a smiling sea turtle, a happy little whale, a seahorse and "
            "a crab; flowers stay simple flowers. The glowing colouring keeps the same colours, line thickness and progress as in the "
            "original (same areas coloured, the others still only black outline). " + ORIGINAUX),
    'P04': ("4) the pumpkin pictures on the sheet under the board, and the glowing blue lines traced over them, become simple Christmas "
            "drawings at the same places and sizes: the pumpkin with a face becomes a smiling snowman with a scarf and a hat, the other "
            "pumpkins become small Christmas trees with a star on top. Same glowing blue line colour and thickness, same progress (only "
            "what is already traced in the original is traced). " + ORIGINAUX),
    'P07': ("4) the glowing neon drawings on the board become ORIGINAL winter and Christmas drawings in the same neon colours, the same "
            "layout and the same density: the big orange 'Happy Halloween' lettering becomes the handwritten words 'Il neige !' in the "
            "same glowing orange style and place; pumpkins become snowmen and Christmas trees; ghosts, monsters and any cartoon creature "
            "become snowflakes, a smiling penguin with a scarf, a little sled and gift boxes; bats become stars; any other English text "
            "becomes small stars. " + ORIGINAUX),
    'P08': ("4) the glowing words 'Merry Christmas' become 'Joyeux Noël' in the same glowing handwriting, colours, size and place; the "
            "other glowing Christmas drawings stay as they are, except any character from a film, TV show, cartoon or video game, which "
            "becomes a simple original Christmas drawing (a snowman, a gift box or a star). "),
    'P09': ("4) the glowing handwritten words 'Click the basket to buy' become the French words 'Clique sur le panier' in exactly the "
            "same glowing pale-yellow handwriting, the same stroke thickness, slant and size: 'Clique sur' on the first line and 'le "
            "panier' on the second line, at the same places as the two original lines. "),
}
K_DESSINS['P03'] = K_DESSINS['P02']
# 16/11 : les clés 15 et 32 gardaient des morceaux des personnages d'origine au bord du cadre (tête en haut, jambes, chaussure
# rose, corps carré jaune à droite) -> consigne renforcée : il ne reste RIEN des dessins d'origine, même coupé au bord.
K_RIEN_DORIGINE = ("Nothing of the original drawings may remain anywhere in the frame: every other character, or any part of one, "
                   "even cut off at the edge of the frame (a head at the top, legs, socks, shoes, a square yellow body, brown "
                   "trousers, a sign at the right), is replaced by simple bubbles, seaweed and little fish in the same glowing "
                   "colours. ")
K_DESSINS['P01'] = K_DESSINS['P01'] + K_RIEN_DORIGINE
K_DESSINS['P02'] = K_DESSINS['P02'] + K_RIEN_DORIGINE
K_DESSINS['P01b'] = K_DESSINS['P01c'] = K_DESSINS['P01']
# Une clé de référence par plan : les autres clés du plan recopient ses dessins inventés (sinon ils changeraient d'une clé à l'autre).
DESSIN_REF = {'P01': 53, 'P01b': 53, 'P01c': 53, 'P02': 81, 'P03': 81, 'P04': 180, 'P07': 469, 'P08': 513, 'P09': 542}
# 16/11, Raji (choix « Mixte ») : « quand tu remplaces les choses par autre chose ça n'écrit pas ». Au début, la main colorie EN
# DIRECT ; avec des dessins remplacés, chaque clé avait sa propre pieuvre / ses propres animaux -> ça ondulait au lieu de se
# colorier. On garde les dessins d'origine sur ces plans, comme les créas 1 à 4 (seule la main change).
DESSINS_ORIGINE = ('P01', 'P01b', 'P01c', 'P02', 'P03')
for _p in DESSINS_ORIGINE: K_DESSINS.pop(_p, None); DESSIN_REF.pop(_p, None)
# B006 : aucun dessin ni mot remplacé (leçon B005, mémoire creas-dessin-remplace-coller-une-fois) -> tous les plans gardent les
# dessins d'origine ; les consignes ci-dessus (B005) ne servent plus.
K_DESSINS, DESSIN_REF = {}, {}
K_REF_DESSIN = (" The LAST attached image is another frame of this same video, already edited: copy from it EXACTLY the new drawings "
                "(same invented characters, same shapes, same words, same handwriting, same colours); the camera framing, the hand and "
                "how far the colouring or tracing has progressed come from the FIRST image. ")


K_FIN = (
    "Everything else stays pixel-identical: same framing and camera angle, same light and colours, the clear acrylic LED board, its "
    "stand and its glowing edge, every glowing neon drawing exactly as it is (same strokes, shapes, colours and positions; nothing "
    "completed, erased, redrawn or simplified), the pictures under the board, the markers, the furniture, floor, walls and decor. They "
    "look like real people filmed with an iPhone: real skin, natural hair, never waxy, plastic or doll-like. No added text, no logo, "
    "no watermark.")

# 16/11 : K_FIN interdit de toucher aux dessins ; pour les plans dont les dessins sont remplacés (consigne 4), fin adaptée.
K_FIN_DESSINS = (
    "Apart from the drawings and words changed in 4), everything stays pixel-identical: same framing and camera angle, same light "
    "and colours, the clear acrylic LED board, its stand and its glowing edge, the markers, the furniture, floor, walls and decor. "
    "People look like real people filmed with an iPhone: real skin, natural hair, never waxy, plastic or doll-like. No added "
    "caption, no logo, no watermark.")

def refs_et_texte(qui, pid=None):
    refs, noms = [], []
    if 'homme' in qui and pid in MAINS_SEULES:   # 15/11 : en S11 Codex a dessiné le visage de l'homme DANS le dessin lumineux
        refs += [MAIN_HOMME]; noms += ["a close crop of OUR MAN's hand holding a marker (only his hands are in this shot)"]
    elif 'homme' in qui:
        refs += [TETE_HOMME, TETE_HOMME_2, MAIN_HOMME]
        noms += ["a close crop of OUR MAN's head (his exact face: warm brown eyes, full face, dark-brown hair greying at the "
                 "temples, stubble)", "another view of OUR MAN's same head", "a close crop of OUR MAN's hand holding a marker"]
    if 'ado' in qui and pid in ADO_DE_DOS:   # 15/11 nuit, Raji : S02 doit être l'ado de la vidéo (cheveux longs d'HOMME aux épaules)
        refs += [ADO_DE_DOS[pid]]; noms += ["OUR TEENAGE BOY seen from behind, exactly as he must look: long men's hair down to the "
                                            "shoulders (a boy's haircut grown long, not a girl's long hair), heather-grey hoodie"]
    elif 'ado' in qui: refs += [TETE_ADO]; noms += ["a portrait of OUR TEENAGE BOY"]
    if 'enfant' in qui: refs += [TETE_ENFANT]; noms += ["a close crop of OUR LITTLE BOY's head (golden blond tousled hair)"]
    txt = "" if not noms else (" The other attached images, in order after the first one, are: " + '; '.join(noms) + ". Use them ONLY for the identity "
           "of these people (face, hair, skin, hands, clothes colour); never copy their pose, head angle, expression, framing, light or "
           "background: the first image decides all of that. ")
    if pid in ADO_DE_DOS:
        txt += ("HAIR: the boy's hair is exactly the hair of that reference: shoulder-length men's hair, never longer, never past the "
                "shoulder blades, never the girl's hair colour or length. ")
    if pid in ANCRE_ADO:
        refs += [ANCRE_ADO[pid]]
        txt += ("The LAST attached image is another frame of this same shot: the boy's hair must be EXACTLY the hair in it (same "
                "length, same cut, same layers, same light-brown colour, same volume), only seen from this frame's camera angle. "
                # 16/11 : la clé 1181 sortait avec des cheveux plus foncés et plus longs que l'ancre (gros plan à contre-jour)
                "Same light-brown colour with warm golden highlights as in that image, even in close-up: never darker, never longer. ")
    if 'homme' in qui and pid not in MAINS_SEULES:
        txt += "FACE: the man has exactly the face of the head references: warm brown eyes, the same nose, jaw and face shape. "
    return refs, txt


ADO_DE_DOS = {}


# S10-S11 (15/11) : le dessin décalqué est un nu ; Codex le refuse (« sexual ») et Meta restreint la nudité. Choix de Raji :
# « la même, habillée ». La clé 611 fixe la robe ; les autres clés de S10-S11 la recopient (sinon la robe change d'une clé à l'autre).
K_HABILLEE = (
    "5) the black-and-white picture of a woman under the transparent board, and every glowing line traced or coloured over it, show "
    "the same woman in exactly the same reclining pose and place, but FULLY DRESSED in a long, loose, modest dress with long sleeves "
    "and a high neckline that covers her from the neck to the ankles: no bare chest, no bare back, no bare legs, no nudity at all. "
    "Keep exactly how far the glowing tracing or colouring has progressed in the original (the same parts already traced or "
    "coloured, the others not yet); where the original colours her body in blue and her hair in yellow, colour the dress in blue and "
    "the hair in yellow; ")
REF_HABILLEE = 611
PLANS_HABILLES = set()
# 15/11 (2e essai) : « copie l'image ET son dessin » faisait recopier le tracé lumineux de 611 (presque vide) -> progression perdue
# (641-700) ; et le coloriage reprenait la couleur chair du nu (730, 787, 813). Désormais :
# - clés du décalque (641-700) : 611 ne donne QUE l'image noir et blanc habillée ; le tracé lumineux suit la source ;
# - clés du coloriage (730, 760, 787, 813) : 761 (robe bleue, validée à l'œil) donne les couleurs ; la progression suit la source.
REF_PAR_CLE = {}
K_REF_CONTOUR = (" The LAST attached image is another frame of this same video: copy from it ONLY the black-and-white picture of the "
                 "dressed woman lying under the board (same dress, same folds). The glowing white lines traced on the board come from "
                 "the FIRST image: the parts that are already traced there are traced here too (same progress, same brightness, same "
                 "thickness), following the outline of the dressed woman; parts not yet traced in the first image stay untraced. ")
K_REF_COULEUR = (" The LAST attached image shows this same dressed woman already coloured in glowing neon on the board: copy exactly its "
                 "colours and shapes (yellow hair, long blue dress, skin colour only on the face and hands, never on the body). Colour "
                 "only the parts that are already coloured in the FIRST image (same progress); the rest keeps only its glowing white "
                 "outline. ")


K_BOUCHE = ("4) MOUTH: his lips are closed and relaxed, as just before he starts talking or just after he has finished his "
            "sentence; same head angle, gaze and expression otherwise; ")


def prompt_cle(k):
    pid, _, _, qui, genre, _ = plan_de(k)
    _, txt = refs_et_texte(qui, pid)
    habillee = pid in PLANS_HABILLES
    ref = REF_PAR_CLE.get(k)
    dref = DESSIN_REF.get(pid)
    return (codex_cles.ENTETE + K_DEBUT + (K_HOMME if 'homme' in qui else '') + (K_ADO if 'ado' in qui else '')
            + (K_ENFANT if 'enfant' in qui else '') + K_DESSINS.get(pid, '')
            + (K_BOUCHE if genre == 'parole' else '') + (K_HABILLEE if habillee else '') + txt
            + ((K_REF_CONTOUR if ref[1] == 'contour' else K_REF_COULEUR) if ref else '')
            + (K_REF_DESSIN if dref is not None and dref != k else '')
            + (K_ANCRE_ENFANT if pid in ANCRE_ENFANT and k != ANCRE_ENFANT[pid][0] else '')
            + (K_FIN_DESSINS if pid in K_DESSINS else K_FIN))


def refs_cle(k):
    pid, qui = plan_de(k)[0], plan_de(k)[3]
    refs, _ = refs_et_texte(qui, pid)
    if k in REF_PAR_CLE: refs = refs + [CLES / f'cle-{REF_PAR_CLE[k][0]:04d}.png']
    dref = DESSIN_REF.get(pid)
    if dref is not None and dref != k: refs = refs + [CLES / f'cle-{dref:04d}.png']
    if pid in ANCRE_ENFANT and k != ANCRE_ENFANT[pid][0]: refs = refs + [ANCRE_ENFANT[pid][1]]   # toujours la DERNIÈRE image
    return [CLES / f'orig-{k:04d}.png'] + refs


# ---------------------------------------------------------------- consignes de Grok
INTRO = (" This is one continuous shot. The extra reference images are exact checkpoints of this same shot at their timestamps: "
         "the video passes through each of them exactly. The room, the furniture and the board stay solid and consistent the whole "
         "time: no warping, no breathing, no wobble; nothing in the background moves, falls or changes shape.")
GENRE = {
    'dessin': (" Only the strokes that are in a later reference frame and not in an earlier one get drawn, by the marker tip, in the "
               "marker's colour: the glowing line appears only exactly where the tip touches the board and grows continuously behind "
               "it, like real ink. No line or drawing fades in, fades out or moves by itself; every other glowing drawing stays exactly "
               "unchanged."),
    # B006 P14 : mots et dessins de plusieurs couleurs essuyés à la main (B004 : dessin bleu au chiffon)
    # 16/11 : dans la source, le chiffon gris n'efface que le mot du haut (« Happy ») ; « Summer! » reste, la main passe devant.
    'effacement': (" Only the glowing strokes that are in an earlier reference frame and missing in a later one get wiped away, exactly "
                   "where the grey cloth in his hand rubs them; every other glowing word and drawing stays exactly unchanged, even when "
                   "the hand passes in front of it; nothing that was wiped ever reappears."),
    'geste': " The glowing drawings stay exactly unchanged; nothing is drawn or erased.",
    'parole': (" The glowing drawings stay exactly unchanged. He speaks French with natural, clearly articulated lip movements that "
               "match every syllable of his words; when he has finished his sentence he closes his mouth and keeps looking at the camera."),
}
PERSONNES = {
    'homme': (" Same man in every frame: same face with warm brown eyes, same short dark-brown hair greying at the temples, same stubble, same royal-blue "
              "top; a man's hands with five fingers and no nail polish; his face keeps its shape while he moves, no morphing."),
    'enfant': (" Same little boy in every frame: same face, same short golden blond tousled hair, same plain light sky-blue pajamas; "
               "small child's hands with five fingers; no morphing."),
    'ado': (" Same teenage boy in every frame: same face, same long straight light-brown hair, same heather-grey hoodie and light-grey "
            "sweatpants; slim boy's hands with five fingers and no nail polish; no morphing."),
}
FIN = (" The camera goes smoothly from the framing of each reference frame to the next exactly as they show, with no extra shake, "
       "no zoom and no camera move that the reference frames do not show. Natural realistic motion. No other person, no extra arm "
       "or hand. No text overlay, no captions, no subtitles, no sticker, no logo, no watermark.")


def plan(pid):
    return next(p for p in PLANS if p[0] == pid)


def plan_de(i):
    return next(p for p in PLANS if p[1] <= i <= p[2])


# 16/11, Raji : « corrige la spirale, tu n'as pas mis les points pour être stable ». P18 (spirale, 58 images) n'avait qu'UN
# repère (2 s : clés 764, 792, 821) : entre deux clés Grok inventait les tours, la spirale changeait de forme. Durée de tirage
# forcée à 5 s -> clés toutes les ~11 images et 4 repères (le maximum) ; le rendu est ensuite ramené aux 58 images du plan.
DUREE_FORCEE = {'P18': 5}


def duree(pid):
    if pid in DUREE_FORCEE: return DUREE_FORCEE[pid]
    _, a, b, _, genre, _ = plan(pid)
    s = (b - a) / FPS
    if genre == 'parole': return max(1, min(15, round(s)))   # parole : étirement proche de 1, la bouche garde le rythme de la voix
    return max(1, min(15, math.ceil(s - 1e-6)))


def cles_plan(pid):
    """Clé t = image de la source à la seconde t du rendu Grok (D secondes étirées sur le plan) : t = 0..D.
    Plans qui parlent : seulement la première et la dernière image (des repères intermédiaires imposeraient à chaque seconde la
    bouche de la dame en norvégien, et Grok ne pourrait plus caler les lèvres sur la phrase française)."""
    _, a, b, _, genre, _ = plan(pid); D = duree(pid)
    if genre == 'parole': return [a, b]
    return [a + round(t * (b - a) / D) for t in range(D + 1)]


def toutes_cles():
    return [k for p in PLANS for k in cles_plan(p[0])]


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


def masque_personnes(im):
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
    """(pire écart de cadrage en %, fidélité des dessins 0..1, (s, dx, dy)) — mêmes mesures que B001 v3."""
    src = Image.open(CLES / f'orig-{k:04d}.png').convert('RGB')
    (s, dx, dy), _ = recaler.estimer(src, im, ZONE, fenetre=60)
    pire = max(abs(s - 1) * 100, abs(dx) / 5, abs(dy) / 5)
    if plan_de(k)[0] in K_DESSINS: return pire, 1.0, (s, dx, dy)   # B005 : dessins remplacés exprès
    zone = np.zeros((H, W), bool); zone[ZONE[1]:ZONE[3], ZONE[0]:ZONE[2]] = True
    zone &= ~(masque_personnes(src) | masque_personnes(im))
    a, b = neon(src) & zone, neon(im) & zone
    if a.sum() < 200: return pire, 1.0, (s, dx, dy)
    noyau = np.ones((15, 15), np.uint8)
    rappel = (a & cv2.dilate(b.astype(np.uint8), noyau).astype(bool)).sum() / max(1, a.sum())
    precision = (b & cv2.dilate(a.astype(np.uint8), noyau).astype(bool)).sum() / max(1, b.sum())
    return pire, float(min(rappel, precision)), (s, dx, dy)


SEUIL_FIDELITE = 0.60   # calibré sur B001 v3 (clé visuellement fidèle : 0,67)


def faire_cle(k, essais=2):
    pid = plan_de(k)[0]
    cible = CLES / f'cle-{k:04d}.png'
    cands = []
    for _ in range(essais):
        n = 1
        while (CLES / f'cle-{k:04d}-candidat{n}.png').exists(): n += 1
        brut = BRUTS / f'codex-{k:04d}.png'
        r = codex(brut, prompt_cle(k), refs_cle(k))
        if not brut.exists():
            print(f'{k} ({pid}) essai {n} : {r}', flush=True)
            if 'limite' in r: break
            continue
        cand = CLES / f'cle-{k:04d}-candidat{n}.png'
        im = Image.open(brut).convert('RGB').resize((W, H), Image.LANCZOS); im.save(cand)
        pire, fid, geo = score(k, im)
        cands.append((pire > 2, -fid if pire <= 2 else pire, cand))
        print(f'{k} ({pid}) essai {n} : {r} | cadrage {geo} écart {pire:.1f} | dessins {fid:.2f}', flush=True)
        if pire <= 2 and fid >= SEUIL_FIDELITE and pid not in ANCRE_ENFANT: break   # P12 : tous les essais, tri par visage ensuite
    if not cands: return f'{k} ({pid}) : AUCUNE clé'
    best = min(cands)[2]
    if not cible.exists() or best.read_bytes() != cible.read_bytes():
        codex_cles.archiver(cible); shutil.copy2(best, cible)
    return f'{k} ({pid}) : gardée {best.name}'


def cles(choix, essais, par):
    ids = []
    for c in choix:
        ids += cles_plan(c) if c[:1] in ('S', 'P') else [int(c)]
    ids = sorted(set(ids or toutes_cles()))
    manquantes = [k for k in ids if not (CLES / f'orig-{k:04d}.png').exists()]
    if manquantes:
        for k, im in images_source(manquantes).items(): im.save(CLES / f'orig-{k:04d}.png')
    with ThreadPoolExecutor(par) as ex:
        for l in ex.map(lambda k: faire_cle(k, essais), ids): print(l, flush=True)


def verif():
    lignes = []
    for p in PLANS:
        ks = [k for k in cles_plan(p[0]) if (CLES / f'cle-{k:04d}.png').exists()]
        if not ks: continue
        for k in ks:
            pire, fid, geo = score(k, Image.open(CLES / f'cle-{k:04d}.png').convert('RGB'))
            ok = pire <= 2 and fid >= SEUIL_FIDELITE
            lignes.append(f"{k} ({p[0]}) {'OK ' if ok else 'ALERTE'} cadrage {geo} écart {pire:.1f} dessins {fid:.2f}")
        TW, TH = 160, 284
        pl = Image.new('RGB', (TW * len(ks), TH * 2), 'white'); d = ImageDraw.Draw(pl)
        for j, k in enumerate(ks):
            pl.paste(Image.open(CLES / f'orig-{k:04d}.png').resize((TW, TH)), (j * TW, 0))
            pl.paste(Image.open(CLES / f'cle-{k:04d}.png').resize((TW, TH)), (j * TW, TH)); d.text((j * TW + 2, 2), str(k), fill='red')
        pl.save(VERIF / f'cles-{p[0]}.jpg', quality=85)
    print('\n'.join(lignes))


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
MAX_REPERES = 4   # kie : « keyframes must contain at most 4 items »
# 15/11 : après 3 essais, Codex rate toujours ces clés de S10-S11 (671 coloriée trop tôt, 787 coloriage chair du nu d'origine) :
# elles ne sont pas données à Grok, qui passe directement des clés voisines, bonnes, l'une à l'autre.
CLES_ECARTEES = set()


def reperes(pid):
    """Au plus MAX_REPERES secondes intermédiaires : on retire tour à tour la clé que ses deux voisines prédisent le mieux.
    Plans qui parlent : aucun repère (début et fin seulement)."""
    if plan(pid)[4] == 'parole': return []
    ks, D = cles_plan(pid), duree(pid)
    ts = [t for t in range(1, D) if ks[t] not in CLES_ECARTEES]
    petite = {t: np.asarray(Image.open(CLES / f'cle-{ks[t]:04d}.png').convert('L').resize((90, 160)), dtype=np.float32) for t in range(D + 1)}
    while len(ts) > MAX_REPERES:
        g = [0] + ts + [D]
        ecart = {t: float(np.abs(petite[t] - (petite[g[j]] + petite[g[j + 2]]) / 2).mean()) for j, t in enumerate(ts)}
        ts.remove(min(ts, key=ecart.get))
    return ts


# 15/11 : en S04 Grok a fait entrer la tête de l'homme (absente de la source et des clés) : le prompt décrivait son visage et ses
# cheveux alors qu'on ne voit que sa main. Plans « mains seules » : on l'interdit noir sur blanc.
MAINS_SEULES = {'P01', 'P02', 'P03', 'P04', 'P05', 'P06', 'P07', 'P08', 'P10', 'P11', 'P13', 'P14', 'P15', 'P16', 'P17', 'P18',
                'P19', 'P20', 'P21', 'P22', 'P23', 'P24'}   # B006 : tout sauf P09 (personne) et P12 (visage du petit garçon)
MAINS_TXT = (" Only hands and forearms are visible in this shot, exactly as in the reference frames: no head, no face, no hair and no "
             "other body part ever enters the frame.")
_GARDE = (" The glowing drawings and the printed sheet stay exactly those of the keyframes: same characters, same lines, same "
          "colours; only the hand moves and the colouring progresses as in the keyframes.")
CONSIGNES_B006 = {p[0]: _GARDE for p in PLANS if p[4] == 'dessin'}
CONSIGNES_B006['P12'] = _GARDE + " The little boy stays the same blond boy in light sky-blue pajamas."
CONSIGNES_B006['P13'] = _GARDE + " The blurry green object holding the marker stays exactly as it is; no person, no head ever enters the frame."
CONSIGNES_B006['P14'] = " The board, its stand and the room stay solid; only the man's hand moves and wipes."
CONSIGNES_GROK_B005 = {
    'P01': " The glowing drawings stay exactly those of the keyframes: same characters, same lines, same colours; only the man's hand moves and the colouring progresses as in the keyframes.",
    'P01b': " The glowing drawings stay exactly those of the keyframes: same characters, same lines, same colours; only the man's hand moves and the colouring progresses as in the keyframes.",
    'P01c': " The glowing drawings stay exactly those of the keyframes: same characters, same lines, same colours; only the man's hand moves and the colouring progresses as in the keyframes.",
    'P02': " The glowing drawings stay exactly those of the keyframes: same characters, same lines, same colours; only the man's hand moves and the colouring progresses as in the keyframes.",
    'P03': " The glowing drawings stay exactly those of the keyframes: same characters, same lines, same colours; only the man's hand moves and the colouring progresses as in the keyframes.",
    'P04': " The little boy draws the glowing Christmas drawings; he stays the same little blond boy in light-blue pajamas.",
    'P06': " The man and the little boy look at the board together; the little boy stays the same blond boy in light-blue pajamas.",
    'P09': " The glowing handwritten French words 'Clique sur le panier' stay exactly the same, sharp and readable the whole time; only the handheld camera moves.",
}


# 16/11 : P21 et P22 (gros plans sur Bob l'éponge), Codex est bloqué par la modération puis dessine un AUTRE personnage
# (grenouille sur la clé 974, monstres sur 996 et 1017 ; cadrage décalé de 4 à 14 %). Ces deux plans finissent sur une vraie coupe
# (sauts 975 et 1018) : on donne à Grok seulement les clés bonnes (indices t en secondes), sans image de fin.
CLES_GARDEES = {'P21': [0, 1], 'P22': [0]}
LIBRE_TXT = (" After the last reference frame, the man's hand keeps tracing the printed black outline of the same cartoon character "
             "in glowing yellow, at the same slow pace: the glowing line appears only where the marker tip touches the board and grows "
             "along the printed black outline behind it, like real ink. The printed drawing never changes; no new character appears.")
for _p in CLES_GARDEES: CONSIGNES_B006[_p] = CONSIGNES_B006.get(_p, '') + LIBRE_TXT


def requete(pid):
    _, a, b, qui, genre, desc = plan(pid)
    prompt = (desc + INTRO + GENRE[genre] + ''.join(PERSONNES[q] for q in ('homme', 'ado', 'enfant') if q in qui)
              + (MAINS_TXT if pid in MAINS_SEULES else '') + CONSIGNES_B006.get(pid, '') + FIN)
    if pid in REPLIQUES:
        prompt += (f' He says in French, in a warm, natural, conversational voice, exactly these words and nothing else: "{REPLIQUES[pid]}" '
                   'Only his voice: no music, no other sound.')
    return cles_plan(pid), duree(pid), prompt


def tirer(pid, dry=False):
    ks, D, prompt = requete(pid)
    cout = D * PRIX_GROK_S
    if dry:
        if plan(pid)[4] == 'parole': rep = []
        elif all((CLES / f'cle-{k:04d}.png').exists() for k in ks): rep = reperes(pid)
        else: rep = list(range(1, D))[:MAX_REPERES]
        return f'{pid} : {D} s, {cout:g} cr, clés {ks}, repères {[(t, ks[t]) for t in rep]}, son {pid in REPLIQUES}\n    {prompt[:300]}…'
    absentes = [k for k in ks if not (CLES / f'cle-{k:04d}.png').exists()]
    if absentes: return f'{pid} : clés absentes {absentes}, rien envoyé'
    sortie = CLIPS / f'{pid}-plan.mp4'
    codex_cles.archiver(sortie)
    if pid in CLES_GARDEES:   # sans image de fin (voir CLES_GARDEES)
        ts = CLES_GARDEES[pid]; u = {t: b002.televerser(CLES / f'cle-{ks[t]:04d}.png') for t in ts}
        entree = {'prompt': prompt[:4096], 'image_urls': [u[0]], 'first_frame_url': u[0], 'aspect_ratio': '9:16',
                  'resolution': '720p', 'duration': D, 'enable_audio': pid in REPLIQUES}
        if len(ts) > 1: entree['keyframes'] = [{'url': u[t], 'timestamp_s': t} for t in ts[1:]]
    else:
        u = [b002.televerser(CLES / f'cle-{k:04d}.png') for k in ks]
        entree = {'prompt': prompt[:4096], 'image_urls': [u[0]], 'first_frame_url': u[0], 'last_frame_url': u[-1],
                  'aspect_ratio': '9:16', 'resolution': '720p', 'duration': D, 'enable_audio': pid in REPLIQUES}
        if D > 1: entree['keyframes'] = [{'url': u[t], 'timestamp_s': t} for t in reperes(pid)]
    t, err = lancer('grok-imagine-video-1-5-preview', entree, cout, f'{pid}-plan')
    if err: return f'{pid} : {err}'
    return f'{pid} : ' + attendre(t, sortie)


# 15/11 : S07 (0,8 s, la source bouge à peine) : deux tirages Grok ratés (bras qui traverse, puis tête qui se retourne) ->
# images refaites par flux optique entre les clés 539 et 563 (gratuit, comme B001 v3 P2).
# 16/11 : P24 (11 images), Grok a fait apparaître la pièce en fantôme (1057-1063) et la bulle se coloriait puis se décolorait
# -> fondu de mouvement entre les clés 1055 et 1065 (gratuit ; le rendu Grok de P24, 4,5 cr, n'est pas utilisé).
CLES_SEULES = {'P04': [(106, 111)], 'P24': [(1055, 1065)]}   # B006 : P04 ne dure que 6 images -> fondu de mouvement entre ses 2 clés, sans Grok (gratuit)
_CLES_SEULES_B005 = {'P07': [(469, 512)], 'P08': [(513, 541)]}   # 16/11 : P09 retiré (caméra qui zoome fort : le fondu doublait les images 590-640) -> Grok
# 16/11 : P02, Grok a fondu la main aux images 76-77 (double image) -> on les remplace par les voisines nettes (gratuit, 2 images).
REMPLACER = {}
_REMPLACER_B005 = {'P02': {76: 75, 77: 78}, 'P09': {670: 669}}   # P09 : la dernière image sautait vers la clé 670 (écart 13)   # B005 : tableaux sans personne, fondu de mouvement entre nos clés (gratuit)
# 16/11, Raji : « à 25 s le mannequin change de cheveux un très court instant ». En P17, la clé de fin (751) a des cheveux plus
# foncés que la clé 725 : Grok bascule vers elle à l'image 746. On garde le rendu jusqu'à 745 et on l'étire sur les 27 images
# du plan (ralenti de 0,78 fois, invisible sur un plan de dos où il fait défiler son téléphone). Gratuit.
ETIRER = {}


def images_plan(pid):
    _, a, b, *_ = plan(pid); ks = cles_plan(pid)
    # 16/11 (choix « Mixte ») : ardoises posées (P07, P08, P09) refaites par coller.py : texte ou dessin fait UNE fois, collé sur
    # chaque image de la vraie vidéo en suivant l'ardoise. Si ce fichier existe, il remplace le rendu du plan.
    colle = T / 'edit' / f'colle-{pid}.npz'
    if colle.exists():
        d = np.load(colle)
        return int(d['a0']), [Image.fromarray(x) for x in d['images']]
    n = b - a + 1; out = []
    if not (CLIPS / f'{pid}-plan.mp4').exists() and CLES_SEULES.get(pid) == [(a, b)]:   # B004 P24 : plan fait sans Grok
        n_ = n; out = [None] * n_
        for i in range(a, b + 1):
            cs = [k for k in ks if a <= k <= b]; j = max(m for m in range(len(cs)) if cs[m] <= i)
            if cs[j] == i: out[i - a] = Image.open(CLES / f'cle-{i:04d}.png').convert('RGB'); continue
            A = np.asarray(Image.open(CLES / f'cle-{cs[j]:04d}.png').convert('RGB'), dtype=np.float32)
            B = np.asarray(Image.open(CLES / f'cle-{cs[j + 1]:04d}.png').convert('RGB'), dtype=np.float32)
            out[i - a] = Image.fromarray(np.clip(interp.intermediaire(A, B, (i - cs[j]) / (cs[j + 1] - cs[j])), 0, 255).astype(np.uint8))
        return a, out
    with av.open(str(CLIPS / f'{pid}-plan.mp4')) as c:
        imgs = [np.asarray(f.to_image().convert('RGB').resize((W, H), Image.LANCZOS), dtype=np.float32) for f in c.decode(video=0)]
    for i in range(n):
        x = i * (len(imgs) - 1) / (n - 1); j = int(x); f = x - j
        im = imgs[j] if f == 0 or j + 1 >= len(imgs) else interp.intermediaire(imgs[j], imgs[j + 1], f)
        out.append(Image.fromarray(np.clip(im, 0, 255).astype(np.uint8)))
    out[0] = Image.open(CLES / f'cle-{ks[0]:04d}.png').convert('RGB')
    if pid not in CLES_GARDEES: out[-1] = Image.open(CLES / f'cle-{ks[-1]:04d}.png').convert('RGB')   # P21, P22 : clé de fin ratée
    for i, j in REMPLACER.get(pid, {}).items(): out[i - a] = out[j - a].copy()
    if pid in ETIRER:   # 16/11 : on jette la fin du rendu (cheveux qui changent) et on étire le reste sur tout le plan
        bon = out[:ETIRER[pid] - a + 1]
        A_ = [np.asarray(im, dtype=np.float32) for im in bon]; m = len(A_)
        out = []
        for i in range(n):
            x = i * (m - 1) / (n - 1); j = int(x); f = x - j
            im = A_[j] if f == 0 or j + 1 >= m else interp.intermediaire(A_[j], A_[j + 1], f)
            out.append(Image.fromarray(np.clip(im, 0, 255).astype(np.uint8)))
    for d0, d1 in CLES_SEULES.get(pid, []):   # passages refaits par flux optique entre les clés, sans Grok
        cs = [k for k in ks if d0 <= k <= d1]
        for i in range(d0, d1 + 1):
            j = max(n for n in range(len(cs)) if cs[n] <= i)
            if cs[j] == i: out[i - a] = Image.open(CLES / f'cle-{i:04d}.png').convert('RGB'); continue
            A = np.asarray(Image.open(CLES / f'cle-{cs[j]:04d}.png').convert('RGB'), dtype=np.float32)
            B = np.asarray(Image.open(CLES / f'cle-{cs[j + 1]:04d}.png').convert('RGB'), dtype=np.float32)
            out[i - a] = Image.fromarray(np.clip(interp.intermediaire(A, B, (i - cs[j]) / (cs[j + 1] - cs[j])), 0, 255).astype(np.uint8))
    return a, out


def assembler():
    """Plans rendus mis bout à bout ; un plan pas encore tiré garde provisoirement l'image source (signalé)."""
    # 15/11 23h : un plan fait sans Grok (CLES_SEULES sur tout le plan, P24 = fiche Tildane) n'est PAS manquant ; sinon
    # l'image source revenait à sa place (la capture fjoro.com était dans la 1re vidéo montée).
    manquants = [p[0] for p in PLANS if not (CLIPS / f'{p[0]}-plan.mp4').exists() and CLES_SEULES.get(p[0]) != [(p[1], p[2])]
                 and p[0] not in REPRISES]   # B008 : une reprise de la créa 6 n'est pas « manquante »
    petites, n = [], 0
    src = None
    with av.open(str(SORTIE), 'w') as out:
        st = out.add_stream('libx264', rate=FPS); st.width, st.height, st.pix_fmt = W, H, 'yuv420p'; st.options = {'crf': '18'}
        def ecrire(im):
            nonlocal n
            petites.append(np.asarray(im.resize((90, 160))).astype(np.float32))
            for pk in st.encode(av.VideoFrame.from_image(im.convert('RGB').resize((W, H)))): out.mux(pk)
            n += 1
        # 15/11 soir : un morceau retouché sur la vraie vidéo (b003_edit.py, Wan 2.7 Video Edit) remplace la version Grok.
        retouche = {}
        # B008 (16/11 soir) : toute la vidéo refaite sur la VRAIE vidéo (b008_edit.py, Wan 2.7 Video Edit) : prioritaire.
        import b008_edit
        for nom in b008_edit.MORCEAUX:
            if (b008_edit.E / f'edit-{nom}.mp4').exists():
                a0, ims = b008_edit.images_morceau(nom); retouche.update({a0 + i: im for i, im in enumerate(ims)})
        # 15/11 nuit, Raji : S16 « il faut le téléphone en main » (la retouche l'avait changé en dessin) et S02 « il faut le
        # produit » (le remplacement avait mis un livre à la place de l'ardoise) -> versions Grok, qui ont le bon contenu.
        GARDER_GROK = set()
        for p in PLANS:
            if p[0] not in GARDER_GROK and all(i in retouche for i in range(p[1], p[2] + 1)):
                for i in range(p[1], p[2] + 1): ecrire(retouche[i])
            elif p[0] in manquants:
                if src is None: src = images_source(range(N_IMAGES))
                for i in range(p[1], p[2] + 1): ecrire(src[i])
            else:
                for im in images_plan(p[0])[1]: ecrire(im)
        for pk in st.encode(): out.mux(pk)
        print('plans pris sur la vraie vidéo retouchée :', [p[0] for p in PLANS if p[0] not in GARDER_GROK and all(i in retouche for i in range(p[1], p[2] + 1))])
    assert n == N_IMAGES, n
    attendues = [p[1] for p in PLANS[1:] if p[0] not in SUITES]   # B007 : un début de morceau n'est pas une coupe
    trouvees = [i for i in range(1, n) if float(np.abs(petites[i] - petites[i - 1]).mean()) > 28]
    print('plans pas encore tirés (image source à la place) :', manquants)
    print('coupes manquantes :', sorted(set(attendues) - set(trouvees)), '| sauts hors coupe :', sorted(set(trouvees) - set(attendues)))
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
    cible = T / 'comparaison-original-vs-B008.mp4'
    codex_cles.archiver(cible)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(SOURCE), '-i', str(SORTIE), '-filter_complex',
                    '[0:v]scale=720:1280,setsar=1,fps=30[a];[1:v]scale=720:1280,setsar=1[b];[a][b]hstack=inputs=2[v]',
                    '-map', '[v]', '-map', '0:a?', '-c:v', 'libx264', '-crf', '20', '-pix_fmt', 'yuv420p', '-c:a', 'aac',
                    '-shortest', str(cible)], check=True)
    print('comparaison :', cible)


def devis():
    tot = 0
    for p in PLANS:
        D = duree(p[0]); tot += D * PRIX_GROK_S
        print(f'{p[0]} : images {p[1]}-{p[2]}, {D} s, {D * PRIX_GROK_S:g} cr, {"+".join(sorted(p[3]))}, {p[4]}, clés {cles_plan(p[0])}')
    print(f'{len(toutes_cles())} clés Codex (gratuit) | Grok un passage : {tot:g} cr | plafond {PLAFOND:g} | engagé : {depense_cumulee():g}')


# ====================================================================================== B007 (16/11 soir)
# Raji, 16/11 : « fais la créa suivante, et n'oublie pas de mettre des points pour que l'IA visualise et fasse les choses
# proprement ; plus il y a de points de repère, mieux c'est ». Ce bloc remplace, pour B007, les plans et la façon de tirer :
# - une clé toutes les ~10 images : un plan de plus de 50 images est découpé en MORCEAUX (un tirage Grok chacun). La 1re image
#   d'un morceau est la dernière clé du morceau précédent, recopiée (continuité du geste, une image figée de 1/30 s) ;
# - repères Grok à la fraction de seconde. Doc kie (lue le 16/11) : 4 repères au plus, chacun > 0 et < durée, au moins 1/3 s
#   entre deux repères. Donc 2 repères sur un tirage de 1 s, 4 sur un tirage de 2 s ;
# - une clé ANCRE par plan avec une personne : toutes les autres clés du plan (et de ses morceaux) recopient la personne
#   (leçon de B006 P12 : sinon chaque clé Codex invente sa propre personne et la tête change) ;
# - dessin de femme nue (557-759) : « la même, habillée » (choix de Raji du 16/11), comme B003 : une clé de référence pour le
#   contour (décalque) et une pour les couleurs, que les autres clés recopient.
# Personnes : la femme -> notre homme (B004, visage P11) ; la fille aux cheveux longs, puis la jeune femme en blanc avec le
# téléphone -> notre ado (B003) ; la petite fille dans le noir -> notre petit garçon (B002). Dessins et décor d'origine.
REPLIQUES = {'P25': "Si tu cherches une idée cadeau pour Noël, pour un anniversaire, ou si tu aimes créer toi-même, prends celle-ci."}
_TABLEAU = " on a transparent LED board on its stand"
PLANS_BRUTS = [
    ('P01', 0, 66, {'homme'}, 'dessin', "Close-up in a dark room: a man's hand colours glowing neon drawings" + _TABLEAU + "."),
    ('P02', 67, 132, {'homme'}, 'dessin', "In a dim room, " + HOMME + ", seen from behind, sits at a desk and draws on a glowing LED board on its stand."),
    ('P03', 133, 189, {'homme'}, 'dessin', "At a dining table, " + HOMME + " draws on a transparent LED board on its stand, in front of a framed picture."),
    ('P04', 190, 291, {'homme'}, 'dessin', "Close-up: a man's hand draws glowing blue flowers and green stems" + _TABLEAU + "."),
    ('P05', 292, 360, {'homme'}, 'dessin', "Close-up: a man's hand draws glowing blue flowers and green stems" + _TABLEAU + "."),
    ('P06', 361, 390, {'homme'}, 'dessin', "Close-up: a man's hand traces glowing yellow lines" + _TABLEAU + "."),
    ('P07', 391, 407, {'homme'}, 'dessin', "Close-up: a man's hand colours in glowing pink" + _TABLEAU + "."),
    ('P08', 408, 433, {'homme'}, 'dessin', "Close-up: a man's hand colours in glowing pink" + _TABLEAU + "."),
    ('P09', 434, 484, {'homme'}, 'geste', "Handheld close-up: a man's hands hold a glowing LED board covered with neon drawings while the light sweeps over it."),
    ('P10', 485, 509, {'homme'}, 'dessin', "Seen from behind and above: " + HOMME + " leans over a glowing LED board on a desk and traces a blue cat drawing."),
    ('P11', 510, 533, {'homme'}, 'dessin', "Close-up: a man's hand traces a cat drawing in glowing blue on a transparent LED board placed over a photo."),
    ('P12', 534, 556, {'homme'}, 'dessin', "Close-up: a man's hand colours a cat drawing in glowing blue on a transparent LED board placed over a photo."),
    ('P13', 557, 602, {'homme'}, 'dessin', "Close-up: a man's hand traces in glowing white the outline of a picture of a seated woman in a long dress, on a transparent LED board in a gold frame."),
    ('P14', 603, 652, {'homme'}, 'dessin', "Close-up: a man's hand traces in glowing white the outline of a picture of a seated woman in a long dress, on a transparent LED board in a gold frame."),
    ('P15', 653, 706, {'homme'}, 'dessin', "Close-up: a man's hand colours in glowing yellow, pink and blue a picture of a seated woman in a long dress, on a transparent LED board in a gold frame."),
    ('P16', 707, 759, {'homme'}, 'geste', "The glowing coloured picture of a seated woman in a long dress on a transparent LED board in a gold frame; the camera moves slowly."),
    ('P17', 760, 809, {'ado'}, 'dessin', "Seen from behind: " + ADO + " sits at a desk and draws on a glowing LED board on its stand."),
    ('P18', 810, 840, {'homme'}, 'geste', "A man's hand sets up a glowing LED board with a blue cat drawing on its stand on a table."),
    ('P19', 841, 892, {'homme'}, 'geste', "Close-up: a glowing LED board with a blue cat drawing on its stand, on a table; handheld."),
    ('P20', 893, 934, {'homme', 'ado'}, 'geste', "On a wooden floor: a man's hand holds out a tablet and markers toward " + ADO + ", standing, who holds a transparent LED board on its stand; only hands, arms and the boy's body below the chest are visible."),
    ('P21', 935, 963, {'ado'}, 'geste', "On a sofa by a table: " + ADO + " sits and scrolls on a smartphone; only his legs, hands and the phone are visible."),
    ('P22', 964, 997, {'enfant'}, 'dessin', "In a dark room, seen from behind: " + ENFANT + " draws on a glowing LED board on its stand."),
    ('P23', 998, 1026, {'homme'}, 'dessin', "Close-up: a man's hand colours a cat drawing in glowing blue on a transparent LED board placed over a photo."),
    ('P24', 1027, 1076, {'homme'}, 'effacement', "Close-up: a man's hand quickly wipes a glowing blue cat drawing off a transparent LED board with a grey cloth."),
    ('P25', 1077, 1254, {'homme'}, 'parole', "At a kitchen table, " + HOMME + " looks into the camera and talks, next to a glowing LED board covered with neon drawings on its stand."),
]
MORCEAU_MAX = 50   # images par tirage : 6 clés (début, 4 repères, fin) -> une clé toutes les 10 images au plus
PLANS, SUITES, MERE = [], {}, {}
for _pid, _a, _b, _qui, _genre, _desc in PLANS_BRUTS:
    _n = _b - _a + 1
    _k = 1 if _genre == 'parole' else math.ceil(_n / MORCEAU_MAX)
    _bornes = [_a - 1 + round(j * _n / _k) for j in range(_k + 1)]   # fin de chaque morceau
    for j in range(_k):
        _id = _pid if j == 0 else _pid + 'bcdefgh'[j - 1]
        PLANS.append((_id, _bornes[j] + 1, _bornes[j + 1], _qui, _genre, _desc))
        MERE[_id] = _pid
        if j: SUITES[_id] = PLANS[-2][0]

MAINS_SEULES = {'P01', 'P04', 'P05', 'P06', 'P07', 'P08', 'P09', 'P11', 'P12', 'P13', 'P14', 'P15', 'P16', 'P18', 'P19', 'P20',
                'P23', 'P24'}
MAINS_TXT_PLANS = MAINS_SEULES - {'P20'}   # P20 : on voit aussi le corps de l'ado (sans tête)
ADO_DE_DOS = {'P17': ICI.parent / 'B003-ardoise' / '_travail' / 'mannequins' / 'ado-de-dos-833.png'}
ANCRE_ENFANT, CLES_GARDEES, CLES_SEULES, REMPLACER, ETIRER, DUREE_FORCEE, K_DESSINS, DESSIN_REF = {}, {}, {}, {}, {}, {}, {}, {}

# Précisions par plan pour Codex (qui devient qui quand il y a deux personnes ou une adulte qui devient l'ado).
K_QUI = {
    'P20': ("PEOPLE IN THIS FRAME: the person standing in white clothes (only her body below the chest, her legs and her hands are "
            "visible) becomes OUR TEENAGE BOY: only his body below the chest, legs and hands, in a plain heather-grey hoodie and "
            "light-grey sweatpants, white socks. Every other hand or arm (the ones holding the tablet and the markers, including "
            "the dark sleeve) becomes OUR MAN's hand or arm, in his royal-blue sleeves. No head or face is visible. "),
    'P21': ("PEOPLE IN THIS FRAME: the person sitting with the phone (an adult in white, only her legs and hands visible) becomes OUR "
            "TEENAGE BOY: only his legs and hands, in light-grey sweatpants and a heather-grey hoodie sleeve, slim boy's hands with "
            "short natural nails holding the same phone. No head or face is visible. "),
    'P02': "The woman is seen from behind: show OUR MAN from behind at the same place and size: the back of his head with short dark-brown hair greying at the temples, royal-blue top. ",
    'P10': "The woman is seen from behind and above: show OUR MAN from the same angle: the top and back of his head with short dark-brown hair greying at the temples, royal-blue top. ",
}

# Dessin nu -> la même, habillée (choix de Raji, 16/11). Références : contour (décalque) et couleurs.
HABILLES_MERES = {'P13', 'P14', 'P15', 'P16'}
PLANS_HABILLES = {p[0] for p in PLANS if MERE[p[0]] in HABILLES_MERES}
K_HABILLEE = (
    "5) the black-and-white picture of a seated woman under the transparent board, and every glowing line traced or coloured over "
    "it, show the same woman in exactly the same seated pose, place and size, but FULLY DRESSED in a long, loose, modest dress "
    "with long sleeves and a high neckline that covers her from the neck to the ankles: no bare back, no bare shoulders, no bare "
    "legs, no nudity at all. Keep exactly how far the glowing tracing or colouring has progressed in the original (the same parts "
    "already traced or coloured, the others not yet). Where the original colours her skin in pink, colour the dress in soft pink "
    "(skin colour only on the face and hands); the hair stays yellow and the drape stays blue; ")
K_REF_CONTOUR = (" The LAST attached image is another frame of this same video: copy from it ONLY the black-and-white picture of the "
                 "dressed seated woman under the board (same dress, same folds). The glowing white lines traced on the board come "
                 "from the FIRST image: the parts already traced there are traced here too (same progress, brightness and thickness), "
                 "following the outline of the dressed woman; parts not yet traced in the first image stay untraced. ")
K_REF_COULEUR = (" The LAST attached image shows this same dressed seated woman already coloured in glowing neon on the board: copy "
                 "exactly its colours and shapes (yellow hair, soft pink long dress, blue drape, skin colour only on the face and "
                 "hands). Colour only the parts already coloured in the FIRST image (same progress); the rest keeps only its glowing "
                 "white outline. ")
# 16/11 : la 1re réf. du contour (642) sortait avec la robe déjà coloriée en rose, alors qu'à ce moment la source n'a que le
# tracé blanc -> consigne explicite pour les plans du décalque (P13, P14).
K_HAB_CONTOUR = ("IN THIS FRAME NOTHING IS COLOURED YET: the printed picture under the board stays black and white (grey tones), the "
                 "dress included; the only glow on it is the white traced outline, exactly as far as in the original. No pink, no "
                 "yellow, no blue on the woman. ")
K_FIN_HABILLEE = (
    "Apart from the picture of the woman changed in 5), everything stays pixel-identical: same framing and camera angle, same light "
    "and colours, the clear acrylic LED board, its frame and glowing edge, the markers, the furniture and decor. Hands look like "
    "real hands filmed with an iPhone. No added caption, no logo, no watermark.")
K_ANCRE = (" The LAST attached image is another frame of this same shot, already edited: every person in it must look EXACTLY the "
           "same here: the same face, the same haircut, hair colour and length, the same hands (no nail polish, no rings), the same "
           "clothes and sleeves; only seen from this frame's camera angle, pose and expression. Copy nothing else from it: the "
           "framing, the drawings and the background come from the FIRST image. ")


def duree(pid):
    _, a, b, _, genre, _ = plan(pid)
    s = (b - a) / FPS
    if genre == 'parole': return max(1, min(15, round(s)))
    return max(1, min(15, math.ceil(s - 1e-6)))


def temps_cles(pid):
    """Horodatages (s) des clés dans le tirage : 0, repères à intervalles égaux, D. Repères : au plus 4 et 3D - 1 (1/3 s d'écart)."""
    _, a, b, _, genre, _ = plan(pid); D = duree(pid)
    if genre == 'parole': return [0.0, float(D)]
    R = max(0, min(MAX_REPERES, 3 * D - 1, b - a - 1))
    ts = [round(j * D / (R + 1), 3) for j in range(R + 2)]
    rep = ts[1:-1]
    assert all(y - x >= 1 / 3 - 1e-9 for x, y in zip(rep, rep[1:])), (pid, ts)
    return ts


def cles_plan(pid):
    _, a, b, *_ = plan(pid); D = duree(pid)
    return [a + round(t / D * (b - a)) for t in temps_cles(pid)]


def toutes_cles():
    return [k for p in PLANS for j, k in enumerate(cles_plan(p[0])) if not (j == 0 and p[0] in SUITES)]


def reperes(pid):
    return list(range(1, len(cles_plan(pid)) - 1))


# Ancres : 1re clé du plan (mère) pour chaque plan avec une personne, sauf les plans du dessin habillé (références à part).
ANCRE = {p[0]: p[1] for p in PLANS if p[0] == MERE[p[0]] and p[3] and MERE[p[0]] not in HABILLES_MERES}
REF_CONTOUR = min((k for p in PLANS if MERE[p[0]] == 'P14' for k in cles_plan(p[0])), key=lambda k: abs(k - 640))
REF_COULEUR = max(k for p in PLANS if MERE[p[0]] == 'P15' for k in cles_plan(p[0]))
REF_PAR_CLE = {}
for _p in PLANS:
    if MERE[_p[0]] in HABILLES_MERES:
        for _k in cles_plan(_p[0]):
            _r = (REF_CONTOUR, 'contour') if MERE[_p[0]] in ('P13', 'P14') else (REF_COULEUR, 'couleur')
            if _k not in (REF_CONTOUR, REF_COULEUR): REF_PAR_CLE[_k] = _r


def prompt_cle(k):
    pid, _, _, qui, genre, _ = plan_de(k); m = MERE[pid]
    _, txt = refs_et_texte(qui, m)
    ref = REF_PAR_CLE.get(k)
    hab = pid in PLANS_HABILLES
    ancre = m in ANCRE and k != ANCRE[m] and not hab
    return (codex_cles.ENTETE + K_DEBUT + (K_HOMME if 'homme' in qui else '') + (K_ADO if 'ado' in qui else '')
            + (K_ENFANT if 'enfant' in qui else '') + K_QUI.get(m, '') + (K_BOUCHE if genre == 'parole' else '')
            + (K_HABILLEE if hab else '') + (K_HAB_CONTOUR if MERE[pid] in ('P13', 'P14') else '') + txt
            + ((K_REF_CONTOUR if ref[1] == 'contour' else K_REF_COULEUR) if ref else '')
            + (K_ANCRE if ancre else '') + (K_FIN_HABILLEE if hab else K_FIN))


def refs_cle(k):
    pid, qui = plan_de(k)[0], plan_de(k)[3]; m = MERE[pid]
    refs, _ = refs_et_texte(qui, m)
    if k in REF_PAR_CLE: refs = refs + [CLES / f'cle-{REF_PAR_CLE[k][0]:04d}.png']
    elif m in ANCRE and k != ANCRE[m] and pid not in PLANS_HABILLES: refs = refs + [CLES / f'cle-{ANCRE[m]:04d}.png']
    return [CLES / f'orig-{k:04d}.png'] + refs


_score_b006 = score


def score(k, im):
    if plan_de(k)[0] in PLANS_HABILLES:   # dessin changé exprès : on ne mesure que le cadrage
        src = Image.open(CLES / f'orig-{k:04d}.png').convert('RGB')
        (s, dx, dy), _ = recaler.estimer(src, im, ZONE, fenetre=60)
        return max(abs(s - 1) * 100, abs(dx) / 5, abs(dy) / 5), 1.0, (s, dx, dy)
    return _score_b006(k, im)


def cles(choix, essais, par):
    """Phase 1 : ancres et références du dessin habillé ; phase 2 : toutes les autres clés (elles en ont besoin)."""
    ids = []
    for c in choix:
        ids += cles_plan(c) if c[:1] in ('S', 'P') else [int(c)]
    ids = sorted(set(ids or toutes_cles()) - {p[1] for p in PLANS if p[0] in SUITES})
    manquantes = [k for k in ids if not (CLES / f'orig-{k:04d}.png').exists()]
    if manquantes:
        for k, im in images_source(manquantes).items(): im.save(CLES / f'orig-{k:04d}.png')
    phase1 = [k for k in ids if k in set(ANCRE.values()) | {REF_CONTOUR, REF_COULEUR}]
    phase2 = [k for k in ids if k not in phase1]
    for lot in (phase1, phase2):
        with ThreadPoolExecutor(par) as ex:
            for l in ex.map(lambda k: faire_cle(k, essais), lot): print(l, flush=True)


_GARDE = (" The glowing drawings stay exactly those of the keyframes: same lines, same colours; only the hand moves and the "
          "drawing or colouring progresses exactly as in the keyframes.")
CONSIGNES_B007 = {p[0]: _GARDE for p in PLANS if p[4] == 'dessin'}
for _p in PLANS:
    if _p[0] in PLANS_HABILLES:
        CONSIGNES_B007[_p[0]] = CONSIGNES_B007.get(_p[0], '') + (" The picture under the board shows a seated woman in a long "
                                                                 "modest dress the whole time; it never changes.")
    if MERE[_p[0]] == 'P20': CONSIGNES_B007[_p[0]] = " No head or face ever enters the frame; the teenage boy stays in grey hoodie and grey sweatpants."
    if MERE[_p[0]] == 'P21': CONSIGNES_B007[_p[0]] = " No head or face ever enters the frame; the boy's hands keep scrolling the same phone."


def requete(pid):
    _, a, b, qui, genre, desc = plan(pid); m = MERE[pid]
    prompt = (desc + INTRO + GENRE[genre] + ''.join(PERSONNES[q] for q in ('homme', 'ado', 'enfant') if q in qui)
              + (MAINS_TXT if m in MAINS_TXT_PLANS else '') + CONSIGNES_B007.get(pid, '') + FIN)
    if m in REPLIQUES:
        prompt += (f' He says in French, in a warm, natural, conversational voice, exactly these words and nothing else: "{REPLIQUES[m]}" '
                   'Only his voice: no music, no other sound.')
    return cles_plan(pid), duree(pid), prompt


def tirer(pid, dry=False):
    ks, D, prompt = requete(pid); ts = temps_cles(pid)
    cout = D * PRIX_GROK_S
    if dry:
        return f'{pid} : {D} s, {cout:g} cr, clés {ks}, temps {ts}, suite de {SUITES.get(pid)}, son {MERE[pid] in REPLIQUES}'
    if pid in SUITES:   # 1re image du morceau = dernière clé du morceau précédent (continuité)
        prec = CLES / f'cle-{ks[0] - 1:04d}.png'; cible = CLES / f'cle-{ks[0]:04d}.png'
        if not prec.exists(): return f'{pid} : clé {ks[0] - 1} du morceau précédent absente, rien envoyé'
        if not cible.exists() or cible.read_bytes() != prec.read_bytes():
            codex_cles.archiver(cible); shutil.copy2(prec, cible)
    absentes = [k for k in ks if not (CLES / f'cle-{k:04d}.png').exists()]
    if absentes: return f'{pid} : clés absentes {absentes}, rien envoyé'
    sortie = CLIPS / f'{pid}-plan.mp4'
    codex_cles.archiver(sortie)
    u = [b002.televerser(CLES / f'cle-{k:04d}.png') for k in ks]
    entree = {'prompt': prompt[:4096], 'image_urls': [u[0]], 'first_frame_url': u[0], 'last_frame_url': u[-1],
              'aspect_ratio': '9:16', 'resolution': '720p', 'duration': D, 'enable_audio': MERE[pid] in REPLIQUES}
    if len(ks) > 2: entree['keyframes'] = [{'url': u[j], 'timestamp_s': ts[j]} for j in range(1, len(ks) - 1)]
    t, err = lancer('grok-imagine-video-1-5-preview', entree, cout, f'{pid}-plan')
    if err: return f'{pid} : {err}'
    return f'{pid} : ' + attendre(t, sortie)


# ====================================================================================== B008 (16/11 soir)
# Créa n°8 (pub Lekverk 998841653226228, 34,2 s). Raji, 16/11 : « ok ça va faire ça » (reprendre ce qu'on a déjà fait) et « la
# dame, n'oublie pas que c'est toujours l'homme, l'homme qu'on a validé ». Plafond 230 cr (choix de Raji).
# Vérifié image par image : 4 passages sont les mêmes images que des plans de notre créa 6 -> REPRISES (nos images finales, 0 cr).
# Les parties neuves qui touchent une reprise partent (ou finissent) sur l'image même de notre créa 6 : CLES_FIXES (raccord
# invisible, et ancre de la personne). Tout le reste suit la méthode B007 : une clé toutes les 10 images au plus, ancre par plan.
REPLIQUES = {}
B006F = ICI.parent / 'B006-ardoise' / 'B006-version-finale.mp4'
REPRISES = {'R01': (B006F, 705), 'R02': (B006F, 353), 'R06': (B006F, 315), 'R11': (B006F, 764)}   # plan -> (vidéo, 1re image)
CLES_FIXES = {59: (B006F, 763), 404: (B006F, 348), 778: (B006F, 764)}                             # clé B008 -> (vidéo, image)
_TAB = " on a transparent LED board on its stand"
PLANS_BRUTS = [
    ('R01', 0, 58, set(), 'reprise', "B006 P17 (Practice 2x2), images 705-763"),
    ('P01', 59, 119, {'homme'}, 'dessin', "A man's hand writes 2x2 and draws a small heart in glowing green on a transparent LED board lying on a wooden table, under the glowing word Practice."),
    ('R02', 120, 222, set(), 'reprise', "B006 P12 (petit garçon), images 353-455"),
    ('P03', 223, 284, {'homme'}, 'dessin', "In a room lit by slowly colour-changing ambient light, a man's hand draws" + _TAB + " covered with glowing neon drawings, markers in front."),
    ('P04', 285, 297, {'homme'}, 'dessin', "In a room lit by red then purple ambient light, a man's hand draws" + _TAB + " covered with glowing neon drawings."),
    ('P05', 298, 369, set(), 'geste', "A glowing LED board on its stand with handwritten neon words and drawings, on a granite kitchen counter with a row of markers in front; the camera moves back."),
    ('R06', 370, 403, set(), 'reprise', "B006 P11 (chiot), images 315-348"),
    ('P06', 404, 427, {'homme'}, 'dessin', "Close-up: a man's hand traces the outline of a puppy drawing in glowing yellow on a transparent LED board placed over a printed colouring sheet."),
    ('P07', 428, 540, {'homme'}, 'dessin', "A man's hand writes and draws in glowing neon colours" + _TAB + ", a clear bag of markers in front; handheld."),
    ('P08', 541, 606, {'enfant'}, 'dessin', "Seen from above, on a carpet: " + ENFANT + " sits and draws with a marker and his finger on a glowing LED board covered with colourful drawings and numbers."),
    ('P09', 607, 728, {'enfant'}, 'geste', "On a bed with a pink blanket, seen from behind and above: " + ENFANT + " sits and plays on a tablet."),
    ('P10', 729, 743, {'enfant'}, 'geste', "Close, from behind and above, on a bed with a pink blanket: " + ENFANT + " plays on a tablet; handheld."),
    ('P11', 744, 778, {'homme'}, 'dessin', "A man's hand starts drawing a glowing yellow spiral" + _TAB + ", a cardboard box behind."),
    ('R11', 779, 826, set(), 'reprise', "B006 P18 (spirale), images 764-811"),
    ('P12', 827, 940, {'homme'}, 'dessin', "A man's hand writes and draws in glowing yellow and orange on a transparent LED board lying on a wooden table (a word, a heart, a sun), markers on its stand."),
    ('P13', 941, 1021, {'homme'}, 'dessin', "A man's hand draws in glowing blue and green" + _TAB + ", on a rug."),
]
PLANS, SUITES, MERE = [], {}, {}
for _pid, _a, _b, _qui, _genre, _desc in PLANS_BRUTS:
    _n = _b - _a + 1
    _k = 1 if _genre in ('parole', 'reprise') else math.ceil(_n / MORCEAU_MAX)
    _bornes = [_a - 1 + round(j * _n / _k) for j in range(_k + 1)]
    for j in range(_k):
        _id = _pid if j == 0 else _pid + 'bcdefgh'[j - 1]
        PLANS.append((_id, _bornes[j] + 1, _bornes[j + 1], _qui, _genre, _desc))
        MERE[_id] = _pid
        if j: SUITES[_id] = PLANS[-2][0]

MAINS_SEULES = {'P01', 'P03', 'P04', 'P06', 'P07', 'P11', 'P12', 'P13'}
MAINS_TXT_PLANS = set(MAINS_SEULES)
ADO_DE_DOS, HABILLES_MERES, PLANS_HABILLES, REF_PAR_CLE = {}, set(), set(), {}
REF_CONTOUR = REF_COULEUR = None
K_HAB_CONTOUR = ''
K_QUI = {
    'P08': "The toddler is seen from above: show OUR LITTLE BOY from the same angle (his blond head from above, his hands, his legs), in plain light sky-blue pajamas. ",
    'P09': "The little dark-haired girl in a patterned onesie, seen from behind, becomes OUR LITTLE BOY seen from behind at the same place and size (short golden blond tousled hair, plain light sky-blue pajamas), holding the same tablet. ",
    'P10': "The little dark-haired girl in a patterned onesie, seen from behind, becomes OUR LITTLE BOY seen from behind at the same place and size (short golden blond tousled hair, plain light sky-blue pajamas), holding the same tablet. ",
}


def duree(pid):
    _, a, b, _, genre, _ = plan(pid)
    if genre == 'reprise': return 0
    s = (b - a) / FPS
    if genre == 'parole': return max(1, min(15, round(s)))
    return max(1, min(15, math.ceil(s - 1e-6)))


_temps_b007 = temps_cles


def temps_cles(pid):
    return [] if plan(pid)[4] == 'reprise' else _temps_b007(pid)


def toutes_cles():
    return [k for p in PLANS for j, k in enumerate(cles_plan(p[0]))
            if not (j == 0 and p[0] in SUITES) and k not in CLES_FIXES]


# Ancres : 1re clé du plan, ou la clé fixe (notre image de la créa 6) quand le plan touche une reprise.
ANCRE = {p[0]: p[1] for p in PLANS if p[0] == MERE[p[0]] and p[3]}
ANCRE.update({'P01': 59, 'P06': 404, 'P11': 778})


def image_video(video, i):
    with av.open(str(video)) as c:
        for j, f in enumerate(c.decode(video=0)):
            if j == i: return f.to_image().convert('RGB').resize((W, H), Image.LANCZOS)
    raise ValueError(f'image {i} absente de {video}')


def extraire_fixes():
    for k, (v, i) in CLES_FIXES.items():
        cible = CLES / f'cle-{k:04d}.png'
        if not cible.exists(): image_video(v, i).save(cible)


_cles_b007 = cles


def cles(choix, essais, par):
    extraire_fixes()
    if not choix: choix = [str(k) for k in toutes_cles()]
    ids = []
    for c in choix:
        ids += cles_plan(c) if c[:1] in ('S', 'P') else [int(c)]
    ids = [k for k in ids if k not in CLES_FIXES]
    return _cles_b007([str(k) for k in sorted(set(ids))], essais, par)


_tirer_b007 = tirer


def tirer(pid, dry=False):
    if plan(pid)[4] == 'reprise': return f'{pid} : reprise de la créa 6, rien à tirer'
    extraire_fixes()
    return _tirer_b007(pid, dry)


_images_plan_b006 = images_plan


def images_plan(pid):
    _, a, b, *_ = plan(pid)
    if pid in REPRISES:
        v, i0 = REPRISES[pid]; n = b - a + 1; out = []
        with av.open(str(v)) as c:
            for j, f in enumerate(c.decode(video=0)):
                if j >= i0 + n: break
                if j >= i0: out.append(f.to_image().convert('RGB').resize((W, H), Image.LANCZOS))
        assert len(out) == n, (pid, len(out), n)
        return a, out
    a, out = _images_plan_b006(pid)
    # 16/11 : la dernière image forcée sur la clé Codex faisait un saut d'une image avant la coupe (606 : 38 contre 6 dans la
    # source), et répétait la clé au raccord de deux morceaux (333 = 334 pendant le recul rapide de la caméra). On garde la
    # dernière image de Grok ; la clé reste seulement en première image (le morceau suivant part d'elle).
    if (CLIPS / f'{pid}-plan.mp4').exists() and pid not in CLES_SEULES:
        with av.open(str(CLIPS / f'{pid}-plan.mp4')) as c:
            for f in c.decode(video=0): der = f
        out[-1] = der.to_image().convert('RGB').resize((W, H), Image.LANCZOS)
    return a, out


_GARDE = (" The glowing drawings stay exactly those of the keyframes: same lines, same colours; only the hand moves and the "
          "drawing or colouring progresses exactly as in the keyframes.")
CONSIGNES_B007 = {p[0]: _GARDE for p in PLANS if p[4] == 'dessin'}
for _p in PLANS:
    if MERE[_p[0]] in ('P08', 'P09', 'P10'):
        CONSIGNES_B007[_p[0]] = CONSIGNES_B007.get(_p[0], '') + " The child stays the same little blond boy in plain light sky-blue pajamas the whole time."
    if MERE[_p[0]] == 'P05':
        CONSIGNES_B007[_p[0]] = " No person and no hand ever enters the frame; the glowing words and drawings never change."


# 16/11 soir : les scènes avec une personne viennent de la vraie vidéo retouchée (b008_edit.py) ; la scène de la tablette est en
# deux morceaux retouchés séparément (T09a 607-667, E09b 668-743) : saut de 7,5 à l'image 668 (0,8 dans la source). On remplace
# les images 665-670 par un fondu de mouvement entre 664 et 671 (interp.intermediaire), gratuit.
LISSER = [(664, 671)]
_assembler_b006 = assembler


def assembler():
    _assembler_b006()
    if not LISSER: return
    import numpy as np
    tmp = SORTIE.with_name(SORTIE.stem + '-lisse.mp4')
    garde = {}
    voulues = {i for a, b in LISSER for i in (a, b)}
    with av.open(str(SORTIE)) as c:
        for i, f in enumerate(c.decode(video=0)):
            if i in voulues: garde[i] = np.asarray(f.to_image().convert('RGB'), dtype=np.float32)
    with av.open(str(SORTIE)) as c, av.open(str(tmp), 'w') as out:
        st = out.add_stream('libx264', rate=FPS); st.width, st.height, st.pix_fmt = W, H, 'yuv420p'; st.options = {'crf': '18'}
        for i, f in enumerate(c.decode(video=0)):
            im = f.to_image().convert('RGB')
            for a, b in LISSER:
                if a < i < b:
                    im = Image.fromarray(np.clip(interp.intermediaire(garde[a], garde[b], (i - a) / (b - a)), 0, 255).astype(np.uint8))
            for pk in st.encode(av.VideoFrame.from_image(im)): out.mux(pk)
        for pk in st.encode(): out.mux(pk)
    tmp.replace(SORTIE)
    print('raccords lissés :', LISSER)

# ====================================================================================== B008 v4 (16/11 ~21h30)
# Raji : « avant avec Grok les scènes sans mannequin tu y arrivais à la perfection, réapprends comment tu faisais ». Mesuré :
# Grok NE respecte PAS les repères à la fraction de seconde (0,67 s placé à 0,92 s, 1,2 s à 1,38 s…) -> main au mauvais
# endroit au mauvais moment. Créa 6 (validée) : repères aux SECONDES ENTIÈRES, respectés exactement ; spirale : tirage allongé
# pour plus de repères. Retour à cette méthode : repères entiers, une clé toutes les ~15 images (durée de tirage = images / 15),
# morceaux de 60 images au plus (4 s de tirage, 3 repères). Scènes d'enfants (vraie vidéo) et reprises de la créa 6 : inchangées.
MORCEAU_MAX = 60
PAS_CLE = 15
PLANS, SUITES, MERE = [], {}, {}
for _pid, _a, _b, _qui, _genre, _desc in PLANS_BRUTS:
    _n = _b - _a + 1
    _k = 1 if _genre in ('parole', 'reprise') else math.ceil(_n / MORCEAU_MAX)
    _bornes = [_a - 1 + round(j * _n / _k) for j in range(_k + 1)]
    for j in range(_k):
        _id = _pid if j == 0 else _pid + 'bcdefgh'[j - 1]
        PLANS.append((_id, _bornes[j] + 1, _bornes[j + 1], _qui, _genre, _desc))
        MERE[_id] = _pid
        if j: SUITES[_id] = PLANS[-2][0]
ANCRE = {p[0]: p[1] for p in PLANS if p[0] == MERE[p[0]] and p[3]}
ANCRE.update({'P01': 59, 'P06': 404, 'P11': 778})
CONSIGNES_B007 = {p[0]: _GARDE for p in PLANS if p[4] == 'dessin'}
for _p in PLANS:
    if MERE[_p[0]] in ('P08', 'P09', 'P10'):
        CONSIGNES_B007[_p[0]] = CONSIGNES_B007.get(_p[0], '') + " The child stays the same little blond boy in plain light sky-blue pajamas the whole time."
    if MERE[_p[0]] == 'P05':
        CONSIGNES_B007[_p[0]] = " No person and no hand ever enters the frame; the glowing words and drawings never change."


def duree(pid):
    _, a, b, _, genre, _ = plan(pid)
    if genre == 'reprise': return 0
    return max(1, min(5, math.ceil((b - a) / PAS_CLE)))


def temps_cles(pid):
    """Repères aux secondes ENTIÈRES (0, 1, …, D) : seuls respectés exactement par Grok (mesuré le 16/11)."""
    if plan(pid)[4] == 'reprise': return []
    return [float(t) for t in range(duree(pid) + 1)]

# 16/11 ~22h : P12b refait aux secondes entières a inventé un soleil à grands rayons, un cœur tordu et une main au milieu de
# l'ardoise (images 892-926), alors que les clés Codex étaient justes. La version précédente de ce passage (v3) était propre ->
# on reprend ses images 884-940 (B008-v3-reserve.mp4 = notre version finale v3), gratuit.
REPRISES['P12b'] = (T / 'B008-v3-reserve.mp4', 884)
LISSER = [(664, 671), (881, 887)]   # 884 : raccord P12 (nouveau) / P12b (v3), saut 6,2

# 16/11 ~22h45 : scènes de mains / d'ardoises = VRAIE image du concurrent partout, sauf la main (notre rendu recalé) et les
# sous-titres (composer.py). Si _travail/edit/compo-<plan>.npz existe, il remplace le rendu du plan. P04 (lumière qui change
# trop vite, recalage impossible -> dessins en double) reste en rendu Grok.
_images_plan_v4 = images_plan


def images_plan(pid):
    f = T / 'edit' / f'compo-{pid}.npz'
    if f.exists():
        d = np.load(f)
        return int(d['a0']), [Image.fromarray(x) for x in d['images']]
    return _images_plan_v4(pid)


# ====================================================================================== B008 v6 (16/11 ~23h30)
# Raji : « fais exactement la même [que le concurrent] sans sous-titres, rien ne change d'autre ; ne refais pas les scènes avec
# les mannequins ; fais scène par scène, petit à petit, c'est peut-être ça qui bug ; c'était bien avec Grok 1,5 », « mets la main
# de l'homme ». Méthode de la créa 6 (validée) : UN tirage Grok par scène (plus de morceaux : l'image figée au raccord de deux
# morceaux est un défaut de plus), repères aux SECONDES ENTIÈRES, tirage allongé pour avoir le maximum de repères (4 : kie) ->
# 6 clés réparties régulièrement sur la scène. Une scène à la fois : clés Codex, contrôle à l'œil, tirage, contrôle, avis de Raji.
# Le rendu v5 (vraie image + main collée, compo-<plan>.npz) d'une scène refaite ici est mis de côté (compo-<plan>-v5.npz).
SCENES_V6 = {'P01': 5,   # scène -> durée du tirage en secondes (P01 : 61 images, clés 59, 71, 83, 95, 107, 119)
             'P03': 1, 'P03b': 2, 'P03c': 2,
             # 16/11 ~23h30, Raji (P01 et P03 vus) : « ok fais tout le reste de la vidéo d'un coup ».
             'P04': 1, 'P04b': 1, 'P06': 2, 'P07': 5, 'P11': 3, 'P12': 3, 'P12b': 5, 'P13': 5}
# P03 : la lumière de la pièce change de couleur D'UN COUP (en une image) : cyan, jaune-vert à 235, bleu à 260. Un tirage qui
# traverse ce changement le fait en fondu et fait des taches (v4/v5). Chaque changement = une coupe : un tirage par couleur,
# chacun partant de sa propre clé (ce ne sont PAS des suites : pas de clé recopiée). P04 : rouge puis violet à 292.
# P12 : le cœur se dessine en direct (827-852) -> clé toutes les ~10 images ; coupé à 859, pendant le geste rapide (flou) de la
# main qui remonte en haut à gauche, où elle reste ensuite (clé toutes les ~16 images).
COUPES_V6 = {'P03': [235, 260], 'P04': [292], 'P12': [859]}
LUMIERE_V6 = {'P03', 'P04'}
# P05 (ardoise seule, la caméra recule) : on GARDE la v5 = les vraies images du concurrent, sous-titres effacés (compo-P05*.npz) :
# c'est déjà exactement la source, sans personne à remplacer. 0 crédit.
PLAFOND = 850.0   # 16/11, Raji : « t'inquiète, les crédits utilise selon ton besoin, je vais recharger si besoin »
# Descriptions revues à l'œil sur la source (images 55-123) : « Practice 2x2 » est DÉJÀ écrit au début de P01 ; la main entre
# par le haut à gauche, trace seulement le petit cœur sous 2x2 et ressort ; l'autre main reste posée en bas à gauche.
DESC_V6 = {
    'P01': ("Top-down view of a transparent LED board lying on a wooden table, the words 'Practice' and '2x2' already glowing "
            "green on it. A man's hand in a royal-blue sleeve comes in from the top left with a white marker, draws one small glowing "
            "green heart under '2x2', then moves back out at the top left. His other hand rests still on the table at the bottom "
            "left the whole time."),
    'P03': ("In a dark room lit only by the coloured glow of an LED light strip on the wall, a transparent LED board on its "
            "stand covered with glowing neon Halloween drawings (a spider web, a pumpkin, the word Halloween, a broom), a bag of "
            "markers in front. In the blurry foreground at the bottom right, a man's hand and forearm, out of focus and close to "
            "the camera, draw slowly near the bottom right of the board."),
    'P04': ("In a dark room lit only by the coloured glow of an LED light strip on the wall, a transparent LED board on its "
            "stand with glowing neon Halloween drawings, a bag of markers in front. In the blurry foreground, a man's hand and "
            "forearm, out of focus and close to the camera, move slowly near the board."),
    'P07': ("On a white speckled kitchen counter, a transparent LED board on its stand with the glowing handwritten words 'How "
            "cool is this?' and a glowing smiley. A man's hand coming in from the bottom left slowly draws a small glowing pink "
            "doodle on the right part of the board with a marker. A clear bag of markers in front; handheld."),
    'P11': ("In a kitchen, a transparent LED board on its stand, a cardboard box behind it, a small glowing yellow spiral on the "
            "board. A man's hand holding a marker comes in from the right and starts drawing next to the spiral; handheld."),
    'P12': ("Top-down view of a transparent LED board lying on a wooden table, with the glowing orange word 'Gift' and a "
            "glowing yellow sun on it, a row of markers on a white stand at the top. A man's hand in a royal-blue sleeve draws a "
            "small glowing orange heart next to the sun, then moves up to the top left of the frame and stays there holding "
            "the marker."),
    'P13': ("A transparent LED board on its stand on a shaggy green rug in a dim room, covered with glowing blue waves and "
            "glowing white and yellow flower drawings. A man's hand coming in from the right slowly draws on it with a white "
            "marker."),
}
PLANS_BRUTS = [(p, a, b, q, g, DESC_V6.get(p, d)) for p, a, b, q, g, d in PLANS_BRUTS]
# Codex (16/11, anciennes clés de P03) : la main sortait NETTE, plus petite, posée sur l'ardoise ; dans la source elle est floue,
# grande, au premier plan en bas à droite.
K_QUI['P03'] = ("The hand and forearm at the bottom right are in the blurry foreground, close to the camera and OUT OF FOCUS, "
                "exactly as in the original: same size, same place, same angle, same soft blur; never sharpen them, never make them "
                "smaller, never move them onto the board. ")
K_QUI['P04'] = K_QUI['P03']
# 17/11 : P04 (7 images) et P04b (6 images) tirés à 1 s : Grok fait entrer une main ouverte à plat qui balaie l'image (sauts
# 7,4 en moyenne contre 1,8 dans la source, où l'avant-bras flou bouge à peine). Comme B006 P04 / P24 : fondu de mouvement
# entre les deux clés du plan, sans Grok (gratuit ; les rendus Grok restent dans clips/ mais ne sont pas montés).
CLES_SEULES = {'P04': [(285, 291)], 'P04b': [(292, 297)]}
# Les plans refaits ici ne reprennent plus rien des versions précédentes : P12b n'est plus la reprise v3 (images 884-940), et
# son raccord lissé (881, 887) disparaît.
REPRISES.pop('P12b', None)
# 17/11 : raccord P12 / P12b (859) : saut de 9,0 contre 2,6 dans la source (main en plein geste) -> fondu de mouvement 856-862.
LISSER = [(664, 671), (856, 862)]
PLANS, SUITES, MERE = [], {}, {}
for _pid, _a, _b, _qui, _genre, _desc in PLANS_BRUTS:
    if _pid in COUPES_V6:   # coupes de lumière : plans indépendants (pas des suites), même scène mère (ancre, consignes)
        _bornes = [_a] + COUPES_V6[_pid] + [_b + 1]
        for j in range(len(_bornes) - 1):
            _id = _pid if j == 0 else _pid + 'bcdefgh'[j - 1]
            PLANS.append((_id, _bornes[j], _bornes[j + 1] - 1, _qui, _genre, _desc))
            MERE[_id] = _pid
        continue
    _n = _b - _a + 1
    _k = 1 if _genre in ('parole', 'reprise') or _pid in SCENES_V6 else math.ceil(_n / MORCEAU_MAX)
    _bornes = [_a - 1 + round(j * _n / _k) for j in range(_k + 1)]
    for j in range(_k):
        _id = _pid if j == 0 else _pid + 'bcdefgh'[j - 1]
        PLANS.append((_id, _bornes[j] + 1, _bornes[j + 1], _qui, _genre, _desc))
        MERE[_id] = _pid
        if j: SUITES[_id] = PLANS[-2][0]
ANCRE = {p[0]: p[1] for p in PLANS if p[0] == MERE[p[0]] and p[3]}
ANCRE.update({'P01': 59, 'P06': 404, 'P11': 778})
CONSIGNES_B007 = {p[0]: _GARDE for p in PLANS if p[4] == 'dessin'}
for _p in PLANS:
    if MERE[_p[0]] in ('P08', 'P09', 'P10'):
        CONSIGNES_B007[_p[0]] = CONSIGNES_B007.get(_p[0], '') + " The child stays the same little blond boy in plain light sky-blue pajamas the whole time."
    if MERE[_p[0]] == 'P05':
        CONSIGNES_B007[_p[0]] = " No person and no hand ever enters the frame; the glowing words and drawings never change."
    if MERE[_p[0]] in LUMIERE_V6:
        CONSIGNES_B007[_p[0]] = CONSIGNES_B007.get(_p[0], '') + (
            " The colour of the room light and of the glowing drawings stays exactly that of the reference frames the whole time: "
            "it never changes, fades or flickers. The hand stays blurry and out of focus in the foreground.")
_duree_v4 = duree


def duree(pid):
    return SCENES_V6[pid] if pid in SCENES_V6 else _duree_v4(pid)


# R01 (« Practice », reprise de la créa 6) : sa version v5 (vraie image + main collée) sautait de 5,1 sur la 1re clé de P01 (image
# 59 = notre image 763 de la créa 6), contre 0,1 dans la source -> R01 revient à nos images de la créa 6 (raccord 0).
# Idem R06 (chiot) et R11 (spirale) : leurs voisines P06 (clé 404) et P11 (clé 778) partent / finissent sur nos images de la créa 6.
for _s in list(SCENES_V6) + ['R01', 'R06', 'R11']:
    for _f in (T / 'edit').glob(f'compo-{_s}*.npz'):
        if not _f.stem.endswith(('-v5', '-ecarte')): _f.rename(_f.with_name(_f.stem + '-v5.npz'))

if __name__ == '__main__':
    args = sys.argv[1:]
    def opt(nom, defaut):
        if nom in args:
            j = args.index(nom); v = args[j + 1]; del args[j:j + 2]; return int(v)
        return defaut
    essais, par = opt('--essais', 2), opt('--paralleles', 3)
    dry = '--dry-run' in args; args = [x for x in args if x != '--dry-run']
    cmd, reste = (args[0] if args else ''), args[1:]
    for d in (CLES, CLIPS, VERIF, BRUTS): d.mkdir(parents=True, exist_ok=True)
    if cmd == 'devis': devis()
    elif cmd == 'cles': cles(reste, essais, par)
    elif cmd == 'verif': verif()
    elif cmd == 'grok':
        with ThreadPoolExecutor(3) as ex:
            for l in ex.map(lambda p: tirer(p, dry), reste or [p[0] for p in PLANS]): print(l, flush=True)
        print('dépense cumulée B008 :', depense_cumulee(), '/', PLAFOND)
    elif cmd == 'assembler': assembler()
    elif cmd == 'apercu': apercu(reste or [p[0] for p in PLANS])
    elif cmd == 'comparaison': comparaison()
    else: print(__doc__)
