#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Porte l'enrichissement des guides du 2026-09-11 dans un autre theme, sans ecraser son travail.

NON APPLIQUE, 2026-09-11 : le duplicata 199884308863 est declare perime. Le garde-fou de la session perf
a refuse --appliquer, et la passe perf est refaite sur une copie fraiche du theme en ligne. Ne pas lancer
ce script sur 199884308863. Il reste un modele de fusion a trois voies pour un cas futur.

Contexte : la passe perf « polices » prepare un duplicata (199884308863) copie AVANT la mise en
ligne de l'enrichissement. Publie tel quel, il effacerait les blocs d'article, et le guide
programme servirait le marqueur [[PRODUIT]] en texte brut. Pousser nos fichiers dessus effacerait
a l'inverse ses polices auto-hebergees : chatelier.css et theme.liquid ont bouge des deux cotes.

Donc une fusion a trois voies, fichier par fichier, avec base = 20f5c0b~1 (avant
l'enrichissement), mien = 20f5c0b (l'enrichissement), cible = le theme vise :
- snippets neufs : ajoutes s'ils sont absents, laisses s'ils sont identiques, ARRET sinon ;
- ch-article, ch-schema : remplaces si la cible est encore la base, ARRET si elle a bouge ;
- chatelier.css : notre changement est un pur ajout en fin de fichier, il est ajoute a la fin de
  la version cible si sa fin est encore celle de la base ;
- theme.liquid : la seule ligne meta author est remplacee dans la version cible.
Une seule condition non remplie arrete tout, et rien n'est pousse. Les versions cibles sont
sauvegardees avant ecriture, puis relues apres.

Usage :
    python3 fusionner_enrichissement.py --theme 199884308863              # simulation
    python3 fusionner_enrichissement.py --theme 199884308863 --appliquer
