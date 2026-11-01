"""Production du PDF : 12 pages et 4 Mo bloquants, gate bloquant."""
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "ebook"))

import produire  # noqa: E402


def _pdf_de(dossier, nb):
    """Un PDF minimal de `nb` pages, pour tester le contrôle sans lancer Chrome."""
    import fitz
    chemin = Path(dossier) / f"{nb}.pdf"
    doc = fitz.open()
    for _ in range(nb):
        doc.new_page(width=794, height=1123)
    doc.save(chemin)
    doc.close()
    return chemin


def test_accepte_un_pdf_de_douze_pages():
    with tempfile.TemporaryDirectory() as d:
        assert produire.controler(_pdf_de(d, 12)) == []


def test_refuse_un_nombre_de_pages_faux():
    with tempfile.TemporaryDirectory() as d:
        assert any("12 pages" in r for r in produire.controler(_pdf_de(d, 11)))


def test_refuse_un_pdf_trop_lourd():
    with tempfile.TemporaryDirectory() as d:
        gros = _pdf_de(d, 12)
        gros.write_bytes(gros.read_bytes() + b"\n%" + b"0" * (produire.POIDS_MAX + 1))
        assert any("Mo" in r for r in produire.controler(gros))


def test_refuse_un_pdf_absent():
    assert any("absent" in r for r in produire.controler(Path("/tmp/pas-la-du-tout.pdf")))


def test_le_gate_de_copy_bloque_la_production():
    secours = produire.gate_ebook.controler
    produire.gate_ebook.controler = lambda *a, **k: ["refus de test"]
    try:
        erreur = None
        try:
            produire.main()
        except SystemExit as e:
            erreur = str(e)
        assert erreur and "refus de test" in erreur, erreur
    finally:
        produire.gate_ebook.controler = secours


def test_une_page_trop_haute_est_detectee():
    """Un bloc de trop depasse sous le pied sans erreur : il faut le mesurer."""
    with tempfile.TemporaryDirectory() as d:
        page = Path(d) / "trop.html"
        page.write_text(
            "<!doctype html><meta charset=utf-8><style>"
            ".page{width:794px;height:1123px;overflow:hidden;position:relative}</style>"
            '<section class="page"><div style="height:2000px">x</div></section>'
            '<section class="page"><div style="height:200px">y</div></section>',
            encoding="utf-8")
        debordements = produire.mesurer_debordements(page)
        assert debordements and debordements[0][0] == 1, debordements
        assert all(i != 2 for i, _ in debordements), debordements


def test_aucune_page_du_guide_ne_deborde():
    with tempfile.TemporaryDirectory() as d:
        page = Path(d) / "guide.html"
        page.write_text(produire.rendu.html(produire.contenu.PAGES, produire.table_images()),
                        encoding="utf-8")
        assert produire.mesurer_debordements(page) == []


def test_une_image_manquante_bloque_la_production():
    """Apres une coupure de quota, relancer le build livrait 12 pages et des paves gris."""
    secours = produire.table_images
    produire.table_images = lambda: {"couverture": Path("/tmp/pas-la.png")}
    try:
        erreur = None
        try:
            produire.main(hors_ligne=True)
        except SystemExit as e:
            erreur = str(e)
        assert erreur and "couverture" in erreur, erreur
    finally:
        produire.table_images = secours


def test_le_controle_lit_le_texte_du_pdf():
    """Le gate lit les donnees en amont ; seul le PDF dit ce qui part vraiment."""
    import fitz
    with tempfile.TemporaryDirectory() as d:
        chemin = Path(d) / "sale.pdf"
        doc = fitz.open()
        for i in range(12):
            page = doc.new_page(width=794, height=1123)
            if i == 3:
                # Police reelle : la Helvetica par defaut de fitz remplace le cadratin par « · »
                page.insert_text((60, 80), "un guide — avec certificat", fontsize=12,
                                 fontfile="/System/Library/Fonts/Supplemental/Arial.ttf",
                                 fontname="arial")
        doc.save(chemin); doc.close()
        refus = produire.controler(chemin)
        assert any("tiret cadratin" in r for r in refus), refus
        assert any("pivot" in r for r in refus), refus


def test_un_contenu_qui_mord_sur_le_pied_est_detecte():
    """Le pied est en absolute : du texte peut le recouvrir sans deborder la page."""
    with tempfile.TemporaryDirectory() as d:
        page = Path(d) / "mord.html"
        page.write_text(
            "<!doctype html><meta charset=utf-8><style>"
            ".page{width:794px;height:1123px;overflow:hidden;position:relative;padding:44px 64px;"
            "box-sizing:border-box}"
            "footer{position:absolute;bottom:30px;left:64px;right:64px;height:29px}</style>"
            '<section class="page"><div style="height:1030px">x</div><footer>f</footer></section>'
            '<section class="page"><div style="height:200px">y</div><footer>f</footer></section>',
            encoding="utf-8")
        trop = produire.mesurer_debordements(page)
        assert trop and trop[0][0] == 1, trop
        assert all(i != 2 for i, _ in trop), trop


def test_les_images_viennent_des_scenes():
    """Le nommage des fichiers n'a qu'une source : images.SCENES."""
    table = produire.table_images()
    import images
    assert set(table) == {s["cle"] for s in images.SCENES}
    for cle, chemin in table.items():
        assert chemin.parent == images.SORTIE, cle


if __name__ == "__main__":
    tests = [v for k, v in sorted(globals().items()) if k.startswith("test_") and callable(v)]
    echecs = 0
    for t in tests:
        try:
            t(); print("OK  ", t.__name__)
        except Exception as e:  # noqa: BLE001
            echecs += 1; print("FAIL", t.__name__, type(e).__name__, str(e)[:300])
    print(f"{len(tests) - echecs}/{len(tests)} verts"); sys.exit(1 if echecs else 0)
