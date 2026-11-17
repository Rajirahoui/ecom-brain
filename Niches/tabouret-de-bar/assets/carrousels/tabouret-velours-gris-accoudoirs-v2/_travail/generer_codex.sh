#!/bin/bash
# generer_codex.sh <nom1> [nom2 ...] : génère les images avec Codex CLI (_Scripts/codex_image_cli.sh), sans fenêtre.
# Utilisé le 17-11 quand le Chrome robot 9444 ne répondait plus (charge > 25, connectOverCDP expiré pour tous les onglets).
# Mêmes références que generer_web.sh. Garde-temps de 7 min par essai (Codex peut se figer), une seule relance.
D="/Users/redle/Desktop/Ecom Brain/Niches/tabouret-de-bar/assets/carrousels/tabouret-velours-gris-accoudoirs-v2"
CLI="/Users/redle/Desktop/Ecom Brain/_Scripts/codex_image_cli.sh"
cd "$D"
R3="refs/1-produit-fournisseur.jpg refs/2-client-profil.jpeg refs/3-client-velours.jpeg"
for n in "$@"; do
  case "$n" in
    09-dos|10-gros-plan-dos) refs="$R3 refs/4-client-dos.jpeg" ;;
    04-macro-velours) refs="refs/3-client-velours.jpeg refs/6-client-matiere.jpeg" ;;
    *) refs="$R3" ;;
  esac
  case "$n" in 03-cotes-base|12-fond-avis) out="_travail/$n.png" ;; *) out="$n.png" ;; esac
  for essai in 1 2; do
    # bash -c : la liste de références se découpe en mots ; perl = garde-temps de 420 s qui tue tout le groupe (Codex compris).
    perl -e '$t=shift; $p=fork; if(!$p){setpgrp(0,0); exec @ARGV} $SIG{ALRM}=sub{kill "TERM", -$p; sleep 2; kill "KILL", -$p; exit 124}; alarm $t; waitpid($p,0); exit($?>>8)' 420 bash -c "\"$CLI\" \"$D/$out.codex.png\" \"prompts/$n.txt\" $refs" > "_travail/codex-$n.out" 2>&1; code=$?
    echo "$n codex essai $essai code $code"
    if [ $code -eq 0 ] && [ -s "$D/$out.codex.png" ]; then mv "$D/$out.codex.png" "$D/$out"; break; fi
    grep -qi "usage limit\|quota" "$D/$out.codex.png.log" 2>/dev/null && { echo "QUOTA CODEX"; exit 3; }
  done
done
echo FINI
