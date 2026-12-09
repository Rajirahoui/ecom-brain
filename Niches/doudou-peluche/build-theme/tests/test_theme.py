"""Contrôles statiques du thème Calinuage (auto-runner : python3 tests/test_theme.py)."""
import re
import subprocess
import sys
from pathlib import Path

THEME = Path(__file__).resolve().parents[1] / "theme"
OBLIGATOIRES = ["layout/theme.liquid", "layout/password.liquid", "config/settings_schema.json",
                "locales/fr.default.json", "templates/index.json", "templates/gift_card.liquid"]


def fichiers_theme():
    return [p for p in THEME.rglob("*") if p.is_file() and p.suffix in {".liquid", ".json", ".css", ".js"}]


def lu(rel):
    """Le fichier avec chaque {{ 'cl.x' | t }} remplacé par son texte français : les contrôles de copy restent sur la phrase."""
    import json
    fr = json.loads((THEME / "locales/fr.default.json").read_text())
    def valeur(m):
        v = fr
        for k in m.group(1).split("."):
            v = v[k]
        return v
    s = (THEME / rel).read_text()
    s = re.sub(r"\{\{\s*'(cl\.[a-z0-9_.]+)'\s*\|\s*t\b[^}]*\}\}", valeur, s)
    return re.sub(r"'(cl\.[a-z0-9_.]+)'\s*\|\s*t\b", valeur, s)


def test_fichiers_obligatoires():
    manquants = [f for f in OBLIGATOIRES if not (THEME / f).exists()]
    assert manquants == [], manquants


def test_zero_tiret_cadratin():
    fautifs = [str(p.relative_to(THEME)) for p in fichiers_theme() if "—" in p.read_text()]
    assert fautifs == [], fautifs


def test_pas_de_google_fonts():
    fautifs = [str(p.relative_to(THEME)) for p in fichiers_theme() if "fonts.googleapis" in p.read_text()]
    assert fautifs == [], fautifs


def test_theme_check_sans_erreur():
    r = subprocess.run(["shopify", "theme", "check", "--path", str(THEME), "--output", "json",
                        "--fail-level", "error"], capture_output=True, text=True)
    assert r.returncode == 0, (r.stdout + r.stderr)[-2000:]


def test_menus_rendus_sans_condition_js():
    """Les liens du menu sont dans le HTML : aucun {% if %} ne conditionne le panneau a un etat JS."""
    mega = (THEME / "snippets/cl-mega-menu.liquid").read_text()
    tiroir = (THEME / "snippets/cl-tiroir-menu.liquid").read_text()
    assert "for sous_link in link.links" in mega and "petit_link.url" in mega
    assert "for link in" in tiroir and "link.url" in tiroir
    assert 'hidden' not in mega.split("for sous_link in")[0], "le panneau ne doit pas porter l'attribut hidden"

def test_titres_de_colonnes_en_p():
    mega = (THEME / "snippets/cl-mega-menu.liquid").read_text()
    assert not re.search(r"<h[1-6]", mega)

def test_collection_h1_et_bloc_seo():
    s = (THEME / "sections/cl-collection.liquid").read_text()
    assert "<h1" in s and "collection.title" in s
    assert "collection.metafields.cal.seo_h2" in s and "collection.metafields.cal.faq" in s
    assert "collection.products_count == 0" in s or "paginate.items == 0" in s, "état vide attendu"

def test_carte_sans_prix_barre_ni_compteur():
    s = (THEME / "snippets/cl-carte-produit.liquid").read_text()
    assert "compare_at_price" not in s
    assert not re.search(r"(?i)vendus|en stock|plus que", s)

def test_carte_perso_sans_ajout_rapide():
    """Un doudou personnalisé exige un prénom : la carte renvoie vers la fiche, jamais vers /cart/add."""
    s = (THEME / "snippets/cl-carte-produit.liquid").read_text()
    i = s.index("perso")
    assert "cart_add_url" in s and s.index("cart_add_url") > i, "le formulaire d'ajout doit être dans la branche non perso"

def test_title_sans_double_marque():
    """Un title SEO qui porte deja « | Calinuage » ne recoit pas le nom de boutique en plus."""
    s = (THEME / "snippets/cl-meta.liquid").read_text()
    assert "page_title contains ' | '" in s

# Copy validée par Raji le 20/10 : peluches cadeau, émotion, plus aucune preuve de sécurité affichée.
COPY_ACCUEIL = ["Le câlin qui fait fondre son cœur.",
                "Des peluches si douces qu'on ne peut plus les lâcher.",
                "Une peluche pour chaque câlin", "Les peluches qu'on serre fort",
                "Le coffret naissance, prêt à offrir", "Choisies pour l'envie de les serrer fort"]
SECTIONS_ACCUEIL = ["cl-castelet", "cl-garanties", "cl-moments", "cl-une", "cl-double", "cl-coffret",
                    "cl-preuves", "cl-guides", "cl-faq"]

def test_accueil_sans_certificat_ni_age():
    tout = (THEME / "templates/index.json").read_text() + "".join(
        (THEME / f"sections/{n}.liquid").read_text() for n in SECTIONS_ACCUEIL if (THEME / f"sections/{n}.liquid").exists())
    assert not re.search(r"certific|EN 71|dès la naissance|testés? pour tous", tout, re.I)