"""
import json
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402

RACINE = Path(__file__).parent
BASE, MIEN = "20f5c0b~1", "20f5c0b"
NEUFS = ["snippets/ch-encart-produit.liquid", "snippets/ch-resume-ia.liquid", "snippets/ch-auteur.liquid"]
REMPLACES = ["snippets/ch-schema.liquid", "sections/ch-article.liquid"]
CSS, LAYOUT = "assets/chatelier.css", "layout/theme.liquid"
LIGNE_AUTEUR = '    <meta name="author" content="Chateliers">'
BLOC_AUTEUR = ('    {%- if article and article.author != blank -%}\n'
               '      <meta name="author" content="{{ article.author | escape }}">\n'
               '    {%- else -%}\n'
               '      <meta name="author" content="Chateliers">\n'
               '    {%- endif -%}')
MUT = """mutation($id: ID!, $files: [OnlineStoreThemeFilesUpsertFileInput!]!) {
  themeFilesUpsert(themeId: $id, files: $files) {
    upsertedThemeFiles { filename }
    userErrors { filename message }
  }
}"""


def git(rev, f):
    r = subprocess.run(["git", "show", f"{rev}:Niches/arbre-a-chat/build-theme/{f}"],
                       capture_output=True, text=True, cwd=RACINE)
    if r.returncode != 0:
        raise SystemExit(f"git show {rev}:{f} impossible : {r.stderr.strip()}")
    return r.stdout


def lire_cible(tid, fichiers):
    q = ('query($id: ID!) { theme(id: $id) { name role files(filenames: %s) '
         '{ nodes { filename body { ... on OnlineStoreThemeFileBodyText { content } } } } } }' % json.dumps(fichiers))
    th = gql(q, {"id": tid})["data"]["theme"]
    if not th:
        raise SystemExit(f"theme introuvable : {tid}")
    return th, {n["filename"]: n["body"]["content"] for n in th["files"]["nodes"]}


def main():
    if "--theme" not in sys.argv:
        print(__doc__)
        return 2
    v = sys.argv[sys.argv.index("--theme") + 1]
    tid = v if v.startswith("gid://") else f"gid://shopify/OnlineStoreTheme/{v}"
    appliquer = "--appliquer" in sys.argv
    th, cible = lire_cible(tid, NEUFS + REMPLACES + [CSS, LAYOUT])
    print(f"cible : {th['name']} ({th['role']})")
    if th["role"] == "MAIN":
        raise SystemExit("refus : la cible est le theme en ligne, qui porte deja l'enrichissement")

    plan, arrets = {}, []
    for f in NEUFS:
        mien = git(MIEN, f)
        if f not in cible:
            plan[f] = mien
            print(f"  AJOUT      {f}")
        elif cible[f] == mien:
            print(f"  deja la    {f}")
        else:
            arrets.append(f"{f} existe dans la cible avec un autre contenu")

    for f in REMPLACES:
        base, mien, c = git(BASE, f), git(MIEN, f), cible.get(f)
        if c == mien:
            print(f"  deja la    {f}")
        elif c == base:
            plan[f] = mien
            print(f"  REMPLACE   {f} (la cible n'y avait pas touche)")
        else:
            arrets.append(f"{f} a bouge dans la cible : fusion a la main")

    base, mien, c = git(BASE, CSS), git(MIEN, CSS), cible.get(CSS, "")
    if not mien.startswith(base):
        arrets.append("chatelier.css : notre changement n'est plus un pur ajout en fin de fichier")
    else:
        delta = mien[len(base):]
        if c.endswith(delta):
            print(f"  deja la    {CSS}")
        elif c.endswith(base[-400:]):
            plan[CSS] = c + delta
            print(f"  AJOUT FIN  {CSS} (+{len(delta)} octets, leur version conservee en tete)")
        else:
            arrets.append("chatelier.css : la fin de la cible n'est plus celle de la base")

    base, mien, c = git(BASE, LAYOUT), git(MIEN, LAYOUT), cible.get(LAYOUT, "")
    if mien != base.replace(LIGNE_AUTEUR, BLOC_AUTEUR):
        arrets.append("theme.liquid : notre changement n'est plus la seule ligne meta author")
    elif "article.author != blank" in c:
        print(f"  deja la    {LAYOUT}")
    elif c.count(LIGNE_AUTEUR) == 1:
        plan[LAYOUT] = c.replace(LIGNE_AUTEUR, BLOC_AUTEUR)
        print(f"  LIGNE      {LAYOUT} (meta author, le reste de leur version conserve)")
    else:
        arrets.append("theme.liquid : ligne meta author introuvable ou multiple dans la cible")

    if arrets:
        print("\nARRET, rien n'est pousse :")
        for a in arrets:
            print("  -", a)
        return 1
    if not plan:
        print("\nrien a faire : la cible porte deja l'enrichissement")
        return 0
    if not appliquer:
        print(f"\nsimulation : {len(plan)} fichier(s) seraient ecrits. Relancer avec --appliquer.")
        return 0

    sauv = RACINE / f"backup-fusion-{tid.split('/')[-1]}"
    for f in plan:
        if f in cible:
            p = sauv / f
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(cible[f], encoding="utf-8")
    print(f"sauvegarde des versions cibles : {sauv}")

    # snippets, schema et css d'abord : la section et le layout les rendent.
    ordre = ([f for f in plan if not f.startswith(("sections/", "layout/"))]
             + [f for f in plan if f.startswith(("sections/", "layout/"))])
    for i in range(0, len(ordre), 10):
        lot = [{"filename": f, "body": {"type": "TEXT", "value": plan[f]}} for f in ordre[i:i + 10]]
        d = gql(MUT, {"id": tid, "files": lot})["data"]["themeFilesUpsert"]
        if d["userErrors"]:
            print("ERREURS :", d["userErrors"])
            return 1

    _, apres = lire_cible(tid, list(plan))
    faux = [f for f in plan if apres.get(f) != plan[f]]
    if faux:
        print("RELECTURE FAUSSE :", faux)
        return 1
    print(f"fusion appliquee et relue : {len(plan)} fichier(s)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
