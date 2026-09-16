# Extrait les avis d'une page Trustpilot rendue par Chrome, depuis le JSON embarque.
import io, re, sys, json, glob, html

def texts(node, out):
    if isinstance(node, dict):
        if 'text' in node and 'rating' in node and isinstance(node.get('text'), str):
            out.append((node.get('rating'), (node.get('title') or '').strip(),
                        node['text'].strip(), (node.get('dates') or {}).get('publishedDate', '')[:10]))
        for v in node.values():
            texts(v, out)
    elif isinstance(node, list):
        for v in node:
            texts(v, out)

seen = set()
for path in sorted(glob.glob(sys.argv[1])):
    h = io.open(path, encoding='utf-8', errors='replace').read()
    m = re.search(r'<script id="__NEXT_DATA__"[^>]*>(.*?)</script>', h, re.S)
    if not m:
        print('## %s : pas de donnees' % path); continue
    try:
        data = json.loads(m.group(1))
    except Exception as e:
        print('## %s : JSON illisible (%s)' % (path, e)); continue
    out = []
    texts(data, out)
    dom = re.sub(r'^tp_|_p\d+\.html$', '', path.split('/')[-1])
    print('=' * 84)
    print('### %s — %d avis' % (dom, len(out)))
    for rating, title, body, date in out:
        body = re.sub(r'\s+', ' ', html.unescape(body))
        key = body[:80]
        if key in seen or len(body) < 45:
            continue
        seen.add(key)
        print('  [%s★ %s] %s' % (rating, date, title))
        print('      « %s »' % body[:600])