def test_copy_accueil_reprise():
    tout = (THEME / "templates/index.json").read_text() + "".join(
        (THEME / f"sections/{n}.liquid").read_text() for n in SECTIONS_ACCUEIL)
    manquantes = [p for p in COPY_ACCUEIL if p not in tout and p.replace("'", "\\u0027") not in tout]
    assert manquantes == [], manquantes

def test_accueil_sans_crochet_ni_tiret():
    """Aucun [PRIX], [AVANTAGE] ou [Délai] ne doit atteindre le client."""
    tout = (THEME / "templates/index.json").read_text() + "".join(
        (THEME / f"sections/{n}.liquid").read_text().split("{% schema %}")[0] for n in SECTIONS_ACCUEIL)
    tout = re.sub(r"\{%.*?%\}|\{\{.*?\}\}", "", tout, flags=re.S)
    assert not re.search(r"\[[A-ZÉa-zé]", tout), re.findall(r"\[[^\]]*\]", tout)[:5]

def test_fiche_affiche_fabricant_avant_achat():
    s = lu("sections/cl-produit.liquid")
    i_fab = s.find("cal.fabricant"); i_btn = s.find("data-cl-ajout")
    assert 0 <= i_fab < i_btn, (i_fab, i_btn)
    i_avert = s.find("m.avertissement")
    assert 0 <= i_avert < i_btn, "avertissement légal après le bouton"
    assert not re.search(r"certific|EN 71|dès la naissance", s, re.I)

def test_puce_rassurance_remplace_livraison():
    """Raji, 24/10 : la puce livraison/retours devient une puce émotion ; jamais « nuit » hors peluche (règle de couchage)."""
    s = lu("sections/cl-produit.liquid")
    assert "Livraison offerte, retours 14 jours" not in s
    assert "la nuit fait moins peur" in s and "Dans ses bras, tout fait moins peur" in s
    assert "product.type == 'Peluche'" in s and "Sa jumelle" in s  # elle sur les fiches au féminin
    # La promesse reste dans le bandeau de réassurance, passé sur une rangée le 03/11 :
    # le mot et son détail sont séparés par un <small>, on les cherche donc dans le bandeau.
    debut = s.index("border-top: 1px solid #E3DDD2; border-bottom")
    bandeau = s[debut:s.index("</div>", debut)]
    for promesse in ("Livraison offerte", "Retours", "sous 14 jours", "Paiement"):
        assert promesse in bandeau, promesse


def test_perso_proprietes_et_mention_L221_28():
    s = lu("sections/cl-produit-perso.liquid")
    for prop in ('name="properties[Prénom]"', 'name="properties[Écriture]"', 'name="properties[Fil]"'):
        assert prop in s, prop
    assert "L221-28" in s and s.find("L221-28") < s.find("data-cl-ajout")
    assert 'maxlength="{{ section.settings.lettres_max }}"' in s
    bouton = s[s.find('type="submit"', s.find("data-cl-ajout")) - 200: s.find('type="submit"', s.find("data-cl-ajout")) + 200]
    assert "disabled" in bouton, "le bouton doit porter un vrai disabled tant que le prénom est vide"

def test_jsonld_sans_avis():
    s = (THEME / "snippets/cl-jsonld-produit.liquid").read_text()
    assert "aggregateRating" not in s and "review" not in s.lower()
    assert '"@type": "Product"' in s and "Offer" in s

def test_accordeons_masques_si_vides():
    """Chaque accordéon de métachamp est conditionné : jamais de section vide ni de crochet au client."""
    s = (THEME / "snippets/cl-accordeons-produit.liquid").read_text()
    for k in ("matiere", "entretien", "fabricant"):
        assert re.search(r"if [^%]*" + k + r"[^%]*!= blank", s), k
    assert "[" not in re.sub(r"\{%.*?%\}|\{\{.*?\}\}", "", s, flags=re.S)

def test_un_seul_ecouteur_d_ajout():
    js = (THEME / "assets/calinuage.js").read_text()
    assert js.count("addEventListener('submit'") + js.count('addEventListener("submit"') == 1
    for f in (THEME / "sections").glob("*.liquid"):
        assert "addEventListener('submit'" not in f.read_text(), f.name

def test_commander_desactive_si_vide():
    for f in ("snippets/cl-tiroir-panier.liquid", "sections/cl-panier.liquid"):
        s = (THEME / f).read_text()
        assert "cart.item_count == 0" in s and "disabled" in s, f

def test_proprietes_affichees_dans_le_panier():
    s = (THEME / "snippets/cl-tiroir-panier.liquid").read_text()
    if "render 'cl-panier-ligne'" in s:
        s = (THEME / "snippets/cl-panier-ligne.liquid").read_text()
    assert "item.properties" in s and "item.product.title" in s

def test_erreur_panier_jamais_brute():
    """Seule la description d'un 422 atteint le client, jamais err.message (anglais, technique)."""
    js = (THEME / "assets/calinuage.js").read_text()
    assert "err.message" not in js and "e.message" not in js and "description" in js

def test_contact_par_formulaire_shopify():
    s = (THEME / "sections/cl-page-aide.liquid").read_text()
    assert "{% form 'contact' %}" in s or "{%- form 'contact' -%}" in s

