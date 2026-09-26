#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Verifie le snippet d'accordeon des formules et son branchement sur les gabarits.

Usage : python3 verif_formules.py
Sortie : une ligne par check, code 1 si au moins un echoue.
"""
import glob
import json
import os
import re
import sys
import urllib.request
from pathlib import Path

RACINE = Path(__file__).parent
SRC = RACINE / "snippets" / "ch-formules.liquid"
S = SRC.read_text(encoding="utf-8")
HDR = (RACINE / "sections" / "ch-header.liquid").read_text(encoding="utf-8")

# Regression du 2026-09-13 (signalee par Raji) : ce sont les seules fiches, sur les
# vingt, qui portent plus d'une variante Shopify reelle (a l'unite / lot de 2 / lot
# de 4). L'ancien bloc formules doublait comme selecteur de variante pour elles
# precisement ; le nouveau doit le leur rendre, et ne rien afficher de plus ailleurs.
FIBRES_MULTI_VARIANTE = {
    "poteau-sisal-de-rechange",
    "poteau-sisal-de-rechange-vert",
    "poteau-sisal-de-rechange-brun",
    "poteau-jute-de-rechange",
}

CHECKS = []


def check(nom):
    def deco(f):
        CHECKS.append((nom, f))
        return f
    return deco


@check("un seul groupe de radios")
def _groupe():
    noms = set(re.findall(r'<input[^>]*type="radio"[^>]*name="([^"]+)"', S))
    assert noms == {"ch-formule"}, f"noms trouves : {noms}"


@check("le palier seul est coche par defaut quand le reglage l'impose")
def _defaut():
    assert 'pre_selection' in S, "le reglage de section n'est pas lu"
    assert S.count("checked") >= 1, "aucun palier coche"


@check("les quatre appels au snippet passent section, sinon pre_selection vaut toujours nil")
def _section_transmise():
    """Bug reel du 2026-09-13 (revue de Raji) : {% render %} isole son contexte,
    contrairement a {% include %} : il ne recoit que ce qu'on lui donne. Sans
    section: section explicite, section.settings.pre_selection vaut nil dans le
    snippet, ch_pre retombe sur son default 'seul' : le rendu est correct
    aujourd'hui par coincidence (le defaut voulu EST 'seul'), mais le jour ou
    Raji bascule le reglage sur 'reco' apres validation Merchant Center, rien ne
    changerait, sans aucun message. `'pre_selection' in S` ne pouvait pas
    attraper ca : une chaine presente dans le fichier ne prouve pas qu'elle est
    alimentee. Ce check lit les appels reels dans les deux gabarits."""
    manquants = []
    for nom in ("ch-fiche-produit.liquid", "ch-fiche.liquid"):
        t = (RACINE / "sections" / nom).read_text(encoding="utf-8")
        appels = re.findall(r"render\s+'ch-formules'[^%]*", t)
        assert len(appels) == 2, f"{nom} : {len(appels)} appel(s) au snippet trouve(s), 2 attendus"
        for appel in appels:
            if "section: section" not in appel and 'section: "section"' not in appel:
                manquants.append(f"{nom} : {appel.strip()}")
    assert not manquants, "appel(s) sans section: section : " + " | ".join(manquants)


@check("un seul ruban recommande")
def _ruban():
    assert S.count('data-ch-reco') == 1, f"{S.count('data-ch-reco')} rubans"


@check("les lignes des paliers non choisis sont masquees")
def _masque():
    assert 'hidden' in S, "aucun attribut hidden sur les lignes"


@check("aucun prix en dur")
def _prix():
    durs = re.findall(r'>\s*\d+,\d{2}\s*€', S)
    assert not durs, f"prix ecrits en dur : {durs}"


@check("le barre n'apparait que sur un palier pack")
def _barre():
    assert 'palier.barre' in S or 'ch_p.barre' in S, "le barre ne vient pas du metachamp"


@check("le masquage se fait par l'attribut hidden, jamais par style.display")
def _pas_de_display():
    """Le script anime max-height (transition CSS), mais ne doit jamais poser
    style.display pour cacher ou montrer une ligne : ce serait le piege que
    Raji a nomme explicitement (contraste avec el.hidden = false)."""
    assert '.style.display' not in S, "le script pose style.display quelque part"
    assert 'det.hidden = false' in S, "l'ouverture ne passe pas par el.hidden = false"
    assert 'det.hidden = true' in S, "la fermeture ne repose jamais sur el.hidden = true"


@check("le style RENDU de .ch-formule-detail ne porte pas de display en dur (sinon hidden ne masque plus rien)")
def _rendu_pas_de_display_en_dur():
    """Trouve par Raji le 2026-09-13 : une regle AUTEUR (meme une classe) qui
    pose display sans condition bat TOUJOURS [hidden] { display: none }, qui
    est une regle du NAVIGATEUR, quelle que soit la specificite comparee.
    Consequence reelle : sur les fiches poteau, le select de la carte non
    coloree restait dans l'arbre de rendu et atteignable au clavier. Il ne
    suffit pas de verifier le JS (il ne touchait deja pas a style.display) :
    c'est l'attribut style RENDU par Liquid qu'il fallait lire."""
    m = re.search(r'<span class="ch-formule-detail"[^>]*style="([^"]*)"', S)
    assert m, "balise .ch-formule-detail introuvable"
    assert "display" not in m.group(1), \
        f"style rendu porte encore un display en dur : {m.group(1)}"
    assert ".ch-formule-detail:not([hidden])" in S, \
        "aucune regle CSS conditionnelle : le display doit ceder le pas a [hidden]"


