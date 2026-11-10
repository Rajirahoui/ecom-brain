#!/bin/zsh
# envoyer.sh <fichier-prompt> : colle le prompt dans le fil ChatGPT ouvert et l'envoie.
S="${0:A:h}"   # dossier outils/ ; compiler avant : swiftc -O clic.swift -o clic
front(){ osascript -e 'tell application "System Events" to get name of first application process whose frontmost is true'; }
idle(){ /usr/sbin/ioreg -c IOHIDSystem | awk '/HIDIdleTime/ {print int($NF/1000000000); exit}'; }
for i in {1..900}; do [ "$(idle)" -ge ${SEUIL:-15} ] && break; sleep 2; done
echo "idle=$(idle)s"
LANG=en_US.UTF-8 pbcopy < "$1"
osascript -e 'tell application "ChatGPT" to activate' -e 'tell application "System Events" to tell process "ChatGPT" to set frontmost to true' -e 'delay 0.4' -e 'tell application "System Events" to tell process "ChatGPT" to perform action "AXRaise" of window 1' >/dev/null
sleep 0.3
P=$(osascript -e 'tell application "System Events" to tell process "ChatGPT" to get {position, size} of window 1' | tr -d ' ')
X=$(echo $P | cut -d, -f1); Y=$(echo $P | cut -d, -f2); W=$(echo $P | cut -d, -f3); H=$(echo $P | cut -d, -f4)
CX=$((X + W*700/1200)); CY=$((Y + H - 43))
[ "$(front)" = "ChatGPT" ] || { echo "ABANDON: front=$(front)"; exit 1; }
"$S/clic" $CX $CY; sleep 0.4
[ "$(front)" = "ChatGPT" ] || { echo "ABANDON apres clic: front=$(front)"; exit 1; }
osascript -e 'tell application "System Events" to keystroke "v" using command down'; sleep 1.2
[ "$(front)" = "ChatGPT" ] || { echo "ABANDON avant envoi: front=$(front)"; exit 1; }
osascript -e 'tell application "System Events" to key code 36'
date +%H:%M:%S; echo "envoye (clic composeur $CX,$CY)"
