#!/usr/bin/env python3
"""Tests de passe.py : enchaînement d'une passe, reprise après frein, décisions de Claude -> note.

Lancer : python3 _Scripts/chasse_niche/test_passe.py
Le client Transparency et les lectures réseau sont remplacés par des faux : aucun appel réel.
"""

import contextlib
import io
import json
import sys
import tempfile
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import note  # noqa: E402
import passe as ps  # noqa: E402
import registre as rg  # noqa: E402

FAILED = []
J = date(2026, 10, 27)
ANNONCE_OK = {"lien": "L", "debut": "2026-07-23", "fin": "2026-10-27", "affMin": 200000, "affMax": "225000", "annonceur": "AR1", "nom": "W"}
LIGNE_BASE_AR9 = {"annonceur": "AR9", "nom": "SYBILLE ACCESSOIRES", "localisation": "FR", "lien": "L9",
                  "debut": "2025-01-01", "fin": "2026-10-26", "aff_min": 20000, "aff_max": 25000}
LIGNE_BASE_AR10 = {**LIGNE_BASE_AR9, "annonceur": "AR10", "nom": "BOUTIQUE SANS SITE SAS", "lien": "L10"}


def check(nom, condition, detail=""):
    if condition:
        print(f"  ok   {nom}")
    else:
        FAILED.append(nom)
        print(f"  ECHEC {nom} {detail}")


def vide():
    return rg.charger(Path(tempfile.mkdtemp()) / "registre.json")


class FauxClient:
    def __init__(self, freine_au=None, illisible_au=None):
        self.appels, self.freine_au, self.illisible_au = [], freine_au, illisible_au

    def __call__(self, sous_commande, elements):
        self.appels.append(sous_commande)
        if sous_commande == self.freine_au:
            raise ps.Frein([])
        if sous_commande == self.illisible_au:
            raise ps.Illisible([])
        if sous_commande == "paires":
            return [{"annonceur": p.split("=")[0], "domaine": p.split("=")[1], "correspond": p.endswith("=petitemendigote.fr")} for p in elements]
        if sous_commande == "suggestions":
            if "sybille accessoires" in elements:
                return [{"mot": m, "domaines": ["petitemendigote.fr", "horloge.nl"] if m == "sybille accessoires" else [], "annonceurs": []} for m in elements]
            if elements == ["table"]:
                return [{"mot": "table", "domaines": [f"table{i}.fr" for i in range(50)], "annonceurs": []}]
            if elements == ["tables"]:
                return [{"mot": "tables", "domaines": ["tables-basses.fr"], "annonceurs": []}]
            return [{"mot": m, "domaines": ["beaumiroir.fr", "leroymerlin.fr"] + (["horloge.nl"] if m == "horloge" else []), "annonceurs": []}
                    for m in elements]
        if sous_commande == "controle":
            return [{"domaine": d, "actives7j": 3, "annonces": [ANNONCE_OK]} for d in elements]
        if sous_commande == "annonceur":
            return [{"annonceur": elements[0], "domaine": d, "correspond": d == "petitemendigote.fr"} for d in elements[1:]]
        raise AssertionError(sous_commande)


def faux_catalogue(domaine):
    return {"shopify": True, "nb": 10, "types": [["Miroir", 10]], "titres": ["Miroir"]}


def sans_pause(secondes):
    return None


def test_mots_a_chercher():
    print("mots_a_chercher")
    reg = {"mots": {"pouf": "2026-10-27"}, "niches_exclues": ["hamacs"]}
    obtenu = ps.mots_a_chercher(reg, ["miroir", "pouf", "hamac"])
    check("singuliers seulement, sans les déjà cherchés ni la niche exclue", obtenu == ["miroir"], obtenu)
    vide_ = {"mots": {}, "niches_exclues": ["bijoux"]}
    obtenu = ps.mots_a_chercher(vide_, ["rideau", "tapis", "cheval", "bijou", "nez", "lampe"])
    check("« bijoux » exclu bloque « bijou »", obtenu == ["rideau", "tapis", "cheval", "nez", "lampe"], obtenu)
    deja = {"mots": {"etagere": "2026-10-27", "rideaux": "2026-10-27", "lampes": "2026-10-27"}, "niches_exclues": []}
    obtenu = ps.mots_a_chercher(deja, ["Étagère", "rideau", "lampe", "LAMPE", "vase", "vases"])
    check("jamais un mot déjà cherché : ni accent, ni majuscule, ni pluriel, ni doublon", obtenu == ["vase"], obtenu)
    check("pluriels français", [ps.pluriel(m) for m in ("rideau", "tapis", "cheval", "bijou", "nez", "lampe")] == ["rideaux", None, "chevaux", "bijoux", None, "lampes"])


def test_dedoublonne():
    print("dedoublonne")
    c = ps.dedoublonne([{"domaine": "WWW.a.fr", "preuve": {"debut": "2026-05-01"}}, {"domaine": "a.fr", "preuve": {"debut": "2025-01-01"}}])
    check("un seul a.fr, preuve la plus ancienne", len(c) == 1 and c[0]["domaine"] == "a.fr" and c[0]["preuve"]["debut"] == "2025-01-01", c)


def collecte_triee(reg, mots, n, client, lire_fichier=None):
    """Collecte où Claude garde tous les domaines au tri sur le nom (le tri lui-même est testé à part)."""
    try:
        return ps.collecte(reg, mots, n, J, client, lire_fichier, faux_catalogue, sans_pause)
    except ps.TriAttendu:
        ps.trier(reg, [])
        return ps.collecte(reg, mots, n, J, client, lire_fichier, faux_catalogue, sans_pause)


def test_source_mots():
    print("collecte, source mots")
    reg = vide()
    sites = collecte_triee(reg, ["miroir"], 0, FauxClient())
    check("enseigne écartée", [s["domaine"] for s in sites] == ["beaumiroir.fr"], sites)
    check("preuve en entiers", sites and sites[0]["preuve"]["aff_max"] == 225000, sites)
    check("catalogue joint", sites and sites[0]["catalogue"]["nb"] == 10)
    check("mot noté cherché, pas de pluriel quand le singulier n'atteint pas 50 résultats", "miroir" in reg["mots"] and "miroirs" not in reg["mots"], list(reg["mots"]))
    check("domaine vérifié noté", reg["domaines"]["beaumiroir.fr"]["valide"] is True)
    encore = ps.collecte(reg, ["miroir"], 0, J, FauxClient(), None, faux_catalogue, sans_pause)
    check("relance : le site non rendu revient, sans nouvel appel", [s["domaine"] for s in encore] == ["beaumiroir.fr"])