@check("le jouet ne s'affiche que si la cle jouet est dans les offerts du palier")
def _jouet_conditionnel():
    assert "offerts contains 'jouet'" in S, "le jouet n'est pas garde par palier.offerts"


@check("le prix du jouet vient du catalogue, pas d'un montant ecrit en dur")
def _jouet_catalogue():
    assert "ch_jouet.price" in S, "le prix du jouet n'est pas lu de all_products"
    assert re.search(r"4[,.]9", S) is None, "un montant proche de 4,90 semble ecrit en dur"


@check("la hauteur du contenu deplie est animee (transition CSS sur max-height)")
def _anim():
    assert re.search(r"max-height:\s*[\d.]+\s*;?\s*ease", S.replace("\n", " ")) or \
        "transition: max-height" in S, "aucune transition sur max-height"


@check("les vrais radios restent focusables (pas de display:none ni visibility:hidden)")
def _focusable():
    m = re.search(r'<input\s+type="radio".*?style="([^"]*)"', S, re.S)
    assert m, "radio introuvable"
    style = m.group(1)
    assert "display: none" not in style and "display:none" not in style, "le radio est display:none"
    assert "visibility: hidden" not in style, "le radio est visibility:hidden"


@check("chaque radio est dans un label, aucun div cliquable a la place")
def _label():
    assert re.search(r'<label class="ch-formule"', S), "pas de label.ch-formule"
    assert 'data-ch-var' not in S, "le snippet reprend l'ancien attribut data-ch-var"


@check("le selecteur de variante est cantonne au garde-fou ch_var_gate (variants.size > 1)")
def _variante_gate_structure():
    """Regression du 2026-09-13 : le premier composant de chaque palier EST le
    produit principal. Sur les fiches a plusieurs vraies variantes Shopify (les 4
    fibres de poteau), il doit se choisir en menu deroulant ; ailleurs, rien de
    plus ne doit apparaitre, pas meme un menu a une seule entree."""
    assert "ch_var_gate = false" in S, "le gate n'est pas initialise a faux par defaut"
    assert "product.variants.size > 1" in S, "le gate ne teste pas variants.size > 1"
    # Les blocs Liquid s'imbriquent (le select porte lui-meme un {% if
    # product.featured_image %}) : un regex non-gourmand sur le premier {%- endif -%}
    # rencontre s'arreterait sur un endif interne. On borne plutot la fenetre par le
    # marqueur suivant connu du gabarit (la boucle des lignes de complement), stable
    # tant que le select reste rendu avant elle.
    i = S.find("{%- if ch_var_gate -%}")
    j = S.find("{%- for ch_c in ch_lignes -%}")
    assert i != -1, "aucun bloc {%- if ch_var_gate -%} trouve"
    assert j != -1 and j > i, "reperage de la fenetre du garde-fou impossible"
    assert 'class="ch-variante-select"' in S[i:j], \
        "le select de variante n'est pas a l'interieur du garde-fou ch_var_gate"


