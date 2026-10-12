---
type: plan
title: Plan, vidéo Blender « Votre canapé ne mérite pas ça »
niche: arbre-a-chat
etape: 9 (lancement, créa TikTok et Meta)
created: 2026-10-12
tags: [ecom, video, 3d, blender, plan, arbre-a-chat]
---

# Plan : vidéo Blender « Votre canapé ne mérite pas ça »

> **Pour l'agent qui exécute :** superpowers:executing-plans, cases à cocher. Chaque tâche finit sur un test vert et un commit.

**But :** un film de 15 s en 9:16, en trois variantes d'accroche, avec un chaton animé dans Blender, sans aucune dépense.

**Architecture :**
- Une table des plans en Python pur (`plans_table.py`) fixe une seule fois les temps, les textes et la voix.
- Blender lit cette table pour poser la caméra et animer le chat. Le décor et le chat sont deux modules séparés.
- Les séquences rendues deviennent des MP4 par plan, montés dans HyperFrames avec les textes, les sons et la voix.

**Outils :**
- Blender 5.2.2 (`~/Applications/Blender.app/Contents/MacOS/Blender`), Cycles GPU Metal.
- Python 3 et numpy (venv du scratchpad), pytest.
- Piper TTS (`pip install piper-tts`, voix `fr_FR-tom-medium`).
- ffmpeg.
- HyperFrames 0.8.145 via `plugin-cli.mjs`, Node 22.

**Spec :** `Niches/arbre-a-chat/Spec — vidéo Blender « Votre canapé » (2026-10-12).md`

Projet : `Niches/arbre-a-chat/videos/a1-184-blender/` (abrégé `B/` ci-dessous).

## Contraintes globales

- 0 $ : aucun appel payant, Flora non utilisé.
- 9:16, 1080 × 1920, 15 s, 30 i/s, 450 images.
- Aucune personne à l'image.
- Chiffres autorisés : 184 cm, 8 niveaux, 7 poteaux sisal, retour 14 jours. Rien d'autre.
- Aucune promesse que le chat épargnera le canapé.
- Pas d'urgence, pas de lien.
- Zéro tiret cadratin dans les textes à l'écran et dans la voix.
- Zone sûre TikTok : textes entre y = 250 et y = 1450, et x ≤ 900.
- Aucune animation sans GO de Raji sur les images fixes.
- Aucun rendu final sans GO de Raji. Aucune diffusion.

## Points de vigilance

