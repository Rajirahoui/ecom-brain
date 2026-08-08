#!/usr/bin/env bash
# transcribe.sh — n'importe quelle video -> transcript horodate dans raw/transcripts/
#
#   VOIE A  sous-titres deja existants (YouTube & co)  -> quelques secondes
#   VOIE B  audio -> Whisper local (mlx, Apple Silicon) -> tout le reste, offline
#
# Les deux voies produisent un SRT, normalise par srt2md.py. Une seule sortie possible.
#
# Usage :
#   _Scripts/transcribe.sh <URL|fichier> [options]
#
# Options :
#   --slug <slug>        force le slug du fichier de sortie
#   --lang <fr|en|...>   langue (sous-titres cibles / langue Whisper). defaut : fr puis en
#   --whisper            saute la VOIE A, transcrit toujours avec Whisper
#   --model <repo>       modele mlx (defaut mlx-community/whisper-large-v3-turbo)
#   --cookies <navigo>   yt-dlp --cookies-from-browser (chrome, safari, firefox…) pour contenu gate
#   --keep-audio         garde l'audio extrait dans le dossier temporaire (debug)
#
# Sortie : raw/transcripts/YYYY-MM-DD-<slug>.md  (immuable — cf CLAUDE.md § couche raw)

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
BRAIN="$(cd "$SCRIPT_DIR/.." && pwd)"
OUT_DIR="$BRAIN/raw/transcripts"
SRT2MD="$SCRIPT_DIR/srt2md.py"
MODEL="mlx-community/whisper-large-v3-turbo"

die() { printf '\033[31merreur:\033[0m %s\n' "$*" >&2; exit 1; }
info() { printf '\033[36m→\033[0m %s\n' "$*" >&2; }

[[ $# -ge 1 ]] || die "usage: transcribe.sh <URL|fichier> [--slug X] [--lang fr] [--whisper]"

INPUT="$1"; shift
SLUG=""; LANG_OPT=""; FORCE_WHISPER=0; COOKIES=""; KEEP_AUDIO=0

while [[ $# -gt 0 ]]; do
  case "$1" in
    --slug)       SLUG="$2"; shift 2 ;;
    --lang)       LANG_OPT="$2"; shift 2 ;;
    --whisper)    FORCE_WHISPER=1; shift ;;
    --model)      MODEL="$2"; shift 2 ;;
    --cookies)    COOKIES="$2"; shift 2 ;;
    --keep-audio) KEEP_AUDIO=1; shift ;;
    *) die "option inconnue: $1" ;;
  esac
done

for bin in yt-dlp ffmpeg python3; do
  command -v "$bin" >/dev/null || die "$bin manquant — brew install yt-dlp ffmpeg"
done
[[ -f "$SRT2MD" ]] || die "srt2md.py introuvable ($SRT2MD)"

TMP="$(mktemp -d)"
cleanup() { [[ $KEEP_AUDIO -eq 1 ]] || rm -rf "$TMP"; }
trap cleanup EXIT

YTDLP=(yt-dlp --no-playlist)
[[ -n "$COOKIES" ]] && YTDLP+=(--cookies-from-browser "$COOKIES")

# ---------------------------------------------------------------- metadonnees
IS_URL=0
[[ "$INPUT" =~ ^https?:// ]] && IS_URL=1

TITLE=""; CHANNEL=""; DURATION=""; PUBDATE=""; SOURCE_URL=""
if [[ $IS_URL -eq 1 ]]; then
  SOURCE_URL="$INPUT"
  info "lecture des metadonnees…"
  # un --print par champ : yt-dlp n'interprete pas \t dans un template
  META="$("${YTDLP[@]}" --skip-download \
        --print '%(title)s' --print '%(uploader,channel,extractor)s' \
        --print '%(duration)s' --print '%(upload_date)s' \
        "$INPUT" 2>/dev/null)" || true
  [[ -n "$META" ]] || die "yt-dlp ne peut pas lire cette URL (privee, geobloquee, ou plateforme non supportee). Telecharge la video a la main puis relance sur le fichier."
  { read -r TITLE; read -r CHANNEL; read -r DURATION; read -r PUBDATE; } <<< "$META"
else
  [[ -f "$INPUT" ]] || die "fichier introuvable: $INPUT"
  SOURCE_URL="fichier local: $(basename "$INPUT")"
  TITLE="$(basename "${INPUT%.*}")"
  CHANNEL="(fichier local)"
  DURATION="$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$INPUT" 2>/dev/null | cut -d. -f1 || echo "")"
fi

[[ "$DURATION" =~ ^[0-9]+$ ]] || DURATION=""
if [[ -z "$DURATION" ]]; then
  DUR_H="inconnue"
elif (( DURATION < 60 )); then
  DUR_H="${DURATION}s"
elif (( DURATION < 3600 )); then
  DUR_H="$(printf '%dm%02ds' $((DURATION/60)) $((DURATION%60)))"
else
  DUR_H="$(printf '%dh%02dm' $((DURATION/3600)) $(((DURATION%3600)/60)))"
fi

if [[ "$PUBDATE" =~ ^[0-9]{8}$ ]]; then
  PUB_ISO="${PUBDATE:0:4}-${PUBDATE:4:2}-${PUBDATE:6:2}"
else
  PUB_ISO=""
fi
TODAY="$(date +%F)"
FILE_DATE="${PUB_ISO:-$TODAY}"

if [[ -z "$SLUG" ]]; then
  SLUG="$(python3 - "$TITLE" <<'PY'
import re, sys, unicodedata
t = unicodedata.normalize("NFKD", sys.argv[1]).encode("ascii", "ignore").decode()
t = re.sub(r"[^a-zA-Z0-9]+", "-", t).strip("-").lower()
print((t[:60].rstrip("-")) or "video-sans-titre")
PY
)"
fi

