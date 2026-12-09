"""Traductions du contenu Calinuage : source.json + mémoires → entrées translationsRegister.

Usage : python3 i18n/enregistrer.py --langue de           (simulation : manquants, non traduits)
        python3 i18n/enregistrer.py --langue de --ecrire  (relit les digests, saute ce qui a changé, écrit)
"""
import json
import re
import sys
import time
import unicodedata
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI))
import segments  # noqa: E402
from glossaire import option  # noqa: E402

CLAUSE = {"de": "Maßgeblich ist die französische Fassung.", "nl": "De Franse versie is bindend.",
          "en": "The French version prevails."}
LEGAUX = {"livraison", "retours", "cgv", "cgu", "mentions-legales", "confidentialite"}
NON_TRADUITS = {"product_type"}  # le thème compare product.type à 'Peluche' : c'est un code
MOIS_FR = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre", "octobre", "novembre", "décembre"]
MOIS = {"de": ["Januar", "Februar", "März", "April", "Mai", "Juni", "Juli", "August", "September", "Oktober", "November", "Dezember"],
        "nl": ["januari", "februari", "maart", "april", "mei", "juni", "juli", "augustus", "september", "oktober", "november", "december"],
        "en": ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]}


def memoire(langue):
    f = ICI / "memoire" / f"{langue}.json"
    return json.loads(f.read_text()) if f.exists() else {}


def _date(v, langue):
    m = re.fullmatch(r"(\d{1,2}) (\S+) (\d{4})", v.strip())
    if not m or m.group(2) not in MOIS_FR:
        return v
    j, mois, a = int(m.group(1)), MOIS[langue][MOIS_FR.index(m.group(2))], m.group(3)
    return f"{j}. {mois} {a}" if langue == "de" else f"{j} {mois} {a}"


# ---- texte riche Shopify (metafield rich_text_field) <-> HTML en ligne -------------------------
def _riche_vers_html(enfants):
    out = []
    for n in enfants:
        if n.get("type") == "link":
            titre = f' title="{n["title"]}"' if n.get("title") else ""
            out.append(f'<a href="{n.get("url", "")}"{titre}>{_riche_vers_html(n.get("children", []))}</a>')
        else:
            t = n.get("value", "")
            if n.get("italic"):
                t = f"<i>{t}</i>"
            if n.get("bold"):
                t = f"<b>{t}</b>"
            out.append(t)
    return "".join(out)


def _html_vers_riche(html):
    racine, pile, gras, ital = [], [], False, False
    for j in re.split(r'(<b>|</b>|<i>|</i>|<a href="[^"]*"(?: title="[^"]*")?>|</a>)', html):
        if not j:
            continue
        cible = pile[-1]["children"] if pile else racine
        if j in ("<b>", "</b>"):
            gras = j == "<b>"
        elif j in ("<i>", "</i>"):
            ital = j == "<i>"
        elif j.startswith("<a "):
            m = re.match(r'<a href="([^"]*)"(?: title="([^"]*)")?>', j)
            lien = {"type": "link", "url": m.group(1), "children": []}
            if m.group(2):
                lien["title"] = m.group(2)
            cible.append(lien)
            pile.append(lien)
        elif j == "</a>":
            if not pile:
                raise segments.SegmentManquant(f"balise </a> orpheline : {html[:60]}")
            pile.pop()
        else:
            n = {"type": "text", "value": j}
            if gras:
                n["bold"] = True
            if ital:
                n["italic"] = True
            cible.append(n)
    if pile or gras or ital:
        raise segments.SegmentManquant(f"balises non refermées : {html[:60]}")
    return racine


def _riche(noeud, f):
    enfants = noeud.get("children", [])
    if enfants and all(e.get("type") in ("text", "link") for e in enfants):
        html = _riche_vers_html(enfants)
        if re.search(r"[A-Za-zÀ-ÿ]", re.sub(r"<[^>]+>", "", html)):
            noeud["children"] = _html_vers_riche(f(html))
        return
    for e in enfants:
        _riche(e, f)


