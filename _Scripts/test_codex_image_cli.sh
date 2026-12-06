#!/bin/bash
# test_codex_image_cli.sh — vérifie les options passées à Codex par codex_image_cli.sh,
# sans rien générer : un faux « codex » note ses arguments et fabrique une image.
#
# Pourquoi (2026-12-06) : sur le PC Windows, le bac à sable « elevated » du
# config.toml faisait apparaître la fenêtre Windows (UAC) « Voulez-vous autoriser
# cette application… » à CHAQUE image. Raji : une seule autorisation, pour toujours.
# Le script doit donc demander le bac à sable « unelevated » (lecture seule
# gardée, aucun droit admin) sous Windows.
#
# Usage : bash _Scripts/test_codex_image_cli.sh   (code 0 = tout passe)
set -u
ICI="$(cd "$(dirname "$0")" && pwd)"
TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' EXIT

cat > "$TMP/faux-codex" <<'EOF'
#!/bin/bash
printf '%s\n' "$@" > "$ARGS_SORTIE"
mkdir -p "$CODEX_HOME/generated_images/t-test"
printf 'png' > "$CODEX_HOME/generated_images/t-test/img.png"
echo '{"thread_id":"t-test"}'
EOF
chmod +x "$TMP/faux-codex"
echo "brief de test" > "$TMP/brief.txt"

ECHECS=0
verifie() {  # verifie <libellé> <OSTYPE simulé> <doit contenir : oui|non>
  local libelle="$1" ostype="$2" attendu="$3"
  rm -f "$TMP/args"
  OSTYPE="$ostype" CODEX_BIN="$TMP/faux-codex" CODEX_HOME="$TMP/home" ARGS_SORTIE="$TMP/args" \
    bash "$ICI/codex_image_cli.sh" "$TMP/sortie.png" "$TMP/brief.txt" > /dev/null 2>&1
  local code=$?
  if [ "$code" != 0 ] || [ ! -f "$TMP/sortie.png" ]; then
    echo "ÉCHEC $libelle : le script a échoué (code $code) ou n'a pas copié l'image"; ECHECS=$((ECHECS+1)); return
  fi
  if grep -qx 'windows.sandbox="unelevated"' "$TMP/args"; then trouve=oui; else trouve=non; fi
  if [ "$trouve" = "$attendu" ]; then echo "ok    $libelle"
  else echo "ÉCHEC $libelle : windows.sandbox=\"unelevated\" présent=$trouve, attendu=$attendu"; ECHECS=$((ECHECS+1)); fi
  grep -qx 'read-only' "$TMP/args" || { echo "ÉCHEC $libelle : le bac à sable n'est plus en lecture seule"; ECHECS=$((ECHECS+1)); }
}

verifie "Windows : bac à sable sans droits admin" msys oui
verifie "Mac : option Windows absente" darwin24 non

[ "$ECHECS" = 0 ] && echo "TOUT PASSE" || { echo "$ECHECS échec(s)"; exit 1; }
