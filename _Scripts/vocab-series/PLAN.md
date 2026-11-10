# Vocab séries : plan d'implémentation

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build a Chrome side panel that shows each Crunchyroll English subtitle line with its French translation and the hard words explained in context. A headless Claude call produces the explanations.

**Architecture:** An MV3 extension captures the subtitle map that the player already receives. The side panel downloads and parses the English track, then follows `video.currentTime`. A native messaging host (Python 3.9, stdlib only) sends the lines to `claude -p` in chunks, caches the results, stores known words and exports the vocabulary to the vault.

**Tech Stack:** Chrome MV3 (content scripts in the MAIN and ISOLATED worlds, `sidePanel`, `runtime.connectNative`), vanilla JS, `node:test` (Node 24), Python 3.9 `unittest`, Claude Code CLI 2.1.284.

**Spec:** `_Scripts/vocab-series/SPEC.md`

## Global Constraints

- Python: `/usr/bin/python3` is 3.9.6. No `match`, no `X | Y` type hints, no dependencies outside the standard library.
- JS libraries are classic scripts, not ES modules. Each one attaches to `globalThis` and also sets `module.exports` when present, so that both Chrome and `node:test` can load it.
- All files live under `_Scripts/vocab-series/`. The vocabulary is exported to `06_ETUDES/anglais/series/`. The cache in `_Scripts/vocab-series/cache/` is gitignored.
- The extension makes **no** extra request to the Crunchyroll API. Only the subtitle file itself is downloaded.
- Claude call: `claude -p --setting-sources "" --strict-mcp-config --tools "" --no-session-persistence --model sonnet --output-format json --json-schema <schema>`. It runs with `cwd = cache/` and reads `structured_output`.
- Native host name: `com.raji.vocab_series`. The extension ID is pinned through the `key` field in `manifest.json`.
- The UI text is in French.

## Review Focus

1. Two subtitle lines on screen at once (two speakers, or a sign plus dialogue). The panel shows both, not only the first. Pinned by `lignesActives` returning several indexes.
2. ASS text that contains commas, or a `Dialogue:` line whose `Format` puts `Text` last. The whole text is kept. Pinned in `parseASS` tests.
3. The next episode opens in the same tab (SPA navigation). The panel reloads the new track and does not keep the old lines. Pinned by the capture sending `pistes-changees` and the panel resetting on it; this is a manual check.
4. A Claude chunk fails, or returns malformed JSON. One retry, then an error message for those indexes; other chunks continue and the host does not crash. Pinned in `traiter_episode` tests.
5. An episode ID with path characters (`../x`). It is rejected before any cache file is touched. Pinned in `chemin_cache` tests.

---

### Task 1: Subtitle parsing and playback capture (pure JS)

**Files:**
- Create: `extension/lib/soustitres.js`, `extension/lib/playback.js`
- Test: `tests/soustitres.test.js`, `tests/playback.test.js`

**Interfaces:**
- Produces, in `soustitres.js`:
  - `parseASS(texte) -> Ligne[]`
  - `parseVTT(texte) -> Ligne[]`
  - `parseSousTitres(texte, format) -> Ligne[]`
  - `lignesActives(lignes, t) -> number[]`
  - `Ligne = {debut: secondes, fin: secondes, texte: string}`, sorted by `debut`.
- Produces, in `playback.js`:
  - `guidDePlay(url) -> string|null`
  - `extrairePistes(json) -> {[langue]: {format, url}}|null`, from `subtitles` first, then `captions`, dropping entries with no url.
  - `choisirPiste(pistes) -> {langue, format, url}|null`, preferring `en-US`, then any `en*`.

- [ ] Write the failing tests:
  - ASS: basic line; text with commas; `{\i1}` tags removed; `\N` becomes a space; `{\p1}` drawings skipped; empty text skipped; lines sorted by start time.
  - VTT: `hh:mm:ss.mmm` and `mm:ss.mmm` timings; cue identifiers; `<i>` and `<c.x>` tags; `&amp;`.
  - `lignesActives` with 0, 1 and 2 active lines.
  - `guidDePlay` on `/playback/v3/GRDKJZ81Y/web/chrome/play` and on an unrelated URL.
  - `extrairePistes` with a `none` entry and with captions.
  - `choisirPiste` fallback order.
- [ ] Run `node --test tests/`. Expected: FAIL (module not found).
- [ ] Implement both libraries.
- [ ] Run `node --test tests/`. Expected: all PASS.

### Task 2: Glossary logic (pure Python)

**Files:**
- Create: `hote/glossaire.py`
- Test: `hote/test_glossaire.py`

