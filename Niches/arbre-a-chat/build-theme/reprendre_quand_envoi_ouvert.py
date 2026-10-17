#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Relance un script de carrousel des que ChatGPT accepte de nouveau les fichiers.

Constat du 14/10 vers 1 h 45 : apres environ 140 pieces jointes dans la nuit, tous les
`input[type=file]` de chatgpt.com passent en `disabled` et `joindre` echoue en boucle
(« pieces jointes jamais apparues »). C'est la limite d'envoi de fichiers du compte,
elle se leve seule. On sonde toutes les 15 min, onglet recharge, sans rien envoyer.

  python3 reprendre_quand_envoi_ouvert.py carrousel_a1_coloris.py --generer
"""
import socket
import subprocess
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from carrousel_solplafond import _chat, _ferme  # noqa: E402

socket.setdefaulttimeout(60)
PAUSE = 900
DUREE_MAX = 12 * 3600


def envoi_ouvert():
    try:
        c = _chat()
    except (OSError, SystemExit):  # SystemExit : la page d'erreur reseau se lit comme une session fermee
        return False
    try:
        c.cmd("Page.navigate", url="https://chatgpt.com/")
        time.sleep(12)
        return bool(c.js("[...document.querySelectorAll('input[type=file]')]"
                         ".some(e => (e.accept || '').startsWith('image') && !e.disabled)"))
    except (OSError, SystemExit):
        return False
    finally:
        _ferme(c)


def main(argv):
    debut = time.time()
    while time.time() - debut < DUREE_MAX:
        if envoi_ouvert():
            print(time.strftime("%H:%M"), "envoi ouvert, relance :", " ".join(argv), flush=True)
            r = subprocess.run([sys.executable, *argv], cwd=Path(__file__).parent)
            if r.returncode == 0:
                print(time.strftime("%H:%M"), "termine", flush=True)
                return 0
            print(time.strftime("%H:%M"), f"arret code {r.returncode}, on resonde", flush=True)
        else:
            print(time.strftime("%H:%M"), "envoi ferme, pause 15 min", flush=True)
        time.sleep(PAUSE)
    print("duree maximale atteinte")
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
