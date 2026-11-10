#!/bin/zsh
# Montage of the section video: 3 Higgsfield shots joined by a clean dip to black.
# At each cut the outgoing shot fades to black, black holds for a few frames, then the next shot fades in.
# No blur (Raji, 2026-10-21: « retire le blur, c'est un peu trop ») and no transition at the very start.
# Usage: ./montage.sh   (writes video-section-16x9.mp4 next to this script)
set -e
cd "${0:A:h}"

D=5.041667     # length of each Higgsfield shot (s)
F=0.42         # length of the fade to / from black on each side of a cut (s)
NOIR=0.12      # black hold between two shots (s)
FIN=0.7        # fade to black at the very end (s)

plan() {  # $1 input index, $2 fade filters, $3 output label
  echo "[${1}:v]setpts=PTS-STARTPTS,fps=24,scale=1280:720,setsar=1,${2}[${3}]"
}

ffmpeg -v error -y \
  -i plan-1-fermee-brut.mp4 -i plan-2-plateaux-leves-brut.mp4 -i plan-3-depliee-brut.mp4 \
  -filter_complex "\
$(plan 0 "fade=t=out:st=$(echo "$D-$F" | bc -l):d=${F},tpad=stop_mode=add:stop_duration=${NOIR}:color=black" a);\
$(plan 1 "fade=t=in:st=0:d=${F},fade=t=out:st=$(echo "$D-$F" | bc -l):d=${F},tpad=stop_mode=add:stop_duration=${NOIR}:color=black" b);\
$(plan 2 "fade=t=in:st=0:d=${F},fade=t=out:st=$(echo "$D-$FIN" | bc -l):d=${FIN}" c);\
[a][b][c]concat=n=3:v=1:a=0[v]" \
  -map "[v]" -an -c:v libx264 -crf 18 -preset slow -pix_fmt yuv420p -movflags +faststart video-section-16x9.mp4

ffprobe -v error -show_entries format=duration:stream=width,height,codec_type -of compact video-section-16x9.mp4
