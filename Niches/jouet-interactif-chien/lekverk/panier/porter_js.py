"""Porte la partie « panier latéral » de assets/tb-pavane.js (boutique tabourets) vers assets/tdnp-panier.js (Tildane).
    python -I -X utf8 panier/porter_js.py      (depuis lekverk/)"""
import re
from pathlib import Path

ICI = Path(__file__).resolve().parent
src = (ICI.parent / 'panier-tabouret/assets/tb-pavane.js').read_text(encoding='utf-8')
js = src[:src.find('  /* ================= Header')]
js = re.sub(r'^/\*.*?\*/\n', (
    "/* tdnp-panier.js — panier latéral Tildane (Raji 17/11), repris du panier de la boutique tabourets\n"
    "   (assets/tb-pavane.js, lui-même calqué sur maisonpavane.com). Chargé en defer par layout/theme.liquid.\n"
    "   Sans JavaScript, tout marche quand même : l'icône panier et « Ajouter au panier » mènent à la page /cart. */\n"),
    js, count=1, flags=re.S)
js = js.replace('data-tb-', 'data-tdnp-').replace("'tb-panier'", "'tdnp-panier'").replace('tb-', 'tdnp-')
LIEN = "'header a[href=\"' + RACINE + 'cart\"][aria-label^=\"Panier\"]'"
js = js.replace("$('.tdnp-hdr a.tdnp-panier')", '$(' + LIEN + ')')
js = js.replace("t.closest('.tdnp-hdr a.tdnp-panier')", 't.closest(' + LIEN + ')')
nouvelle_pastille = (
    "    lien.setAttribute('aria-label', 'Panier (' + n + ')');\n"
    "    var p = $('.tdn-header__bulle', lien);\n"
    "    if (n > 0 && !p) { p = document.createElement('span'); p.className = 'tdn-header__bulle'; lien.appendChild(p); }\n"
    "    if (p) { if (n > 0) p.textContent = n; else p.parentNode.removeChild(p); }\n")
js, nb = re.subn(r"    lien\.setAttribute\('aria-label', 'Panier, ' \+ n.*?if \(n === 0 && p\) p\.remove\(\);\n",
                 lambda m: nouvelle_pastille, js, flags=re.S)
assert nb == 1, 'pastille non remplacée'
js = js.replace("[f.querySelector('[type=submit]')].concat($$('.collante .btn'))", "[f.querySelector('[type=submit]')]")
js = js.rstrip() + '\n})();\n'
reste = [m.start() for m in re.finditer(r'(?<!tdnp-)\btb-', js)]
assert not reste, reste
(ICI / 'assets/tdnp-panier.js').write_text(js, encoding='utf-8')
print(len(js), 'caractères')