def test_recherche_etat_vide():
    s = (THEME / "sections/cl-recherche.liquid").read_text()
    assert "search.results_count == 0" in s and "routes.search_url" in s

def test_gabarits_de_contenu_presents():
    for t in ("page.json", "page.securite.json", "page.aide.json", "blog.json", "article.json", "search.json", "404.json"):
        assert (THEME / "templates" / t).exists(), t

def test_render_sans_filtre_dans_les_arguments():
    """Shopify refuse « render 'x', a: b | filtre » au push (theme check local ne le voit pas)."""
    fautifs = []
    for f in fichiers_theme():
        for m in re.finditer(r"render\s+'[^']+'[^%]*?%\}", f.read_text()):
            if "|" in m.group(0):
                fautifs.append(f"{f.relative_to(THEME)}: {m.group(0)[:80]}")
    assert fautifs == [], fautifs

def test_pousser_echoue_si_shopify_signale_des_erreurs():
    s = (THEME.parent / "outils/pousser.sh").read_text()
    assert "pushed with errors" in s

def test_prenom_ne_casse_pas_les_touches_mortes():
    """I-1 : sur Mac/Linux AZERTY, ¨ et ^ se composent ; nettoyer pendant la composition donne « Anais » au lieu de « Anaïs »."""
    js = (THEME / "assets/calinuage.js").read_text()
    assert "isComposing" in js and "compositionend" in js
    assert re.search(r"properties\[.*?trim\(\)", js, flags=re.S), "le prénom doit être nettoyé de ses espaces au moment de l'ajout"

def test_age_et_fabricant_seulement_si_renseignes():
    """I-2 : l'encart « Attention » et « indiqués ci-dessous » ne s'affichent que si la donnée existe."""
    s = lu("sections/cl-produit.liquid")
    avant = s[:s.find("<strong>Attention :</strong>")]
    assert avant.rfind("m.avertissement != blank") > avant.rfind("endif"), "cl-produit"
    for f in ("sections/cl-produit-perso.liquid",):
        s = lu(f)
        i = s.find("<strong>Attention :</strong>")
        avant = s[:i]
        assert avant.rfind("m.avertissement != blank") > avant.rfind("endif"), f
    s = lu("sections/cl-produit.liquid")
    i = s.find("indiqués ci-dessous")
    assert i == -1 or s[:i].rfind("fabricant != blank") > s[:i].rfind("endif"), "phrase « ci-dessous » sans fabricant"

def test_liens_coffret_masques_tant_que_la_collection_est_vide():
    """I-3 : aucun bouton « coffret » ne mène à une collection vide."""
    for f in ("sections/cl-produit.liquid", "sections/cl-collection.liquid", "sections/cl-entete.liquid",
              "sections/cl-coffret.liquid", "sections/cl-castelet.liquid"):
        assert "collections['coffret-naissance'].products_count" in (THEME / f).read_text(), f

def test_un_mega_menu_par_entree_a_enfants():
    """Doudous, Peluches et Cadeau de naissance ont chacun leur panneau, à colonnes sur 3 niveaux."""
    entete = (THEME / "sections/cl-entete.liquid").read_text()
    mega = (THEME / "snippets/cl-mega-menu.liquid").read_text()
    tiroir = (THEME / "snippets/cl-tiroir-menu.liquid").read_text()
    js = (THEME / "assets/calinuage.js").read_text()
    assert "mega-{{ link.handle }}" in mega and 'aria-controls="mega-{{ link.handle }}"' in entete
    i = entete.find("for link in liens"); j = entete.find("render 'cl-mega-menu'")
    assert 0 <= i < j and "endfor" in entete[i:j + 200], "le méga-menu doit être rendu dans la boucle des entrées"
    for f, nom in ((mega, "mega"), (tiroir, "tiroir")):
        assert "sous_link.links" in f, f"{nom} : 3e niveau non rendu"
    assert "querySelectorAll('[data-cl=\"mega\"]')" in js or "toutes('[data-cl=\"mega\"]')" in js

def test_fil_ariane_masque_sur_telephone_mais_jsonld_garde():
    s = (THEME / "snippets/cl-fil-ariane.liquid").read_text()
    assert 'class="cl-ariane"' in s and "BreadcrumbList" in s
    css = (THEME / "assets/calinuage.css").read_text()
    assert re.search(r"@media \(max-width:820px\)\{\.cl-ariane[^}]*display:none", css)

def test_galerie_telephone_en_rail_plein_ecran():
    """Raji, 21/10 : sur téléphone la photo touche les bords et le haut, rail à balayer + compteur 1 / N."""
    g = (THEME / "snippets/cl-galerie.liquid").read_text()
    assert 'class="cl-compteur"' in g and 'data-cl="galerie-compteur"' in g and "images.size > 1" in g
    css = (THEME / "assets/calinuage.css").read_text()
    bloc = css[css.find("Galerie de fiche sur telephone"):]
    for attendu in ("scroll-snap-type:x mandatory", "margin:0 -20px", "border-radius:0", "padding-top:0 !important", "top:auto !important", ".wrap:has(+ .pdp > [data-cl=\"galerie\"]){display:none}",
                    "justify-content:flex-start !important", ".thumbs{display:none}"):
        assert attendu in bloc, attendu
    js = (THEME / "assets/calinuage.js").read_text()
    assert "scrollTo" in js and "'scroll'" in js