def test_pluriel_si_limite():
    print("pluriel cherché seulement quand le singulier atteint 50 résultats")
    reg = vide()
    client = FauxClient()
    collecte_triee(reg, ["table"], 0, client)
    check("deux recherches : « table » puis « tables »", "table" in reg["mots"] and "tables" in reg["mots"], list(reg["mots"]))
    check("le domaine du pluriel est contrôlé", "tables-basses.fr" in reg["domaines"])


def test_frein_et_reprise():
    print("frein puis reprise")
    reg = vide()
    try:
        collecte_triee(reg, ["pendule", "pouf"], 0, FauxClient(freine_au="controle"))
        check("frein -> exception", False)
    except ps.Frein:
        check("frein -> exception", True)
    check("mots faits avant le frein gardés", "pendule" in reg["mots"] and "pouf" in reg["mots"])
    check("domaines en attente gardés", reg.get("a_controler") == ["beaumiroir.fr"], reg.get("a_controler"))
    check("relance : ne recherche pas « pendule »", ps.mots_a_chercher(reg, ["pendule", "pouf"]) == [])
    client = FauxClient()
    sites = ps.collecte(reg, ["pendule", "pouf"], 0, J, client, None, faux_catalogue, sans_pause)
    check("relance : contrôle les domaines en attente", [s["domaine"] for s in sites] == ["beaumiroir.fr"] and client.appels == ["controle"], client.appels)
    check("relance : file vidée", reg["a_controler"] == [])


def test_tri_avant_controle():
    print("tri sur le nom avant de regarder les campagnes (règle de Raji)")
    reg = vide()
    client = FauxClient()
    try:
        ps.collecte(reg, ["miroir"], 0, J, client, None, faux_catalogue, sans_pause)
        check("domaines neufs -> arrêt pour tri", False)
    except ps.TriAttendu as tri:
        check("domaines neufs -> arrêt pour tri", tri.domaines == ["beaumiroir.fr"], tri.domaines)
    check("aucune campagne regardée avant le tri", "controle" not in client.appels, client.appels)
    bilan = ps.trier(reg, ["beaumiroir.fr", "inconnu.fr"])
    check("bilan du tri : gardés, écartés, inconnus de la file", bilan == (0, 1, ["inconnu.fr"]), bilan)
    check("écarté : sorti de la file", reg["a_controler"] == [], reg["a_controler"])
    client = FauxClient()
    sites = ps.collecte(reg, ["miroir"], 0, J, client, None, faux_catalogue, sans_pause)
    check("écarté : jamais contrôlé", sites == [] and "controle" not in client.appels and "beaumiroir.fr" not in reg["domaines"], client.appels)
    try:
        ps.collecte(reg, ["glace"], 0, J, FauxClient(), None, faux_catalogue, sans_pause)
        check("écarté : ne revient pas avec un autre mot", reg["a_controler"] == [], reg["a_controler"])
    except ps.TriAttendu as tri:
        check("écarté : ne revient pas avec un autre mot", False, tri.domaines)


def test_etranger_garde():
    print("domaine étranger gardé : seules comptent ses campagnes en France (Raji, 2026-10-29)")
    reg = vide()
    try:
        ps.collecte(reg, ["horloge"], 0, J, FauxClient(), None, faux_catalogue, sans_pause)
        check("horloge.nl attend le tri", False)
    except ps.TriAttendu as tri:
        check("horloge.nl attend le tri", "horloge.nl" in tri.domaines, tri.domaines)
        check("l'enseigne reste écartée", "leroymerlin.fr" not in tri.domaines, tri.domaines)


def test_plans_avant_tri():
    print("plan du site lu avant le tri, jamais le nom seul (règle de Raji, 2026-10-29)")
    reg = vide()
    lus = []
    def lire(d):
        lus.append(d)
        return {"shopify": False, "nb": 2, "titres": ["miroir rond", "miroir ovale"]}
    try:
        ps.collecte(reg, ["miroir"], 0, J, FauxClient(), None, lire, sans_pause)
        check("arrêt pour tri", False)
    except ps.TriAttendu as tri:
        check("arrêt pour tri", tri.domaines == ["beaumiroir.fr"], tri.domaines)
    check("plan lu avant le tri", reg.get("plans", {}).get("beaumiroir.fr", {}).get("nb") == 2, reg.get("plans"))
    try:
        ps.collecte(reg, ["miroir"], 0, J, FauxClient(), None, lire, sans_pause)
    except ps.TriAttendu:
        pass
    check("relance avant le tri : plan pas relu", lus == ["beaumiroir.fr"], lus)
    ps.trier(reg, [])
    lus.clear()
    sites = ps.collecte(reg, ["miroir"], 0, J, FauxClient(), None, lire, sans_pause)
    check("catalogue = plan lu au tri, sans nouvelle lecture",
          len(sites) == 1 and sites[0]["catalogue"]["titres"] == ["miroir rond", "miroir ovale"] and lus == [], (sites, lus))
    check("plan rangé dans le catalogue", "beaumiroir.fr" not in reg.get("plans", {}), reg.get("plans"))


