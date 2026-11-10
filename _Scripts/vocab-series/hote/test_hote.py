import io
import json
import tempfile
import threading
import unittest
from pathlib import Path

import glossaire as g
import hote as h
from test_glossaire import FauxClaude, MiroirClaude, reponse_pour


def messages(flux):
    lecture = io.BytesIO(flux.getvalue())
    sortis = []
    while True:
        m = h.lire_message(lecture)
        if m is None:
            return sortis
        sortis.append(m)


LIGNES = [{"debut": float(i), "fin": i + 0.9, "texte": "line %d" % i} for i in range(12)]


class Trames(unittest.TestCase):
    def test_round_trip_then_none_at_end_of_stream(self):
        flux = io.BytesIO()
        h.ecrire_message(flux, {"type": "a", "mot": "déjà"})
        h.ecrire_message(flux, {"type": "b"})
        flux.seek(0)
        self.assertEqual(h.lire_message(flux), {"type": "a", "mot": "déjà"})
        self.assertEqual(h.lire_message(flux), {"type": "b"})
        self.assertIsNone(h.lire_message(flux))

    def test_length_prefix_is_four_native_bytes(self):
        flux = io.BytesIO()
        h.ecrire_message(flux, {})
        self.assertEqual(flux.getvalue(), (2).to_bytes(4, "little") + b"{}")


class CheminsParDefaut(unittest.TestCase):
    def test_default_paths_avoid_folders_macos_protects_from_chrome_hosts(self):
        # Lancé par Chrome, /usr/bin/python3 se voit refuser Bureau, Documents et Téléchargements (TCC).
        proteges = [Path.home() / d for d in ("Desktop", "Documents", "Downloads")]
        for chemin in (h.DOSSIER_CACHE, h.FICHIER_CONNUS, h.DOSSIER_EXPORT):
            for p in proteges:
                self.assertNotIn(p, [Path(chemin), *Path(chemin).parents], "%s est sous %s" % (chemin, p))

    def test_host_code_does_not_reach_back_into_the_vault(self):
        source = Path(h.__file__).read_text(encoding="utf-8")
        self.assertNotIn("06_ETUDES", source)