def test_fiche_lie_ses_soeurs_par_de_vrais_liens():
    s = lu("sections/cl-produit.liquid")
    i = s.find("m.fratrie != blank")
    assert 0 <= i < s.find("render 'cl-options'"), "pastilles de fratrie avant les options"
    assert '<a href="{{ s.url }}"' in s and 'aria-current="page"' in s

def test_theme_live_lit_les_menus_publics():
    """Thème publié (20/10) : header et pied lisent les menus élagués, jamais le menu complet d'aperçu.
    Thème v3 (23/10) : l'en-tête lit menu-v2, l'arbre élagué sans collection vide."""
    import json
    g = json.loads((THEME / "sections/header-group.json").read_text())
    assert g["sections"]["entete"]["settings"]["menu"] == "menu-v2"
    f = json.loads((THEME / "sections/footer-group.json").read_text())
    assert f["sections"]["pied"]["settings"]["menu"] == "footer"

def test_fiche_standard_porte_le_prenom_des_doudous_brodes():
    prod = lu("sections/cl-produit.liquid")
    i = prod.index('name="properties[Prénom]"') - 800
    assert 'name="properties[Prénom]"' in prod[i:i + 1500] and "required" in prod[i:i + 1500] and "L221-28" in prod[i:i + 2500]
    formule = lu("snippets/cl-formule.liquid")
    assert "format:perso" in formule and "produit_brode != true" in formule


def test_doudou_brode_jamais_au_panier_sans_prenom_ni_promesse_de_retour():
    """Revue finale du 23/10 : C1 (« + » des cartes), C2 (retours 14 jours sur un article personnalisé), prénom vide."""
    import re
    carte = (THEME / "snippets/cl-carte-produit.liquid").read_text()
    assert "produit.tags contains 'format:perso'" in carte
    prod = lu("sections/cl-produit.liquid")
    assert "assign brode = true" in prod and "perso: brode" in prod
    for promesse in ("retours 14 jours", "Retours sous 14 jours"):
        for m in re.finditer(promesse, prod):
            avant = prod[max(0, m.start() - 400):m.start()]
            assert "unless brode" in avant, promesse
    assert re.search(r'name="properties\[Prénom\]"[^>]*pattern="', prod)


def test_carte_trio_du_mega_menu_jamais_dans_une_colonne_trop_etroite():
    """23/10 soir : 6 familles de peluches = 6 colonnes, la carte tombait dans une 7e case de 163 px et se coupait."""
    mega = (THEME / "snippets/cl-mega-menu.liquid").read_text()
    assert "link.links.size >= 6" in mega and "grid-column: 1 / span 2" in mega


def test_formule_trio_ne_promet_que_ce_que_la_remise_applique():
    """02/11 : la carte 1 + 1 + 1 est adossée à la règle auto « 15 € de moins sur le trio », mesurée au
    panier réel (74,70 devient 59,70, y compris en triplés fusionnés en une ligne). Les 15 € s'annoncent
    sur le trio entier, et les pastilles ne proposent que des articles couverts par la remise."""
    f = lu("snippets/cl-formule.liquid")
    assert 'value="3"' in f and "15 € DE MOINS SUR LE TRIO" in f
    assert "prix('t2') + prix('t3') - 1500" in f, "le total du trio doit retirer les 15 € de la règle"
    assert f.count("render 'cl-formule-rang'") == 3, "une rangée pour le duo, deux pour le trio"
    rang = lu("snippets/cl-formule-rang.liquid")
    assert "c.handle == 'doudou' or c.handle == 'peluche'" in rang, "périmètre de la remise"
    assert "s.tags contains 'format:perso'" in rang, "un 2e brodé partirait sans prénom"


def test_la_bande_des_cadeaux_ne_s_affiche_que_la_ou_les_cadeaux_partent():
    """03/11 : guide et bon partent avec les peluches seulement, comme les deux blocs d'e-mail.
    La tuile du guide pointe une page qui doit exister, et son image doit être dans le thème."""
    bande = lu("snippets/cl-cadeaux-inclus.liquid")
    assert "produit.type contains 'Peluche'" in bande, "même périmètre que les blocs d'e-mail"
    assert "/pages/guide-7-premiers-jours" in bande
    nom = re.search(r"'([^']+\.png)' \| asset_url", bande).group(1)
    assert (THEME / "assets" / nom).exists(), nom
    produit = lu("sections/cl-produit.liquid")
    assert "render 'cl-cadeaux-inclus'" in produit, "la bande doit être rendue par la fiche"
    assert "cl-guide-offert" not in produit, "la bande remplace la carte, elle ne s'y ajoute pas"
    assert bande.count(">Offert<") == 3 and "#2A6E52" in bande, "trois pastilles vertes"


def test_le_panier_rappelle_les_cadeaux_quand_il_contient_une_peluche():
    """03/11 : la promesse de la fiche doit se retrouver au panier, au même périmètre, sans
    répéter la livraison que les deux vues annoncent déjà dans leur bandeau bleu."""
    rappel = lu("snippets/cl-cadeaux-panier.liquid")
    assert "item.product.type contains 'Peluche'" in rappel, "même périmètre que la bande"
    client = re.sub(r"\{%-?\s*comment.*?endcomment\s*-?%\}", "", rappel, flags=re.S)
    assert "Livraison offerte" not in client, "le bandeau bleu le dit déjà"
    assert client.count(">Offert<") == 2, "une pastille par cadeau : on doit voir qu'il y en a deux"
    for ou in ("snippets/cl-tiroir-panier.liquid", "sections/cl-panier.liquid"):
        assert "render 'cl-cadeaux-panier'" in (THEME / ou).read_text(), ou