# ---- une valeur traduisible -> sa traduction ------------------------------------------------
def _appliquer(res, item, f, langue):
    v, mf = item["value"], res.get("mf")
    if mf == "cal.avis":
        d = json.loads(v)
        for a in d.get("avis", []):
            if a.get("texte"):
                a["texte"] = segments.recomposer(a["texte"], {a["texte"].strip(): f(a["texte"].strip())}) if a["texte"].strip() else a["texte"]
                a["traduit"] = True
            if a.get("date"):
                a["date"] = _date(a["date"], langue)
        return json.dumps(d, ensure_ascii=False)
    if mf == "cal.pourquoi":
        d = json.loads(v)
        if d.get("titre"):
            d["titre"] = f(d["titre"])
        for c in d.get("cartes", []):
            for k in ("titre", "texte"):
                if c.get(k):
                    c[k] = f(c[k])
        return json.dumps(d, ensure_ascii=False)
    if mf == "cal.faq":
        d = json.loads(v)
        for qa in d:
            for k in ("q", "a"):
                if qa.get(k):
                    qa[k] = f(qa[k])
        return json.dumps(d, ensure_ascii=False)
    if res.get("mf_type") == "list.single_line_text_field":
        return json.dumps([f(x) if x.strip() else x for x in json.loads(v)], ensure_ascii=False)
    if res.get("mf_type") == "rich_text_field":
        d = json.loads(v)
        _riche(d, f)
        return json.dumps(d, ensure_ascii=False)
    return segments._parcours(v, f)


def _cle_ignoree(res, item, surcharges, langue):
    return (item["key"] in NON_TRADUITS or item["key"] == "handle"
            or (res["handle"], item["key"], langue) in surcharges
            or (res["type"] == "PRODUCT_OPTION" and item["key"] == "name" and option(item["value"], langue)))


def textes(res, item, surcharges, langue):
    """Segments que la mémoire doit contenir pour traduire cet élément."""
    if _cle_ignoree(res, item, surcharges, langue) or not (item.get("value") or "").strip():
        return []
    vus = []
    _appliquer(res, item, lambda s: vus.append(s) or s, langue)
    return vus


def _frais(item):
    return item.get("digest_actuel", item["digest"]) == item["digest"]


def _slug(texte, langue):
    t = texte.lower()
    if langue == "de":
        t = t.replace("ä", "ae").replace("ö", "oe").replace("ü", "ue").replace("ß", "ss")
    t = unicodedata.normalize("NFKD", t).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", t).strip("-")[:80].strip("-")


def entrees(source, memoires, surcharges, langue, manquants=None):
    mem = memoires.get(langue, {})

    def trad(s):
        if s not in mem:
            raise segments.SegmentManquant(s)
        return mem[s]

    pris = {(r["type"], v) for r in source for (h, k, l), v in surcharges.items()
            if k == "handle" and l == langue and h == r["handle"]}
    pris |= {(r["type"], r["handle"]) for r in source}  # un handle d'origine reste pris dans chaque langue
    out = {}
    for res in source:
        legal = res["type"] == "SHOP_POLICY" or (res["type"] == "PAGE" and res["handle"] in LEGAUX)
        inputs = []
        for item in res["contenu"]:
            k = item["key"]
            if not _frais(item) or k in NON_TRADUITS or not (item.get("value") or "").strip():
                continue
            cle = (res["handle"], k, langue)
            try:
                if cle in surcharges:
                    v = surcharges[cle]
                elif k == "handle":
                    continue
                elif res["type"] == "PRODUCT_OPTION" and k == "name" and option(item["value"], langue):
                    v = option(item["value"], langue)
                else:
                    v = _appliquer(res, item, trad, langue)
            except segments.SegmentManquant as e:
                if manquants is None:
                    raise
                manquants.append(str(e))
                continue
            if legal and k in ("body", "body_html"):
                v = v.rstrip() + f"\n<p>{CLAUSE[langue]}</p>"
            inputs.append({"locale": langue, "key": k, "value": v, "translatableContentDigest": item["digest"]})
        poignee = next((i for i in res["contenu"] if i["key"] == "handle" and _frais(i)), None)
        titre = next((i["value"] for i in inputs if i["key"] == "title"), None)
        if poignee and (res["handle"], "handle", langue) not in surcharges and titre:
            base = _slug(titre, langue) or res["handle"]
            if base == res["handle"]:
                base = None  # même handle qu'en français : rien à traduire
            h, n = base, 2
            while base and (res["type"], h) in pris:
                h, n = f"{base}-{n}", n + 1
            if base:
                pris.add((res["type"], h))
                inputs.append({"locale": langue, "key": "handle", "value": h, "translatableContentDigest": poignee["digest"]})
        if inputs:
            out[res["resourceId"]] = inputs
    return out


