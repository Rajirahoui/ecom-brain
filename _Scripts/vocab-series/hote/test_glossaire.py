import json
import os
import pwd
import subprocess
import tempfile
import threading
import unittest
from pathlib import Path
from unittest import mock

import glossaire as g


def sortie(lignes, **extra):
    d = {"type": "result", "is_error": False, "structured_output": {"lignes": lignes}}
    d.update(extra)
    return json.dumps(d)


class FauxClaude:
    """Remplace subprocess.run : rend une sortie par appel, dans l'ordre."""

    def __init__(self, reponses):
        self.reponses = list(reponses)
        self.appels = []

    def __call__(self, cmd, **kw):
        self.appels.append({"cmd": cmd, **kw})
        r = self.reponses.pop(0)
        if isinstance(r, Exception):
            raise r
        code, stdout = r
        return subprocess.CompletedProcess(cmd, code, stdout=stdout, stderr="boom" if code else "")


class MiroirClaude:
    """Répond pour exactement les lignes du prompt, quel que soit l'ordre des appels."""

    def __call__(self, cmd, **kw):
        indices = [int(l.split(":")[0]) for l in kw["input"].split("Lignes :")[1].strip().splitlines()]
        return subprocess.CompletedProcess(cmd, 0, stdout=reponse_pour(indices)[1], stderr="")


def reponse_pour(indices):
    return (0, sortie([{"i": i, "traduction": "fr %d" % i, "mots": [{"en": "w%d" % i, "fr": "m%d" % i}]} for i in indices]))


LIGNES = [{"debut": float(i), "fin": i + 0.9, "texte": "line %d" % i} for i in range(100)]


class Planificateur(unittest.TestCase):
    def test_starts_small_where_raji_watches_then_big_ahead_then_behind(self):
        p = g.Planificateur(100, position=60)
        self.assertEqual(p.prochain(), list(range(60, 68)))
        self.assertEqual(p.prochain(), list(range(68, 100)))
        self.assertEqual(p.prochain(), list(range(0, 40)))
        self.assertEqual(p.prochain(), list(range(40, 60)))
        self.assertEqual(p.prochain(), [])

    def test_a_seek_moves_the_next_chunk_to_the_new_position(self):
        p = g.Planificateur(100, position=0)
        p.prochain()
        p.deplacer(70)
        self.assertEqual(p.prochain(), list(range(70, 78)))

    def test_cached_lines_are_skipped(self):
        p = g.Planificateur(20, position=0, deja=range(0, 5))
        self.assertEqual(p.prochain(), list(range(5, 13)))

    def test_failed_lines_are_not_retried_forever(self):
        p = g.Planificateur(10, position=0)
        premier = p.prochain()
        p.terminer(premier, {0, 1, 2})
        self.assertEqual(p.prochain(), [8, 9])
        self.assertEqual(p.prochain(), [])

    def test_position_is_clamped(self):
        self.assertEqual(g.Planificateur(10, position=50).position, 9)
        self.assertEqual(g.Planificateur(10, position=-4).position, 0)
        self.assertEqual(g.Planificateur(10, position="x").position, 0)
        self.assertEqual(g.Planificateur(0, position=3).prochain(), [])

    def test_concurrent_workers_get_disjoint_chunks_covering_everything(self):
        p = g.Planificateur(500, position=123)
        pris = []

        def travailleur():
            while True:
                paquet = p.prochain()
                if not paquet:
                    return
                pris.extend(paquet)
                p.terminer(paquet, set(paquet))

        fils = [threading.Thread(target=travailleur) for _ in range(6)]
        for f in fils:
            f.start()
        for f in fils:
            f.join()
        self.assertEqual(sorted(pris), list(range(500)))