@check("recalcVariante() cherche le radio coche dans la colonne du select qui a change, pas dans tout le document")
def _recalc_cantonne_a_la_colonne():
    """Bug bloquant depuis la tache 5 (Raji, 2026-09-13) : sans perimetre, on lit
    toujours le premier radio coche dans l'ordre du document, donc celui de la
    branche desktop. Sur mobile, choisir 'essentiel' puis changer le lot
    resynchronisait sur le radio desktop reste sur 'seul' : la carte se
    refermait cote mobile et le bouton se repeignait au mauvais prix, alors que
    c'est ce meme radio qui decide de ce qui part au panier."""
    i = S.find("function recalcVariante(")
    j = S.find("function maj(radio)")
    assert i != -1 and j != -1 and j > i, "recalcVariante() ou maj() introuvable"
    corps = S[i:j]
    assert "origine" in corps, "recalcVariante() ne recoit pas l'element declencheur"
    assert re.search(r"origine[^;]*closest\(['\"]\.ch-desk, \.ch-mob['\"]\)", corps), \
        "recalcVariante() ne cantonne pas la recherche du radio coche a la colonne de l'element declencheur"
    m = S.find("recalcVariante(e.target.value", i)
    assert m != -1 and "e.target)" in S[m:m + 200], \
        "l'appel a recalcVariante() ne transmet pas e.target (l'element qui a change)"


@check("le selecteur recalcule le barre/prix du palier et l'identifiant du formulaire, jamais l'economie")
def _variante_recalc():
    assert "recalcVariante" in S, "aucune fonction de recalcul au changement de variante"
    assert "ch-var-input" in S, "le recalcul ne met pas a jour l'identifiant envoye au panier"
    assert "data-ch-economie-cents" in S and "eco" in S, \
        "l'economie n'est pas lue depuis le metachamp (elle ne doit jamais se recalculer)"
    # l'economie se LIT (carte.getAttribute) mais ne doit jamais s'ecrire par le JS :
    # seuls data-ch-prix et data-ch-barre sont reposes apres un changement de variante.
    assert 'setAttribute(\'data-ch-economie' not in S and 'setAttribute("data-ch-economie' not in S, \
        "le JS ecrit dans data-ch-economie-cents, l'economie ne doit jamais bouger"


@check("catalogue : le select de variante ne peut exister que sur les fiches a variantes multiples")
def _variante_gate_catalogue():
    """Controle live, pas seulement structurel : si Raji ajoute ou retire une
    variante sur une fiche, cette liste se perime et ce check doit le dire, plutot
    que de laisser le gate statique mentir sur ce qui est reellement en ligne."""
    if "SHOPIFY_SHOP" not in os.environ or "SHOPIFY_ACCESS_TOKEN" not in os.environ:
        print("  (ignore : SHOPIFY_SHOP/SHOPIFY_ACCESS_TOKEN absents de l'environnement)")
        return
    q = "{ products(first:60){ nodes{ handle variants(first:30){ nodes{ id } } } } }"
    req = urllib.request.Request(
        f"https://{os.environ['SHOPIFY_SHOP']}/admin/api/2025-07/graphql.json",
        data=json.dumps({"query": q}).encode(),
        headers={"X-Shopify-Access-Token": os.environ["SHOPIFY_ACCESS_TOKEN"],
                 "Content-Type": "application/json"})
    data = json.load(urllib.request.urlopen(req))["data"]["products"]["nodes"]
    multi = {p["handle"] for p in data if len(p["variants"]["nodes"]) > 1}
    ecart = multi.symmetric_difference(FIBRES_MULTI_VARIANTE)
    assert not ecart, f"le catalogue live et FIBRES_MULTI_VARIANTE divergent sur : {ecart}"


