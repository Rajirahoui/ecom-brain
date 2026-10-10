---
type: plan
title: Plan, vidéo Reels « une journée en hauteur »
niche: arbre-a-chat
etape: 9 (lancement, créa Meta)
created: 2026-10-10
tags: [ecom, video, meta-ads, plan, arbre-a-chat]
---

# Plan : Reels « une journée en hauteur »

> **Pour l'agent qui exécute :** utiliser superpowers:executing-plans. Les étapes sont des cases à cocher.

**But :** une pub Reels 9:16 d'environ 22 s : un chat animé à partir de nos visuels, une voix off FR, des sous-titres mot à mot, une fin de marque.

**Architecture :** Flora génère les plans animés (photo vers vidéo) et la voix. Un contrôle de fidélité local compare chaque plan au visuel de départ. HyperFrames assemble une sous-composition par plan, plus les sous-titres et la musique.

**Outils :** plugin Flora MCP (Seedance ou Kling, voix Google), plugin HyperFrames 0.8.145 (via `plugin-cli.mjs`, Node 22), OpenCV dans le venv du scratchpad, ffmpeg.

**Spec :** `Niches/arbre-a-chat/Spec — vidéo Reels « une journée en hauteur » (2026-10-10).md`

## Contraintes globales

- Format 1080 × 1920, environ 22 s, 30 i/s.
- Chiffres autorisés : 184 cm, 8 niveaux, 7 poteaux sisal. Rien d'autre.
- Aucune personne générée. Aucune démonstration de solidité. Aucun prix, délai ni urgence.
- Polices Young Serif et Figtree, en woff2 locaux. Palette : `#f5efe6`, `#fdfbf7`, `#2b1f14`, `#b4532a`, `#e2d7c3`.
- Zéro tiret cadratin dans toute copy.
- Rendu final seulement sur le GO de Raji. Aucune diffusion.

## Points de vigilance

1. **L'arbre change de forme en cours de plan** (plateau en plus, poteau qui fond) : le contrôle de fidélité doit le rejeter, même quand la première image est bonne.
2. **Une personne ou une main apparaît** dans un plan généré : le plan est rejeté à l'œil, sur la planche de 6 images.
3. **La voix est plus longue que le plan** : la durée réelle de la voix pilote le découpage, jamais l'estimation du tableau.
4. **Les sous-titres se désynchronisent** : ils sont calés sur la transcription mot à mot, pas sur un minutage écrit à la main.
5. **Le recadrage 9:16 coupe le chat** : l'`object-position` se choisit par plan, en regardant la planche.

---

### Tâche 1 : contrôle de fidélité des plans

**Fichiers :**
- Créer : `videos/a1-184-journee/outils/fidelite.py`
- Test : `videos/a1-184-journee/outils/test_fidelite.py`

**Interface produite :** `python fidelite.py <visuel_source.png> <plan.mp4>` affiche le score de la première image, le score minimal, et `OK` ou `REJET`. Code de sortie 0 si OK, 1 si rejet. Le score est un SSIM en niveaux de gris sur l'image réduite à 256 px, et le chat est neutralisé par un flou fort (sinon chaque mouvement du chat ferait baisser le score). Seuil de rejet : score minimal inférieur à 0,55.

- [ ] **Étape 1 : écrire le test qui échoue**

```python
import subprocess, sys, pathlib, numpy as np, cv2
H = pathlib.Path(__file__).parent
def make_clip(path, frames):
    w = cv2.VideoWriter(str(path), cv2.VideoWriter_fourcc(*"mp4v"), 10, (256, 256))
    for f in frames: w.write(f)
    w.release()
def test_identique_ok(tmp_path):
    img = np.full((256, 256, 3), 200, np.uint8); cv2.rectangle(img, (100, 20), (150, 240), (60, 60, 60), -1)
    cv2.imwrite(str(tmp_path / "src.png"), img); make_clip(tmp_path / "c.mp4", [img] * 10)
    r = subprocess.run([sys.executable, str(H / "fidelite.py"), str(tmp_path / "src.png"), str(tmp_path / "c.mp4")])
    assert r.returncode == 0
def test_forme_changee_rejet(tmp_path):
    img = np.full((256, 256, 3), 200, np.uint8); cv2.rectangle(img, (100, 20), (150, 240), (60, 60, 60), -1)
    autre = np.full((256, 256, 3), 200, np.uint8); cv2.circle(autre, (60, 200), 50, (30, 30, 30), -1)
    cv2.imwrite(str(tmp_path / "src.png"), img); make_clip(tmp_path / "c.mp4", [img] * 5 + [autre] * 5)
    r = subprocess.run([sys.executable, str(H / "fidelite.py"), str(tmp_path / "src.png"), str(tmp_path / "c.mp4")])
    assert r.returncode == 1
```

- [ ] **Étape 2 : lancer, constater l'échec** (`$VENV/bin/python -m pytest outils/test_fidelite.py -q` : fichier absent)
- [ ] **Étape 3 : implémentation minimale**

