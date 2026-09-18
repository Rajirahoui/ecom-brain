# Couche avis et confiance, plan d'exécution

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Remettre sur le store Chateliers les étoiles, les avis avec photos et la bande de confiance, montés exclusivement sur des données réellement relevées chez le fournisseur.

**Architecture:** Quatre scripts Python écrivent la donnée (collecte, tri des photos, téléversement, métachamps), trois snippets Liquid la rendent, un harnais la contrôle. Le thème ne calcule rien : il affiche ce que les métachamps portent, et n'affiche rien quand ils sont absents. Toute écriture de thème se fait sur une COPIE, jamais sur le thème en ligne ; Raji publie lui même.

**Tech Stack:** Python 3 (stdlib seule, `urllib`), Shopify Admin GraphQL API 2025-07 via `build-theme/shopify.py`, Liquid, `sips` pour les images.

**Spec:** `docs/superpowers/specs/2026-09-17-avis-et-confiance-design.md`

## Global Constraints

- **Gate HALAL, veto.** Aucun avis, chiffre, note ou photo inventé. Tout ce qui s'affiche est relevé et traçable. Un texte d'avis se cite mot pour mot ou ne se cite pas.
- **Aucun `aggregateRating` ni `Review` en JSON-LD.** `snippets/ch-schema.liquid` garde son refus. Les 27 offres approuvées à Merchant Center le 17/09 sont le bien le plus fragile du chantier.
- **Règle image :** zéro visage d'homme visible, aucune femme. Sur les photos d'acheteurs, toute personne visible, même une main, écarte la photo. Le tri se fait **à l'œil**, jamais au nom de fichier.
- **Aucune écriture sur le thème en ligne.** `THEME_LIVE` est lu par `pousser_sections.theme_live()`. Les écritures de ce plan visent une copie créée par `apercu_theme.py`.
- **Le garde-fou `garde_gmc.py` refuse toute chaîne de `interdits.py` vers n'importe quel thème.** Ne jamais le contourner avec `--forcer`.
- **Zéro tiret cadratin** dans toute chaîne écrite, code et copy compris.
- **Deux compteurs à ne pas confondre :** le nombre de **notes** est `positiveNum + neutralNum + negativeNum` et c'est lui qui s'affiche ; `totalNum` est le nombre d'avis **écrits**.
- **Six produits n'ont aucune note** (2 parcours muraux, 4 griffoirs muraux) : ils n'ont aucun métachamp d'avis et n'affichent aucune étoile.
- Répertoire de travail des scripts : `Niches/arbre-a-chat/build-theme/`. Sourcer `~/.shopify-ecombrain.env` avant toute exécution.

---

## Structure des fichiers

| Fichier | Responsabilité |
|---|---|
| `build-theme/avis_source.py` | **Créé.** Parse une réponse de l'API d'avis. Aucun accès réseau, donc testable seul. |
| `build-theme/avis_collecte.py` | **Créé.** Appelle l'API pour les 15 références, écrit `build-theme/avis/releve-<date>.json`. |
| `build-theme/avis_photos.py` | **Créé.** Télécharge les photos candidates, les réduit, écrit une planche contact par produit pour la revue à l'œil. |
| `build-theme/avis_televerser.py` | **Créé.** Téléverse les photos retenues dans les fichiers Shopify, préfixe `ch-avis-`. |
| `build-theme/avis_metachamps.py` | **Créé.** Écrit `fiche.note`, `fiche.avis_n`, `fiche.avis` depuis le relevé. |
| `build-theme/verif_avis.py` | **Créé.** Contrôle live : étoile affichée = métachamp = relevé, aucun `aggregateRating`. |
| `build-theme/test_avis_source.py` | **Créé.** Tests du parseur. |
| `snippets/ch-etoiles.liquid` | **Créé.** Rend une ligne d'étoiles, trois variantes par paramètre. |
| `snippets/ch-avis.liquid` | **Créé.** Rend la section avis complète. |
| `snippets/ch-carte-produit.liquid` | **Modifié.** Ligne d'étoiles sous le titre de carte. |
| `sections/ch-fiche-produit.liquid` | **Modifié.** Ligne d'étoiles au dessus du titre, section avis en bas, desktop et mobile. |
| `sections/ch-fiche.liquid` | **Modifié.** Idem pour la fiche du Massif, écrite en dur. |
| `sections/ch-accueil.liquid` | **Modifié.** Ligne d'étoiles du héros et bande de confiance, desktop et mobile. |
| `build-theme/interdits.py` | **Modifié.** Ajout des chaînes que la couche avis ne doit jamais servir. |

---

### Task 1 : le parseur de la réponse d'avis

**Files:**
- Create: `Niches/arbre-a-chat/build-theme/avis_source.py`
- Test: `Niches/arbre-a-chat/build-theme/test_avis_source.py`

**Interfaces:**
- Consumes: rien.
- Produces: `statistiques(reponse: dict) -> dict` rendant `{"note": float, "notes": int, "ecrits": int, "ventilation": {"5": int, "4": int, "3": int, "12": int}}` ; `avis_utiles(reponse: dict, mini_etoiles: int = 4) -> list[dict]` rendant des entrées `{"texte": str, "pays": str, "date": str, "etoiles": int, "photos": list[str], "traduit": bool}`.

- [ ] **Step 1: Poser la fixture, une vraie réponse déjà relevée**

```bash
cd "Niches/arbre-a-chat/build-theme" && mkdir -p tests-fixtures
cp /private/tmp/claude-501/*/scratchpad/avis-1005008998367322.json tests-fixtures/avis-170.json 2>/dev/null \
  || curl -s -A "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36" \
     -H "Accept-Language: fr-FR,fr;q=0.9" \
     "https://feedback.aliexpress.com/pc/searchEvaluation.do?productId=1005008998367322&lang=fr_FR&country=FR&page=1&pageSize=20&filter=all&sort=complex_default" \
     -o tests-fixtures/avis-170.json
python3 -c "import json;d=json.load(open('tests-fixtures/avis-170.json'))['data'];print(d['productEvaluationStatistic']['evarageStar'], d['totalNum'])"
```

Attendu : `4.9 360`.

- [ ] **Step 2: Écrire le test qui échoue**

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Parseur des reponses d'avis fournisseur. Se lance seul ou sous pytest."""
import json
import sys
from pathlib import Path

from avis_source import avis_utiles, statistiques

FIXTURE = json.loads((Path(__file__).parent / "tests-fixtures" / "avis-170.json").read_text())


def test_le_nombre_de_notes_n_est_pas_le_nombre_d_avis_ecrits():
    """Le piege : totalNum compte les avis ECRITS, l'etoile porte sur les NOTES."""
    s = statistiques(FIXTURE)
    assert s["notes"] == 361
    assert s["ecrits"] == 360
    assert s["notes"] != s["ecrits"]


def test_la_note_est_celle_du_fournisseur_jamais_recalculee():
    assert statistiques(FIXTURE)["note"] == 4.9


def test_la_ventilation_ne_separe_pas_une_et_deux_etoiles():
    """Le fournisseur ne publie pas le partage : on ne l'invente pas."""
    v = statistiques(FIXTURE)["ventilation"]
    assert v["5"] == 342 and v["4"] == 13 and v["3"] == 3 and v["12"] == 3
    assert sum(v.values()) == statistiques(FIXTURE)["notes"]


