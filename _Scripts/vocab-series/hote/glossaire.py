"""Logique de l'hôte Vocab séries : paquets de lignes, appel Claude, cache, mots connus, export.

Python 3.9, bibliothèque standard seulement (c'est /usr/bin/python3 qui le lance).
"""
import json
import os
import pwd
import re
import shutil
import subprocess
import threading
import unicodedata
from pathlib import Path

MODELE = "sonnet"  # mesuré le 2026-09-29 : 8 lignes en 7 s ; haiku a mis 124 s sur le même paquet
PETIT = 8
GRAND = 40
DELAI_CLAUDE = 300
RE_EPISODE = re.compile(r"^[A-Za-z0-9_-]{1,40}$")

SCHEMA = {
    "type": "object",
    "properties": {
        "lignes": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "i": {"type": "integer"},
                    "traduction": {"type": "string"},
                    "mots": {
                        "type": "array",
                        "items": {
                            "type": "object",
                            "properties": {"en": {"type": "string"}, "fr": {"type": "string"}, "uk": {"type": "string"}},
                            "required": ["en", "fr"],
                        },
                    },
                },
                "required": ["i", "traduction", "mots"],
            },
        }
    },
    "required": ["lignes"],
}

CONSIGNE = """Tu aides un francophone qui apprend l'anglais en regardant une série. Son niveau est A2 (débutant) : il a demandé le sens de « would », « easier », « happiness », « living room ». Ne suppose donc aucun mot connu, sauf ceux de la liste plus bas.
Pour chaque ligne de sous-titre ci-dessous, donne :
- "traduction" : la traduction française naturelle de la ligne, au registre de la scène (familier si la ligne est familière).
- "mots" : la ligne décomposée mot par mot, chaque mot ou expression avec son sens en français dans cette phrase.

Il veut le sens des mots séparés dans tous les cas, même les lignes courtes : « I don't know. » donne « don't know = ne sais pas (to know) », « Oh, no. » donne « oh = oh (surprise) » et « no = non ». Ne saute que les articles (a, an, the), les pronoms personnels (I, you, he, she, it, we, they, me, him, her, us, them) et les noms de personnages.
Regroupe les expressions de plusieurs mots en une seule entrée (verbes à particule, tournures comme « I'd rather » ou « used to »), et explique les contractions trompeuses (« he's » n'est pas « his »).
Dans "en", recopie le mot ou l'expression exactement comme il apparaît dans la ligne.
Dans "fr", donne le sens dans cette phrase en 12 mots maximum ; ajoute entre parenthèses la forme de base si le mot est conjugué ou au pluriel.
Il apprend l'anglais britannique à l'école, et ces sous-titres sont américains : ajoute "uk" avec la forme britannique seulement si un Britannique l'écrirait ou le dirait autrement (color → colour, apartment → flat, vacation → holiday). Si le mot américain est aussi courant au Royaume-Uni (living room, movie theater n'en fait pas partie), n'ajoute pas "uk".
Ne mets jamais ces mots, qu'il connaît déjà : {connus}.
Seule une ligne sans aucun mot anglais (musique ♪, nom seul) a "mots": [].
Renvoie toutes les lignes demandées, chacune avec son numéro "i".

Lignes :
{lignes}"""


class ErreurClaude(Exception):
    pass


def cle_mot(mot):
    """Forme de comparaison d'un mot : minuscules, apostrophe droite, espaces simples."""
    return re.sub(r"\s+", " ", str(mot).replace("’", "'").replace("‘", "'")).strip().lower()


class Planificateur:
    """Choisit le prochain paquet à traduire : là où Raji regarde, puis devant lui, puis ce qu'il a déjà vu.

    Le paquet qui couvre l'écran est petit (8 lignes, environ 7 s avec Sonnet) pour que la traduction
    arrive vite ; les paquets d'avance sont gros (40). Plusieurs fils peuvent le partager.
    """

    def __init__(self, n, position=0, deja=(), petit=PETIT, grand=GRAND):
        self.n = n
        self.petit, self.grand = petit, grand
        self.faits = set(i for i in deja if 0 <= i < n)
        self.en_cours = set()
        self.rates = set()
        self.verrou = threading.Lock()
        self.position = self._borner(position)

    def _borner(self, position):
        try:
            p = int(position)
        except (TypeError, ValueError):
            p = 0
        return min(max(p, 0), max(self.n - 1, 0))

    def _libre(self, i):
        return i not in self.faits and i not in self.en_cours and i not in self.rates

    def deplacer(self, position):
        with self.verrou:
            self.position = self._borner(position)

    def prochain(self):
        with self.verrou:
            debut = next((i for i in range(self.position, self.n) if self._libre(i)), None)
            devant = debut is not None
            if debut is None:
                debut = next((i for i in range(0, self.position) if self._libre(i)), None)
            if debut is None:
                return []
            taille = self.petit if devant and debut - self.position < self.petit else self.grand
            paquet = []
            i = debut
            while i < self.n and len(paquet) < taille and self._libre(i):
                paquet.append(i)
                i += 1
            self.en_cours.update(paquet)
            return paquet

    def terminer(self, paquet, reussis):
        with self.verrou:
            self.en_cours.difference_update(paquet)
            self.faits.update(i for i in paquet if i in reussis)
            self.rates.update(i for i in paquet if i not in reussis)


