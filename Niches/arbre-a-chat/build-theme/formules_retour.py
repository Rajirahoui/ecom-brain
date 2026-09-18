#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Remet le bloc formules et le bump sur un theme, sans rien defaire du 14 et du 15.

Contexte : `gmc_minimal.py` avait retire le HTML du bloc formules et du bump des
deux sections de fiche pour la revue Merchant Center (registre § 10.1). Merchant
Center a approuve les 27 offres le 17/09 ; decision de Raji le meme jour : les
deux mecaniques reviennent, les phrases fausses restent dehors.

Pourquoi une substitution ciblee et pas un retour a l'ancien theme : l'ancien
`199887847807` (« after gmc ») est une photo du 14/09 a 20 h 49. Onze fichiers
le separent du theme en ligne, et ces onze portent AUSSI la passe de coherence
du 15/09 et la passe perf de la fiche Massif. Le republier effacerait tout cela
en silence.

Ce que ce script insere, mot pour mot depuis `backup-gmc-2026-09-14/` :
  - `<div data-ch-bloc="formules">` + l'appel au snippet, aux 4 emplacements
    (fiche generique desktop et mobile, Massif desktop et mobile) ;
  - le bump « Ajouter l'herbe a chat sechee », aux 4 memes emplacements.
Le CSS `.ch-bump` et le JS du bloc n'avaient jamais ete retires : ils sont
encore dans le theme en ligne, seul le HTML manquait.

Et un seul mot change par rapport a l'ancien theme : le libelle du guide gagne
« , en ligne » (choix de Raji du 17/09). Le guide n'est pas dans le carton, la
section guide du site dit « a lire en ligne » depuis le 14/09, et un badge
OFFERT seul laisserait attendre un livret dans le colis. Les badges OFFERT des
huit lignes sont gardes, eux : decision de Raji, tracee au registre.

Usage :
    python3 formules_retour.py --dupliquer          copie le theme en ligne
    python3 formules_retour.py --theme <id>          essai a blanc
    python3 formules_retour.py --theme <id> --ecrire applique
