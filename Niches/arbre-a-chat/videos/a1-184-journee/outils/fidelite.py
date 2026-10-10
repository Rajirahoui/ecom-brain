"""Compare chaque image d'un plan vidéo généré au visuel de départ.

Usage : python fidelite.py <visuel_source> <plan.mp4>
Sortie 0 = OK, 1 = REJET (la forme a changé), 2 = NON MESURABLE (fichier
illisible, source sans structure, ou trop d'images sorties du cadre).

Le flou fort neutralise les petits mouvements du chat. Chaque image est recalée
sur le visuel de départ (ECC affine, en partant du recalage précédent ; un échec
garde le dernier recalage et l'image est quand même scorée). Seule la partie du
masque réellement couverte par l'image recalée compte dans le score.

LIMITES CONNUES (relecture du 2026-10-10), marquées en tests « xfail » :
- une pièce de l'arbre qui disparaît (plateau fusionné, niveau en moins) se dilue
  dans la moyenne et peut passer en OK ;
- le recalage affine absorbe un arbre élargi ou aminci ;
- au-delà d'un zoom d'environ x2, l'arbre sort du cadre recalé : le plan sort en
  NON MESURABLE (ou en REJET si le recalage se perd avant), à inspecter à l'œil.
Ce contrôle n'est donc PAS un gate : l'inspection à l'œil de chaque plan reste
obligatoire, en particulier pour les nombres de niveaux et de poteaux annoncés.
Une recherche d'échelle par corrélation de phase a été essayée le 2026-10-10 :
elle ne fait pas mieux sur les vrais plans (le regard caméra tombe à 0,548).
"""
import sys, cv2, numpy as np

SEUIL = 0.55
COUVERTURE_MIN = 0.5      # part du masque qui doit rester dans le cadre recalé
NON_MESURE_MAX = 0.10     # part d'images non mesurables au-delà de laquelle on rend 2
MASQUE_MIN = 500          # pixels de structure minimum dans la source

def prep(img):
    g = cv2.cvtColor(cv2.resize(img, (256, 256)), cv2.COLOR_BGR2GRAY).astype(np.float64)
    return cv2.GaussianBlur(g, (0, 0), 3)

def structure(a):
    """Masque des contours marqués du visuel de départ (arbre, mais aussi meubles et sol)."""
    mag = np.hypot(cv2.Sobel(a, cv2.CV_64F, 1, 0), cv2.Sobel(a, cv2.CV_64F, 0, 1))
    if mag.max() == 0:
        return np.zeros(a.shape, bool)
    return mag > 0.1 * mag.max()

def ssim(a, b, masque):
    C1, C2 = 6.5025, 58.5225
    k = ((11, 11), 1.5)
    mu_a, mu_b = cv2.GaussianBlur(a, *k), cv2.GaussianBlur(b, *k)
    sa = cv2.GaussianBlur(a * a, *k) - mu_a ** 2
    sb = cv2.GaussianBlur(b * b, *k) - mu_b ** 2
    sab = cv2.GaussianBlur(a * b, *k) - mu_a * mu_b
    m = ((2 * mu_a * mu_b + C1) * (2 * sab + C2)) / ((mu_a ** 2 + mu_b ** 2 + C1) * (sa + sb + C2))
    return float(m[masque].mean())

def recaler(src, img, warp):
    """ECC affine depuis le recalage précédent ; un échec garde le précédent."""
    crit = (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 100, 1e-5)
    try:
        _, nouveau = cv2.findTransformECC(src.astype(np.float32), img.astype(np.float32), warp.copy(),
                                          cv2.MOTION_AFFINE, crit, None, 5)
    except cv2.error:
        return warp
    return nouveau if np.isfinite(nouveau).all() else warp

def appliquer(img, warp, w, h):
    flags = cv2.INTER_LINEAR + cv2.WARP_INVERSE_MAP
    aligne = cv2.warpAffine(img, warp, (w, h), flags=flags, borderMode=cv2.BORDER_REPLICATE)
    valide = cv2.warpAffine(np.ones_like(img), warp, (w, h),
                            flags=cv2.INTER_NEAREST + cv2.WARP_INVERSE_MAP, borderValue=0) > 0
    return aligne, valide

def main(src_path, clip_path):
    brut = cv2.imread(src_path)
    if brut is None:
        print(f"source illisible : {src_path} NON MESURABLE")
        return 2
    src = prep(brut)
    masque = structure(src)
    if masque.sum() < MASQUE_MIN:
        print("source sans structure exploitable NON MESURABLE")
        return 2
    cap = cv2.VideoCapture(clip_path)
    if not cap.isOpened():
        print(f"plan illisible : {clip_path} NON MESURABLE")
        return 2
    h, w = src.shape
    warp = np.eye(2, 3, dtype=np.float32)
    scores, n, non_mesure = [], 0, 0
    while True:
        ok, f = cap.read()
        if not ok:
            break
        n += 1
        img = prep(f)
        warp = recaler(src, img, warp)
        aligne, valide = appliquer(img, warp, w, h)
        zone = masque & valide
        if zone.sum() < COUVERTURE_MIN * masque.sum():
            non_mesure += 1
            continue
        scores.append(ssim(src, aligne, zone))
    if n == 0:
        print("aucune image lue NON MESURABLE")
        return 2
    low = min(scores) if scores else float("nan")
    if scores and low < SEUIL:
        verdict, code = "REJET", 1
    elif not scores or non_mesure / n > NON_MESURE_MAX:
        verdict, code = "NON MESURABLE", 2
    else:
        verdict, code = "OK", 0
    print(f"min={low:.3f} images={n} non_mesurees={non_mesure} {verdict}")
    return code

if __name__ == "__main__":
    sys.exit(main(sys.argv[1], sys.argv[2]))