def test_un_avis_porte_son_texte_son_pays_et_sa_date():
    a = avis_utiles(FIXTURE)[0]
    assert a["texte"] and a["pays"] and a["date"]
    assert 1 <= a["etoiles"] <= 5


def test_aucun_nom_d_acheteur_ne_sort_du_parseur():
    """Les noms sont anonymises a la source, et on ne les propage pas."""
    for a in avis_utiles(FIXTURE):
        assert "nom" not in a and "buyerName" not in a


def test_un_avis_traduit_est_signale_comme_tel():
    fr = [a for a in avis_utiles(FIXTURE) if a["pays"] == "FR"]
    autres = [a for a in avis_utiles(FIXTURE) if a["pays"] != "FR"]
    assert fr and not fr[0]["traduit"]
    assert autres and autres[0]["traduit"]


def test_les_avis_faibles_sont_ecartes_du_rendu_pas_du_comptage():
    """On ne montre que 4 et 5 etoiles, mais la ventilation garde tout."""
    assert all(a["etoiles"] >= 4 for a in avis_utiles(FIXTURE, mini_etoiles=4))
    assert statistiques(FIXTURE)["ventilation"]["12"] == 3


def main():
    echecs = 0
    for nom, fn in sorted(globals().items()):
        if nom.startswith("test_") and callable(fn):
            try:
                fn()
                print("ok   ", nom)
            except Exception as e:  # noqa: BLE001
                echecs += 1
                print("ECHEC", nom, repr(e))
    print(f"{echecs} echec(s)")
    return 1 if echecs else 0


if __name__ == "__main__":
    sys.exit(main())
```

- [ ] **Step 3: Lancer le test, vérifier qu'il échoue**

Run: `cd "Niches/arbre-a-chat/build-theme" && python3 test_avis_source.py`
Expected: `ModuleNotFoundError: No module named 'avis_source'`

- [ ] **Step 4: Écrire le parseur**

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Lit une reponse de l'API d'avis du fournisseur. Aucun acces reseau ici :
tout ce qui touche au reseau vit dans avis_collecte.py, pour que ce parseur
soit eprouvable sur une fixture.

Le piege central, qui a deja trompe un releve du vault : `totalNum` est le
nombre d'avis ECRITS, toujours plus bas que le nombre de NOTES. L'etoile
affichee porte sur les notes.
"""

# Le fournisseur ne publie pas le partage entre une et deux etoiles : la
# ventilation les garde ensemble sous la cle "12" plutot que d'inventer un
# partage.
CLES = {"5": "fiveStarNum", "4": "fourStarNum"}


def statistiques(reponse):
    d = reponse["data"]
    st = d["productEvaluationStatistic"]
    notes = st["positiveNum"] + st["neutralNum"] + st["negativeNum"]
    return {
        "note": round(float(st["evarageStar"]), 1),
        "notes": notes,
        "ecrits": d["totalNum"],
        "ventilation": {
            "5": st["fiveStarNum"],
            "4": st["fourStarNum"],
            "3": st["neutralNum"],
            "12": st["negativeNum"],
        },
    }


def avis_utiles(reponse, mini_etoiles=4):
    """Les avis affichables : texte non vide, au moins `mini_etoiles`.
    Aucun nom d'acheteur ne sort d'ici, meme anonymise."""
    out = []
    for a in reponse["data"]["evaViewList"]:
        etoiles = int(a.get("buyerEval", 0)) // 20
        if etoiles < mini_etoiles:
            continue
        pays = (a.get("buyerCountry") or "").upper()
        traduction = (a.get("buyerTranslationFeedback") or "").strip()
        original = (a.get("buyerFeedback") or "").strip()
        texte = traduction or original
        if not texte:
            continue
        out.append({
            "texte": texte,
            "pays": pays,
            "date": a.get("evalDate") or "",
            "etoiles": etoiles,
            "photos": list(a.get("images") or []),
            # Un avis francais publie tel quel n'est pas traduit ; tout autre
            # pays l'est, et le rendu doit le dire.
            "traduit": pays != "FR",
        })
    return out
```

- [ ] **Step 5: Lancer le test, vérifier qu'il passe**

Run: `cd "Niches/arbre-a-chat/build-theme" && python3 test_avis_source.py`
Expected: `0 echec(s)`, 7 lignes `ok`.

- [ ] **Step 6: Commit**

```bash
git add "Niches/arbre-a-chat/build-theme/avis_source.py" "Niches/arbre-a-chat/build-theme/test_avis_source.py" "Niches/arbre-a-chat/build-theme/tests-fixtures/avis-170.json"
git commit -m "feat(arbre-a-chat): parseur des avis fournisseur, notes et avis ecrits separes"
```

---

### Task 2 : la collecte sur les quinze références

**Files:**
- Create: `Niches/arbre-a-chat/build-theme/avis_collecte.py`
- Read: `Niches/arbre-a-chat/DSERS — feuille de mapping.md`

**Interfaces:**
- Consumes: `avis_source.statistiques`, `avis_source.avis_utiles`.
- Produces: `build-theme/avis/releve-<AAAA-MM-JJ>.json`, de forme `{"releve_le": "2026-09-17", "produits": {"<handle>": {"ref": "<id>", "note": 4.9, "notes": 361, "ecrits": 360, "ventilation": {...}, "avis": [...]}}, "agregat": {"note": 4.9, "notes": 2895, "produits_notes": 9}}`.

- [ ] **Step 1: Écrire le script**

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Releve les notes et les avis des 15 references chez le fournisseur.

Ecrit UN fichier date par passage, jamais en place : un releve est une mesure,
elle ne se corrige pas, elle se refait. Le vault portait 876 avis pour le 184 et
82 pour le Massif, releves le 28/08 ; le 17/09 les vrais chiffres etaient 798 et
76. Un chiffre recopie derive, un chiffre releve non.

Usage : python3 avis_collecte.py            releve et ecrit
        python3 avis_collecte.py --montrer  affiche sans ecrire