```python
import sys, cv2, numpy as np
def prep(img):
    g = cv2.cvtColor(cv2.resize(img, (256, 256)), cv2.COLOR_BGR2GRAY).astype(np.float64)
    return cv2.GaussianBlur(g, (0, 0), 3)
def ssim(a, b):
    C1, C2 = 6.5025, 58.5225
    mu_a, mu_b = cv2.GaussianBlur(a, (11, 11), 1.5), cv2.GaussianBlur(b, (11, 11), 1.5)
    sa = cv2.GaussianBlur(a * a, (11, 11), 1.5) - mu_a ** 2
    sb = cv2.GaussianBlur(b * b, (11, 11), 1.5) - mu_b ** 2
    sab = cv2.GaussianBlur(a * b, (11, 11), 1.5) - mu_a * mu_b
    m = ((2 * mu_a * mu_b + C1) * (2 * sab + C2)) / ((mu_a ** 2 + mu_b ** 2 + C1) * (sa + sb + C2))
    return float(m.mean())
src = prep(cv2.imread(sys.argv[1]))
cap = cv2.VideoCapture(sys.argv[2]); scores = []
while True:
    ok, f = cap.read()
    if not ok: break
    scores.append(ssim(src, prep(f)))
first, low = scores[0], min(scores)
verdict = "OK" if low >= 0.55 else "REJET"
print(f"premiere={first:.3f} min={low:.3f} {verdict}")
sys.exit(0 if verdict == "OK" else 1)
```

- [ ] **Étape 4 : tests verts**
- [ ] **Étape 5 : commit** `feat(arbre-a-chat): contrôle de fidélité des plans vidéo générés`

### Tâche 2 : plan test (plan 2, sisal) et décision de Raji

**Fichiers :** `videos/a1-184-journee/plans/02-sisal.mp4`, `videos/a1-184-journee/plans/journal.md` (prompt, modèle, coût, scores)

- [ ] Préparer le visuel de départ : `07-sisal` sans son texte incrusté (inpainting déjà fait, copie depuis `videos/a1-184-reels/assets/img/07-sisal.jpg`).
- [ ] Lire `flora-mcp-skills:flora-start-here`, puis la skill de génération vidéo vers laquelle il renvoie.
- [ ] Générer 5 s en image vers vidéo. Prompt : « the tabby cat keeps scratching the sisal post with both front paws, slow natural motion, soft morning light, static camera, no people, no hands, the cat tree stays exactly the same ».
- [ ] `fidelite.py` sur le plan, plus une planche de 6 images vérifiée à l'œil : aucune personne, poteau et plateau intacts.
- [ ] Noter dans `journal.md` le modèle, le prompt, le coût en crédits et les scores.
- [ ] **ARRÊT : montrer le plan et son coût à Raji.** Il choisit : on continue avec Flora, on change de modèle, ou on bascule sur Runway.

### Tâche 3 : plans 1, 3, 4 et 6

- [ ] Mêmes étapes que la tâche 2, pour chaque plan :
  - plan 1 : `02-salon`, le chat relève la tête ;
  - plan 3 : `02-salon`, le chat descend d'un plateau ;
  - plan 4 : `06-niche`, il cligne des yeux ;
  - plan 6 : `02-salon`, plan calme.
- [ ] Inpainting préalable du texte incrusté de `06-niche` (boîte en bas à gauche).
- [ ] Un plan rejeté est régénéré au plus 2 fois. Au-delà, on le remplace par une photo animée en Ken Burns, et on le signale.
- [ ] Commit des plans retenus et du journal.

### Tâche 4 : voix off et sous-titres

- [ ] Générer la voix FR masculine, posée et chaleureuse, via Flora, phrase par phrase (6 fichiers). Le texte est celui de la spec § 2, mot pour mot.
- [ ] Écouter la durée réelle (`ffprobe`), ajuster les `data-start` des plans sur ces durées.
- [ ] Transcrire mot à mot (`hyperframes transcribe` ou mlx_whisper), puis vérifier que la transcription correspond au texte.
- [ ] Commit `audio/` et `transcript.json`.

### Tâche 5 : musique

- [ ] Générer une ambiance douce de 25 s (piano léger ou cordes, sans voix), via Flora si un modèle musique existe ; sinon `media-use resolve --type bgm`.
- [ ] Mixer sous la voix avec `/hyperframes-audio` (`carve.mjs`).

### Tâche 6 : montage HyperFrames

- [ ] `hf init videos/a1-184-journee --non-interactive --example=blank --skill=general-video` (s'il n'existe pas encore).
- [ ] Une sous-composition par plan, construite sur le modèle de `videos/a1-184-reels/compositions/` : vidéo en `object-fit: cover` avec un `object-position` choisi par plan, Ken Burns léger.
- [ ] Plan 5 : reprendre la règle et le compteur de `s2-hauteur`, avec les trois chiffres.
- [ ] Plan 6 : reprendre la carte de fin `s4-fin`.
- [ ] Sous-titres : une piste unique, mot à mot, Figtree 600, texte `#fdfbf7` sur une pastille `#2b1f14`, entre y = 1150 et y = 1450 (zone sûre des Reels).
- [ ] `check` vert, captures au milieu de chaque plan, inspection de la planche.
- [ ] Commit.

### Tâche 7 : validation et rendu

- [ ] `preview --background` et lien envoyé à Raji.
- [ ] Sur son GO : rendu haute qualité dans `renders/a1-184-journee.mp4`, puis contrôle `ffprobe` (durée, 1080 × 1920, piste audio présente).
- [ ] Mettre à jour `_index.md`, commit.
