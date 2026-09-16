# Extrait les avis d'une fiche produit Amazon rendue par Chrome, depuis le texte a plat.
import io, re, sys, html, glob

MOTIF = re.compile(
    r'(\d) étoiles? sur 5\s+(.{0,140}?)\s+Avis laissé en (\w+) le (\d{1,2} \w+ \d{4})(.*?)'
    r'(?=\d étoiles? sur 5|Signaler|$)', re.S)

for path in sorted(glob.glob(sys.argv[1])):
    h = io.open(path, encoding='utf-8', errors='replace').read()
    asin = re.search(r'rev_([A-Z0-9]{10})', path).group(1)
    t = re.sub(r'<(script|style)[^>]*>.*?</\1>', ' ', h, flags=re.S)
    t = re.sub(r'<[^>]+>', ' ', t)
    t = re.sub(r'\s+', ' ', html.unescape(t))
    seen, out = set(), []
    for star, title, pays, date, body in MOTIF.findall(t):
        body = re.sub(r'^(Couleur|Taille|Style|Motif)\s*:.*?(Achat vérifié|)\s*', '', body).strip()
        body = body.replace('Achat vérifié', '').replace('Utile', '').strip()
        if len(body) < 40:
            continue
        key = body[:70]
        if key in seen:
            continue
        seen.add(key)
        out.append((star, title.strip(), pays, date, body[:500]))
    print('=' * 80)
    print('%s — %d avis' % (asin, len(out)))
    for s, ti, p, d, b in out[:10]:
        print('  [%s★] %s  (%s, %s)' % (s, ti, p, d))
        print('        « %s »' % b)