def test_plans_lus_pendant_google():
    print("plans lus pendant que les Chrome cherchent sur Google (Raji, 2026-10-31)")
    import threading
    reg = vide()
    lu, lus = threading.Event(), []
    def lire(d):
        lus.append(d)
        lu.set()
        return {"shopify": False, "nb": 2, "titres": ["miroir rond", "miroir ovale"]}
    pendant = []
    class BaseLente(FauxClient):
        def __call__(self, sous_commande, elements):
            if sous_commande == "suggestions" and "sybille accessoires" in elements:
                pendant.append(lu.wait(2))  # la base est cherchée sur Google : le plan du mot doit se lire en même temps
            return super().__call__(sous_commande, elements)
    try:
        ps.collecte(reg, ["miroir"], 1, J, BaseLente(), lambda i, j: [LIGNE_BASE_AR9], lire, sans_pause)
        check("arrêt pour tri", False)
    except ps.TriAttendu:
        pass
    check("plan du mot lu pendant la recherche de la base", pendant == [True], pendant)
    check("plan gardé pour le tri, lu une seule fois", reg.get("plans", {}).get("beaumiroir.fr", {}).get("nb") == 2 and lus == ["beaumiroir.fr"],
          (reg.get("plans"), lus))
    reg = vide()
    lu.clear()
    class FreineLaBase(FauxClient):
        def __call__(self, sous_commande, elements):
            if sous_commande == "suggestions" and "sybille accessoires" in elements:
                lu.wait(2)
                raise ps.Frein([])
            return super().__call__(sous_commande, elements)
    try:
        ps.collecte(reg, ["miroir"], 1, J, FreineLaBase(), lambda i, j: [LIGNE_BASE_AR9], lire, sans_pause)
        check("frein de Google pendant la base -> Frein", False)
    except ps.Frein:
        check("frein de Google : les plans déjà lus sont gardés", "beaumiroir.fr" in reg.get("plans", {}), reg.get("plans"))
    check("frein de Google : la lecture d'avance s'arrête avec la passe (pas deux lecteurs Shopify pendant l'attente)",
          not any(f.name == "lecteur-plans" and f.is_alive() for f in threading.enumerate()))
    reg = vide()
    reg["a_controler"] = ["deja.fr"]
    lus.clear()
    try:
        ps.collecte(reg, [], 0, J, FauxClient(), None, lire, sans_pause)
    except ps.TriAttendu:
        pass
    check("reprise : les domaines déjà en file sont lus aussi", lus == ["deja.fr"], lus)


def test_plans_frein_shopify():
    print("frein de Shopify pendant les plans : les autres sites de tous les lots sont lus quand même (passe 8, 2026-10-31)")
    reg = vide()
    autres = [f"a{i}.fr" for i in range(1000)]
    essais = []
    def lire(d):
        if d.startswith("s"):
            essais.append(d)
            raise ps.catalogue.Frein(d)
        return {"shopify": False, "nb": 1, "titres": [d]}
    heb = lambda d: "shopify" if d.startswith("s") else "autre"
    boutiques = [f"s{i}.fr" for i in range(ps.PLANS_SANS_ATTENTE + 1)]
    ps._plans(reg, boutiques + autres, lire, sans_pause, lambda r: None, heb)
    plans = reg.get("plans", {})
    check("tous les autres sites lus malgré le frein", all(d in plans for d in autres), sum(d in plans for d in autres))
    check("boutiques Shopify freinées : pas de plan", not any(d in plans for d in boutiques), [d for d in boutiques if d in plans])
    check("Shopify retenté une fois par tour, pas plus", essais == ["s0.fr"] * 3, essais)


def test_plans_attente_entre_tours():
    print("frein de Shopify qui dure, beaucoup de boutiques restantes : 30 min d'attente entre deux tours, aucune après le dernier")
    reg = vide()
    attentes = []
    def lire(d):
        raise ps.catalogue.Frein(d)
    boutiques = [f"s{i}.fr" for i in range(ps.PLANS_SANS_ATTENTE + 1)]
    ps._plans(reg, boutiques, lire, attentes.append, lambda r: None, lambda d: "shopify")
    check("deux attentes pour trois tours", attentes == [ps.PAUSE_FREIN] * 2, attentes)


def test_plans_peu_de_boutiques_sans_attente():
    # Passe 10, 2026-11-01 : 19 boutiques restaient, Shopify a freiné, la passe a attendu 2 x 30 min pour en lire 18.
    # Gardées sans plan, elles coûtent quelques appels Transparency ; le catalogue se lit au jugement.
    print("frein de Shopify avec 19 boutiques restantes : aucune attente, elles vont au tri sans plan")
    reg = vide()
    attentes = []
    boutiques = [f"s{i}.fr" for i in range(19)]
    def lire(d):
        raise ps.catalogue.Frein(d)
    ps._plans(reg, boutiques, lire, attentes.append, lambda r: None, lambda d: "shopify")
    check("aucune attente de 30 min", attentes == [], attentes)
    check("boutiques laissées sans plan", not any(d in reg.get("plans", {}) for d in boutiques), reg.get("plans"))


def test_plan_ecarte_oublie():
    print("domaine écarté au tri : son plan est oublié")
    reg = vide()
    try:
        ps.collecte(reg, ["miroir"], 0, J, FauxClient(), None, faux_catalogue, sans_pause)
    except ps.TriAttendu:
        pass
    ps.trier(reg, ["beaumiroir.fr"])
    check("plan oublié", reg.get("plans") == {}, reg.get("plans"))


def test_tri_garde():
    print("domaine gardé au tri : contrôlé, sans second tri")
    reg = vide()
    try:
        ps.collecte(reg, ["miroir"], 0, J, FauxClient(), None, faux_catalogue, sans_pause)
    except ps.TriAttendu:
        pass
    check("bilan : un gardé", ps.trier(reg, []) == (1, 0, []))
    client = FauxClient()
    sites = ps.collecte(reg, ["miroir"], 0, J, client, None, faux_catalogue, sans_pause)
    check("gardé -> contrôlé", [s["domaine"] for s in sites] == ["beaumiroir.fr"] and client.appels == ["controle"], client.appels)


def test_source_base():
    print("collecte, source base publique")
    reg = vide()
    client = FauxClient()
    sites = ps.collecte(reg, [], 1, J, client, lambda i, j: [LIGNE_BASE_AR9, LIGNE_BASE_AR10], faux_catalogue, sans_pause)
    check("un seul appel « suggestions » et un seul « paires » par fichier", client.appels == ["suggestions", "paires"], client.appels)
    check("domaine trouvé et validé", [s["domaine"] for s in sites] == ["petitemendigote.fr"] and sites[0]["preuve"]["annonceur"] == "AR9", sites)
    check("fichier noté lu", reg["fichiers_base"] == [0])
    check("annonceur noté avec son domaine", reg["annonceurs"]["AR9"]["domaine"] == "petitemendigote.fr")
    check("annonceur sans site noté « introuvable »", reg["annonceurs"]["AR10"]["domaine"] is None)