def test_le_bon_ne_vaut_qu_a_partir_de_deux_peluches():
    """Raji, 07/12 : le bon de 5 € part dès 2 peluches dans la commande, quelle que soit la façon
    (formule 1 + 1, trio, quantité 2). À une peluche la tuile reste visible, grisée, et le dit en
    toutes lettres : la couleur seule ne suffit pas."""
    bande = lu("snippets/cl-cadeaux-inclus.liquid")
    assert "data-cl-bon data-off" in bande, "à l'affichage la quantité vaut 1 : tuile éteinte d'emblée"
    assert "Dès 2 peluches" in bande
    assert "grayscale" in bande, "photo en gris tant que le bon ne vaut pas"
    assert '[data-cl="quantite"]' in bande and ".clf input" in bande, "la quantité ET la formule comptent"
    rappel = lu("snippets/cl-cadeaux-panier.liquid")
    assert "plus: item.quantity" in rappel, "le panier compte les peluches, pas les lignes"
    assert "nb_peluches >= 2" in rappel
    assert "Dès 2 peluches" in rappel


def test_la_bande_ne_barre_que_de_vrais_montants():
    """Un barré n'existe que s'il est un prix pratiqué. Le guide n'a jamais été vendu, la livraison
    est offerte à tout le monde : seul le bon porte sa valeur."""
    bande = lu("snippets/cl-cadeaux-inclus.liquid")
    client = re.sub(r"\{%-?\s*comment.*?endcomment\s*-?%\}", "", bande, flags=re.S)
    assert client.count("<s>") == 1, "un seul montant barré, celui du bon"
    assert "assign montant_bon = 500 | money_without_currency" in client, "le bon vaut 5 €, rien d'autre"
    for invente in ("de cadeaux offerts", "Valeur", "valeur :", "14,90"):
        assert invente not in client, invente


def test_la_bande_ne_promet_rien_sur_le_colis():
    """Zéro commande reçue : rien ne s'affirme sur ce que contient le carton (design du 01/11)."""
    bande = lu("snippets/cl-cadeaux-inclus.liquid")
    client = re.sub(r"\{%-?\s*comment.*?endcomment\s*-?%\}", "", bande, flags=re.S)
    for interdit in ("dans le colis", "dans votre colis", "glissé", "imprimé"):
        assert interdit not in client, interdit


def test_le_delai_de_livraison_vient_du_reglage():
    """Un délai écrit en dur sur la fiche finit par contredire le réglage de boutique."""
    bande = lu("snippets/cl-cadeaux-inclus.liquid")
    assert "settings.delai_livraison" in bande
    client = re.sub(r"\{%-?\s*comment.*?endcomment\s*-?%\}", "", bande, flags=re.S)
    # « 7 premiers jours » est un titre, pas un délai : on cherche un nombre collé au mot.
    assert re.search(r"\d+\s*(à\s*\d+\s*)?jours?\b", client.replace("7 premiers jours", "")) is None



# ---- i18n (lot 1 marchés, 08/12/2026) -------------------------------------------------------
import json  # noqa: E402

FICHIERS_I18N = lambda: sorted([*THEME.glob("sections/cl-*.liquid"), *THEME.glob("snippets/cl-*.liquid"),
                                THEME / "layout/theme.liquid"])
_BLOCS_MUETS = re.compile(r"{%-?\s*(comment|doc|schema|style|javascript)\s*-?%}.*?{%-?\s*end\1\s*-?%}|<!--.*?-->|<style\b.*?</style>",
                          re.S | re.I)
_SCRIPT = re.compile(r"<script\b[^>]*>(.*?)</script>", re.S | re.I)
_LIQUID = re.compile(r"{{.*?}}|{%.*?%}", re.S)
_LETTRES = re.compile(r"[A-Za-zÀ-ÿ]{2,}")
TOLERES = {"Calinuage"}


_COMMENTAIRE_JS = re.compile(r"/\*.*?\*/|(?<![:'\"\\])//[^\n]*", re.S)


def _blanc(m):
    return "\n" * m.group(0).count("\n") or " "


def _sans_muets(texte):
    return _BLOCS_MUETS.sub(_blanc, texte)


def _js_sans_commentaires(js):
    return _COMMENTAIRE_JS.sub(_blanc, js)


_CSS = re.compile(r"\s*[a-z-]+\s*:\s*[^;:]+(;\s*[a-z-]+\s*:\s*[^;:]+)*;?\s*")
_LITTERAL_LIQUID = re.compile(r"'([^']*)'|\"([^\"]*)\"")
TOLERES_LIQUID = {"Raji R."}
_LIQUID_COMMENTAIRE = re.compile(r"^\s*#.*$", re.M)
_LIQUID_BLOC_COMMENTAIRE = re.compile(r"^\s*comment\b.*?^\s*endcomment\b", re.M | re.S)


