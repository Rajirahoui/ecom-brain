"""Tests de _Scripts/sync-git.sh : synchro git d'Ecom Brain entre deux PC.

Chaque test monte un depot nu (le GitHub) et deux clones (le Mac et le PC Windows),
puis appelle le vrai script avec CLAUDE_PROJECT_DIR pointe sur le clone.

Lancer : python3 _Scripts/test_sync_git.py
Zero dependance externe : ce vault ne porte pas de venv de test.
"""
import os
import shutil
import subprocess
import sys
import tempfile
import traceback
from pathlib import Path

VAULT = Path(__file__).resolve().parent.parent
SCRIPT = VAULT / "_Scripts" / "sync-git.sh"
GITATTRIBUTES = VAULT / ".gitattributes"
JOURNAL = "📜 Journal sessions.md"


def git(cwd, *args, check=True):
    return subprocess.run(
        ["git", *args], cwd=cwd, check=check, capture_output=True, text=True
    ).stdout.strip()


def sync(clone, action):
    env = {**os.environ, "CLAUDE_PROJECT_DIR": str(clone)}
    return subprocess.run(
        ["sh", str(SCRIPT), action], cwd=clone, env=env, capture_output=True, text=True
    )


def bare_files(bare):
    return git(bare, "ls-tree", "-r", "--name-only", "main").splitlines()


def bare_show(bare, path):
    return git(bare, "show", f"main:{path}")


def depots(tmp_path):
    bare = tmp_path / "github.git"
    git(tmp_path, "init", "-q", "--bare", "-b", "main", str(bare))

    seed = tmp_path / "seed"
    git(tmp_path, "clone", "-q", str(bare), str(seed))
    git(seed, "config", "user.email", "test@example.com")
    git(seed, "config", "user.name", "test")
    if GITATTRIBUTES.exists():
        shutil.copy(GITATTRIBUTES, seed / ".gitattributes")
    (seed / JOURNAL).write_text("# Journal\n\n- entree initiale\n")
    (seed / "note.md").write_text("ligne\n")
    git(seed, "add", "-A")
    git(seed, "commit", "-q", "-m", "init")
    git(seed, "push", "-q", "-u", "origin", "main")

    clones = []
    for nom in ("pc_a", "pc_b"):
        c = tmp_path / nom
        git(tmp_path, "clone", "-q", str(bare), str(c))
        git(c, "config", "user.email", f"{nom}@example.com")
        git(c, "config", "user.name", nom)
        clones.append(c)
    return bare, clones[0], clones[1]


def test_push_puis_pull(depots):
    bare, a, b = depots
    (a / "nouveau.md").write_text("fait sur le Mac\n")
    assert sync(a, "push").returncode == 0
    assert "nouveau.md" in bare_files(bare)

    assert sync(b, "pull").returncode == 0
    assert (b / "nouveau.md").read_text() == "fait sur le Mac\n"


def test_push_concurrent_rebase(depots):
    bare, a, b = depots
    (a / "a.md").write_text("A\n")
    (b / "b.md").write_text("B\n")
    assert sync(a, "push").returncode == 0
    assert sync(b, "push").returncode == 0
    fichiers = bare_files(bare)
    assert "a.md" in fichiers and "b.md" in fichiers


def test_journal_union(depots):
    bare, a, b = depots
    with open(a / JOURNAL, "a") as f:
        f.write("- entree du Mac\n")
    with open(b / JOURNAL, "a") as f:
        f.write("- entree du PC Windows\n")
    assert sync(a, "push").returncode == 0
    assert sync(b, "push").returncode == 0

    journal = bare_show(bare, JOURNAL)
    assert "- entree du Mac" in journal
    assert "- entree du PC Windows" in journal
    assert "<<<<<<<" not in journal


def test_conflit_rebase_annule(depots):
    bare, a, b = depots
    (a / "note.md").write_text("version Mac\n")
    (b / "note.md").write_text("version Windows\n")
    assert sync(a, "push").returncode == 0

    r = sync(b, "push")
    assert r.returncode == 0
    assert not (b / ".git" / "rebase-merge").exists()
    assert not (b / ".git" / "rebase-apply").exists()
    assert (b / "note.md").read_text() == "version Windows\n"
    assert "Session" in git(b, "log", "-1", "--format=%s")
    assert "conflit" in (r.stdout + r.stderr).lower()
    assert bare_show(bare, "note.md") == "version Mac"


def test_gros_fichier_exclu(depots):
    bare, a, _ = depots
    gros = a / "video.mp4"
    with open(gros, "wb") as f:
        f.truncate(51 * 1024 * 1024)
    (a / "petit.md").write_text("ok\n")

    assert sync(a, "push").returncode == 0
    fichiers = bare_files(bare)
    assert "petit.md" in fichiers
    assert "video.mp4" not in fichiers
    assert "video.mp4" in (a / ".git" / "info" / "exclude").read_text()


def test_verrou_index(depots):
    bare, a, _ = depots
    avant = git(a, "rev-parse", "HEAD")
    (a / "pendant-verrou.md").write_text("x\n")
    (a / ".git" / "index.lock").write_text("")

    assert sync(a, "push").returncode == 0
    assert git(a, "rev-parse", "HEAD") == avant
    assert "pendant-verrou.md" not in bare_files(bare)


def test_pause(depots):
    bare, a, _ = depots
    avant = git(a, "rev-parse", "HEAD")
    (a / "pendant-pause.md").write_text("x\n")
    (a / ".git" / "sync-git.pause").write_text("envoi manuel en cours\n")

    r = sync(a, "push")
    assert r.returncode == 0
    assert git(a, "rev-parse", "HEAD") == avant
    assert "pendant-pause.md" not in bare_files(bare)
    assert "pause" in r.stdout.lower()


def main():
    tests = [(n, f) for n, f in globals().items() if n.startswith("test_") and callable(f)]
    echecs = []
    for nom, f in tests:
        with tempfile.TemporaryDirectory() as tmp:
            try:
                f(depots(Path(tmp)))
                print(f"  ok   {nom}")
            except Exception:
                print(f"  FAIL {nom}")
                traceback.print_exc(limit=1)
                echecs.append(nom)
    print()
    if echecs:
        print(f"{len(echecs)} test(s) en echec : {', '.join(echecs)}")
        return 1
    print("tous les tests passent")
    return 0


if __name__ == "__main__":
    sys.exit(main())
