#!/bin/bash
# usage : lancer_cles.sh <num> [ancre] ; génère cles/brut-<num>.png (Codex, gratuit) puis le recale en 400x711
cd "$(dirname "$0")"
n=$(printf %05d "$1")
if [ "$2" = "ancre" ]; then
  "/Users/redle/Desktop/Ecom Brain/_Scripts/codex_image_cli.sh" cles/brut-$n.png brief_ancre.txt ../_source/frames-gif/$n.jpg > cles/run-$n.txt 2>&1
else
  "/Users/redle/Desktop/Ecom Brain/_Scripts/codex_image_cli.sh" cles/brut-$n.png brief_suite.txt ../_source/frames-gif/$n.jpg cles/ancre.png > cles/run-$n.txt 2>&1
fi
[ $? -eq 0 ] && python3 recaler_cle.py cles/brut-$n.png ../_source/frames-gif/$n.jpg cles/cle-$n.png >> cles/run-$n.txt 2>&1
echo "$1 -> $?"
