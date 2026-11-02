"""Chef d'orchestre d'une passe de chasse aux sites de niche, en appels API seulement.

  python3 passe.py collecte --mots <fichier> --fichiers-base 50 --dossier <dossier> [--registre <chemin>]
  python3 passe.py tri --ecarter <fichier> [--registre <chemin>]
  python3 passe.py note --decisions <fichier> [--rattrapage [<partie>]] [--registre <chemin>] [--sortie <dossier des notes>]
  python3 passe.py reponse <domaine> "<texte>" [--registre <chemin>]
  python3 passe.py exclure <mot> [--registre <chemin>]

Sorties de `collecte` : 0 fini, 3 Transparency freine ou bloque encore après 12 h d'attente sur place (relancer plus tard,
la passe reprend où elle en est),
4 réponse de Transparency illisible (s'arrêter et regarder), 5 une passe tourne déjà,
6 tri attendu : des domaines neufs sont listés dans <dossier>/a_trier.txt, avec les produits lus dans leur plan du site.
Claude écrit dans un fichier ceux qui ne sont pas des sites de niche, lance `tri --ecarter <fichier>`, puis relance la collecte.
"""

from __future__ import annotations

import argparse
import glob
import json
import os
import queue
import re
import shutil
import signal
import subprocess
import sys
import threading
import time
import unicodedata
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import base_publique  # noqa: E402
import catalogue  # noqa: E402
import note  # noqa: E402
import registre  # noqa: E402
from filtres import est_grande_enseigne, nom_nettoye, normalise_domaine  # noqa: E402
from regle import annonce_valide  # noqa: E402

TRANSPARENCY = Path(__file__).with_name("transparency.mjs")
LOT = 20
LIMITE_SUGGESTIONS = 50  # résultats au plus par mot dans la barre de recherche (reqSuggestions)
ESSAIS_DOMAINE = 3  # domaines proposés vérifiés au plus par annonceur de la base publique
PAUSE_BOUTIQUE = 10
# Une adresse que Google renvoie vers sa page « sorry » le reste des heures (le 2026-10-28 : de 2 h 48 à plus de 7 h 23).
# La passe attend donc sur place et réessaie toutes les 30 min, 24 fois (12 h), avant de sortir en frein.
PAUSE_FREIN = 1800
ESSAIS_FREIN = 25
# Boutiques Shopify restantes au plus pour aller au tri sans plan plutôt que d'attendre 30 min que Shopify rouvre.
# Gardées au tri, elles coûtent quelques appels Transparency ; le catalogue se lit au jugement.
PLANS_SANS_ATTENTE = 50


def dormir_mural(secondes: float, maintenant=time.time, pause=time.sleep) -> None:
    # time.sleep s'arrête quand le Mac dort : capot fermé le 2026-10-28 à 7 h 32, une pause de 30 min a duré 6 h.
    # On attend donc sur l'horloge murale, par tranches de 30 s, pour repartir dès le réveil.
    # Le reste se lit une seule fois par tour : relu après le test, il pouvait passer sous zéro (passe 10, 2026-10-31).
    fin = maintenant() + secondes
    while (reste := fin - maintenant()) > 0:
        pause(min(30, reste))


class Arret(Exception):
    def __init__(self, partiels: list | None = None):
        super().__init__(type(self).__name__)
        self.partiels = partiels or []


class Frein(Arret):
    """Transparency répond 429 : la passe s'arrête et reprendra où elle en est."""


class Illisible(Arret):
    """Réponse de Transparency inattendue : on s'arrête sans rien conclure."""


class TriAttendu(Exception):
    """Règle de Raji (2026-10-27) : avant de regarder les campagnes d'un site, regarder si c'est un site de niche.
    Les domaines neufs de la file attendent que Claude écarte, sur leur nom, ceux qui n'en sont pas."""

    def __init__(self, domaines: list[str]):
        super().__init__(f"{len(domaines)} domaines à trier")
        self.domaines = domaines