OUT="$OUT_DIR/$FILE_DATE-$SLUG.md"
mkdir -p "$OUT_DIR"
[[ -e "$OUT" ]] && die "existe deja: ${OUT#$BRAIN/} — raw/ est immuable. Utilise --slug pour un autre nom."

# ------------------------------------------------------------------- VOIE A
SRT=""; METHODE=""
if [[ $IS_URL -eq 1 && $FORCE_WHISPER -eq 0 ]]; then
  # langues testees dans l'ordre, en correspondance EXACTE : "fr" = piste d'origine,
  # "fr-en" = traduction automatique depuis l'anglais (qualite moindre) -> jamais de wildcard.
  CANDIDATS=()
  [[ -n "$LANG_OPT" ]] && CANDIDATS+=("$LANG_OPT,$LANG_OPT-orig")
  CANDIDATS+=("fr,fr-orig" "en,en-orig")
  for langs in "${CANDIDATS[@]}"; do
    info "VOIE A — recherche de sous-titres ($langs)…"
    "${YTDLP[@]}" --skip-download --write-subs --write-auto-subs --retries 3 \
        --sub-langs "$langs" --convert-subs srt \
        -o "$TMP/sub.%(ext)s" "$INPUT" >/dev/null 2>&1 || true
    SRT="$(find "$TMP" -name 'sub.*.srt' -size +200c | head -1 || true)"
    [[ -n "$SRT" ]] && break
    rm -f "$TMP"/sub.* 2>/dev/null || true
  done
  if [[ -n "$SRT" ]]; then
    # validation par le contenu, pas par la taille : une piste peut exister mais etre vide
    BODY="$(python3 "$SRT2MD" "$SRT" 2>/dev/null || true)"
    if (( $(printf '%s' "$BODY" | wc -w) < 5 )); then
      info "sous-titres presents mais vides — bascule sur Whisper"
      SRT=""; BODY=""
    else
      METHODE="sous-titres ($(basename "$SRT" .srt | sed 's/^sub\.//'))"
    fi
  else
    info "aucun sous-titre disponible (absent, ou HTTP 429 de YouTube) — bascule sur Whisper"
  fi
fi

# ------------------------------------------------------------------- VOIE B
if [[ -z "$SRT" ]]; then
  command -v mlx_whisper >/dev/null || die "mlx_whisper manquant — uv tool install mlx-whisper"
  AUDIO="$INPUT"
  if [[ $IS_URL -eq 1 ]]; then
    info "VOIE B — extraction audio…"
    "${YTDLP[@]}" -x --audio-format mp3 --audio-quality 5 \
        -o "$TMP/audio.%(ext)s" "$INPUT" >/dev/null 2>&1 \
      || die "extraction audio impossible"
    AUDIO="$(find "$TMP" -name 'audio.*' | head -1)"
    [[ -n "$AUDIO" ]] || die "audio introuvable apres extraction"
  fi
  if [[ -d "$HOME/.cache/huggingface/hub/models--${MODEL//\//--}" ]]; then
    info "VOIE B — Whisper local ($MODEL)…"
  else
    info "VOIE B — Whisper local ($MODEL) — telechargement du modele (~1.5 Go), une seule fois…"
  fi
  WH=(mlx_whisper --model "$MODEL" --output-format srt --output-dir "$TMP" --output-name whisper)
  [[ -n "$LANG_OPT" ]] && WH+=(--language "$LANG_OPT")
  "${WH[@]}" "$AUDIO" >/dev/null 2>&1 || die "mlx_whisper a echoue sur $AUDIO"
  SRT="$TMP/whisper.srt"
  # 'whisper*' uniquement : ne jamais recuperer un sous-titre rejete par la VOIE A
  [[ -f "$SRT" ]] || SRT="$(find "$TMP" -name 'whisper*.srt' | head -1 || true)"
  [[ -n "$SRT" && -f "$SRT" ]] || die "aucun SRT produit par Whisper"
  METHODE="whisper ($(basename "$MODEL"))"
fi

# --------------------------------------------------------------- assemblage
if [[ -z "${BODY:-}" ]]; then          # deja calcule si la VOIE A a servi
  info "normalisation…"
  BODY="$(python3 "$SRT2MD" "$SRT")"
fi
WORDS="$(printf '%s' "$BODY" | wc -w | tr -d ' ')"

# echappement YAML (chaine entre guillemets doubles) : backslash d'abord, puis guillemet
esc() { printf '%s' "$1" | sed 's/\\/\\\\/g; s/"/\\"/g'; }

cat > "$OUT" <<EOF
---
type: transcript
title: "$(esc "$TITLE")"
source_url: "$(esc "$SOURCE_URL")"
chaine: "$(esc "$CHANNEL")"
duree: $DUR_H
publie: ${PUB_ISO:-inconnu}
capture: $TODAY
methode: $METHODE
mots: $WORDS
tags: [ecom, raw, transcript]
---

# $TITLE

> Transcript brut — couche \`raw/\`, **immuable** (cf [[CLAUDE.md]] § INTELLIGENCE).
> Source : $SOURCE_URL · $CHANNEL · $DUR_H · methode : $METHODE
> Citation dans le wiki : \`(source: [[$FILE_DATE-$SLUG]] @HH:MM:SS)\`
> Ingestion : \`/ingest-video\` ou [[_Ressources/Recette transcription vidéo]] § 3.

---

$BODY
EOF

printf '\033[32m✓\033[0m %s  (%s mots · %s)\n' "${OUT#$BRAIN/}" "$WORDS" "$METHODE"
printf '  prochaine etape : ingest wiki -> /ingest-video ou CLAUDE.md § Operations\n'
