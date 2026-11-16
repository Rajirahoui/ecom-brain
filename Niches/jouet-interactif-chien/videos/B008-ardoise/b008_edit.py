# B008 (16/11 soir) : Raji, après la 1re version Grok : « y'a plein de scènes qui buguent avec le mannequin ou de scènes de
# base ; utilise la méthode où ça ne doit rien changer à la vidéo et on remplace juste les mannequins, avec les outils adéquats
# de kie ». -> retouche de la VRAIE vidéo (Wan 2.7 Video Edit), comme la créa 3 v2 validée. Test d'abord sur 2 morceaux.
# B005 (16/11 nuit) : copie de b004_edit.py pour la créa n°5. Un seul plan passe ici : P05, la main qui écrit « Practice 2x2 »
# (même prise que P12 de B004, montée autrement, 7,7 s d'un seul tenant). Tout le reste passe par b005.py (Codex + Grok ou fondu).
# B004 (15/11) : copie de b003_edit.py pour la créa n°4. Seuls les plans de mains et de produit passent ici (vraie vidéo,
# Wan 2.7 Video Edit) ; les plans qui parlent et ceux de l'ado passent par b004.py (Codex + Grok), leçon de B003 : la retouche
# change parfois les objets (téléphone, tablette, ardoise) et garde les cheveux de la fille.
"""B003 — retouche de la VRAIE vidéo source au lieu de la régénérer (15/11 soir, après le refus de Raji : « plein de scènes
buguent, ça ne remplace pas réellement avec les mannequins, ça ne se dessine pas réellement »).
Outil : Wan 2.7 Video Edit (kie, `wan/2-7-videoedit`) : vidéo source 2 à 10 s + consigne + une image de référence.
Gestes, dessin qui se trace et décor viennent de la vraie vidéo ; le modèle change la personne et retire les sous-titres.
Test S07-S09 validé à l'œil (sous-titres partis, ongles sans vernis, vrai tracé du chat) : 32 cr pour 2,4 s (~13,3 cr/s).
Les deux plans qui parlent (S01, S20) restent ceux de Grok (bouche calée sur le français).
Budget : registre et PLAFOND de b003.py (850 depuis le « +550 » de Raji).
  python b003_edit.py lancer [S02 S03 ...]     (PAYANT) retouche les morceaux, 4 à la fois ; attente jusqu'à 2 h chacun
  python b003_edit.py devis
"""
import base64, json, subprocess, sys, time, urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
import av
from PIL import Image
import b008 as b003

E = b003.T / 'edit'
M = b003.MANNEQUINS
PRIX_EDIT_S = 16.0   # B008, 16/11 : 32 cr facturés pour 2,0 s (minimum par morceau ~32 cr)
MIN_S = 2.0          # le modèle refuse moins de 2 s : les morceaux courts sont allongés en figeant la dernière image, puis recoupés

DEBUT = ("Edit this video. Keep the camera motion, the framing, the timing, every movement and gesture and every glowing drawing "
         "exactly as they are: whatever is drawn is traced by the marker tip exactly as in the original, stroke by stroke. Change "
         "only these things: (1) remove completely the big subtitle words with a thick black outline in the middle of the frame "
         "(white, yellow or blue letters) and show what is behind them; ")
FIN = " Nothing else changes: same room, same board, same drawing, same light, same colours."
HOMME = ("(2) the woman becomes the man of the reference image: about 45 years old, short dark-brown hair greying at the temples, "
         "a short stubble beard, a plain royal-blue long-sleeve top; his hands are a man's hands with fair skin and short natural "
         "nails, no nail polish, no rings, no bracelet, no watch; he makes exactly her movements, with the same head angle and gaze.")
MAIN_HOMME = ("(2) the hand that draws or holds the board is a man's hand like the hand of the reference image: fair skin, short "
              "natural nails, no nail polish, no rings, no bracelet, no watch, with a royal-blue sleeve where a sleeve is visible; it "
              "makes exactly the same movements. Only hands and forearms are in the shot: no head or face ever enters the frame.")
