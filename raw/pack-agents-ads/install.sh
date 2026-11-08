#!/usr/bin/env bash
# Installe le pack Agents Ads (Mac / Linux). À lancer depuis le dossier du pack : bash install.sh
set -euo pipefail
PACK="$(cd "$(dirname "$0")" && pwd)"
TRAVAIL="${1:-$HOME/AgentsAds}"

echo "→ Agents dans ~/.claude/agents"
mkdir -p "$HOME/.claude/agents" "$HOME/.claude/skills"
for f in "$PACK"/agents/*.md; do
  n="$(basename "$f")"
  if [ -f "$HOME/.claude/agents/$n" ]; then cp "$HOME/.claude/agents/$n" "$HOME/.claude/agents/$n.bak"; echo "  (ancien $n sauvegardé en .bak)"; fi
  cp "$f" "$HOME/.claude/agents/"
done

echo "→ Skills dans ~/.claude/skills"
for d in "$PACK"/skills/*/; do
  n="$(basename "$d")"
  rm -rf "$HOME/.claude/skills/$n"
  cp -R "$d" "$HOME/.claude/skills/$n"
done

echo "→ Dossier de travail : $TRAVAIL"
mkdir -p "$TRAVAIL"/{produits,livraisons,journal}
cp -n "$PACK/CLAUDE.md" "$PACK/REGLES-MAISON.md" "$TRAVAIL/" 2>/dev/null || true
mkdir -p "$TRAVAIL/guides" && cp "$PACK"/0*.md "$TRAVAIL/guides/" && cp "$PACK/08-NAMING.md" "$TRAVAIL/"
cp -R "$PACK/outils" "$PACK/config" "$PACK/modeles" "$TRAVAIL/"
[ -f "$TRAVAIL/config/kie.json" ] || cp "$TRAVAIL/config/kie.example.json" "$TRAVAIL/config/kie.json"

echo "→ Vérification des outils"
for c in claude node python3 ffmpeg ffprobe yt-dlp bun; do
  if command -v "$c" >/dev/null 2>&1; then echo "  OK  $c"; else echo "  MANQUE  $c  (voir 01-INSTALLATION.md)"; fi
done
for k in KIE_API_KEY ELEVENLABS_API_KEY GEMINI_API_KEY; do
  if [ -n "${!k:-}" ]; then echo "  OK  $k"; else echo "  MANQUE  $k  (voir 02-CLES-API-ET-MCP.md)"; fi
done

echo
echo "Terminé. Lance :  cd \"$TRAVAIL\" && claude"
echo "Puis installe les plugins Remotion / HyperFrames (01-INSTALLATION.md, étape 5)."
