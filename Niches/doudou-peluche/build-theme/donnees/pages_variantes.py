"""Une page par imprimé du doudou plat et par coloris de l'oie (Raji, 23/10), en deux temps.

--creer    : pages neuves en DRAFT, fiche d'origine intacte ; la correspondance valeur -> produit est gardée
             dans _donnees/pages-variantes-membres.json pour la bascule.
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
MEMBRES = Path(__file__).resolve().parents[2] / "_donnees" / "pages-variantes-membres.json"


if __name__ == "__main__":
    env = charger_env("~/.shopify-calinuage.env")
    verifier_boutique(env, fc.BOUTIQUE)
    if sys.argv[1:] == ["--creer"]:
        MEMBRES.write_text(json.dumps({f: fc.creer_famille(env, f, familles=fb.FAMILLES_BEBE, valeurs=fb.VALEURS_BEBE)
                                       for f in FAMILLES}, ensure_ascii=False, indent=1))
    elif sys.argv[1:] == ["--basculer"]:
        membres = json.loads(MEMBRES.read_text())
        for f in FAMILLES:
            fc.basculer_famille(env, f, membres[f], familles=fb.FAMILLES_BEBE)
    else:
        raise SystemExit(__doc__)
