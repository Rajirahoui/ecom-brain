import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from tb_css import prefix_css  # noqa: E402


def norm(s):
    import re
    return re.sub(r"\}\s+", "}", " ".join(s.split()))


def test_regle_simple():
    assert norm(prefix_css(".btn{color:red}")) == ".tb .btn{color:red}"


def test_liste_de_selecteurs():
    assert norm(prefix_css("h1, .menu a{x:1}")) == ".tb h1,.tb .menu a{x:1}"


def test_body_devient_la_portee_et_html_aussi():
    assert norm(prefix_css("body{font-size:15px}")) == ".tb{font-size:15px}"
    assert norm(prefix_css("html{scroll-behavior:smooth}")) == ".tb{scroll-behavior:smooth}"


def test_etoile_et_root():
    assert norm(prefix_css("*{margin:0}")) == ".tb,.tb *{margin:0}"
    assert norm(prefix_css(":root{--a:1}")) == ":root{--a:1}"


def test_media_recursif_et_keyframes_intacts():
    css = "@media (max-width:700px){.a{x:1}.b,.c{y:2}}@keyframes defile{from{left:0}to{left:9px}}"
    out = norm(prefix_css(css))
    assert "@media (max-width:700px){.tb .a{x:1}.tb .b,.tb .c{y:2}}" in out
    assert "@keyframes defile{from{left:0}to{left:9px}}" in out


def test_commentaires_retires_et_focus_global():
    out = norm(prefix_css("/* note */:focus-visible{outline:2px}"))
    assert out == ".tb :focus-visible{outline:2px}"
