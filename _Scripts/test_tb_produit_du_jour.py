"""Tests du produit du jour du store tabouret de bar (tb_produit_du_jour.py)."""
import pytest

import tb_produit_du_jour as p

REG = """| # | Fiche | Temu | Produit (gid) | Décor | État |
|---|---|---|---|---|---|
| B1 | `tabouret-a` | 1 | 2 | D22 | sur la fiche |
| B2 | `tabouret-b` | 1 | 2 | D23 | sur la fiche |
| N1 | `tabouret-c` | 1 | D5 | brouillon créé |
| 3 | `tabouret-lot` | 1 | D7 | en ligne |"""


def F(slug, mere, titre=None, carrousel=None):
    return {"slug": slug, "handle": "h-" + slug, "titre": titre or "Tabouret de bar velours vert",
            "tags": [mere], "carrousel": carrousel or slug + "-v2", "description_html": "<p>x</p>"}


def P(slug, status="DRAFT", media=12):
    return {"handle": "h-" + slug, "status": status, "mediaCount": {"count": media}}


MENU = {"tabouret-de-bar-vert", "tabouret-de-bar-velours"}


def test_ordre_registre_lit_b_puis_n_et_ignore_le_lot():
    assert p.ordre_registre(REG) == ["tabouret-a", "tabouret-b", "tabouret-c"]


def test_eligibles_collection_la_plus_vide_d_abord():
    fiches = [F("tabouret-a", "tabouret-de-bar-velours"), F("tabouret-c", "tabouret-de-bar-vert"),
              F("x1", "tabouret-de-bar-velours"), F("x2", "tabouret-de-bar-velours")]
    prods = [P("tabouret-a"), P("tabouret-c"), P("x1", "ACTIVE"), P("x2", "ACTIVE")]
    r = p.eligibles(prods, fiches, MENU, ["tabouret-a", "tabouret-b", "tabouret-c"])
    assert [e["slug"] for e in r] == ["tabouret-c", "tabouret-a"]
    assert r[0]["actifs"] == 0 and r[1]["actifs"] == 2


def test_eligibles_egalite_departagee_par_le_registre_puis_hors_registre_en_dernier():
    fiches = [F("z-hors", "tabouret-de-bar-vert"), F("tabouret-b", "tabouret-de-bar-vert"),
              F("tabouret-a", "tabouret-de-bar-vert")]
    r = p.eligibles([P("z-hors"), P("tabouret-b"), P("tabouret-a")], fiches, MENU, ["tabouret-a", "tabouret-b"])
    assert [e["slug"] for e in r] == ["tabouret-a", "tabouret-b", "z-hors"]


def test_eligibles_exclut_actif_moins_de_12_images_carrousel_v1_hors_menu_titre_sans_mot():
    fiches = [F("act", "tabouret-de-bar-vert"), F("img", "tabouret-de-bar-vert"),
              F("v1", "tabouret-de-bar-vert", carrousel="v1-dossier"), F("menu", "tabouret-de-bar-inconnu"),
              F("titre", "tabouret-de-bar-vert", titre="Tabouret de bar velours bleu"),
              F("sansprod", "tabouret-de-bar-vert")]
    prods = [P("act", "ACTIVE"), P("img", media=9), P("v1"), P("menu"), P("titre")]
    assert p.eligibles(prods, fiches, MENU, []) == []


def test_eligibles_prend_une_copie_brouillon():
    copie = F("copie-1", "tabouret-de-bar-velours") | {"copie_de": "tabouret-a"}
    assert [e["slug"] for e in p.eligibles([P("copie-1")], [copie], MENU, [])] == ["copie-1"]


def test_deja_fait_compte_une_journee_sans_produit():
    assert p.deja_fait([{"date": "2026-11-25", "slug": None}], "2026-11-25")
    assert not p.deja_fait([{"date": "2026-11-24", "slug": "a"}], "2026-11-25")


def test_a_remailler_liste_les_collections_en_attente():
    reg = [{"collection": "tabouret-de-bar-vert", "maillage": "a_refaire"},
           {"collection": "tabouret-de-bar-vert", "maillage": "a_refaire"},
           {"collection": "tabouret-de-bar-rouge", "maillage": "fait"}]
    assert p.a_remailler(reg) == ["tabouret-de-bar-vert"]


GRILLE = ('<header><a class="pc" href="/products/menu-x">x</a></header>'
          '<div class="tb-coll-grille">'
          '<a class="pc" href="/collections/tabouret-de-bar-vert/products/h-un"><div class="pc-img"><div>i</div></div></a>'
          '<a class="pc" href="/products/h-deux"><div class="pc-txt">2</div></a>'
          '<a class="pc" href="/products/h-un"><div>1 bis</div></a></div>'
          '<aside><a class="pc" href="/products/reco">r</a></aside>'
          '<nav class="tb-pagination"><a href="?page=2">2</a><a href="?page=3">3</a></nav>')


