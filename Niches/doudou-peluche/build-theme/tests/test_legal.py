import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "outils"))
from verif_legal import controler_footer, controler_page, liens_footer  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "donnees"))
import livraison  # noqa: E402
import legal  # noqa: E402
import upsert  # noqa: E402
import delai_retour  # noqa: E402

PROPRE = f"<main><p>Écrivez à contact@calinuage.com, retours sous {delai_retour.JOURS} jours.</p></main>"
AUTRE = 30 if delai_retour.JOURS == 14 else 14


def test_page_propre():
    assert controler_page("/pages/cgv", PROPRE) == [], controler_page("/pages/cgv", PROPRE)


def test_refuse_chateliers():
    assert controler_page("/pages/cgv", "<p>Chateliers</p>")


def test_refuse_tiret_cadratin():
    assert controler_page("/pages/cgv", "<p>doux — tendre</p>")


def test_refuse_ancien_delai_de_retour():
    assert controler_page("/", f"<span>Livraison offerte · Retours sous {AUTRE} jours</span>")
    assert controler_page("/", f"<p>Vous avez {AUTRE} jours pour changer d'avis.</p>")


def test_refuse_ancien_delai_quelle_que_soit_la_casse():
    assert controler_page("/products/x", f'<img alt="Peluche : livraison offerte, retours {AUTRE} jours, 42 cm">')
    assert controler_page("/", f"<p>RETOURS SOUS {AUTRE} JOURS</p>")


def test_garde_les_quatorze_jours_legaux():
    legal_ok = "<p>vous disposez de quatorze (14) jours ... (14 jours au plus suivant la communication)</p>"
    assert controler_page("/pages/cgv", legal_ok) == []


def test_refuse_lien_track123():
    assert controler_page("/pages/livraison", '<a href="/apps/track123">Suivre</a>')


def test_refuse_gmail_boutique():
    assert controler_page("/pages/contact", "<a>loris09890@gmail.com</a>")


def test_ignore_les_scripts_shopify():
    # le JSON des pixels Shopify n'est pas du texte client
    assert controler_page("/", "<script>var x = 'Chateliers';</script>" + PROPRE) == []


def test_liens_footer():
    html = '<a href="/hors">x</a><footer style="a"><a href="/pages/cgv">CGV</a><a href="/pages/plan-du-site">Plan</a></footer>'
    assert liens_footer(html) == ["/pages/cgv", "/pages/plan-du-site"]


def test_footer_porte_l_identite_complete():
    import verif_legal
    complet = "<footer>" + " ".join(verif_legal.IDENTITE_PIED) + "</footer>"
    assert controler_footer(complet) == []
    assert len(controler_footer("<footer>Calinuage</footer>")) == len(verif_legal.IDENTITE_PIED)


def test_upsert_refuse_un_local_non_commite():
    assert upsert.local_publiable("L", "L")
    assert not upsert.local_publiable("L modifié ailleurs", "L")
    assert not upsert.local_publiable("nouveau", None)


def test_upsert_rapatrie_un_seul_fichier():
    assert upsert.main(["--rapatrie", "base", "a.liquid", "b.liquid"]) == 2


def test_delai_retour_bascule_les_phrases_de_confort():
    t = "Retours sous 30 jours · retours 30 jours · Rétractation 30 jours · 30 jours pour changer d'avis"
    assert delai_retour.remplacer(t, 14) == "Retours sous 14 jours · retours 14 jours · Rétractation 14 jours · 14 jours pour changer d'avis"
    assert delai_retour.remplacer(delai_retour.remplacer(t, 14), 30) == t


def test_delai_retour_ne_touche_pas_le_texte_legal():
    legal_txt = "vous disposez de quatorze (14) jours ; dans les quatorze jours (14 jours au plus suivant la décision)"
    assert delai_retour.remplacer(legal_txt, 30) == legal_txt


def test_textes_suivent_le_delai_de_retour():
    t = legal.textes()
    if delai_retour.JOURS == 14:
        assert "trente" not in t["REFUND_POLICY"] and "trente" not in t["TERMS_OF_SERVICE"]
        assert "pris en charge par Calinuage" in t["REFUND_POLICY"]
    else:
        assert "trente (30) jours" in t["REFUND_POLICY"]


def _profil(zones):
    pays = {"France": "FR", "France métropolitaine": "FR", "UE": "DE"}
    return {"profileLocationGroups": [{"locationGroup": {"id": "G"}, "locationGroupZones": {"nodes": [
        {"zone": {"id": n, "name": n, "countries": [{"code": {"countryCode": pays[n]}}]}, "methodDefinitions": {"nodes": ms}}
        for n, ms in zones]}}]}


def _m(gid, prix, cond=False, actif=True):
    return {"id": gid, "active": actif, "rateProvider": {"price": {"amount": prix}},
            "methodConditions": [{"id": "c"}] if cond else []}


def test_livraison_paliers_remplaces_par_methode_offerte():
    p = _profil([("France", [_m("M1", "7.99"), _m("M1?source=R", "0.0", True), _m("M2", "10.99")]),
                 ("UE", [_m("M3", "22.0")])])
    e = livraison.changements(p)
    assert e["zonesToDelete"] == ["UE"]
    assert e["methodDefinitionsToDelete"] == ["M1", "M2"]
    cree = e["locationGroupsToUpdate"][0]["zonesToUpdate"][0]["methodDefinitionsToCreate"][0]
    assert cree["rateDefinition"]["price"]["amount"] == 0


def test_livraison_zone_renommee_reste_la_zone_france():
    assert livraison.changements(_profil([("France métropolitaine", [_m("M9", "0.0")])])) is None