def _lisible(fragment):
    if _CSS.fullmatch(_LIQUID.sub(" ", fragment)):
        return ""
    reste = _LIQUID.sub(" ", fragment)
    for t in TOLERES:
        reste = reste.replace(t, " ")
    return " ".join(reste.split()) if _LETTRES.search(reste) else ""


def textes_en_dur():
    """Texte visible écrit en dur : nœuds texte, attributs lus par l'humain, chaînes accentuées des scripts."""
    out = []
    for f in FICHIERS_I18N():
        brut = _sans_muets(f.read_text())
        scripts = _SCRIPT.findall(brut)
        html = _SCRIPT.sub(" ", brut)
        sans_liquid = _LIQUID.sub("\x00", html)  # une balise Liquid ne coupe pas un nœud texte
        for m in re.finditer(r">([^<>]+)<", sans_liquid):
            for morceau in m.group(1).split("\x00"):  # une balise Liquid sépare deux textes
                t = _lisible(morceau)
                if t:
                    out.append(f"{f.relative_to(THEME)}: {t[:60]}")
        for m in re.finditer(r'\b(aria-label|placeholder|alt|title|data-label|data-texte[\w-]*)="([^"]*)"', html):
            t = _lisible(m.group(2))
            if t:
                out.append(f"{f.relative_to(THEME)} @{m.group(1)}: {t[:60]}")
        for js in map(_js_sans_commentaires, scripts):
            for m in re.finditer(r"(['\"])((?:(?!\1).)*[À-ÿ€](?:(?!\1).)*)\1", js):
                out.append(f"{f.relative_to(THEME)} <script>: {m.group(2)[:60]}")
        for m in _LIQUID.finditer(_SCRIPT.sub(" ", brut)):
            code = _LIQUID_COMMENTAIRE.sub("", _LIQUID_BLOC_COMMENTAIRE.sub("", m.group(0)))
            if re.match(r"{%-?\s*when\b", code):
                continue  # valeurs comparées d'un case, jamais affichées
            for lit in _LITTERAL_LIQUID.finditer(code):
                if code[max(0, lit.start() - 1)] == "[":
                    continue  # identifiant interne : form['Prénom'], cart.attributes['Carte cadeau']
                t = lit.group(1) if lit.group(1) is not None else lit.group(2)
                if (re.search(r"[A-Za-zÀ-ÿ]{2,}", t) and re.search(r"[A-Za-zÀ-ÿ][\s,|][A-Za-zÀ-ÿ]|[À-ÿ]|\s$", t)
                        and "%" not in t and t not in TOLERES_LIQUID and not re.fullmatch(r"[a-z0-9_:\-]+", t)):
                    out.append(f"{f.relative_to(THEME)} liquid: {t[:60]}")
    js = _js_sans_commentaires((THEME / "assets/calinuage.js").read_text())
    for m in re.finditer(r"(['\"])((?:(?!\1).)*[À-ÿ€](?:(?!\1).)*)\1", js):
        out.append(f"assets/calinuage.js: {m.group(2)[:60]}")
    for m in re.finditer(r"(['\"])([A-ZÀ-Ý][a-zà-ÿ]+(?: [a-zà-ÿ'’]+)+)\1", js):  # 09/12 : « Ajouter au panier » sans accent
        out.append(f"assets/calinuage.js: {m.group(2)[:60]}")
    return out


def euros_en_dur():
    out = []
    for f in FICHIERS_I18N():
        texte = _SCRIPT.sub(lambda m: _js_sans_commentaires(m.group(0)), _sans_muets(f.read_text()))
        texte = _LIQUID.sub(lambda m: "\n" * m.group(0).count("\n"), texte)
        for i, ligne in enumerate(texte.splitlines(), 1):
            if "€" in ligne:
                out.append(f"{f.relative_to(THEME)}:{i}")
    return out


def aplatir(d, prefixe=""):
    out = {}
    for k, v in d.items():
        cle = f"{prefixe}{k}"
        out.update(aplatir(v, cle + ".") if isinstance(v, dict) else {cle: v})
    return out


def _locale(nom):
    return json.loads(re.sub(r"^\s*/\*.*?\*/", "", (THEME / "locales" / nom).read_text(), flags=re.S))


def test_zero_texte_fr_en_dur():
    t = textes_en_dur()
    assert t == [], f"{len(t)} chaînes : " + " | ".join(t[:25])


def test_zero_euro_en_dur():
    assert euros_en_dur() == [], euros_en_dur()


def test_offres_euros_masquees_hors_eur():
    for f in ("snippets/cl-formule.liquid", "snippets/cl-cadeaux-inclus.liquid", "snippets/cl-cadeaux-panier.liquid",
              "sections/cl-double.liquid"):
        assert "cart.currency.iso_code == 'EUR'" in (THEME / f).read_text(), f


def test_quatre_locales_memes_cles():
    ref = set(aplatir(_locale("fr.default.json")))
    assert any(k.startswith("cl.") for k in ref), "aucune clé cl.* en français"
    for l in ("de.json", "nl.json", "en.json"):
        manquent = ref - set(aplatir(_locale(l)))
        assert not manquent, f"{l} : {sorted(manquent)[:10]}"