def construire_prompt(lignes, indices, connus):
    liste = ", ".join(sorted(connus.copy())) or "aucun"
    texte = "\n".join("%d: %s" % (i, lignes[i]["texte"]) for i in indices)
    return CONSIGNE.format(connus=liste, lignes=texte)


def lire_sortie(stdout):
    try:
        d = json.loads(stdout)
    except ValueError:
        raise ErreurClaude("sortie illisible")
    if not isinstance(d, dict):
        raise ErreurClaude("sortie illisible")
    if d.get("is_error"):
        raise ErreurClaude(str(d.get("result") or "erreur Claude"))
    so = d.get("structured_output")
    if not isinstance(so, dict) or not isinstance(so.get("lignes"), list):
        raise ErreurClaude("sortie sans lignes")
    resultats = {}
    for item in so["lignes"]:
        if not isinstance(item, dict):
            continue
        i = item.get("i")
        if not isinstance(i, int) or isinstance(i, bool):
            continue
        traduction = item.get("traduction") if isinstance(item.get("traduction"), str) else ""
        mots = []
        for m in (item.get("mots") if isinstance(item.get("mots"), list) else []):
            if not (isinstance(m, dict) and isinstance(m.get("en"), str) and isinstance(m.get("fr"), str) and m["en"].strip()):
                continue
            mot = {"en": m["en"], "fr": m["fr"]}
            if isinstance(m.get("uk"), str) and m["uk"].strip():
                mot["uk"] = m["uk"].strip()
            mots.append(mot)
        resultats[i] = {"traduction": traduction, "mots": mots}
    if not resultats:
        raise ErreurClaude("aucune ligne exploitable")
    return resultats


def trouver_claude():
    candidats = [shutil.which("claude"), str(Path.home() / ".local/node/bin/claude"), "/opt/homebrew/bin/claude", "/usr/local/bin/claude"]
    for c in candidats:
        if c and os.access(c, os.X_OK):
            return c
    raise ErreurClaude("commande claude introuvable")


def appeler_claude(prompt, dossier, executer=subprocess.run, claude=None):
    claude = claude or trouver_claude()
    cmd = [
        claude, "-p",
        "--setting-sources", "",
        "--strict-mcp-config",
        "--tools", "",
        "--no-session-persistence",
        "--model", MODELE,
        "--output-format", "json",
        "--json-schema", json.dumps(SCHEMA),
    ]
    env = dict(os.environ)
    env["PATH"] = ":".join([os.path.dirname(claude), env.get("PATH") or "/usr/bin:/bin:/usr/sbin:/sbin"])
    # Sans USER, claude ne retrouve pas sa connexion dans le trousseau : « Not logged in ».
    utilisateur = pwd.getpwuid(os.getuid()).pw_name
    env.setdefault("USER", utilisateur)
    env.setdefault("LOGNAME", utilisateur)
    try:
        r = executer(cmd, input=prompt, capture_output=True, text=True, cwd=str(dossier), env=env, timeout=DELAI_CLAUDE)
    except subprocess.TimeoutExpired:
        raise ErreurClaude("Claude n'a pas répondu à temps")
    if r.returncode != 0:
        raise ErreurClaude(message_echec(r))
    return r.stdout


def message_echec(r):
    try:
        resultat = json.loads(r.stdout).get("result")
        if isinstance(resultat, str) and resultat.strip():
            return resultat.strip()[:300]
    except (ValueError, AttributeError):
        pass
    return (r.stderr or r.stdout or "échec de claude").strip()[:300]


def traduire_paquet(lignes, indices, connus, dossier, executer, claude):
    """Un appel Claude, une seconde tentative si besoin. Rend (resultats, None) ou (None, erreur)."""
    erreur = None
    for _ in range(2):
        try:
            sortie = appeler_claude(construire_prompt(lignes, indices, connus), dossier, executer, claude)
            resultats = {i: v for i, v in lire_sortie(sortie).items() if i in indices}
            if resultats:
                return resultats, None
            erreur = ErreurClaude("aucune ligne du paquet dans la réponse")
        except ErreurClaude as e:
            erreur = e
    return None, erreur