def test_pendant_frein():
    print("pendant un frein : le travail sans Transparency avance")
    reg = vide()
    rg.noter_verification(reg, "beaumiroir.fr", True, {"lien": "L", "debut": "2026-07-23", "fin": "2026-10-27"}, J)
    lus = []
    def lire_fichier(i, j):
        lus.append(i)
        return [LIGNE_BASE_AR9, LIGNE_BASE_AR10]
    ps.pendant_frein(reg, 2, J, lire_fichier, faux_catalogue, sans_pause)
    check("fichiers de base lus d'avance", lus == [0, 1] and sorted(reg["base_lue"]) == ["0", "1"], (lus, reg.get("base_lue")))
    check("pas encore notés lus : leurs domaines restent à trouver", reg["fichiers_base"] == [])
    check("catalogue du site validé lu", "catalogue" in reg["domaines"]["beaumiroir.fr"])
    ps.pendant_frein(reg, 2, J, lire_fichier, faux_catalogue, sans_pause)
    check("un second frein ne lit pas plus de fichiers que la passe n'en demande", lus == [0, 1], lus)
    client = FauxClient()
    def interdit(i, j):
        raise AssertionError(f"fichier {i} relu")
    sites = ps.collecte(reg, [], 2, J, client, interdit, faux_catalogue, sans_pause)
    check("reprise : domaines trouvés depuis les fichiers lus d'avance, sans les relire",
          [s["domaine"] for s in sites] == ["beaumiroir.fr", "petitemendigote.fr"], [s["domaine"] for s in sites])
    check("reprise : un annonceur présent dans deux fichiers cherché une seule fois", client.appels == ["suggestions", "paires"], client.appels)
    check("reprise : fichiers notés lus, file vidée", reg["fichiers_base"] == [0, 1] and reg["base_lue"] == {}, (reg["fichiers_base"], reg["base_lue"]))


def test_illisible():
    print("réponse illisible")
    reg = vide()
    try:
        collecte_triee(reg, ["miroir"], 0, FauxClient(illisible_au="controle"))
        check("illisible -> exception", False)
    except ps.Illisible:
        check("illisible -> exception", True)
    check("illisible : rien marqué non validé", reg["domaines"] == {})


def test_decisions_retenues():
    print("décisions retenues")
    reg = vide()
    preuve = {"lien": "L", "debut": "2026-07-23", "fin": "2026-10-27", "aff_min": 30000, "aff_max": 40000, "annonceur": "AR1"}
    for d in ("garde.fr", "ecarte.fr", "neuf.fr"):
        rg.noter_verification(reg, d, True, preuve, J)
    ps.noter_decisions(reg, [{"domaine": "garde.fr", "garde": True, "niche": "n", "vendeur": "v"},
                             {"domaine": "ecarte.fr", "garde": False, "niche": "", "vendeur": "", "raison": "marque"}], 1)
    check("décision notée sur le site écarté", reg["domaines"]["ecarte.fr"]["decision"] == {"garde": False, "raison": "marque", "passe": 1})
    check("un site jugé ne revient pas en candidat", [c["domaine"] for c in ps.candidats(reg)] == ["neuf.fr"], ps.candidats(reg))


def test_sites_pour_note():
    print("sites_pour_note")
    reg = vide()
    preuve = {"lien": "L", "debut": "2026-07-23", "fin": "2026-10-27", "aff_min": 1, "aff_max": 2, "annonceur": "AR1"}
    for d in ("beaumiroir.fr", "casemira.com", "x.fr"):
        rg.noter_verification(reg, d, True, preuve, J)
    rg.noter_rendu(reg, ["beaumiroir.fr"], 0, J)
    decisions = [{"domaine": "beaumiroir.fr", "garde": True, "niche": "miroirs", "vendeur": "W"},
                 {"domaine": "casemira.com", "garde": True, "niche": "tapis", "vendeur": "RaphCorp"},
                 {"domaine": "x.fr", "garde": False, "niche": "x", "vendeur": "X", "raison": "marque"}]
    sites = ps.sites_pour_note(reg, decisions)
    check("seuls les gardés", sorted(s["domaine"] for s in sites) == ["beaumiroir.fr", "casemira.com"])
    vu = {s["domaine"]: s["deja_vu"] for s in sites}
    check("déjà vu = déjà rendu avant la passe", vu == {"beaumiroir.fr": True, "casemira.com": False}, vu)
    check("preuve recopiée", sites[0]["lien"] == "L" and sites[0]["aff_max"] == 2)
    rg.noter_verification(reg, "casemira.com", False, None, J)
    check("gardé mais plus validé -> pas rendu", [s["domaine"] for s in ps.sites_pour_note(reg, decisions)] == ["beaumiroir.fr"])


def test_cli_note_ecrit_la_page():
    print("cli note : la note et la page de liens")
    dossier = Path(tempfile.mkdtemp())
    reg_p, dec_p = dossier / "registre.json", dossier / "decisions.json"
    reg = rg.charger(reg_p)
    preuve = {"lien": "https://adstransparency.google.com/advertiser/AR1/creative/CR1?region=FR", "debut": "2026-07-23", "fin": "2026-10-27",
              "aff_min": 30000, "aff_max": 35000, "annonceur": "AR1"}
    rg.noter_verification(reg, "beaumiroir.fr", True, preuve, date.today())
    rg.sauver(reg, reg_p)
    dec_p.write_text(json.dumps([{"domaine": "beaumiroir.fr", "garde": True, "niche": "miroirs", "vendeur": "W"}]), encoding="utf-8")
    with contextlib.redirect_stdout(io.StringIO()) as sortie:
        code = ps.main(["note", "--decisions", str(dec_p), "--registre", str(reg_p), "--sortie", str(dossier)])
    passe = rg.charger(reg_p)["derniere_passe"]
    page = dossier / note.nom_page(passe, date.today())
    check("sortie 0", code == 0, code)
    check("note écrite", (dossier / note.nom_fichier(passe, date.today())).exists())
    check("page de liens écrite à côté", page.exists() and "beaumiroir.fr" in page.read_text(encoding="utf-8"))
    check("chemin de la page affiché", str(page) in sortie.getvalue(), sortie.getvalue())


