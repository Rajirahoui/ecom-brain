"""Rendu des carrousels statiques : posts.json -> JPEG TikTok + Insta, planche, légende."""
import argparse, json, subprocess, sys, tempfile
from pathlib import Path
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gabarit, valider  # noqa: E402

CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"


def _chrome(w, h, *args):
    return subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars",
                           "--force-device-scale-factor=1", "--virtual-time-budget=5000",
                           f"--window-size={w},{h}", *args],
                          capture_output=True, text=True, timeout=90)


def rendre_post(post, racine, sortie):
    pb = []
    d = Path(sortie) / post["jour"]
    d.mkdir(parents=True, exist_ok=True)
    for vieux in [*d.glob("tiktok-*.jpg"), *d.glob("insta-*.jpg"), d / "planche.jpg"]:
        vieux.unlink(missing_ok=True)
    tmp = Path(tempfile.mkdtemp())
    slides = post["slides"]
    for fmt, (w, h) in gabarit.FORMATS.items():
        for n, s in enumerate(slides, 1):
            html = tmp / f"{fmt}-{n:02d}.html"
            html.write_text(gabarit.slide_html(s, fmt, n, len(slides), racine), encoding="utf-8")
            dom = _chrome(w, h, "--dump-dom", html.as_uri()).stdout
            if 'data-pret="1"' not in dom:
                pb.append(f"{post['jour']} {fmt} slide {n} : page jamais prête (polices ?)")
            if 'data-debord="1"' in dom:
                pb.append(f"{post['jour']} {fmt} slide {n} : le texte déborde")
            png = tmp / f"{fmt}-{n:02d}.png"
            _chrome(w, h, f"--screenshot={png}", html.as_uri())
            if not png.is_file():
                pb.append(f"{post['jour']} {fmt} slide {n} : capture absente"); continue
            im = Image.open(png).convert("RGB")
            if im.size != (w, h):
                pb.append(f"{post['jour']} {fmt} slide {n} : {im.size} au lieu de {(w, h)}")
            im.save(d / f"{fmt}-{n:02d}.jpg", quality=92)
    _planche(sorted(d.glob("tiktok-*.jpg")), d / "planche.jpg")
    (d / "legende.txt").write_text(post["legende"].strip() + "\n\n" + " ".join(post.get("hashtags", [])) + "\n",
                                   encoding="utf-8")
    return pb


def _planche(jpgs, sortie, haut=640):
    ims = [Image.open(p) for p in jpgs]
    if not ims:
        return
    vign = [im.resize((im.width * haut // im.height, haut)) for im in ims]
    pl = Image.new("RGB", (sum(v.width for v in vign) + 20 * (len(vign) + 1), haut + 40), "#2B1F14")
    x = 20
    for v in vign:
        pl.paste(v, (x, 20)); x += v.width + 20
    pl.save(sortie, quality=85)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("posts")
    ap.add_argument("--jour")
    a = ap.parse_args()
    chemin = Path(a.posts).resolve()
    racine = chemin.parents[1]  # Niches/arbre-a-chat
    posts = json.loads(chemin.read_text(encoding="utf-8"))
    err = valider.valider_lot(posts, racine)
    if err:
        print("\n".join(err)); sys.exit(1)
    pb = []
    for p in posts:
        if a.jour and p["jour"] != a.jour:
            continue
        pb += rendre_post(p, racine, chemin.parent / "sortie")
        print(f"{p['jour']} rendu")
    print("\n".join(pb) if pb else "aucun problème")
    sys.exit(1 if pb else 0)


if __name__ == "__main__":
    main()