class ConstruirePrompt(unittest.TestCase):
    def test_contains_asked_lines_and_known_words_only(self):
        prompt = g.construire_prompt(LIGNES, [3, 4], {"whatever", "thing"})
        self.assertIn("3: line 3", prompt)
        self.assertIn("4: line 4", prompt)
        self.assertNotIn("5: line 5", prompt)
        self.assertIn("thing, whatever", prompt)

    def test_mentions_level_and_context_meaning(self):
        prompt = g.construire_prompt(LIGNES, [0], set())
        self.assertIn("A2", prompt)
        self.assertIn("dans cette phrase", prompt)

    def test_asks_for_a_word_by_word_breakdown_even_on_short_lines(self):
        prompt = g.construire_prompt(LIGNES, [0], set())
        self.assertIn("mot par mot", prompt)
        self.assertIn("même les lignes courtes", prompt)
        self.assertNotIn("très basiques", prompt)


class LireSortie(unittest.TestCase):
    def test_reads_structured_output(self):
        r = g.lire_sortie(sortie([{"i": 2, "traduction": "Bonjour", "mots": [{"en": "hi", "fr": "salut"}]}]))
        self.assertEqual(r, {2: {"traduction": "Bonjour", "mots": [{"en": "hi", "fr": "salut"}]}})

    def test_keeps_the_british_form_when_given(self):
        r = g.lire_sortie(sortie([{"i": 0, "traduction": "t", "mots": [
            {"en": "apartment", "fr": "appartement", "uk": "flat"},
            {"en": "go", "fr": "aller", "uk": ""},
            {"en": "color", "fr": "couleur", "uk": 3},
        ]}]))
        self.assertEqual(r[0]["mots"], [
            {"en": "apartment", "fr": "appartement", "uk": "flat"},
            {"en": "go", "fr": "aller"},
            {"en": "color", "fr": "couleur"},
        ])

    def test_schema_and_prompt_ask_for_the_british_form(self):
        self.assertIn("uk", g.SCHEMA["properties"]["lignes"]["items"]["properties"]["mots"]["items"]["properties"])
        prompt = g.construire_prompt(LIGNES, [0], set())
        self.assertIn("britannique", prompt)
        self.assertIn('"uk"', prompt)

    def test_drops_malformed_items_keeps_good_ones(self):
        r = g.lire_sortie(sortie([{"i": "x"}, {"i": 1, "traduction": "ok", "mots": [{"en": "a"}, {"en": "b", "fr": "c"}]}]))
        self.assertEqual(r, {1: {"traduction": "ok", "mots": [{"en": "b", "fr": "c"}]}})

    def test_raises_on_error_flag(self):
        with self.assertRaises(g.ErreurClaude):
            g.lire_sortie(json.dumps({"is_error": True, "result": "limit reached"}))

    def test_raises_on_bad_json_or_missing_output(self):
        for mauvais in ("not json", json.dumps({"is_error": False}), sortie("nope"), sortie([{"i": "x"}])):
            with self.assertRaises(g.ErreurClaude):
                g.lire_sortie(mauvais)


class AppelerClaude(unittest.TestCase):
    def test_runs_headless_in_the_given_folder_with_prompt_on_stdin(self):
        faux = FauxClaude([(0, "OUT")])
        self.assertEqual(g.appeler_claude("PROMPT", "/tmp/x", executer=faux, claude="/bin/claude"), "OUT")
        appel = faux.appels[0]
        self.assertEqual(appel["cmd"][:2], ["/bin/claude", "-p"])
        for drapeau in ("--setting-sources", "--strict-mcp-config", "--tools", "--no-session-persistence", "--json-schema"):
            self.assertIn(drapeau, appel["cmd"])
        self.assertEqual(appel["input"], "PROMPT")
        self.assertEqual(appel["cwd"], "/tmp/x")
        self.assertIn("/bin", appel["env"]["PATH"].split(":"))

    def test_sets_user_and_logname_when_missing_so_the_keychain_login_is_found(self):
        faux = FauxClaude([(0, "OUT")])
        with mock.patch.dict(os.environ, {"PATH": "/usr/bin"}, clear=True):
            g.appeler_claude("P", "/tmp", executer=faux, claude="/bin/claude")
        env = faux.appels[0]["env"]
        self.assertEqual(env["USER"], pwd.getpwuid(os.getuid()).pw_name)
        self.assertEqual(env["LOGNAME"], env["USER"])

    def test_error_message_comes_from_the_json_result(self):
        faux = FauxClaude([(1, json.dumps({"is_error": True, "result": "Not logged in · Please run /login"}))])
        with self.assertRaises(g.ErreurClaude) as ctx:
            g.appeler_claude("P", "/tmp", executer=faux, claude="/bin/claude")
        self.assertEqual(str(ctx.exception), "Not logged in · Please run /login")

    def test_nonzero_exit_and_timeout_raise(self):
        with self.assertRaises(g.ErreurClaude):
            g.appeler_claude("P", "/tmp", executer=FauxClaude([(1, "")]), claude="/bin/claude")
        with self.assertRaises(g.ErreurClaude):
            g.appeler_claude("P", "/tmp", executer=FauxClaude([subprocess.TimeoutExpired("c", 1)]), claude="/bin/claude")


