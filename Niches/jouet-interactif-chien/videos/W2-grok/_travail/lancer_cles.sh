#!/bin/bash
# usage : lancer_cles.sh <num> ; génère cles/brut-<num>.png puis le recale
cd "$(dirname "$0")"
n=$(printf %05d "$1")
"/Users/redle/Desktop/Ecom Brain/_Scripts/codex_image_cli.sh" cles/brut-$n.png brief_suite.txt ../_source/frames-gif/$n.jpg cles/cle-00008.png > cles/run-$n.txt 2>&1 \
 && python3 recaler_cle.py cles/brut-$n.png ../_source/frames-gif/$n.jpg cles/cle-$n.png >> cles/run-$n.txt 2>&1
echo "$1 -> $?"
