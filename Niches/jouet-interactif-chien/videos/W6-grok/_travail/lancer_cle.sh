#!/bin/bash
# usage : lancer_cle.sh <num> <brief> [ref2] ; génère cles/brut-<num>.png (Codex, sans fenêtre) puis le recale en 400x711
cd "$(dirname "$0")"
n=$(printf %05d "$1"); brief="$2"; shift 2
"/Users/redle/Desktop/Ecom Brain/_Scripts/codex_image_cli.sh" cles/brut-$n.png "$brief" ../_source/frames-gif/$n.jpg "$@" > cles/run-$n.txt 2>&1 \
 && python3 recaler_cle.py cles/brut-$n.png ../_source/frames-gif/$n.jpg cles/cle-$n.png >> cles/run-$n.txt 2>&1
echo "$n -> $?"
