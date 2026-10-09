#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Le theme choisit la fenetre du calendrier qui court. Rendu REEL des snippets.

Un apercu de theme ne montre que l'instant present : on ne peut pas y voir une
fenetre passee ni une fenetre a venir. Ici les vrais fichiers de snippets/ sont
rendus par python-liquid avec des fenetres placees autour de maintenant.

Lancer : uv run --no-project --with pytest --with python-liquid python -m pytest test_calendrier_theme.py
Sans python-liquid ce fichier echoue a l'import, et c'est voulu : un test
saute en silence ne protege rien.
"""
import datetime as dt
import pathlib

from liquid import DictLoader, Environment

from offres import offre_par_cle, valeur_metachamp

ICI = pathlib.Path(__file__).parent
BLOC = (
    "{%- capture ch_i -%}{%- render 'ch-offre-index' -%}{%- endcapture -%}{%- assign ch_i = ch_i | strip -%}\n"
    "{%- if ch_i != blank -%}{%- assign ch_i = ch_i | plus: 0 -%}"
    "{%- assign ch_offre = shop.metafields.offre.calendrier.value.fenetres[ch_i] -%}"
    "{%- else -%}{%- assign ch_offre = shop.metafields.offre.courante.value -%}{%- endif -%}"
)
LECTEURS = ["sections/ch-header.liquid", "snippets/ch-minuteur.liquid",
            "snippets/ch-badge-offre.liquid", "snippets/ch-prix-offre.liquid"]


def _date(valeur, fmt):
    """Le filtre date tel que Shopify le rend pour '%s' : la vraie epoque.

    Celui de python-liquid lit une date ISO a decalage avec une heure d'ecart
    (mesure le 2026-10-05 : +3600 s sur une date en +02:00). Shopify, lui, lit
    juste a la minute : prouve le meme jour sur l'apercu, en coupant la fenetre
    en cours 3 minutes avant puis 3 minutes apres l'instant present.
    """
    if valeur == "now":
        instant = dt.datetime.now().astimezone()
    else:
        try:
            instant = dt.datetime.fromisoformat(str(valeur))
        except ValueError:
            return ""  # date absente : Shopify ne rend rien, et « plus: 0 » en fait 0
    return str(int(instant.timestamp())) if fmt == "%s" else instant.strftime(fmt)


def _env():
    sources = {p.stem: p.read_text(encoding="utf-8") for p in (ICI / "snippets").glob("*.liquid")}
    env = Environment(loader=DictLoader(sources))
    env.filters["money_without_currency"] = lambda v: f"{int(v) / 100:.2f}".replace(".", ",")
    env.filters["date"] = _date
    return env


def _rendre(nom, **contexte):
    return _env().get_template(nom).render(**contexte).strip()


def _f(cle, debut_h, fin_h):
    """Une fenetre placee par rapport a maintenant, en heures."""
    maintenant = dt.datetime.now().astimezone().replace(microsecond=0)
    debut = (maintenant + dt.timedelta(hours=debut_h)).isoformat()
    fin = (maintenant + dt.timedelta(hours=fin_h)).isoformat()
    return {**valeur_metachamp(offre_par_cle(cle), fin), "debut": debut}


def _boutique(fenetres=None, courante=None, barre_actif=True):
    offre = {"barre_actif": {"value": barre_actif}}
    if fenetres is not None:
        offre["calendrier"] = {"value": {"fenetres": fenetres}}
    if courante is not None:
        offre["courante"] = {"value": courante}
    return {"metafields": {"offre": offre}}


PASSEE = _f("vingt-des-deux-cents", -96, -48)
EN_COURS = _f("dix-des-cent-vingt", -48, 3)
A_VENIR = _f("vingt-des-deux-cents", 3, 51)


def test_l_indice_est_celui_de_la_fenetre_du_milieu_pas_de_la_premiere():
    assert _rendre("ch-offre-index", shop=_boutique([PASSEE, EN_COURS, A_VENIR])) == "1"


def test_sans_calendrier_l_indice_est_vide():
    assert _rendre("ch-offre-index", shop=_boutique()) == ""


def test_calendrier_epuise_l_indice_est_vide():
    assert _rendre("ch-offre-index", shop=_boutique([PASSEE])) == ""


def test_une_fenetre_a_venir_n_est_pas_encore_rendue():
    assert _rendre("ch-offre-index", shop=_boutique([A_VENIR])) == ""


def test_le_minuteur_porte_la_fin_de_la_fenetre_en_cours():
    html = _rendre("ch-minuteur", shop=_boutique([PASSEE, EN_COURS, A_VENIR]))
    assert f'data-ch-fin="{EN_COURS["fin"]}"' in html
    assert PASSEE["fin"] not in html and A_VENIR["fin"] not in html


def test_le_calendrier_passe_devant_l_offre_posee_a_la_main():
    main = {**valeur_metachamp(offre_par_cle("vingt-des-deux-cents"), A_VENIR["fin"])}
    html = _rendre("ch-minuteur", shop=_boutique([EN_COURS], courante=main))
    assert f'data-ch-fin="{EN_COURS["fin"]}"' in html


def test_calendrier_epuise_le_minuteur_retombe_sur_l_offre_a_la_main_vivante():
    main = {**valeur_metachamp(offre_par_cle("vingt-des-deux-cents"), A_VENIR["fin"])}
    html = _rendre("ch-minuteur", shop=_boutique([PASSEE], courante=main))
    assert f'data-ch-fin="{A_VENIR["fin"]}"' in html


def test_calendrier_et_offre_a_la_main_morts_aucun_minuteur():
    morte = {**valeur_metachamp(offre_par_cle("vingt-des-deux-cents"), PASSEE["fin"])}
    assert _rendre("ch-minuteur", shop=_boutique([PASSEE], courante=morte)) == ""
    assert _rendre("ch-minuteur", shop=_boutique()) == ""


def test_la_pastille_est_celle_de_la_fenetre_en_cours_et_se_laisse_retirer():
    html = _rendre("ch-badge-offre", shop=_boutique([PASSEE, EN_COURS, A_VENIR]),
                   product={"collections": [], "price": 15000})
    assert "10 € DE REMISE" in html and "20 € DE REMISE" not in html
    assert "data-ch-offre" in html


def test_aucune_pastille_quand_rien_ne_court():
    assert _rendre("ch-badge-offre", shop=_boutique([PASSEE]), product={"collections": []}) == ""


# Decision Raji du 2026-10-05 : sous le seuil, le produit seul n'a pas droit a
# la remise. La pastille y dit la condition, pas une remise qu'il n'aura pas.

VINGT = _f("vingt-des-deux-cents", -1, 47)


def _pastille(prix):
    return _rendre("ch-badge-offre", shop=_boutique([VINGT]), product={"collections": [], "price": prix})


def test_sous_le_seuil_la_pastille_dit_la_condition():
    html = _pastille(12900)
    assert ">20 € DÈS 200 €</span>" in html
    assert "20 € DE REMISE" not in html


def test_au_seuil_et_au_dessus_la_pastille_dit_la_remise():
    assert ">20 € DE REMISE</span>" in _pastille(22900)
    assert ">20 € DE REMISE</span>" in _pastille(20000)
    assert ">20 € DÈS 200 €</span>" in _pastille(19900)


def test_une_offre_sans_texte_court_garde_sa_pastille():
    sans = {k: v for k, v in VINGT.items() if k != "bandeau_court"}
    html = _rendre("ch-badge-offre", shop=_boutique([sans]), product={"collections": [], "price": 12900})
    assert ">20 € DE REMISE</span>" in html


def _produit(barre_fin):
    return {"metafields": {"offre": {"barre_fin": {"value": barre_fin}}}}


VARIANTE = {"available": True, "price": 22900}


def test_le_montant_du_barre_vient_de_la_fenetre_en_cours():
    boutique = _boutique([PASSEE, EN_COURS, A_VENIR])
    marque = _produit(EN_COURS["fin"])
    assert _rendre("ch-prix-offre", shop=boutique, product=marque, variant=VARIANTE, partie="montant") == "1000"
    assert _rendre("ch-prix-offre", shop=boutique, product=marque, variant=VARIANTE, partie="eligible") == "1"


def test_un_produit_non_marque_n_a_ni_barre_ni_montant():
    # La rotation ne marque aucun produit : c'est le cas de toutes les fiches.
    boutique = _boutique([PASSEE, EN_COURS, A_VENIR])
    libre = _produit(None)
    assert _rendre("ch-prix-offre", shop=boutique, product=libre, variant=VARIANTE, partie="montant") == ""
    assert _rendre("ch-prix-offre", shop=boutique, product=libre, variant=VARIANTE, partie="eligible") == ""
    prix = _rendre("ch-prix-offre", shop=boutique, product=libre, variant=VARIANTE, partie="prix", taille=21)
    assert "ch-prix-barre" not in prix and "229,00 €" in prix


def test_le_bloc_lecteur_est_le_meme_au_caractere_pres_dans_les_quatre_fichiers():
    for nom in LECTEURS:
        texte = (ICI / nom).read_text(encoding="utf-8")
        assert texte.count(BLOC) == 1, nom
        # Une seule lecture de offre.courante : le repli du bloc.
        assert texte.count("metafields.offre.courante") == 1, nom


def test_les_formules_ne_lisent_plus_l_offre_a_la_main():
    texte = (ICI / "snippets/ch-formules.liquid").read_text(encoding="utf-8")
    assert "metafields.offre.courante" not in texte
    assert "partie: 'montant'" in texte


def test_le_bandeau_retire_l_offre_a_son_echeance():
    texte = (ICI / "sections/ch-header.liquid").read_text(encoding="utf-8")
    assert '<span class="ch-bandeau-msg" data-ch-offre>' in texte
    assert "document.querySelectorAll('[data-ch-offre]')" in texte
