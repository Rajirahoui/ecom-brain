import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import tb_theme_build as tb  # noqa: E402


def test_image_devient_reglage_avec_defaut(monkeypatch):
    monkeypatch.setattr(tb, "PHOTOS", {"https://x.test/a.jpg?w=1&v=2": {"nom": "provisoire-01-a.jpg"}})
    frag, reglages, defauts = tb.images_en_reglages('<div><img loading="lazy" src="https://x.test/a.jpg?w=1&amp;v=2" alt="Un tabouret \'gris\'"></div>')
    assert reglages == [{"type": "image_picker", "id": "img_1", "label": "Photo 1 — Un tabouret 'gris'"}]
    assert defauts == {"img_1": "shopify://shop_images/provisoire-01-a.jpg"}
    assert "section.settings.img_1 | image_url: width: 1800 | image_tag: alt: \"Un tabouret 'gris'\"" in frag
    assert '<div class="tb-vide"></div>' in frag
    assert "<img" not in frag


def test_liens_remplaces_dans_l_ordre_et_ancres_gardees():
    out = tb.remplacer_liens('<a href="#">A</a><a href="#hauteurs">B</a><a href="#">C</a><a href="#">D</a>', ["/1", "/2"])
    assert out == '<a href="/1">A</a><a href="#hauteurs">B</a><a href="/2">C</a><a href="#">D</a>'


def test_sprite_sans_tiktok():
    s = tb.sprite(['<symbol id="i-a" viewBox="0 0 1 1"><path/></symbol><symbol id="i-tiktok" viewBox="0 0 1 1"></symbol>',
                   '<symbol id="i-a" viewBox="0 0 1 1"><path/></symbol>'])
    assert s.count("<symbol") == 1 and "tiktok" not in s


def test_construire_accueil_complet():
    f = tb.construire()
    index = json.loads(f["templates/index.json"])
    assert index["layout"] == "tb"
    assert len(index["order"]) == 17
    assert index["sections"]["tb_avis"]["disabled"] is True
    assert index["sections"]["tb_chez_vous"]["disabled"] is True
    assert "<img" not in f["sections/tb-heros.liquid"]
    assert "{%- form 'customer'" in f["sections/tb-lettre.liquid"]
    assert ".tb .entete" in f["assets/tb-accueil.css"]