class TraiterEpisode(unittest.TestCase):
    def test_sends_each_chunk_and_skips_cached_lines(self):
        lignes = LIGNES[:15]
        deja = {i: {"traduction": "c", "mots": []} for i in range(10)}
        faux = FauxClaude([reponse_pour(range(10, 15))])
        envoyes = []
        g.traiter_episode(lignes, 0, set(), "/tmp", deja, envoyes.append, executer=faux)
        self.assertEqual(len(faux.appels), 1)
        self.assertEqual(envoyes, [{"type": "paquet", "resultats": {str(i): {"traduction": "fr %d" % i, "mots": [{"en": "w%d" % i, "fr": "m%d" % i}]} for i in range(10, 15)}}])
        self.assertEqual(sorted(deja), list(range(15)))

    def test_retries_once_then_reports_error_and_continues(self):
        lignes = LIGNES[:15]
        faux = FauxClaude([(1, ""), (0, "garbage"), reponse_pour(range(8, 15))])
        envoyes = []
        g.traiter_episode(lignes, 0, set(), "/tmp", {}, envoyes.append, executer=faux)
        self.assertEqual(envoyes[0]["type"], "erreur-paquet")
        self.assertEqual(envoyes[0]["indices"], list(range(8)))
        self.assertEqual(envoyes[1]["type"], "paquet")

    def test_ignores_indices_outside_the_chunk(self):
        faux = FauxClaude([reponse_pour([0, 1, 77])])
        envoyes = []
        g.traiter_episode(LIGNES[:2], 0, set(), "/tmp", {}, envoyes.append, executer=faux)
        self.assertEqual(sorted(envoyes[0]["resultats"]), ["0", "1"])

    def test_known_words_added_during_the_run_reach_later_chunks(self):
        connus = set()
        prompts = []

        def executer(cmd, **kw):
            prompts.append(kw["input"])
            connus.add("later")
            return subprocess.CompletedProcess(cmd, 0, stdout=reponse_pour(range(15))[1], stderr="")

        g.traiter_episode(LIGNES[:15], 0, connus, "/tmp", {}, lambda m: None, executer=executer)
        self.assertNotIn("later", prompts[0])
        self.assertIn("later", prompts[1])


class TraiterEnParallele(unittest.TestCase):
    def test_two_workers_translate_everything_once(self):
        envoyes = []
        g.traiter_episode(LIGNES[:60], 30, set(), "/tmp", {}, envoyes.append, executer=MiroirClaude(), travailleurs=2)
        traduits = sorted(int(k) for m in envoyes if m["type"] == "paquet" for k in m["resultats"])
        self.assertEqual(traduits, list(range(60)))

    def test_a_worker_crash_is_raised_to_the_caller(self):
        def executer(cmd, **kw):
            raise RuntimeError("kaboom")

        with self.assertRaises(RuntimeError):
            g.traiter_episode(LIGNES[:20], 0, set(), "/tmp", {}, lambda m: None, executer=executer, travailleurs=2)


