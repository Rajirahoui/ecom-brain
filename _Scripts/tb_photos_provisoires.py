"""Téléverse dans Fichiers (Shopify) les photos provisoires des maquettes Le Tabouret de Bar.

Chaque URL unique des maquettes devient provisoire-NN-<nom>.jpg. La correspondance URL -> nom
est écrite dans Niches/tabouret-de-bar/maquette-src/photos-provisoires.json (relancer = ne
téléverse que les manquantes). Ces photos appartiennent à Maison Pavane et Monde du Tabouret :
à remplacer avant tout retrait du mot de passe (listé dans « Build — reste manuel »).
"""
from __future__ import annotations

import json
import re
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import shopify_admin as sa  # noqa: E402

RACINE = Path(__file__).resolve().parent.parent
SRC = RACINE / "Niches/tabouret-de-bar/maquette-src"
CARTE = SRC / "photos-provisoires.json"
MOTIF = re.compile(r"https://(?:www\.maisonpavane\.com|mondedutabouret\.fr)[^\"' )]+")


def urls_maquettes() -> list[str]:
    vues = []
    for f in ("accueil-v2.html", "fiche-produit-v1.html"):
        for u in MOTIF.findall((SRC / f).read_text(encoding="utf-8")):
            u = u.replace("&amp;", "&")
            if u not in vues:
                vues.append(u)
    return vues


def nom_fichier(i: int, url: str) -> str:
    base = url.split("?")[0].rsplit("/", 1)[-1]
    m = re.search(r"\.(jpe?g|png|webp|gif)$", base, flags=re.I)
    ext = m.group(1).lower() if m else "jpg"
    base = base[: m.start()] if m else base
    return f"provisoire-{i:02d}-{sa.slug(base)[:50]}.{ext}"


def source_haute_def(url: str) -> str:
    # largeur suffisante pour un héros : on remplace width=… par 1800
    return re.sub(r"width=\d+", "width=1800", url) if "width=" in url else url


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    sa.assert_shop()
    carte = json.loads(CARTE.read_text(encoding="utf-8")) if CARTE.exists() else {}
    m = """mutation($files:[FileCreateInput!]!){ fileCreate(files:$files){ files { id fileStatus } userErrors { field message } } }"""
    for i, u in enumerate(urls_maquettes(), 1):
        if u in carte:
            continue
        nom = nom_fichier(i, u)
        f = sa.gql(m, {"files": [{"originalSource": source_haute_def(u), "filename": nom, "contentType": "IMAGE",
                                    "alt": "Photo provisoire (maquette) — à remplacer", "duplicateResolutionMode": "REPLACE"}]})
        carte[u] = {"nom": nom, "id": f["fileCreate"]["files"][0]["id"]}
        CARTE.write_text(json.dumps(carte, ensure_ascii=False, indent=1), encoding="utf-8")
    # attente du traitement et contrôle
    q = """query($ids:[ID!]!){ nodes(ids:$ids){ ... on MediaImage { id fileStatus image { url } } } }"""
    for _ in range(30):
        ids = [v["id"] for v in carte.values()]
        etats = []
        for k in range(0, len(ids), 50):
            etats += sa.gql(q, {"ids": ids[k:k + 50]})["nodes"]
        en_cours = [e for e in etats if e and e["fileStatus"] not in ("READY", "FAILED")]
        echecs = [e["id"] for e in etats if e and e["fileStatus"] == "FAILED"]
        if not en_cours:
            print(f"{len(etats)} fichiers, {len(echecs)} en échec", echecs[:5])
            for v in carte.values():
                v["pret"] = v["id"] not in echecs
            CARTE.write_text(json.dumps(carte, ensure_ascii=False, indent=1), encoding="utf-8")
            return
        time.sleep(5)
    print("délai dépassé, relancer pour finir le contrôle")


if __name__ == "__main__":
    main()