"""
import json
import sys
import time
import urllib.request
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from avis_source import avis_utiles, statistiques  # noqa: E402

RACINE = Path(__file__).parent
SORTIE = RACINE / "avis"
UA = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/124.0 Safari/537.36")
API = ("https://feedback.aliexpress.com/pc/searchEvaluation.do"
       "?productId={ref}&lang=fr_FR&country=FR&page=1&pageSize=20"
       "&filter=all&sort=complex_default")

# handle Shopify -> reference fournisseur, recopie de « DSERS, feuille de mapping ».
REFS = {
    "le-massif": "1005008832320186",
    "arbre-a-chat-184-cm-7-poteaux": "1005009660693142",
    "arbre-a-chat-170-cm-multi-niveaux": "1005008998367322",
    "arbre-a-chat-du-sol-au-plafond-5-niveaux": "1005010173549875",
    "arbre-a-chat-compact-2-configurations": "1005006864981420",
    "arbre-a-chat-multi-niveaux-double-niche": "1005008824677113",
    "arbre-a-chat-nid-ferme-entree-de-gamme": "1005010285586174",
    "griffoir-vertical-42-cm-base-stable": "1005012856522726",
    "griffoir-mural-sisal-forme-feuille": "1005013045782601",
    "griffoir-mural-sisal-forme-souris": "1005010535976447",
    "planche-murale-sisal-lot-de-2": "1005012941049122",
    "parcours-mural-3-elements": "1005013004868734",
    "parcours-mural-5-elements": "1005012961240617",
    "hamac-mural": "1005011761871992",
    "herbe-a-chat-sechee": "1005007306677428",
}


def interroger(ref):
    req = urllib.request.Request(API.format(ref=ref), headers={
        "User-Agent": UA, "Accept-Language": "fr-FR,fr;q=0.9"})
    return json.loads(urllib.request.urlopen(req, timeout=30).read())


def main():
    montrer = "--montrer" in sys.argv
    produits, total_n, total_pondere = {}, 0, 0.0
    for handle, ref in REFS.items():
        time.sleep(0.8)
        try:
            rep = interroger(ref)
            st = statistiques(rep)
        except Exception as e:  # noqa: BLE001
            print(f"  {handle} : ARRET, {e!r}")
            return 1
        if st["notes"] == 0:
            print(f"  {handle} : aucune note, ignore")
            continue
        produits[handle] = {"ref": ref, **st, "avis": avis_utiles(rep)}
        total_n += st["notes"]
        total_pondere += st["note"] * st["notes"]
        print(f"  {handle} : {st['note']} sur {st['notes']} notes, "
              f"{len(produits[handle]['avis'])} avis retenus")

    releve = {
        "releve_le": date.today().isoformat(),
        "produits": produits,
        "agregat": {
            "note": round(total_pondere / total_n, 1),
            "notes": total_n,
            "produits_notes": len(produits),
        },
    }
    print(f"\nagregat : {releve['agregat']['note']} sur {total_n} notes, "
          f"{len(produits)} produits notes sur {len(REFS)}")
    if montrer:
        return 0
    SORTIE.mkdir(exist_ok=True)
    chemin = SORTIE / f"releve-{releve['releve_le']}.json"
    chemin.write_text(json.dumps(releve, ensure_ascii=False, indent=1))
    print(f"ecrit : {chemin}")
    return 0


sys.exit(main())
```

- [ ] **Step 2: Lancer en affichage seul**

Run: `cd "Niches/arbre-a-chat/build-theme" && python3 avis_collecte.py --montrer`
Expected: neuf produits notés, six ignorés, et la ligne `agregat : 4.9 sur 2895 notes, 9 produits notes sur 15`. Un écart sur l'agrégat signale une dérive depuis le 17/09 : c'est normal et c'est la raison d'être du relevé daté.

- [ ] **Step 3: Écrire le relevé**

Run: `cd "Niches/arbre-a-chat/build-theme" && python3 avis_collecte.py`
Expected: `ecrit : .../avis/releve-<date>.json`

- [ ] **Step 4: Commit**

```bash
git add "Niches/arbre-a-chat/build-theme/avis_collecte.py" "Niches/arbre-a-chat/build-theme/avis/"
git commit -m "feat(arbre-a-chat): releve date des notes et avis fournisseur sur les 15 references"
```

---

### Task 3 : les photos, téléchargement et revue à l'œil

**Files:**
- Create: `Niches/arbre-a-chat/build-theme/avis_photos.py`

**Interfaces:**
- Consumes: le relevé de la tâche 2.
- Produces: `build-theme/avis/photos/<handle>/<n>.jpg` et `build-theme/avis/photos/retenues.json`, de forme `{"<handle>": ["<n>.jpg", ...]}`.

- [ ] **Step 1: Écrire le script**

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Telecharge les photos d'acheteurs du dernier releve et les prepare pour une
revue A L'OEIL.

Le tri ne s'automatise pas. La regle image du vault interdit tout visage d'homme
visible et toute femme dans le cadre ; une main ou une silhouette de dos suffit a
ecarter une photo, et aucun nom de fichier ni aucune metadonnee ne dit cela. Ce
script descend et reduit, il ne decide pas. La decision s'ecrit dans
retenues.json, apres que quelqu'un a REGARDE chaque image.

Usage : python3 avis_photos.py             telecharge les candidates
        python3 avis_photos.py --etat      dit ce qui est telecharge et retenu
"""
import json
import subprocess
import sys
import urllib.request
from pathlib import Path

RACINE = Path(__file__).parent
AVIS = RACINE / "avis"
PHOTOS = AVIS / "photos"
RETENUES = PHOTOS / "retenues.json"
UA = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/124.0 Safari/537.36")
LARGEUR = 520          # suffisant pour une carte d'avis, leger pour le CDN
MAX_PAR_PRODUIT = 8    # de quoi choisir sans noyer la revue


def dernier_releve():
    fichiers = sorted(AVIS.glob("releve-*.json"))
    if not fichiers:
        raise SystemExit("ARRET : aucun releve. Lancer avis_collecte.py d'abord.")
    return json.loads(fichiers[-1].read_text()), fichiers[-1].name


def telecharger(url, cible):
    req = urllib.request.Request(f"{url}_480x480.jpg", headers={"User-Agent": UA})
    cible.write_bytes(urllib.request.urlopen(req, timeout=30).read())
    subprocess.run(["sips", "-Z", str(LARGEUR), "-s", "format", "jpeg",
                    "-s", "formatOptions", "55", str(cible), "--out", str(cible)],
                   capture_output=True)


def main():
    releve, nom = dernier_releve()
    print(f"releve : {nom}")
    if "--etat" in sys.argv:
        retenues = json.loads(RETENUES.read_text()) if RETENUES.exists() else {}
        for handle in releve["produits"]:
            dossier = PHOTOS / handle
            n = len(list(dossier.glob("*.jpg"))) if dossier.exists() else 0
            print(f"  {handle} : {n} telechargee(s), {len(retenues.get(handle, []))} retenue(s)")
        return 0

    PHOTOS.mkdir(parents=True, exist_ok=True)
    for handle, p in releve["produits"].items():
        dossier = PHOTOS / handle
        dossier.mkdir(exist_ok=True)
        n = 0
        for avis in p["avis"]:
            for url in avis["photos"]:
                if n >= MAX_PAR_PRODUIT:
                    break
                cible = dossier / f"{n}.jpg"
                if not cible.exists():
                    telecharger(url, cible)
                n += 1
            if n >= MAX_PAR_PRODUIT:
                break
        print(f"  {handle} : {n} photo(s)")
    print("\nA FAIRE MAINTENANT, a la main : regarder chaque image de "
          f"{PHOTOS}, ecarter toute photo ou une personne apparait, "
          f"et ecrire les fichiers gardes dans {RETENUES}.")
    return 0