# ---- écriture -------------------------------------------------------------------------------
def _rafraichir(env, source):
    from boutique import graphql
    actuels, ids = {}, [r["resourceId"] for r in source]
    for i in range(0, len(ids), 100):
        r = graphql(env, """query($ids: [ID!]!) { translatableResourcesByIds(first: 100, resourceIds: $ids) {
          nodes { resourceId translatableContent { key digest } } } }""", {"ids": ids[i:i + 100]})
        for n in r["data"]["translatableResourcesByIds"]["nodes"]:
            for c in n["translatableContent"]:
                actuels[(n["resourceId"], c["key"])] = c["digest"]
    for r in source:
        for item in r["contenu"]:
            item["digest_actuel"] = actuels.get((r["resourceId"], item["key"]), "absent")


def _ecrire(env, e):
    from boutique import graphql
    ids, erreurs = list(e), []
    for i in range(0, len(ids), 20):
        lot = ids[i:i + 20]
        corps = " ".join(f'r{j}: translationsRegister(resourceId: $id{j}, translations: $t{j}) {{ userErrors {{ field message }} }}'
                         for j in range(len(lot)))
        decl = ", ".join(f"$id{j}: ID!, $t{j}: [TranslationInput!]!" for j in range(len(lot)))
        variables = {**{f"id{j}": rid for j, rid in enumerate(lot)}, **{f"t{j}": e[rid] for j, rid in enumerate(lot)}}
        for essai in range(5):
            r = graphql(env, f"mutation({decl}) {{ {corps} }}", variables)
            if not r.get("errors"):
                break
            if "THROTTLED" not in json.dumps(r["errors"]):
                erreurs.append(r["errors"])
                break
            time.sleep(2 + essai * 2)
        for j, rid in enumerate(lot):
            ue = ((r.get("data") or {}).get(f"r{j}") or {}).get("userErrors") or []
            if ue:
                erreurs.append((rid, ue))
    return erreurs


def main(argv):
    langue = argv[argv.index("--langue") + 1]
    ecrire = "--ecrire" in argv
    import mots_cles
    source = json.loads((ICI / "source.json").read_text())
    env = None
    if ecrire:
        sys.path.insert(0, str(ICI.parent))
        from boutique import charger_env, verifier_boutique
        env = charger_env("~/.shopify-calinuage.env")
        verifier_boutique(env, "016bth-kb.myshopify.com")
        _rafraichir(env, source)
    manquants = []
    e = entrees(source, {langue: memoire(langue)}, mots_cles.SURCHARGES, langue, manquants)
    sautes = [(r["handle"], i["key"]) for r in source for i in r["contenu"] if not _frais(i)]
    handles = [i["value"] for v in e.values() for i in v if i["key"] == "handle"]
    print(f"{langue} : {len(e)} ressources, {sum(map(len, e.values()))} valeurs, "
          f"{len(set(manquants))} segments manquants, {len(handles) - len(set(handles))} collisions de handle, "
          f"{len(sautes)} sautés (changés depuis l'extraction)")
    for s in list(dict.fromkeys(manquants))[:10]:
        print("  non traduit :", s[:90])
    for s in sautes[:10]:
        print("  sauté :", s)
    if ecrire:
        if manquants:
            print("REFUS : des segments manquent, rien n'est écrit")
            return 1
        erreurs = _ecrire(env, e)
        print(f"écrit, {len(erreurs)} erreurs")
        for x in erreurs[:10]:
            print("  ", str(x)[:200])
        return 1 if erreurs else 0
    return 1 if manquants else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
