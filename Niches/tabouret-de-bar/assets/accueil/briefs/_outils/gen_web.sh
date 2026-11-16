#!/bin/bash
S=/private/tmp/claude-501/-Users-redle-Desktop-Ecom-Brain/e3e21dba-3c62-4621-876c-f9c18fdaf0e9/scratchpad
B="/Users/redle/Desktop/Ecom Brain/Niches/tabouret-de-bar/assets/accueil"
cd $S
while IFS=$'\t' read -r id r1 r2; do
  [ -s "$B/$id.png" ] && { echo "$id deja fait"; continue; }
  refs=("$r1"); [ -n "$r2" ] && refs+=("$r2")
  for essai in 1 2; do
    node gpt_web_image.mjs "$S/etapes/$id.png" "$B/briefs/.$id.full.txt" "${refs[@]}" > "$S/etapes/$id.out" 2>&1; rc=$?
    if [ $rc -eq 0 ] && [ -s "$S/etapes/$id.png" ]; then cp "$S/etapes/$id.png" "$B/$id.png"; echo "$id OK"; break; fi
    echo "$id essai $essai rc=$rc : $(tail -1 $S/etapes/$id.out)"
    [ $rc -eq 3 ] && { echo QUOTA; exit 3; }
  done
done < "$B/briefs/_jobs.tsv"
echo FINI