def test_ordre_html_lit_les_deux_formes_d_url():
    assert p.ordre_html(GRILLE)[:2] == ["h-un", "h-deux"]


def test_ordre_html_ignore_les_liens_hors_grille():
    assert "menu-x" not in p.ordre_html(GRILLE) and "reco" not in p.ordre_html(GRILLE)


def test_ordre_html_dedoublonne():
    assert p.ordre_html(GRILLE) == ["h-un", "h-deux"]


def test_ordre_html_sans_grille_est_vide():
    assert p.ordre_html("<p>Les modèles arrivent bientôt</p>") == []


def test_pages_html():
    assert p.pages_html(GRILLE) == 3 and p.pages_html("<div></div>") == 1


# --- commandes Shopify (simulées, aucun appel réseau) ------------------------------

def test_publier_refuse_un_deuxieme_produit_le_meme_jour(monkeypatch, tmp_path):
    monkeypatch.setattr(p, "REGISTRE", tmp_path / "r.json")
    (tmp_path / "r.json").write_text('[{"date": "2026-11-25", "slug": "a"}]', encoding="utf-8")
    with pytest.raises(RuntimeError, match="déjà"):
        p.publier("b", "2026-11-25")


def test_publier_refuse_une_fiche_qui_rate_le_controle(monkeypatch, tmp_path):
    monkeypatch.setattr(p, "REGISTRE", tmp_path / "r.json")
    monkeypatch.setattr(p, "_elig_par_slug", lambda: {"b": {"slug": "b", "handle": "h-b", "collection": "c"}})
    monkeypatch.setattr(p, "erreurs_fiche", lambda f, en_ligne: ["mots : 138 (220 à 500)"])
    monkeypatch.setattr(p, "_fiche", lambda slug: {"slug": slug})
    monkeypatch.setattr(p, "_en_ligne", lambda: set())
    with pytest.raises(RuntimeError, match="mots"):
        p.publier("b", "2026-11-25")
    assert not (tmp_path / "r.json").exists() or "h-b" not in (tmp_path / "r.json").read_text(encoding="utf-8")


def test_publier_refuse_un_brouillon_non_eligible(monkeypatch, tmp_path):
    monkeypatch.setattr(p, "REGISTRE", tmp_path / "r.json")
    monkeypatch.setattr(p, "_elig_par_slug", lambda: {})
    with pytest.raises(RuntimeError, match="éligible"):
        p.publier("b", "2026-11-25")


def test_mailler_chaine_les_actifs_dans_l_ordre_de_la_vitrine(monkeypatch):
    pousses = []
    monkeypatch.setattr(p, "ordre_vitrine_html", lambda c: ["h-un", "h-deux", "h-trois"])
    monkeypatch.setattr(p, "_pousser_fiche", lambda f, suivant: pousses.append((f["handle"], suivant)))
    monkeypatch.setattr(p, "_fiches_actives_de", lambda c: [F("trois", c), F("un", c), F("deux", c)])
    assert p.mailler("tabouret-de-bar-vert") == ["h-un", "h-deux", "h-trois"]
    assert pousses == [("h-un", "h-deux"), ("h-deux", "h-trois"), ("h-trois", None)]


def test_mailler_ignore_un_produit_de_la_vitrine_sans_fiche_active(monkeypatch):
    pousses = []
    monkeypatch.setattr(p, "ordre_vitrine_html", lambda c: ["h-un", "h-autre", "h-deux"])
    monkeypatch.setattr(p, "_pousser_fiche", lambda f, suivant: pousses.append((f["handle"], suivant)))
    monkeypatch.setattr(p, "_fiches_actives_de", lambda c: [F("un", c), F("deux", c)])
    assert p.mailler("tabouret-de-bar-vert") == ["h-un", "h-deux"]
    assert pousses == [("h-un", "h-deux"), ("h-deux", None)]


def test_vitrine_bloquee_apres_les_essais(monkeypatch):
    appels = []
    monkeypatch.setattr(p, "_get", lambda url: appels.append(url) or (429, "", 0))
    monkeypatch.setattr(p, "_attendre", lambda s: None)
    with pytest.raises(p.VitrineBloquee):
        p.ordre_vitrine_html("tabouret-de-bar-vert")
    assert len(appels) == p.ESSAIS_VITRINE


def test_vitrine_lit_toutes_les_pages(monkeypatch):
    pages = {1: GRILLE.replace("h-deux", "h-deux"), 2: '<div class="tb-coll-grille"><a class="pc" href="/products/h-trois">3</a></div>',
             3: '<div class="tb-coll-grille"><a class="pc" href="/products/h-quatre">4</a></div>'}
    monkeypatch.setattr(p, "_get", lambda url: (200, pages[int(url.split("page=")[1]) if "page=" in url else 1], 0))
    assert p.ordre_vitrine_html("tabouret-de-bar-vert") == ["h-un", "h-deux", "h-trois", "h-quatre"]


