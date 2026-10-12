import pathlib
from plans_table import PLANS, images
B = pathlib.Path(__file__).resolve().parent.parent

def test_chaque_plan_a_le_bon_nombre_d_images():
    for p in PLANS[:7]:
        a, b = images(p)
        n = len(list((B / "rendus" / "seq" / p["id"]).glob("*.png")))
        assert n == b - a + 1, (p["id"], n, b - a + 1)