ADO = ("(2) the girl becomes the teenage boy of the reference image: slim, about 15 years old, long straight light-brown hair, "
       "boyish shoulders and arms, a plain heather-grey hoodie and light-grey sweatpants, white socks; his hands are slim boy's hands "
       "with short natural nails, NO nail polish, no rings; he makes exactly her movements. Where only part of her is visible "
       "(hair from behind, hands, legs), only that same part is visible, as his.")
# 15/11 nuit, leçons des 4 premiers morceaux (validés par Raji) :
# - S02 : avec l'image de l'ado en référence, l'outil lui a fait des cheveux COURTS (Raji : « on n'avait pas convenu ça ») ->
#   ado sans image de référence, cheveux gardés EXACTEMENT comme dans la source (longueur, coiffure), seule la couleur change ;
# - S04 : avec l'image de la main en référence, une 2e main d'homme est apparue -> plus d'image de main en référence.
ADO2 = ("(2) the girl becomes a slim teenage boy, WITHOUT changing her hair: her hair keeps exactly the same length, the same "
        "style and the same movement as in the original (long and straight), only its colour becomes light brown; boyish "
        "shoulders and arms, a plain heather-grey hoodie and light-grey sweatpants, white socks; his hands are slim boy's hands "
        "with short natural nails, NO nail polish, no rings; he makes exactly her movements. Where only part of her is visible "
        "(hair from behind, hands, legs), only that same part is visible, as his; no face appears where the original shows none.")
# 15/11 nuit, Raji : « non, tu mets des cheveux longs d'HOMME, et pas de la même couleur que les cheveux de la fille ».
ADO3 = ("(2) the girl becomes OUR teenage boy, the boy of the reference image: slim, about 15 years old, with LONG MEN'S HAIR: a "
        "boy's haircut grown long, down to his shoulders, straight and natural, parted in the middle, light chestnut-brown exactly "
        "like the reference image, a colour clearly different from the girl's hair; never short hair, never the girl's hairstyle "
        "or colour. Boyish shoulders and arms, a plain heather-grey hoodie and light-grey sweatpants, white socks; his hands are slim "
        "boy's hands with short natural nails, NO nail polish, no rings; he makes exactly her movements. Where only part of her is "
        "visible (hair from behind, hands, legs), only that same part is visible, as his; no face appears where the original shows none.")
MAIN_HOMME2 = ("(2) the hand that draws or holds the board is a man's hand: fair skin, short natural nails, no nail polish, no rings, "
               "no bracelet, no watch, with a royal-blue sleeve where a sleeve is visible; it makes exactly the same movements. There are "
               "exactly as many hands as in the original, in the same places: no extra hand, no head or face ever enters the frame.")
HABILLEE = (" (3) the black-and-white picture of a woman under the board and every glowing line traced or coloured over it show her "
            "fully dressed in a long, loose, modest dress with long sleeves, coloured in blue where it is coloured, exactly like the "
            "dressed woman of the reference image; no nudity at all.")

# 15/11 nuit : test P19, ongles orange et bague restés (consigne trop faible) -> mains d'HOMME dites noir sur blanc.
MAINS = ("(2) every hand becomes a MAN's hand (our man): slightly larger, fair skin, short bare natural nails: remove every trace of "
         "nail polish (no orange, red or pink nails at all), no ring, no bracelet, no watch; a sleeve, where visible, is plain "
         "royal blue; every hand keeps exactly its movements and what it holds; there are exactly as many hands as in the original, "
         "in the same places: no extra hand, no head or face ever enters the frame.")