**Interfaces:**
- `decouper_paquets(n, position, premier=10, taille=40) -> list[list[int]]`. The chunk that contains `position` comes first, then the following ones, then the earlier ones. Every index appears once.
- `construire_prompt(lignes, indices, connus) -> str`
- `SCHEMA: dict`: `{"lignes": [{"i": int, "traduction": str, "mots": [{"en": str, "fr": str}]}]}`
- `lire_sortie(stdout) -> dict[int, {"traduction", "mots"}]`. It raises `ErreurClaude` if `is_error` is set, or if the JSON or the schema is invalid.
- `appeler_claude(prompt, dossier, executer=subprocess.run) -> str` (stdout)
- `traiter_episode(lignes, position, connus, dossier, deja, envoyer, executer)`. For each chunk that is not already cached: call Claude, retry once, then `envoyer({"type": "paquet", "resultats": {...}})`, or on error `envoyer({"type": "erreur-paquet", "indices": [...], "message": ...})`.
- `chemin_cache(dossier, episode) -> Path`. It raises `ValueError` unless `episode` matches `^[A-Za-z0-9_-]{1,40}$`.
- `lire_cache(chemin) -> dict[int, ...]` · `ecrire_cache(chemin, resultats)`
- `lire_connus(chemin) -> set[str]` · `ajouter_connu(chemin, mot) -> set[str]`
- `exporter(lignes, resultats, connus, titre, jusqua, dossier, date) -> Path`

- [ ] Write the failing tests for each function, including the review-focus items 4 and 5.
- [ ] Run `python3 -m unittest discover -s hote -v`. Expected: FAIL (import error).
- [ ] Implement.
- [ ] Run the tests again. Expected: all PASS.

### Task 3: Native messaging host

**Files:**
- Create: `hote/hote.py` (executable, shebang `#!/usr/bin/python3`)
- Test: `hote/test_hote.py`

**Interfaces:**
- `lire_message(flux) -> dict|None` · `ecrire_message(flux, obj)`: a native-endian 4-byte length, then UTF-8 JSON.
- `class Hote(dossier_cache, fichier_connus, dossier_export, executer)` with `traiter(msg)`. It dispatches `glossaire` on a worker thread, and handles `connus`, `connu` and `export`. Writes are serialized with a lock.
- `main()` runs the stdin and stdout loop.

- [ ] Write the failing tests: framing round-trip through `BytesIO`; `glossaire` sends the cache first, then chunks (fake executor); `connu` then `connus`; `export` returns a path; unknown type gives `{"type": "erreur"}`.
- [ ] Run. Expected: FAIL.
- [ ] Implement.
- [ ] Run. Expected: PASS.

### Task 4: Extension shell and installation

**Files:**
- Create: `extension/manifest.json`, `extension/background.js`, `extension/capture.js`, `extension/content.js`, `installer.sh`, `outils/cle_extension.py`
- Modify: `.gitignore` (root): add `_Scripts/vocab-series/cache/`

**Details:**
- `outils/cle_extension.py` generates an RSA key with `openssl`. It prints the base64 public key (the `key` field) and the ID: the sha256 of the DER, first 32 hex digits mapped to `a`-`p`.
- `capture.js` (MAIN world, `document_start`, all frames) wraps `fetch` and `XMLHttpRequest`. When `guidDePlay(url)` matches, it reads the JSON and posts `{source: "vocab-series", type: "pistes", guid, pistes}` with `window.postMessage`.
- `content.js` (ISOLATED world, all frames) keeps the last map and answers `{type: "donne-pistes"}`. On a new map it sends `{type: "pistes-changees"}`. Every 250 ms, if the frame has a `<video>` whose time changed, it sends `{type: "temps", t}`.
- `installer.sh` writes the native host manifest with the absolute path of `hote.py` and the pinned origin, runs `chmod +x`, and creates `cache/` and `06_ETUDES/anglais/series/`.

- [ ] Generate the key, write the manifest and scripts, run `installer.sh`.
- [ ] Check: the native host manifest exists, and `hote.py` answers a `connus` message sent by hand through a pipe.

### Task 5: Side panel

**Files:**
- Create: `extension/sidepanel.html`, `extension/sidepanel.css`, `extension/sidepanel.js`

**Flow:** Get the active tab. If it is not `crunchyroll.com/watch/…`, show a message. Ask the tab for the map every 1 s for up to 15 s, then show « Recharge la page (F5) ». Choose the track, download it, parse it. Connect the host and send `connus` and `glossaire`. Render on every `temps` message. On `pistes-changees` or a tab switch, reset. On disconnect, show the banner « traduction éteinte ».

- [ ] Write the files, reusing `soustitres.js` and `playback.js` through `<script>` tags.
- [ ] Manual check with a fake page: a local HTML file with a `<video>` cannot load in the panel, so use the real episode (Task 6).

### Task 6: Real check

- [ ] Raji loads the unpacked extension and opens an episode.
- [ ] Verify: the track is captured, lines follow the video, translations arrive within about 30 s, « je connais » hides a word, and « Exporter » writes the file.
- [ ] If the capture fails (worker, other endpoint), use plan B from the spec.
