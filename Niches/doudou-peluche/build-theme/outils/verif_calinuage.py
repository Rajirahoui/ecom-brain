"""Harnais du thème Calinuage sur l'aperçu (thème non publié).

1. HTML initial de chaque page (curl avec cookie d'aperçu) : code HTTP lu d'abord, id du thème servi,
   liens du menu présents, aucune chaîne interdite.
2. Chrome à 390 px : aucun débordement horizontal, CTA atteint par hit-test (elementFromPoint).
3. Avec --fiches (fenêtre de test ouverte) : double clic d'ajout, fiche brodée (prénom vide, long, emoji).

Usage : python3 outils/verif_calinuage.py [--fiches] [--captures DOSSIER]
        python3 outils/verif_calinuage.py --negatif   (le harnais doit échouer sur une page piégée)
Code de sortie 0 si tout passe.
"""
import argparse
import http.cookiejar
import json
import re
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

ICI = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ICI / "donnees"))
sys.path.insert(0, str(ICI.parents[2] / "_Scripts"))
import navigation  # noqa: E402

BOUTIQUE = "https://016bth-kb.myshopify.com"
THEME_ID = (ICI / "theme" / ".theme_id").read_text().strip()

PAGES = [
    ("/", 200), ("/collections/doudou", 200), ("/collections/doudou-personnalise", 200),
    ("/cart", 200), ("/search?q=lapin&type=product,article", 200), ("/search?q=zzzqx", 200),
    ("/pages/securite-doudou", 200), ("/pages/aide", 200), ("/blogs/conseils", 200),
    ("/blogs/conseils/choisir-premier-doudou", 200), ("/pages/page-introuvable-test", 404),
]
FICHES = [("/products/plume-doudou-lapin-plat", 200), ("/products/doudou-lapin-brode-prenom", 200)]

INTERDITS = ["—", "fonts.googleapis", "[PRIX", "[AVANTAGE", "[âge", "[Délai", "[délai", "[référence",
             "ne convient pas", "vendus", "aggregateRating", "Liquid error", "Translation missing"]


def html_client(html):
    """Le HTML que le thème produit : sans les scripts injectés par Shopify, JSON-LD conservé."""
    return re.sub(r"<script(?![^>]*application/ld\+json)[^>]*>.*?</script>", "", html, flags=re.S)


def controler_html(chemin, html):
    echecs = []
    m = re.search(r'Shopify\.theme = \{[^}]*"id":(\d+)', html)
    if not m or m.group(1) != THEME_ID:
        echecs.append(f"{chemin} : thème servi {m.group(1) if m else 'inconnu'}, attendu {THEME_ID}")
    propre = html_client(html)
    for chaine in INTERDITS:
        # Les guides citent « ne convient pas aux moins de 3 ans » comme la mention à fuir : propos éditorial.
        if chaine == "ne convient pas" and chemin.startswith("/blogs/conseils/"):
            continue
        if chaine in propre:
            i = propre.index(chaine)
            echecs.append(f"{chemin} : chaîne interdite {chaine!r} : …{propre[max(0, i - 60):i + 40]!r}")
    for titre, url, enfants in navigation.menus_attendus()["main-menu"]:
        liens = [(titre, url)]
        for t, u, petits in enfants:
            liens += [(tt, uu) for tt, uu, _ in petits] if petits else [(t, u)]
        for t, u in liens:
            if f'href="{u}"' not in propre:
                echecs.append(f"{chemin} : lien de menu absent du HTML initial : {t} ({u})")
    return echecs


class Navigateur:
    def __init__(self):
        self.jar = http.cookiejar.CookieJar()
        self.op = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(self.jar))
        self.op.addheaders = [("User-Agent", "Mozilla/5.0 (verif_calinuage)")]

    def get(self, chemin):
        sep = "&" if "?" in chemin else "?"
        url = f"{BOUTIQUE}{chemin}{sep}preview_theme_id={THEME_ID}"
        for essai in range(4):
            try:
                with self.op.open(url, timeout=60) as r:
                    return r.status, r.read().decode("utf-8", "replace")
            except urllib.error.HTTPError as e:
                if e.code == 429 and essai < 3:
                    time.sleep(8 * (essai + 1))
                    continue
                return e.code, e.read().decode("utf-8", "replace")
        return 0, ""


def passe_html(pages):
    nav = Navigateur()
    echecs = []
    for chemin, attendu in pages:
        code, html = nav.get(chemin)
        if code != attendu:
            echecs.append(f"{chemin} : HTTP {code}, attendu {attendu}")
            if code in (0, 429):
                continue
        echecs += controler_html(chemin, html)
        time.sleep(1.5)
    return echecs


