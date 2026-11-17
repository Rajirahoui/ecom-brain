"""Porte le style du panier latéral de la boutique tabourets (règles « panier » de assets/tb-pavane.css, extraites
dans panier-tabouret/panier.css) vers assets/tdnp-panier.css, aux couleurs Tildane, + les ajouts du 17/11.
    python -I -X utf8 panier/porter_css.py      (depuis lekverk/)"""
import re
from pathlib import Path

ICI = Path(__file__).resolve().parent
css = (ICI.parent / 'panier-tabouret/panier.css').read_text(encoding='utf-8')
# on garde le tiroir, pas la page panier (.tb-pp) ni ses media queries
lignes = []
for bloc in re.split(r'\n(?=\.tb |/\*|@media|@keyframes)', css):
    if 'tb-pp' in bloc and not re.search(r'\.tb-tp-(?!.*tb-pp)', bloc.split('{')[0]):
        continue
    if bloc.startswith('@media') and 'tb-pp' in bloc:
        continue
    lignes.append(bloc)
css = '\n'.join(lignes)
css = css.replace('.tb .btn', '.tdn-pan .tdnp-btn').replace('.btn-sec', '.tdnp-btn-sec').replace('.btn-noir', '.tdnp-btn-noir')
css = css.replace('.tb ', '.tdn-pan ').replace('tb-', 'tdnp-')

