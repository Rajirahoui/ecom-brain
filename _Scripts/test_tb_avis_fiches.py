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


def test_controle_traductions_signale_vide_inconnu_et_plateforme():
    demandes = {"1": "Sehr gut", "2": "Muy bueno", "3": "Molto bello"}
    erreurs = a.controle_traductions({"1": "Très bien", "2": "  ", "3": "Super, merci Temu", "9": "Hors liste"}, demandes)
    assert erreurs == ["2 : traduction vide", "3 : mention interdite", "9 : id inconnu"]
    assert a.controle_traductions({"1": "Très bien"}, demandes) == []


def test_ecarte_casse_defaut_et_regret():
    assert a.ecarte("la pata de una de ellas llegó agrietada", "Gris")
    assert a.ecarte("Trop haut par rapport à mon îlot - dommage", "Gris")
    assert a.ecarte("Genau so schön wie auf den Bilder aber leider kein Leder", "Gris")
    assert a.ecarte("emballage extérieur complètement explosé", "Gris")
    assert a.ecarte("nicht ganz so robust und sehr wackelig", "Gris")
    assert a.ecarte("la cucitura è davvero orribile", "Gris")
    assert not a.ecarte("Robustes et faciles à monter", "Gris")


def test_ecarte_transporteur_et_plateforme_mal_ecrite():
    assert a.ecarte("die Lieferung von dpd unter alles", "Gris")
    assert a.ecarte("danke an temo und auch alle", "Gris")
    assert a.ecarte("Bin beeindruckt von Timo", "Gris")
    assert a.ecarte("Polecam sprzedającego", "Gris")
    assert a.ecarte("надеюсь что продавец предложит скидку", "Gris")
    assert a.ecarte("Pronto de boa qualidade (fornecedor)", "Gris")
    assert a.ecarte("Nach langen hin und her hab ich das Paket", "Gris")


def test_valeur_metafield_ecarte_une_traduction_negative():
    donnees = {"avis": [avis(1, texte="Sehr gut und schön"), avis(2, texte="Super Hocker und gut")]}
    v = a.valeur_metafield({"couleur": "Gris"}, donnees, {"1": "Très beaux, mais la livraison est lamentable", "2": "Super tabourets"})
    assert [x["t"] for x in v["avis"]] == ["Super tabourets"]


def test_ecarte_prix_origine_et_delai_chiffre():
    assert a.ecarte("60 € le tabouret me semble correct", "Gris")
    assert a.ecarte("vus dans un magasin connu pour presque soixante euros de plus", "Gris")
    assert a.ecarte("Le prix est imbattable grâce au Made in China", "Gris")
    assert a.ecarte("livraison très rapide dans 2 jours merci", "Gris")
    assert a.ecarte("Livré en une semaine.", "Gris")
    assert a.ecarte("bonne qualite, delai non respecté", "Gris")
    assert a.ecarte("une chaise a déjà commencé à perdre son rotin", "Gris")
    assert not a.ecarte("Livraison rapide, bon rapport qualité-prix", "Gris")


def test_ecarte_delai_en_jours_de_semaine():
    assert a.ecarte("commande passée mercredi livrée vendredi de la même semaine !", "Gris")


def test_ecarte_avis_a_bemol():
    assert a.ecarte("bonne qualité, par contre moins brillantes que sur la photo", "Gris")
    assert a.ecarte("Très beaux. Seul bémol : la notice", "Gris")
    assert a.ecarte("Aufbau war easy, allerdings nicht ganz so robust", "Gris")
    assert a.ecarte("Belles, en revanche un peu basses", "Gris")


def test_verdict_exclu_retire_l_avis_et_laisse_monter_le_suivant():
    lot = [avis(i, texte=f"Très bon tabouret numéro {i}") for i in range(35)]
    sel = a.selection(lot, "Gris", exclus={"0", "1"})
    assert "0" not in [x["id"] for x in sel] and len(sel) == 30


def test_valeur_metafield_respecte_les_verdicts():
    donnees = {"avis": [avis(1, texte="Très bien et beau"), avis(2, texte="Très joli et solide")]}
    v = a.valeur_metafield({"couleur": "Gris"}, donnees, {}, {"1": "exclu", "2": "ok"})
    assert [x["t"] for x in v["avis"]] == ["Très joli et solide"]


def test_a_juger_liste_les_avis_retenus_sans_verdict_avec_leur_texte_francais():
    fiches = [{"handle": "h1", "temu": "1", "couleur": "Gris"}]
    donnees = {"avis": [avis(1, texte="Très bien et beau"), avis(2, texte="Sehr gut und schön"), avis(3, texte="Très joli")]}
    assert a.a_juger(fiches, lambda t: donnees, {"2": "Très bien et beaux"}, {"3": "ok"}) == {
        "1": "Très bien et beau", "2": "Très bien et beaux"}


def test_nom_qui_trahit_la_plateforme_devient_client():
    assert a.nom_affiche("Temu User_7c275") == "Client"
    assert a.nom_affiche("temu shopper") == "Client"


def test_italien_avec_facile_n_est_pas_francais():
    assert not a.est_francais("Bellissima, robusta, facile da montare")
    assert not a.est_francais("Bellissimiiii comodissimi facile da montare")
    assert a.est_francais("Montage facile, très beaux")


def test_etoiles_du_titre_menent_a_la_section_du_bas_seulement_si_elle_existe():
    from pathlib import Path
    racine = Path(__file__).resolve().parent.parent / "Niches/tabouret-de-bar/theme-src"
    for d in ("manuel", "build"):
        src = (racine / d / "sections/tb-produit.liquid").read_text(encoding="utf-8")
        assert "product.metafields.tbar.avis.value" in src
        assert 'href="{{ cible_avis }}"' in src


def test_belle_reste_francais():
    assert a.est_francais("très belle article / assise tout bois plein.")
