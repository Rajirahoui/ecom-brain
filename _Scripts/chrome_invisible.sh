#!/bin/sh
# chrome_invisible.sh — lance un Chrome pilotable par CDP SANS AUCUNE FENETRE.
#
# Ordre de Raji du 2026-11-11 : « tout ce que les robots ouvrent tourne en
# arriere-plan ; moi je ne dois pas le voir ». Un Chrome lance normalement passe
# devant l'ecran a chaque onglet ouvert par CDP. Le demon rendre-la-main le cachait
# APRES coup : Raji voyait quand meme la fenetre passer.
#
# Le mode headless de Chrome (Chrome 157, teste le 2026-11-11) ne cree aucune
# fenetre, aucune icone dans le Dock, et garde les sessions : il lit le trousseau
# macOS comme un Chrome normal (cookies Google, ChatGPT, Instagram, Pinterest
# dechiffres sur une copie des profils robot). Seul defaut corrige ici : son
# User-Agent dit « HeadlessChrome » ; on le remplace par celui d'un Chrome normal.
#
# Usage :
#   chrome_invisible.sh <port> <dossier-profil>            lance (ou reutilise) un Chrome invisible
#   chrome_invisible.sh --forcer <port> <dossier-profil>   rend invisible un Chrome visible deja lance
#   chrome_invisible.sh --visible <port> <dossier-profil>  relance EN FENETRE, pour que Raji se connecte a un site
#   chrome_invisible.sh --etat <port>                      affiche invisible | visible | absent
#   chrome_invisible.sh --arreter <port>                   ferme proprement le Chrome de ce port
#   --montrer-commande                                     affiche la commande sans rien lancer
#
# Codes de sortie : 0 ok · 1 absent (--etat) ou echec · 3 Chrome visible laisse tel quel
#
# Le robot Google a la meme recette dans son propre script
# (Obsidian Google/_Scripts/robot-google.sh, demarrer_chrome_robot) : launchd ne peut
# pas lire le Bureau, il ne peut donc pas appeler ce fichier.

CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

VISIBLE=0; FORCER=0; MONTRER=0; ACTION=lancer
while [ $# -gt 0 ]; do
  case "$1" in
    --visible) VISIBLE=1 ;;
    --forcer) FORCER=1 ;;
    --montrer-commande) MONTRER=1 ;;
    --etat) ACTION=etat ;;
    --arreter) ACTION=arreter ;;
    --*) echo "option inconnue : $1" >&2; exit 1 ;;
    *) break ;;
  esac
  shift
done
PORT="$1"; PROFIL="$2"
[ -n "$PORT" ] || { echo "usage : chrome_invisible.sh [--visible|--forcer] <port> <dossier-profil>" >&2; exit 1; }

# PID du processus principal de Chrome sur ce port. La commande doit COMMENCER par
# le binaire de Chrome : une ligne shell qui contient seulement ce texte (une session
# Claude, un script) n'est pas Chrome. Bug du 2026-11-11 : elle etait prise pour lui.
pid_du_port() {
  ps -eo pid=,command= | awk -v p="--remote-debugging-port=$PORT" -v b="$CHROME " '{
    pid = $1; ligne = $0; sub(/^ *[0-9]+ +/, "", ligne)
    if (index(ligne, b) != 1 || index(ligne, "--type=")) next
    n = split(ligne, f, " "); for (i = 1; i <= n; i++) if (f[i] == p) { print pid; exit }
  }'
}

etat() {
  PID=$(pid_du_port)
  if [ -z "$PID" ]; then echo absent; return 1; fi
  if ps -o command= -p "$PID" | grep -q -- "--headless"; then echo invisible; else echo visible; fi
}

arreter() {
  PID=$(pid_du_port)
  [ -n "$PID" ] || return 0
  kill -TERM "$PID" 2>/dev/null
  i=0; while kill -0 "$PID" 2>/dev/null && [ $i -lt 30 ]; do sleep 0.5; i=$((i + 1)); done
  kill -0 "$PID" 2>/dev/null && kill -KILL "$PID" 2>/dev/null
  return 0
}

case "$ACTION" in
  etat) etat; exit $? ;;
  arreter) arreter; exit 0 ;;
esac
[ -n "$PROFIL" ] || { echo "dossier de profil manquant" >&2; exit 1; }

MAJEURE=$("$CHROME" --version 2>/dev/null | sed -E 's/[^0-9]*([0-9]+).*/\1/')
UA="Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/${MAJEURE:-157}.0.0.0 Safari/537.36"

set -- "--user-data-dir=$PROFIL" --profile-directory=Default --no-first-run --no-default-browser-check \
  --disable-backgrounding-occluded-windows --disable-renderer-backgrounding --disable-background-timer-throttling \
  "--remote-debugging-port=$PORT"
if [ "$VISIBLE" = 0 ]; then
  set -- --headless=new "--user-agent=$UA" --window-size=1440,900 "--screen-info={1440x900}" "$@"
fi
set -- "$@" about:blank

if [ "$MONTRER" = 1 ]; then
  printf '%s' "$CHROME"; for a in "$@"; do printf ' %s' "$a"; done; echo
  exit 0
fi

ETAT=$(etat)
case "$ETAT/$VISIBLE" in
  invisible/0) echo "Chrome invisible deja lance sur le port $PORT (PID $(pid_du_port))"; exit 0 ;;
  visible/1) echo "Chrome deja en fenetre sur le port $PORT (PID $(pid_du_port))"; exit 0 ;;
  visible/0)
    if [ "$FORCER" = 0 ]; then
      echo "Chrome VISIBLE sur le port $PORT (PID $(pid_du_port)) : laisse tel quel. --forcer pour le relancer invisible."
      exit 3
    fi
    arreter ;;
  invisible/1) arreter ;;
esac

mkdir -p "$PROFIL"
# Session a part (setsid) : le Chrome survit a la fin de l'appel qui l'a lance.
perl -MPOSIX -e 'POSIX::setsid(); exec @ARGV' "$CHROME" "$@" >/dev/null 2>&1 &

i=0
until curl -s -m 2 "http://127.0.0.1:$PORT/json/version" >/dev/null 2>&1; do
  i=$((i + 1))
  [ $i -ge 50 ] && { echo "ECHEC : port $PORT injoignable apres 25 s" >&2; exit 1; }
  sleep 0.5
done
if [ "$VISIBLE" = 1 ]; then MODE="EN FENETRE"; else MODE=invisible; fi
echo "Chrome $MODE lance sur le port $PORT (PID $(pid_du_port))"
