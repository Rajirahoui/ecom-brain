// Découpe un fichier de sous-titres (ASS ou VTT) en lignes {debut, fin, texte}, en secondes.
// Script classique : chargé tel quel par Chrome, et par require() dans les tests.
(function (racine) {
  'use strict';

  const FORMAT_ASS_PAR_DEFAUT = ['layer', 'start', 'end', 'style', 'name', 'marginl', 'marginr', 'marginv', 'effect', 'text'];

  function arrondi(x) {
    return Math.round(x * 1000) / 1000;
  }

  function secondes(t) {
    const m = /^(?:(\d+):)?(\d{1,2}):(\d{1,2}(?:\.\d+)?)$/.exec(String(t).trim());
    if (!m) return NaN;
    return arrondi(Number(m[1] || 0) * 3600 + Number(m[2]) * 60 + Number(m[3]));
  }

  function espaces(texte) {
    return texte.replace(/\s+/g, ' ').trim();
  }

  function texteASS(brut) {
    if (/\{[^}]*\\p[1-9]/.test(brut)) return ''; // dessin vectoriel, pas du texte
    return espaces(brut.replace(/\{[^}]*\}/g, '').replace(/\\[Nnh]/g, ' '));
  }

  function parseASS(texte) {
    const lignes = [];
    let dansEvents = false;
    let champs = FORMAT_ASS_PAR_DEFAUT;
    for (const ligne of String(texte).split(/\r?\n/)) {
      const propre = ligne.trim();
      if (/^\[.*\]$/.test(propre)) {
        dansEvents = propre.toLowerCase() === '[events]';
        continue;
      }
      if (!dansEvents) continue;
      if (/^format:/i.test(propre)) {
        champs = propre.slice(7).split(',').map((c) => c.trim().toLowerCase());
        continue;
      }
      if (!/^dialogue:/i.test(propre)) continue;
      const valeurs = propre.slice(9).replace(/^\s+/, '').split(',');
      const tete = valeurs.slice(0, champs.length - 1);
      tete.push(valeurs.slice(champs.length - 1).join(','));
      const champ = (nom) => tete[champs.indexOf(nom)];
      const debut = secondes(champ('start'));
      const fin = secondes(champ('end'));
      const dit = texteASS(champ('text') || '');
      if (!dit || Number.isNaN(debut) || Number.isNaN(fin)) continue;
      lignes.push({ debut, fin, texte: dit });
    }
    return lignes.sort((a, b) => a.debut - b.debut);
  }

  function entites(texte) {
    return texte
      .replace(/&#(\d+);/g, (_, n) => String.fromCharCode(Number(n)))
      .replace(/&lt;/g, '<')
      .replace(/&gt;/g, '>')
      .replace(/&quot;/g, '"')
      .replace(/&#39;|&apos;/g, "'")
      .replace(/&nbsp;/g, ' ')
      .replace(/&amp;/g, '&');
  }

  function parseVTT(texte) {
    const lignes = [];
    const blocs = String(texte).replace(/\r\n?/g, '\n').split(/\n{2,}/);
    for (const bloc of blocs) {
      const rangees = bloc.split('\n');
      const i = rangees.findIndex((r) => r.includes('-->'));
      if (i === -1) continue;
      const [gauche, droite] = rangees[i].split('-->');
      const debut = secondes(gauche);
      const fin = secondes(droite.trim().split(/\s+/)[0]);
      const dit = espaces(entites(rangees.slice(i + 1).join(' ').replace(/<[^>]*>/g, '')));
      if (!dit || Number.isNaN(debut) || Number.isNaN(fin)) continue;
      lignes.push({ debut, fin, texte: dit });
    }
    return lignes.sort((a, b) => a.debut - b.debut);
  }

  function parseSousTitres(texte, format) {
    const f = String(format || '').toLowerCase();
    if (f === 'ass' || f === 'ssa') return parseASS(texte);
    if (f === 'vtt') return parseVTT(texte);
    if (/^﻿?WEBVTT/.test(texte)) return parseVTT(texte);
    if (/^\[events\]/im.test(texte)) return parseASS(texte);
    return [];
  }

  function lignesActives(lignes, t) {
    const actives = [];
    lignes.forEach((l, i) => {
      if (l.debut <= t && t < l.fin) actives.push(i);
    });
    return actives;
  }

  const api = { parseASS, parseVTT, parseSousTitres, lignesActives };
  racine.VocabSousTitres = api;
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
})(typeof globalThis !== 'undefined' ? globalThis : this);
