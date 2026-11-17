"""Visionneuse locale d'une créa : l'originale validée + ses 3 accroches côte à côte (Raji 17-11). Chaque vidéo a son
bouton lecture ; en lancer une met les autres en pause.
    python -I -X utf8 visionneuse.py B001      -> écrit B001-ardoise/_travail/accroches/visionneuse-B001.html et l'ouvre"""
import html
import json
import os
import re
import subprocess
import sys
from pathlib import Path

OUTILS = Path(__file__).resolve().parent
VIDEOS = OUTILS.parent
CFG = json.loads((OUTILS / "accroches.json").read_text(encoding="utf-8"))
ORIGINALES = {
    "B001": "B001-ardoise/_travail/v3/voix/apercu-B001-v3-voix2-textes.mp4",
    "B002": "B002-ardoise/_travail/voix/apercu-B002-voix-textes-bf.mp4",
}


def originale(c):
    if c in ORIGINALES:
        return VIDEOS / ORIGINALES[c]
    for nom in (f"{c}-ardoise/_travail/voix/apercu-{c}-voix-textes.mp4", f"{c}-ardoise/{c}-version-finale.mp4"):
        if (VIDEOS / nom).exists():
            return VIDEOS / nom
    raise SystemExit(f"originale de {c} introuvable")


def main(c):
    A = VIDEOS / f"{c}-ardoise/_travail/accroches"
    items = [("Originale (validée)", originale(c))]
    for k, h in enumerate(CFG[c]["accroches"], 1):
        items.append((f"Accroche {k} : « {re.sub(r'\[[^\]]+\]\s*', '', h).strip()} »", A / f"{c}-accroche-{k}.mp4"))
    for _, f in items:
        if not f.exists():
            raise SystemExit(f"manque {f}")
    cartes = "\n".join(
        f'<figure><figcaption>{html.escape(t)}</figcaption>'
        f'<video src="{html.escape(os.path.relpath(f, A).replace(os.sep, "/"))}" controls preload="metadata" playsinline></video></figure>'
        for t, f in items)
    page = f"""<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8"><title>Créa {c[-1]} : originale + 3 accroches</title>
<style>
  body {{ margin: 0; background: #111; color: #eee; font: 15px system-ui, sans-serif; }}
  h1 {{ font-size: 17px; margin: 10px 16px; }}
  main {{ display: flex; gap: 14px; padding: 0 16px 16px; justify-content: center; }}
  figure {{ margin: 0; flex: 1; max-width: 25%; display: flex; flex-direction: column; }}
  figcaption {{ min-height: 3em; padding: 6px 4px; line-height: 1.3; }}
  video {{ width: 100%; max-height: calc(100vh - 110px); aspect-ratio: 9 / 16; background: #000; border-radius: 8px;
          object-fit: contain; outline: 3px solid transparent; }}
  video.lecture {{ outline-color: #f5c400; }}
</style></head><body>
<h1>Créa {c[-1]} : originale + 3 accroches (cliquer lecture sur l'une met les autres en pause)</h1>
<main>
{cartes}
</main>
<script>
  const vs = [...document.querySelectorAll('video')];
  vs.forEach(v => {{
    v.addEventListener('play', () => {{ vs.forEach(o => {{ if (o !== v) o.pause(); }}); v.classList.add('lecture'); }});
    v.addEventListener('pause', () => v.classList.remove('lecture'));
  }});
</script>
</body></html>
"""
    sortie = A / f"visionneuse-{c}.html"
    sortie.write_text(page, encoding="utf-8")
    print(sortie)
    # pas de navigateur associé aux .html sur ce PC : Chrome normal (nouvelle fenêtre, profil par défaut, jamais un profil CDP)
    nav = next((p for p in (r"C:\Program Files\Google\Chrome\Application\chrome.exe",
                            r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe") if Path(p).exists()), None)
    if nav:
        subprocess.Popen([nav, "--new-window", sortie.as_uri()])
    else:
        os.startfile(sortie)


if __name__ == "__main__":
    main(sys.argv[1].upper())
