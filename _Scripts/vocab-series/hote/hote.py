#!/usr/bin/python3
"""Hôte de messagerie native de l'extension Vocab séries.

Chrome le lance quand le panneau latéral se connecte, et l'arrête quand il se ferme.
Trames : longueur sur 4 octets (ordre natif), puis JSON en UTF-8, sur stdin et stdout.
"""
import datetime
import json
import struct
import subprocess
import sys
import threading
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import glossaire as g  # noqa: E402

# Lancé par Chrome, /usr/bin/python3 n'a pas le droit de lire le Bureau (TCC), où vit le vault :
# l'hôte et ses données vivent donc ici. ranger.py, lancé depuis le vault, rapatrie les exports.
DONNEES = Path.home() / "Library" / "Application Support" / "VocabSeries"
DOSSIER_CACHE = DONNEES / "cache"
DOSSIER_EXPORT = DONNEES / "exports"
FICHIER_CONNUS = DONNEES / "mots-connus.txt"


def lire_message(flux):
    tete = flux.read(4)
    if len(tete) < 4:
        return None
    (n,) = struct.unpack("=I", tete)
    return json.loads(flux.read(n).decode("utf-8"))


def ecrire_message(flux, obj):
    data = json.dumps(obj, ensure_ascii=False).encode("utf-8")
    flux.write(struct.pack("=I", len(data)))
    flux.write(data)
    flux.flush()


def verifier_lignes(lignes):
    if not isinstance(lignes, list):
        raise ValueError("lignes absentes")
    for l in lignes:
        if not (isinstance(l, dict) and isinstance(l.get("texte"), str)
                and isinstance(l.get("debut"), (int, float)) and isinstance(l.get("fin"), (int, float))):
            raise ValueError("ligne mal formée")
    return lignes


class Hote:
    def __init__(self, sortie, dossier_cache=DOSSIER_CACHE, fichier_connus=FICHIER_CONNUS,
                 dossier_export=DOSSIER_EXPORT, executer=subprocess.run, claude=None, aujourdhui=None,
                 travailleurs=2):
        self.sortie = sortie
        self.dossier_cache = Path(dossier_cache)
        self.fichier_connus = Path(fichier_connus)
        self.dossier_export = Path(dossier_export)
        self.executer = executer
        self.claude = claude
        self.aujourdhui = aujourdhui or (lambda: datetime.date.today().isoformat())
        self.travailleurs = travailleurs
        self.verrou = threading.Lock()
        self.connus = g.lire_connus(self.fichier_connus)
        self.episodes = {}
        self.fils = {}

    def envoyer(self, obj):
        with self.verrou:
            ecrire_message(self.sortie, obj)

    def traiter(self, msg):
        type_ = msg.get("type") if isinstance(msg, dict) else None
        try:
            if type_ == "connus":
                self.envoyer({"type": "connus", "mots": sorted(self.connus)})
            elif type_ == "connu":
                self.connus.update(g.ajouter_connu(self.fichier_connus, msg.get("mot", "")))
                self.envoyer({"type": "connus", "mots": sorted(self.connus)})
            elif type_ == "glossaire":
                self.glossaire(msg)
            elif type_ == "position":
                ep = self.episodes.get(msg.get("episode"))
                if ep:
                    ep["planif"].deplacer(msg.get("position", 0))
            elif type_ == "export":
                self.exporter(msg)
            else:
                self.envoyer({"type": "erreur", "message": "type de message inconnu : %s" % type_})
        except (ValueError, KeyError, TypeError, OSError) as e:
            self.envoyer({"type": "erreur", "message": str(e)})

    def glossaire(self, msg):
        episode = msg.get("episode")
        chemin = g.chemin_cache(self.dossier_cache, episode)
        lignes = verifier_lignes(msg.get("lignes"))
        ep = self.episodes.get(episode)
        if ep and episode in self.fils and self.fils[episode].is_alive():
            # Déjà en cours (panneau rouvert) : on redonne l'acquis et on suit la nouvelle position.
            self.envoyer({"type": "paquet", "episode": episode, "resultats": {str(k): v for k, v in dict(ep["deja"]).items()}})
            ep["planif"].deplacer(msg.get("position", 0))
            return
        self.dossier_cache.mkdir(parents=True, exist_ok=True)
        deja = g.lire_cache(chemin)
        planif = g.Planificateur(len(lignes), msg.get("position", 0), deja=deja.keys())
        self.episodes[episode] = {"lignes": lignes, "deja": deja, "titre": msg.get("titre", ""), "planif": planif}
        if deja:
            self.envoyer({"type": "paquet", "episode": episode, "resultats": {str(k): v for k, v in deja.items()}})

        def envoyer_episode(m):
            if m["type"] == "paquet":
                g.ecrire_cache(chemin, deja)
            self.envoyer(dict(m, episode=episode))

        def travail():
            try:
                g.traiter_episode(lignes, planif.position, self.connus, self.dossier_cache, deja,
                                  envoyer_episode, self.executer, self.claude, self.travailleurs, planif)
                self.envoyer({"type": "fini", "episode": episode})
            except Exception as e:  # le fil ne doit jamais mourir en silence
                self.envoyer({"type": "erreur", "episode": episode, "message": "traduction arrêtée : %s" % e})

        fil = threading.Thread(target=travail, daemon=True)
        self.fils[episode] = fil
        fil.start()

    def attendre(self, episode, delai=10):
        fil = self.fils.get(episode)
        if fil:
            fil.join(delai)

    def exporter(self, msg):
        episode = msg.get("episode")
        ep = self.episodes.get(episode)
        if not ep:
            raise ValueError("épisode inconnu : rien à exporter")
        chemin = g.exporter(ep["lignes"], dict(ep["deja"]), self.connus, msg.get("titre") or ep["titre"],
                            float(msg.get("jusqua", float("inf"))), self.dossier_export, self.aujourdhui())
        self.envoyer({"type": "exporte", "episode": episode, "chemin": str(chemin)})


def main():
    entree = sys.stdin.buffer
    sortie = sys.stdout.buffer
    sys.stdout = sys.stderr  # un print() égaré ne doit pas corrompre les trames
    hote = Hote(sortie)
    while True:
        msg = lire_message(entree)
        if msg is None:
            break
        hote.traiter(msg)


if __name__ == "__main__":
    main()
