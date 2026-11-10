#!/bin/zsh
# Rend ebook.html en PDF (6 x 9 in) avec Chrome headless.
# Usage : ./build.sh   → ebook-chat-calme-voyage.pdf dans ce dossier
D="${0:A:h}"
PROFIL="${TMPDIR:-/tmp/}ebook-chrome-profil"
perl -e 'alarm 120; exec @ARGV' "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" \
  --headless=new --disable-gpu --user-data-dir="$PROFIL" \
  --no-pdf-header-footer --virtual-time-budget=10000 \
  --print-to-pdf="$D/ebook-chat-calme-voyage.pdf" "file://$D/ebook.html" >/dev/null 2>&1
ls -la "$D/ebook-chat-calme-voyage.pdf"
