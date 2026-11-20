"""Découpe une prise ElevenLabs en morceaux, un par ligne du script (mots whisper alignés + bords de silence).
    python -I -X utf8 decouper.py <prise.mp3> <script.txt>   -> <prise>-morceaux.json [[t0, t1, texte], ...]"""
import difflib, json, re, subprocess, sys
from pathlib import Path
prise, script = Path(sys.argv[1]), Path(sys.argv[2])
lignes = [re.sub(r"\[[^\]]+\]", "", l).strip() for l in script.read_text(encoding="utf-8").splitlines() if l.strip()]
cache = prise.with_name(prise.stem + "-mots.json")
# 20-11 : les 16 prises refaites avec Lucie à 08h gardaient le cache de mots des prises d'Adam (01h-02h, même nom de fichier) :
# coupes calées sur le rythme d'Adam, petits mots coupés (Raji : « on entend pas des petits mots »). Cache plus vieux que la
# prise = cache d'une autre prise : on le refait.
if cache.exists() and cache.stat().st_mtime < prise.stat().st_mtime:
    cache.replace(cache.with_name(prise.stem + "-mots.perime.json"))
if cache.exists():
    mots = json.loads(cache.read_text(encoding="utf-8"))
else:
    from faster_whisper import WhisperModel
    m = WhisperModel("medium", device="cpu", compute_type="int8")
    segs, _ = m.transcribe(str(prise), language="fr", word_timestamps=True, beam_size=5)
    mots = [[round(w.start, 3), round(w.end, 3), w.word.strip()] for s in segs for w in s.words]
    cache.write_text(json.dumps(mots, ensure_ascii=False), encoding="utf-8")
fus = []
for t0, t1, w in mots:
    if fus and w.startswith(("'", "’")): fus[-1] = [fus[-1][0], t1, fus[-1][2] + w]
    elif re.fullmatch(r"[\W_]+", w): continue
    else: fus.append([t0, t1, w])
def norm(m): return re.sub(r"[^a-zàâäéèêëîïôöûùüÿœæç0-9']", "", m.lower().replace("’", "'"))
plats = [(i, norm(w)) for i, l in enumerate(lignes) for w in l.split() if norm(w)]
a = [w for _, w in plats]; b = [norm(w) for _, _, w in fus]
corr = {}
for op, a0, a1, b0, b1 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
    if op == "equal" or (op == "replace" and a1 - a0 == b1 - b0):
        for k in range(a1 - a0): corr[a0 + k] = b0 + k
out = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(prise), "-af", "silencedetect=n=-38dB:d=0.08", "-f", "null", "-"], capture_output=True, text=True).stderr
ss = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", out)]; se = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", out)]
sil = list(zip(ss, se))
dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(prise)], capture_output=True, text=True).stdout)
# 19-11 : Lucie enchaîne parfois deux lignes sans aucun blanc (« artistes ! Ça s'appelle… ») : couper au 1er silence APRÈS
# la ligne décalait toutes les lignes suivantes. On coupe désormais dans l'intervalle entre le dernier mot de la ligne et le
# 1er mot de la suivante : au plus long silence qui s'y trouve, sinon au milieu.
res = []
debs, fins, der_deb, prem_fin = [], [], [], []
for i, l in enumerate(lignes):
    idx = [corr[k] for k, (j, _) in enumerate(plats) if j == i and k in corr]
    debs.append(fus[min(idx)][0]); fins.append(fus[max(idx)][1])
    der_deb.append(fus[max(idx)][0]); prem_fin.append(fus[min(idx)][1])


def _energie():
    import numpy as np
    b = subprocess.run(["ffmpeg", "-v", "error", "-i", str(prise), "-ac", "1", "-ar", "16000", "-f", "s16le", "-"], capture_output=True).stdout
    x = np.frombuffer(b, np.int16).astype(np.float32) / 32768
    fr = x[:len(x) // 160 * 160].reshape(-1, 160)
    e = 20 * np.log10(np.sqrt((fr ** 2).mean(1)) + 1e-7)
    return e < e.max() - 32                      # trames de 10 ms « calmes »


CALME = _energie()


def pause_energie(t0, t1):
    """Plus longue plage calme (>= 60 ms) dans [t0, t1], en secondes ; None sinon."""
    i, i1, best = max(0, int(t0 * 100)), min(len(CALME), int(t1 * 100)), None
    while i < i1:
        if not CALME[i]: i += 1; continue
        j = i
        while j < len(CALME) and CALME[j]: j += 1
        if j - i >= 6 and (best is None or j - i > best[1] - best[0]): best = (i, j)
        i = j
    return (best[0] / 100, best[1] / 100) if best else None


bornes = []
for i in range(len(lignes) - 1):
    a_, b_ = fins[i], debs[i + 1]
    # 20-11 (Raji : « on entend pas des petits mots ») : les temps de whisper sont faux d'un dixième ou plus aux bords des phrases ;
    # créa 6 : « Et » (9,10-9,15 s) placé par whisper à 9,18, coupe tombée dans le silence du « k » de « quand » -> « Et » collé
    # à la phrase d'avant. La coupe se fait désormais dans la vraie pause du SON (plus longue plage calme, crête -32 dB) entre le
    # début du dernier mot de la ligne et la fin du 1er mot de la suivante. Rendu = [a-0,04 ; e+0,10] : la fin se place pour que
    # e+0,10 ne déborde pas de la pause, le début au bout de la pause.
    P = pause_energie(der_deb[i], max(prem_fin[i + 1], b_ + 0.15))
    if P:
        ls, le = P
        bornes.append((ls if le - ls >= 0.10 else max(ls - 0.03, le - 0.10), le)); continue
    dedans = [(s, e) for s, e in sil if e > a_ - 0.08 and s < b_ + 0.08]
    if dedans:
        s, e = max(dedans, key=lambda x: x[1] - x[0]); bornes.append((max(s, a_ - 0.08), min(e, b_ + 0.02)))
    else:
        m = (a_ + b_) / 2; bornes.append((m, m))
av = [e for s, e in sil if e <= debs[0] + 0.05]; debut = max(av) if av else max(0.0, debs[0] - 0.05)
for i, l in enumerate(lignes):
    if i < len(lignes) - 1:
        fin = bornes[i][0]
    else:
        ap = [s for s, e in sil if s >= fins[i] - 0.05]; fin = min(ap) if ap else dur
    res.append([round(debut, 3), round(fin, 3), l])
    if i < len(lignes) - 1: debut = bornes[i][1]
for r in res: print(f"{r[0]:6.2f} {r[1]:6.2f} {r[1]-r[0]:5.2f}  {r[2]}")
print("parole totale", round(sum(r[1] - r[0] for r in res), 2), "| prise", round(dur, 2))
prise.with_name(prise.stem + "-morceaux.json").write_text(json.dumps(res, ensure_ascii=False, indent=0), encoding="utf-8")