class HoteMessages(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.sortie = io.BytesIO()
        self.faux = FauxClaude([])
        self.hote = h.Hote(
            self.sortie,
            dossier_cache=self.tmp / "cache",
            fichier_connus=self.tmp / "series" / "mots-connus.txt",
            dossier_export=self.tmp / "series",
            executer=self.faux,
            claude="/bin/claude",
            aujourdhui=lambda: "2026-09-29",
            travailleurs=1,
        )

    def test_connu_then_connus(self):
        self.hote.traiter({"type": "connu", "mot": "Whatever"})
        self.hote.traiter({"type": "connus"})
        self.assertEqual(messages(self.sortie), [{"type": "connus", "mots": ["whatever"]}] * 2)
        self.assertEqual((self.tmp / "series" / "mots-connus.txt").read_text(), "whatever\n")

    def test_glossaire_sends_cache_first_then_new_chunks_and_saves_them(self):
        g.ecrire_cache(self.tmp / "cache" / "EP1.json", {0: {"traduction": "c", "mots": []}})
        self.faux.reponses = [reponse_pour(range(1, 9)), reponse_pour(range(9, 12))]
        self.hote.traiter({"type": "glossaire", "episode": "EP1", "titre": "T", "lignes": LIGNES, "position": 0})
        self.hote.attendre("EP1")
        sortis = messages(self.sortie)
        self.assertEqual([m["type"] for m in sortis], ["paquet", "paquet", "paquet", "fini"])
        self.assertTrue(all(m["episode"] == "EP1" for m in sortis))
        self.assertEqual(list(sortis[0]["resultats"]), ["0"])
        self.assertEqual(sorted(g.lire_cache(self.tmp / "cache" / "EP1.json")), list(range(12)))

    def test_glossaire_rejects_unsafe_episode_id(self):
        self.hote.traiter({"type": "glossaire", "episode": "../x", "titre": "T", "lignes": LIGNES, "position": 0})
        self.assertEqual(messages(self.sortie)[0]["type"], "erreur")
        self.assertFalse((self.tmp / "x.json").exists())
        self.assertEqual(self.faux.appels, [])

    def test_glossaire_rejects_malformed_lines(self):
        self.hote.traiter({"type": "glossaire", "episode": "EP2", "titre": "T", "lignes": [{"texte": 3}], "position": 0})
        self.assertEqual(messages(self.sortie)[0]["type"], "erreur")

    def test_export_after_glossaire_writes_the_page(self):
        self.faux.reponses = [reponse_pour(range(10)), reponse_pour([10, 11])]
        self.hote.traiter({"type": "glossaire", "episode": "EP1", "titre": "Frieren 3", "lignes": LIGNES, "position": 0})
        self.hote.attendre("EP1")
        self.hote.traiter({"type": "export", "episode": "EP1", "titre": "Frieren 3", "jusqua": 100})
        dernier = messages(self.sortie)[-1]
        self.assertEqual(dernier["type"], "exporte")
        self.assertEqual(Path(dernier["chemin"]), self.tmp / "series" / "2026-09-29-frieren-3.md")
        self.assertIn("**w11**", Path(dernier["chemin"]).read_text())

    def test_export_of_unknown_episode_and_unknown_type_are_errors(self):
        self.hote.traiter({"type": "export", "episode": "NOPE", "titre": "x", "jusqua": 1})
        self.hote.traiter({"type": "danse"})
        self.assertEqual([m["type"] for m in messages(self.sortie)], ["erreur", "erreur"])

    def test_position_moves_the_priority_of_the_running_episode(self):
        self.faux.reponses = [reponse_pour(range(8)), reponse_pour(range(8, 12))]
        self.hote.traiter({"type": "glossaire", "episode": "EP1", "titre": "T", "lignes": LIGNES, "position": 0})
        self.hote.attendre("EP1")
        self.hote.traiter({"type": "position", "episode": "EP1", "position": 7})
        self.assertEqual(self.hote.episodes["EP1"]["planif"].position, 7)

    def test_position_for_an_unknown_episode_is_ignored_silently(self):
        self.hote.traiter({"type": "position", "episode": "NOPE", "position": 3})
        self.assertEqual(messages(self.sortie), [])

    def test_glossaire_again_while_running_moves_the_priority_without_a_second_worker(self):
        libre = threading.Event()

        def lent(cmd, **kw):
            libre.wait(5)
            return MiroirClaude()(cmd, **kw)

        self.hote.executer = lent
        self.hote.traiter({"type": "glossaire", "episode": "EP1", "titre": "T", "lignes": LIGNES, "position": 0})
        premier_fil = self.hote.fils["EP1"]
        self.hote.traiter({"type": "glossaire", "episode": "EP1", "titre": "T", "lignes": LIGNES, "position": 9})
        self.assertIs(self.hote.fils["EP1"], premier_fil)
        self.assertEqual(self.hote.episodes["EP1"]["planif"].position, 9)
        libre.set()
        self.hote.attendre("EP1")
        self.assertEqual(messages(self.sortie)[-1]["type"], "fini")

    def test_two_parallel_workers_by_default(self):
        self.assertEqual(h.Hote(io.BytesIO(), dossier_cache=self.tmp, fichier_connus=self.tmp / "c.txt",
                                dossier_export=self.tmp).travailleurs, 2)

    def test_worker_crash_is_reported_not_silent(self):
        self.faux.reponses = [RuntimeError("kaboom")]
        self.hote.traiter({"type": "glossaire", "episode": "EP3", "titre": "T", "lignes": LIGNES[:1], "position": 0})
        self.hote.attendre("EP3")
        self.assertEqual(messages(self.sortie)[-1]["type"], "erreur")


if __name__ == "__main__":
    unittest.main()
