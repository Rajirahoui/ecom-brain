"""Contenu des 12 pages du guide « Les 7 premiers jours » et son gate de copy."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "ebook"))

import contenu  # noqa: E402
import gate_ebook  # noqa: E402


def test_douze_pages():
    assert len(contenu.PAGES) == 12


def test_aucun_refus_sur_le_contenu_reel():
    assert gate_ebook.controler(contenu.PAGES, hors_ligne=True) == []


def test_refuse_le_tiret_cadratin():
    piege = [{**contenu.PAGES[0], "chapeau": "un guide — tout doux"}]
    assert any("tiret cadratin" in r for r in gate_ebook.controler(piege, hors_ligne=True))


def test_refuse_le_pivot_en_capitales():
    piege = [{**contenu.PAGES[0], "chapeau": "DÈS LA NAISSANCE"}]
    assert any("pivot" in r for r in gate_ebook.controler(piege, hors_ligne=True))


def test_refuse_le_pivot_avec_apostrophe_typographique():
    piege = [{**contenu.PAGES[0], "chapeau": "il n’a pas de certificat"}]
    assert any("pivot" in r for r in gate_ebook.controler(piege, hors_ligne=True))


def test_refuse_un_mot_banni():
    piege = [{**contenu.PAGES[0], "chapeau": "une peluche incroyable"}]
    assert any("mot banni" in r for r in gate_ebook.controler(piege, hors_ligne=True))


def test_refuse_une_promesse_de_sommeil():
    piege = [{**contenu.PAGES[0], "chapeau": "elle fera dormir votre enfant"}]
    assert any("sommeil" in r for r in gate_ebook.controler(piege, hors_ligne=True))


def test_refuse_un_prix():
    piege = [{**contenu.PAGES[0], "chapeau": "5 € de moins sur le second"}]
    assert any("prix" in r for r in gate_ebook.controler(piege, hors_ligne=True))


def test_refuse_un_nombre_de_pages_faux():
    assert any("12 pages" in r for r in gate_ebook.controler(contenu.PAGES[:11], hors_ligne=True))


def test_refuse_un_espace_insecable_dans_un_interdit():
    """« des la naissance » avec une insecable passait : la copy en pose deja (« 9 h a 18 h »)."""
    for espace in ("\u00a0", "\u202f"):
        piege = [{**contenu.PAGES[0], "chapeau": f"des{espace}la naissance"}]
        assert any("pivot" in r for r in gate_ebook.controler(piege, hors_ligne=True)), repr(espace)


def test_refuse_une_ligature_typographique():
    piege = [{**contenu.PAGES[0], "chapeau": "un certi\ufb01cat fourni"}]
    assert any("pivot" in r for r in gate_ebook.controler(piege, hors_ligne=True))


def test_controle_les_libelles_de_sources():
    """Un libelle de source est du texte client imprime page 12."""
    piege = [{**contenu.PAGES[11], "sources": [("Le meilleur doudou", "https://exemple.invalid/")]}]
    assert any("mot banni" in r for r in gate_ebook.controler(piege, hors_ligne=True))


def test_refuse_un_lien_de_contact_mort():
    piege = [{**contenu.PAGES[11], "lien_contact": "https://exemple.invalid/contact"}]
    assert any("lien" in r for r in gate_ebook.controler(piege))


def test_refuse_un_prix_sans_symbole():
    for forme in ("19,90 EUR", "5 eur de moins"):
        piege = [{**contenu.PAGES[0], "chapeau": forme}]
        assert any("prix" in r for r in gate_ebook.controler(piege, hors_ligne=True)), forme


def test_refuse_un_lien_produit():
    piege = [{**contenu.PAGES[0], "chapeau": "https://calinuage.com/products/ours-boucle"}]
    assert any("lien produit" in r for r in gate_ebook.controler(piege, hors_ligne=True))


def test_refuse_un_lien_mort_page_12():
    piege = [{**contenu.PAGES[11], "sources": [("Titre", "https://exemple.invalid/404")]}]
    assert any("lien" in r for r in gate_ebook.controler(piege))


if __name__ == "__main__":
    tests = [v for k, v in sorted(globals().items()) if k.startswith("test_") and callable(v)]
    echecs = 0
    for t in tests:
        try:
            t(); print("OK  ", t.__name__)
        except Exception as e:  # noqa: BLE001
            echecs += 1; print("FAIL", t.__name__, type(e).__name__, str(e)[:300])
    print(f"{len(tests) - echecs}/{len(tests)} verts"); sys.exit(1 if echecs else 0)
