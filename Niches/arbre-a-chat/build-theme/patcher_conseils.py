#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Pose le bloc Conseils dynamique sur la section d'accueil.

La section duplique tout son markup en deux branches (.ch-desk, .ch-mob). Le
bloc CONSEILS statique (Maine Coon, « Lire le guide » sans lien) existe dans
chacune. On le retire des deux, on scinde chaque wrapper juste avant la
newsletter, et on rend le snippet ch-conseils-cartes UNE fois entre les deux
moities : diff(desk) diff(mob) [conseils] nl(desk) nl(mob). Le snippet porte
ses propres media queries, il n'a pas besoin des wrappers.

Les ancres sont des textes, pas des numeros de ligne : si le fichier a bouge,
le patch refuse au lieu de couper au mauvais endroit.

Usage :
    python3 patcher_conseils.py            # simulation : imprime le plan des blocs
    python3 patcher_conseils.py --ecrire   # sauvegarde puis ecrit sections/ch-accueil.liquid
"""
import re
import shutil
import sys
from datetime import date
from pathlib import Path

RACINE = Path(__file__).parent
CIBLE = RACINE / "sections" / "ch-accueil.liquid"
ANCRE_STATIQUE = "Le marché vend du « XXL »"
ANCRE_NEWSLETTER = "Les prochains meubles"
RENDER = "{% render 'ch-conseils-cartes' %}"


def _debut_bloc(lignes, i):
    """Remonte depuis la ligne i jusqu'au debut du bloc de premier niveau
    de la branche : deux espaces d'indentation puis <div style="background:"""
    while i >= 0 and not re.match(r'^  <div style="background:', lignes[i]):
        i -= 1
    if i < 0:
        raise ValueError("debut de bloc introuvable")
    return i


def _fin_bloc(lignes, debut):
    """Ligne (incluse) qui referme le bloc ouvert en `debut`, par equilibrage."""
    depth = 0
    for j in range(debut, len(lignes)):
        depth += lignes[j].count("<div") - lignes[j].count("</div>")
        if depth == 0:
            return j
    raise ValueError("bloc jamais referme")


def _retirer_statique(lignes, branche):
    """Retire le bloc statique de la branche (`desk` ou `mob`)."""
    occ = [i for i, l in enumerate(lignes) if ANCRE_STATIQUE in l]
    if not occ:
        raise ValueError("deja patche : bloc statique absent")
    i = occ[0] if branche == "desk" else occ[-1]
    d = _debut_bloc(lignes, i)
    f = _fin_bloc(lignes, d)
    # la ligne vide qui suit le bloc part avec lui
    if f + 1 < len(lignes) and lignes[f + 1].strip() == "":
        f += 1
    return lignes[:d] + lignes[f + 1:]


def _scinder(lignes, wrapper, ordre):
    """Insere `</div>` + marqueur + `<div class="wrapper">` juste avant le bloc
    newsletter de la branche. `ordre` = 0 pour desk, 1 pour mob."""
    occ = [i for i, l in enumerate(lignes) if ANCRE_NEWSLETTER in l]
    if len(occ) != 2:
        raise ValueError(f"{len(occ)} bloc(s) newsletter, 2 attendus")
    d = _debut_bloc(lignes, occ[ordre])
    marqueur = f"__SCISSION_{wrapper}__"
    return lignes[:d] + ["</div>", marqueur, f'<div class="{wrapper}">'] + lignes[d:]


def transformer(texte):
    lignes = texte.split("\n")
    if lignes.count('<div class="ch-desk">') != 1 or lignes.count('<div class="ch-mob">') != 1:
        raise ValueError("deja patche : wrappers deja scindes")
    lignes = _retirer_statique(lignes, "desk")
    lignes = _retirer_statique(lignes, "mob")
    lignes = _scinder(lignes, "ch-desk", 0)
    lignes = _scinder(lignes, "ch-mob", 1)
    # On veut : desk1 mob1 RENDER desk2 mob2. Apres scission on a
    # desk1 [S] desk2 mob1 [S] mob2 : on deplace mob1 devant desk2.
    i_sd = lignes.index("__SCISSION_ch-desk__")
    i_mob = lignes.index('<div class="ch-mob">')          # ouverture du wrapper mob (mob1)
    i_sm = lignes.index("__SCISSION_ch-mob__")
    desk1 = lignes[:i_sd]                                  # ... </div>  (desk1 referme)
    desk2 = lignes[i_sd + 1:i_mob]                         # <div class="ch-desk"> ... </div>
    mob1 = lignes[i_mob:i_sm]                              # <div class="ch-mob"> ... </div>
    mob2 = lignes[i_sm + 1:]                               # <div class="ch-mob"> ... reste du fichier
    return "\n".join(desk1 + mob1 + ["", RENDER, ""] + desk2 + mob2)


def main():
    src = CIBLE.read_text(encoding="utf-8")
    out = transformer(src)
    print(f"{len(src.splitlines())} -> {len(out.splitlines())} lignes")
    for i, l in enumerate(out.splitlines(), 1):
        if (re.match(r'^(</?div class="ch-(desk|mob)">|</div>|\{% render)', l)
                or "Ce qui fait la différence" in l or ANCRE_NEWSLETTER in l):
            print(f"  {i:4} {l.strip()[:90]}")
    if "--ecrire" in sys.argv:
        sauv = RACINE / f"backup-accueil-{date.today().isoformat()}"
        sauv.mkdir(exist_ok=True)
        shutil.copy(CIBLE, sauv / CIBLE.name)
        CIBLE.write_text(out, encoding="utf-8")
        print(f"ecrit : {CIBLE}  (sauvegarde : {sauv / CIBLE.name})")
    else:
        print("\nsimulation, rien ecrit (--ecrire pour appliquer)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
