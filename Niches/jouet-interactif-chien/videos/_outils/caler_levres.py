r"""
Cale une phrase de la voix de Max (ElevenLabs) sur les LÈVRES de l'homme dans un plan face caméra (rendu Grok).

Grok a fait parler l'homme sur la phrase française : ses mots (faster-whisper sur le son du clip Grok) donnent l'instant où
chaque mot est articulé. Le clip (24 i/s) est étiré linéairement sur le plan [a, b] de la vidéo (30 i/s), comme
b00N.images_plan : t_video = a/30 + t_clip * ((b-a)/30) / ((len-1)/24).
On aligne les mots de la phrase de Max sur ceux de Grok, on prend des repères (1er mot, mots après un blanc, fin du
dernier mot) et chaque morceau entre deux repères est ralenti ou accéléré (atempo, hauteur conservée) pour tomber pile.
Demande de Raji (17-11) : « que ça rentre parfaitement dans les lèvres, avec la vitesse adaptée ».

    from caler_levres import caler
    caler(prise_mp3, mots_prise, t0, t1, clip_mp4, a, b, sortie_wav) -> (debut_video, fin_video, facteurs)
"""
from __future__ import annotations

import difflib
import json
import re
import subprocess
from pathlib import Path

FPS_V, FPS_C = 30, 24
VMIN, VMAX = 0.80, 1.25          # ralenti / accéléré au plus de 15 % / 25 %


def _norm(w):
    return re.sub(r"[^a-zàâäéèêëîïôöûùüÿœæç0-9]", "", w.lower().replace("’", "'"))


def _fusion(mots):
    out = []
    for t0, t1, w in mots:
        if out and w.startswith(("'", "’")): out[-1] = [out[-1][0], t1, out[-1][2] + w]
        elif re.fullmatch(r"[\W_]+", w): continue
        else: out.append([t0, t1, w])
    return out


def mots_grok(clip: Path):
    cache = clip.with_name(clip.stem + "-mots-grok.json")
    if cache.exists() and cache.stat().st_mtime < clip.stat().st_mtime:   # 20-11 : cache d'un ancien clip du même nom
        cache.replace(cache.with_name(clip.stem + "-mots-grok.perime.json"))
    if cache.exists():
        return json.loads(cache.read_text(encoding="utf-8"))
    from faster_whisper import WhisperModel
    m = WhisperModel("medium", device="cpu", compute_type="int8")
    segs, _ = m.transcribe(str(clip), language="fr", word_timestamps=True, beam_size=5)
    mots = [[round(w.start, 3), round(w.end, 3), w.word.strip()] for s in segs for w in s.words]
    cache.write_text(json.dumps(mots, ensure_ascii=False), encoding="utf-8")
    return mots


def n_images(clip: Path) -> int:
    r = subprocess.run(["ffprobe", "-v", "error", "-count_frames", "-select_streams", "v:0", "-show_entries",
                        "stream=nb_read_frames", "-of", "csv=p=0", str(clip)], capture_output=True, text=True)
    return int(r.stdout.strip().split(",")[0])