def test_cli_note_rattrapage():
    print("cli note --rattrapage : passe de rattrapage, sans toucher au numéro des passes")
    dossier = Path(tempfile.mkdtemp())
    reg_p, dec_p = dossier / "registre.json", dossier / "decisions.json"
    reg = rg.charger(reg_p)
    reg["derniere_passe"] = 4
    preuve = {"lien": "https://adstransparency.google.com/advertiser/AR1/creative/CR1?region=FR", "debut": "2026-07-23", "fin": "2026-10-27",
              "aff_min": 30000, "aff_max": 35000, "annonceur": "AR1"}
    rg.noter_verification(reg, "beaumiroir.fr", True, preuve, date.today())
    rg.sauver(reg, reg_p)
    dec_p.write_text(json.dumps([{"domaine": "beaumiroir.fr", "garde": True, "niche": "miroirs", "vendeur": "W"}]), encoding="utf-8")
    with contextlib.redirect_stdout(io.StringIO()):
        code = ps.main(["note", "--rattrapage", "--decisions", str(dec_p), "--registre", str(reg_p), "--sortie", str(dossier)])
    reg = rg.charger(reg_p)
    fichier = dossier / f"{date.today().isoformat()} — Chasse sites de niche FR (passe de rattrapage).md"
    check("sortie 0", code == 0, code)
    check("note « passe de rattrapage »", fichier.exists() and "passe de rattrapage" in fichier.read_text(encoding="utf-8"), list(dossier.iterdir()))
    check("numéro des passes inchangé", reg["derniere_passe"] == 4, reg["derniere_passe"])
    entree = reg["domaines"]["beaumiroir.fr"]
    check("rendu et décision notés « rattrapage »", entree.get("passe") == "rattrapage" and entree["decision"]["passe"] == "rattrapage", entree)
    rg.noter_verification(reg, "deuxmiroirs.fr", True, preuve, date.today())
    rg.sauver(reg, reg_p)
    dec_p.write_text(json.dumps([{"domaine": "deuxmiroirs.fr", "garde": True, "niche": "miroirs", "vendeur": "X"}]), encoding="utf-8")
    with contextlib.redirect_stdout(io.StringIO()):
        code = ps.main(["note", "--rattrapage", "2", "--decisions", str(dec_p), "--registre", str(reg_p), "--sortie", str(dossier)])
    partie = dossier / f"{date.today().isoformat()} — Chasse sites de niche FR (passe de rattrapage, partie 2).md"
    check("partie 2 : sa propre note, la première n'est pas écrasée", code == 0 and partie.exists() and fichier.exists()
          and "beaumiroir.fr" in fichier.read_text(encoding="utf-8") and "deuxmiroirs.fr" in partie.read_text(encoding="utf-8"),
          list(dossier.iterdir()))


STUB = """const [code, attente] = [process.argv[3], +(process.argv[4] || 0)];
if (attente) await new Promise(r => setTimeout(r, attente));
process.stdout.write(JSON.stringify({mot: 'fait'}) + '\\n');
if (code !== '0') process.stdout.write(JSON.stringify({arret: 'x'}) + '\\n');
process.exitCode = +code;
"""


def test_client_node():
    print("client_node")
    stub = Path(tempfile.mkdtemp()) / "stub.mjs"
    stub.write_text(STUB, encoding="utf-8")
    check("sortie 0 -> résultats", ps.client_node("suggestions", ["0"], script=stub) == [{"mot": "fait"}])
    for code, classe in (("3", ps.Frein), ("4", ps.Illisible)):
        try:
            ps.client_node("suggestions", [code], script=stub)
            check(f"sortie {code} -> {classe.__name__}", False)
        except classe as e:
            check(f"sortie {code} -> {classe.__name__}, résultat partiel gardé", e.partiels == [{"mot": "fait"}], e.partiels)
    try:
        ps.client_node("suggestions", ["1"], script=stub)
        check("sortie 1 -> RuntimeError", False)
    except RuntimeError:
        check("sortie 1 -> RuntimeError", True)
    stub_u2028 = Path(tempfile.mkdtemp()) / "u2028.mjs"
    stub_u2028.write_text("process.stdout.write(JSON.stringify({mot: 'massage', annonceurs: ['MASSAGES TIME LLC\\u2028']}) + '\\n');", encoding="utf-8")
    obtenu = ps.client_node("suggestions", ["massage"], script=stub_u2028)
    check("nom d'annonceur avec U+2028 : la ligne JSON reste entière", obtenu == [{"mot": "massage", "annonceurs": ["MASSAGES TIME LLC\u2028"]}], obtenu)
    try:
        ps.client_node("suggestions", ["0", "3000"], script=stub, delai=1)
        check("délai dépassé -> Frein", False)
    except ps.Frein:
        check("délai dépassé -> Frein", True)


def test_client_paralleles():
    print("deux Chrome ensemble")
    import time as horloge
    lots = []
    def faux(sous_commande, part):
        lots.append(list(part))
        return [{"mot": m} for m in part]
    obtenu = ps.client_paralleles("suggestions", list("abcde"), chromes=2, client=faux, pause=lambda s: None)
    check("deux Chrome : le lot est coupé en deux moitiés qui se suivent", sorted(lots) == [["a", "b", "c"], ["d", "e"]], lots)
    check("deux Chrome : les résultats gardent l'ordre du lot", obtenu == [{"mot": m} for m in "abcde"], obtenu)
    lots.clear()
    ps.client_paralleles("suggestions", ["a"], chromes=2, client=faux, pause=lambda s: None)
    check("un seul élément : un seul Chrome", lots == [["a"]], lots)
    pauses = []
    ps.client_paralleles("suggestions", ["a", "b"], chromes=2, client=faux, pause=pauses.append)
    check("le second Chrome part 7,5 s après le premier : Google voit un appel toutes les 7,5 s", pauses == [7.5], pauses)
    def lent(sous_commande, part):
        horloge.sleep(0.4)
        return [{"mot": m} for m in part]
    debut = horloge.time()
    ps.client_paralleles("suggestions", ["a", "b"], chromes=2, client=lent, pause=lambda s: None)
    check("les deux Chrome travaillent en même temps", horloge.time() - debut < 0.7, horloge.time() - debut)
    def freine_la_fin(sous_commande, part):
        if "d" in part:
            raise ps.Frein([{"mot": "d"}])
        return [{"mot": m} for m in part]
    try:
        ps.client_paralleles("suggestions", list("abcde"), chromes=2, client=freine_la_fin, pause=lambda s: None)
        check("frein sur une moitié -> Frein", False)
    except ps.Frein as e:
        check("frein sur une moitié -> Frein, avec les résultats des deux moitiés", e.partiels == [{"mot": m} for m in "abcd"], e.partiels)
    def frein_et_illisible(sous_commande, part):
        if "a" in part:
            raise ps.Frein([{"mot": "a"}])
        raise ps.Illisible([{"mot": "c"}])
    try:
        ps.client_paralleles("suggestions", list("abcd"), chromes=2, client=frein_et_illisible, pause=lambda s: None)
        check("frein et réponse illisible -> Illisible", False)
    except ps.Illisible as e:
        check("frein et réponse illisible -> Illisible, résultats partiels gardés", e.partiels == [{"mot": "a"}, {"mot": "c"}], e.partiels)
    def plante(sous_commande, part):
        if "c" in part:
            raise RuntimeError("panne")
        return [{"mot": m} for m in part]
    try:
        ps.client_paralleles("suggestions", list("abcd"), chromes=2, client=plante, pause=lambda s: None)
        check("erreur inattendue -> remontée telle quelle", False)
    except RuntimeError as e:
        check("erreur inattendue -> remontée telle quelle", str(e) == "panne", e)