def _sans_apercu(c):
    """Retire la barre d'aperçu Shopify et le bandeau cookies : ni l'une ni l'autre ne s'affiche ainsi chez le client."""
    c.js("document.querySelectorAll('#PBarNextFrameWrapper, #PBarNextFrame, #preview-bar-iframe, #shopify-pc__banner').forEach(e => e.remove())")


def _clic(c, selecteur):
    """Hit-test puis vrai clic souris au centre de l'élément ; renvoie un message d'échec ou ''."""
    _sans_apercu(c)
    pos = json.loads(c.js(f"""(() => {{ const e = document.querySelector({json.dumps(selecteur)});
      if (!e) return JSON.stringify({{err: 'absent'}});
      e.scrollIntoView({{block: 'center'}});
      const r = e.getBoundingClientRect(); const x = r.left + r.width / 2, y = r.top + r.height / 2;
      const h = document.elementFromPoint(x, y);
      return JSON.stringify({{x, y, ok: !!h && (h === e || e.contains(h)), cache: h ? h.tagName + '.' + h.className : 'rien'}}); }})()"""))
    if pos.get("err"):
        return f"{selecteur} : {pos['err']}"
    if not pos["ok"]:
        return f"{selecteur} : recouvert par {pos['cache']}"
    for t in ("mousePressed", "mouseReleased"):
        c.cmd("Input.dispatchMouseEvent", type=t, x=pos["x"], y=pos["y"], button="left", clickCount=1)
    return ""


def passe_chrome(pages, fiches, captures):
    from cdp_headless import Chrome
    echecs = []
    profil = f"/tmp/cdp-calinuage-{int(time.time())}"
    c = Chrome(port=9361, profile=profil)
    try:
        c.emulate(390, 844, dpr=2, mobile=True)
        c.goto(f"{BOUTIQUE}/?preview_theme_id={THEME_ID}", wait=6)
        for chemin, attendu in pages + (fiches or []):
            c.goto(BOUTIQUE + chemin, wait=5)
            servi = c.js("window.Shopify && Shopify.theme ? String(Shopify.theme.id) : ''")
            if servi != THEME_ID:
                echecs.append(f"[390] {chemin} : thème servi {servi}, attendu {THEME_ID}")
                continue
            c.js("var b = document.getElementById('shopify-pc__banner'); if (b) b.remove();")
            large = c.js("document.documentElement.scrollWidth")
            if large != 390:
                echecs.append(f"[390] {chemin} : défilement horizontal, scrollWidth {large}")
            if captures:
                c.shot(str(Path(captures) / f"390{chemin.replace('/', '_').split('?')[0] or '_accueil'}.png"))
        c.goto(BOUTIQUE + "/", wait=5)
        c.js("var b = document.getElementById('shopify-pc__banner'); if (b) b.remove(); window.scrollTo(0, 0);")
        m = _clic(c, ".hero .btn")
        if m:
            echecs.append("[390] accueil, CTA principal : " + m)
        if fiches:
            echecs += scenario_fiches(c)
        if captures:
            c.emulate(1440, 900, dpr=1, mobile=False)
            for chemin, _ in pages + (fiches or []):
                c.goto(BOUTIQUE + chemin, wait=4)
                c.shot(str(Path(captures) / f"1440{chemin.replace('/', '_').split('?')[0] or '_accueil'}.png"))
    finally:
        c.close()
    return echecs


def _panier(c):
    return json.loads(c.js("(() => { const x = new XMLHttpRequest(); x.open('GET', '/cart.js', false); x.send(); return x.responseText; })()"))