# 15/11 23h : P01-P10 en UN morceau (9,2 s, 10 plans) a raté : sous-titres gardés partout, P02 avalé par P01 (144 cr perdus,
# fichier edit-P01-P10.mp4 gardé mais plus lu). Refait en 4 morceaux courts, mêmes consignes (Raji : « oui monte à 570 »).
# B008 : la petite fille (cheveux foncés, combinaison à motifs) devient notre petit garçon ; image de référence = notre clé 607
# (le petit garçon de dos sur le lit, pyjama bleu ciel), pour la même identité que dans les autres plans.
ENFANT = ("(2) the little girl with dark hair in a patterned onesie becomes OUR little boy of the reference image: about 4 years old, "
          "short golden blond tousled hair, plain light sky-blue long-sleeve pajamas, bare feet; he makes exactly her movements, sits "
          "exactly where she sits and holds the same tablet; seen from behind exactly like her: no face appears where the original "
          "shows none. Only one child, no extra person, no extra hand.")
# 16/11 soir : au test T07a, la main gardait une allure fine -> main d'homme dite plus nettement.
MAINS_H = MAINS.replace("slightly larger, fair skin", "clearly a man's hand: broader palm, thicker fingers, fair skin")
GARCON = ("(2) the little boy becomes OUR little boy of the reference image: about 4 years old, the face and the short golden blond "
          "tousled hair of the reference image, plain light sky-blue long-sleeve pajamas; he keeps exactly his position, head angle, "
          "gaze, expressions and every movement of his arms, hands and fingers, and holds the same marker. Only one child; the hand "
          "in the foreground stays as it is.")
TAPIS = ("(2) the toddler seen from above becomes OUR little boy of the reference image: short golden blond tousled hair, plain "
         "light sky-blue long-sleeve pajamas, bare feet; he keeps exactly the same position, pose and every movement of his hands "
         "and fingers on the board. Only one child, no extra hand.")
PERSONNE = "(2) there is no person in this shot: nothing else changes."
MORCEAUX = {   # nom : (première image, dernière image, consigne, image de référence)
    # 16/11 soir, Raji : « juste les moments où il y a le mannequin, fais-le avec Wan ; les autres scènes, normalement avec Grok ».
    # -> seules les scènes où l'on voit une personne passent par la retouche de la vraie vidéo ; les plans de mains restent Grok.
    'E02': (120, 222, DEBUT + GARCON + FIN, b003.TETE_ENFANT),
    'E08': (541, 606, DEBUT + TAPIS + FIN, b003.CLES / 'cle-0541.png'),
    'T09a': (607, 667, DEBUT + ENFANT + FIN, b003.CLES / 'cle-0607.png'),
    'E09b': (668, 743, DEBUT + ENFANT + FIN, b003.CLES / 'cle-0607.png'),
}
# Plans de mains : restent en version Grok (choix de Raji). Le test T07a (déjà payé) est gardé dans _travail/edit mais pas monté.
MORCEAUX_MAINS_NON_UTILISES = {'T07a': (428, 484, DEBUT + MAINS + FIN, None)}

# 15/11 nuit : S02, l'outil de retouche a gardé deux fois les cheveux de la fille. Raji : « change-la avec le mannequin que tu
# as déjà mis dans la vidéo ». -> Wan 2.2 Animate Replace (personne entière, cheveux compris) sur notre version déjà retouchée
# (sans sous-titres), image du modèle = l'ado de dos tiré de notre S12 (cheveux longs d'homme, sweat gris).
PRIX_REMPLACE_S = 12.5   # kie.ai/wan-animate, 720p
# 16/11 soir, Raji : « la première scène, tu dois la refaire avec le mannequin du petit garçon qu'on avait défini » -> Wan 2.2
# Animate Replace sur notre version retouchée (sans sous-titres), image = notre petit garçon validé dans CETTE scène (B006 P12,
# clé ancre 350, visage corrigé le 16/11).
REMPLACEMENTS = {'E02': b003.ICI.parent / 'B006-ardoise' / '_travail' / 'cles' / 'ancre-enfant-P12.png'}