"""
import argparse
import json
import re
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402

RACINE = Path(__file__).parent
BACKUP = RACINE / "backup-gmc-2026-09-14"
SAUVEGARDE = RACINE / "backup-formules-2026-09-17"
LIVE = "200017871231"

PRODUIT = "sections/ch-fiche-produit.liquid"
FICHE = "sections/ch-fiche.liquid"
FORMULES = "snippets/ch-formules.liquid"

LIRE = """query($id:ID!,$n:[String!]){ theme(id:$id){ name role
  files(first:20, filenames:$n){ nodes{ filename
    body{ ... on OnlineStoreThemeFileBodyText { content } } } } } }"""
UPSERT = """mutation($id:ID!,$f:[OnlineStoreThemeFilesUpsertFileInput!]!){
  themeFilesUpsert(themeId:$id, files:$f){
    upsertedThemeFiles{ filename }
    userErrors{ filename message } } }"""
DUPLIQUER = """mutation($id:ID!,$name:String){ themeDuplicate(id:$id, name:$name){
  newTheme{ id name role processing } userErrors{ field message } } }"""
ETAT = "query($id:ID!){ theme(id:$id){ id name processing } }"

GUIDE_AVANT = "Guide « Les 7 premiers jours »</span>"
GUIDE_APRES = "Guide « Les 7 premiers jours », en ligne</span>"

ECHECS = []


def gid(tid):
    return f"gid://shopify/OnlineStoreTheme/{tid}"


def lire_fichiers(tid, noms):
    r = gql(LIRE, {"id": gid(tid), "n": noms})
    t = r["data"]["theme"]
    return t["name"], {n["filename"]: n["body"]["content"] for n in t["files"]["nodes"]}


def nb_fichiers(tid):
    """Compte TOUS les fichiers du theme. `theme.files` plafonne a 250 par page :
    sans passer le curseur a la page suivante, la meme page revient sans fin."""
    total, after = 0, None
    while True:
        r = gql(COMPTER, {"id": gid(tid), "after": after})
        f = r["data"]["theme"]["files"]
        total += len(f["nodes"])
        if not f["pageInfo"]["hasNextPage"]:
            return total
        after = f["pageInfo"]["endCursor"]


def dupliquer():
    """themeDuplicate est ASYNCHRONE : pousser des fichiers pendant la copie les
    fait ecraser en silence par la copie qui se termine. On attend donc
    `processing: false`, comme apercu_theme.py."""
    nom = f"Formules {time.strftime('%Y-%m-%d')}"
    r = gql(DUPLIQUER, {"id": gid(LIVE), "name": nom})
    d = r.get("data", {}).get("themeDuplicate") or {}
    if not d or d.get("userErrors"):
        raise SystemExit(f"ARRET : {d.get('userErrors') if d else r}")
    neuf = d["newTheme"]["id"]
    for _ in range(90):
        if not gql(ETAT, {"id": neuf})["data"]["theme"]["processing"]:
            print(f"Copie prete : {neuf.split('/')[-1]} « {nom} »")
            return neuf.split("/")[-1]
        time.sleep(5)
    raise SystemExit("ARRET : la copie n'a pas fini en 7 minutes")


def fragments():
    """Extrait les fragments a reinserer des sauvegardes du 14/09."""
    bp = (BACKUP / "sections__ch-fiche-produit.liquid").read_text()
    bf = (BACKUP / "sections__ch-fiche.liquid").read_text()
    form = re.findall(r"( *<div data-ch-bloc=\"formules\">\n.*?\n *</div>\n)", bp, re.S)
    # Le bump contient un `{%- if herbe.featured_image -%}` imbrique : un motif
    # non gourmand qui s'arrete au premier `{%- endif -%}` coupe le label en deux
    # et laisse le `if` exterieur ouvert (Liquid syntax error au push). On ferme
    # donc sur `</label>` suivi de son endif.
    bump = re.findall(r"( *\{%- if herbe_v and herbe_v\.available.*?</label>\n *\{%- endif -%\}\n)", bp, re.S)
    chunk = re.findall(r"( *<div data-ch-bloc=\"formules\">\n.*?<!-- Bump -->\n.*?\{% endif %\}\n\n)", bf, re.S)
    for nom, lot, attendu in (("formules produit", form, 2), ("bump produit", bump, 2), ("bloc Massif", chunk, 2)):
        if len(lot) != attendu:
            ECHECS.append(f"{nom} : {len(lot)} fragment(s) dans la sauvegarde, {attendu} attendu(s)")
    return form, bump, chunk


def inserer(txt, ancre, fragment, avant, quoi):
    """L'ancre commence par un retour a la ligne : sans lui, la ligne indentee de
    4 espaces (branche mobile) est un suffixe de celle indentee de 6 (branche
    desktop) et compte deux fois."""
    if not ancre.startswith("\n"):
        raise ValueError("ancre sans retour a la ligne initial")
    if txt.count(ancre) != 1:
        ECHECS.append(f"{quoi} : ancre trouvee {txt.count(ancre)} fois, 1 attendue")
        return txt
    remplacement = "\n" + fragment + ancre[1:] if avant else ancre + fragment
    return txt.replace(ancre, remplacement, 1)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dupliquer", action="store_true")
    ap.add_argument("--theme")
    ap.add_argument("--ecrire", action="store_true")
    a = ap.parse_args()

    if a.dupliquer:
        dupliquer()
        return
    if not a.theme:
        raise SystemExit("ARRET : --theme <id> ou --dupliquer")
    if a.theme == LIVE and a.ecrire:
        raise SystemExit("ARRET : ce script n'ecrit pas sur le theme en ligne. Passer par une copie.")

    form, bump, chunk = fragments()
    nom, f = lire_fichiers(a.theme, [PRODUIT, FICHE, FORMULES])
    print(f"Theme cible : {a.theme} « {nom} »\n")
    neuf = {}

    # --- fiche generique : formules puis bump, desktop (indent 6) puis mobile (indent 4)
    t = f[PRODUIT]
    if 'data-ch-bloc="formules"' in t:
        print(f"  {PRODUIT} : le bloc y est deja, rien a faire")
    else:
        A_FORM_D = '\n      <form method="post" action="/cart/add" class="ch-add-form" style="margin:0; display: flex; flex-direction: column; gap: 12px;">\n'
        A_FORM_M = '\n    <form method="post" action="/cart/add" class="ch-add-form" style="margin:0; display: flex; flex-direction: column; gap: 12px;">\n'
        A_INP_D = '\n        <input type="hidden" name="id" class="ch-var-input" value="{{ variant.id }}">\n'
        A_INP_M = '\n      <input type="hidden" name="id" class="ch-var-input" value="{{ variant.id }}">\n'
        t = inserer(t, A_FORM_D, form[0], True, "formules desktop")
        t = inserer(t, A_INP_D, bump[0], False, "bump desktop")
        t = inserer(t, A_FORM_M, form[1], True, "formules mobile")
        t = inserer(t, A_INP_M, bump[1], False, "bump mobile")
        neuf[PRODUIT] = t
        print(f"  {PRODUIT} : 2 blocs formules + 2 bumps, {len(t) - len(f[PRODUIT])} caracteres")

    # --- Massif : le bloc formules et le bump forment un seul morceau
    t = f[FICHE]
    if 'data-ch-bloc="formules"' in t:
        print(f"  {FICHE} : le bloc y est deja, rien a faire")
    else:
        A_MOB = "      <!-- Achat -->\n"
        A_DESK = ('      <div style="display: flex; flex-direction: column; gap: 12px;">\n'
                  '        <form method="post" action="/cart/add" class="ch-add-form" style="margin:0;">'
                  '<input type="hidden" name="id" value="{{ product.selected_or_first_available_variant.id }}"')
        if t.count(A_MOB) != 1:
            ECHECS.append(f"Massif mobile : ancre trouvee {t.count(A_MOB)} fois")
        else:
            t = t.replace(A_MOB, chunk[1] + A_MOB, 1)
        if t.count(A_DESK) < 1:
            ECHECS.append("Massif desktop : ancre introuvable")
        else:
            t = t.replace(A_DESK, chunk[0] + A_DESK, 1)
        neuf[FICHE] = t
        print(f"  {FICHE} : 2 blocs formules + 2 bumps, {len(t) - len(f[FICHE])} caracteres")

    # --- le libelle du guide
    t = f[FORMULES]
    if GUIDE_APRES in t:
        print(f"  {FORMULES} : libelle du guide deja a jour")
    elif t.count(GUIDE_AVANT) == 1:
        neuf[FORMULES] = t.replace(GUIDE_AVANT, GUIDE_APRES, 1)
        print(f"  {FORMULES} : libelle du guide -> « , en ligne »")
    else:
        ECHECS.append(f"libelle du guide : {t.count(GUIDE_AVANT)} occurrence(s), 1 attendue")

    if ECHECS:
        print("\nECHECS :")
        for e in ECHECS:
            print("  " + e)
        raise SystemExit(1)
    if not neuf:
        print("\nRien a ecrire.")
        return
    print(f"\n{len(neuf)} fichier(s) a pousser sur le theme {a.theme}")
    if not a.ecrire:
        print("Essai a blanc. Relancer avec --ecrire pour appliquer.")
        return

    SAUVEGARDE.mkdir(exist_ok=True)
    for nomf, contenu in f.items():
        (SAUVEGARDE / nomf.replace("/", "__")).write_text(contenu)
    r = gql(UPSERT, {"id": gid(a.theme),
                     "f": [{"filename": k, "body": {"type": "TEXT", "value": v}} for k, v in neuf.items()]})
    err = r["data"]["themeFilesUpsert"]["userErrors"]
    if err:
        raise SystemExit(f"ARRET : {err}")
    print("Pousse :", [x["filename"] for x in r["data"]["themeFilesUpsert"]["upsertedThemeFiles"]])

    # relecture sur le theme
    _, f2 = lire_fichiers(a.theme, [PRODUIT, FICHE, FORMULES])
    ok = True
    for nomf in (PRODUIT, FICHE):
        n = f2[nomf].count('data-ch-bloc="formules"')
        b = f2[nomf].count('class="ch-bump"')
        print(f"  relecture {nomf} : {n} bloc(s) formules, {b} case(s) bump")
        ok &= (n == 2 and b == 2)
    g = GUIDE_APRES in f2[FORMULES]
    print(f"  relecture {FORMULES} : libelle du guide {'a jour' if g else 'PAS a jour'}")
    ok &= g
    if not ok:
        raise SystemExit(1)
    print("\nRelecture conforme.")


main()
