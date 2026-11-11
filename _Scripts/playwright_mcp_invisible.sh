#!/bin/sh
# playwright_mcp_invisible.sh — serveur MCP Playwright des sessions Claude, branche
# sur un Chrome INVISIBLE (ordre de Raji du 2026-11-11 : aucune page a l'ecran).
#
# Pourquoi pas `@playwright/mcp --headless` tout court : il lance un Chromium a part,
# qui s'annonce « HeadlessChrome ». Ici, c'est le Chrome installe, lance sans fenetre
# par chrome_invisible.sh, avec un profil persistant.
# Limite connue (2026-11-11) : sur un profil NEUF, Google peut afficher sa page de
# verification (/sorry) a une recherche pilotee par Playwright. On ne la contourne
# pas : pour lire une page de resultats Google, passer par les outils dedies du vault.
#
# Declare en portee locale (~/.claude.json) : command « sh », args [ce fichier].
# Variables : PW_MCP_PORT (defaut 9450), PW_MCP_PROFIL (defaut ~/.claude/pw-mcp-invisible).
# Tests : _Scripts/test_playwright_mcp_invisible.py

ICI=$(cd "$(dirname "$0")" && pwd)
PORT="${PW_MCP_PORT:-9450}"
PROFIL="${PW_MCP_PROFIL:-$HOME/.claude/pw-mcp-invisible}"

# La sortie standard appartient au protocole MCP : le lanceur parle sur stderr.
sh "$ICI/chrome_invisible.sh" "$PORT" "$PROFIL" >&2
CODE=$?
# 3 = un Chrome EN FENETRE tient deja ce port (Raji se connecte a un site) : on s'en sert.
[ "$CODE" -eq 0 ] || [ "$CODE" -eq 3 ] || exit 1

exec npx -y @playwright/mcp@latest --cdp-endpoint "http://127.0.0.1:$PORT" "$@"