def test_client_paralleles_quatre_chrome():
    # Raji, 2026-11-01 : quatre Chrome à l'essai. Chacun garde ses 15 s ; les départs s'étalent sur ces 15 s.
    print("quatre Chrome ensemble")
    lots, pauses = [], []
    def faux(sous_commande, part):
        lots.append(list(part))
        return [{"mot": m} for m in part]
    obtenu = ps.client_paralleles("suggestions", list("abcdefgh"), chromes=4, client=faux, pause=pauses.append)
    check("quatre Chrome : le lot est coupé en quatre parts", sorted(lots) == [["a", "b"], ["c", "d"], ["e", "f"], ["g", "h"]], lots)
    check("quatre Chrome : les résultats gardent l'ordre du lot", obtenu == [{"mot": m} for m in "abcdefgh"], obtenu)
    check("quatre Chrome : un départ toutes les 3,75 s", pauses == [3.75] * 3, pauses)


def test_client_paralleles_six_chrome():
    # Raji, 2026-11-01 au soir : six Chrome, un départ toutes les 2,5 s.
    print("six Chrome ensemble")
    lots, pauses = [], []
    def faux(sous_commande, part):
        lots.append(list(part))
        return [{"mot": m} for m in part]
    ps.client_paralleles("suggestions", list("abcdefghijkl"), chromes=6, client=faux, pause=pauses.append)
    check("six Chrome : le lot est coupé en six parts", len(lots) == 6 and sorted(sum(lots, [])) == list("abcdefghijkl"), lots)
    check("six Chrome : un départ toutes les 2,5 s", pauses == [2.5] * 5, pauses)


def test_lots_suivent_les_chromes():
    # Raji, 2026-11-01 : onze Chrome. Un lot de 20 ne donnerait que deux appels à chaque Chrome, après son lancement :
    # chaque Chrome reçoit cinq mots ou cinq domaines par lot.
    print("taille des lots : cinq par Chrome")
    avant = ps.CHROMES
    try:
        ps.CHROMES = 2
        check("deux Chrome : lots de 20", ps.taille_lot() == 20, ps.taille_lot())
        ps.CHROMES = 11
        check("onze Chrome : lots de 55", ps.taille_lot() == 55, ps.taille_lot())
        reg = vide()
        doms = [f"d{i}.fr" for i in range(60)]
        reg["a_controler"] = list(doms)
        reg.setdefault("tri", {}).update({d: "gardé" for d in doms})
        tailles = []
        base = FauxClient()
        def client(sous_commande, elements):
            tailles.append((sous_commande, len(elements)))
            return base(sous_commande, elements)
        ps.collecte(reg, [], 0, J, client, None, faux_catalogue, sans_pause)
        check("contrôle des pubs par lots de 55 avec onze Chrome", tailles == [("controle", 55), ("controle", 5)], tailles)
        tailles.clear()
        try:
            ps.collecte(vide(), [f"mot{i}" for i in range(60)], 0, J, client, None, faux_catalogue, sans_pause)
        except ps.TriAttendu:
            pass
        check("mots cherchés par lots de 55 avec onze Chrome", tailles == [("suggestions", 55), ("suggestions", 5)], tailles)
    finally:
        ps.CHROMES = avant


def test_vingt_chrome_et_nettoyage():
    # Raji, 2026-11-02 : vingt Chrome, « nettoie-les à chaque fois pour pas qu'il surcharge mon PC ».
    print("vingt Chrome, mémoire surveillée, Chrome orphelins nettoyés")
    check("vingt Chrome par défaut", ps.CHROMES == 20, ps.CHROMES)
    check("lots de 100 à vingt Chrome", ps.taille_lot() == 100, ps.taille_lot())
    lots = []
    def faux(sous_commande, part):
        lots.append(list(part))
        return [{"mot": m} for m in part]
    ps.client_paralleles("suggestions", [f"m{i}" for i in range(40)], chromes=20, client=faux, pause=lambda s: None,
                         memoire_libre=lambda: 10)
    check("mémoire libre sous 15 % : moitié moins de Chrome", len(lots) == 10, len(lots))
    lots.clear()
    ps.client_paralleles("suggestions", [f"m{i}" for i in range(40)], chromes=20, client=faux, pause=lambda s: None,
                         memoire_libre=lambda: 30)
    check("mémoire suffisante : tous les Chrome", len(lots) == 20, len(lots))
    nettoyages = []
    ps.client_paralleles("suggestions", ["a", "b"], chromes=2, client=faux, pause=lambda s: None, nettoyer=lambda: nettoyages.append(1))
    check("nettoyage après chaque lot", nettoyages == [1], nettoyages)
    profil = "/tmp/playwright_chromiumdev_profile-"
    processus = [
        (101, 1, f"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome --headless --user-data-dir={profil}orphelin --remote-debugging-pipe"),
        (102, 500, f"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome --headless --user-data-dir={profil}vivant --remote-debugging-pipe"),
        (103, 1, "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome --profile-directory=Profile 2"),
        (104, 1, "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome --remote-debugging-port=9444 --user-data-dir=/Users/redle/pw-google-profile"),
    ]
    tues, supprimes = [], []
    n = ps.nettoyer_chrome_orphelins(lister=lambda: processus, tuer=tues.append,
                                     profils=lambda: [f"{profil}orphelin", f"{profil}vivant", f"{profil}ancien"], supprimer=supprimes.append)
    check("seul le Chrome de la chasse sans parent est tué", tues == [101] and n == 1, tues)
    check("profils temporaires sans Chrome vivant supprimés", sorted(supprimes) == [f"{profil}ancien", f"{profil}orphelin"], supprimes)
    check("mémoire libre lue sur la sortie de memory_pressure", ps.lire_memoire_libre("System-wide memory free percentage: 27%") == 27)
    check("sortie illisible : pas de chiffre", ps.lire_memoire_libre("rien") is None)


