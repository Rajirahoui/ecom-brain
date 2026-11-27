"""Tests des avis par fiche du store tabouret (tb_avis_fiches.py)."""
import tb_avis_fiches as a


def avis(i, score=5, texte="Très bon tabouret, montage facile", nom="Gr***84", variante="Vert"):
    return {"id": str(i), "score": score, "texte": texte, "nom": nom, "variante": variante, "photos": []}


def test_nom_complet_devient_prenom_et_initiale():
    assert a.nom_affiche("Mariam Hovhannisyan") == "Mariam H."
    assert a.nom_affiche("cc***19") == "cc***19"
    assert a.nom_affiche("Kableu") == "Kableu"
    assert a.nom_affiche("  ") == "Client"


def test_est_francais():
    assert a.est_francais("Tabourets de très bonne qualité, montage facile, notice claire.")
    assert not a.est_francais("Sehr schön und bequem, leicht zusammen zu bauen.")
    assert not a.est_francais("Bueno, realmente no puedo estar más contenta.")
    assert not a.est_francais("Excellent 👍👍")


def test_ecarte_temu_et_vendeur():
    assert a.ecarte("Merci Temu, livraison rapide", "Vert sapin")
    assert a.ecarte("vendeur sérieux", "Vert sapin")
    assert a.ecarte("Recomiendo el producto y vendedor.", "Vert sapin")
    assert a.ecarte("Top, comme sur AliExpress", "Vert sapin")
    assert not a.ecarte("Très confortables, je recommande", "Vert sapin")


def test_ecarte_autre_couleur():
    assert a.ecarte("ich habe Grau bestellt und schwarz ist angekommen", "Vert sapin")
    assert a.ecarte("Le beige est magnifique", "Vert sapin")
    assert not a.ecarte("très beau vert, conforme", "Vert sapin")
    assert not a.ecarte("Le velours gris est doux", "Gris chrome")


def test_repartition_en_pourcentage():
    assert a.repartition([avis(1), avis(2), avis(3), avis(4, score=4)]) == {"5": 75, "4": 25, "3": 0, "2": 0, "1": 0}
    assert a.repartition([]) == {"5": 0, "4": 0, "3": 0, "2": 0, "1": 0}


def test_selection_ordre_et_plafond():
    lot = [avis(1, score=3), avis(2, texte="  "), avis(3, texte="Sehr gut und schön"),
           avis(4, texte="Parfait, très stable et confortable"), avis(5, texte="Temu top")]
    ids = [x["id"] for x in a.selection(lot, "Vert sapin")]
    assert ids == ["4", "3"]
    beaucoup = [avis(i) for i in range(50)]
    assert len(a.selection(beaucoup, "Vert sapin")) == 30


def test_selection_meme_variante_avant_autre_variante():
    lot = [avis(1, texte="Sehr gut", variante="Beige"), avis(2, texte="Sehr gut", variante="Vert")]
    assert [x["id"] for x in a.selection(lot, "Vert sapin")] == ["2", "1"]


def test_valeur_metafield_traduit_et_omet_avis_sans_traduction():
    donnees = {"avis": [avis(1, texte="Très bon tabouret, je recommande", nom="Mariam Hovhannisyan"),
                        avis(2, texte="Sehr gut und bequem"), avis(3, texte="Muy bueno y cómodo")]}
    v = a.valeur_metafield({"couleur": "Vert sapin"}, donnees, {"2": "Très bien et confortable"})
    assert v["avis"] == [{"e": 5, "t": "Très bon tabouret, je recommande", "n": "Mariam H."},
                         {"e": 5, "t": "Très bien et confortable", "n": "Gr***84"}]
    assert v["repartition"]["5"] == 100


def test_valeur_metafield_none_si_rien():
    assert a.valeur_metafield({"couleur": "Vert"}, {"avis": [avis(1, score=2)]}, {}) is None
    assert a.valeur_metafield({"couleur": "Vert"}, None, {}) is None


def test_a_traduire_liste_les_seuls_textes_etrangers_retenus_sans_traduction():
    fiches = [{"handle": "h1", "temu": "1", "couleur": "Vert"}, {"handle": "h2", "temu": "1", "couleur": "Vert"}]
    donnees = {"avis": [avis(1, texte="Très bien"), avis(2, texte="Sehr gut"), avis(3, texte="Muy bueno")]}
    assert a.a_traduire(fiches, lambda t: donnees, {"3": "Très bon"}) == {"2": "Sehr gut"}
