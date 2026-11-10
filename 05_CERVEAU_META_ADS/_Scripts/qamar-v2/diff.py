import json, re, unicodedata, sys
OLD = sys.argv[1]
def norm(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii','ignore').decode().lower()
    s = re.sub(r'^[\d\.\s:\-#]+', '', s)
    return re.sub(r'[^a-z0-9]+', ' ', s).strip()
old = json.load(open(OLD, encoding='utf-8'))
idx = {}
for o in old: idx.setdefault(norm(o['title']), []).append(o)
mod = None; new = []
for line in open('inventaire.txt', encoding='utf-8'):
    line = line.rstrip('\n')
    if line.startswith('### '): mod = line[4:]; continue
    m = re.match(r'- (.*) => /video/(.*)', line)
    if m: new.append({'module': mod, 'title': m.group(1), 'slug': m.group(2)})
for i, n in enumerate(new, 1):
    n['n'] = i
    hit = idx.get(norm(n['title']))
    n['old'] = [{'slug': h['slug'], 'module': h['module'], 'dur': h['duration']} for h in hit] if hit else []
json.dump(new, open('inventaire.json','w',encoding='utf-8'), ensure_ascii=False, indent=1)
cur = None
for n in new:
    if n['module'] != cur: cur = n['module']; print('\n##', cur)
    o = n['old']
    tag = ('= ' + o[0]['slug'] + ' (' + o[0]['module'] + ', %d:%02d)' % divmod(o[0]['dur'], 60)) if o else 'NOUVEAU'
    print(' ', n['title'][:55].ljust(55), '|', tag)
print('\nTotal', len(new), '| deja transcrites (titre identique):', sum(1 for n in new if n['old']), '| nouvelles:', sum(1 for n in new if not n['old']))