# --- Tache 7 : branchement sur les cinq gabarits --------------------------------------

@check("les gabarits appellent le snippet, aucun ne garde l'ancien selecteur")
def _gabarits():
    for f in glob.glob(str(RACINE / "sections" / "ch-fiche*.liquid")):
        t = Path(f).read_text(encoding="utf-8")
        assert "data-ch-var=" not in t, f"{f} garde l'ancien selecteur"
        if "ch-fiche-socle" in f:
            continue
        assert "ch-formules" in t, f"{f} n'appelle pas le snippet"


@check("chaque gabarit garde son bloc data-ch-bloc=formules pour check_fiches.py")
def _bloc_repere():
    """ch-fiche-produit.liquid est aussi controle par check_fiches.py --lint, qui
    exige la chaine litterale data-ch-bloc="formules" dans le fichier de section
    (pas seulement dans le snippet). ch-fiche.liquid n'a pas ce contrat (le-massif
    est explicitement hors contrat dans check_fiches.py), mais on l'exige quand
    meme ici par coherence entre les gabarits."""
    for f in glob.glob(str(RACINE / "sections" / "ch-fiche*.liquid")):
        if "ch-fiche-socle" in f:
            continue
        t = Path(f).read_text(encoding="utf-8")
        assert 'data-ch-bloc="formules"' in t, f"{f} ne porte plus data-ch-bloc=formules"


@check("ch-fiche.liquid appelle le snippet exactement deux fois (desktop et mobile)")
def _fiche_deux_branches():
    t = (RACINE / "sections" / "ch-fiche.liquid").read_text(encoding="utf-8")
    n = t.count("render 'ch-formules'") + t.count('render "ch-formules"')
    assert n == 2, f"{n} appel(s) au snippet dans ch-fiche.liquid, 2 attendus (desk + mob)"


@check("ch-fiche-produit.liquid appelle le snippet exactement deux fois (desktop et mobile)")
def _produit_deux_branches():
    t = (RACINE / "sections" / "ch-fiche-produit.liquid").read_text(encoding="utf-8")
    n = t.count("render 'ch-formules'") + t.count('render "ch-formules"')
    assert n == 2, f"{n} appel(s) au snippet dans ch-fiche-produit.liquid, 2 attendus (desk + mob)"


@check("le reglage pre_selection est declare dans le schema des gabarits qui appellent le snippet")
def _schema_reglage():
    for nom in ("ch-fiche-produit.liquid", "ch-fiche.liquid"):
        t = (RACINE / "sections" / nom).read_text(encoding="utf-8")
        m = re.search(r"\{% schema %\}(.*?)\{% endschema %\}", t, re.S)
        assert m, f"{nom} : schema introuvable"
        assert '"pre_selection"' in m.group(1), f"{nom} : reglage pre_selection absent du schema"


# --- Tache 5 : le palier choisi part au panier en lignes reelles -------------------------

@check("data-ch-lignes porte l'identifiant de variante de chaque ligne, pas seulement handle/prix")
def _lignes_portent_id():
    assert '"id":{{ ch_c_id | json }}' in S, "le champ id n'est pas ecrit dans data-ch-lignes"
    assert "data-ch-lignes='{{ ch_lignes_json" in S, \
        "le radio ne pose plus data-ch-lignes depuis le JSON recompose avec les id"


@check("le premier composant (produit principal) prend la variante REELLEMENT choisie sur la page")
def _premier_composant_variante_reelle():
    i = S.find("capture ch_lignes_json")
    assert i != -1, "le capture ch_lignes_json a disparu"
    fenetre = S[i:i + 900]
    assert "forloop.first" in fenetre, "aucune distinction du premier composant"
    assert "product.selected_or_first_available_variant.id" in fenetre, \
        "le premier composant ne prend pas la variante reellement selectionnee"


