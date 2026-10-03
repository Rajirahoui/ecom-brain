#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tests de lier_lot6.inserer : le lien de desambiguisation se pose une fois, au bon endroit."""
import unittest

from lier_lot6 import inserer

CORPS = (
    "<p>Intro.</p>\n"
    "<h2>Premiere section</h2>\n<p>Texte.</p>\n"
    "<h2>Nos arbres</h2>\n<p>Chute.</p>\n"
)
PHRASE = '<p>Voir le <a href="/blogs/conseils/griffoir-chat-gifi">griffoir chat chez Gifi</a>.</p>'


class TestInserer(unittest.TestCase):
    def test_pose_avant_la_derniere_h2(self):
        neuf = inserer(CORPS, "griffoir-chat-gifi", PHRASE)
        self.assertIn(PHRASE + "\n\n<h2>Nos arbres</h2>", neuf)
        self.assertLess(neuf.index("<h2>Premiere section</h2>"), neuf.index(PHRASE))

    def test_idempotent(self):
        une_fois = inserer(CORPS, "griffoir-chat-gifi", PHRASE)
        self.assertIsNone(inserer(une_fois, "griffoir-chat-gifi", PHRASE))

    def test_lien_deja_present_ailleurs(self):
        deja = CORPS.replace("Texte.", 'Texte, <a href="/blogs/conseils/griffoir-chat-gifi">ici</a>.')
        self.assertIsNone(inserer(deja, "griffoir-chat-gifi", PHRASE))

    def test_refuse_un_corps_sans_h2(self):
        with self.assertRaises(ValueError):
            inserer("<p>Rien.</p>", "griffoir-chat-gifi", PHRASE)

    def test_ne_perd_aucun_caractere(self):
        neuf = inserer(CORPS, "griffoir-chat-gifi", PHRASE)
        self.assertEqual(neuf.replace(PHRASE + "\n\n", ""), CORPS)


if __name__ == "__main__":
    unittest.main()