# --- relecture finale (2026-11-24) : écriture du registre avant l'étape irréversible, marquage vérifié, repère ------

def _publier_simule(monkeypatch, tmp_path, mailler):
    monkeypatch.setattr(p, "REGISTRE", tmp_path / "r.json")
    monkeypatch.setattr(p, "_elig_par_slug", lambda: {"b": {"slug": "b", "handle": "h-b", "collection": "c"}})
    monkeypatch.setattr(p, "_fiche", lambda slug: {"slug": slug, "handle": "h-b", "tags": ["c"]})
    monkeypatch.setattr(p, "_en_ligne", lambda: set())
    monkeypatch.setattr(p, "erreurs_fiche", lambda f, en_ligne: [])
    monkeypatch.setattr(p, "_envoyer_fiche", lambda f: None)
    monkeypatch.setattr(p, "_activer", lambda f: None)
    monkeypatch.setattr(p, "_verifier", lambda f: [])
    monkeypatch.setattr(p, "mailler", mailler)


def test_publier_ecrit_la_ligne_du_jour_meme_si_le_maillage_casse(monkeypatch, tmp_path):
    def casse(c):
        raise RuntimeError("HTTP 503")
    _publier_simule(monkeypatch, tmp_path, casse)
    ligne = p.publier("b", "2026-11-25")
    assert ligne["maillage"] == "a_refaire" and "503" in ligne["erreur"]
    assert p.deja_fait(p._registre(), "2026-11-25")
    with pytest.raises(RuntimeError, match="déjà"):
        p.publier("b", "2026-11-25")


def test_publier_ecrit_la_ligne_avant_d_activer(monkeypatch, tmp_path):
    _publier_simule(monkeypatch, tmp_path, lambda c: ["h-b"])
    vu = []
    monkeypatch.setattr(p, "_activer", lambda f: vu.append(p.deja_fait(p._registre(), "2026-11-25")))
    assert p.publier("b", "2026-11-25")["maillage"] == "fait"
    assert vu == [True] and len(p._registre()) == 1


def test_publier_vitrine_bloquee_donne_a_refaire(monkeypatch, tmp_path):
    def bloque(c):
        raise p.VitrineBloquee("429")
    _publier_simule(monkeypatch, tmp_path, bloque)
    assert p.publier("b", "2026-11-25")["maillage"] == "a_refaire"


def test_commande_mailler_ne_marque_fait_que_les_produits_retrouves(monkeypatch, tmp_path):
    monkeypatch.setattr(p, "REGISTRE", tmp_path / "r.json")
    p._ecrire_registre([{"date": "2026-11-24", "handle": "h-x", "collection": "c", "maillage": "a_refaire"},
                        {"date": "2026-11-25", "handle": "h-y", "collection": "c", "maillage": "a_refaire"}])
    monkeypatch.setattr(p, "mailler", lambda c: ["h-x"])
    monkeypatch.setattr(p, "_sa", lambda: type("S", (), {"assert_shop": staticmethod(lambda: None)}))
    assert p.main(["mailler", "c"]) == 3
    assert [r["maillage"] for r in p._registre()] == ["fait", "a_refaire"]


def test_erreurs_fiche_exige_le_repere_du_produit_suivant(monkeypatch):
    import tb_descriptions_seo as ds
    monkeypatch.setattr(p, "_menu", lambda: {"c"})
    monkeypatch.setattr(ds, "controler", lambda *a, **k: [])
    f = {"tags": ["c"], "titre": "Tabouret de bar", "description_html": "<p>Sans repère.</p>"}
    assert any("repère" in e for e in p.erreurs_fiche(f, set()))
    f["description_html"] = "<p>Voyez le " + ds.REPERE + ", en <strong>velours</strong>.</p>"
    assert any("repère" in e for e in p.erreurs_fiche(f, set()))
    f["description_html"] = "<p>Texte. Vous aimerez peut-être aussi le " + ds.REPERE + ".</p>"
    assert not any("repère" in e for e in p.erreurs_fiche(f, set()))


def test_get_lit_la_vitrine_avec_un_vrai_chrome(monkeypatch):
    import json, subprocess
    vu = {}
    def faux_run(cmd, **k):
        vu["cmd"] = cmd
        return subprocess.CompletedProcess(cmd, 0, json.dumps({"status": 429, "html": "x", "retryAfter": 30}), "")
    monkeypatch.setattr(subprocess, "run", faux_run)
    assert p._get("https://le-tabouret-de-bar.com/collections/c") == (429, "x", 30)
    assert vu["cmd"][0] == "node" and vu["cmd"][1].endswith("vitrine_html.mjs") and vu["cmd"][2].endswith("/collections/c")
