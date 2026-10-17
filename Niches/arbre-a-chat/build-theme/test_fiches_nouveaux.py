# -*- coding: utf-8 -*-
"""Garde de copy des cinq fiches sourcees le 13/10 : hamac de radiateur, hamac de
fenetre, cabane, perchoir mural, arbre a chat cactus 143 cm.

Aucun reseau. Lancable sans pytest (`python3 test_fiches_nouveaux.py`).
"""
import json
import re
import unicodedata
from pathlib import Path

from interdits import interdits_pour_push
import fiches_nouveaux as F

CONTENU = json.loads((Path(__file__).parent / "nouveaux_contenu.json").read_text(encoding="utf-8"))
CLES = ("hamac-radiateur", "hamac-fenetre", "cabane", "perchoir-mural", "arbre-cactus")


def texte_public(cle=None):
    """Tout ce que le site servira : copy, specs, paliers et textes alternatifs."""
    morceaux = []
    for c in ([cle] if cle else CLES):
        morceaux.append(json.dumps(CONTENU[c], ensure_ascii=False))
        p = F.PRODUITS[c]
        morceaux += [p["specs_dimensions"], p["specs_matieres"], p["palier_nom"], p["palier_sous_titre"]]
        morceaux += [alt for _f, alt in F.MEDIAS[c][1]]
    return "\n".join(morceaux)


def sans_accents(s):
    return unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()


def test_les_cinq_produits_sont_la():
    assert set(CONTENU) == set(CLES) == set(F.PRODUITS) == set(F.MEDIAS)


def test_aucun_tiret_cadratin_ni_demi_cadratin():
    t = texte_public()
    assert "\u2014" not in t and "\u2013" not in t


def test_aucun_asterisque():
    assert "*" not in texte_public()


def test_aucune_chaine_interdite():
    t = texte_public()
    assert [m for m in interdits_pour_push() if m in t] == []


def test_aucun_mot_banni_du_brief():
    t = texte_public().lower()
    for m in ("craquer", "coup de cœur", "indispensable", "révolutionnaire", "incontournable",
              "nos amis les bêtes", "xxl", "maine coon", "géant"):
        assert m not in t, m


def test_aucun_aveu_d_ignorance():
    """Ce que le fabricant ne publie pas n'apparait nulle part, meme pour dire qu'il manque."""
    t = texte_public().lower()
    for m in ("non publi", "pas publi", "ne publie pas", "non communiqu", "nous ne savons",
              "à venir", "à confirmer", "mesurez avant", "ce qu'il a<", "inconnu"):
        assert m not in t, m


def test_aucun_delai_ni_origine_ni_promo():
    """Le site gere les delais en jeton ; ni promo, ni urgence, ni barre, ni avis."""
    t = texte_public().lower()
    assert not re.search(r"livr(?!es\b)", t), "livraison"  # « 30 livres » est une charge
    for m in ("expédi", "pologne", "aliexpress", "promo", "%", "barré",
              "stock", "dernier", "dernière", "avis", "étoile", "note "):
        assert m not in t, m
    for mot in ("chine", "vite", "urgent", "limité", "exclusi"):
        assert not re.search(rf"\b{mot}", t), mot
    assert not re.search(r"\b\d+\s*(?:jours?|j|semaines?|heures?|h)\b", t)
    for c in CLES:
        for champ in ("note", "avis", "avis_n", "barre"):
            assert champ not in CONTENU[c], f"{c} : {champ}"


def test_aucune_cote_hors_fiche_fabricant():
    autorisees = {
        "hamac-radiateur": {"46", "30", "25", "6", "8", "5"},
        "hamac-fenetre": {"50", "36", "85", "13,6"},
        "cabane": {"50", "40", "35"},
        "perchoir-mural": {"50", "25", "17"},
        "arbre-cactus": {"143", "55", "45", "30", "25", "51", "41", "10"},
    }
    for c in CLES:
        t = texte_public(c)
        trouvees = set(re.findall(r"(\d+(?:,\d+)?)(?=\s*(?:cm|kg|mm|×))", t))
        trouvees |= set(re.findall(r"×\s*(\d+(?:,\d+)?)", t))
        trouvees |= set(re.findall(r"(\d+(?:,\d+)?) et \d+ cm", t))
        assert trouvees <= autorisees[c], f"{c} : cotes non publiees {trouvees - autorisees[c]}"


def test_un_benefice_tient_sur_une_ligne_mobile():
    """328 px a 16 px : 34 caracteres au plus (nouveaux_bullets.py)."""
    for c in CLES:
        for b in CONTENU[c]["benefices"]:
            assert len(b) <= 34, f"{c} : « {b} » ({len(b)})"


def test_balises_seo():
    for c in CLES:
        p = CONTENU[c]
        assert 40 <= len(p["seo_titre"]) <= 60, f"{c} title {len(p['seo_titre'])}"
        assert 120 <= len(p["seo_description"]) <= 160, f"{c} description {len(p['seo_description'])}"
        assert "chateliers" not in sans_accents(p["seo_titre"]), "le theme ajoute la marque"
        assert "|" not in p["seo_titre"]


def test_une_requete_par_fiche_en_tete_du_title():
    requetes = {
        "hamac-radiateur": ("hamac", "radiateur", "chat"),
        "hamac-fenetre": ("hamac", "fenetre", "chat"),
        "cabane": ("cabane", "chat", "bois"),
        "perchoir-mural": ("perchoir", "chat"),
        "arbre-cactus": ("arbre a chat cactus",),
    }
    for c, mots in requetes.items():
        t = sans_accents(CONTENU[c]["seo_titre"])
        assert t.startswith(mots[0]), c
        for m in mots:
            assert m in t, f"{c} : {m}"