sys.exit(main())
```

- [ ] **Step 2: Télécharger les candidates**

Run: `cd "Niches/arbre-a-chat/build-theme" && python3 avis_photos.py`
Expected: une ligne par produit noté, avec un compte de photos.

- [ ] **Step 3: Regarder chaque photo, une par une**

Ouvrir chaque fichier de `build-theme/avis/photos/<handle>/` avec l'outil de lecture d'images et décider. Écarter dès qu'une personne apparaît, même partiellement. Garder au maximum trois photos par produit, celles qui montrent le produit monté chez quelqu'un.

- [ ] **Step 4: Écrire la décision**

```bash
cd "Niches/arbre-a-chat/build-theme" && cat > avis/photos/retenues.json <<'EOF'
{
  "arbre-a-chat-170-cm-multi-niveaux": ["0.jpg", "3.jpg"]
}
EOF
python3 avis_photos.py --etat
```

Remplacer le contenu par les fichiers réellement retenus après la revue. Un produit dont aucune photo ne passe le tri n'a pas d'entrée : sa section avis s'affichera sans photo, ce qui est un rendu prévu et non un défaut.

- [ ] **Step 5: Commit**

```bash
git add "Niches/arbre-a-chat/build-theme/avis_photos.py" "Niches/arbre-a-chat/build-theme/avis/photos/retenues.json"
git commit -m "feat(arbre-a-chat): photos d'avis telechargees et triees a l'oeil, decision versionnee"
```

---

### Task 4 : téléverser les photos retenues

**Files:**
- Create: `Niches/arbre-a-chat/build-theme/avis_televerser.py`

**Interfaces:**
- Consumes: `avis/photos/retenues.json`, les fichiers de `avis/photos/<handle>/`.
- Produces: `avis/photos/urls.json`, de forme `{"<handle>": {"<fichier>": "<url CDN>"}}`.

- [ ] **Step 1: Écrire le script**

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Televerse les photos d'avis RETENUES dans les fichiers Shopify.

Prefixe `ch-avis-` sur chaque nom : les fichiers d'avis se retrouvent et se
suppriment en lot le jour ou les avis clients remplacent ceux du fournisseur.

Le televersement Shopify est en deux temps, et le second est asynchrone :
`stagedUploadsCreate` rend une cible, on y depose le binaire, `fileCreate`
enregistre, puis le fichier reste en `UPLOADED` un instant avant de passer
`READY` avec son url. On attend READY, sinon l'url est vide et le metachamp
porte une image morte.

Usage : python3 avis_televerser.py            essai a blanc
        python3 avis_televerser.py --ecrire   televerse
"""
import json
import sys
import time
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402

RACINE = Path(__file__).parent
PHOTOS = RACINE / "avis" / "photos"
RETENUES = PHOTOS / "retenues.json"
URLS = PHOTOS / "urls.json"

CIBLE = """mutation($input:[StagedUploadInput!]!){ stagedUploadsCreate(input:$input){
  stagedTargets{ url resourceUrl parameters{ name value } } userErrors{ message } } }"""
CREER = """mutation($files:[FileCreateInput!]!){ fileCreate(files:$files){
  files{ id fileStatus alt ... on MediaImage { image { url } } } userErrors{ message } } }"""
LIRE = """query($ids:[ID!]!){ nodes(ids:$ids){ ... on MediaImage {
  id fileStatus image { url } } } }"""


def deposer(cible, chemin):
    """POST multipart vers la cible signee, sans dependance externe."""
    limite = "----chateliers"
    corps = b""
    for p in cible["parameters"]:
        corps += (f'--{limite}\r\nContent-Disposition: form-data; name="{p["name"]}"'
                  f'\r\n\r\n{p["value"]}\r\n').encode()
    corps += (f'--{limite}\r\nContent-Disposition: form-data; name="file"; '
              f'filename="{chemin.name}"\r\nContent-Type: image/jpeg\r\n\r\n').encode()
    corps += chemin.read_bytes() + f"\r\n--{limite}--\r\n".encode()
    req = urllib.request.Request(cible["url"], data=corps, headers={
        "Content-Type": f"multipart/form-data; boundary={limite}"})
    urllib.request.urlopen(req, timeout=120).read()


def main():
    ecrire = "--ecrire" in sys.argv
    retenues = json.loads(RETENUES.read_text())
    deja = json.loads(URLS.read_text()) if URLS.exists() else {}
    a_faire = [(h, f) for h, fs in retenues.items() for f in fs
               if f not in deja.get(h, {})]
    print(f"{len(a_faire)} photo(s) a televerser")
    for h, f in a_faire:
        print(f"  {h}/{f}")
    if not ecrire or not a_faire:
        if not ecrire:
            print("Essai a blanc. Relancer avec --ecrire.")
        return 0

    ids = {}
    for h, f in a_faire:
        chemin = PHOTOS / h / f
        nom = f"ch-avis-{h}-{f}"
        r = gql(CIBLE, {"input": [{"filename": nom, "mimeType": "image/jpeg",
                                   "httpMethod": "POST", "resource": "FILE"}]})
        cible = r["data"]["stagedUploadsCreate"]["stagedTargets"][0]
        deposer(cible, chemin)
        r2 = gql(CREER, {"files": [{"originalSource": cible["resourceUrl"],
                                    "contentType": "IMAGE",
                                    "alt": f"Photo d'un acheteur du meme produit chez notre fournisseur"}]})
        err = r2["data"]["fileCreate"]["userErrors"]
        if err:
            raise SystemExit(f"ARRET sur {nom} : {err}")
        ids[(h, f)] = r2["data"]["fileCreate"]["files"][0]["id"]
        print(f"  depose {nom}")

    # fileCreate rend le fichier en UPLOADED : son url n'existe qu'une fois READY.
    for essai in range(30):
        time.sleep(3)
        r = gql(LIRE, {"ids": list(ids.values())})
        noeuds = {n["id"]: n for n in r["data"]["nodes"] if n}
        if all(noeuds.get(i, {}).get("fileStatus") == "READY" for i in ids.values()):
            break
    else:
        raise SystemExit("ARRET : des fichiers ne sont pas passes READY en 90 s")

    for (h, f), i in ids.items():
        deja.setdefault(h, {})[f] = noeuds[i]["image"]["url"]
    URLS.write_text(json.dumps(deja, ensure_ascii=False, indent=1))
    print(f"Ecrit : {URLS}")
    return 0


sys.exit(main())
```

- [ ] **Step 2: Essai à blanc**

Run: `cd "Niches/arbre-a-chat/build-theme" && set -a && source ~/.shopify-ecombrain.env && set +a && python3 avis_televerser.py`
Expected: la liste des photos à téléverser, puis `Essai a blanc.`

- [ ] **Step 3: Téléverser**

Run: `cd "Niches/arbre-a-chat/build-theme" && set -a && source ~/.shopify-ecombrain.env && set +a && python3 avis_televerser.py --ecrire`
Expected: une ligne `depose` par photo, puis `Ecrit : .../urls.json`.

- [ ] **Step 4: Vérifier qu'une url répond**

```bash
cd "Niches/arbre-a-chat/build-theme" && python3 -c "
import json; u=json.load(open('avis/photos/urls.json'))
première = next(iter(next(iter(u.values())).values())); print(première)" | xargs -I{} curl -s -o /dev/null -w "HTTP %{http_code}\n" "{}"
```

Expected: `HTTP 200`

- [ ] **Step 5: Commit**

```bash
git add "Niches/arbre-a-chat/build-theme/avis_televerser.py" "Niches/arbre-a-chat/build-theme/avis/photos/urls.json"
git commit -m "feat(arbre-a-chat): photos d'avis televersees chez Shopify, prefixe ch-avis"
```

---

### Task 5 : écrire les métachamps

**Files:**
- Create: `Niches/arbre-a-chat/build-theme/avis_metachamps.py`

**Interfaces:**
- Consumes: le dernier relevé, `avis/photos/retenues.json`, `avis/photos/urls.json`.
- Produces: sur chaque produit noté, `fiche.note` (number_decimal), `fiche.avis_n` (number_integer), `fiche.avis` (json) de forme `{"releve_le": "...", "ventilation": {...}, "avis": [{"texte", "pays", "date", "etoiles", "traduit", "photo"}]}`.

- [ ] **Step 1: Écrire le script**

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Pose la note, le nombre de notes et les avis retenus sur les fiches.