1. **Plan rendu plus court ou plus long que le montage** : on aurait une image noire ou un saut à la coupe. Le nombre de PNG par plan est comparé à la table (test de la tâche 5).
2. **Voix plus longue que sa fenêtre** : elle déborderait sur le plan suivant. Chaque segment est mesuré contre la fenêtre de la table (test de la tâche 6).
3. **Accroche B ou C qui passe sur 3 lignes** : au plus 34 caractères par accroche (test de la tâche 1).
4. **Apostrophe qui casse le JSON des variables** (« Il n'y monte pas ? ») : `html.escape` dans le générateur du montage (test de la tâche 8).
5. **Fourrure qui traverse un œil, le canapé ou un plateau** : contrôle à l'œil sur chaque image fixe, et contrôle de garde au sol dans Blender (tâche 2).

---

### Tâche 1 : table des plans

**Fichiers :** créer `B/outils/plans_table.py` et `B/outils/test_plans_table.py`.

**Produit :**
- `PLANS` : liste de dict `{id, debut, fin, texte, son}`.
- `ACCROCHES` : dict `{"A", "B", "C"}` vers une chaîne.
- `VOIX` : liste de `{id, debut, fin, texte}`.
- `images(plan) -> (premiere, derniere)`, avec la première image en 1.

- [ ] Écrire le test :

```python
from plans_table import PLANS, ACCROCHES, VOIX, FPS, images

def test_plans_contigus_15s():
    assert PLANS[0]["debut"] == 0 and PLANS[-1]["fin"] == 15
    for a, b in zip(PLANS, PLANS[1:]):
        assert a["fin"] == b["debut"]
    assert [p["id"] for p in PLANS] == [f"s{i}" for i in range(1, 9)]

def test_trois_plans_en_trois_secondes():
    assert [p["fin"] for p in PLANS[:3]] == [1, 2, 3]

def test_images_couvrent_450():
    total = sum(images(p)[1] - images(p)[0] + 1 for p in PLANS)
    assert total == 15 * FPS == 450
    assert images(PLANS[0]) == (1, 30)

def test_accroches_courtes_sans_cadratin():
    for t in ACCROCHES.values():
        assert len(t) <= 34 and "—" not in t
    textes = [p["texte"] for p in PLANS if p["texte"]] + [v["texte"] for v in VOIX]
    assert all("—" not in t for t in textes)

def test_chiffres_autorises_seulement():
    import re
    tout = " ".join([p["texte"] or "" for p in PLANS] + [v["texte"] for v in VOIX])
    assert set(re.findall(r"(?<![A-Za-z])\d+", tout)) <= {"184", "8", "7", "14"}

def test_voix_dans_les_temps():
    for v in VOIX:
        assert 0 <= v["debut"] < v["fin"] <= 15
```

- [ ] Lancer `python -m pytest B/outils/test_plans_table.py -q`. Attendu : échec, `ModuleNotFoundError: plans_table`.
- [ ] Écrire `plans_table.py` :

```python
"""Table unique du film : temps, textes, voix. Lue par Blender et par le montage."""
FPS = 30
ACCROCHES = {"A": "Votre canapé ne mérite pas ça.",
             "B": "Il a encore choisi le canapé ?",
             "C": "Le canapé ou le sisal ?"}
PLANS = [
    {"id": "s1", "debut": 0, "fin": 1, "texte": None, "son": "gratte_tissu"},
    {"id": "s2", "debut": 1, "fin": 2, "texte": None, "son": None},
    {"id": "s3", "debut": 2, "fin": 3, "texte": None, "son": "souffle"},
    {"id": "s4", "debut": 3, "fin": 6, "texte": "184 cm · 8 niveaux", "son": "pop"},
    {"id": "s5", "debut": 6, "fin": 8.5, "texte": "7 poteaux sisal. Ses griffes ont leur place.", "son": "gratte_sisal"},
    {"id": "s6", "debut": 8.5, "fin": 11, "texte": "Il choisit son étage.", "son": "ronron"},
    {"id": "s7", "debut": 11, "fin": 13, "texte": "Il n'y monte pas ? Retour sous 14 jours.", "son": "pop"},
    {"id": "s8", "debut": 13, "fin": 15, "texte": "Chateliers · arbre à chat A1", "son": "plink"},
]
VOIX = [
    {"id": "v1", "debut": 3.1, "fin": 5.9, "texte": "Cent quatre-vingt-quatre centimètres, huit niveaux."},
    {"id": "v2", "debut": 6.1, "fin": 8.4, "texte": "Sept poteaux en sisal, pour ses griffes."},
    {"id": "v3", "debut": 10.6, "fin": 13.0, "texte": "Il n'y monte pas ? Retour sous quatorze jours."},
]
def images(plan):
    return round(plan["debut"] * FPS) + 1, round(plan["fin"] * FPS)
```

L'accroche est dite par la voix sur s1 à s3 : `VOIX` reçoit `v0` (de 0,1 à 2,9 s) au moment de générer chaque variante, à partir de `ACCROCHES[x]`.

- [ ] Relancer pytest. Attendu : 6 tests passent.
- [ ] Commit : `feat(chateliers): table des plans du film Blender`.

### Tâche 2 : chat riggé et poses

**Fichiers :**
- créer `B/outils/chat.py` (le contenu « chat » de `chat_skin.py` déplacé dans une fonction) ;
- modifier `B/outils/chat_skin.py` pour qu'il appelle `chat.construire_chat()` ;
- créer `B/outils/test_chat_blender.py`, lancé par Blender.

**Produit :**
- `construire_chat(sc, origine=Vector((0, 0, 0))) -> dict(racine, armature, corps, tete, yeux, paupieres)`.
- Poses `assis(ch, f)`, `tete_vers(ch, f, lacet_deg, tangage_deg)`, `oreilles(ch, f, basses: bool)`, `griffer(ch, f0, f1, cible: Vector)`, `saut(ch, f0, f1, depart: Vector, arrivee: Vector)`, `couche(ch, f)` et `cligner(ch, f)`. Chacune pose des clés sur l'image `f` (ou de `f0` à `f1`).

Comment :
- générer le squelette avec `bpy.ops.object.skin_armature_create(modifier="Skin")` sur le corps ;
- garder le Skin et le Subsurf au-dessus de l'Armature dans la pile, l'Armature déforme le maillage Skin ;
- parenter la tête, les yeux, les oreilles, le nez et les moustaches à l'os qui part du nœud `cou` (parent `BONE`) ;
- placer les paupières : deux demi-sphères couleur fourrure (`r = 0.0235`) autour de chaque œil, tournées sur l'axe X ; `cligner` les ferme sur 3 images puis les rouvre sur 3 ;
- mettre `use_modifier_stack = True` sur la fourrure, qui suit alors la déformation.

- [ ] Écrire le test Blender :

```python
import bpy, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from mathutils import Vector
import chat
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
ch = chat.construire_chat(sc)
assert ch["armature"].type == "ARMATURE" and len(ch["armature"].data.bones) >= 12
def z_min():
    dg = bpy.context.evaluated_depsgraph_get(); m = ch["corps"].evaluated_get(dg).to_mesh()
    z = min((ch["corps"].matrix_world @ v.co).z for v in m.vertices); ch["corps"].evaluated_get(dg).to_mesh_clear(); return z
for nom, f in [("assis", 1), ("couche", 10)]:
    getattr(chat, nom)(ch, f); sc.frame_set(f)
    assert z_min() > -0.006, f"{nom} traverse le sol"
chat.griffer(ch, 20, 40, Vector((0, 0.2, 0.3))); sc.frame_set(30)
assert z_min() > -0.006
chat.cligner(ch, 50); sc.frame_set(52)
print("TEST_CHAT_OK")
```

- [ ] Lancer `Blender -b -P B/outils/test_chat_blender.py`. Attendu : échec sur `ModuleNotFoundError: chat`.
- [ ] Écrire `chat.py` et faire pointer `chat_skin.py` dessus.
- [ ] Relancer. Attendu : `TEST_CHAT_OK`.
- [ ] Rendre `chat_skin.py`, puis comparer à l'œil `rendus/chat-skin-v6.png` et `chat-skin-v5.png` : même chat, rien de cassé.
- [ ] Commit : `feat(chateliers): chat Blender rigge et poses`.

### Tâche 3 : décor (salon, canapé griffé, A1)

**Fichiers :** créer `B/outils/decor.py` et `B/outils/test_decor_blender.py`.

**Produit :**
- `construire_salon(sc) -> dict(sol, mur, fenetre, soleil)`.
- `construire_canape(sc, origine) -> dict(objet, accoudoir_g: Vector)` : le point où le chat griffe.
- `construire_a1(sc, origine) -> dict(niveaux: list[float], poteaux: list[obj], pompons: list[obj], sommet: Vector, poteau_griffe: Vector)`.

Contenu, d'après les photos :

| Élément | Construction |
|---|---|
| Salon (`a1-salon.jpg`) | parquet en chevrons (lames biseautées, chêne `#c8a27a`), mur crème `#f3ece2` avec moulures en cadres, grande fenêtre à gauche avec soleil doré `#ffc98a` en volume léger, plinthe |
| Canapé | bouclé crème : formes arrondies, bevel, bump bruité. Sur l'accoudoir gauche, des accrocs (displace négatif local) et une centaine de fils (particules hair, courtes, couleur du tissu, `clump`) |
| A1 (`a1-packshot.jpg`), beige `#d9c6a5` en peluche courte (hair 0,004) | 8 niveaux à `[0.05, 0.30, 0.48, 0.62, 0.86, 1.12, 1.50, 1.84]` m (bas au sol, hamac, niche basse, marchepied, plateau, niche haute, perchoir bas, perchoir haut) ; 7 poteaux sisal (cylindres, texture de corde enroulée par onde) ; 2 niches à arches (booléen) ; 1 hamac (plan courbé, fourrure) ; 4 pompons sur ficelle |

- [ ] Écrire le test Blender :

```python
import bpy, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from mathutils import Vector
import decor
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
a1 = decor.construire_a1(sc, Vector((0, 0, 0)))
assert len(a1["niveaux"]) == 8 and len(a1["poteaux"]) == 7 and len(a1["pompons"]) == 4
assert abs(max(a1["niveaux"]) - 1.84) < 0.01
haut = max((o.matrix_world @ Vector(c)).z for o in sc.objects if o.type == "MESH" for c in o.bound_box)
assert abs(haut - 1.84) < 0.02, haut
ca = decor.construire_canape(sc, Vector((1.2, 0.4, 0)))
assert ca["accoudoir_g"].z > 0.4
print("TEST_DECOR_OK")
```

- [ ] Lancer. Attendu : échec `ModuleNotFoundError: decor`.
- [ ] Écrire `decor.py`.
- [ ] Relancer. Attendu : `TEST_DECOR_OK`.
- [ ] Commit : `feat(chateliers): decor Blender salon, canape griffe, A1`.

### Tâche 4 : les 7 images fixes

**Fichiers :** créer `B/outils/rendre.py`.

**Produit :** `Blender -b -P rendre.py -- <projet> <plan> fixe|seq [echantillons]`. En mode `fixe`, il écrit `B/rendus/fixes/<plan>.png` à l'image du milieu du plan. En mode `seq`, il écrit `B/rendus/seq/<plan>/####.png`.

Une fonction par plan dans `rendre.py` pose la caméra et les clés :

| Plan | Caméra | Chat |
|---|---|---|
| s1 | 85 mm, basse, à 0,35 m de l'accoudoir, f/2 | `griffer` vers `accoudoir_g` |
| s2 | 50 mm, plan moyen sur le canapé | `assis`, `tete_vers` caméra, `oreilles(basses=True)` |
| s3 | 35 mm, même axe que s2, flou de mouvement activé | `saut` de l'accoudoir vers hors champ |
| s4 | 35 mm, travelling vertical de 0,1 à 1,9 m | absent |
| s5 | 85 mm au pied du poteau, f/2,2 | `griffer` vers `poteau_griffe` |
| s6 | 60 mm, au niveau du perchoir haut | `couche` au `sommet`, `cligner`, pompon en pendule |
| s7 | 28 mm, plan large, canapé flou devant | `couche` au `sommet` |

- [ ] Rendre les 7 images fixes à 32 échantillons.
- [ ] Les inspecter à l'œil, point par point :
  - aucune personne ;
  - chat lisible et attachant ;
  - aucun membre ne traverse le décor ;
  - A1 reconnaissable ;
  - accrocs du canapé lisibles en moins d'une seconde.
- [ ] Commit : `feat(chateliers): images fixes des 7 plans Blender`.
- [ ] **ARRÊT : montrer les 7 images à Raji.** Corriger, et ne rien animer avant son GO.

### Tâche 5 : animation et rendu des séquences

**Fichiers :** modifier `B/outils/rendre.py` ; créer `B/outils/test_sequences.py`.

- [ ] Écrire le test :

```python
import pathlib
from plans_table import PLANS, images
B = pathlib.Path(__file__).resolve().parent.parent
def test_chaque_plan_a_le_bon_nombre_d_images():
    for p in PLANS[:7]:
        a, b = images(p)
        n = len(list((B / "rendus" / "seq" / p["id"]).glob("*.png")))
        assert n == b - a + 1, (p["id"], n, b - a + 1)
```

- [ ] Lancer pytest. Attendu : échec, 0 image pour s1.
- [ ] Rendre s1 à s7 en `seq` à 24 échantillons, en arrière-plan, un plan par commande.
- [ ] Relancer pytest. Attendu : vert.
- [ ] Passer chaque séquence en `B/renders/plans/<plan>.mp4` (`ffmpeg -framerate 30 -i %04d.png -c:v libx264 -crf 16 -pix_fmt yuv420p`).
- [ ] Contrôler à l'œil une image sur dix par plan.
- [ ] Commit (scripts et MP4 ; les PNG restent ignorés).

### Tâche 6 : voix Piper

**Fichiers :** créer `B/outils/voix.py` et `B/outils/test_voix.py`.

**Produit :** `python voix.py <variante A|B|C> <dossier>`. Il écrit `v0.wav` à `v3.wav` (48 kHz mono), sans les silences de début et de fin.

- [ ] Installer `piper-tts` dans le venv du scratchpad, puis télécharger `fr_FR-tom-medium.onnx` et son `.json` (HuggingFace `rhasspy/piper-voices`) dans `B/assets/voix/`, qui n'est pas versionné.
- [ ] Écrire le test :

```python
import subprocess, sys, wave, pathlib
from plans_table import VOIX
H = pathlib.Path(__file__).parent
def duree(p):
    with wave.open(str(p)) as w: return w.getnframes() / w.getframerate()
def test_voix_tient_dans_ses_fenetres(tmp_path):
    assert subprocess.run([sys.executable, str(H / "voix.py"), "A", str(tmp_path)]).returncode == 0
    fen = {"v0": (0.1, 2.9), **{v["id"]: (v["debut"], v["fin"]) for v in VOIX}}
    for k, (a, b) in fen.items():
        d = duree(tmp_path / f"{k}.wav")
        assert 0.5 < d <= b - a, (k, d, b - a)
```

- [ ] Lancer. Attendu : échec.
- [ ] Écrire `voix.py` :
  - Piper produit chaque phrase ;
  - ffmpeg retire les silences : `silenceremove=start_periods=1:start_threshold=-45dB:stop_periods=1:stop_threshold=-45dB` ;
  - si une phrase dépasse sa fenêtre, `atempo` accélère jusqu'à ×1,15 au maximum ;
  - au-delà, le script sort en erreur et nomme la phrase.
- [ ] Relancer. Attendu : vert.
- [ ] **Écoute** de `v0` et `v3`. Si la voix sonne faux, la noter dans `_index.md` et poursuivre sans voix, comme le prévoit la spec.
- [ ] Commit.

### Tâche 7 : sons

**Fichiers :** copier `videos/a1-184-3d/outils/sfx.py` et son test dans `B/outils/`, puis ajouter les sons `gratte_tissu` et `gratte_sisal`.

- [ ] Ajouter les tests :

```python
def test_gratte_sisal_rugueux_et_rythme(tmp_path):
    out = tmp_path / "g.wav"
    assert subprocess.run([sys.executable, str(H / "sfx.py"), "gratte_sisal", str(out), "1.5"]).returncode == 0
    x, sr = lire(out)
    assert abs(len(x) / sr - 1.5) < 0.01
    assert np.abs(x[:50]).max() < 0.05 and np.abs(x[-50:]).max() < 0.05
    env = np.abs(x).reshape(-1, sr // 100).mean(1)          # enveloppe à 100 Hz
    assert (env > env.mean() * 1.5).sum() >= 4                # au moins 4 coups de griffe
def test_gratte_tissu_plus_doux_que_sisal(tmp_path):
    a, b = tmp_path / "t.wav", tmp_path / "s.wav"
    for g, o in (("gratte_tissu", a), ("gratte_sisal", b)):
        assert subprocess.run([sys.executable, str(H / "sfx.py"), g, str(o), "1.0"]).returncode == 0
    xa, sr = lire(a); xb, _ = lire(b)
    f = np.fft.rfftfreq(len(xa), 1 / sr)
    haut = lambda x: (np.abs(np.fft.rfft(x))[f > 3000]).sum() / np.abs(np.fft.rfft(x)).sum()
    assert haut(xa) < haut(xb)
```

- [ ] Lancer. Attendu : échec, `KeyError: 'gratte_sisal'`.
- [ ] Implémenter, dans `sfx.py` :

```python
def griffe(d, coups, centre_hz, largeur_hz, graine):
    n = int(SR * d); t = np.arange(n) / SR
    bruit = np.random.default_rng(graine).standard_normal(n)
    spec = np.fft.rfft(bruit); f = np.fft.rfftfreq(n, 1 / SR)
    spec *= np.exp(-((f - centre_hz) / largeur_hz) ** 2)
    x = np.fft.irfft(spec, n)
    pas = d / coups; ph = (t % pas) / pas
    env = np.where(ph < 0.55, np.sin(np.pi * ph / 0.55) ** 1.5, 0)   # un aller de patte par coup
    fondu = np.clip(np.minimum(t / 0.02, (d - t) / 0.02), 0, 1)
    return x * env * fondu
def gratte_sisal(d): return griffe(d, max(4, round(d * 4)), 4200, 2200, 11)
def gratte_tissu(d): return griffe(d, max(3, round(d * 3)), 1400, 700, 12)
```

  Puis ajouter les deux sons au dictionnaire de `__main__`.
- [ ] Relancer. Attendu : tout vert.
- [ ] Générer les fichiers dans `B/audio/`.
- [ ] Commit.

### Tâche 8 : montage HyperFrames et variantes

**Fichiers :**
- `hf init` dans un dossier temporaire, puis copie dans `B/` (sans écraser `outils/`) ;
- créer `B/outils/generer_montage.py` et son test ;
- copier `build-theme/maquette-a1/a1-salon.jpg` dans `B/assets/`.

**Produit :** `python generer_montage.py <A|B|C> <dossier>` écrit `<dossier>/variables-<x>.json` à partir de `plans_table`, avec les textes passés par `html.escape`. `index.html` lit ces variables (`data-composition-variables`, rendu avec `--variables` et `--strict-variables`).

- [ ] Écrire le test :

```python
import json, subprocess, sys, pathlib, html
H = pathlib.Path(__file__).parent
def test_variables_echappees_et_completes(tmp_path):
    for x in "ABC":
        r = subprocess.run([sys.executable, str(H / "generer_montage.py"), x, str(tmp_path)])
        assert r.returncode == 0
        v = json.loads((tmp_path / f"variables-{x}.json").read_text())
        assert v["accroche"] and "'" not in v["s7"]           # apostrophe échappée
        assert html.unescape(v["s7"]) == "Il n'y monte pas ? Retour sous 14 jours."
```

- [ ] Lancer. Attendu : échec.
- [ ] Écrire le générateur. Relancer. Attendu : vert.
- [ ] Écrire `index.html` :
  - les 7 MP4 sur la piste vidéo, aux temps de la table ;
  - `a1-salon.jpg` sur s8, mention « En vrai » ;
  - accroche en haut (y ≈ 300) de 0 à 3 s, sous-titres de 3 mots maximum, textes des plans ;
  - pistes audio : sons, voix, ronron sur s6.
- [ ] Lancer `check`. Attendu : vert.
- [ ] Prendre une capture au milieu de chaque plan et l'inspecter :
  - textes dans la zone sûre ;
  - aucun texte sur le visage du chat ;
  - aucun cadratin.
- [ ] Commit.
- [ ] **ARRÊT : GO de Raji**, puis rendre les 3 variantes dans `B/renders/a1-184-canape-<x>.mp4`.
- [ ] Mettre à jour `Niches/arbre-a-chat/_index.md` (vidéos) et commiter.

## Critères de fin

Les critères de réussite de la spec (§ 5) sont tous cochés à l'œil sur les rendus finaux, et tous les tests passent :
- `pytest B/outils` ;
- les deux tests Blender.