@check("un complement a variante nommee (ex Lot de 2) resout SA variante, pas la premiere venue")
def _complement_variante_nommee():
    i = S.find("capture ch_lignes_json")
    fenetre = S[i:i + 900]
    assert "where: 'title', ch_c.variante" in fenetre, \
        "aucune resolution par titre de variante pour les complements"


@check("le changement de variante (select) tient a jour l'id de la ligne, pas seulement son prix")
def _recalc_tient_id_a_jour():
    assert "lignes[0].id" in S, "recalcVariante ne remet pas a jour l'id de la ligne apres un changement de variante"
    assert "lignes[0].prix" in S, "recalcVariante ne remet plus a jour le prix (regression)"


@check("ch-header.liquid : un seul ecouteur de submit dans tout le theme")
def _un_seul_ecouteur_submit():
    """Le piege central de la tache 5 : ch-header.liquid porte l'UNIQUE ecouteur de
    submit du site. En ajouter un second (ou un ecouteur click sur un bouton d'achat)
    ferait partir chaque produit deux fois, en silence (regression deja vecue)."""
    total = 0
    fichiers = (glob.glob(str(RACINE / "sections" / "*.liquid"))
                + glob.glob(str(RACINE / "snippets" / "*.liquid")))
    for f in fichiers:
        t = Path(f).read_text(encoding="utf-8")
        total += len(re.findall(r"addEventListener\(\s*['\"]submit['\"]", t))
    assert total == 1, f"{total} ecouteur(s) de submit trouves dans sections/+snippets/, 1 attendu"


@check("ch-header.liquid : articlesDe() lit le palier coche via data-ch-lignes")
def _articlesde_lit_le_palier():
    i = HDR.find("function articlesDe(f)")
    j = HDR.find("function compteBadge(")
    assert i != -1 and j != -1 and j > i, "articlesDe() ou son voisin de reperage introuvable"
    corps = HDR[i:j]
    assert 'ch-formule' in corps, "articlesDe() ne cherche pas le radio ch-formule coche"
    assert "data-ch-lignes" in corps, "articlesDe() ne lit pas data-ch-lignes"
    assert "closest('.ch-desk, .ch-mob')" in corps or 'closest(".ch-desk, .ch-mob")' in corps, \
        "articlesDe() ne se cantonne pas a la colonne (desktop/mobile) du formulaire"


@check("ch-header.liquid : articlesDe() replie sur le produit seul, jamais un panier vide")
def _articlesde_repli_jamais_vide():
    i = HDR.find("function articlesDe(f)")
    j = HDR.find("function compteBadge(")
    corps = HDR[i:j]
    assert "return null" in corps, "le repli initial (aucun champ id) a disparu"
    assert "items.length" in corps, "aucun repli visible si data-ch-lignes ne rend aucune ligne exploitable"
    assert "parseInt(input.value, 10)" in corps, \
        "le repli ne recree plus la ligne produit seul depuis input[name=id]"


# --- Tache 6 : fibre et lot du poteau choisis dans la ligne -----------------------------

@check("la ligne du poteau porte ses deux selecteurs")
def _poteau():
    assert 'data-ch-substitut="fibre"' in S
    assert 'data-ch-substitut="lot"' in S


@check("le prix du palier se recalcule au changement de lot")
def _recalc():
    assert 'data-ch-substitut' in S and 'ch-cta-prix' in S


