#!/bin/bash
# 19-11 : accroches avec la voix de Lucie. Pour chaque créa et chaque accroche de accroches-lucie.json :
# prise ElevenLabs (accroche + phrase suivante, même prise) -> monter_accroches.py (suite avancée / reculée, sous-titres).
#   bash accroches_lucie.sh B004 B005 ...
O="$(cd "$(dirname "$0")" && pwd)"; V="$O/.."
export PYTHONIOENCODING=utf-8 VOIX=voix-lucie
cd "$O"
K_SEUL="${K_SEUL:-}"
for C in "$@"; do
  c=$(echo $C | tr B b); A="$V/$C-ardoise/_travail/accroches-lucie"; mkdir -p "$A"
  for k in ${K_SEUL:-$(python -X utf8 -c "import json; print(' '.join(json.load(open('accroches-lucie.json',encoding='utf-8'))['$C']['accroches']))")}; do
    python -X utf8 -c "
import json; d=json.load(open('accroches-lucie.json',encoding='utf-8'))['$C']
open(r'$(cygpath -w "$A")/script-h$k.txt','w',encoding='utf-8').write(d['accroches']['$k']+'\n'+d['suite']+'\n')"
    [ -f "$A/lucie-$c-h$k-prise1.mp3" ] || python el_prise.py "Lucie - Support Agent" "$A/script-h$k.txt" "$A/lucie-$c-h$k-prise1.mp3" | tail -1
    [ -f "$A/lucie-$c-h$k-prise1.mp3" ] || { echo "PRISE ÉCHOUÉE $C h$k : rien monté"; continue; }
    python -I -X utf8 monter_accroches.py $C $k 2>&1 | grep -v "^\s*[0-9.]* *[0-9.]*  [A-ZÀ-Ü]" | tail -4
  done
done