Le theme ne calcule rien : il rend ce que ces trois metachamps portent. Un
produit sans note n'a AUCUN des trois, et le theme n'affiche alors ni etoile ni
section. C'est le comportement voulu, pas un cas d'erreur, et c'est ce qui evite
une ligne d'etoiles vide sur les six produits que nous composons nous memes.

Trois avis au maximum par fiche, les mieux notes d'abord, et seulement ceux dont
la photo a passe la revue a l'oeil ou qui n'en portent pas.

Usage : python3 avis_metachamps.py            essai a blanc
        python3 avis_metachamps.py --ecrire   ecrit
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402

RACINE = Path(__file__).parent
AVIS = RACINE / "avis"
MAX_AVIS = 3

M_SET = """mutation($m:[MetafieldsSetInput!]!){ metafieldsSet(metafields:$m){
  metafields{ key } userErrors{ field message } } }"""
LIRE = "{ products(first:250){nodes{ id handle status }} }"


def dernier_releve():
    fichiers = sorted(AVIS.glob("releve-*.json"))
    if not fichiers:
        raise SystemExit("ARRET : aucun releve. Lancer avis_collecte.py.")
    return json.loads(fichiers[-1].read_text())


def main():
    ecrire = "--ecrire" in sys.argv
    releve = dernier_releve()
    urls = json.loads((AVIS / "photos" / "urls.json").read_text())
    produits = {n["handle"]: n for n in gql(LIRE)["data"]["products"]["nodes"]}

    lot = []
    for handle, p in releve["produits"].items():
        n = produits.get(handle)
        if not n:
            print(f"  {handle} : absent du catalogue, ignore")
            continue
        photos = list(urls.get(handle, {}).values())
        choisis = []
        for a in sorted(p["avis"], key=lambda x: -x["etoiles"]):
            if len(choisis) >= MAX_AVIS:
                break
            choisis.append({
                "texte": a["texte"],
                "pays": a["pays"],
                "date": a["date"],
                "etoiles": a["etoiles"],
                "traduit": a["traduit"],
                # Une photo retenue est associee dans l'ordre ; un avis sans
                # photo disponible s'affiche sans image, ce qui est prevu.
                "photo": photos[len(choisis)] if len(choisis) < len(photos) else "",
            })
        charge = {"releve_le": releve["releve_le"],
                  "ventilation": p["ventilation"], "avis": choisis}
        print(f"  {handle} : note {p['note']}, {p['notes']} notes, "
              f"{len(choisis)} avis, {sum(1 for c in choisis if c['photo'])} photo(s)")
        lot += [
            {"ownerId": n["id"], "namespace": "fiche", "key": "note",
             "type": "number_decimal", "value": str(p["note"])},
            {"ownerId": n["id"], "namespace": "fiche", "key": "avis_n",
             "type": "number_integer", "value": str(p["notes"])},
            {"ownerId": n["id"], "namespace": "fiche", "key": "avis",
             "type": "json", "value": json.dumps(charge, ensure_ascii=False)},
        ]

    print(f"\n{len(lot)} metachamp(s) a ecrire sur {len(lot)//3} fiche(s)")
    if not ecrire:
        print("Essai a blanc. Relancer avec --ecrire.")
        return 0
    for i in range(0, len(lot), 25):
        r = gql(M_SET, {"m": lot[i:i + 25]})
        err = r["data"]["metafieldsSet"]["userErrors"]
        if err:
            raise SystemExit(f"ARRET : {err}")
    print("Ecrit.")

    relu = gql("""{ products(first:250){nodes{ handle status
        note: metafield(namespace:"fiche", key:"note"){ value }
        avis_n: metafield(namespace:"fiche", key:"avis_n"){ value } }}}""")
    manques = []
    for n in relu["data"]["products"]["nodes"]:
        attendu = n["handle"] in releve["produits"]
        porte = bool(n["note"] and n["avis_n"])
        if attendu != porte and n["status"] == "ACTIVE":
            manques.append(f"{n['handle']} attendu={attendu} porte={porte}")
    print("Relecture :", "conforme" if not manques else f"ECHEC {manques}")
    return 1 if manques else 0


sys.exit(main())
```

- [ ] **Step 2: Essai à blanc**

Run: `cd "Niches/arbre-a-chat/build-theme" && set -a && source ~/.shopify-ecombrain.env && set +a && python3 avis_metachamps.py`
Expected: neuf lignes de produit, `27 metachamp(s) a ecrire sur 9 fiche(s)`.

- [ ] **Step 3: Écrire**

Run: même commande avec `--ecrire`
Expected: `Ecrit.` puis `Relecture : conforme`

- [ ] **Step 4: Commit**

```bash
git add "Niches/arbre-a-chat/build-theme/avis_metachamps.py"
git commit -m "feat(arbre-a-chat): note, nombre de notes et avis poses en metachamps"
```

---

### Task 6 : le snippet d'étoiles, et la carte produit

**Files:**
- Create: `snippets/ch-etoiles.liquid` (dans le thème, poussé par `pousser_sections.py`)
- Modify: `Niches/arbre-a-chat/build-theme/snippets/ch-carte-produit.liquid`

**Interfaces:**
- Consumes: `product.metafields.fiche.note`, `product.metafields.fiche.avis_n`.
- Produces: un snippet appelé `{%- render 'ch-etoiles', product: product, variante: 'carte' -%}`, variantes `'carte'`, `'fiche'`, `'hero'`.

- [ ] **Step 1: Créer le snippet**

```liquid
{%- comment -%}
  CHATELIERS - ligne d'etoiles.

  Source unique : product.metafields.fiche.note et .avis_n, ecrits par
  build-theme/avis_metachamps.py depuis un releve date. Ce snippet ne calcule
  rien et n'arrondit rien.

  Un produit SANS note ne rend RIEN. Six produits du catalogue sont dans ce cas
  (les deux parcours muraux, les quatre griffoirs muraux) : une ligne d'etoiles
  vide vaudrait aveu, une absence ne dit rien de faux.

  Parametres :
    product  - obligatoire
    variante - 'fiche' (defaut), 'carte' ou 'hero'
    total    - facultatif, pour le hero : la note et le nombre agreges du
               catalogue, qui ne viennent d'aucun produit
{%- endcomment -%}
{%- liquid
  assign ch_v = variante | default: 'fiche'
  assign ch_note = product.metafields.fiche.note.value
  assign ch_n = product.metafields.fiche.avis_n.value
  if total
    assign ch_note = total.note
    assign ch_n = total.n
  endif
-%}
{%- if ch_note and ch_n and ch_n > 0 -%}
{%- liquid
  if ch_v == 'hero'
    assign ch_taille = 17
    assign ch_plein = '#F0B429'
    assign ch_vide = '#8A7860'
  else
    assign ch_taille = 15
    assign ch_plein = '#B4532A'
    assign ch_vide = '#C9A98F'
  endif
  assign ch_pleines = ch_note | round
  assign ch_txt = ch_note | replace: '.', ','
-%}
<div style="display: flex; align-items: center; gap: {% if ch_v == 'hero' %}10{% else %}9{% endif %}px; flex-wrap: wrap;{% if ch_v == 'fiche' %} padding-top: 2px;{% endif %}">
  <div style="display: flex; gap: 2px;">
    {%- for i in (1..5) -%}
      {%- if i <= ch_pleines -%}
    <svg width="{{ ch_taille }}" height="{{ ch_taille }}" viewBox="0 0 24 24" fill="{{ ch_plein }}" aria-hidden="true"><path d="M12 2l3 6.5 7 .8-5.2 4.7 1.4 6.9L12 17.5 5.8 20.9l1.4-6.9L2 9.3l7-.8z"></path></svg>
      {%- else -%}
    <svg width="{{ ch_taille }}" height="{{ ch_taille }}" viewBox="0 0 24 24" fill="none" stroke="{{ ch_vide }}" stroke-width="1.6" aria-hidden="true"><path d="M12 2l3 6.5 7 .8-5.2 4.7 1.4 6.9L12 17.5 5.8 20.9l1.4-6.9L2 9.3l7-.8z"></path></svg>
      {%- endif -%}
    {%- endfor -%}
  </div>
  {%- if ch_v == 'hero' -%}
  <span style="font-size: 14px; color: #F5EFE6; font-weight: 600;">{{ ch_txt }}/5 &middot; {{ ch_n }} avis</span>
  <span style="font-size: 12.5px; color: #C9B99F;">sur nos produits, chez notre fournisseur</span>
  {%- elsif ch_v == 'carte' -%}
  <span style="font-size: 13.5px; font-weight: 700;">{{ ch_txt }}/5</span><span style="font-size: 12.5px; color: #8A7860;">{{ ch_n }} avis</span>
  {%- else -%}
  <span style="font-size: 14px; font-weight: 700;">{{ ch_txt }}/5</span>
  <a href="#avis" style="font-size: 13.5px; font-weight: 600; text-decoration: underline;">{{ ch_n }} avis</a>
  {%- endif -%}