def test_client_paralleles_lit_chromes_a_l_appel():
    print("le nombre de Chrome se lit à chaque lot")
    lots = []
    def faux(sous_commande, part):
        lots.append(list(part))
        return [{"mot": m} for m in part]
    avant = ps.CHROMES
    ps.CHROMES = 3
    try:
        ps.client_paralleles("suggestions", list("abcdef"), client=faux, pause=lambda s: None)
    finally:
        ps.CHROMES = avant
    check("CHROMES changé en cours de passe : pris au lot suivant", len(lots) == 3, lots)


def test_cli_frein_repasse_a_deux_chrome():
    # Raji, 2026-11-01 : « si ça marche pas, tu repasses » à deux Chrome.
    print("CLI : au premier frein, la passe repasse à deux Chrome")
    vus = []
    def freine_une_fois(reg, *a, **k):
        vus.append(ps.CHROMES)
        if len(vus) == 1:
            raise ps.Frein([])
        return []
    avant = ps.CHROMES
    ps.CHROMES = 4
    try:
        code, _, _ = _collecte_cli(freine_une_fois)
    finally:
        ps.CHROMES = avant
    check("premier essai à quatre Chrome, reprise à deux", code == 0 and vus == [4, 2], (code, vus))


def test_cli_deux_chrome():
    print("CLI : la passe appelle Google avec deux Chrome")
    clients = []
    def note_le_client(reg, mots, n, aujourdhui, client, *a, **k):
        clients.append(client)
        return []
    code, _, _ = _collecte_cli(note_le_client)
    check("collecte : client de la passe surveillé", code == 0 and clients == [ps.client_surveille], clients)


def test_cli():
    print("CLI")
    import os
    dossier = Path(tempfile.mkdtemp())
    reg_p, mots_p = dossier / "registre.json", dossier / "mots.txt"
    mots_p.write_text("miroir\n", encoding="utf-8")
    reg_p.with_suffix(".verrou").write_text(str(os.getpid()), encoding="utf-8")
    code = ps.main(["collecte", "--mots", str(mots_p), "--fichiers-base", "0", "--dossier", str(dossier / "p"), "--registre", str(reg_p)])
    check("une passe tourne déjà -> sortie 5", code == 5, code)
    reg_p.with_suffix(".verrou").unlink()
    vraie = ps.collecte
    def plante(*a, **k):
        raise RuntimeError("coupure réseau")
    ps.collecte = plante
    try:
        code = ps.main(["collecte", "--mots", str(mots_p), "--fichiers-base", "0", "--dossier", str(dossier / "p"), "--registre", str(reg_p)])
    finally:
        ps.collecte = vraie
    check("erreur inattendue -> sortie 1", code == 1, code)
    check("erreur inattendue -> candidats.json écrit quand même", (dossier / "p" / "candidats.json").exists())
    check("verrou libéré", not reg_p.with_suffix(".verrou").exists())


def test_dormir_mural():
    print("attente sur l'horloge murale")
    horloge, pauses = [0.0], []
    def pause(secondes):
        pauses.append(secondes)
        horloge[0] += secondes
    ps.dormir_mural(65, maintenant=lambda: horloge[0], pause=pause)
    check("attente découpée en tranches de 30 s au plus", pauses == [30, 30, 5], pauses)
    horloge, pauses = [0.0], []
    def mac_endormi(secondes):
        pauses.append(secondes)
        horloge[0] += 6 * 3600  # capot fermé : l'horloge murale avance de 6 h pendant la tranche
    ps.dormir_mural(1800, maintenant=lambda: horloge[0], pause=mac_endormi)
    check("réveil du Mac : une attente déjà écoulée s'arrête aussitôt", pauses == [30], pauses)
    # Passe 10, 2026-10-31 vers 23 h 50 : l'horloge a passé la fin entre deux lectures, time.sleep a reçu une durée négative
    # (« sleep length must be non-negative ») et la passe s'est arrêtée juste avant le tri.
    lectures, pauses = iter([0.0, 9.9999, 10.0001, 10.0002]), []
    def stricte(secondes):
        if secondes < 0:
            raise ValueError("sleep length must be non-negative")
        pauses.append(secondes)
    try:
        ps.dormir_mural(10, maintenant=lambda: next(lectures), pause=stricte)
        sans_erreur = True
    except ValueError:
        sans_erreur = False
    check("fin d'attente : jamais de pause négative, même si l'horloge passe la fin entre deux lectures", sans_erreur, pauses)


def _collecte_cli(collecte_factice, fichiers_base=0, travail_qui_plante=False):
    dossier = Path(tempfile.mkdtemp())
    mots_p = dossier / "mots.txt"
    mots_p.write_text("miroir\n", encoding="utf-8")
    attentes, travaux = [], []
    vraie, vraie_attente, vrai_travail = ps.collecte, ps.dormir_mural, ps.pendant_frein
    ps.collecte, ps.dormir_mural = collecte_factice, attentes.append
    def travail(reg, n_fichiers, *a, **k):
        travaux.append(n_fichiers)
        if travail_qui_plante:
            raise OSError("réseau coupé")
    ps.pendant_frein = travail
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            code = ps.main(["collecte", "--mots", str(mots_p), "--fichiers-base", str(fichiers_base), "--dossier", str(dossier / "p"),
                            "--registre", str(dossier / "registre.json")])
    finally:
        ps.collecte, ps.dormir_mural, ps.pendant_frein = vraie, vraie_attente, vrai_travail
    return code, attentes, travaux


