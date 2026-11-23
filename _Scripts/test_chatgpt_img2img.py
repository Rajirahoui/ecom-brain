#!/usr/bin/env python3
"""Tests purs de _Scripts/chatgpt_img2img.py (aucun Chrome touche).

Lancer : python3 _Scripts/test_chatgpt_img2img.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import chatgpt_img2img as c  # noqa: E402


def test_consigne_sans_femme():
    t = c.consigne("", "")
    assert "No women" in t
    assert "neither men nor women" not in t
    assert "rope" not in t and "fibre" not in t


def test_consigne_verrous():
    t = c.consigne("EXTRA-X", "VERROU-Y palette")
    assert "VERROU-Y palette" in t and "EXTRA-X" in t
    assert t.index("VERROU-Y") < t.index("EXTRA-X")


def test_args_port():
    assert c.parse_args(["a", "b", "c.png", "--port", "9444"]).port == 9444
    assert c.parse_args(["a", "b", "c.png"]).port == 9222


def test_args_ancienne_forme():
    a = c.parse_args(["a", "b", "c.png", "plus"])
    assert a.extra == "plus" and not a.md5 and a.verrous is None
    assert c.parse_args(["a", "b", "c.png", "--extra", "e", "--md5"]).extra == "e"


def test_args_manquants():
    try:
        c.parse_args(["a", "b"])
    except SystemExit as e:
        assert e.code == 2
    else:
        raise AssertionError("pas de SystemExit")


if __name__ == "__main__":  # pytest n'est pas installe dans ce vault : runner minimal
    echecs = 0
    for nom, f in sorted(globals().items()):
        if nom.startswith("test_") and callable(f):
            try:
                f()
                print(f"  ok   {nom}")
            except Exception as e:  # noqa: BLE001
                echecs += 1
                print(f"  FAIL {nom} {e!r}")
    sys.exit(1 if echecs else 0)
