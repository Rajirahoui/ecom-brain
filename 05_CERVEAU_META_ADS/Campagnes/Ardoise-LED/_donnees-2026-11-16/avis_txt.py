"""Met en texte un dump d'avis Amazon (liste de fiches). Usage : python -I avis_txt.py <dump.json> <sortie.txt>"""
import json, sys
d = json.loads(open(sys.argv[1], encoding="utf-8").read())
if isinstance(d, str):
    d = json.loads(d)
out = []
vus = set()
for o in d:
    out.append(f"### {o.get('dom','')} {o['asin']} {o.get('nb','')} — {o.get('titre','')}\n" + " | ".join(o.get('hist', [])))
    for r in o.get('revs', []):
        cle = (r.get('x') or '')[:120]
        if cle in vus:
            out.append("- (doublon d'une autre fiche)")
            continue
        vus.add(cle)
        out.append(f"- [{r.get('e','')}*] {r.get('ti','')} — {r.get('d','')[:45]}\n  {(r.get('x') or '').replace(chr(10),' ')[:1100]}")
open(sys.argv[2], "w", encoding="utf-8").write("\n".join(out))
print(len(out), "lignes")
