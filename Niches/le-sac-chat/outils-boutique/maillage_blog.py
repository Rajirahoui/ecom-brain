"""Maillage du blog le-sac-chat (plan : PLAN-maillage-blog-2026-11-02.md).

1. repointer() : les liens dont le texte est exactement « sac de transport pour chat »
   vont vers la page d'accueil ; les liens vers l'adresse redirigée
   /collections/sac-de-transport-pour-chat vont vers /collections/tous-nos-sacs.
2. ajouter_lien() : chaque article d'une grappe reçoit un lien vers sa collection,
   posé sur une expression déjà présente dans un paragraphe (3 liens au plus).

    python3 maillage_blog.py --dry-run
    python3 maillage_blog.py --appliquer
"""
import html
import json
import re
import sys

MOT_PRINCIPAL = 'sac de transport pour chat'
ANCIENNE = '/collections/sac-de-transport-pour-chat'
TOUS = '/collections/tous-nos-sacs'
STYLE = 'color:#F7888A;font-weight:bold;text-decoration:underline'
MAX_LIENS = 3

LIEN = re.compile(r'<a\b([^>]*)>(.*?)</a>', re.S | re.I)
HREF = re.compile(r'''href\s*=\s*(["'])(.*?)\1''', re.S | re.I)
BLOC = re.compile(r'<(p|li)\b[^>]*>(.*?)</\1>', re.S | re.I)

# Ordre de priorité : la première grappe trouvée gagne.
GRAPPES = [
    ('sac-de-transport-pour-2-chats', r'(?:2|deux)[- ]chats'),
    ('sac-de-transport-pour-chaton', r'chaton'),
    ('sac-de-transport-pour-chat-10-kg', r'(?<!\d)10[- ]?kg'),
    ('sac-de-transport-pour-chat-7-kg', r'(?<!\d)7[- ]?kg'),
    ('sac-de-transport-pour-chat-xxl', r'xxl|grands?[- ]chats?|maine[- ]coon|chat[- ]lourd|gros[- ]chat'),
    ('sac-de-transport-avion-pour-chat', r'avion|cabine|a[ée]rien|compagnie'),
]

# Expressions sur lesquelles poser le lien, de la plus précise à la plus large.
EXPRESSIONS = {
    'sac-de-transport-avion-pour-chat': ['sac de transport avion pour chat', 'sac de transport pour chat en avion',
                                         'sac de transport avion', 'sac de transport cabine', 'sac de cabine',
                                         'sacs de cabine', 'sac cabine', 'sac avion'],
    'sac-de-transport-pour-2-chats': ['sac de transport pour 2 chats', 'sac de transport pour deux chats',
                                      'sac pour 2 chats', 'sac pour deux chats', 'sac double'],
    'sac-de-transport-pour-chaton': ['sac de transport pour chaton', 'sacs de transport pour chaton',
                                     'sac de transport chaton', 'sac à dos pour chaton', 'sac pour chaton',
                                     'sac pour un chaton'],
    'sac-de-transport-pour-chat-xxl': ['sac de transport pour chat xxl', 'sac de transport xxl',
                                       'sac de transport pour grand chat', 'sac de transport maine coon',
                                       'sac pour grand chat', 'sac pour maine coon', 'sac xxl', 'grand chat'],
    'sac-de-transport-pour-chat-7-kg': ['sac de transport pour chat 7 kg', 'sac de transport 7 kg',
                                        'sac pour chat de 7 kg', 'jusqu\'à 7 kg', '7 kg'],
    'sac-de-transport-pour-chat-10-kg': ['sac de transport pour chat 10 kg', 'sac de transport 10 kg',
                                         'sac pour chat de 10 kg', 'jusqu\'à 10 kg', '10 kg'],
}


def _cible(href):
    h = re.sub(r'^https?://(www\.)?le-sac-chat\.com', '', href.strip())
    h = h.split('#')[0].split('?')[0]
    return h.rstrip('/') or '/'


def _texte(inner):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', inner))).strip().lower()


def _sans_scripts(body):
    return re.sub(r'<script\b.*?</script>', '', body, flags=re.S | re.I)


def repointer(body):
    stats = {'home': 0, 'fix': 0}

    def remplacer(m):
        attrs, inner = m.group(1), m.group(2)
        h = HREF.search(attrs)
        if not h:
            return m.group(0)
        cible = _cible(h.group(2))
        if cible not in (TOUS, ANCIENNE):
            return m.group(0)
        if _texte(inner) == MOT_PRINCIPAL:
            neuf, stats['home'] = '/', stats['home'] + 1
        elif cible == ANCIENNE:
            neuf, stats['fix'] = TOUS, stats['fix'] + 1
        else:
            return m.group(0)
        q = h.group(1)
        attrs = attrs[:h.start()] + f'href={q}{neuf}{q}' + attrs[h.end():]
        return f'<a{attrs}>{inner}</a>'

    return LIEN.sub(remplacer, body), stats['home'], stats['fix']


