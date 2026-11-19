#!/bin/bash
# 19-11 : chaîne complète « voix de Lucie » pour une créa : prise ElevenLabs -> découpe -> pose (lèvres) -> sous-titres -> montage.
#   bash voix_lucie_chaine.sh B003 [--sans-prise]
set -e
C=$1; c=$(echo $C | tr B b); O="$(cd "$(dirname "$0")" && pwd)"; V="$O/.."; D="$V/$C-ardoise/_travail/voix-lucie"
export PYTHONIOENCODING=utf-8 VOIX=voix-lucie
cd "$O"
if [ "$2" != "--sans-prise" ] && [ -f "$D/script-lucie-$c.txt" ]; then
  [ -f "$D/lucie-$c-prise1.mp3" ] || python el_prise.py "Lucie - Support Agent" "$D/script-lucie-$c.txt" "$D/lucie-$c-prise1.mp3"
  python -X utf8 decouper.py "$D/lucie-$c-prise1.mp3" "$D/script-lucie-$c.txt"
fi
python -I -X utf8 poser_voix_multi.py $C --rendu
DUR=$(python -c "import sys; sys.path.insert(0,'.'); import os; os.environ['VOIX']='voix-lucie'; sys.argv=['x']; import poser_voix_multi as p; print(p.CREAS['$C']['duree'])")
rm -f "$D/mots-voix-calee.json"
python -I -X utf8 sous_titres_concurrent.py --preset $C --script "$D/script-final.txt" --mots "$D/mots-voix-calee.json" --voix "$D/voix-calee.wav" --placement "$D/placement-final.json" --duree $DUR --sortie "$D/$C-sous-titres.ass" | tail -1
python -I -X utf8 monter.py $C ../$C-ardoise/$C-version-finale-femme-ia.mp4 | head -1
python -X utf8 -c "import json; m=json.load(open(r'$D/mots-voix-calee.json',encoding='utf-8')); print('ENTENDU :', ' '.join(w for *_,w in m))"