def delai_node(n_elements: int, pages: int = 1) -> int:
    """Délai d'un appel à transparency.mjs : 30 s par élément de l'onglet le plus chargé, plus 2 min de lancement."""
    return 120 + 30 * -(-n_elements // max(1, pages))


def client_node(sous_commande: str, elements: list[str], script: Path = TRANSPARENCY, delai: float | None = None,
                pages: int = 1) -> list[dict]:
    # Un Chrome figé ne doit pas bloquer une chasse de plusieurs jours : passé le délai, on tue tout le groupe
    # (Node et son Chrome) et on traite l'arrêt comme un frein, la passe reprendra où elle en est.
    delai = delai if delai is not None else delai_node(len(elements), pages)
    option = ["--pages", str(pages)] if pages > 1 else []
    proc = subprocess.Popen(["node", str(script), sous_commande, *option, *elements], stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                            text=True, start_new_session=True)
    try:
        sortie, erreurs = proc.communicate(timeout=delai)
    except subprocess.TimeoutExpired:
        os.killpg(proc.pid, signal.SIGKILL)
        proc.communicate()
        raise Frein([])
    # split("\n") et non splitlines() : un nom d'annonceur peut contenir U+2028, que splitlines() prend pour une fin de ligne.
    resultats = [ligne for ligne in (json.loads(l) for l in sortie.split("\n") if l.strip()) if "arret" not in ligne]
    if proc.returncode == 3:
        raise Frein(resultats)
    if proc.returncode == 4:
        raise Illisible(resultats)
    if proc.returncode != 0:
        raise RuntimeError(erreurs.strip() or f"transparency.mjs : sortie {proc.returncode}")
    return resultats


# Test de Raji, 2026-10-31 : deux Chrome ensemble, soit deux fois le rythme, 28 min sans aucun refus de Google.
# Raji, 2026-11-01 : quatre Chrome à l'essai (« si ça marche pas, tu repasses »), sans aucun frein pendant toute la passe 14 ;
# le soir même, six puis onze Chrome, et vingt la nuit suivante. Chacun garde ses 15 s entre deux appels, les départs
# s'étalent sur ces 15 s : à vingt, Google voit un appel toutes les 0,75 s. Au premier frein, la passe repasse à deux.
# Depuis le 2026-11-02 (« tes sessions Chrome ont 40 Go »), ce sont vingt onglets séparés d'un seul Chrome, chacun avec
# ses cookies et ses 15 s : vingt Chrome pesaient ~490 Mo chacun, dont ~260 Mo de moteur que les onglets partagent.
CHROMES = 20
CHROMES_APRES_FREIN = 2
# Mots ou domaines par Chrome et par lot : avec des lots de 20, six Chrome ne faisaient que 4 appels chacun après leur
# lancement (15 sites contrôlés par minute au lieu de 18), et onze n'en feraient que 2.
PAR_CHROME = 5


def taille_lot() -> int:
    """Taille d'un lot d'appels à Transparency : LOT au moins, PAR_CHROME par Chrome."""
    return max(LOT, CHROMES * PAR_CHROME)


# Raji, 2026-11-02 : « nettoie-les à chaque fois pour pas qu'il surcharge mon PC ». Sous MEMOIRE_MIN % de mémoire libre,
# un lot part avec moitié moins de Chrome ; après chaque lot, les Chrome de la chasse restés sans parent sont tués.
MEMOIRE_MIN = 15
MARQUE_PROFIL = "playwright_chromiumdev_profile"


def lire_memoire_libre(sortie: str) -> int | None:
    m = re.search(r"memory free percentage:\s*(\d+)%", sortie)
    return int(m.group(1)) if m else None


def lire_pression(sortie: str) -> int | None:
    sortie = sortie.strip()
    return int(sortie) if sortie.isdigit() else None


def pression_memoire() -> int | None:
    """Niveau d'alerte mémoire de macOS : 1 normal, 2 alerte, 4 critique (Raji, 2026-11-02 : swap plein à 27 % de mémoire libre)."""
    try:
        return lire_pression(subprocess.run(["sysctl", "-n", "kern.memorystatus_vm_pressure_level"], capture_output=True, text=True,
                                            timeout=20).stdout)
    except (OSError, subprocess.SubprocessError):
        return None


def memoire_libre_pct() -> int | None:
    try:
        return lire_memoire_libre(subprocess.run(["memory_pressure"], capture_output=True, text=True, timeout=20).stdout)
    except (OSError, subprocess.SubprocessError):
        return None


def _processus() -> list[tuple[int, int, str]]:
    sortie = subprocess.run(["ps", "-axo", "pid=,ppid=,command="], capture_output=True, text=True, timeout=20).stdout
    lignes = []
    for ligne in sortie.splitlines():
        morceaux = ligne.split(None, 2)
        if len(morceaux) == 3 and morceaux[0].isdigit() and morceaux[1].isdigit():
            lignes.append((int(morceaux[0]), int(morceaux[1]), morceaux[2]))
    return lignes


def nettoyer_chrome_orphelins(lister=None, tuer=None, profils=None, supprimer=None) -> int:
    """Tue les Chrome sans fenêtre de la chasse dont le Node est mort (parent 1), puis supprime les profils temporaires
    qu'aucun Chrome vivant n'utilise. Ne touche jamais un autre Chrome : seuls portent MARQUE_PROFIL ceux de Playwright."""
    lister = lister or _processus
    tuer = tuer or (lambda pid: os.kill(pid, signal.SIGKILL))
    profils = profils or (lambda: glob.glob(os.path.join(os.environ.get("TMPDIR", "/tmp"), MARQUE_PROFIL + "-*")))
    supprimer = supprimer or (lambda chemin: shutil.rmtree(chemin, ignore_errors=True))
    orphelins, vivants = [], []
    for pid, ppid, commande in lister():
        if MARQUE_PROFIL not in commande:
            continue
        (orphelins if ppid == 1 and "--headless" in commande else vivants).append((pid, commande))
    for pid, _ in orphelins:
        try:
            tuer(pid)
        except ProcessLookupError:
            pass
    utilises = " ".join(commande for _, commande in vivants)
    for chemin in profils():
        if os.path.basename(chemin.rstrip("/")) not in utilises:
            supprimer(chemin)
    return len(orphelins)


def client_paralleles(sous_commande: str, elements: list[str], client=None, chromes: int | None = None,
                      memoire_libre=None, nettoyer=None, pression=None) -> list[dict]:
    """Envoie un lot à un seul Chrome, qui le partage entre plusieurs onglets séparés (une part chacun, ses propres
    cookies, 15 s entre deux appels, départs étalés sur ces 15 s) et rend les résultats dans l'ordre du lot.
    Sans `chromes`, prend CHROMES au moment de l'appel : un frein en cours de passe le fait baisser.
    `memoire_libre`, `pression` et `nettoyer` protègent le Mac de Raji (voir client_surveille)."""
    client = client or client_node
    chromes = CHROMES if chromes is None else chromes
    libre = memoire_libre() if memoire_libre else None
    niveau = pression() if pression else None
    if niveau is not None and niveau >= 4:
        chromes = CHROMES_APRES_FREIN
    elif (libre is not None and libre < MEMOIRE_MIN) or (niveau is not None and niveau >= 2):
        chromes = max(CHROMES_APRES_FREIN, chromes // 2)
    try:
        return client(sous_commande, elements, pages=max(1, min(chromes, len(elements))))
    finally:
        if nettoyer:
            nettoyer()


def client_surveille(sous_commande: str, elements: list[str]) -> list[dict]:
    """Client de la passe : mémoire du Mac lue avant chaque lot, Chrome orphelins nettoyés après (Raji, 2026-11-02)."""
    return client_paralleles(sous_commande, elements, memoire_libre=memoire_libre_pct, nettoyer=nettoyer_chrome_orphelins,
                             pression=pression_memoire)


def _lots(liste: list, n: int) -> list[list]:
    return [liste[i:i + n] for i in range(0, len(liste), n)]


def _entier(valeur) -> int | None:
    return None if valeur in (None, "") else int(valeur)


_OUX = {"bijou", "caillou", "chou", "genou", "hibou", "joujou", "pou"}


def pluriel(mot: str) -> str | None:
    if mot.endswith(("s", "x", "z")):
        return None
    if mot.endswith(("au", "eu")) or mot in _OUX:
        return mot + "x"
    if mot.endswith("al"):
        return mot[:-2] + "aux"
    return mot + "s"


def _formes(mot: str) -> set[str]:
    formes = {mot, pluriel(mot) or mot}
    if mot.endswith("aux"):
        formes.add(mot[:-3] + "al")
    if mot.endswith(("s", "x")):
        formes.add(mot[:-1])
    return formes


def _sans_accent(mot: str) -> str:
    return "".join(c for c in unicodedata.normalize("NFD", mot) if unicodedata.category(c) != "Mn")


def mots_a_chercher(reg: dict, mots: list[str]) -> list[str]:
    # Règle de Raji (2026-10-27) : jamais deux fois le même mot. Un mot déjà cherché sous une autre forme
    # (accent, majuscule, singulier ou pluriel) compte comme déjà cherché.
    deja = {_sans_accent(m) for m in reg["mots"]}
    sortie = []
    for mot in (_sans_accent(m.strip().lower()) for m in mots):
        formes = _formes(mot)
        if not mot or any(registre.niche_exclue(reg, f) for f in formes) or formes & deja:
            continue
        deja |= formes
        sortie.append(mot)
    return sortie


def dedoublonne(candidats: list[dict]) -> list[dict]:
    par_domaine: dict[str, dict] = {}
    for c in candidats:
        c = {**c, "domaine": normalise_domaine(c["domaine"])}
        deja = par_domaine.get(c["domaine"])
        if deja is None or (c["preuve"].get("debut") or "9") < (deja["preuve"].get("debut") or "9"):
            par_domaine[c["domaine"]] = c
    return list(par_domaine.values())


def _a_garder(reg: dict, domaine: str, aujourdhui: date) -> bool:
    # Pas de filtre de pays : Raji veut tout site qui a des campagnes en France, où qu'il soit basé (2026-10-29).
    return (bool(domaine) and not est_grande_enseigne(domaine)
            and reg.get("tri", {}).get(domaine) != "écarté" and registre.a_verifier(reg, domaine, aujourdhui))


def a_trier(reg: dict) -> list[str]:
    tri = reg.setdefault("tri", {})
    return [d for d in reg.get("a_controler", []) if d not in tri]


def trier(reg: dict, ecarter: list[str]) -> tuple[int, int, list[str]]:
    """Tri sur le plan du site : les domaines listés sortent de la file pour de bon, les autres domaines en attente sont gardés.
    Rend (gardés, écartés, domaines listés qui n'attendaient pas de tri)."""
    attente = a_trier(reg)
    ecartes = {normalise_domaine(d) for d in ecarter if d.strip()}
    for d in attente:
        reg["tri"][d] = "écarté" if d in ecartes else "gardé"
    reg["a_controler"] = [d for d in reg["a_controler"] if reg["tri"].get(d) != "écarté"]
    for d in ecartes & set(attente):
        reg.get("plans", {}).pop(d, None)
    n_ecartes = len(ecartes & set(attente))
    return len(attente) - n_ecartes, n_ecartes, sorted(ecartes - set(attente))


def _preuve(controle: dict, aujourdhui: date) -> dict | None:
    for a in controle.get("annonces") or []:
        aff_min, aff_max = _entier(a.get("affMin")), _entier(a.get("affMax"))
        if annonce_valide(a.get("debut"), a.get("fin"), aff_min, aff_max, aujourdhui):
            return {"lien": a.get("lien"), "debut": a["debut"], "fin": a["fin"], "aff_min": aff_min, "aff_max": aff_max,
                    "annonceur": a.get("annonceur"), "nom": a.get("nom")}
    return None


def _noter_suggestions(reg: dict, resultats: list[dict], aujourdhui: date) -> None:
    for r in resultats:
        reg["mots"][r["mot"]] = aujourdhui.isoformat()
        for brut in r.get("domaines") or []:
            d = normalise_domaine(brut)
            if d not in reg["a_controler"] and _a_garder(reg, d, aujourdhui):
                reg["a_controler"].append(d)


def _noter_controles(reg: dict, resultats: list[dict], aujourdhui: date) -> None:
    for r in resultats:
        d = normalise_domaine(r["domaine"])
        preuve = _preuve(r, aujourdhui)
        registre.noter_verification(reg, d, preuve is not None, preuve, aujourdhui)
        if d in reg["a_controler"]:
            reg["a_controler"].remove(d)


def _appel(reg: dict, client, sous_commande: str, elements: list[str], traiter, sauver) -> list[dict]:
    try:
        resultats = client(sous_commande, elements)
    except Arret as arret:
        traiter(arret.partiels)
        sauver(reg)
        raise
    traiter(resultats)
    sauver(reg)
    return resultats


def _lire_base(reg: dict, n_fichiers: int, aujourdhui: date, lire_fichier, sauver) -> None:
    """Lit les fichiers de la base publique qui manquent pour en avoir n_fichiers en attente, sans appeler Transparency :
    la base est servie par Cloud Storage, que la page « sorry » ne bloque pas. On garde la plus ancienne annonce de
    chaque annonceur neuf ; son domaine se cherche ensuite sur Transparency."""
    lue = reg.setdefault("base_lue", {})
    for i in base_publique.prochains_fichiers(reg, max(0, n_fichiers - len(lue))):
        meilleures: dict[str, dict] = {}
        for ligne in lire_fichier(i, aujourdhui):
            if ligne["annonceur"] in reg["annonceurs"] or est_grande_enseigne(ligne.get("nom") or ""):
                continue
            if ligne["annonceur"] not in meilleures or ligne["debut"] < meilleures[ligne["annonceur"]]["debut"]:
                meilleures[ligne["annonceur"]] = ligne
        lue[str(i)] = list(meilleures.values())
        sauver(reg)


def _source_base(reg: dict, n_fichiers: int, aujourdhui: date, client, lire_fichier, sauver) -> None:
    _lire_base(reg, n_fichiers, aujourdhui, lire_fichier, sauver)
    for i, lignes in list(reg["base_lue"].items()):
        # Un annonceur présent dans deux fichiers lus d'avance n'est cherché qu'une fois.
        meilleures = {l["annonceur"]: l for l in lignes if l["annonceur"] not in reg["annonceurs"]}
        noms = {a: nom_nettoye(l.get("nom") or "") for a, l in meilleures.items()}
        a_chercher = sorted({n for n in noms.values() if len(n) >= 3})
        proposes: dict[str, list[str]] = {}
        for r in client("suggestions", a_chercher) if a_chercher else []:
            doms = [normalise_domaine(x) for x in r.get("domaines") or []]
            proposes[r["mot"]] = [d for d in dict.fromkeys(doms) if d and not est_grande_enseigne(d)][:ESSAIS_DOMAINE]
        paires = [f"{a}={d}" for a, n in noms.items() for d in proposes.get(n, [])]
        trouves: dict[str, str] = {}
        for r in client("paires", paires) if paires else []:
            if r.get("correspond") and r["annonceur"] not in trouves:
                trouves[r["annonceur"]] = normalise_domaine(r["domaine"])
        for annonceur, ligne in meilleures.items():
            domaine = trouves.get(annonceur)
            reg["annonceurs"][annonceur] = {"vu": aujourdhui.isoformat(), "domaine": domaine}
            if domaine and registre.a_verifier(reg, domaine, aujourdhui):
                preuve = {k: ligne[k] for k in ("lien", "debut", "fin", "aff_min", "aff_max", "annonceur")}
                preuve["nom"] = ligne.get("nom")
                registre.noter_verification(reg, domaine, True, preuve, aujourdhui)
        reg["fichiers_base"].append(int(i))
        del reg["base_lue"][i]
        sauver(reg)


def pendant_frein(reg: dict, n_fichiers: int, aujourdhui: date, lire_fichier, lire_boutique, dormir, sauver=lambda reg: None) -> None:
    """Transparency bloque : on avance ce qui ne passe pas par lui (Raji, 2026-10-28 : « continuer autre part »).
    Les fichiers de la base publique qui manquent à la passe, puis les catalogues Shopify des sites déjà validés."""
    _lire_base(reg, n_fichiers, aujourdhui, lire_fichier, sauver)
    _catalogues(reg, lire_boutique, dormir, sauver)


def _plans(reg: dict, domaines: list[str], lire_boutique, dormir, sauver, hebergeur) -> None:
    """Plan du site de chaque domaine en attente de tri : la niche se juge sur les produits, jamais sur le nom seul
    (Raji, 2026-10-29). Lu par lots de 200, sauvé après chaque lot. Un frein de Shopify ne touche que ses boutiques :
    les autres sites des lots suivants sont lus quand même, les boutiques attendent 30 min. S'il en reste
    PLANS_SANS_ATTENTE au plus, elles vont au tri sans plan (passe 10 : 1 h d'attente pour 18 boutiques)."""
    plans = reg.setdefault("plans", {})
    for tour in range(3):
        if tour:
            dormir(PAUSE_FREIN)
        freine = False
        for lot in _lots([d for d in domaines if d not in plans], 200):
            lus, frein_lot = catalogue.lire_plans(lot, dormir, lire=lire_boutique, hebergeur=hebergeur, pause=PAUSE_BOUTIQUE,
                                                  shopify=not freine)
            plans.update(lus)
            sauver(reg)
            freine = freine or frein_lot
        if not freine or sum(d not in plans for d in domaines) <= PLANS_SANS_ATTENTE:
            return


def _catalogues(reg: dict, lire_boutique, dormir, sauver) -> None:
    premier = True
    plans = reg.get("plans", {})
    for domaine, entree in reg["domaines"].items():
        if not entree.get("valide") or entree.get("rendu") or "catalogue" in entree or "decision" in entree:
            continue
        if domaine in plans:  # lu au tri
            entree["catalogue"] = plans.pop(domaine)
            sauver(reg)
            continue
        if not premier:
            dormir(PAUSE_BOUTIQUE)
        premier = False
        try:
            entree["catalogue"] = lire_boutique(domaine)
        except catalogue.Frein:
            return  # Shopify freine : les catalogues manquants seront lus à la prochaine passe
        sauver(reg)


def ligne_tri(domaine: str, plan: dict | None) -> str:
    if not plan:  # Shopify freinait : plan pas lu, le nom seul ne juge rien
        return f"{domaine} | sans plan : non lu"
    if plan.get("nb"):
        return f"{domaine} | {plan['nb']} produits : {' · '.join(plan['titres'][:8])}"
    return f"{domaine} | sans plan : {plan.get('titre') or plan.get('erreur')}"


def candidats(reg: dict) -> list[dict]:
    return dedoublonne([{"domaine": d, "preuve": e["preuve"], "catalogue": e.get("catalogue")}
                        for d, e in reg["domaines"].items() if e.get("valide") and not e.get("rendu") and "decision" not in e])


def noter_decisions(reg: dict, decisions: list[dict], passe: int) -> None:
    for decision in decisions:
        entree = reg["domaines"].get(normalise_domaine(decision["domaine"]))
        if entree is not None:
            entree["decision"] = {"garde": bool(decision.get("garde")), "raison": decision.get("raison", ""), "passe": passe}


class LecteurPlans:
    """Lit d'avance, dans un fil à part, le plan du site des domaines trouvés pendant que les Chrome cherchent sur Google
    (Raji, 2026-10-31) : Shopify et Transparency gardent chacun leur rythme, et le tri n'attend plus la lecture. Seul le
    fil principal touche au registre : les plans lus attendent dans `_lus` qu'il les verse avant chaque sauvegarde."""

    def __init__(self, lire_boutique, dormir, hebergeur, groupe: int = 20):
        self._file: queue.Queue = queue.Queue()
        self._vus: set[str] = set()
        self._lus: dict[str, dict] = {}
        self._verrou = threading.Lock()
        self._fin = threading.Event()
        self.erreur: Exception | None = None
        self._fil = threading.Thread(target=self._tourner, args=(lire_boutique, dormir, hebergeur, groupe), name="lecteur-plans", daemon=True)
        self._fil.start()

    def ajouter(self, domaines: list[str]) -> None:
        for d in domaines:
            if d not in self._vus:
                self._vus.add(d)
                self._file.put(d)

    def _tourner(self, lire, dormir, hebergeur, groupe: int) -> None:
        shopify = True
        while not self._fin.is_set():
            try:
                lot = [self._file.get(timeout=0.1)]
            except queue.Empty:
                continue
            while len(lot) < groupe and not self._file.empty():
                lot.append(self._file.get_nowait())
            try:
                lus, freine = catalogue.lire_plans(lot, dormir, lire=lire, hebergeur=hebergeur, pause=PAUSE_BOUTIQUE, shopify=shopify)
            except Exception as e:  # les plans manquants seront lus avant le tri, comme avant
                self.erreur = e
                return
            with self._verrou:
                self._lus.update(lus)
            # Shopify freine : ses boutiques attendront la lecture d'avant le tri, qui sait patienter 30 min.
            shopify = shopify and not freine

    def verser(self, reg: dict) -> None:
        with self._verrou:
            reg.setdefault("plans", {}).update(self._lus)
            self._lus.clear()

    def arreter(self, reg: dict) -> None:
        self._fin.set()
        self._fil.join()
        self.verser(reg)
        if self.erreur:
            print(f"Lecture d'avance des plans interrompue ({self.erreur}).", flush=True)


def _sans_plan(reg: dict) -> list[str]:
    plans = reg.get("plans", {})
    return [d for d in a_trier(reg) if d not in plans]


def collecte(reg: dict, mots: list[str], n_fichiers: int, aujourdhui: date, client, lire_fichier, lire_boutique, dormir,
             sauver=lambda reg: None, hebergeur=lambda domaine: "autre") -> list[dict]:
    reg.setdefault("a_controler", [])
    lecteur = LecteurPlans(lire_boutique, dormir, hebergeur)

    def sauver_avec_plans(r: dict) -> None:
        lecteur.verser(r)
        sauver(r)

    try:
        lecteur.ajouter(_sans_plan(reg))
        # La barre de recherche trouve les noms qui contiennent le mot : « lampe » trouve déjà les « lampes ». Le pluriel
        # n'apporte quelque chose que si le singulier a atteint la limite de résultats (LIMITE_SUGGESTIONS).
        for lot in _lots(mots_a_chercher(reg, mots), taille_lot()):
            resultats = _appel(reg, client, "suggestions", lot, lambda res: _noter_suggestions(reg, res, aujourdhui), sauver_avec_plans)
            lecteur.ajouter(_sans_plan(reg))
            pleins = [pluriel(r["mot"]) for r in resultats if len(r.get("domaines") or []) >= LIMITE_SUGGESTIONS]
            pleins = [p for p in dict.fromkeys(pleins) if p and p not in reg["mots"]]
            if pleins:
                _appel(reg, client, "suggestions", pleins, lambda res: _noter_suggestions(reg, res, aujourdhui), sauver_avec_plans)
                lecteur.ajouter(_sans_plan(reg))
        _source_base(reg, n_fichiers, aujourdhui, client, lire_fichier, sauver_avec_plans)
    finally:
        lecteur.arreter(reg)
    attente = a_trier(reg)
    if attente:
        _plans(reg, attente, lire_boutique, dormir, sauver, hebergeur)
        sauver(reg)
        raise TriAttendu(attente)
    while reg["a_controler"]:
        lot = reg["a_controler"][:taille_lot()]
        _appel(reg, client, "controle", lot, lambda res: _noter_controles(reg, res, aujourdhui), sauver)
        reg["a_controler"] = [d for d in reg["a_controler"] if d not in lot]
    plans = reg.get("plans", {})
    for d in [d for d in plans if (reg["domaines"].get(d) or {}).get("verifie") and not reg["domaines"][d].get("valide")]:
        del plans[d]
    _catalogues(reg, lire_boutique, dormir, sauver)
    return candidats(reg)


def sites_pour_note(reg: dict, decisions: list[dict]) -> list[dict]:
    sites = []
    for decision in decisions:
        if not decision.get("garde"):
            continue
        domaine = normalise_domaine(decision["domaine"])
        entree = reg["domaines"][domaine]
        if not entree.get("valide"):
            continue
        preuve = entree.get("preuve") or {}
        sites.append({"domaine": domaine, "niche": decision["niche"], "vendeur": decision["vendeur"], "debut": preuve.get("debut"),
                      "aff_min": preuve.get("aff_min"), "aff_max": preuve.get("aff_max"), "lien": preuve.get("lien"),
                      "deja_vu": bool(entree.get("rendu"))})
    return sites


def main(argv: list[str]) -> int:
    global CHROMES
    parseur = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    commun = argparse.ArgumentParser(add_help=False)
    commun.add_argument("--registre", default=str(registre.CHEMIN))
    sous = parseur.add_subparsers(dest="commande", required=True)
    p = sous.add_parser("collecte", parents=[commun])
    p.add_argument("--mots", required=True)
    p.add_argument("--fichiers-base", type=int, default=50)
    p.add_argument("--dossier", required=True)
    p = sous.add_parser("tri", parents=[commun])
    p.add_argument("--ecarter", required=True)
    p = sous.add_parser("note", parents=[commun])
    p.add_argument("--decisions", required=True)
    p.add_argument("--rattrapage", nargs="?", const="", default=None, metavar="PARTIE",
                   help="passe de rattrapage, livrée en une ou plusieurs parties : ne prend pas de numéro de passe")
    p.add_argument("--sortie", default=str(registre.CHEMIN.parent))
    p = sous.add_parser("reponse", parents=[commun])
    p.add_argument("domaine")
    p.add_argument("texte")
    p = sous.add_parser("exclure", parents=[commun])
    p.add_argument("mot")
    args = parseur.parse_args(argv)

    chemin = Path(args.registre)
    reg = registre.charger(chemin)
    aujourdhui = date.today()

    verrou = chemin.with_suffix(".verrou")
    if args.commande in ("collecte", "tri") and verrou.exists():
        try:
            os.kill(int(verrou.read_text().strip()), 0)
            print(f"ARRÊT : une passe tourne déjà (PID {verrou.read_text().strip()}).")
            return 5
        except (ValueError, ProcessLookupError, PermissionError):
            pass  # verrou laissé par une passe morte

    if args.commande == "tri":
        gardes, ecartes, inconnus = trier(reg, Path(args.ecarter).read_text(encoding="utf-8").split())
        registre.sauver(reg, chemin)
        print(f"Tri : {gardes} domaines gardés, {ecartes} écartés." + (f" Absents de la file, ignorés : {', '.join(inconnus)}." if inconnus else ""))
        return 0

    if args.commande == "collecte":
        dossier = Path(args.dossier)
        dossier.mkdir(parents=True, exist_ok=True)
        verrou.write_text(str(os.getpid()), encoding="utf-8")
        mots = Path(args.mots).read_text(encoding="utf-8").split()
        code = 0
        lus_avant = len(reg.get("fichiers_base", []))
        try:
            for essai in range(1, ESSAIS_FREIN + 1):
                manquants = max(0, args.fichiers_base - (len(reg.get("fichiers_base", [])) - lus_avant))
                try:
                    collecte(reg, mots, manquants, aujourdhui, client_surveille, base_publique.lire_fichier, catalogue.lire_boutique,
                             dormir_mural, sauver=lambda r: registre.sauver(r, chemin), hebergeur=catalogue.hebergeur_du)
                    break
                except Frein:
                    if essai == ESSAIS_FREIN:
                        raise
                    if CHROMES > CHROMES_APRES_FREIN:
                        print(f"FREIN avec {CHROMES} Chrome : la passe repasse à {CHROMES_APRES_FREIN} Chrome.", flush=True)
                        CHROMES = CHROMES_APRES_FREIN
                    fin = time.time() + PAUSE_FREIN
                    print(f"FREIN à {time.strftime('%H:%M')} : Transparency bloque ou freine. Travail sans Transparency, puis "
                          f"nouvel essai vers {time.strftime('%H:%M', time.localtime(fin))} ({essai}/{ESSAIS_FREIN - 1}).", flush=True)
                    manquants = max(0, args.fichiers_base - (len(reg.get("fichiers_base", [])) - lus_avant))
                    try:
                        pendant_frein(reg, manquants, aujourdhui, base_publique.lire_fichier, catalogue.lire_boutique, dormir_mural,
                                      sauver=lambda r: registre.sauver(r, chemin))
                    except Exception as e:  # réseau coupé aussi : ce travail-là reprendra avec la passe
                        print(f"Travail sans Transparency interrompu ({e}).", flush=True)
                    dormir_mural(max(0, round(fin - time.time())))
        except TriAttendu as tri:
            code = 6
            plans = reg.get("plans", {})
            (dossier / "a_trier.txt").write_text("".join(ligne_tri(d, plans.get(d)) + "\n" for d in tri.domaines), encoding="utf-8")
            print(f"TRI : {len(tri.domaines)} domaines à trier sur les produits de leur plan du site -> {dossier / 'a_trier.txt'}. Écris ceux qui ne sont pas "
                  "des sites de niche dans un fichier, lance `passe.py tri --ecarter <fichier>`, puis relance la collecte.")
            non_lus = sum(1 for d in tri.domaines if not plans.get(d))
            if non_lus:
                print(f"PLANS NON LUS : {non_lus} sur {len(tri.domaines)} (Shopify freine). Ils sont notés « sans plan : non lu » "
                      "dans a_trier.txt : garde-les, leur catalogue sera lu au jugement.")
        except Frein:
            code = 3
            print("ARRÊT : Transparency freine ou bloque encore après 12 h d'attente (page « sorry », HTTP 429 ou 5xx, délai dépassé). "
                  "Relancer plus tard, la passe reprendra où elle en est.")
        except Illisible:
            code = 4
            print("ARRÊT : réponse de Transparency illisible ou appel refusé. Rien n'a été conclu sur le lot en cours.")
        except Exception as e:  # coupure réseau, page qui ne charge pas : on garde ce qui est fait
            code = 1
            print(f"ARRÊT : erreur inattendue ({e}). Relancer plus tard, la passe reprendra où elle en est.")
        finally:
            verrou.unlink(missing_ok=True)
        registre.sauver(reg, chemin)
        liste = candidats(reg)
        (dossier / "candidats.json").write_text(json.dumps(liste, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"{len(liste)} candidats validés à juger -> {dossier / 'candidats.json'}")
        return code

    if args.commande == "note":
        decisions = json.loads(Path(args.decisions).read_text(encoding="utf-8"))
        sites = sites_pour_note(reg, decisions)
        # Passe de rattrapage (Raji, 2026-10-29) : les domaines écartés sur leur seul nom, rejugés sur leur plan du site.
        rattrapage = args.rattrapage is not None
        passe = (f"de rattrapage, partie {args.rattrapage}" if args.rattrapage else "de rattrapage") if rattrapage else reg["derniere_passe"] + 1
        fichier = Path(args.sortie) / note.nom_fichier(passe, aujourdhui)
        fichier.write_text(note.rendre_note(sites, passe, aujourdhui), encoding="utf-8")
        page = Path(args.sortie) / note.nom_page(passe, aujourdhui)
        page.write_text(note.rendre_page(sites, passe, aujourdhui), encoding="utf-8")
        marque = "rattrapage" if rattrapage else passe
        noter_decisions(reg, decisions, marque)
        registre.noter_rendu(reg, [s["domaine"] for s in sites if not s["deja_vu"]], marque, aujourdhui)
        if not rattrapage:
            reg["derniere_passe"] = passe
        registre.sauver(reg, chemin)
        print(fichier)
        print(page)
        return 0

    if args.commande == "reponse":
        registre.noter_reponse(reg, args.domaine, args.texte)
    elif args.commande == "exclure":
        registre.exclure_niche(reg, args.mot)
    registre.sauver(reg, chemin)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
