"""Génère les prises ElevenLabs des accroches (accroches.json) : une prise par accroche = accroche + phrase suivante.
    python -I -X utf8 generer_accroches.py [B004 ...]
Sortie : B00N-ardoise/_travail/accroches/{max|emilie}-b00n-h{k}-prise1.mp3 (+ texte-h{k}.txt, script-h{k}.txt pour decouper.py)."""
import json, subprocess, sys
from pathlib import Path
OUTILS = Path(__file__).resolve().parent; VIDEOS = OUTILS.parent
EL = Path(r"C:/Users/redle/AppData/Local/Temp/claude/0b7b92acb4967c66/c6f650b7-25d6-4bd4-94c5-a46411d84b78/scratchpad/el")
cfg = json.loads((OUTILS / "accroches.json").read_text(encoding="utf-8"))
ordre = sys.argv[1:] or ["B003", "B004", "B005", "B006", "B007", "B008", "B001", "B002"]
for c in ordre:
    D = VIDEOS / f"{c}-ardoise/_travail/accroches"; D.mkdir(parents=True, exist_ok=True)
    qui = "max" if cfg[c]["voix"].startswith("Max") else "emilie"
    for k, h in enumerate(cfg[c]["accroches"], 1):
        out = D / f"{qui}-{c.lower()}-h{k}-prise1.mp3"
        (D / f"script-h{k}.txt").write_text(h + "\n" + cfg[c]["suite"] + "\n", encoding="utf-8")
        if out.exists(): print("déjà", out.name); continue
        (D / f"texte-h{k}.txt").write_text(h + " " + cfg[c]["suite"], encoding="utf-8")
        r = subprocess.run(["node", "gen_fr.mjs", str(D / f"texte-h{k}.txt"), cfg[c]["voix"], str(out)], cwd=EL,
                           capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=300)
        print(c, k, (r.stdout.strip().splitlines() or ["?"])[-1][:160], flush=True)
        if not out.exists(): print("ÉCHEC", c, k, r.stderr[-300:], flush=True)