def test_livraison_refuse_sans_zone_france():
    try:
        livraison.changements(_profil([("UE", [_m("M3", "22.0")])]))
    except RuntimeError:
        return
    raise AssertionError("sans zone FR, aucune écriture")


def test_livraison_ignore_une_methode_offerte_inactive():
    e = livraison.changements(_profil([("France", [_m("M1", "0.0", actif=False), _m("M2", "7.99")])]))
    assert e["methodDefinitionsToDelete"] == ["M1", "M2"] and e["locationGroupsToUpdate"]


def test_livraison_conforme_ne_change_rien():
    assert livraison.changements(_profil([("France", [_m("M9", "0.0")])])) is None


def test_textes_sans_trace_chateliers():
    import re
    for cle, t in legal.textes().items():
        for interdit in ["hateliers", "Nos meubles", "votre arbre", "Arbres à chat", "Maine", "/apps/track123", "—", "loris09890"]:
            assert interdit not in t, (cle, interdit)
        assert not re.search(r"\b(chats?|arbres?|griffoirs?)\b", t, re.I), (cle, re.search(r"\b(chats?|arbres?|griffoirs?)\b", t, re.I))


def test_textes_portent_les_valeurs_de_raji():
    t = legal.textes()
    for cle in ["SHIPPING_POLICY", "livraison"]:
        for d in ["1 à 2 jours ouvrés", "5 à 8 jours ouvrés", "6 à 10 jours ouvrés"]:
            assert d in t[cle], (cle, d)
    # Délai de Raji (07/12) : aucune trace de l'ancien délai hérité de Chateliers, CGU comprises.
    for cle in ["SHIPPING_POLICY", "livraison", "cgu", "TERMS_OF_SERVICE"]:
        for vieux in ["1 à 3 jours", "3 à 17 jours", "4 à 20 jours", "au plus tard 3 jours"]:
            assert vieux not in t[cle], (cle, vieux)
    for cle in ["REFUND_POLICY", "retours"]:
        assert "L221-28" in t[cle], cle
    assert "L221-28" in t["TERMS_OF_SERVICE"]
    for cle in ["LEGAL_NOTICE", "TERMS_OF_SERVICE", "PRIVACY_POLICY", "REFUND_POLICY", "CONTACT_INFORMATION", "contact", "suivi-de-commande"]:
        assert "contact@calinuage.com" in t[cle], cle
    assert "+33 7 81 23 36 28" in t["PRIVACY_POLICY"]
    assert "<p>Peluches</p>" in t["TERMS_OF_SERVICE"]


def test_pages_et_politiques_completes():
    t = legal.textes()
    assert set(t) >= {"LEGAL_NOTICE", "TERMS_OF_SERVICE", "PRIVACY_POLICY", "REFUND_POLICY", "SHIPPING_POLICY",
                      "CONTACT_INFORMATION", "livraison", "retours", "cgv", "cgu", "mentions-legales",
                      "confidentialite", "contact", "suivi-de-commande"}


def test_cible_absente_arrete_tout():
    try:
        legal.remplacer("texte", [("introuvable", "x")])
    except KeyError:
        return
    raise AssertionError("une cible absente doit lever KeyError")


def test_upsert_refuse_un_live_ecrit_ailleurs():
    assert upsert.verdict("L", "L", "C") == "identique"
    assert upsert.verdict("L", None, None) == "pousser"
    assert upsert.verdict("L", "C", "C") == "pousser"
    assert upsert.verdict("L", "AUTRE", "C") == "refus"
    assert upsert.verdict('{"a": 1}', '/* auto */\n{\n  "a": 1\n}', None) == "identique"
    assert upsert.verdict('{"a": 1}', '/* auto */\n{"a": 2}', '{"a": 2}') == "pousser"


def test_titres_cgv_n_avalent_pas_leur_paragraphe():
    """23/10 : « 5-1 . Passation de la commande Il appartient... » s'affichait tout entier en titre."""
    import re
    t = legal.textes()["TERMS_OF_SERVICE"]
    longs = [h for h in re.findall(r"<h[1-6]>(.*?)</h[1-6]>", t) if len(h) > 70]
    assert not longs, longs
    assert "<h2>5-1 . Passation de la commande</h2>" in t and "<p>Il appartient au Client" in t


def test_textes_annoncent_les_six_pays_et_le_delai_australie():
    """09/12 : BE, LU, DE, NL ouverts et AU au feu vert ; les pages disaient « France métropolitaine » seule."""
    t = legal.textes()
    for k in ["SHIPPING_POLICY", "livraison"]:
        assert "pays suivants : France métropolitaine, Belgique, Luxembourg, Allemagne, Pays-Bas et Australie." in t[k], k
        assert "offerte en France métropolitaine," not in t[k], k
        assert "<strong>Australie</strong> : 8 à 15 jours ouvrés" in t[k], k
    assert "livrés en France métropolitaine.</p>" not in t["cgv"]
    assert "Belgique, Luxembourg, Allemagne, Pays-Bas et Australie" in t["cgv"]
    assert "dollars australiens (AUD)" in t["cgv"]

if __name__ == "__main__":
    tests = [v for k, v in sorted(globals().items()) if k.startswith("test_") and callable(v)]
    echecs = 0
    for t in tests:
        try:
            t()
            print("OK  ", t.__name__)
        except Exception as e:  # noqa: BLE001
            echecs += 1
            print("FAIL", t.__name__, type(e).__name__, e)
    print(f"{len(tests) - echecs}/{len(tests)} verts")
    sys.exit(1 if echecs else 0)
