#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Recupere le rendu d'un fil ChatGPT deja genere, sans regenerer.

  python3 _Scripts/chatgpt_recuperer.py [--port 9444] <dossier_sortie> <id_fil> [<id_fil> ...]

Sert quand une generation a reussi mais que le script l'a crue perdue : c'est
arrive le 2026-09-12, la detection filtrait sur naturalWidth alors qu'une fenetre
en arriere-plan ne decode pas ses images. Les rendus etaient la, intacts, dans
leurs fils.

Le nom du fichier de sortie vient de la PIECE JOINTE de mise en scene (par
exemple `06-chat.png`), pas d'un argument : c'est elle qui dit de quel visuel il
s'agit, sans risque d'inversion.

Une connexion CDP neuve par fil : reutiliser le meme websocket sur plusieurs
navigations le fait tomber en ConnectionResetError.
"""
import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from chatgpt_img2img import Chat  # noqa: E402

ATTENTE = 90


def recuperer(fil, dossier, port=9222):
    chat = Chat(port)
    chat.cmd("Page.enable")
    chat.cmd("Page.navigate", url=f"https://chatgpt.com/c/{fil}")
    scene = None
    debut = time.time()
    while time.time() - debut < ATTENTE:
        time.sleep(3)
        alts = json.loads(chat.js(
            """JSON.stringify([...document.querySelectorAll(
                 '[data-message-author-role="user"] img')].map(i => i.alt || ''))""") or "[]")
        scene = next((a for a in alts if a.lower().endswith(".png")), None)
        if scene and chat.compte_rendus():
            break
    if not scene:
        return f"{fil[:8]} : aucune piece jointe .png lisible"
    if not chat.compte_rendus():
        return f"{fil[:8]} : {scene} -> aucun rendu dans ce fil"
    sortie = Path(dossier) / scene
    sortie.parent.mkdir(parents=True, exist_ok=True)
    w, h, _alt = chat.dernier_rendu(sortie)
    return f"{fil[:8]} : {scene} -> {sortie}  {w}x{h}"


if __name__ == "__main__":
    args = sys.argv[1:]
    port = 9222
    if args[:1] == ["--port"] and len(args) > 1:
        port, args = int(args[1]), args[2:]
    if len(args) < 2:
        raise SystemExit(__doc__)
    dossier = args[0]
    for fil in args[1:]:
        try:
            print(recuperer(fil, dossier, port), flush=True)
        except Exception as exc:
            print(f"{fil[:8]} : ECHEC {type(exc).__name__} {exc}", flush=True)
