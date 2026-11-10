#!/bin/bash
cd "$(dirname "$0")"
for i in $(seq 1 40); do
  node serp3.mjs cands4.txt serp3.json > serp4.log 2>&1
  n=$(python3 -c "import json,os; d=json.load(open('serp3.json')) if os.path.exists('serp3.json') else {}; print(sum(1 for l in open('cands4.txt') if l.strip() in d))")
  total=$(grep -c . cands4.txt)
  echo "$(date '+%H:%M') essai $i : $n/$total"
  [ "$n" -ge "$total" ] && { python3 score3.py; echo FINI; exit 0; }
  sleep 1200
done
echo "ABANDON limite SEMrush toujours atteinte"
