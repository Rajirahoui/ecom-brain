#!/usr/bin/env bash
# skool_run_all.sh — enchaine les trois groupes de la formation La Meute.
#
# Lance-le DETACHE, sinon il meurt avec la session qui l'a demarre. macOS n'a pas
# `setsid` — on passe par Python, qui l'expose :
#   python3 -c "import os,sys
#   if os.fork()>0: sys.exit(0)
#   os.setsid()
#   fd=os.open('/dev/null',os.O_RDWR); os.dup2(fd,0); os.dup2(fd,1); os.dup2(fd,2)
#   os.execv('/bin/bash',['bash','_Scripts/skool_run_all.sh'])"
# Verification : `ps -o ppid= -p $(pgrep -f skool_run_all)` doit rendre 1.
#
# Ordre = ordre de valeur : les modules ou le geste a l'ecran compte d'abord,
# les rediffusions de lives en dernier (41,5 h pour la densite la plus faible).
# Reprise : le pipeline saute les leçons deja transcrites, on relance sans risque.

set -u
BRAIN="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
LOG="$BRAIN/raw/skool-la-meute/_run.log"
JOBS="${JOBS:-4}"

cd "$BRAIN" || exit 1
{
  echo "=== DEMARRAGE $(date) · jobs=$JOBS ==="
  for g in action cours lives; do
    echo "--- groupe $g · debut $(date +%H:%M) ---"
    python3 -u _Scripts/skool_pipeline.py run --group "$g" --jobs "$JOBS"
    echo "--- groupe $g · fin $(date +%H:%M) ---"
  done
  echo "=== FIN $(date) ==="
} >> "$LOG" 2>&1
