"""Moteur et gate de la passe SEO format Jotaro (plan du 28/10)."""
import json
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "donnees"))
import seo_jotaro as sj

# html : marquage maison vers HTML
assert sj.html([("p", "Un **doudou lapin** de __30 x 30 cm__, voir [les doudous plats](/collections/doudou-plat).")]) == \
    '<p>Un <strong>doudou lapin</strong> de <b>30 x 30 cm</b>, voir <a href="/collections/doudou-plat">les doudous plats</a>.</p>'
assert sj.html([("h2", "Un titre"), ("h3", "Une question ?"), ("ul", ["a & b", "c"])]) == \
    "<h2>Un titre</h2><h3>Une question ?</h3><ul><li>a &amp; b</li><li>c</li></ul>"

# rich : même contenu en rich text Shopify
r = json.loads(sj.rich([("h3", "Pourquoi ?"), ("p", "Le **doudou** et [la suite](/collections/doudou).")]))
assert r["type"] == "root"
assert r["children"][0] == {"type": "heading", "level": 3, "children": [{"type": "text", "value": "Pourquoi ?"}]}
assert r["children"][1]["children"] == [
    {"type": "text", "value": "Le "}, {"type": "text", "value": "doudou", "bold": True}, {"type": "text", "value": " et "},
    {"type": "link", "url": "/collections/doudou", "children": [{"type": "text", "value": "la suite"}]},
    {"type": "text", "value": "."}]

# texte : mots comptés sans marquage
assert sj.texte([("p", "Un **doudou** [ici](/collections/x).")]) == "Un doudou ici."

# gate_fiche
mot = "câlin "
bon = [("ul", ["Taille : 30 x 30 cm"]), ("h2", "Le doudou plat qui suit partout"),
       ("p", "Ce **doudou lapin** en **gaze de coton** se range dans [les doudous plats](/collections/doudou-plat). " + mot * 80),
       ("h3", "Pourquoi le prendre en double ?"), ("p", mot * 60)]
assert sj.gate_fiche(bon, "Taille : 30 x 30 cm", "Doudou plat lapin petites fleurs") == [], sj.gate_fiche(bon, "30 x 30 cm", "x")
fautes = " | ".join(sj.gate_fiche([("h2", "Doudou **plat**"), ("p", "Il mesure 45 cm — oui.")], "30 cm", "Doudou plat"))
for attendu in ("mots", "strong", "gras dans un titre", "tiret", "chiffre absent : 45", "aucun lien", "H2 = H1"):
    assert attendu in fautes, (attendu, fautes)

# gate_meta
assert sj.gate_meta("Doudou plat lapin en gaze | Calinuage", "Offrir un doudou plat en gaze de coton, 30 x 30 cm.") == []
f = " | ".join(sj.gate_meta("x" * 71, "Une grande oie. " + "y" * 150))
assert "title" in f and "155" in f and "infinitif" in f, f

# gate_collection
vues = {"comment laver un doudou ?"}
blocs = [("p", "Le **doudou** et le **doudou plat**, voir [a](/collections/a) et [b](/collections/b). " + mot * 200)] + \
        [x for q in ("Quel doudou choisir ?", "À quel âge ?", "Combien de doudous ?") for x in (("h3", q), ("p", mot * 20))]
assert sj.gate_collection(blocs, set(vues)) == [], sj.gate_collection(blocs, set(vues))
f = " | ".join(sj.gate_collection([("h3", "Comment laver un doudou ?"), ("p", "court")], set(vues)))
for attendu in ("H3", "déjà utilisée", "strong", "liens", "mots"):
    assert attendu in f, (attendu, f)

# repli des générateurs : sans texte Jotaro, le défaut passe
assert sj.description_fiche("handle-inconnu", "<p>ancien</p>") == "<p>ancien</p>"
print("test_seo_jotaro : ok")
