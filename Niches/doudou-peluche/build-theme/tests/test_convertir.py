import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from convertir import phrases_maquette, donnees_maquette, textes_donnees, EXCLUES

RACINE = Path(__file__).resolve().parents[1]
MAIN = (RACINE / "maquette/Main.dc.html").read_text()
FICHE = (RACINE / "maquette/Fiche.dc.html").read_text()


def lire(nom):
    return (RACINE / "sections" / nom).read_text()


def test_phrases_cles_accueil():
    liquid = lire("cl-accueil.liquid")
    for phrase in ["Le tout premier ami de votre enfant.", "Chaque doudou porte sa preuve",
                   "Le coffret naissance, prêt à offrir", "Un doudou pour chaque étape"]:
        assert phrase in liquid, phrase


def test_copy_maquette_conservee_mot_pour_mot():
    tout = "".join(lire(n) for n in ["cl-accueil.liquid", "cl-header.liquid", "cl-footer.liquid"])
    manquantes = [p for p in phrases_maquette(MAIN) if p not in tout and "[" not in p and p not in EXCLUES]
    assert manquantes == [], manquantes


def test_copy_des_listes_conservee():
    liquid = lire("cl-accueil.liquid")
    textes = textes_donnees(donnees_maquette(MAIN), exclure_listes=("products",))
    manquantes = [x for x in textes if x not in liquid and "[" not in x]
    assert manquantes == [], manquantes


def test_copy_fiche_conservee():
    liquid = "".join(lire(n) for n in ["cl-fiche.liquid", "cl-header.liquid", "cl-footer.liquid"])
    manquantes = [p for p in phrases_maquette(FICHE)
                  if p not in liquid and "[" not in p and p not in EXCLUES
                  and p not in ("Nuage, l'ourson tout doux", "Nuage, l'ourson",
                                "Un petit ourson à serrer fort pour s'endormir, avec une frimousse qui rassure dès le premier câlin.",
                                "Accueil", "/ Nuage, l'ourson", "Nuage vient d'arriver chez nous. Les premiers avis apparaîtront ici après les premières livraisons, tels qu'ils nous sont envoyés.")]
    assert manquantes == [], manquantes
    assert "vient d'arriver chez nous. Les premiers avis apparaîtront ici après les premières livraisons, tels qu'ils nous sont envoyés." in liquid
    assert "{{ product.title }}" in liquid


def test_aucun_residu_de_maquette():
    for f in (RACINE / "sections").glob("cl-*.liquid"):
        t = f.read_text()
        assert "{{t." not in t and "{{ t." not in t, f.name
        assert "<sc-for" not in t and "<sc-if" not in t and "<x-dc" not in t, f.name
        assert ".dc.html" not in t, f.name
        assert "—" not in t, f.name
        assert "fonts.googleapis" not in t, f.name


def test_aucun_emplacement_a_crochets():
    for f in (RACINE / "sections").glob("cl-*.liquid"):
        t = f.read_text()
        for marque in ["[PRIX]", "[âge", "[délai", "[Délai", "[référence", "[composition", "[Composition", "[Consignes"]:
            assert marque not in t, (f.name, marque)


def test_marqueur_de_maquette_exclu():
    for f in (RACINE / "sections").glob("cl-*.liquid"):
        assert "Visuel produit à venir" not in f.read_text(), f.name


if __name__ == "__main__":
    tests = [v for k, v in sorted(globals().items()) if k.startswith("test_") and callable(v)]
    echecs = 0
    for t in tests:
        try:
            t()
            print("OK  ", t.__name__)
        except Exception as e:  # noqa: BLE001
            echecs += 1
            print("FAIL", t.__name__, type(e).__name__, str(e)[:300])
    print(f"{len(tests) - echecs}/{len(tests)} verts")
    sys.exit(1 if echecs else 0)