def test_aucune_mention_3_plus():
    for l in ("de.json", "nl.json", "en.json"):
        t = (THEME / "locales" / l).read_text().lower()
        assert not re.search(r"3\s*\+|ab 3 jahren|vanaf 3 jaar|3 years", t), l


def test_locales_sans_cadratin():
    for l in ("fr.default.json", "de.json", "nl.json", "en.json"):
        assert "—" not in (THEME / "locales" / l).read_text(), l



_VARIABLES = re.compile(r"{{\s*\w+\s*}}|{[pn]}")
_LISTES = {  # clé → (séparateur d'entrées, séparateur de champs, champs qui ne se traduisent pas)
    "cl.collection.tris": (",", "|", (0,)),
    "cl.page_aide.rubriques": ("~~", "|", (0, 3)),
    "cl.produit_perso.fils": (",", ":", (1,)),
    "cl.avis_vedette.pays": ("|", ":", (0,)),
    "cl.recherche.pistes": (",", None, ()),
}


def test_locales_memes_variables_et_listes():
    """Une variable perdue ou une liste décalée casse la page dans une langue sans casser le français."""
    fr = aplatir(_locale("fr.default.json"))
    fautes = []
    for langue in ("de", "nl", "en"):
        autre = aplatir(_locale(f"{langue}.json"))
        for cle, v in fr.items():
            w = autre.get(cle, "")
            if sorted(_VARIABLES.findall(v)) != sorted(_VARIABLES.findall(w)):
                fautes.append(f"{langue} {cle} : variables")
            if cle in _LISTES:
                entre, champ, fixes = _LISTES[cle]
                a, b = v.split(entre), w.split(entre)
                if len(a) != len(b):
                    fautes.append(f"{langue} {cle} : {len(b)} entrées au lieu de {len(a)}")
                    continue
                for x, y in zip(a, b):
                    if champ and [x.split(champ)[i] for i in fixes] != [y.split(champ)[i] for i in fixes if i < len(y.split(champ))]:
                        fautes.append(f"{langue} {cle} : {y[:40]}")
        for cle, terme in (("cl.options.formule", "Formule"), ("cl.options.coloris", "coloris"),
                           ("cl.options.imprime", "imprimé"), ("cl.produit.marqueur_jumelle", "Sa jumelle")):
            sys.path.insert(0, str(THEME.parent / "i18n"))
            from glossaire import GLOSSAIRE
            if autre.get(cle) != GLOSSAIRE[terme][langue]:
                fautes.append(f"{langue} {cle} ≠ glossaire")
    assert fautes == [], fautes[:15]


def test_prix_ecrits_comme_dans_chaque_langue():
    """09/12 : | money suit le format de la boutique (« €5,00 ») ; le français écrit « 5,00 € ».
    Montant et symbole passent par cl.theme.prix, dont chaque locale fixe l'ordre."""
    for f in ("sections/cl-article.liquid", "snippets/cl-encart-produit.liquid", "snippets/cl-cadeaux-inclus.liquid"):
        s = (THEME / f).read_text()
        assert "| money }}" not in s and "'cl.theme.prix' | t" in s, f
    assert aplatir(_locale("fr.default.json"))["cl.theme.prix"] == "{{ p1 }} {{ p2 }}"


def test_selecteur_dans_tiroir_et_pied():
    for f in ("snippets/cl-tiroir-menu.liquid", "sections/cl-pied.liquid"):
        assert "render 'cl-pays-devise'" in (THEME / f).read_text(), f


def test_selecteur_formulaire_localization():
    s = (THEME / "snippets/cl-pays-devise.liquid").read_text()
    assert "form 'localization'" in s and "localization.available_countries" in s
    assert "localization.available_languages" in s   # bascule de langue si le pays en a deux
    assert 'type="submit" name="country_code"' in s, "sans JS : un bouton natif par pays"


def test_aucun_defaut_ni_deux_points_a_la_francaise():
    """09/12 : un défaut d'un seul mot (« Coloris ») et l'espace avant « : » échappaient au détecteur."""
    fautes = []
    for f in FICHIERS_I18N():
        s = _sans_muets(f.read_text())
        fautes += [f"{f.name}: {m.group(0)}" for m in re.finditer(r"default:\s*'((?!cl\.)[^']*[A-Za-zÀ-ÿ][a-zà-ÿ]{2,}[^']*)'", s)
                   if m.group(1) not in TOLERES_LIQUID and not m.group(1).startswith(("/", "#", "http"))
                   and re.search(r"[A-ZÀ-ÿ ]", m.group(1))]  # un code en minuscules ('fiche') n'est pas du texte
        fautes += [f"{f.name}: espace avant deux-points" for m in re.finditer(r"(}}|%}) : <", s)]
    assert fautes == [], fautes


_TEXTES = {"text", "textarea", "richtext", "inline_richtext"}


def _schema(type_section):
    m = re.search(r"{%-?\s*schema\s*-?%}(.*?){%-?\s*endschema", (THEME / f"sections/{type_section}.liquid").read_text(), re.S)
    return json.loads(m.group(1))


