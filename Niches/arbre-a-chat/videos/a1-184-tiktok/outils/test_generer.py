import json, shutil, subprocess, sys, pathlib
from html.parser import HTMLParser
H = pathlib.Path(__file__).parent
PROJET = H.parent

class Lecteur(HTMLParser):
    def __init__(self):
        super().__init__(); self.vars = None; self.dans = False; self.texte = ""
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "html": self.vars = a.get("data-composition-variables")
        if a.get("id") == "accroche-txt": self.dans = True
    def handle_endtag(self, tag):
        if tag == "span": self.dans = False
    def handle_data(self, d):
        if self.dans: self.texte += d

def projet(tmp_path, transcript=None):
    (tmp_path / "audio").mkdir()
    src = PROJET / "audio" / "transcript.json"
    if transcript is None:
        shutil.copy(src, tmp_path / "audio" / "transcript.json")
    else:
        (tmp_path / "audio" / "transcript.json").write_text(json.dumps(transcript))
    shutil.copy(PROJET / "audio" / "voix.wav", tmp_path / "audio" / "voix.wav")
    return tmp_path

def test_accroche_avec_apostrophe_et_chevrons(tmp_path):
    p = projet(tmp_path)
    texte = "Ton salon mérite mieux qu'un arbre <moche> & co"
    (p / "mes-accroches.json").write_text(json.dumps({"A": texte, "B": "b", "C": "c"}, ensure_ascii=False))
    r = subprocess.run([sys.executable, str(H / "generer_projet.py"), str(p), str(p / "mes-accroches.json")])
    assert r.returncode == 0
    l = Lecteur(); l.feed((p / "index.html").read_text(encoding="utf-8"))
    assert json.loads(l.vars)[0]["default"] == texte
    assert l.texte == texte

def test_transcript_incomplet_refuse(tmp_path):
    t = json.loads((PROJET / "audio" / "transcript.json").read_text())
    t["segments"] = t["segments"][:7]
    p = projet(tmp_path, t)
    r = subprocess.run([sys.executable, str(H / "generer_projet.py"), str(p)], capture_output=True, text=True)
    assert r.returncode != 0 and "segment" in (r.stderr + r.stdout).lower()