def fin_son(prise, depuis: float) -> float:
    """Fin réelle de la parole après `depuis` : 1er silence de 80 ms (trames de 5 ms sous max(plancher + 20 dB, crête - 35 dB))."""
    import numpy as np
    b = subprocess.run(["ffmpeg", "-v", "error", "-i", str(prise), "-ac", "1", "-ar", "16000", "-f", "s16le", "-"],
                       capture_output=True).stdout
    x = np.frombuffer(b, np.int16).astype(np.float32) / 32768
    fr = x[:len(x) // 80 * 80].reshape(-1, 80)
    e = 20 * np.log10(np.sqrt((fr ** 2).mean(1)) + 1e-7)
    p = e > max(np.percentile(e, 10) + 20, e.max() - 35)
    i = int(depuis * 200)
    while i < len(p):
        if not p[i:i + 16].any(): return i / 200
        i += 1
    return len(p) / 200


def _tempo(f):
    """atempo n'accepte que 0,5 à 2 par étage."""
    parts = []
    while f > 2.0: parts.append(2.0); f /= 2.0
    while f < 0.5: parts.append(0.5); f /= 0.5
    parts.append(f)
    return ",".join(f"atempo={x:.5f}" for x in parts)


def caler(prise, mots_prise, t0, t1, clip, a, b, sortie):
    clip = Path(clip)
    k = ((b - a) / FPS_V) / ((n_images(clip) - 1) / FPS_C)
    g = [[a / FPS_V + s * k, a / FPS_V + e * k, w] for s, e, w in _fusion(mots_grok(clip))]
    n = [m for m in _fusion(mots_prise) if m[0] >= t0 - 0.05 and m[0] < t1]
    A, B = [_norm(w) for *_, w in n], [_norm(w) for *_, w in g]
    paires = []
    for op, a0, a1, b0, b1 in difflib.SequenceMatcher(None, A, B, autojunk=False).get_opcodes():
        if op == "equal" or (op == "replace" and a1 - a0 == b1 - b0):
            paires += [(a0 + i, b0 + i) for i in range(a1 - a0)]
    if not paires:
        raise SystemExit(f"aucun mot commun entre la phrase et le son Grok de {clip.name}")
    # repères : 1er mot commun, mots qui suivent un vrai blanc de Grok (la bouche se ferme), fin du dernier mot commun.
    # Un repère par mot donnait des vitesses de 0,7 à 1,8 (les temps de whisper flottent de ±0,1 s) : on cale par groupe de souffle.
    rep = [(n[paires[0][0]][0], g[paires[0][1]][0])]
    for (i, j), (i2, j2) in zip(paires, paires[1:]):
        if g[j2][0] - g[j][1] > 0.15 and i2 == i + 1:
            rep.append((n[i2][0], g[j2][0]))
    rep.append((n[paires[-1][0]][1], g[paires[-1][1]][1]))
    segs = [(t0, rep[0][0], None)] if rep[0][0] - t0 > 0.02 else []
    segs += [(rep[i][0], rep[i + 1][0], rep[i + 1][1] - rep[i][1]) for i in range(len(rep) - 1)]
    # 20-11 : la fin whisper (medium) du dernier mot tombe souvent trop tôt ; « c'est mon tour ! » (créa 4) perdait 260 ms.
    # La queue va jusqu'à la vraie fin du son (1er silence de 80 ms après le dernier mot), sans dépasser t1 + 0,10 s (la même
    # marge que les morceaux libres, rendus jusqu'à e + 0,10).
    queue = min(t1 + 0.10, max(n[-1][1] + 0.12, fin_son(prise, n[-1][0]) + 0.06)) if paires[-1][0] == len(n) - 1 else t1
    if queue - rep[-1][0] > 0.02:
        segs.append((rep[-1][0], queue, None))
    filtres, noms, facteurs = [], "", []
    for i, (s, e, cible) in enumerate(segs):
        f, avant, apres = 1.0, 0.0, 0.0
        if cible:
            f = min(VMAX, max(VMIN, (e - s) / cible))           # vitesse bornée : au-delà ça s'entend
            reste = cible - (e - s) / f
            if reste > 0: avant, apres = 0.35 * reste, 0.65 * reste   # groupe plus court que la bouche : petit blanc autour
        facteurs.append(round(f, 2))
        filtres.append(f"[0:a]atrim=start={s:.3f}:end={e:.3f},asetpts=PTS-STARTPTS,{_tempo(f)},"
                       f"adelay={int(avant * 1000)}:all=1,apad=pad_dur={apres:.3f}[s{i}]")
        noms += f"[s{i}]"
    fc = ";".join(filtres) + f";{noms}concat=n={len(segs)}:v=0:a=1,aresample=48000[o]"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(prise), "-filter_complex", fc, "-map", "[o]", str(sortie)], check=True)
    debut = rep[0][1] - (rep[0][0] - t0)                           # le 1er mot commun tombe pile sur la bouche
    d = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(sortie)],
                             capture_output=True, text=True).stdout)
    return round(debut, 3), round(debut + d, 3), facteurs
