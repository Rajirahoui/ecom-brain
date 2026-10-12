from plans_table import PLANS, ACCROCHES, VOIX, FPS, images

def test_plans_contigus_15s():
    assert PLANS[0]["debut"] == 0 and PLANS[-1]["fin"] == 15
    for a, b in zip(PLANS, PLANS[1:]):
        assert a["fin"] == b["debut"]
    assert [p["id"] for p in PLANS] == [f"s{i}" for i in range(1, 9)]

def test_trois_plans_en_trois_secondes():
    assert [p["fin"] for p in PLANS[:3]] == [1, 2, 3]

def test_images_couvrent_450():
    total = sum(images(p)[1] - images(p)[0] + 1 for p in PLANS)
    assert total == 15 * FPS == 450
    assert images(PLANS[0]) == (1, 30)

def test_accroches_courtes_sans_cadratin():
    for t in ACCROCHES.values():
        assert len(t) <= 34 and "—" not in t
    textes = [p["texte"] for p in PLANS if p["texte"]] + [v["texte"] for v in VOIX]
    assert all("—" not in t for t in textes)

def test_chiffres_autorises_seulement():
    import re
    tout = " ".join([p["texte"] or "" for p in PLANS] + [v["texte"] for v in VOIX])
    assert set(re.findall(r"(?<![A-Za-z])\d+", tout)) <= {"184", "8", "7", "14"}

def test_voix_dans_les_temps():
    for v in VOIX:
        assert 0 <= v["debut"] < v["fin"] <= 15

def test_point_median_jamais_en_bout_de_ligne():
    # « Chateliers · arbre » se coupait après le point : une espace insécable le colle au mot qui précède
    for p in PLANS:
        if p["texte"] and "·" in p["texte"]:
            assert " ·" not in p["texte"] and " ·" in p["texte"], p["id"]

def test_cta_sur_deux_lignes_voulues():
    # en 2 lignes, le point médian pendait au bout de la première : le retour à la ligne est écrit, sans point
    s8 = next(p for p in PLANS if p["id"] == "s8")["texte"]
    assert s8 == "Chateliers\narbre à chat A1"
