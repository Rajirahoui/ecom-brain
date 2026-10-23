"""Une page par imprimé du doudou plat et par coloris de l'oie (Raji, 23/10), en deux temps.

--creer    : pages neuves en DRAFT, fiche d'origine intacte ; la correspondance valeur -> produit est gardée
             dans _donnees/pages-variantes-membres.json pour la bascule.
--actualiser : réécrit titre, texte et SEO des pages déjà en ligne (après une correction de copy).
--basculer : au moment de publier le thème dupliqué : origine renommée, variantes parties retirées, fratrie,
             pages neuves ACTIVE et publiées.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from boutique import charger_env, verifier_boutique  # noqa: E402
import fiches_bebe as fb  # noqa: E402
import fiches_couleurs as fc  # noqa: E402

FAMILLES = ("doudou-plat-lapin", "doudou-oie-prenom")


def fusionner(ancien, nouveau):
    """Une relance de --creer après bascule ne voit plus que la vedette : on garde les membres déjà connus."""
    return {f: {**ancien.get(f, {}), **nouveau.get(f, {})} for f in {*ancien, *nouveau}}


MEMBRES = Path(__file__).resolve().parents[2] / "_donnees" / "pages-variantes-membres.json"


if __name__ == "__main__":
    env = charger_env("~/.shopify-calinuage.env")
    verifier_boutique(env, fc.BOUTIQUE)
    if sys.argv[1:] == ["--creer"]:
        ancien = json.loads(MEMBRES.read_text()) if MEMBRES.exists() else {}
        neuf = {f: fc.creer_famille(env, f, familles=fb.FAMILLES_BEBE, valeurs=fb.VALEURS_BEBE) for f in FAMILLES}
        MEMBRES.write_text(json.dumps(fusionner(ancien, neuf), ensure_ascii=False, indent=1))
    elif sys.argv[1:] == ["--actualiser"]:
        membres = json.loads(MEMBRES.read_text())
        for f in FAMILLES:
            fc.actualiser_famille(env, f, membres[f], familles=fb.FAMILLES_BEBE)
    elif sys.argv[1:] == ["--basculer"]:
        membres = json.loads(MEMBRES.read_text())
        for f in FAMILLES:
            fc.basculer_famille(env, f, membres[f], familles=fb.FAMILLES_BEBE)
    else:
        raise SystemExit(__doc__)