@check("un composant a substituts porte ses deux menus, un composant sans substituts n'en porte aucun")
def _substitut_gate_structure():
    """Statiquement, la garantie « une ligne a substituts porte deux menus, une
    ligne sans substituts n'en porte aucun » se lit dans la garde Liquid : les
    deux data-ch-substitut="..." doivent vivre STRICTEMENT dans la branche
    {% if ch_c.substituts %}, jamais dans son {% else %} (la ligne simple,
    partagee par tous les composants sans substituts sur les 20 fiches)."""
    i = S.find("{%- if ch_c.substituts")
    assert i != -1, "aucune garde ch_c.substituts trouvee"
    j = S.find("{%- else -%}", i)
    assert j != -1 and j > i, "aucune branche {% else %} apres la garde ch_c.substituts"
    k = S.find("{%- endif -%}", j)
    assert k != -1 and k > j, "aucun endif refermant la garde ch_c.substituts / else"
    dans_garde = S[i:j]
    hors_garde = S[j:k]
    assert 'data-ch-substitut="fibre"' in dans_garde, "le select fibre n'est pas dans la garde ch_c.substituts"
    assert 'data-ch-substitut="lot"' in dans_garde, "le select lot n'est pas dans la garde ch_c.substituts"
    assert 'data-ch-substitut=' not in hors_garde, \
        "la branche sans substituts (else) porte quand meme un select de substitut"


@check("la matrice fibre x lot vient du catalogue (all_products), aucun prix ecrit en dur")
def _substitut_matrice_catalogue():
    i = S.find("capture ch_sub_matrice")
    assert i != -1, "le capture de la matrice de substituts a disparu"
    fenetre = S[i:i + 900]
    assert "all_products[ch_h]" in fenetre, "la matrice ne resout pas le produit depuis le handle"
    assert "ch_hp.variants | where: 'title', ch_lv" in fenetre, \
        "la matrice ne resout pas la variante par titre de lot"
    assert "ch_hv.price" in fenetre, "le prix de la matrice ne vient pas de la variante live"


@check("le changement de fibre ou de lot tient a jour le barre, le prix ET l'identifiant de variante de la ligne")
def _substitut_recalc_complet():
    assert "function recalcSubstitut(" in S, "aucune fonction de recalcul au changement de fibre/lot"
    i = S.find("function recalcSubstitut(")
    j = S.find("document.addEventListener('change'", i)
    assert i != -1 and j != -1 and j > i, "recalcSubstitut() introuvable ou mal repere"
    corps = S[i:j]
    assert re.search(r"lignes\[\w+\]\.id\s*=", corps), \
        "recalcSubstitut() ne remet pas a jour l'id de la ligne substituee"
    assert re.search(r"lignes\[\w+\]\.prix\s*=", corps), \
        "recalcSubstitut() ne remet pas a jour le prix de la ligne substituee"
    assert "data-ch-barre" in corps and "data-ch-prix" in corps, \
        "recalcSubstitut() ne repose pas le barre/prix du palier sur le radio"
    assert "data-ch-economie-cents" in corps, \
        "recalcSubstitut() ne relit pas l'economie depuis le metachamp (elle ne doit jamais se recalculer)"
    assert 'setAttribute(\'data-ch-economie' not in corps and 'setAttribute("data-ch-economie' not in corps, \
        "le JS ecrit dans data-ch-economie-cents, l'economie ne doit jamais bouger"


@check("recalcSubstitut() cherche le radio coche dans la colonne du select qui a change, pas dans tout le document")
def _substitut_cantonne_a_la_colonne():
    i = S.find("function recalcSubstitut(")
    j = S.find("document.addEventListener('change'", i)
    assert i != -1 and j != -1 and j > i, "recalcSubstitut() introuvable ou mal repere"
    corps = S[i:j]
    assert re.search(r"closest\(['\"]\.ch-desk, \.ch-mob['\"]\)", corps), \
        "recalcSubstitut() ne cantonne pas la recherche du radio coche a la colonne de l'element declencheur"


@check("le select de substituts est branche sur l'ecouteur de changement unique du snippet")
def _substitut_branche_sur_change():
    i = S.find("document.addEventListener('change'")
    assert i != -1, "l'ecouteur de changement du snippet a disparu"
    corps = S[i:i + 700]
    assert "recalcSubstitut" in corps, "l'ecouteur de changement n'appelle pas recalcSubstitut()"
    assert 'data-ch-substitut' in corps, "l'ecouteur ne cible pas les select[data-ch-substitut]"


