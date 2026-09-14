#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Le tiroir panier (JS de sections/ch-header.liquid) ajoute sous les articles une
ligne « Guide « Les 7 premiers jours » 0,00 € · INCLUS AVEC CHAQUE ARBRE ». Le guide
est une page a lire en ligne, rien n'est glisse dans le colis (le vendeur ne le
touche jamais) : promesse de cadeau, la meme que le bandeau retire le 14/09 au soir,
mais ecrite « inclus » et non « offert », donc hors des motifs des audits.
Retire le bloc `h += '<div ... #F5EFE6 ...'` jusqu'a `itemsEl.innerHTML = h;` sur le
theme GMC minimal EN LIGNE, avec comptes affirmes, sauvegarde et relecture.
Usage :
    python3 gmc_tiroir_guide.py            # dry-run
    python3 gmc_tiroir_guide.py --ecrire   # pousse, sauvegarde, relit
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402
from gmc_minimal import lire, SAUVEGARDE, POUSSER  # noqa: E402
from gmc_massif_carton import theme_en_ligne  # noqa: E402

FICHIER = "sections/ch-header.liquid"
DEBUT = ("h += '<div style=\"padding: 14px 24px; border-bottom: 1px solid #E2D7C3; display: flex; gap: 14px; "
         "align-items: center; background: #F5EFE6;\">' +")
FIN = "itemsEl.innerHTML = h;"
PROMESSE = "INCLUS AVEC CHAQUE ARBRE"


def transformer(t):
    if t.count(DEBUT) != 1:
        raise ValueError(f"debut du bloc : {t.count(DEBUT)} occurrence(s), 1 attendue")
    if t.count(FIN) != 1:
        raise ValueError(f"fin du bloc : {t.count(FIN)} occurrence(s), 1 attendue")
    i, j = t.index(DEBUT), t.index(FIN)
    if not 0 < j - i < 2500:
        raise ValueError(f"bloc de {j - i} caracteres, forme inattendue")
    bloc = t[i:j]
    if PROMESSE not in bloc or "ch-off-guide" not in bloc:
        raise ValueError("le bloc coupe ne porte pas la promesse ni le livret : mauvaises bornes")
    apres = t[:i] + t[j:]
    if PROMESSE in apres or "ch-off-guide" in apres:
        raise ValueError("la promesse ou le livret subsiste ailleurs dans le fichier")
    perdues = t.count("\n") - apres.count("\n")
    if not 8 <= perdues <= 20:
        raise ValueError(f"{perdues} lignes perdues, entre 8 et 20 attendues")
    return apres


def main(argv):
    ecrire = "--ecrire" in argv
    tgid = theme_en_ligne()
    original = lire(tgid, [FICHIER])[FICHIER]
    nouveau = transformer(original)
    print(f"  {FICHIER:28} {len(original):>7} -> {len(nouveau):>7} octets, "
          f"{original.count(chr(10)) - nouveau.count(chr(10))} lignes perdues")
    if not ecrire:
        print("\ndry-run : rien pousse. Relancer avec --ecrire.")
        return 0
    (SAUVEGARDE / ("tiroir__" + FICHIER.replace("/", "__"))).write_text(original, encoding="utf-8")
    d = gql(POUSSER, {"id": tgid, "files": [{"filename": FICHIER, "body": {"type": "TEXT", "value": nouveau}}]})["data"]["themeFilesUpsert"]
    if d["userErrors"]:
        print("ERREURS :", d["userErrors"])
        return 1
    if lire(tgid, [FICHIER])[FICHIER] != nouveau:
        print("ARRET : relecture distante differente du contenu pousse")
        return 1
    print("relecture distante identique, sauvegarde tiroir__sections__ch-header.liquid")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