</div>
{%- endif -%}
```

- [ ] **Step 2: Créer la copie de thème sur laquelle tout ce plan écrit**

Run: `cd "Niches/arbre-a-chat/build-theme" && set -a && source ~/.shopify-ecombrain.env && set +a && python3 apercu_theme.py "Avis 2026-09-17"`
Expected: un id numérique en dernière ligne. Le noter, toutes les tâches suivantes le passent en `--theme`.

- [ ] **Step 3: Poser la ligne d'étoiles sur la carte produit**

Insérer l'appel dans `snippets/ch-carte-produit.liquid`, entre le titre et le prix, en repérant d'abord l'ancre réelle :

```bash
cd "Niches/arbre-a-chat/build-theme" && grep -n "price\|titre\|title" snippets/ch-carte-produit.liquid | head -12
```

Puis insérer, à l'endroit repéré :

```liquid
    {%- render 'ch-etoiles', product: product, variante: 'carte' -%}
```

- [ ] **Step 4: Pousser sur la copie et regarder une collection**

```bash
cd "Niches/arbre-a-chat/build-theme" && set -a && source ~/.shopify-ecombrain.env && set +a
python3 pousser_sections.py --theme <ID_COPIE> snippets/ch-etoiles.liquid snippets/ch-carte-produit.liquid
curl -s "https://chateliers.com/collections/arbres-a-chat?preview_theme_id=<ID_COPIE>" | grep -c "avis"
```

Expected: un compte non nul, et aucune étoile sur les cartes des parcours et griffoirs muraux.

- [ ] **Step 5: Commit**

```bash
git add "Niches/arbre-a-chat/build-theme/snippets/ch-etoiles.liquid" "Niches/arbre-a-chat/build-theme/snippets/ch-carte-produit.liquid"
git commit -m "feat(arbre-a-chat): ligne d'etoiles sur les cartes produit, muette sans note"
```

---

### Task 7 : la ligne d'étoiles sur les deux fiches

**Files:**
- Modify: `Niches/arbre-a-chat/build-theme/sections/ch-fiche-produit.liquid` (branches desktop et mobile)
- Modify: `Niches/arbre-a-chat/build-theme/sections/ch-fiche.liquid` (Massif, desktop et mobile)

**Interfaces:**
- Consumes: `snippets/ch-etoiles.liquid` de la tâche 6.
- Produces: rien de nouveau.

- [ ] **Step 1: Repérer les quatre ancres de titre**

```bash
cd "Niches/arbre-a-chat/build-theme" && grep -n 'data-ch-bloc="titre"' sections/ch-fiche-produit.liquid
grep -n "Le Massif</div>\|aria-level=\"1\"" sections/ch-fiche.liquid
```

Les deux fichiers portent chacun une branche desktop et une branche mobile. La ligne d'étoiles se pose **au dessus** du titre, séparée de 10 px.

- [ ] **Step 2: Écrire le script d'insertion**

Écrire `build-theme/avis_ligne_fiche.py` sur le modèle exact de `formules_retour.py` : lecture du fichier **sur le thème visé**, insertion par ancre unique, refus si l'ancre n'apparaît pas exactement une fois, sauvegarde avant écriture, relecture après. L'ancre de chaque insertion est la ligne du titre, précédée d'un retour à la ligne pour distinguer les indentations desktop et mobile, comme l'a exigé le report du bloc formules.

Le fragment inséré, à l'identique aux quatre emplacements :

```liquid
      {%- render 'ch-etoiles', product: product, variante: 'fiche' -%}
