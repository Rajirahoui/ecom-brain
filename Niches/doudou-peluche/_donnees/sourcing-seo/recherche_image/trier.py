"""Trie les resultats de recherche par image : garde les doudous et peluches bebe, ecarte le reste.

Lit q*.json, ecrit candidats.json : par requete, les cartes retenues avec prix, ventes, note,
et les drapeaux utiles (prenom brode, Choice, licence, animal de compagnie).
"""
import json, re, glob, os
D = os.path.dirname(os.path.abspath(__file__))
BEBE = re.compile(r"b[ée]b[ée]|nouveau-n|naissance|doudou|apais|confort|s[ée]curit[ée]|sommeil|dormir|peluche|lovey|comforter|mousseline|gaze|lange", re.I)
HORS = re.compile(r"chien de|pour chiens?|pour chats?|animaux de compagnie|couineur|à mâcher|cuisine|salle de bain|serviette de toilette|serviette à (main|suspendre)|bavoir|coque|maquillage|porte-cl[ée]|sac à dos|veilleuse|projecteur|tapis", re.I)
LICENCE = re.compile(r"disney|pok[ée]mon|pikachu|stitch|sanrio|hello kitty|kuromi|winnie|tigrou|marvel|squishmallow|jellycat|miffy|peppa|bluey|paw patrol|pat'patrouille|minnie|mickey|chiikawa|hachiware|usagi|momonga|tuanzi|capybara kawaii|labubu|sonny angel", re.I)
PRENOM = re.compile(r"personnalis|pr[ée]nom|nom (de |du )?b[ée]b[ée]|nom brod|customi", re.I)

def nombre(motif, s):
    m = re.search(motif, s)
    return m.group(1) if m else None

out = {}
for f in sorted(glob.glob(f"{D}/q*.json")):
    q = json.load(open(f))
    garde = []
    for c in q.get("resultats", []):
        t = c["texte"]
        if HORS.search(t) or not BEBE.search(t):
            continue
        prix = nombre(r"(\d+,\d{2})\s?€", t)
        ventes = nombre(r"\+?\s?([\d\s]+) vendus", t)
        garde.append({
            "url": c["url"], "titre": t[:170], "prix": float(prix.replace(",", ".")) if prix else None,
            "ventes": int(ventes.replace(" ", "")) if ventes else 0,
            "note": nombre(r"€\s?([1-5]\.\d)", t), "choice": t.startswith("Choice") or " Choice " in t[:20],
            "prenom": bool(PRENOM.search(t)), "licence": bool(LICENCE.search(t)), "img": c.get("img", ""),
        })
    out[q["id"]] = {"animal": q["animal"], "format": q["format"], "source": q["titre"], "boutique": q["boutique"], "retenus": garde}
json.dump(out, open(f"{D}/candidats.json", "w"), ensure_ascii=False, indent=1)
for k, v in out.items():
    r = [x for x in v["retenus"] if not x["licence"]]
    print(k, v["animal"], v["format"], "|", len(r), "retenus,", sum(1 for x in r if not x["prenom"]), "sans prenom")