def traiter_episode(lignes, position, connus, dossier, deja, envoyer, executer=subprocess.run, claude=None,
                    travailleurs=1, planif=None):
    planif = planif or Planificateur(len(lignes), position, deja=deja.keys())
    verrou = threading.Lock()  # deja et le cache écrit par envoyer() sont partagés entre les fils

    def boucle():
        while True:
            paquet = planif.prochain()
            if not paquet:
                return
            resultats, erreur = traduire_paquet(lignes, paquet, connus, dossier, executer, claude)
            planif.terminer(paquet, resultats or {})
            with verrou:
                if resultats is None:
                    envoyer({"type": "erreur-paquet", "indices": paquet, "message": str(erreur)})
                else:
                    deja.update(resultats)
                    envoyer({"type": "paquet", "resultats": {str(i): v for i, v in resultats.items()}})

    if travailleurs <= 1:
        boucle()
        return
    pannes = []

    def boucle_surveillee():
        try:
            boucle()
        except Exception as e:  # remontée à l'appelant après la fin des autres fils
            pannes.append(e)

    fils = [threading.Thread(target=boucle_surveillee, daemon=True) for _ in range(travailleurs)]
    for f in fils:
        f.start()
    for f in fils:
        f.join()
    if pannes:
        raise pannes[0]


def chemin_cache(dossier, episode):
    if not isinstance(episode, str) or not RE_EPISODE.match(episode):
        raise ValueError("identifiant d'épisode invalide")
    return Path(dossier) / ("%s.json" % episode)


def lire_cache(chemin):
    try:
        d = json.loads(Path(chemin).read_text(encoding="utf-8"))
        return {int(k): v for k, v in d.items()}
    except (OSError, ValueError, AttributeError):
        return {}


def ecrire_cache(chemin, resultats):
    chemin = Path(chemin)
    chemin.parent.mkdir(parents=True, exist_ok=True)
    tmp = chemin.with_suffix(".tmp")
    tmp.write_text(json.dumps({str(k): v for k, v in resultats.items()}, ensure_ascii=False), encoding="utf-8")
    os.replace(str(tmp), str(chemin))


def lire_connus(chemin):
    try:
        return {cle_mot(l) for l in Path(chemin).read_text(encoding="utf-8").splitlines() if cle_mot(l)}
    except OSError:
        return set()


def ajouter_connu(chemin, mot):
    connus = lire_connus(chemin)
    cle = cle_mot(mot)
    if cle and cle not in connus:
        chemin = Path(chemin)
        chemin.parent.mkdir(parents=True, exist_ok=True)
        with chemin.open("a", encoding="utf-8") as f:
            f.write(cle + "\n")
        connus.add(cle)
    return connus


def slug(titre):
    ascii_ = unicodedata.normalize("NFKD", titre).encode("ascii", "ignore").decode("ascii")
    return re.sub(r"[^a-z0-9]+", "-", ascii_.lower()).strip("-")[:60].strip("-") or "episode"


def cellule(texte):
    return re.sub(r"\s+", " ", texte).replace("|", "\\|").strip()


def exporter(lignes, resultats, connus, titre, jusqua, dossier, date):
    vus = set(cle_mot(c) for c in connus)
    rangees = []
    for i in sorted(resultats):
        if i >= len(lignes) or lignes[i]["debut"] > jusqua:
            continue
        for m in resultats[i].get("mots", []):
            cle = cle_mot(m["en"])
            if not cle or cle in vus:
                continue
            vus.add(cle)
            sens = cellule(m["fr"]) + (" · UK : *%s*" % cellule(m["uk"]) if m.get("uk") else "")
            rangees.append("| **%s** | %s | *%s* |" % (cellule(m["en"]), sens, cellule(lignes[i]["texte"])))
    titre_yaml = json.dumps("Vocabulaire série — %s" % titre, ensure_ascii=False)
    page = "\n".join([
        "---",
        "type: fiche",
        "matiere: anglais",
        "title: %s" % titre_yaml,
        "date: %s" % date,
        "source: %s" % json.dumps("Crunchyroll — %s" % titre, ensure_ascii=False),
        "support_prof: non",
        "updated: %s" % date,
        "tags: [etudes, anglais, vocabulaire, series]",
        "---",
        "",
        "# Vocabulaire série — %s" % titre,
        "",
        "> Matière : [[06_ETUDES/anglais/_index]]",
        "> Relevé le %s pendant l'épisode, par l'extension Vocab séries. Fiche d'appoint, hors cours : pas du contenu de prof." % date,
        "",
        "| Mot | Sens | Dans la scène |",
        "|---|---|---|",
    ] + rangees) + "\n"
    chemin = Path(dossier) / ("%s-%s.md" % (date, slug(titre)))
    chemin.parent.mkdir(parents=True, exist_ok=True)
    chemin.write_text(page, encoding="utf-8")
    return chemin
