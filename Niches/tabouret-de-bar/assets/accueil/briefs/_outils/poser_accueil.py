"""Pose les photos d'accueil refaites avec nos tabourets (2026-11-17).

1. PNG -> JPEG, envoi dans Contenu > Fichiers (accueil-<id>.jpg).
2. Remplace les photos provisoires correspondantes dans templates/index.json du thème en ligne.
3. Met à jour maquette-src/photos-provisoires.json pour qu'un rebuild garde nos photos.

Usage : python3 poser_accueil.py [--dry-run] [id ...]
"""
from __future__ import annotations

import io
import json
import re
import sys
import time
from pathlib import Path

RACINE = Path("/Users/redle/Desktop/Ecom Brain")
sys.path.insert(0, str(RACINE / "_Scripts"))
import subprocess  # noqa: E402
import tempfile  # noqa: E402
from PIL import Image  # noqa: E402

import shopify_admin as sa  # noqa: E402

NICHE = RACINE / "Niches/tabouret-de-bar"
DOSSIER = NICHE / "assets/accueil"
CARTE = NICHE / "maquette-src/photos-provisoires.json"
THEME = "gid://shopify/OnlineStoreTheme/211229081925"

# id -> (photos provisoires remplacées, texte alternatif)
PLAN = {
    "01-heros-gauche": (["provisoire-01-"], "Tabouret de bar en velours gris foncé devant un îlot en pierre"),
    "02-heros-droite": (["provisoire-02-"], "Deux tabourets de bar en simili cuir cognac devant un îlot en chêne"),
    "03-mosaique-grand": (["provisoire-03-"], "Deux tabourets de bar en bois et cannage devant un îlot en noyer et marbre"),
    "04-chaises-de-bar": (["provisoire-04-"], "Chaises de bar en bois et lin autour d'un îlot blanc"),
    "05-reglables": (["provisoire-05-"], "Tabouret de bar réglable en velours marron sur pied central"),
    "06-pivotants": (["provisoire-06-", "provisoire-09-"], "Deux tabourets de bar pivotants en velours crème devant un îlot en marbre"),
    "07-avec-dossier": (["provisoire-07-"], "Tabourets de bar en bois à dossier blanc autour d'un îlot bleu nuit"),
    "35-style-industriel": (["provisoire-35-"], "Quatre tabourets de bar industriels devant un îlot vert sauge"),
    "36-style-scandinave": (["provisoire-36-"], "Tabourets de bar scandinaves noirs et pieds en hêtre devant un îlot blanc"),
    "37-style-bois": (["provisoire-37-"], "Deux tabourets de bar en bois d'acacia autour d'une table haute"),
    "38-style-velours": (["provisoire-38-"], "Tabouret de bar en velours noir à accoudoirs"),
    "47-lettre": (["provisoire-47-"], "Tabouret de bar scandinave blanc, pieds en hêtre"),
    "50-hauteurs": (["accueil-ilot-velours-bleu"], "Deux tabourets de bar en velours vert devant un îlot en enduit et noyer"),
    "51-guide": (["accueil-guide-hauteur-lin-gris"], "Deux tabourets de bar réglables en velours bleu canard devant un îlot en chêne"),
}


def jpeg(p: Path) -> bytes:
    im = Image.open(p).convert("RGB")
    if im.width > 1800:
        im = im.resize((1800, round(im.height * 1800 / im.width)), Image.LANCZOS)
    b = io.BytesIO()
    im.save(b, "JPEG", quality=88, optimize=True, progressive=True)
    return b.getvalue()