TETE = """/* tdnp-panier.css — panier latéral Tildane (Raji 17/11), style repris du panier de la boutique tabourets
   (assets/tb-pavane.css, partie « panier »), aux couleurs de Tildane. Généré par panier/porter_css.py. */
.tdn-pan{--blanc:#FFF9EF;--noir:#171717;--gris:#6a675f;--creme:#F3EBDD;--trait:#E4D9C7;--jaune:#FFE343;--vert:#315e49;
  --titre:Poppins,system-ui,sans-serif;--tdnp-courbe-tiroir:cubic-bezier(.7,0,.2,1);--tdnp-anim:.6s cubic-bezier(.3,1,.3,1);
  font-family:Poppins,system-ui,sans-serif}
.tdn-pan *,.tdn-pan *::before,.tdn-pan *::after{box-sizing:border-box}
.tdn-pan p,.tdn-pan ul{margin:0;padding:0}
.tdn-pan button{background:none;border:0;padding:0;font:inherit;color:inherit;cursor:pointer}
.tdn-pan a{color:inherit}
.tdn-pan svg{display:block}
.tdn-pan .visually-hidden{position:absolute!important;width:1px!important;height:1px!important;margin:-1px!important;padding:0!important;overflow:hidden!important;clip:rect(0 0 0 0)!important;white-space:nowrap!important;border:0!important}
.tdn-pan .tdnp-lien{text-decoration:underline;text-underline-offset:3px}
.tdn-pan .tdnp-champ{width:100%;min-height:46px;border:1px solid var(--trait);border-radius:8px;padding:0 14px;font:inherit;font-size:15px;color:var(--noir);background:#fff}
.tdn-pan .tdnp-btn{position:relative;display:inline-flex;align-items:center;justify-content:center;gap:8px;min-height:52px;padding:0 18px;border-radius:12px;font-size:16px;font-weight:700;text-decoration:none;cursor:pointer;line-height:1.2;text-align:center}
.tdn-pan .tdnp-btn-jaune{width:100%;background:var(--jaune);color:var(--noir);border:2px solid var(--noir);box-shadow:0 4px 0 var(--noir)}
.tdn-pan .tdnp-btn-jaune:hover{transform:translateY(1px);box-shadow:0 3px 0 var(--noir)}
.tdn-pan .tdnp-btn-noir{background:var(--noir);color:#fff;border:2px solid var(--noir)}
@keyframes tdnp-rotator{0%{transform:rotate(0)}to{transform:rotate(270deg)}}
@keyframes tdnp-dash{0%{stroke-dashoffset:280}50%{stroke-dashoffset:75;transform:rotate(135deg)}to{stroke-dashoffset:280;transform:rotate(450deg)}}
"""
AJOUTS = """
/* ---- Ajouts Tildane du 17/11 ---- */
.tdn-pan .tdnp-tp-titre{font-weight:700;letter-spacing:-.02em}
.tdn-pan .tdnp-tp-nb{display:inline-grid;place-items:center;min-width:26px;height:26px;padding:0 7px;border-radius:999px;background:var(--jaune);font-size:14px;font-weight:700;letter-spacing:0}
.tdn-pan .tdnp-tp-bandeau{flex:none;padding:0 16px 10px}
.tdn-pan .tdnp-tp-bandeau img{display:block;width:100%;max-width:300px;height:auto;margin:0 auto}
.tdn-pan .tdnp-tp-prix s{margin-left:6px;color:var(--gris);font-weight:400}
.tdn-pan .tdnp-tp-recap{display:grid;gap:8px}
.tdn-pan .tdnp-tp-economie{display:flex;justify-content:space-between;align-items:center;padding:8px 12px;border-radius:8px;background:#E5F0E3;color:var(--vert);font-size:15px;font-weight:600}
.tdn-pan .tdnp-tp-economie b{font-weight:800}
.tdn-pan .tdnp-tp-note{margin-top:-4px;font-size:14px;color:var(--vert);font-weight:600}
.tdn-pan .tdnp-tp-boutons .tdnp-btn{width:100%}
.tdn-pan .tdnp-tp-reass svg{color:var(--vert)}
.tdn-pan .tdnp-tp-paiements{list-style:none;display:flex;flex-wrap:nowrap;justify-content:center;align-items:center;gap:4px}
.tdn-pan .tdnp-tp-paiements li{flex:0 1 34px;min-width:0;display:flex}
.tdn-pan .tdnp-tp-paiements svg{display:block;width:100%;height:auto;aspect-ratio:38/24}
.tdn-pan .tdnp-tp-vide{display:grid;justify-items:center;gap:20px;text-align:center;padding:30px 20px}
.tdn-pan .tdnp-tp-vide .tdnp-btn{max-width:320px}
.tdn-pan .tdnp-qte{border-radius:8px}
/* Roue de chargement aussi dans le bouton « Ajouter au panier » de la fiche (hors du tiroir) */
.tdnp-charge{position:relative;color:transparent!important;pointer-events:none}
.tdnp-charge>*:not(.tdnp-roue){opacity:0}
.tdnp-roue{position:absolute;left:50%;top:50%;width:22px;height:22px;margin:-11px 0 0 -11px;color:#171717;z-index:1}
.tdnp-roue svg{width:100%;height:100%;animation:tdnp-rotator 1.4s linear infinite}
.tdnp-roue circle{fill:none;stroke:currentColor;stroke-width:3;stroke-linecap:round;stroke-dasharray:280;stroke-dashoffset:0;transform-origin:center;animation:tdnp-dash 1.4s ease-in-out infinite}
@media (max-width:480px){.tdn-pan .tdnp-tp-bandeau img{max-width:250px}.tdn-pan .tdnp-tp-pied{padding:14px 16px 18px;gap:12px}.tdn-pan .tdnp-tp-bandeau{padding:0 12px 6px}.tdn-pan .tdnp-tp-contenu{overflow-y:auto;overscroll-behavior:contain}.tdn-pan .tdnp-tp-corps{flex:none;overflow:visible;min-height:auto}.tdn-pan .tdnp-tp-pied{margin-top:auto}}
"""
(ICI / 'assets/tdnp-panier.css').write_text(TETE + css + AJOUTS, encoding='utf-8')
reste = re.findall(r'(?<![\w-])tb-|\.tb\b', css)
print(len(TETE + css + AJOUTS), 'caractères ; restes tb :', reste)