```

- [ ] **Step 3: Essai à blanc puis écriture sur la copie**

```bash
cd "Niches/arbre-a-chat/build-theme" && set -a && source ~/.shopify-ecombrain.env && set +a
python3 avis_ligne_fiche.py --theme <ID_COPIE>
python3 avis_ligne_fiche.py --theme <ID_COPIE> --ecrire
```

Expected: `4 emplacement(s)`, puis relecture conforme.

- [ ] **Step 4: Contrôler sur deux fiches, dont une sans note**

```bash
curl -s "https://chateliers.com/products/arbre-a-chat-170-cm-multi-niveaux?preview_theme_id=<ID_COPIE>" | grep -c "361 avis"
curl -s "https://chateliers.com/products/parcours-mural-5-elements?preview_theme_id=<ID_COPIE>" | grep -c "avis</a>"
```

Expected: `1` ou plus sur la première, `0` sur la seconde.

- [ ] **Step 5: Commit**

```bash
git add "Niches/arbre-a-chat/build-theme/avis_ligne_fiche.py"
git commit -m "feat(arbre-a-chat): ligne d'etoiles au dessus du titre sur les deux fiches"
```

---

### Task 8 : la section avis

**Files:**
- Create: `snippets/ch-avis.liquid`
- Modify: les deux sections de fiche, pour la monter

**Interfaces:**
- Consumes: `product.metafields.fiche.avis`, `.note`, `.avis_n`.
- Produces: une ancre `id="avis"`, cible du lien de la ligne d'étoiles.

- [ ] **Step 1: Créer le snippet**

```liquid
{%- comment -%}
  CHATELIERS - section avis, bas de fiche.

  Rend product.metafields.fiche.avis, ecrit par avis_metachamps.py. Rien n'est
  reformule ici : le texte d'un avis est celui du releve, mot pour mot.

  La phrase d'introduction porte l'attribution UNE fois, en tete de section
  (decision de Raji du 17/09) plutot que sur chaque carte. Elle est la condition
  qui rend l'etoile honnete : sans elle, la note se lirait comme la notre.

  Le reglage de section `avis_dates` rallume la date par avis. Coupe par defaut,
  decision de Raji ; la date reste dans le metachamp dans tous les cas.
{%- endcomment -%}
{%- liquid
  assign ch_a = product.metafields.fiche.avis.value
  assign ch_note = product.metafields.fiche.note.value
  assign ch_n = product.metafields.fiche.avis_n.value
-%}
{%- if ch_a and ch_a.avis.size > 0 -%}
<div id="avis" style="background: #EDE4D3; padding: 56px 32px;">
  <div style="max-width: 1232px; margin: 0 auto; display: grid; grid-template-columns: 1fr 1.3fr; gap: 56px; align-items: start;">

    <div style="display: flex; flex-direction: column; gap: 20px;">
      <div style="font-size: 12px; font-weight: 700; letter-spacing: 0.14em; color: #B4532A;">ILS L'ONT INSTALLÉ CHEZ EUX</div>
      <div style="display: flex; align-items: center; gap: 16px;">
        <span style="font-family: 'Young Serif', Georgia, serif; font-size: 54px; line-height: 1; color: #2B1F14;">{{ ch_note | replace: '.', ',' }}</span>
        <div style="display: flex; flex-direction: column; gap: 5px;">
          {%- render 'ch-etoiles', product: product, variante: 'carte' -%}
          <span style="font-size: 14px; color: #5C4B3A;">{{ ch_n }} avis chez notre fournisseur</span>
        </div>
      </div>

      <div style="display: flex; flex-direction: column; gap: 7px; background: #FDFBF7; border: 1px solid #E2D7C3; border-radius: 14px; padding: 18px 20px;">
        {%- for ligne in ch_a.ventilation -%}
        {%- liquid
          assign ch_part = ligne[1] | times: 100.0 | divided_by: ch_n
          case ligne[0]
            when '12'
              assign ch_lib = '1 et 2'
            else
              assign ch_lib = ligne[0] | append: ' étoiles'
          endcase
        -%}
        <div style="display: flex; align-items: center; gap: 10px; font-size: 13px;">
          <span style="width: 56px; color: #5C4B3A;">{{ ch_lib }}</span>
          <span style="flex-grow: 1; height: 8px; border-radius: 99px; background: #EDE4D3; overflow: hidden;"><span style="display: block; width: {{ ch_part }}%; height: 100%; background: #B4532A;"></span></span>
          <span style="width: 34px; text-align: right; font-weight: 700;">{{ ligne[1] }}</span>
        </div>
        {%- endfor -%}
        <div style="font-size: 11.5px; color: #8A7860; padding-top: 3px;">Le fournisseur ne publie pas le partage entre une et deux étoiles. On ne l'invente pas.</div>
      </div>

      <div style="font-size: 15px; line-height: 1.7; color: #5C4B3A;">Chateliers vient d'ouvrir et n'a donc pas encore d'avis clients. Ceux que vous lisez sont ceux des acheteurs du même produit chez notre fournisseur, repris mot pour mot, non modifiés, avec leurs photos. Dès que nos premiers clients écriront, ce bloc leur reviendra.</div>
    </div>

    <div style="display: flex; flex-direction: column; gap: 16px;">
      {%- for a in ch_a.avis -%}
      <div style="background: #FDFBF7; border: 1px solid #E2D7C3; border-radius: 16px; padding: 24px 28px; display: flex; flex-direction: column; gap: 12px;">
        <div style="display: flex; gap: 3px;">
          {%- for i in (1..5) -%}
            {%- if i <= a.etoiles -%}
          <svg width="15" height="15" viewBox="0 0 24 24" fill="#B4532A" aria-hidden="true"><path d="M12 2l3 6.5 7 .8-5.2 4.7 1.4 6.9L12 17.5 5.8 20.9l1.4-6.9L2 9.3l7-.8z"></path></svg>
            {%- else -%}
          <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="#C9A98F" stroke-width="1.6" aria-hidden="true"><path d="M12 2l3 6.5 7 .8-5.2 4.7 1.4 6.9L12 17.5 5.8 20.9l1.4-6.9L2 9.3l7-.8z"></path></svg>
            {%- endif -%}
          {%- endfor -%}
        </div>
        <div style="font-size: 15px; line-height: 1.65; color: #3F3123;">« {{ a.texte }} »</div>
        {%- if a.photo != blank -%}
        <img src="{{ a.photo }}" alt="Photo d'un acheteur du même produit chez notre fournisseur" width="280" height="210" loading="lazy" decoding="async" style="width: 100%; max-width: 280px; aspect-ratio: 4 / 3; object-fit: cover; border-radius: 10px; display: block;">
        {%- endif -%}
        {%- if section.settings.avis_dates and a.date != blank -%}
        <div style="font-size: 12.5px; color: #A89678;">Avis fournisseur &middot; {{ a.date }}</div>
        {%- endif -%}
        {%- if a.traduit -%}
        <div style="font-size: 12.5px; color: #A89678;">Traduit par le fournisseur</div>
        {%- endif -%}
      </div>
      {%- endfor -%}
    </div>

  </div>
</div>
{%- endif -%}
```

- [ ] **Step 2: Ajouter le réglage de section, coupé par défaut**

Dans le bloc `{% schema %}` de `sections/ch-fiche-produit.liquid` et de `sections/ch-fiche.liquid`, ajouter :

```json
{ "type": "checkbox", "id": "avis_dates", "label": "Afficher la date de chaque avis", "default": false }
```

- [ ] **Step 3: Monter la section en bas des deux fiches**

Insérer, juste avant la fermeture de chaque section de fiche :

```liquid
{%- render 'ch-avis', product: product, section: section -%}
```

- [ ] **Step 4: Pousser et contrôler le rendu**

```bash
cd "Niches/arbre-a-chat/build-theme" && set -a && source ~/.shopify-ecombrain.env && set +a
python3 pousser_sections.py --theme <ID_COPIE> snippets/ch-avis.liquid sections/ch-fiche-produit.liquid sections/ch-fiche.liquid
curl -s "https://chateliers.com/products/arbre-a-chat-170-cm-multi-niveaux?preview_theme_id=<ID_COPIE>" | grep -c 'id="avis"'
```

Expected: `1`. Vérifier aussi qu'aucune date ne s'affiche, le réglage étant coupé.

- [ ] **Step 5: Commit**

```bash
git add "Niches/arbre-a-chat/build-theme/snippets/ch-avis.liquid" "Niches/arbre-a-chat/build-theme/sections/ch-fiche-produit.liquid" "Niches/arbre-a-chat/build-theme/sections/ch-fiche.liquid"
git commit -m "feat(arbre-a-chat): section avis en bas de fiche, dates derriere un reglage coupe"
```

---

### Task 9 : le héros de l'accueil et la bande de confiance

**Files:**
- Modify: `Niches/arbre-a-chat/build-theme/sections/ch-accueil.liquid` (desktop et mobile)

**Interfaces:**
- Consumes: `snippets/ch-etoiles.liquid`, appelé avec `total`.
- Produces: rien de nouveau.

- [ ] **Step 1: Poser l'agrégat en métachamp de boutique**

Le héros ne parle d'aucun produit : sa note est celle du catalogue. Elle ne peut donc pas venir d'un métachamp produit. Écrire `build-theme/avis_agregat.py`, qui lit le dernier relevé et pose `shop.metafields.fiche.avis_agregat` (json, `{"note": 4.9, "n": 2895, "releve_le": "..."}`) par `metafieldsSet` sur l'`ownerId` de la boutique.

- [ ] **Step 2: Appeler le snippet dans les deux branches du héros**

Au dessus du kicker `DU BOIS, PAS DU CARTON`, dans chaque branche :

```liquid
{%- assign ch_tot = shop.metafields.fiche.avis_agregat.value -%}
{%- render 'ch-etoiles', total: ch_tot, variante: 'hero' -%}
```

- [ ] **Step 3: Poser la bande de confiance**

Quatre promesses, chacune vérifiable sur une page du site, et aucun logo de moyen de paiement tant que Shopify Payments n'est pas actif :

```liquid
<div style="display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 16px; background: #EDE4D3; border-radius: 14px; padding: 22px 24px;">
  <div style="display: flex; flex-direction: column; gap: 8px;">
    <div style="font-size: 14.5px; font-weight: 700; line-height: 1.3;">Trente jours pour changer d'avis</div>
    <div style="font-size: 12.5px; line-height: 1.5; color: #5C4B3A;">Quatorze jours de rétractation légale, étendus à trente par nous.</div>
  </div>
  <div style="display: flex; flex-direction: column; gap: 8px;">
    <div style="font-size: 14.5px; font-weight: 700; line-height: 1.3;">Retour à notre charge</div>
    <div style="font-size: 12.5px; line-height: 1.5; color: #5C4B3A;">On organise le retour et on rembourse. Le transport est pour nous.</div>
  </div>
  <div style="display: flex; flex-direction: column; gap: 8px;">
    <div style="font-size: 14.5px; font-weight: 700; line-height: 1.3;">Livraison offerte en France</div>
    <div style="font-size: 12.5px; line-height: 1.5; color: #5C4B3A;">Métropole, sans montant minimum, suivi envoyé par e-mail.</div>
  </div>
  <div style="display: flex; flex-direction: column; gap: 8px;">
    <div style="font-size: 14.5px; font-weight: 700; line-height: 1.3;">Paiement en une fois</div>
    <div style="font-size: 12.5px; line-height: 1.5; color: #5C4B3A;">Le montant total à la commande. Aucun paiement fractionné.</div>
  </div>