def envoyer(nom: str, data: bytes, alt: str) -> str:
    m = """mutation($input:[StagedUploadInput!]!){ stagedUploadsCreate(input:$input){
      stagedTargets { url resourceUrl parameters { name value } } userErrors { field message } } }"""
    t = sa.gql(m, {"input": [{"resource": "FILE", "filename": nom, "mimeType": "image/jpeg",
                               "httpMethod": "POST", "fileSize": str(len(data))}]})["stagedUploadsCreate"]["stagedTargets"][0]
    champs = {p["name"]: p["value"] for p in t["parameters"]}
    with tempfile.NamedTemporaryFile(suffix=".jpg", delete=False) as tmp:
        tmp.write(data)
    cmd = ["curl", "-s", "-o", "/dev/null", "-w", "%{http_code}", "--max-time", "180"]
    for k, v in champs.items():
        cmd += ["--form-string", f"{k}={v}"]
    cmd += ["-F", f"file=@{tmp.name};type=image/jpeg;filename={nom}", t["url"]]
    code = subprocess.run(cmd, capture_output=True, text=True).stdout.strip()
    Path(tmp.name).unlink()
    if code not in ("200", "201", "204"):
        raise sa.ShopifyError(f"envoi {nom} : HTTP {code}")
    f = sa.gql("""mutation($files:[FileCreateInput!]!){ fileCreate(files:$files){ files { id fileStatus } userErrors { field message } } }""",
               {"files": [{"originalSource": t["resourceUrl"], "filename": nom, "contentType": "IMAGE", "alt": alt,
                           "duplicateResolutionMode": "REPLACE"}]})
    return f["fileCreate"]["files"][0]["id"]


def attendre(ids: list[str]) -> None:
    q = """query($ids:[ID!]!){ nodes(ids:$ids){ ... on MediaImage { id fileStatus image { width height } } } }"""
    for _ in range(40):
        etats = sa.gql(q, {"ids": ids})["nodes"]
        if all(e and e["fileStatus"] in ("READY", "FAILED") for e in etats):
            ko = [e["id"] for e in etats if e["fileStatus"] == "FAILED"]
            if ko:
                raise SystemExit(f"fichiers en échec : {ko}")
            print(f"{len(etats)} fichiers prêts")
            return
        time.sleep(4)
    raise SystemExit("délai dépassé pendant le traitement des fichiers")


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    sec = "--dry-run" in sys.argv
    choix = [a for a in sys.argv[1:] if not a.startswith("--")] or list(PLAN)
    sa.assert_shop()
    brut = sa.read_theme_file(THEME, "templates/index.json")
    carte = json.loads(CARTE.read_text(encoding="utf-8"))
    nouveau, poses = brut, {}
    for id_ in choix:
        png = DOSSIER / f"{id_}.png"
        if not png.exists():
            print(f"{id_} : pas encore d'image, sauté")
            continue
        prefixes, alt = PLAN[id_]
        nom = f"accueil-{id_}.jpg"
        for pre in prefixes:
            anciens = set(re.findall(r"shopify://shop_images/(" + re.escape(pre) + r"[^\"]+)", nouveau))
            if len(anciens) != 1:
                raise SystemExit(f"{id_} : {pre} trouvé {len(anciens)} fois dans index.json")
            ancien = anciens.pop()
            nouveau = nouveau.replace(f"shopify://shop_images/{ancien}", f"shopify://shop_images/{nom}")
            poses.setdefault(id_, []).append(ancien)
        print(f"{id_} -> {nom} remplace {poses[id_]}")
    if sec or not poses:
        print("dry-run : rien envoyé" if sec else "rien à poser")
        return
    ids = {}
    for id_ in poses:
        ids[id_] = envoyer(f"accueil-{id_}.jpg", jpeg(DOSSIER / f"{id_}.png"), PLAN[id_][1])
    attendre(list(ids.values()))
    sa.upsert_theme_files(THEME, {"templates/index.json": nouveau})
    verif = sa.read_theme_file(THEME, "templates/index.json")
    for id_ in poses:
        assert f"shop_images/accueil-{id_}.jpg" in verif, id_
    for v in carte.values():
        for id_, anciens in poses.items():
            if v["nom"] in anciens:
                v.update({"nom": f"accueil-{id_}.jpg", "id": ids[id_], "pret": True,
                          "remplace": "photo concurrente refaite avec notre tabouret, 2026-11-17"})
    CARTE.write_text(json.dumps(carte, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"index.json en ligne mis à jour : {len(poses)} photos posées")


if __name__ == "__main__":
    main()
