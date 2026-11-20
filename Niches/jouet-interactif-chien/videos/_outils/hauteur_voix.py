"""Hauteur de la voix (F0, Hz) d'une prise ou d'une vidéo : sert à repérer une voix d'homme là où on attend Lucie.
20-11 : les prises de la nuit étaient sorties avec « Adam » (voix d'homme) sans que rien ne le signale.
Repères mesurés : Lucie ≈ 200-270 Hz par phrase ; Adam ≈ 125-160 Hz.

    python -X utf8 hauteur_voix.py fichier.mp3|mp4 [...]

Si `<prise>-morceaux.json` existe (decouper.py), donne la hauteur médiane de chaque phrase ; sinon celle de chaque passage parlé.
Méthode : autocorrélation numpy par trames de 40 ms (pas 10 ms), 70-400 Hz, trames faibles ou peu périodiques ignorées."""
import json
import subprocess
import sys
from pathlib import Path

import numpy as np

SR = 16000


def audio(f):
    b = subprocess.run(["ffmpeg", "-v", "error", "-i", str(f), "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"],
                       capture_output=True).stdout
    return np.frombuffer(b, np.int16).astype(np.float32) / 32768


def f0(x):
    N, H = 640, 160
    lo, hi = SR // 400, SR // 70
    seuil = 0.2 * np.sqrt(np.mean(x ** 2) + 1e-9)
    out = []
    for i in range(0, len(x) - N, H):
        fr = x[i:i + N] - x[i:i + N].mean()
        if np.sqrt(np.mean(fr ** 2)) < seuil: out.append(0); continue
        ac = np.correlate(fr, fr, "full")[N - 1:]
        ac /= ac[0] + 1e-9
        lag = lo + int(np.argmax(ac[lo:hi]))
        out.append(SR / lag if ac[lag] > 0.55 else 0)
    return np.array(out)


def passages(p):
    t, seg = 0, []
    while t < len(p):
        if p[t] == 0: t += 1; continue
        d = t
        while t < len(p) and (p[t] > 0 or (t + 15 < len(p) and p[t:t + 15].any())): t += 1
        v = p[d:t][p[d:t] > 0]
        if len(v) >= 15: seg.append((d / 100, t / 100, float(np.median(v))))
    return seg


def par_phrase(f):
    m = json.loads(Path(f).with_name(Path(f).stem + "-morceaux.json").read_text(encoding="utf-8"))
    p = f0(audio(f)); out = []
    for a, e, t in m:
        v = p[int(a * 100):int(e * 100)]; v = v[v > 0]
        out.append((float(np.median(v)) if len(v) else 0.0, t))
    return out


if __name__ == "__main__":
    for f in sys.argv[1:]:
        if Path(f).with_name(Path(f).stem + "-morceaux.json").exists():
            r = par_phrase(f)
            print(Path(f).name, " | ".join(f"{hz:.0f} Hz{' ⚠' if hz < 185 else ''} « {t[:30]} »" for hz, t in r))
        else:
            seg = passages(f0(audio(f)))
            graves = [s for s in seg if s[2] < 160]
            print(f"{Path(f).name} : médiane {np.median([s[2] for s in seg]) if seg else 0:.0f} Hz"
                  + ("" if not graves else "  graves : " + ", ".join(f"{a:.1f}-{b:.1f} s {h:.0f} Hz" for a, b, h in graves)))
