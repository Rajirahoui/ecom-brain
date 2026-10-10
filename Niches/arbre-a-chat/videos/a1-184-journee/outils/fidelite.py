"""Compare chaque image d'un plan vidéo généré au visuel de départ.

Usage : python fidelite.py <visuel_source> <plan.mp4>
Sortie 0 si le score minimal reste >= 0,55 (OK), 1 sinon (REJET).
Le flou fort neutralise les petits mouvements du chat : seule une
dérive de la structure (arbre qui change de forme) fait chuter le score.
Chaque image est d'abord recalée sur le visuel de départ (ECC affine) :
une avancée ou un recul de caméra se compense, une forme qui change, non.
"""
import sys, cv2, numpy as np

SEUIL = 0.55

def prep(img):
    g = cv2.cvtColor(cv2.resize(img, (256, 256)), cv2.COLOR_BGR2GRAY).astype(np.float64)
    return cv2.GaussianBlur(g, (0, 0), 3)

def structure(a):
    """Masque des contours du visuel de départ : là où vit la forme de l'arbre."""
    mag = np.hypot(cv2.Sobel(a, cv2.CV_64F, 1, 0), cv2.Sobel(a, cv2.CV_64F, 0, 1))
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
    """Aligne img sur src (ECC affine), en partant du recalage de l'image précédente.

    Rend (image alignée, recalage). Si ECC échoue, l'image part non alignée et le
    recalage précédent est conservé pour l'image suivante.
    """
    crit = (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 100, 1e-5)
    try:
        _, nouveau = cv2.findTransformECC(src.astype(np.float32), img.astype(np.float32), warp.copy(),
                                          cv2.MOTION_AFFINE, crit, None, 5)
    except cv2.error:
        return img, warp
    h, w = src.shape
    aligne = cv2.warpAffine(img, nouveau, (w, h), flags=cv2.INTER_LINEAR + cv2.WARP_INVERSE_MAP,
                            borderMode=cv2.BORDER_REPLICATE)
    return aligne, nouveau

def main(src_path, clip_path):
    src = prep(cv2.imread(src_path))
    masque = structure(src)
    cap = cv2.VideoCapture(clip_path)
    scores = []
    warp = np.eye(2, 3, dtype=np.float32)
    while True:
        ok, f = cap.read()
        if not ok:
            break
        aligne, warp = recaler(src, prep(f), warp)
        scores.append(ssim(src, aligne, masque))
    if not scores:
        print("aucune image lue REJET")
        return 1
    low = min(scores)
    verdict = "OK" if low >= SEUIL else "REJET"
    print(f"premiere={scores[0]:.3f} min={low:.3f} images={len(scores)} {verdict}")
    return 0 if verdict == "OK" else 1

if __name__ == "__main__":
    sys.exit(main(sys.argv[1], sys.argv[2]))