def remplacer(nom):
    a, b, *_ = MORCEAUX[nom]
    sortie = E / f'edit-{nom}.mp4'
    entree_video = E / f'avant-remplace-{nom}.mp4'
    b003.codex_cles.archiver(entree_video)
    entree_video.write_bytes(sortie.read_bytes())
    cout = round((b - a + 1) / b003.FPS * PRIX_REMPLACE_S, 1)
    entree = {'video_url': televerser_video(entree_video), 'image_url': b003.b002.televerser(REMPLACEMENTS[nom]),
              'resolution': '720p', 'nsfw_checker': False}
    t, err = b003.lancer('wan/2-2-animate-replace', entree, cout, f'remplace-{nom}')
    if err: return f'{nom} : {err}'
    b003.codex_cles.archiver(sortie)
    return f'{nom} (remplacement) : ' + attendre(t, sortie)
NEGATIF = ("subtitles, captions, text, letters, words, red nail polish, painted nails, rings, extra fingers, deformed hands, "
           "nudity, bare breasts, blurry")


def preparer(nom):
    """Extrait le morceau de la source (allongé à 2 s si besoin en figeant la dernière image)."""
    a, b, *_ = MORCEAUX[nom]
    n = b - a + 1; total = max(n, int(MIN_S * b003.FPS + 0.999))
    src = E / f'src-{nom}.mp4'
    ims = b003.images_source(range(a, b + 1))
    with av.open(str(src), 'w') as out:
        st = out.add_stream('libx264', rate=b003.FPS); st.width, st.height, st.pix_fmt = b003.W, b003.H, 'yuv420p'; st.options = {'crf': '16'}
        for i in range(total):
            for p in st.encode(av.VideoFrame.from_image(ims[min(a + i, b)])): out.mux(p)
        for p in st.encode(): out.mux(p)
    return src, total


def televerser_video(p):
    b64 = 'data:video/mp4;base64,' + base64.b64encode(p.read_bytes()).decode()
    return b003.b002.api('https://kieai.redpandaai.co/api/file-base64-upload',
                         {'base64Data': b64, 'uploadPath': 'tildane', 'fileName': p.name})['data']['downloadUrl']


def attendre(t, cible, heures=2):
    for _ in range(int(heures * 120)):
        time.sleep(30)
        d = b003.b002.api(f'https://api.kie.ai/api/v1/jobs/recordInfo?taskId={t}')['data']
        if d.get('state') == 'success':
            urllib.request.urlretrieve(json.loads(d['resultJson'])['resultUrls'][0], cible)
            b003.noter({'tache': t, 'reel': d.get('creditsConsumed')}); return f"OK {d.get('creditsConsumed')} cr"
        if d.get('state') == 'fail':
            b003.noter({'tache': t, 'reel': d.get('creditsConsumed')}); return f"ÉCHEC {d.get('failMsg')}"
    return 'délai dépassé (tâche peut-être encore en file chez kie)'


def lancer(nom):
    a, b, consigne, ref = MORCEAUX[nom]
    src, total = preparer(nom)
    cout = max(32.0, round(total / b003.FPS * PRIX_EDIT_S, 1))
    entree = {'video_url': televerser_video(src), 'prompt': consigne, 'negative_prompt': NEGATIF, 'resolution': '720p',
              'duration': 0, 'audio_setting': 'origin', 'prompt_extend': False, 'watermark': False}
    if ref: entree['reference_image'] = b003.b002.televerser(ref)
    sortie = E / f'edit-{nom}.mp4'
    b003.codex_cles.archiver(sortie)
    t, err = b003.lancer('wan/2-7-videoedit', entree, cout, f'edit-{nom}')
    if err: return f'{nom} : {err}'
    return f'{nom} : ' + attendre(t, sortie)