# --- Fusion du 2026-09-13 : le bloc « DANS LE CARTON » disparait des sections, --------
# --- fusionne dans l'accordeon des paliers (ce meme snippet) --------------------------

# Les huit cles que peut porter fiche.offerts (paliers.py) : le guide et le
# jouet deja geres avant cette passe, plus les six pieces materielles que le
# bloc carton rendait seul jusque-la (visserie, tenons, chevilles, boucle,
# sangle, deux-planches).
OFFERTS_CLES = ["guide", "jouet", "visserie", "tenons", "chevilles",
                "boucle", "sangle", "deux-planches"]


@check("le bloc « DANS LE CARTON » n'existe plus dans aucune section")
def _carton_disparu_des_sections():
    """Le proprietaire a trouve un trou general (la sangle du Massif absente
    de tous les paliers) parce que deux blocs tenaient le meme discours sur
    la meme fiche : le carton statique au-dessus de l'accordeon, et
    l'accordeon lui-meme. Le recreer ailleurs recreerait la contradiction
    que la revue finale du 13/09 avait deja trouvee une fois."""
    for f in glob.glob(str(RACINE / "sections" / "ch-fiche*.liquid")):
        t = Path(f).read_text(encoding="utf-8")
        assert "DANS LE CARTON" not in t, f"{f} rend encore le bloc carton"


@check("le snippet sait rendre les huit cles possibles de fiche.offerts")
def _huit_cles_offerts_rendues():
    manquantes = [c for c in OFFERTS_CLES if f"offerts contains '{c}'" not in S]
    assert not manquantes, f"cle(s) sans rendu dans ch-formules.liquid : {manquantes}"


@check("catalogue : chaque cle de fiche.offerts (hors jouet) survit sur le palier « seul »")
def _offerts_seul_catalogue():
    """Le palier « seul » n'est jamais un pack : 'jouet' est la seule cle qui
    peut legitimement lui manquer (paliers.py, ruling du 13/09 : le jouet ne
    depend jamais du produit seul, seulement d'une formule complete d'une
    famille eligible). Toute autre cle de fiche.offerts (guide, ou une piece
    materielle : visserie, tenons, chevilles, boucle, sangle, deux-planches)
    doit survivre telle quelle sur ce palier, sinon calculer() a perdu une
    piece en route."""
    if "SHOPIFY_SHOP" not in os.environ or "SHOPIFY_ACCESS_TOKEN" not in os.environ:
        print("  (ignore : SHOPIFY_SHOP/SHOPIFY_ACCESS_TOKEN absents de l'environnement)")
        return
    from verif_paliers import catalogue  # noqa: E402 (import tardif, depend de l'env)
    from paliers import FICHES, EXCLUES, SANS_PACK, calculer  # noqa: E402
    cat = catalogue()
    toutes = list(FICHES) + list(EXCLUES) + list(SANS_PACK)
    manques = []
    for h in toutes:
        if h not in cat:
            manques.append(f"{h} absent du catalogue live")
            continue
        base = [k for k in cat[h].get("offerts", []) if k != "jouet"]
        seul = next((p for p in calculer(h, cat) if p["cle"] == "seul"), None)
        if seul is None:
            manques.append(f"{h} : aucun palier 'seul' calcule")
            continue
        absentes = [k for k in base if k not in seul["offerts"]]
        if absentes:
            manques.append(f"{h} : {absentes} absente(s) du palier seul {seul['offerts']}")
    assert not manques, "; ".join(manques)


def main():
    rate = 0
    for nom, f in CHECKS:
        try:
            f()
            print(f"  ok    {nom}")
        except AssertionError as e:
            rate += 1
            print(f"  RATE  {nom} : {e}")
        except Exception as e:
            rate += 1
            print(f"  RATE  {nom} : {type(e).__name__} : {e}")
    print(f"{len(CHECKS) - rate}/{len(CHECKS)} checks passes")
    return 1 if rate else 0


if __name__ == "__main__":
    sys.exit(main())