def scenario_fiches(c):
    echecs = []
    c.js("(() => { const x = new XMLHttpRequest(); x.open('POST', '/cart/clear.js', false); x.send(); })()")
    # Review Focus 1 : deux clics rapides sur le même doudou = une ligne, quantité 2, tiroir ouvert.
    c.goto(BOUTIQUE + FICHES[0][0], wait=5)
    c.js("var b = document.getElementById('shopify-pc__banner'); if (b) b.remove();")
    for _ in range(2):
        m = _clic(c, ".sticky-m [data-cl=ajouter]")
        if m:
            echecs.append("[fiche] bouton d'ajout : " + m)
        time.sleep(0.15)
    time.sleep(4)
    p = _panier(c)
    lignes = [(i["handle"], i["quantity"]) for i in p["items"]]
    if lignes != [("plume-doudou-lapin-plat", 2)]:
        echecs.append(f"[fiche] double clic : panier {lignes}, attendu une ligne en quantité 2")
    if not c.js("document.querySelector('[data-cl=panier-tiroir]').classList.contains('on')"):
        echecs.append("[fiche] le tiroir ne s'est pas ouvert après l'ajout")
    if c.js("document.querySelector('[data-cl=compteur]').textContent.trim()") != "2":
        echecs.append("[fiche] compteur du panier différent de 2")
    # Review Focus 2 : fiche brodée.
    c.goto(BOUTIQUE + FICHES[1][0], wait=5)
    c.js("var b = document.getElementById('shopify-pc__banner'); if (b) b.remove();")
    if not c.js("document.querySelector('[data-cl-ajout] [data-cl=ajouter]').disabled"):
        echecs.append("[perso] bouton actif sans prénom")
    c.js("document.querySelector('[data-cl=prenom]').focus()")
    c.cmd("Input.insertText", text="Léa😀<b>")
    time.sleep(0.3)
    val = c.js("document.querySelector('[data-cl=prenom]').value")
    if val != "Léab":
        echecs.append(f"[perso] prénom nettoyé : {val!r}, attendu 'Léab'")
    if c.js("document.querySelector('[data-cl=apercu-texte]').textContent") != val:
        echecs.append("[perso] l'aperçu ne suit pas le prénom")
    c.js("var i = document.querySelector('[data-cl=prenom]'); i.value = ''; i.dispatchEvent(new Event('input'));")
    c.cmd("Input.insertText", text="Maximilienne-Alexandrine-Joséphine")
    time.sleep(0.3)
    n = c.js("document.querySelector('[data-cl=prenom]').value.length")
    if n > 12:
        echecs.append(f"[perso] prénom de {n} caractères, limite 12")
    c.js("var i = document.querySelector('[data-cl=prenom]'); i.value = ''; i.dispatchEvent(new Event('input'));")
    c.cmd("Input.insertText", text="Élise")
    time.sleep(0.3)
    if c.js("document.querySelector('[data-cl-ajout] [data-cl=ajouter]').disabled"):
        echecs.append("[perso] bouton toujours bloqué avec un prénom")
    m = _clic(c, "[data-cl-ajout] [data-cl=ajouter]")
    if m:
        echecs.append("[perso] bouton d'ajout : " + m)
    time.sleep(4)
    p = _panier(c)
    brode = [i for i in p["items"] if i["handle"] == "doudou-lapin-brode-prenom"]
    if not brode or (brode[0].get("properties") or {}).get("Prénom") != "Élise":
        echecs.append(f"[perso] propriétés de ligne : {brode[0].get('properties') if brode else 'ligne absente'}")
    elif not c.js("document.querySelector('[data-cl=panier-contenu]').textContent.includes('Prénom : Élise')"):
        echecs.append("[perso] le prénom n'apparaît pas dans le tiroir")
    c.js("(() => { const x = new XMLHttpRequest(); x.open('POST', '/cart/clear.js', false); x.send(); })()")
    return echecs


def negatif():
    """Le harnais doit voir une chaîne interdite injectée dans une copie de l'accueil."""
    code, html = Navigateur().get("/")
    if code != 200:
        print("négatif impossible : HTTP", code)
        return 1
    propre = controler_html("/", html)
    piege = controler_html("/ (piégée)", html.replace("</main>", "<p>Total : [PRIX] €</p></main>", 1))
    sans_menu = controler_html("/ (sans menu)", html.replace('href="/collections/doudou-plat"', 'href="#"'))
    ok = not propre and any("[PRIX" in e for e in piege) and any("Doudou plat" in e for e in sans_menu)
    print("contrôle négatif :", "OK, le harnais voit les pièges" if ok else f"ÉCHEC propre={propre} piege={piege} menu={sans_menu}")
    return 0 if ok else 1


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--fiches", action="store_true")
    ap.add_argument("--negatif", action="store_true")
    ap.add_argument("--captures")
    ap.add_argument("--scenario", action="store_true", help="seulement le scénario des fiches (fenêtre ouverte)")
    a = ap.parse_args()
    if a.negatif:
        sys.exit(negatif())
    if a.scenario:
        from cdp_headless import Chrome
        c = Chrome(port=9362, profile=f"/tmp/cdp-calinuage-s-{int(time.time())}")
        try:
            c.emulate(390, 844, dpr=2, mobile=True)
            c.goto(f"{BOUTIQUE}/?preview_theme_id={THEME_ID}", wait=6)
            echecs = scenario_fiches(c)
        finally:
            c.close()
        for e in echecs:
            print("ÉCHEC", e)
        print(f"scénario fiches : {len(echecs)} échec(s)")
        sys.exit(1 if echecs else 0)
    if a.captures:
        Path(a.captures).mkdir(parents=True, exist_ok=True)
    pages = PAGES + (FICHES if a.fiches else [])
    echecs = passe_html(pages)
    echecs += passe_chrome(PAGES, FICHES if a.fiches else None, a.captures)
    for e in echecs:
        print("ÉCHEC", e)
    print(f"{len(pages)} pages, {len(echecs)} échec(s)")
    sys.exit(1 if echecs else 0)


if __name__ == "__main__":
    main()
