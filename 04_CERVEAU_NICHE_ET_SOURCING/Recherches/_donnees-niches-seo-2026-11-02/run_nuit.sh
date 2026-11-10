#!/bin/bash
cd "$(dirname "$0")"
echo "debut $(date)"
node pull3.mjs seeds3.txt raw3a.json 0 2 > pull3a.log 2>&1 &
node pull3.mjs seeds3.txt raw3b.json 1 2 > pull3b.log 2>&1 &
wait
echo "pull fini $(date)"; tail -1 pull3a.log pull3b.log
python3 select3.py
node serp3.mjs cands3.txt serp3.json > serp3.log 2>&1
echo "serp fini $(date)"; tail -1 serp3.log
python3 score3.py
echo "fin $(date)"
