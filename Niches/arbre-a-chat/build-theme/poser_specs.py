#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Cable l'accordeon Caracteristiques dans les quatre emplacements de fiche.

Quatre, parce que chaque section rend deux fois la page, desktop et mobile, et
que les deux vivent dans le DOM.

Le geste est toujours le meme : ce qui est en place passe dans la branche
`else` d'un `if`, et le nouvel accordeon prend la branche pleine. Une fiche
sans metachamp tombe dans le `else` et ne change pas d'un octet : c'est ce qui
protege les treize autres fiches.

Les deux sections ne se cablent pas pareil, et c'est le piege de ce script :
  - ch-fiche-produit.liquid porte les accordeons sous leurs propres gardes
    `{%- if dims != blank -%}`. Le groupe a deplacer fait six lignes, gardes
    comprises. Une premiere version n'avait pris que les <details> et laissait
    un `if` sans son `endif`.
  - ch-fiche.liquid (Le Massif) porte deux <details> nus, contenu en dur, et
    son accordeon Dimensions est `open`. Le nouveau ne l'est pas : choix de
    Raji du 20/09, l'accordeon Caracteristiques se comporte comme les autres.

Idempotent : relance sans effet si le cablage est deja pose.

Usage : python3 poser_specs.py --dry-run
        python3 poser_specs.py
"""
import re
import sys
from pathlib import Path

RACINE = Path(__file__).parent

CSS = """
.ch-specs{padding-top:14px}
.ch-specs-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px}
.ch-spec{background:#FDFBF7;border:1px solid #EDE3D3;border-radius:11px;padding:12px 13px}
.ch-spec--full{grid-column:1/-1}
.ch-spec-lab{display:flex;align-items:center;gap:7px;font-size:10.5px;letter-spacing:.07em;text-transform:uppercase;color:#8A7860;font-weight:600;margin-bottom:5px}
.ch-spec-lab svg{width:15px;height:15px;flex-shrink:0;color:#A08A6C}
.ch-spec-val{font-size:14.5px;line-height:1.4;color:#2B1F14;display:block}
.ch-specs-note{font-size:11.5px;color:#8A7860;font-style:italic;margin:12px 0 0;line-height:1.45}
@media(max-width:749px){
.ch-specs-grid{display:block}
.ch-spec{background:none;border:none;border-radius:0;padding:11px 0;border-bottom:1px solid #F0E7D9;display:grid;grid-template-columns:20px 1fr;column-gap:9px;row-gap:2px}
.ch-spec:last-child{border-bottom:none}
.ch-spec-lab{grid-column:1/-1;display:grid;grid-template-columns:20px 1fr;column-gap:9px;align-items:center;text-transform:none;letter-spacing:0;font-size:13px;font-weight:400;margin-bottom:0}
.ch-spec-val{grid-column:1/-1;margin-left:29px;font-weight:500}
}
"""

# ch-fiche-produit : le groupe de six lignes, gardes comprises.
RE_GARDE = re.compile(
    r'(?P<ind>[ \t]*)\{%-\s*if dims != blank\s*-%\}\n'
    r'(?P<dim>.*?)\n[ \t]*\{%-\s*endif\s*-%\}\n'
    r'[ \t]*\{%-\s*if matieres != blank\s*-%\}\n'
    r'(?P<mat>.*?)\n[ \t]*\{%-\s*endif\s*-%\}\n', re.S)


def mesures(details):
    """Desktop ou mobile, lu sur le padding du <details> d'origine."""
    if "padding: 18px 4px" in details:
        return "18px 4px", "15px", "18"
    return "18px 2px", "16px", "20"


def accordeon(ind, details_modele):
    pad, taille, chev = mesures(details_modele)
    return (
        f"{ind}{{%- capture specs_html -%}}{{%- render 'ch-specs', product: product -%}}{{%- endcapture -%}}\n"
        f"{ind}{{%- if specs_html != blank -%}}\n"
        f'{ind}<details class="ch-det" style="border-bottom: 1px solid #E2D7C3; padding: {pad}; display: block;">'
        '<summary><div style="display: flex; justify-content: space-between; align-items: center; gap: 14px;">'
        f'<span style="font-size: {taille}; font-weight: 700;">Caractéristiques</span>'
        f'<svg width="{chev}" height="{chev}" viewBox="0 0 24 24" fill="none" stroke="#2B1F14" '
        'stroke-width="2" stroke-linecap="round" style="flex-shrink: 0;"><path d="M6 9l6 6 6-6"></path></svg>'
        '</div></summary>{{ specs_html }}</details>\n'
        f"{ind}{{%- else -%}}\n")


def cabler_produit(c):
    """Les deux groupes gardes de ch-fiche-produit.liquid."""
    n = 0

    def remplacer(m):
        nonlocal n
        n += 1
        ind = m.group("ind")
        return (accordeon(ind, m.group("dim"))
                + f"{ind}{{%- if dims != blank -%}}\n{m.group('dim')}\n{ind}{{%- endif -%}}\n"
                + f"{ind}{{%- if matieres != blank -%}}\n{m.group('mat')}\n{ind}{{%- endif -%}}\n"
                + f"{ind}{{%- endif -%}}\n")

    return RE_GARDE.sub(remplacer, c), n


def cabler_massif(c):
    """Les deux couples de <details> nus de ch-fiche.liquid."""
    blocs = list(re.finditer(r'<details class="ch-det".*?</details>', c, re.S))
    couples = [(a, b) for a, b in zip(blocs, blocs[1:])
               if ">Dimensions</span>" in a.group(0) and "Matières &amp; entretien" in b.group(0)]
    if len(couples) != 2:
        raise SystemExit(f"ch-fiche.liquid : {len(couples)} couple(s), 2 attendus")
    out, pos = [], 0
    for a, b in couples:
        deb = c.rfind("\n", 0, a.start()) + 1
        ind = c[deb:a.start()]
        out.append(c[pos:deb])
        out.append(accordeon(ind, a.group(0)))
        out.append(ind + a.group(0) + "\n" + ind + b.group(0) + "\n")
        out.append(ind + "{%- endif -%}\n")
        pos = b.end()
        if c[pos:pos + 1] == "\n":
            pos += 1
    out.append(c[pos:])
    return "".join(out), len(couples)


def css(c, chemin):
    if ".ch-specs{" in c:
        return c
    i = c.find(".ch-det[open] > summary svg")
    if i == -1:
        raise SystemExit(f"{chemin} : ancre CSS introuvable")
    fin = c.find("}", i) + 1
    return c[:fin] + CSS + c[fin:]


def main():
    sec = "--dry-run" in sys.argv
    for chemin, cabler in (("sections/ch-fiche-produit.liquid", cabler_produit),
                           ("sections/ch-fiche.liquid", cabler_massif)):
        p = RACINE / chemin
        c = p.read_text(encoding="utf-8")
        if "ch-specs" in c:
            print(f"  {chemin} : deja cable")
            continue
        neuf, n = cabler(c)
        if n != 2:
            raise SystemExit(f"{chemin} : {n} emplacement(s) cable(s), 2 attendus")
        neuf = css(neuf, chemin)
        if not sec:
            p.write_text(neuf, encoding="utf-8")
        else:
            (RACINE / f"apercu-{p.name}").write_text(neuf, encoding="utf-8")
        print(f"  {chemin} : 2 emplacements cables, CSS posee")
    print("dry-run, apercu-*.liquid ecrit a cote" if sec else "ecrit")


if __name__ == "__main__":
    main()
