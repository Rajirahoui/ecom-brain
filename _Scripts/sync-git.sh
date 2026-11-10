#!/bin/sh
# Synchro git d'Ecom Brain entre le Mac et le PC Windows (depot GitHub prive).
#
# Usage : sync-git.sh pull | push
#   pull  - recupere le travail fait sur l'autre PC (rebase, met de cote le local en cours)
#   push  - commite tout et pousse vers GitHub
#
# Appele par les hooks Claude Code (.claude/settings.json) : pull au demarrage de session,
# push en fin de reponse et a la fermeture. Lancable a la main a tout moment.
# Repris du cerveau Obsidian Meta (2026-11-10), durci pour deux PC qui tournent en meme temps :
#   - git deja occupe (autre session, robot)  -> on passe notre tour
#   - conflit avec l'autre PC                 -> rebase annule, travail garde en local, message
#   - fichier > 50 Mo                         -> garde sur ce PC seulement (GitHub refuse > 100 Mo)
# Ne bloque jamais une session : sort toujours en 0 (sauf usage invalide).
# Tests : python3 _Scripts/test_sync_git.py

set -u

SEUIL=52428800 # 50 Mo

DIR="${CLAUDE_PROJECT_DIR:-$(cd "$(dirname "$0")/.." && pwd)}"
cd "$DIR" 2>/dev/null || exit 0
git rev-parse --is-inside-work-tree >/dev/null 2>&1 || exit 0
GITDIR=$(git rev-parse --git-dir)

en_rebase() {
  [ -d "$GITDIR/rebase-merge" ] || [ -d "$GITDIR/rebase-apply" ]
}

# Pause manuelle (ex. gros envoi fait a la main) : touch .git/sync-git.pause, rm pour reprendre
if [ -f "$GITDIR/sync-git.pause" ]; then
  echo "sync-git : synchro en pause (.git/sync-git.pause), rien n'est fait."
  exit 0
fi
if [ -f "$GITDIR/index.lock" ]; then
  echo "sync-git : git est occupe (autre session ou robot), synchro remise au prochain tour."
  exit 0
fi
if en_rebase; then
  echo "sync-git : un rebase est reste en plan dans le depot, synchro suspendue. A regler a la main."
  exit 0
fi

has_upstream() {
  git rev-parse --abbrev-ref --symbolic-full-name '@{u}' >/dev/null 2>&1
}

# Recupere le travail de l'autre PC. En cas de conflit, annule le rebase : le depot
# n'est jamais laisse a moitie fusionne, et le commit local reste intact.
rebase_ou_annule() {
  git pull --rebase --autostash -q >/dev/null 2>&1 && return 0
  if en_rebase; then
    git rebase --abort >/dev/null 2>&1
    echo "sync-git : CONFLIT avec l'autre PC (meme passage modifie des deux cotes)."
    echo "  Rien n'est perdu : le travail de ce PC reste commite ici, mais n'est pas envoye."
    echo "  A regler : git pull --rebase, choisir la bonne version, puis relancer la synchro."
  else
    echo "sync-git : impossible de joindre GitHub, nouvel essai au prochain tour."
  fi
  return 1
}

# Retire de l'index tout fichier ajoute ou modifie de plus de 50 Mo et l'exclut
# localement (.git/info/exclude, jamais synchronise).
exclure_gros() {
  git -c core.quotePath=false diff --cached --name-only --diff-filter=AM |
    while IFS= read -r f; do
      [ -f "$f" ] || continue
      taille=$(wc -c <"$f" | tr -d ' ')
      [ "$taille" -gt "$SEUIL" ] || continue
      git reset -q -- "$f"
      printf '/%s\n' "$f" | sed 's/[][*?!#\\]/\\&/g; s/^\\\//\//' >>"$GITDIR/info/exclude"
      echo "sync-git : $f ($((taille / 1048576)) Mo) trop gros pour GitHub, garde sur ce PC seulement."
    done
}

MACHINE="${COMPUTERNAME:-$(hostname -s 2>/dev/null || echo pc)}"

case "${1:-}" in
  pull)
    git remote get-url origin >/dev/null 2>&1 || exit 0
    has_upstream || exit 0
    rebase_ou_annule || true
    ;;

  push)
    git add -A >/dev/null 2>&1 || exit 0
    exclure_gros
    if ! git diff --cached --quiet; then
      git commit -q -m "Session $(date '+%Y-%m-%d %H:%M') — $MACHINE" || exit 0
    fi

    git remote get-url origin >/dev/null 2>&1 || exit 0
    if ! has_upstream; then
      git push -q -u origin HEAD 2>&1 | tail -n 3
      exit 0
    fi
    [ -n "$(git rev-list '@{u}..HEAD' 2>/dev/null)" ] || exit 0

    # Echec du push = l'autre PC a pousse entre-temps : on rebase puis on repousse
    if ! git push -q 2>/dev/null; then
      rebase_ou_annule && git push -q 2>&1 | tail -n 3
    fi
    ;;

  *)
    echo "usage : sync-git.sh pull|push" >&2
    exit 1
    ;;
esac

exit 0
