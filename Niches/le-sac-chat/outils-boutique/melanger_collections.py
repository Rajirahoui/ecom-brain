"""Mélange l'ordre des produits de chaque collection de le-sac-chat.

Règle de Raji (2026-11-01) : dans une collection, deux coloris du même sac ne
doivent jamais se suivre. On regarde aussi la case du dessous (2 colonnes sur
mobile, 4 sur ordinateur). Les produits déjà vendus restent en tête.

Usage :
    python3 melanger_collections.py                 # aperçu de toutes les collections
    python3 melanger_collections.py --collection sac-a-dos-pour-chat
    python3 melanger_collections.py --ecrire        # passe en tri manuel et réordonne

Les modèles viennent de modeles-sacs.json. Un produit absent de la table est
traité comme un modèle à part : l'y ajouter quand une nouvelle fiche arrive.
"""
import json
import os
import random
import sys
import time

ICI = os.path.dirname(os.path.abspath(__file__))

# Poids des voisinages : 1 = côte à côte, 2 et 4 = case du dessous (mobile, ordinateur),
# 3 et 5 = en diagonale sur ordinateur.
POIDS = {1: 100000, 2: 300, 4: 300, 3: 6, 5: 6}


def modele_ou_soi(table):
    return lambda handle: table.get(handle, handle)


def voisins_identiques(ordre, modele, distance):
    return sum(1 for i in range(len(ordre) - distance) if modele(ordre[i]) == modele(ordre[i + distance]))


def _cout(ordre, modele, rang, vendus):
    c = sum(p * voisins_identiques(ordre, modele, d) for d, p in POIDS.items())
    for pos, h in enumerate(ordre):
        recul = max(0, pos - rang[h])
        c += recul * (4.0 if vendus.get(h) else 0.15)
    return c


def _glouton(base, modele, hasard):
    reste = list(base)
    ordre = []
    while reste:
        def colle(h):
            return 1 if ordre and modele(ordre[-1]) == modele(h) else 0

        def penalite(h):
            return sum(p for d, p in POIDS.items() if d > 1 and len(ordre) >= d and modele(ordre[-d]) == modele(h))
        restant = {}
        for h in reste:
            restant[modele(h)] = restant.get(modele(h), 0) + 1
        # un modèle qui remplit la moitié des places restantes doit passer maintenant,
        # sinon ses derniers exemplaires finiront côte à côte en bas de la liste
        def urgent(h):
            return 1 if restant[modele(h)] >= (len(reste) + 1) // 2 else 0
        h = min(reste, key=lambda h: (colle(h), -urgent(h), penalite(h), reste.index(h) + hasard.random() * 3))
        ordre.append(h)
        reste.remove(h)
    return ordre


def arranger(base, modele, vendus, essais=200, graine=1101):
    """base : handles visibles dans l'ordre de priorité. Renvoie le nouvel ordre."""
    base = sorted(base, key=lambda h: (-vendus.get(h, 0), base.index(h)))
    rang = {h: i for i, h in enumerate(base)}
    hasard = random.Random(graine)
    meilleur, cout_meilleur = list(base), _cout(base, modele, rang, vendus)
    for _ in range(essais):
        ordre = _glouton(base, modele, hasard)
        cout = _cout(ordre, modele, rang, vendus)
        ameliore = True
        while ameliore:
            ameliore = False
            for i in range(len(ordre)):
                for j in range(i + 1, len(ordre)):
                    ordre[i], ordre[j] = ordre[j], ordre[i]
                    c = _cout(ordre, modele, rang, vendus)
                    if c < cout:
                        cout, ameliore = c, True
                    else:
                        ordre[i], ordre[j] = ordre[j], ordre[i]
        if cout < cout_meilleur:
            meilleur, cout_meilleur = list(ordre), cout
    return meilleur


def _ventes(gql):
    """Unités vendues par handle sur les 180 derniers jours (commandes réelles, sans test ni annulation)."""
    depuis = time.strftime("%Y-%m-%d", time.localtime(time.time() - 180 * 86400))
    q = """query($c:String,$q:String){ orders(first:100, after:$c, query:$q){ pageInfo{hasNextPage endCursor}
      nodes{ test cancelledAt lineItems(first:30){ nodes{ quantity product{ handle } } } } } }"""
    ventes, c = {}, None
    while True:
        d = gql(q, {"c": c, "q": f"created_at:>={depuis}"})["orders"]
        for o in d["nodes"]:
            if o["test"] or o["cancelledAt"]:
                continue
            for li in o["lineItems"]["nodes"]:
                if li["product"]:
                    h = li["product"]["handle"]
                    ventes[h] = ventes.get(h, 0) + li["quantity"]
        if not d["pageInfo"]["hasNextPage"]:
            return ventes
        c = d["pageInfo"]["endCursor"]


