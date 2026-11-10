// Lit la réponse que le lecteur Crunchyroll reçoit de son appel « play » : l'épisode et ses pistes de sous-titres.
// Script classique : chargé tel quel par Chrome, et par require() dans les tests.
(function (racine) {
  'use strict';

  const RE_PLAY = /\/(?:playback\/)?v\d+\/([A-Za-z0-9]+)\/[a-z]+\/[a-z]+\/play(?:[?#]|$)/;

  function guidDePlay(url) {
    if (typeof url !== 'string') return null;
    const m = RE_PLAY.exec(url);
    return m ? m[1] : null;
  }

  function entrees(carte) {
    if (Array.isArray(carte)) return carte.map((p) => [p && (p.language || p.locale), p]);
    if (carte && typeof carte === 'object') return Object.entries(carte);
    return [];
  }

  // Toutes les pistes, sous-titres ET sous-titres CC : sur un épisode doublé, la piste « subtitles »
  // anglaise ne contient que les panneaux du décor, et le dialogue est dans « captions ».
  function extrairePistes(json) {
    if (!json || typeof json !== 'object') return null;
    const pistes = [];
    for (const source of ['subtitles', 'captions']) {
      for (const [langue, p] of entrees(json[source])) {
        if (!langue || !p || typeof p.url !== 'string' || !p.url) continue;
        pistes.push({ langue, format: p.format || '', url: p.url, source });
      }
    }
    return pistes.length ? pistes : null;
  }

  function pistesAnglaises(pistes) {
    const anglaises = (pistes || []).filter((p) => /^en\b/i.test(p.langue));
    return [...anglaises.filter((p) => p.langue === 'en-US'), ...anglaises.filter((p) => p.langue !== 'en-US')];
  }

  // candidats : [{piste, lignes}] une fois les fichiers téléchargés. Le dialogue complet a le plus de lignes.
  function meilleurePiste(candidats) {
    let meilleur = null;
    for (const c of candidats) {
      if (c.lignes.length && (!meilleur || c.lignes.length > meilleur.lignes.length)) meilleur = c;
    }
    return meilleur;
  }

  const api = { guidDePlay, extrairePistes, pistesAnglaises, meilleurePiste };
  racine.VocabPlayback = api;
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
})(typeof globalThis !== 'undefined' ? globalThis : this);