def test_cli_frein_attend_puis_reprend():
    print("CLI : un frein fait attendre la passe, qui reprend seule")
    essais = []
    def freine_deux_fois(reg, *a, **k):
        essais.append(1)
        if len(essais) <= 2:
            raise ps.Frein([])
        return []
    code, attentes, travaux = _collecte_cli(freine_deux_fois)
    check("frein : la passe reprend seule et finit (sortie 0)", code == 0 and len(essais) == 3, (code, len(essais)))
    check("frein : 30 min sur l'horloge murale avant chaque reprise", attentes == [1800, 1800], attentes)
    check("frein : le travail sans Transparency avance pendant chaque attente", len(travaux) == 2, travaux)
    essais.clear()
    def freine_toujours(reg, *a, **k):
        essais.append(1)
        raise ps.Frein([])
    code, attentes, _ = _collecte_cli(freine_toujours)
    check("frein qui dure 12 h : sortie 3", code == 3 and len(essais) == 25 and len(attentes) == 24, (code, len(essais), len(attentes)))
    demandes = []
    def lit_30_fichiers_puis_freine(reg, mots, n_fichiers, *a, **k):
        demandes.append(n_fichiers)
        if len(demandes) == 1:
            reg.setdefault("fichiers_base", []).extend(range(30))
            raise ps.Frein([])
        return []
    _, _, travaux = _collecte_cli(lit_30_fichiers_puis_freine, fichiers_base=50)
    check("reprise après frein : lit seulement les fichiers de base qui manquent", demandes == [50, 20], demandes)
    check("pendant le frein : lit d'avance les fichiers de base qui manquent", travaux == [20], travaux)
    essais.clear()
    code, attentes, travaux = _collecte_cli(freine_deux_fois, travail_qui_plante=True)
    check("travail sans Transparency en panne : la passe attend quand même puis reprend",
          code == 0 and len(essais) == 3 and attentes == [1800, 1800], (code, len(essais), attentes))


def test_cli_tri():
    print("CLI : arrêt pour tri (sortie 6), puis commande tri")
    import os
    dossier = Path(tempfile.mkdtemp())
    reg_p, mots_p = dossier / "registre.json", dossier / "mots.txt"
    mots_p.write_text("miroir\n", encoding="utf-8")
    vraie = ps.collecte
    def tri_attendu(reg, *a, **k):
        reg.setdefault("a_controler", []).extend(["a.fr", "b.fr"])
        reg["plans"] = {"a.fr": {"shopify": False, "nb": 2, "titres": ["miroir rond", "miroir ovale"]},
                        "b.fr": {"shopify": False, "nb": 0, "titres": [], "titre": "Miroirs | B", "erreur": "sans-plan"}}
        raise ps.TriAttendu(["a.fr", "b.fr"])
    ps.collecte = tri_attendu
    try:
        code = ps.main(["collecte", "--mots", str(mots_p), "--fichiers-base", "0", "--dossier", str(dossier / "p"), "--registre", str(reg_p)])
    finally:
        ps.collecte = vraie
    check("tri attendu -> sortie 6", code == 6, code)
    a_trier = dossier / "p" / "a_trier.txt"
    check("a_trier.txt : un domaine par ligne, avec les produits de son plan",
          a_trier.exists() and a_trier.read_text(encoding="utf-8") == "a.fr | 2 produits : miroir rond · miroir ovale\nb.fr | sans plan : Miroirs | B\n",
          a_trier.read_text(encoding="utf-8") if a_trier.exists() else None)
    ecarter = dossier / "ecarter.txt"
    ecarter.write_text("b.fr\n", encoding="utf-8")
    reg_p.with_suffix(".verrou").write_text(str(os.getpid()), encoding="utf-8")
    code = ps.main(["tri", "--ecarter", str(ecarter), "--registre", str(reg_p)])
    check("tri pendant une passe qui tourne -> sortie 5", code == 5, code)
    reg_p.with_suffix(".verrou").unlink()
    code = ps.main(["tri", "--ecarter", str(ecarter), "--registre", str(reg_p)])
    reg = rg.charger(reg_p)
    check("tri -> sortie 0", code == 0, code)
    check("tri noté dans le registre", reg.get("tri") == {"a.fr": "gardé", "b.fr": "écarté"} and reg.get("a_controler") == ["a.fr"],
          (reg.get("tri"), reg.get("a_controler")))


def test_cli_tri_plan_non_lu():
    print("CLI : plan non lu (Shopify freine) -> « sans plan : non lu », compté dans le journal, jamais le nom seul")
    dossier = Path(tempfile.mkdtemp())
    reg_p, mots_p = dossier / "registre.json", dossier / "mots.txt"
    mots_p.write_text("miroir\n", encoding="utf-8")
    vraie = ps.collecte
    def tri_attendu(reg, *a, **k):
        reg.setdefault("a_controler", []).extend(["a.fr", "c.fr"])
        reg["plans"] = {"a.fr": {"shopify": False, "nb": 2, "titres": ["miroir rond", "miroir ovale"]}}
        raise ps.TriAttendu(["a.fr", "c.fr"])
    ps.collecte = tri_attendu
    sortie = io.StringIO()
    try:
        with contextlib.redirect_stdout(sortie):
            code = ps.main(["collecte", "--mots", str(mots_p), "--fichiers-base", "0", "--dossier", str(dossier / "p"), "--registre", str(reg_p)])
    finally:
        ps.collecte = vraie
    texte = (dossier / "p" / "a_trier.txt").read_text(encoding="utf-8")
    check("tri attendu -> sortie 6", code == 6, code)
    check("plan non lu : noté comme tel", texte == "a.fr | 2 produits : miroir rond · miroir ovale\nc.fr | sans plan : non lu\n", texte)
    check("plans non lus comptés dans le journal", "PLANS NON LUS : 1 sur 2" in sortie.getvalue(), sortie.getvalue())


def main():
    test_mots_a_chercher()
    test_dedoublonne()
    test_source_mots()
    test_pluriel_si_limite()
    test_frein_et_reprise()
    test_tri_avant_controle()
    test_etranger_garde()
    test_plans_avant_tri()
    test_plans_lus_pendant_google()
    test_plans_frein_shopify()
    test_plans_attente_entre_tours()
    test_plans_peu_de_boutiques_sans_attente()
    test_plan_ecarte_oublie()
    test_tri_garde()
    test_source_base()
    test_pendant_frein()
    test_illisible()
    test_sites_pour_note()
    test_cli_note_ecrit_la_page()
    test_cli_note_rattrapage()
    test_decisions_retenues()
    test_client_node()
    test_client_paralleles()
    test_client_paralleles_quatre_chrome()
    test_client_paralleles_six_chrome()
    test_lots_suivent_les_chromes()
    test_vingt_chrome_et_nettoyage()
    test_client_paralleles_lit_chromes_a_l_appel()
    test_cli_frein_repasse_a_deux_chrome()
    test_cli_deux_chrome()
    test_cli()
    test_cli_tri()
    test_cli_tri_plan_non_lu()
    test_dormir_mural()
    test_cli_frein_attend_puis_reprend()
    print()
    if FAILED:
        print(f"{len(FAILED)} test(s) en echec : {', '.join(FAILED)}")
        return 1
    print("tous les tests passent")
    return 0


if __name__ == "__main__":
    sys.exit(main())
