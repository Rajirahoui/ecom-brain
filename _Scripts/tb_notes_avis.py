"""Notes d'avis réels des produits du store tabouret de bar : metafields tbar.note et tbar.nb_avis.

Raji (2026-11-24) : afficher les étoiles sous le titre des produits, avec les avis réels des produits, sans
application d'avis. La note et le nombre d'avis viennent de la fiche fournisseur du MÊME modèle
(`Niches/tabouret-de-bar/refs/temu-<id>/data.json`, champ `review` : `num`, `score`), jamais de la note de la
boutique (`boutique_score`). Un produit sans avis n'a pas de metafield : la carte n'affiche pas d'étoiles.
Les copies portent la note de leur original (même `temu`).

Pas de JSON-LD aggregateRating : Google refuse les avis recueillis ailleurs que sur le site.

    SHOPIFY_ENV_FILE=~/.shopify-tabouret.env python -I _Scripts/tb_notes_avis.py          # aperçu
    SHOPIFY_ENV_FILE=~/.shopify-tabouret.env python -I _Scripts/tb_notes_avis.py --push   # metafieldsSet
"""
from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Callable

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI))
REFS = ICI.parent / "Niches" / "tabouret-de-bar" / "refs"


def note_de(data: dict) -> tuple[float, int] | None:
    r = data.get("review") or {}
    return (float(r["score"]), int(r["num"])) if r.get("num") and r.get("score") else None


def notes_par_handle(fiches: list[dict], donnees: Callable[[str], dict | None]) -> dict[str, tuple[float, int]]:
    out = {}
    for f in fiches:
        d = donnees(str(f.get("temu", "")))
        n = note_de(d) if d else None
        if n:
            out[f["handle"]] = n
    return out


def metafields_de(pid: str, note: tuple[float, int]) -> list[dict]:
    return [{"ownerId": pid, "namespace": "tbar", "key": "note", "type": "number_decimal", "value": f"{note[0]:.1f}"},
            {"ownerId": pid, "namespace": "tbar", "key": "nb_avis", "type": "number_integer", "value": str(note[1])}]


def _donnees(temu: str) -> dict | None:
    p = REFS / f"temu-{temu}" / "data.json"
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else None


def main(argv: list[str]) -> int:
    import shopify_admin as sa
    from tb_copies import toutes_les_fiches
    from tb_produit_du_jour import produits_shopify
    sys.stdout.reconfigure(encoding="utf-8")
    sa.assert_shop()
    ids = {p["handle"]: p["id"] for p in produits_shopify()}
    notes = {h: n for h, n in notes_par_handle(toutes_les_fiches(), _donnees).items() if h in ids}
    print(f"{len(notes)} produits avec une note réelle sur {len(ids)}")
    if "--push" not in argv:
        for h, n in sorted(notes.items()):
            print(f"  {n[0]:.1f} ({n[1]}) {h}")
        return 0
    m = """mutation($m:[MetafieldsSetInput!]!){ metafieldsSet(metafields:$m){ userErrors { field message } } }"""
    lot = [mf for h, n in notes.items() for mf in metafields_de(ids[h], n)]
    for i in range(0, len(lot), 24):  # metafieldsSet : 25 metafields au plus par appel
        sa.gql(m, {"m": lot[i:i + 24]})
    print(f"poussé : {len(lot)} metafields")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
