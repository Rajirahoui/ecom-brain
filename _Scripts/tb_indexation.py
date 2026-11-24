"""Indexation Google des produits du store tabouret (Raji, 2026-11-25 : « indexe tous les produits en ligne »).

La Search Console n'accepte qu'environ 10 demandes d'indexation par 24 h glissantes, et les essais ratés comptent
(constaté le 16/11). Ce script prépare le travail du robot `_Scripts/gsc_indexer.mjs`, qui clique dans la Search
Console ouverte dans le Chrome debug 9260 et écrit chaque résultat dans le registre.

    python -I _Scripts/tb_indexation.py liste <urls.txt>   liste du jour ; code 4 = moins de 24 h depuis la dernière demande
    python -I _Scripts/tb_indexation.py bilan              produits sur Google, demandés, restants

Ordre : la page plan du site d'abord (elle relie tous les produits), puis les produits les plus récents.
Sortent de la liste : ce que le registre dit déjà sur Google ou déjà demandé. Les essais ratés y restent.
"""
from __future__ import annotations

import json
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI))  # python -I n'ajoute pas le dossier du script

BOUTIQUE = "https://le-tabouret-de-bar.com"
PLAN = f"{BOUTIQUE}/pages/plan-du-site"
REGISTRE = ICI.parent / "Niches/tabouret-de-bar/indexation-google.tsv"
CHAMPS = ("quand", "url", "etat", "resultat")
# Résultats d'une demande envoyée (réussie ou non) : chacun entame le quota des 24 h.
TENTATIVES = ("demandée", "QUOTA", "erreur")


def lire_registre(chemin: Path) -> list[dict]:
    if not chemin.exists():
        return []
    lignes = []
    for brut in chemin.read_text(encoding="utf-8").splitlines():
        if brut.strip():
            valeurs = (brut.split("\t") + [""] * 4)[:4]
            lignes.append(dict(zip(CHAMPS, valeurs)))
    return lignes


def _sur_google(registre: list[dict]) -> set[str]:
    return {l["url"] for l in registre if l["etat"] == "indexée"}


def _demandees(registre: list[dict]) -> set[str]:
    return {l["url"] for l in registre if l["resultat"] == "demandée"}


def _url(handle: str) -> str:
    return f"{BOUTIQUE}/products/{handle}"


def construire_liste(produits: list[dict], registre: list[dict]) -> list[str]:
    recents = sorted(produits, key=lambda p: p["publishedAt"], reverse=True)
    exclues = _sur_google(registre) | _demandees(registre)
    return [u for u in [PLAN] + [_url(p["handle"]) for p in recents] if u not in exclues]


def peut_demander(registre: list[dict], maintenant: datetime) -> bool:
    limite = maintenant - timedelta(hours=24)
    for l in registre:
        if l["resultat"].startswith(TENTATIVES):
            if datetime.fromisoformat(l["quand"].replace("Z", "+00:00")) > limite:
                return False
    return True


def bilan(produits: list[dict], registre: list[dict]) -> dict:
    urls = {_url(p["handle"]) for p in produits}
    google = urls & _sur_google(registre)
    demandes = (urls & _demandees(registre)) - google
    vus_absents = {l["url"] for l in registre if l["etat"] == "absente"} & urls
    return {"produits": len(urls), "sur_google": len(google), "demandes": len(demandes),
            "pas_encore_vus": len(vus_absents - google - demandes),
            "restants": len(urls - google - demandes)}


def produits_en_ligne() -> list[dict]:
    import shopify_admin as sa
    sa.assert_shop()
    q = """query($c: String) { products(first: 250, after: $c, query: "status:active") {
      pageInfo { hasNextPage endCursor } nodes { handle publishedAt onlineStoreUrl } } }"""
    tous, curseur = [], None
    while True:
        d = sa.gql(q, {"c": curseur})["products"]
        tous += d["nodes"]
        if not d["pageInfo"]["hasNextPage"]:
            break
        curseur = d["pageInfo"]["endCursor"]
    return [p for p in tous if p["onlineStoreUrl"] and p["publishedAt"]]


def main(argv: list[str]) -> int:
    registre = lire_registre(REGISTRE)
    if argv[:1] == ["liste"] and len(argv) == 2:
        if not peut_demander(registre, datetime.now(timezone.utc)):
            print("Dernière demande il y a moins de 24 h : on attend (quota de la Search Console).")
            return 4
        urls = construire_liste(produits_en_ligne(), registre)
        Path(argv[1]).write_text("\n".join(urls) + "\n", encoding="utf-8")
        print(f"{len(urls)} page(s) à traiter -> {argv[1]}")
        return 0
    if argv == ["bilan"]:
        print(json.dumps(bilan(produits_en_ligne(), registre), ensure_ascii=False))
        return 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