class CacheEtConnus(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())

    def test_cache_path_rejects_unsafe_episode_ids(self):
        self.assertEqual(g.chemin_cache(self.tmp, "GRDKJZ81Y"), self.tmp / "GRDKJZ81Y.json")
        for mauvais in ("../x", "a/b", "", "x" * 41, "é"):
            with self.assertRaises(ValueError):
                g.chemin_cache(self.tmp, mauvais)

    def test_cache_round_trip_and_missing_or_corrupt_file(self):
        c = self.tmp / "E.json"
        self.assertEqual(g.lire_cache(c), {})
        g.ecrire_cache(c, {3: {"traduction": "t", "mots": []}})
        self.assertEqual(g.lire_cache(c), {3: {"traduction": "t", "mots": []}})
        c.write_text("{broken")
        self.assertEqual(g.lire_cache(c), {})

    def test_known_words_are_normalized_and_deduplicated(self):
        f = self.tmp / "sous" / "mots-connus.txt"
        self.assertEqual(g.lire_connus(f), set())
        self.assertEqual(g.ajouter_connu(f, "  Whatever "), {"whatever"})
        self.assertEqual(g.ajouter_connu(f, "WHATEVER"), {"whatever"})
        self.assertEqual(g.ajouter_connu(f, "   "), {"whatever"})
        g.ajouter_connu(f, "I’d  Rather")
        g.ajouter_connu(f, "i'd rather")
        self.assertEqual(f.read_text().splitlines(), ["whatever", "i'd rather"])


class Exporter(unittest.TestCase):
    def test_writes_a_hors_cours_page_with_unknown_words_up_to_the_position(self):
        tmp = Path(tempfile.mkdtemp())
        lignes = [
            {"debut": 1.0, "fin": 2.0, "texte": "Whatever, I'd rather eat."},
            {"debut": 3.0, "fin": 4.0, "texte": "Happiness | joy"},
            {"debut": 9.0, "fin": 10.0, "texte": "Too late"},
        ]
        resultats = {
            0: {"traduction": "", "mots": [{"en": "Whatever", "fr": "peu importe"}, {"en": "I'd rather", "fr": "je préfère"}]},
            1: {"traduction": "", "mots": [{"en": "happiness", "fr": "bonheur"}, {"en": "whatever", "fr": "doublon"}]},
            2: {"traduction": "", "mots": [{"en": "late", "fr": "tard"}]},
        }
        chemin = g.exporter(lignes, resultats, {"i'd rather"}, "Frieren Épisode 3 – Crunchyroll", 5.0, tmp, "2026-09-29")
        self.assertEqual(chemin, tmp / "2026-09-29-frieren-episode-3-crunchyroll.md")
        texte = chemin.read_text()
        self.assertIn("support_prof: non", texte)
        self.assertIn("hors cours", texte.lower())
        self.assertIn("[[06_ETUDES/anglais/_index]]", texte)
        self.assertIn("| **Whatever** | peu importe | *Whatever, I'd rather eat.* |", texte)
        self.assertIn("| **happiness** | bonheur | *Happiness \\| joy* |", texte)
        self.assertNotIn("doublon", texte)
        self.assertNotIn("je préfère", texte)
        self.assertNotIn("tard", texte)

    def test_export_shows_the_british_form(self):
        tmp = Path(tempfile.mkdtemp())
        lignes = [{"debut": 1.0, "fin": 2.0, "texte": "Nice apartment."}]
        resultats = {0: {"traduction": "", "mots": [{"en": "apartment", "fr": "appartement", "uk": "flat"}]}}
        texte = g.exporter(lignes, resultats, set(), "T", 5.0, tmp, "2026-09-29").read_text()
        self.assertIn("| **apartment** | appartement · UK : *flat* | *Nice apartment.* |", texte)


if __name__ == "__main__":
    unittest.main()
