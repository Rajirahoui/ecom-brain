#!/bin/bash
# usage : corriger_cle.sh <num> "<consigne de correction d'omar>" ; brief_suite + consigne, puis recalage
cd "$(dirname "$0")"
n=$(printf %05d "$1")
{ cat brief_suite.txt; echo "TOY CORRECTION (important): $2"; } > cles/brief-$n.txt
"/Users/redle/Desktop/Ecom Brain/_Scripts/codex_image_cli.sh" cles/brut-$n.png cles/brief-$n.txt ../_source/frames-gif/$n.jpg cles/ancre.png > cles/run-$n.txt 2>&1 \
 && python3 recaler_cle.py cles/brut-$n.png ../_source/frames-gif/$n.jpg cles/cle-$n.png >> cles/run-$n.txt 2>&1
echo "$1 -> $?"