def _produits(gql, collection_id):
    q = """query($id:ID!,$c:String){ collection(id:$id){ products(first:100, after:$c, sortKey:COLLECTION_DEFAULT){
      pageInfo{hasNextPage endCursor} nodes{ id handle status } } } }"""
    out, c = [], None
    while True:
        d = gql(q, {"id": collection_id, "c": c})["collection"]["products"]
        out += d["nodes"]
        if not d["pageInfo"]["hasNextPage"]:
            return out
        c = d["pageInfo"]["endCursor"]


def _attendre_job(gql, job_id):
    for _ in range(60):
        if gql("""query($id:ID!){ job(id:$id){ done } }""", {"id": job_id})["job"]["done"]:
            return True
        time.sleep(1)
    return False


def main(argv):
    sys.path.insert(0, ICI)
    from admin import gql
    table = json.load(open(os.path.join(ICI, "modeles-sacs.json"), encoding="utf-8"))["modeles"]
    modele = modele_ou_soi(table)
    ecrire = "--ecrire" in argv
    cible = argv[argv.index("--collection") + 1] if "--collection" in argv else None
    vendus = _ventes(gql)
    cols = gql("""{ collections(first:100){ nodes{ id handle sortOrder ruleSet{ appliedDisjunctively } } } }""")["collections"]["nodes"]
    for col in cols:
        if cible and col["handle"] != cible:
            continue
        if col["ruleSet"]:
            print(f"## {col['handle']} : collection automatique, tri manuel impossible, ignorée")
            continue
        produits = _produits(gql, col["id"])
        visibles = [p["handle"] for p in produits if p["status"] == "ACTIVE"]
        caches = [p["handle"] for p in produits if p["status"] != "ACTIVE"]
        inconnus = [h for h in visibles if h not in table]
        ordre = arranger(visibles, modele, vendus) + caches
        avant = [voisins_identiques(visibles, modele, d) for d in (1, 2, 4)]
        apres = [voisins_identiques(ordre[:len(visibles)], modele, d) for d in (1, 2, 4)]
        print(f"## {col['handle']} ({col['sortOrder']}) : {len(visibles)} visibles, {len(caches)} cachés"
              f" | même modèle côte à côte / dessous mobile / dessous ordinateur : {avant} -> {apres}")
        if inconnus:
            print("   modèle inconnu, à ajouter dans modeles-sacs.json :", ", ".join(inconnus))
        for i, h in enumerate(ordre):
            print(f"   {i + 1:2} {modele(h)[:28]:28} {h}{'  (vendu x' + str(vendus[h]) + ')' if vendus.get(h) else ''}")
        if not ecrire:
            continue
        if col["sortOrder"] != "MANUAL":
            d = gql("""mutation($c:CollectionInput!){ collectionUpdate(input:$c){ collection{ sortOrder } userErrors{ message } } }""",
                    {"c": {"id": col["id"], "sortOrder": "MANUAL"}})["collectionUpdate"]
            print("   tri manuel :", d["collection"], d["userErrors"])
        ids = {p["handle"]: p["id"] for p in produits}
        moves = [{"id": ids[h], "newPosition": str(i)} for i, h in enumerate(ordre)]
        d = gql("""mutation($id:ID!,$m:[MoveInput!]!){ collectionReorderProducts(id:$id, moves:$m){ job{ id } userErrors{ field message } } }""",
                {"id": col["id"], "m": moves})["collectionReorderProducts"]
        if d["userErrors"]:
            print("   ERREUR :", d["userErrors"])
            continue
        fini = _attendre_job(gql, d["job"]["id"]) if d["job"] else True
        relu = [p["handle"] for p in _produits(gql, col["id"])]
        print("   écrit :", "ordre relu identique" if relu == ordre else f"ORDRE DIFFÉRENT (job fini={fini})")


if __name__ == "__main__":
    main(sys.argv[1:])
