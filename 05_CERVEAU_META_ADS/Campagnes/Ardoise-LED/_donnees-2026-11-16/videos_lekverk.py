"""Les 38 vidéos actives de Lekverk : téléchargement, transcription (norvégien), images clés.

Usage : python -I videos_lekverk.py <pubs.json> <dossier_videos> <dossier_sortie>
Sorties :
  <dossier_sortie>/transcriptions.json  (rang, id, durée, segments horodatés)
  <dossier_sortie>/planche-XX.jpg        (4 vidéos par planche, 7 images par vidéo)
"""
import json
import os
import subprocess
import sys
import time
import urllib.request

from PIL import Image, ImageDraw, ImageFont

pubs_path, vdir, sdir = sys.argv[1:4]
os.makedirs(vdir, exist_ok=True)
os.makedirs(sdir, exist_ok=True)
pubs = json.load(open(pubs_path, encoding="utf-8"))


def url_video(p):
    for v in p["videos"]:
        if v.get("hd") or v.get("sd"):
            return v.get("hd") or v.get("sd")
    for c in p["cartes"]:
        if c.get("video_hd") or c.get("video_sd"):
            return c.get("video_hd") or c.get("video_sd")
    return None


videos = []
for p in pubs:
    u = url_video(p)
    if not u:
        continue
    f = os.path.join(vdir, f"{p['rang']:02d}-{p['ad_archive_id']}.mp4")
    if not os.path.exists(f) or os.path.getsize(f) < 10000:
        try:
            req = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"})
            open(f, "wb").write(urllib.request.urlopen(req, timeout=120).read())
        except Exception as e:
            print("echec telechargement", p["rang"], e)
            continue
        time.sleep(1.0)
    videos.append((p, f))
print(len(videos), "videos")


def duree(f):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f],
                       capture_output=True, text=True)
    try:
        return float(r.stdout.strip())
    except ValueError:
        return 0.0


# Transcription (DLL CUDA des paquets nvidia-*, comme worker.py de la formation)
import glob  # noqa: E402
import site  # noqa: E402

for sp in site.getsitepackages() + [site.getusersitepackages()]:
    for b in glob.glob(os.path.join(sp, "nvidia", "*", "bin")):
        os.add_dll_directory(b)
        os.environ["PATH"] = b + os.pathsep + os.environ["PATH"]
from faster_whisper import WhisperModel  # noqa: E402

model = WhisperModel("large-v3-turbo", device="cuda", compute_type="float16")
trans = []
for p, f in videos:
    d = duree(f)
    segs, info = model.transcribe(f, language="no", vad_filter=True, beam_size=5)
    segs = [{"a": round(s.start, 1), "b": round(s.end, 1), "t": s.text.strip()} for s in segs]
    trans.append({"rang": p["rang"], "id": p["ad_archive_id"], "debut": p["debut"], "duree": round(d, 1), "segments": segs})
    print(p["rang"], round(d, 1), len(segs))
json.dump(trans, open(os.path.join(sdir, "transcriptions.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)

# Images clés : 0,3 s, 1,5 s, 3 s, 25 %, 50 %, 75 %, fin
W, H = 170, 300
try:
    font = ImageFont.truetype("arialbd.ttf", 20)
    petit = ImageFont.truetype("arial.ttf", 14)
except OSError:
    font = petit = ImageFont.load_default()
lignes = []
for p, f in videos:
    d = duree(f) or 10
    temps = [0.3, 1.5, 3.0, d * 0.25, d * 0.5, d * 0.75, max(d - 0.6, 0)]
    imgs = []
    for t in temps:
        out = os.path.join(vdir, "_img.jpg")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{t:.2f}", "-i", f, "-frames:v", "1", out])
        try:
            im = Image.open(out).convert("RGB")
            im.thumbnail((W, H))
            imgs.append((t, im))
        except Exception:
            imgs.append((t, None))
    lignes.append((p, d, imgs))

par = 4
for k in range(0, len(lignes), par):
    lot = lignes[k:k + par]
    sheet = Image.new("RGB", (7 * (W + 6) + 10, len(lot) * (H + 50)), "white")
    dr = ImageDraw.Draw(sheet)
    for i, (p, d, imgs) in enumerate(lot):
        y = i * (H + 50)
        dr.rectangle([0, y, sheet.width, y + 26], fill="black")
        dr.text((6, y + 3), f"#{p['rang']}  {p['debut']}  {d:.1f}s  id {p['ad_archive_id']}", fill="yellow", font=font)
        for j, (t, im) in enumerate(imgs):
            x = 5 + j * (W + 6)
            if im:
                sheet.paste(im, (x, y + 30))
            dr.text((x, y + 30 + H - 2), f"{t:.1f}s", fill="red", font=petit)
    out = os.path.join(sdir, f"planche-{k // par + 1:02d}.jpg")
    sheet.save(out, quality=80)
    print(out)