</div>
```

- [ ] **Step 4: Pousser et contrôler**

```bash
cd "Niches/arbre-a-chat/build-theme" && set -a && source ~/.shopify-ecombrain.env && set +a
python3 avis_agregat.py --ecrire
python3 pousser_sections.py --theme <ID_COPIE> sections/ch-accueil.liquid
curl -s "https://chateliers.com/?preview_theme_id=<ID_COPIE>" | grep -o "2 895 avis" | head -2
```

Expected: deux occurrences, une par branche.

- [ ] **Step 5: Commit**

```bash
git add "Niches/arbre-a-chat/build-theme/avis_agregat.py" "Niches/arbre-a-chat/build-theme/sections/ch-accueil.liquid"
git commit -m "feat(arbre-a-chat): etoiles agregees au heros et bande de confiance sur l'accueil"
```

---

### Task 10 : le harnais

**Files:**
- Create: `Niches/arbre-a-chat/build-theme/verif_avis.py`
- Modify: `Niches/arbre-a-chat/build-theme/interdits.py`

**Interfaces:**
- Consumes: le dernier relevé, les métachamps, les pages servies.
- Produces: un code de sortie, 0 si tout est conforme.

- [ ] **Step 1: Étendre la liste des interdits**

```python
    # couche avis du 17/09 : ce que le site ne doit jamais servir tant qu'aucun
    # client n'a ecrit.
    "avis clients", "avis vérifiés", "note moyenne de nos clients",
    "clients satisfaits", "aggregateRating", "ratingValue",
```

- [ ] **Step 2: Écrire le contrôle**

`verif_avis.py` vérifie, sur un thème passé en `--theme` ou sur le live en `--live` :

1. chaque fiche portant `fiche.note` affiche une ligne d'étoiles, et la note servie égale le métachamp ;
2. chaque fiche sans `fiche.note` n'affiche **aucune** étoile ni section avis ;
3. le métachamp égale ce que rend l'API du fournisseur au moment du contrôle, à `note` et `notes` près, et signale l'écart sans échouer si le relevé a plus de trente jours ;
4. aucune page ne sert `aggregateRating`, `ratingValue` ni `reviewCount` ;
5. chaque texte d'avis servi se retrouve mot pour mot dans le relevé, ce qui interdit toute réécriture en cours de route ;
6. le nombre affiché au héros égale `shop.metafields.fiche.avis_agregat`.

- [ ] **Step 3: Lancer sur la copie**

Run: `cd "Niches/arbre-a-chat/build-theme" && set -a && source ~/.shopify-ecombrain.env && set +a && python3 verif_avis.py --theme <ID_COPIE>`
Expected: `0 echec(s)`

- [ ] **Step 4: Relancer le harnais existant**

Run: `python3 verif_gmc_theme.py --theme <ID_COPIE> --formules`
Expected: `0 echec(s)`. Tout échec sur une chaîne de la couche avis se corrige dans le thème, jamais en retirant la chaîne de `interdits.py`.

- [ ] **Step 5: Commit**

```bash
git add "Niches/arbre-a-chat/build-theme/verif_avis.py" "Niches/arbre-a-chat/build-theme/interdits.py"
git commit -m "test(arbre-a-chat): harnais de la couche avis, et chaines interdites etendues"
```

---

### Task 11 : la remise à Raji

**Files:**
- Modify: `Niches/arbre-a-chat/Registre des retraits GMC (2026-09-14).md`, `🗂️ DASHBOARD.md`, `Niches/arbre-a-chat/_index.md`

- [ ] **Step 1: Contrôler le rendu à deux largeurs**

Charger l'accueil, une fiche notée, une fiche sans note et une collection sur la copie, à 1440 et à 390 px. Vérifier qu'aucune ligne d'étoiles ne casse un titre et qu'aucune carte d'avis ne déborde.

- [ ] **Step 2: Écrire la trace**

Registre : une section datée, qui dit ce qui s'affiche, d'où viennent les chiffres, ce qui a été écarté et pourquoi. DASHBOARD et record card : la prochaine action devient « Raji previews et publie la copie avis ».

- [ ] **Step 3: Remettre le lien d'aperçu**

Donner à Raji `https://chateliers.com/?preview_theme_id=<ID_COPIE>` et la liste de ce qu'il doit regarder, dont les deux points restés ouverts : le cas du Massif et l'affichage des dates.

- [ ] **Step 4: Commit**

```bash
git add "Niches/arbre-a-chat/Registre des retraits GMC (2026-09-14).md" "🗂️ DASHBOARD.md" "Niches/arbre-a-chat/_index.md"
git commit -m "docs(arbre-a-chat): couche avis prete a publier, trace au registre"
```

---

## Ce que ce plan ne fait pas

- **Le Massif reste hors de la couche avis** tant que la contradiction entre ses avis fournisseur et son « DU BOIS, PAS DU CARTON » n'est pas tranchée. Concrètement : `avis_metachamps.py` l'écrit comme les autres, et la tâche 11 le signale à Raji ; s'il choisit de l'exclure, retirer son entrée du relevé avant d'écrire les métachamps.
- **La page « Comment nous collectons les avis »** n'est pas écrite ici. Le lien de la maquette y renvoie ; tant qu'elle n'existe pas, le lien ne se pose pas.
- **La bascule vers les avis clients** à la première commande livrée est hors périmètre. Elle change la source et la phrase d'introduction, et se décidera quand elle se posera.
