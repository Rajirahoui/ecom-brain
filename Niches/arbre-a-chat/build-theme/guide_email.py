#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Pose le bloc du guide dans le gabarit « Confirmation de commande ».

Aucune API n'ecrit les gabarits de notification : ce script ne touche pas a la
boutique. Il prend le code du gabarit tel que l'admin le rend, y insere le bloc
(ou remplace celui qui s'y trouve deja, entre ses deux marqueurs) et ecrit le
resultat, a coller dans Parametres > Notifications > Confirmation de commande >
Modifier le code.

Le bloc s'affiche seulement si la commande contient un arbre : c'est la promesse
du site (« chaque arbre »), et le guide ne parle que de ca. Il pointe sur le lien
stable de `guide_heberger.py`, pas sur le CDN.

Usage : python3 guide_email.py <gabarit_lu.liquid> <gabarit_a_coller.liquid>
        python3 guide_email.py --controler <gabarit_lu.liquid>
"""
import sys
from pathlib import Path

DEBUT = "{% comment %} CHATELIERS guide debut : pose par build-theme/guide_email.py {% endcomment %}"
FIN = "{% comment %} CHATELIERS guide fin {% endcomment %}"

# Le bloc se glisse avant la section que ce titre ouvre.
REPERE = "<h3>Résumé de la commande</h3>"
SECTION = '<table class="row section">'

BLOC = DEBUT + """
{% assign ch_guide = false %}
{% for line in subtotal_line_items %}
  {% if line.product.type contains 'Arbre' %}{% assign ch_guide = true %}{% endif %}
{% endfor %}
{% if ch_guide %}
          <table class="row section">
  <tr>
    <td class="section__cell">
      <center>
        <table class="container">
          <tr>
            <td>
              <h3>Votre guide « Les 7 premiers jours »</h3>
              <p>Un geste par jour pour aider votre chat à adopter son arbre. Vous pouvez le lire dès maintenant, avant l'arrivée du colis.</p>
              <table class="button main-action-cell" style="margin-top: 20px;">
                <tr>
                  <td class="button__cell"><a href="https://chateliers.com/guide-pdf" class="button__text">Télécharger le guide (PDF)</a></td>
                </tr>
              </table>
              <p style="margin-top: 20px;">Il se lit aussi <a href="https://chateliers.com/pages/guide-7-premiers-jours">en ligne</a>.</p>
            </td>
          </tr>
        </table>
      </center>
    </td>
  </tr>
</table>
{% endif %}
""" + FIN + "\n\n"


def retirer(gabarit):
    """Le gabarit sans le bloc, qu'il y soit ou non."""
    if DEBUT not in gabarit:
        return gabarit
    avant, reste = gabarit.split(DEBUT, 1)
    if FIN not in reste:
        raise ValueError("marqueur de debut sans marqueur de fin")
    apres = reste.split(FIN, 1)[1]
    return avant + apres.lstrip("\n")


def poser(gabarit):
    """Le gabarit avec exactement un bloc, juste avant le resume de commande."""
    nu = retirer(gabarit)
    if nu.count(REPERE) != 1:
        raise ValueError(f"repere attendu une fois, trouve {nu.count(REPERE)} : {REPERE}")
    section = nu.rfind(SECTION, 0, nu.index(REPERE))
    if section < 0:
        raise ValueError("section du resume introuvable")
    debut_ligne = nu.rfind("\n", 0, section) + 1
    return nu[:debut_ligne] + BLOC + nu[debut_ligne:]


def controler(gabarit):
    """Les ecarts entre le gabarit lu et ce que `poser` aurait ecrit."""
    ecarts = []
    if gabarit.count(DEBUT) != 1 or gabarit.count(FIN) != 1:
        ecarts.append(f"marqueurs : {gabarit.count(DEBUT)} debut, {gabarit.count(FIN)} fin")
    elif gabarit != poser(gabarit):
        ecarts.append("le bloc en place differe de celui du script")
    return ecarts


def main():
    a = sys.argv[1:]
    if len(a) == 2 and a[0] == "--controler":
        ecarts = controler(Path(a[1]).read_text())
        print("\n".join(ecarts) if ecarts else "bloc en place, conforme")
        sys.exit(1 if ecarts else 0)
    if len(a) != 2:
        sys.exit(__doc__)
    lu = Path(a[0]).read_text()
    neuf = poser(lu)
    Path(a[1]).write_text(neuf)
    print(f"{a[1]} : {len(neuf)} caracteres, {len(neuf) - len(retirer(lu))} ajoutes")


if __name__ == "__main__":
    main()
