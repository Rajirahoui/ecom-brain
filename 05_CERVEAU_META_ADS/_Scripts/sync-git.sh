#!/bin/sh
# Synchro git du cerveau Meta entre plusieurs PC.
#
# Usage : sync-git.sh pull | push
#   pull  - recupere le travail fait sur l'autre PC (rebase, met de cote le local en cours)
#   push  - commite tout et pousse vers GitHub
#
# Appele automatiquement par les hooks Claude Code (.claude/settings.json),
# mais lancable a la main a tout moment.
# Ne bloque jamais : sort en 0 s'il n'y a pas de repo, pas de remote, ou rien a faire.

set -u

DIR="${CLAUDE_PROJECT_DIR:-$(cd "$(dirname "$0")/.." && pwd)}"
cd "$DIR" 2>/dev/null || exit 0

# Pas un repo git -> on ne fait rien
git rev-parse --is-inside-work-tree >/dev/null 2>&1 || exit 0

# Pas de remote 'origin' -> le repo GitHub n'est pas encore branche
if ! git remote get-url origin >/dev/null 2>&1; then
  [ "${1:-}" = "push" ] && echo "sync-git : pas de remote 'origin' — travail commite en local uniquement."
  # On commite quand meme en local pour ne rien perdre
  if [ "${1:-}" = "push" ]; then
    git add -A
    git diff --cached --quiet && exit 0
    git commit -q -m "Session $(date '+%Y-%m-%d %H:%M') — MAJ cerveau Meta" || exit 0
  fi
  exit 0
fi

# La branche courante suit-elle une branche distante ?
has_upstream() {
  git rev-parse --abbrev-ref --symbolic-full-name '@{u}' >/dev/null 2>&1
}

case "${1:-}" in
  pull)
    # Branche pas encore reliee au remote (repo tout juste publie) : rien a recuperer
    has_upstream || exit 0
    git pull --rebase --autostash 2>&1 | tail -n 3
    ;;

  push)
    git add -A
    git diff --cached --quiet || \
      git commit -q -m "Session $(date '+%Y-%m-%d %H:%M') — MAJ cerveau Meta" || exit 0

    # Premier push apres publication : on relie la branche au remote au passage
    if ! has_upstream; then
      git push -u origin HEAD 2>&1 | tail -n 3
      exit 0
    fi

    # Si le push echoue, c'est que l'autre PC a pousse entre-temps : on rebase puis on repousse
    if ! git push -q 2>/dev/null; then
      git pull --rebase --autostash -q 2>/dev/null && git push -q 2>&1 | tail -n 3
    fi
    ;;

  *)
    echo "usage : sync-git.sh pull|push" >&2
    exit 1
    ;;
esac

exit 0
