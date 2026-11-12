#!/bin/bash
# recoller.sh : remet bout à bout, sur la ligne de temps 30 i/s de la source (254 images) :
# images 0-8 = source d'origine (plan cuisine, trop court pour Wan), puis B1-wan, B2-wan, C-wan.
# Puis lance l'assemblage de ziad (chien crème exact + vrai jouet de Wan + reste d'origine).
set -euo pipefail
ICI="$(cd "$(dirname "$0")" && pwd)"
SRC="$ICI/../../W1-wan/source-gif-30fps.mp4"
cd "$ICI"
ffmpeg -v error -y -i "$SRC" -vf "select='between(n\,0\,8)',setpts=N/30/TB,scale=720:1280,format=yuv420p" -r 30 -an -c:v libx264 -crf 14 A.mp4
for s in B1 B2 C; do
  ffmpeg -v error -y -i "$s-wan.mp4" -vf "scale=720:1280,fps=30,format=yuv420p" -an -c:v libx264 -crf 14 "$s-norm.mp4"
  echo "$s : $(ffprobe -v error -count_frames -select_streams v:0 -show_entries stream=nb_read_frames -of csv=p=0 "$s-norm.mp4") images (attendu B1 69, B2 74, C 102)"
done
printf "file 'A.mp4'\nfile 'B1-norm.mp4'\nfile 'B2-norm.mp4'\nfile 'C-norm.mp4'\n" > liste.txt
ffmpeg -v error -y -f concat -safe 0 -i liste.txt -c copy wan-complet.mp4
echo "complet : $(ffprobe -v error -count_frames -select_streams v:0 -show_entries stream=nb_read_frames -of csv=p=0 wan-complet.mp4) images (attendu 254)"
rm -rf "$ICI/../_travail/wan-frames"
python3 "$ICI/../assembler.py" "$ICI/wan-complet.mp4"