def grappe(handle, title):
    t = f'{handle} {title}'.lower()
    for collection, motif in GRAPPES:
        if re.search(motif, t):
            return collection
    return None


def _motif(expr):
    morceaux = [re.escape(w) for w in expr.split(' ')]
    return re.compile(r'(?<![\w-])' + r'(?:\s|&nbsp;|\xa0)+'.join(morceaux) + r'(?![\w-])', re.I)


def _style_du_site(body):
    m = re.search(r'<a\b[^>]*style="([^"]+)"', body, re.I)
    return m.group(1) if m else STYLE


def _envelopper(body, collection, expressions):
    style = _style_du_site(body)
    blocs = list(BLOC.finditer(body))
    for expr in expressions:
        motif = _motif(expr)
        for b in blocs:
            inner = b.group(2)
            pieces = re.split(r'(<a\b.*?</a>|<[^>]+>)', inner, flags=re.S | re.I)
            for i, piece in enumerate(pieces):
                if piece.startswith('<'):
                    continue
                m = motif.search(piece)
                if not m:
                    continue
                trouve = m.group(0)
                a = (f'<a href="/collections/{collection}" title="{html.escape(_texte(trouve), quote=True)}" '
                     f'style="{style}">{trouve}</a>')
                pieces[i] = piece[:m.start()] + a + piece[m.end():]
                neuf_inner = ''.join(pieces)
                debut, fin = b.span(2)
                return body[:debut] + neuf_inner + body[fin:]
    return None


def ajouter_lien(body, collection, expressions):
    visibles = _sans_scripts(body)
    liens = list(LIEN.finditer(visibles))
    cibles = [_cible(h.group(2)) for m in liens for h in [HREF.search(m.group(1))] if h]
    if f'/collections/{collection}' in cibles:
        return body, 'deja'
    travail = body
    if len(liens) >= MAX_LIENS:
        retirable = None
        for m in LIEN.finditer(body):
            h = HREF.search(m.group(1))
            if h and _cible(h.group(2)) == TOUS and _texte(m.group(2)) != MOT_PRINCIPAL:
                retirable = m
                break
        if not retirable:
            return body, 'plein'
        travail = body[:retirable.start()] + retirable.group(2) + body[retirable.end():]
    neuf = _envelopper(travail, collection, expressions)
    if neuf is None:
        return body, 'introuvable'
    return neuf, 'ajoute'


# ---------- Admin API ----------

def _articles():
    from admin import gql
    q = '{ blogs(first: 2) { nodes { articles(first: 250) { nodes { id handle title isPublished body } } } } }'
    return [a for b in gql(q)['blogs']['nodes'] for a in b['articles']['nodes']]


def _calculer(articles):
    lignes = []
    for a in articles:
        if not a['isPublished']:
            continue
        avant = a['body'] or ''
        corps, home, fix = repointer(avant)
        col = grappe(a['handle'], a['title'])
        action = '-'
        if col:
            corps, action = ajouter_lien(corps, col, EXPRESSIONS[col])
        lignes.append({'id': a['id'], 'handle': a['handle'], 'home': home, 'fix': fix,
                       'grappe': col, 'action': action, 'avant': avant, 'apres': corps})
    return lignes


def main(mode):
    import collections
    lignes = _calculer(_articles())
    changes = [l for l in lignes if l['apres'] != l['avant']]
    print(f"articles publiés : {len(lignes)} ; modifiés : {len(changes)}")
    print(f"liens vers l'accueil : {sum(l['home'] for l in lignes)} ; adresses redirigées corrigées : {sum(l['fix'] for l in lignes)}")
    print('liens de grappe :', dict(collections.Counter(l['action'] for l in lignes if l['grappe'])))
    for col in EXPRESSIONS:
        c = collections.Counter(l['action'] for l in lignes if l['grappe'] == col)
        print(f'  {col:<36} {dict(c)}')
    rapport = [{k: v for k, v in l.items() if k not in ('avant', 'apres')} for l in lignes]
    with open('sauvegardes-2026-11-02/maillage-rapport.json', 'w') as f:
        json.dump(rapport, f, ensure_ascii=False, indent=1)
    if mode != '--appliquer':
        return
    from admin import gql
    with open('sauvegardes-2026-11-02/articles-avant.json', 'w') as f:
        json.dump([{'id': l['id'], 'handle': l['handle'], 'body': l['avant']} for l in changes], f, ensure_ascii=False)
    m = ('mutation($id: ID!, $a: ArticleUpdateInput!) { articleUpdate(id: $id, article: $a) '
         '{ article { id } userErrors { field message } } }')
    erreurs = 0
    for l in changes:
        r = gql(m, {'id': l['id'], 'a': {'body': l['apres']}})
        if r['articleUpdate']['userErrors']:
            erreurs += 1
            print('ERREUR', l['handle'], r['articleUpdate']['userErrors'])
    print(f'écrits : {len(changes) - erreurs} ; erreurs : {erreurs}')


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else '--dry-run')