def test_requetes_deja_prises_non_reprises():
    """Tete de collection future et requetes deja tenues par une fiche en ligne."""
    for c in CLES:
        t = sans_accents(CONTENU[c]["seo_titre"])
        if c == "arbre-cactus":
            t = t.replace("arbre a chat cactus", "")
        for prise in ("etagere", "niche pour chat", "hamac chat mural", "hamac mural",
                      "arbre a chat", "griffoir chat", "griffoir cactus"):
            assert prise not in t, f"{c} : {prise}"


def test_handles_sans_accents_et_distincts():
    handles = [CONTENU[c]["handle"] for c in CLES]
    assert len(set(handles)) == len(CLES)
    for h in handles:
        assert re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", h), h


def test_les_fiches_ne_se_paraphrasent_pas():
    for champ in ("titre", "seo_titre", "seo_description", "description", "sku"):
        valeurs = [CONTENU[c][champ] for c in CLES]
        assert len(set(valeurs)) == len(CLES), champ


def test_cinq_bandes_dans_l_ordre_attendu():
    attendu = ["colonnes", "texte_image", "image_texte", "faq", "signature"]
    for c in CLES:
        assert [b["type"] for b in CONTENU[c]["bandes"]] == attendu, c


def test_chaque_image_de_bande_est_dans_le_carrousel_prevu():
    """Une bande pointe un fichier du carrousel ; l'indice se resout depuis MEDIAS."""
    for c in CLES:
        fichiers = [f for f, _a in F.MEDIAS[c][1]]
        for b in CONTENU[c]["bandes"]:
            if "image" in b:
                assert b["image"] in fichiers, f"{c} : {b['image']}"
        for b in F.bandes_resolues(c):
            if "image" in b:
                assert isinstance(b["image"], int) and 0 <= b["image"] < len(fichiers)
                assert "src" not in b


def test_hamac_radiateur_dit_la_charge_de_5_kg():
    c = CONTENU["hamac-radiateur"]
    assert "5 kg" in c["titre"] and "5 kg" in c["seo_titre"]
    assert any("5 kg" in b for b in c["benefices"])
    faq = next(b for b in c["bandes"] if b["type"] == "faq")
    assert any("5 kg" in r and q.startswith("Mon chat pèse") for q, r in faq["questions"])


def test_perchoir_dit_qu_il_est_vendu_seul():
    c = CONTENU["perchoir-mural"]
    assert "vendu seul" in c["titre"]
    assert "vendu seul" in sans_accents(c["description"])
    assert any("Vendu seul" in b for b in c["benefices"])
    faq = next(b for b in c["bandes"] if b["type"] == "faq")
    assert "seul" in faq["questions"][0][1]


def test_prix_et_couts_decides():
    attendus = {"hamac-radiateur": ("20.90", "16.79"), "hamac-fenetre": ("34.90", "27.39"),
                "cabane": ("57.90", "39.56"), "perchoir-mural": ("42.90", "33.79"),
                "arbre-cactus": ("103.90", "67.69")}
    for c, (prix, cout) in attendus.items():
        assert (F.PRODUITS[c]["prix"], F.PRODUITS[c]["cout"]) == (prix, cout), c
        assert float(prix) > float(cout)


def test_skus_et_tags():
    skus = {c: CONTENU[c]["sku"] for c in CLES}
    assert skus["hamac-radiateur"] == "CHAT-N1-HAMAC-RAD"
    assert all(s.startswith(f"CHAT-N{i}-") for i, s in enumerate(skus.values(), 1))
    for c in CLES:
        assert "sourcing-2026-10-13" in F.entree_set(c)["tags"]


def test_entree_reste_en_brouillon_sans_canal():
    """Le script ne publie sur aucun canal et ne cree que du DRAFT."""
    source = (Path(__file__).parent / "fiches_nouveaux.py").read_text(encoding="utf-8")
    assert "publishablePublish" not in source and "productPublish" not in source
    assert '"ACTIVE"' not in source
    for c in CLES:
        e = F.entree_set(c)
        assert e["status"] == "DRAFT"
        assert e["seo"]["title"] and e["seo"]["description"], "le bloc seo s'ecrit en entier"
        assert "compareAtPrice" not in e["variants"][0]


def test_arbre_cactus_ni_bois_ni_marque_ni_charge():
    """Panneau de particules : le mot bois n'apparait pas. Aucune marque fabricant.
    Le hamac 10 kg vient d'Amazon seul, la charge totale n'est pas publiee : aucun kg."""
    t = texte_public("arbre-cactus").lower()
    for m in ("bois", "pawz", "petepela", "kg", "lbs", "livres", "charge", "massif"):
        assert m not in t, m
    assert "panneau de particules" in t and "fausse fourrure" in t
    assert F.PRODUITS["arbre-cactus"]["variante_dsers"] == "AMT0110GN"
    assert F.PRODUITS["arbre-cactus"]["collection"] == "arbres-a-chat"
    assert CONTENU["arbre-cactus"]["sku"] == "CHAT-N5-ARBRE-CACTUS"


def test_collections_seulement_existantes_et_prevues():
    assert F.PRODUITS["perchoir-mural"]["collection"] == "arbres-muraux"
    for c in ("hamac-radiateur", "hamac-fenetre", "cabane"):
        assert F.PRODUITS[c]["collection"] is None and F.PRODUITS[c]["collection_proposee"]


def test_aucun_cout_dans_un_texte_public():
    t = texte_public()
    for c in CLES:
        cout = F.PRODUITS[c]["cout"].replace(".", ",")
        assert cout not in t, f"{c} : cout {cout} dans la copy"


if __name__ == "__main__":
    for nom, f in sorted(globals().items()):
        if nom.startswith("test_"):
            f()
            print(f"ok {nom}")
