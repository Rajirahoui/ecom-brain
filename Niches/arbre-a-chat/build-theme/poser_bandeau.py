#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Remplace le bandeau fixe du header par trois messages qui tournent.

Message 1 la livraison, message 2 l'offre du jour avec son minuteur, message 3
les retours. Le message 2 ne se rend que si une offre est en cours : sans lui la
boucle tourne sur deux messages, et aucune offre morte ne reste affichee.

La bascule se fait par une classe, jamais en ecrivant style.display : effacer
display fait fuir un element quand une autre regle le gouverne.

Le script JS du minuteur est pose UNE fois ici, pas dans le snippet : un snippet
rendu trois fois poserait trois scripts.

Le script est idempotent et refuse d'ecrire si le motif attendu a change.

Usage : python3 poser_bandeau.py [--dry-run]
"""
import io
import sys

CIBLE = "sections/ch-header.liquid"

ANCIEN = """  <div class="ch-hd-bandeau" style="background: #2B1F14; color: #F5EFE6; display: flex; justify-content: center; align-items: center; gap: 16px; padding: 10px 24px; font-size: 13px; letter-spacing: 0.02em;">
    <span style="font-weight: 700; color: #FDFBF7;">LIVRAISON OFFERTE</span>
  </div>"""

NOUVEAU = """  {%- assign ch_offre = shop.metafields.ch.offre_courante.value -%}
  <style>
    .ch-hd-bandeau { min-height: 42px; }
    .ch-bandeau-msg { display: none; align-items: center; gap: 12px; font-weight: 700; color: #FDFBF7; text-align: center; }
    .ch-bandeau-msg.ch-on { display: inline-flex; }
    @media (max-width: 480px) { .ch-hd-bandeau { font-size: 10.5px; padding-left: 8px; padding-right: 8px; } }
  </style>
  <div class="ch-hd-bandeau" style="background: #2B1F14; color: #F5EFE6; display: flex; justify-content: center; align-items: center; gap: 16px; padding: 10px 24px; font-size: 13px; letter-spacing: 0.02em;">
    <span class="ch-bandeau-msg ch-on">LIVRAISON OFFERTE EN FRANCE MÉTROPOLITAINE</span>
    {%- assign ch_fin_ts = ch_offre.fin | date: '%s' | plus: 0 -%}
    {%- assign ch_now_ts = 'now' | date: '%s' | plus: 0 -%}
    {%- if ch_offre != blank and ch_offre.fin != blank and ch_fin_ts > ch_now_ts -%}
    <span class="ch-bandeau-msg">{{ ch_offre.bandeau }}{%- render 'ch-minuteur', libelle: 'Fin', clair: true -%}</span>
    {%- endif -%}
    <span class="ch-bandeau-msg">RETOURS SOUS 30 JOURS, TRANSPORT OFFERT</span>
  </div>
  <script>
  (function () {
    var msgs = document.querySelectorAll('.ch-hd-bandeau .ch-bandeau-msg');
    if (msgs.length > 1) {
      var i = 0;
      setInterval(function () {
        msgs[i].classList.remove('ch-on');
        i = (i + 1) % msgs.length;
        msgs[i].classList.add('ch-on');
      }, 5000);
    }
    // Le minuteur vise une date unique, la meme pour tous, lue sur la remise.
    // A l'echeance il se retire au lieu de repartir : une horloge qui redemarre
    // est une fausse urgence.
    // Le bloc formules rend son minuteur bien plus bas dans le document : ce
    // script tourne pendant l'analyse, il ne le verrait pas encore.
    document.addEventListener('DOMContentLoaded', function () {
    document.querySelectorAll('.ch-minuteur').forEach(function (racine) {
      var fin = new Date(racine.dataset.chFin).getTime();
      var boite = racine.querySelector('.ch-minuteur-chiffres');
      if (!boite || isNaN(fin)) { racine.remove(); return; }
      var fond = boite.dataset.chFond, encre = boite.dataset.chEncre;
      function pastille(v, u) {
        return '<span style="background:' + fond + ';color:' + encre
          + ';font-size:12.5px;font-weight:700;padding:4px 9px;border-radius:7px;">'
          + String(v).padStart(2, '0') + ' ' + u + '</span>';
      }
      function battre() {
        var reste = fin - Date.now();
        if (reste <= 0) { racine.remove(); return; }
        var s = Math.floor(reste / 1000);
        var j = Math.floor(s / 86400), h = Math.floor(s % 86400 / 3600);
        var m = Math.floor(s % 3600 / 60), sec = s % 60;
        boite.innerHTML = (j > 0 ? pastille(j, 'j') : '') + pastille(h, 'h')
          + pastille(m, 'm') + (j > 0 ? '' : pastille(sec, 's'));
      }
      battre();
      setInterval(battre, 1000);
    });
    });
  })();
  </script>"""


def poser(sec=False):
    texte = io.open(CIBLE, encoding="utf-8").read()
    if "ch-bandeau-msg" in texte:
        print("deja pose, rien a faire")
        return False
    if ANCIEN not in texte:
        raise SystemExit(
            f"MOTIF INTROUVABLE dans {CIBLE}, rien n'est ecrit. "
            "Le bandeau a change depuis le tirage."
        )
    texte = texte.replace(ANCIEN, NOUVEAU)
    if sec:
        print(f"a blanc : {CIBLE} passerait de {len(ANCIEN)} a {len(NOUVEAU)} octets sur ce bloc")
        return True
    io.open(CIBLE, "w", encoding="utf-8").write(texte)
    print(f"ecrit {CIBLE}")
    return True


if __name__ == "__main__":
    poser(sec="--dry-run" in sys.argv)