def test_reglages_texte_traduisibles():
    """09/12 : un défaut de schéma n'est pas traduisible ; une instance qui s'y fie reste en français sur /de-de."""
    fautes = []
    for f in [*THEME.glob("templates/*.json"), *THEME.glob("sections/*-group.json")]:
        for nom, inst in json.loads(f.read_text()).get("sections", {}).items():
            if not inst["type"].startswith("cl-"):
                continue
            sch = _schema(inst["type"])
            reglages = [(r, inst.get("settings", {})) for r in sch.get("settings", [])]
            for b in inst.get("blocks", {}).values():
                bs = next((x for x in sch.get("blocks", []) if x.get("type") == b["type"]), {})
                reglages += [(r, b.get("settings", {})) for r in bs.get("settings", [])]
            fautes += [f"{f.name} {nom}.{r['id']}" for r, valeurs in reglages
                       if r.get("type") in _TEXTES and "default" in r and r["id"] not in valeurs
                       and not str(r["default"]).startswith("/")]  # un chemin n'est pas du texte
    assert fautes == [], fautes


BLOGS_PAR_LANGUE = {"ratgeber": "de", "advies": "nl", "guides": "en"}


def test_blog_indexe_seulement_dans_sa_langue():
    """Lot 2 : un blog par langue ; servi dans une autre langue (racine comprise), il sort de l'index."""
    meta = (THEME / "snippets/cl-meta.liquid").read_text()
    for handle, langue in BLOGS_PAR_LANGUE.items():
        assert re.search(rf"when '{handle}'.*?assign langue_blog = '{langue}'", meta, re.S), handle
    assert re.search(r"assign langue_blog = 'fr'", meta)
    assert re.search(r"request\.page_type == 'article' or request\.page_type == 'blog'.*?"
                     r"request\.locale\.iso_code != langue_blog.*?noindex", meta, re.S)


def test_accueil_montre_le_blog_de_sa_langue():
    g = (THEME / "sections/cl-guides.liquid").read_text()
    for handle, langue in BLOGS_PAR_LANGUE.items():
        assert re.search(rf"when '{langue}'.*?blogs\['{handle}'\]", g, re.S), handle
    assert "request.locale.iso_code == 'fr'" not in g


def test_menu_mene_au_blog_de_sa_langue():
    """Le menu pointe le blog conseils : hors fr, sa colonne liste le blog de la langue et ses liens
    vers la racine du blog y mènent (09/12, le menu allemand ouvrait un article français)."""
    n = (THEME / "snippets/cl-blog-natif.liquid").read_text()
    for handle, langue in BLOGS_PAR_LANGUE.items():
        assert re.search(rf"when '{langue}'.*?'{handle}'", n, re.S), handle
    for f in ["snippets/cl-mega-menu.liquid", "snippets/cl-tiroir-menu.liquid"]:
        assert "blogs[natif].articles" in (THEME / f).read_text(), f
    for f in ["sections/cl-entete.liquid", "snippets/cl-tiroir-menu.liquid", "sections/cl-pied.liquid",
              "snippets/cl-mega-menu.liquid"]:
        bruts = re.findall(r'href="\{\{ (?:link|sous_link)\.url \}\}"', (THEME / f).read_text())
        assert not bruts, (f, bruts)
    assert "blogs[natif]" in (THEME / "sections/cl-plan-du-site.liquid").read_text()


def test_selecteur_pays_en_haut_a_droite():
    """Comme maison-aubeval.com : drapeau, pays · devise, panneau Pays & devise (capture de Raji, 09/12)."""
    e = (THEME / "sections/cl-entete.liquid").read_text()
    droite = e.split('data-cl="loupe"')[0].rsplit('<div style="display: flex; gap: 2px; align-items: center">', 1)[1]
    assert "render 'cl-pays-devise', id: 'pays-entete'" in droite
    assert "localization.country.iso_code" in droite and "localization.country.currency.iso_code" in droite
    assert "details.cl-pdh" in (THEME / "assets/calinuage.js").read_text()


def test_liens_du_corps_gardent_la_langue():
    """Shopify préfixe lui-même les liens de article.content (/fr-be/...) : les repréfixer donnait /fr-be/fr-be/ (09/12)."""
    a = (THEME / "sections/cl-article.liquid").read_text()
    assert "racine_href" not in a
    assert "{{ article.content | replace: '[[PRODUIT]]', encart_produit }}" in a



def test_liens_internes_gardent_la_langue():
    """09/12 : un chemin en dur renvoie le visiteur de /de-de vers la racine française."""
    fautes = [f"{f.name}: {m.group(0)}" for f in FICHIERS_I18N() for m in re.finditer(r'href="/(?!/)[^"\']*"', f.read_text())]
    fautes += [f"{n}: chemin sans routes.root_url" for n, motif in [("cl-panneau-recherche.liquid", r'href="{{ routes\.root_url \| append: p\[1\]'),
                                                                     ("cl-tiroir-menu.liquid", r'href="{{ routes\.root_url \| append: lien_aide')]
               if not re.search(motif, (THEME / "snippets" / n).read_text())]
    assert fautes == [], fautes


if __name__ == "__main__":
    tests = [v for k, v in sorted(globals().items()) if k.startswith("test_") and callable(v)]
    echecs = 0
    for t in tests:
        try:
            t()
            print("OK  ", t.__name__)
        except Exception as e:  # noqa: BLE001
            echecs += 1
            print("FAIL", t.__name__, type(e).__name__, str(e)[:300])
    print(f"{len(tests) - echecs}/{len(tests)} verts")
    sys.exit(1 if echecs else 0)