def images_morceau(nom):
    """Images retouchées du morceau, ramenées à 720 x 1280 et recalées sur les coupes de la source (15/11 nuit : le modèle
    décale les coupes internes de 1 à 4 images et rend parfois 1 image de moins). Chaque tronçon entre deux coupes est
    rééchantillonné (image la plus proche) sur la longueur exacte du tronçon d'origine. Les images ajoutées pour atteindre
    2 s (dernière image figée) sont retirées."""
    import numpy as np
    a, b, *_ = MORCEAUX[nom]
    with av.open(str(E / f'edit-{nom}.mp4')) as c:
        ims = [f.to_image().convert('RGB').resize((b003.W, b003.H), Image.LANCZOS) for f in c.decode(video=0)]
    n_src = b - a + 1
    allonge = n_src < int(MIN_S * b003.FPS + 0.999)
    n_e = n_src if allonge else len(ims)
    pt = [np.asarray(im.resize((90, 160)), dtype=np.float32) for im in ims[:n_e]]
    trouvees = [i for i in range(1, n_e) if float(np.abs(pt[i] - pt[i - 1]).mean()) > 28]
    attendues = [p[1] - a for p in b003.PLANS if a < p[1] <= b]
    bornes_e = [0]
    for c_ in attendues:
        proches = [t for t in trouvees if abs(t - c_ * n_e / n_src) <= 6]
        bornes_e.append(min(proches, key=lambda t: abs(t - c_ * n_e / n_src)) if proches else round(c_ * n_e / n_src))
    bornes_e.append(n_e)
    bornes_s = [0] + attendues + [n_src]
    out = []
    for k in range(len(bornes_s) - 1):
        s0, s1, e0, e1 = bornes_s[k], bornes_s[k + 1], bornes_e[k], bornes_e[k + 1]
        for i in range(s1 - s0):
            out.append(ims[min(e1 - 1, e0 + (round(i * (e1 - e0 - 1) / (s1 - s0 - 1)) if s1 - s0 > 1 else 0))])
    return a, out


def devis():
    tot = 0
    for nom, (a, b, *_ ) in MORCEAUX.items():
        s = max(b - a + 1, int(MIN_S * b003.FPS + 0.999)) / b003.FPS; tot += s * PRIX_EDIT_S
        fait = (E / f'edit-{nom}.mp4').exists()
        print(f'{nom:8s} images {a}-{b} : {s:.2f} s, ~{s * PRIX_EDIT_S:.0f} cr {"(déjà fait)" if fait else ""}')
    print(f'total ~{tot:.0f} cr | engagé {b003.depense_cumulee():g} / {b003.PLAFOND:g}')


if __name__ == '__main__':
    E.mkdir(parents=True, exist_ok=True)
    args = sys.argv[1:]
    if args[:1] == ['devis']: devis()
    elif args[:1] == ['remplacer']:
        print(remplacer(args[1]), flush=True)
        print('dépense cumulée B008 :', b003.depense_cumulee(), '/', b003.PLAFOND)
    elif args[:1] == ['lancer']:
        noms = args[1:] or [n for n in MORCEAUX if not (E / f'edit-{n}.mp4').exists()]
        with ThreadPoolExecutor(4) as ex:
            for l in ex.map(lancer, noms): print(l, flush=True)
        print('dépense cumulée B008 :', b003.depense_cumulee(), '/', b003.PLAFOND)
    else: print(__doc__)


# 16/11 nuit : la retouche de P05 (7,7 s d'un seul tenant) a gardé les sous-titres ; ils sont retirés en local par
# soustitres.py (fond propre nettoyé par Codex). Si la version corrigée existe, c'est elle que l'assembleur reçoit.
_images_morceau_brut = images_morceau


def images_morceau(nom):
    corrige = E / f'sans-st-{nom}.npz'
    if corrige.exists():
        import numpy as np
        d = np.load(corrige)
        return int(d['a0']), [Image.fromarray(x) for x in d['images']]
    return _images_morceau_brut(nom)
