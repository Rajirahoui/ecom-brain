#!/usr/bin/env bash
# Attend que Raji coche le captcha Google dans le Chrome 9281 (60 min max), puis relance le relevé.
cd "$(dirname "$0")"
ETAT="C:/Users/redle/AppData/Local/Temp/claude/0b7b92acb4967c66/6c50fe0a-8b6f-42e2-a7e6-ad9edb00cb95/scratchpad/etat.mjs"
for i in $(seq 1 360); do
  if ! timeout 20 node "$ETAT" 2>/dev/null | grep -q '/sorry/'; then
    echo "$(date +%T) captcha passé, relance"; node paa_cascade.mjs 14 >> run.log 2>&1; echo "code $?"; tail -2 run.log; exit 0
  fi
  sleep 10
done
echo "captcha toujours là après 60 min"; exit 3
