#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Verifie le snippet d'accordeon des formules et son branchement sur les gabarits.

Usage : python3 verif_formules.py
Sortie : une ligne par check, code 1 si au moins un echoue.
"""
import glob
import re
import sys
from pathlib import Path

RACINE = Path(__file__).parent
SRC = RACINE / "snippets" / "ch-formules.liquid"
S = SRC.read_text(encoding="utf-8")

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
