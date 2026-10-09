#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Le bloc du guide se pose une fois, au bon endroit, et se rejoue sans doublon."""
import unittest
from pathlib import Path

import guide_email as g

SAUVEGARDE = Path(__file__).parent / "backup-notifications" / "order_confirmation.2026-10-03.avant.liquid"

MINI = """<p>{{ email_body }}</p>
          <table class="row section">
  <tr><td><h3>Résumé de la commande</h3></td></tr>
</table>
          <table class="row section">
  <tr><td><h3>Informations client</h3></td></tr>
</table>
"""


class Poser(unittest.TestCase):
    def test_le_bloc_precede_le_resume(self):
        neuf = g.poser(MINI)
        self.assertLess(neuf.index(g.DEBUT), neuf.index(g.REPERE))
        self.assertLess(neuf.index("{{ email_body }}"), neuf.index(g.DEBUT))
        self.assertLess(neuf.index(g.FIN), neuf.index(g.REPERE))

    def test_la_section_du_resume_reste_entiere(self):
        neuf = g.poser(MINI)
        apres = neuf.split(g.FIN, 1)[1]
        self.assertTrue(apres.lstrip("\n").startswith('          <table class="row section">'))

    def test_rejouer_ne_double_pas(self):
        une = g.poser(MINI)
        self.assertEqual(g.poser(une), une)
        self.assertEqual(une.count(g.DEBUT), 1)

    def test_retirer_rend_l_original(self):
        self.assertEqual(g.retirer(g.poser(MINI)), MINI)

    def test_un_bloc_modifie_a_la_main_est_remplace(self):
        trafique = g.poser(MINI).replace("Télécharger le guide (PDF)", "Cliquez ici")
        self.assertEqual(g.controler(trafique), ["le bloc en place differe de celui du script"])
        self.assertEqual(g.poser(trafique), g.poser(MINI))

    def test_sans_repere_on_refuse(self):
        with self.assertRaises(ValueError):
            g.poser("<p>rien</p>")

    def test_debut_sans_fin_on_refuse(self):
        with self.assertRaises(ValueError):
            g.poser(g.DEBUT + MINI)


class Bloc(unittest.TestCase):
    def test_liquid_equilibre(self):
        for ouvre, ferme in (("{% if ", "{% endif %}"), ("{% for ", "{% endfor %}"),
                             ("<table", "</table>"), ("<tr>", "</tr>"), ("<td", "</td>")):
            self.assertEqual(g.BLOC.count(ouvre), g.BLOC.count(ferme), ouvre)

    def test_lien_stable_et_pas_le_cdn(self):
        self.assertIn('href="https://chateliers.com/guide-pdf"', g.BLOC)
        self.assertNotIn("cdn.shopify.com", g.BLOC)

    def test_aucun_tiret_cadratin(self):
        self.assertNotIn("—", g.BLOC)
        self.assertNotIn("–", g.BLOC)


@unittest.skipUnless(SAUVEGARDE.exists(), "sauvegarde du gabarit absente")
class GabaritReel(unittest.TestCase):
    def test_sur_le_gabarit_de_la_boutique(self):
        lu = SAUVEGARDE.read_text()
        neuf = g.poser(lu)
        self.assertEqual(g.retirer(neuf), lu)
        self.assertEqual(g.controler(neuf), [])
        self.assertEqual(len(neuf) - len(lu), len(g.BLOC))


if __name__ == "__main__":
    unittest.main()
