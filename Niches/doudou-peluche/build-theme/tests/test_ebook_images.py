"""Série d'images du guide : neuf scènes, zéro personne, références en place."""
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "ebook"))

import contenu  # noqa: E402
import images  # noqa: E402


def test_neuf_scenes():
    assert len(images.SCENES) == 9


def test_chaque_page_illustree_a_sa_scene():
    attendues = {p["image"] for p in contenu.PAGES if p.get("image")}
    assert {s["cle"] for s in images.SCENES} == attendues


def test_chaque_consigne_interdit_les_personnes():
    for s in images.SCENES:
        c = images.consigne(s)
        assert "No people in frame" in c, s["cle"]
        assert "no hand" in c and "no woman" in c and "no child" in c, s["cle"]


def test_chaque_consigne_interdit_le_texte_dans_l_image():
    for s in images.SCENES:
        assert "No text at all in the image" in images.consigne(s), s["cle"]


def test_chaque_consigne_verrouille_le_produit():
    for s in images.SCENES:
        assert "curly" in images.consigne(s), s["cle"]


def test_chaque_consigne_interdit_le_decor_de_nourrisson():
    """Cible 3 a 12 ans : un lit a barreaux ou un mobile contredit tout le guide."""
    for s in images.SCENES:
        c = images.consigne(s).lower()
        assert "no crib" in c and "no cot" in c, s["cle"]
        assert "no baby mobile" in c and "no nursery" in c, s["cle"]


def test_la_reference_de_rendu_suit_la_serie():
    """Une fois la couverture validee, c'est elle la reference, pas la chambre de bebe."""
    if (images.SORTIE / "couverture.png").exists():
        assert images.reference_rendu() == images.SORTIE / "couverture.png"
    else:
        assert images.reference_rendu() == images.AMBIANCE


def test_les_references_existent():
    for r in images.REFERENCES:
        assert r.exists(), r


def test_un_rendu_doublon_est_detecte():
    with tempfile.TemporaryDirectory() as d:
        a, b = Path(d) / "a.png", Path(d) / "b.png"
        a.write_bytes(b"XX"); b.write_bytes(b"XX")
        assert images.doublon(b) == "a.png"


def test_le_quota_arrete_la_serie():
    """La limite ChatGPT arrive comme un message texte : aucun rendu neuf au bout de l'attente."""
    with tempfile.TemporaryDirectory() as d:
        secours = (images.SORTIE, images.ATTENTE_MAX, images._chat, images.compte,
                   images.envoyer_avec_references)
        images.SORTIE = Path(d)
        images.ATTENTE_MAX = 0
        images._chat = lambda: _FauxChat()
        images.compte = lambda: 0
        images.envoyer_avec_references = lambda c, n: None
        try:
            erreur = None
            try:
                images.generer(["couverture"])
            except SystemExit as e:
                erreur = str(e)
            assert erreur and "quota" in erreur, erreur
            assert not list(Path(d).glob("*.png")), "rien ne doit etre ecrit"
        finally:
            (images.SORTIE, images.ATTENTE_MAX, images._chat, images.compte,
             images.envoyer_avec_references) = secours


class _FauxChat:
    def fil_neuf(self): pass
    def compte_rendus(self): return 0
    def joindre(self, fichiers): pass
    def ecrire(self, texte): pass


if __name__ == "__main__":
    tests = [v for k, v in sorted(globals().items()) if k.startswith("test_") and callable(v)]
    echecs = 0
    for t in tests:
        try:
            t(); print("OK  ", t.__name__)
        except Exception as e:  # noqa: BLE001
            echecs += 1; print("FAIL", t.__name__, type(e).__name__, str(e)[:300])
    print(f"{len(tests) - echecs}/{len(tests)} verts"); sys.exit(1 if echecs else 0)
