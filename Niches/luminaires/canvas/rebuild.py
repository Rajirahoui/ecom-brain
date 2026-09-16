# Prepare les artboards du canvas.
#
# Le canvas n'inline une image que si son src est un NOM DE FICHIER LITTERAL : un
# src issu d'un trou de gabarit ({{mainImage}}, {{t.src}}) n'est jamais resolu, et
# la photo n'apparait pas. Les generateurs ecrivent donc les src en dur ; ici on
# aplatit les chemins en noms de fichiers et on verifie qu'aucun trou ne subsiste.
# Les artboards gardent leur logique : le canvas reste cliquable.
import re, os, subprocess, sys, json

base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
out = os.path.join(base, "canvas")
SRCS = [("accueil/accueil-pc.dc.html", "Main.dc.html"),
        ("accueil/accueil-mobile.dc.html", "AccueilMobile.dc.html"),
        ("produits/ae-1005010439434189/fiche-pc.dc.html", "Fiche.dc.html"),
        ("produits/ae-1005010439434189/fiche-mobile.dc.html", "FicheMobile.dc.html")]
PAT = re.compile(r'(?:\.\./)+assets/(?:[A-Za-z0-9_.-]+/)+([A-Za-z0-9_.-]+\.(?:png|jpg|jpeg|webp|avif))')

used = {}
for src, dst in SRCS:
    page = open(os.path.join(base, src), encoding='utf-8').read()

    def fix(m):
        full = m.group(0); name = m.group(1)
        path = os.path.normpath(os.path.join(base, full[full.index("assets/"):]))
        if name in used and used[name] != path:
            sys.exit(f"collision de nom : {name}")
        used[name] = path
        return name
    page = PAT.sub(fix, page)
    assert PAT.search(page) is None, dst
    # un src passe par un trou de gabarit ne serait jamais resolu par le canvas
    for hole in ('{{mainImage}}', '{{t.src}}', '{{x.src}}', '{{u.src}}', '{{p.src}}'):
        assert hole not in page, f"{dst} : src non litteral ({hole})"
    open(os.path.join(out, dst), 'w', encoding='utf-8').write(page)

ren = {}
for name, src in used.items():
    dst = os.path.join(out, os.path.splitext(name)[0] + ".jpg")
    subprocess.run(["sips", "-Z", "760", "-s", "format", "jpeg", "-s", "formatOptions", "55", src, "--out", dst],
                   check=True, capture_output=True)
    if os.path.getsize(dst) > 70 * 1024:
        subprocess.run(["sips", "-Z", "560", "-s", "format", "jpeg", "-s", "formatOptions", "45", src, "--out", dst],
                       check=True, capture_output=True)
    ren[name] = os.path.basename(dst)
for _, dst in SRCS:
    f = os.path.join(out, dst); s = open(f, encoding='utf-8').read()
    for o, n in ren.items(): s = s.replace(o, n)
    open(f, 'w', encoding='utf-8').write(s)
for f in os.listdir(out):
    if f.endswith(".jpg") and f not in ren.values(): os.remove(os.path.join(out, f))
print(len(ren), "images,", sum(os.path.getsize(os.path.join(out, v)) for v in ren.values()) // 1024, "Ko")
