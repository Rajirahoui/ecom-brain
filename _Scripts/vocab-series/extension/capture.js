// Monde MAIN de la page Crunchyroll : lit au passage la réponse « play » que le lecteur reçoit déjà,
// et en transmet les pistes de sous-titres à content.js. Aucune requête en plus vers Crunchyroll.
(function () {
  'use strict';
  const { guidDePlay, extrairePistes } = globalThis.VocabPlayback;

  function signaler(url, json) {
    const guid = guidDePlay(url);
    const pistes = extrairePistes(json);
    if (guid && pistes) window.postMessage({ source: 'vocab-series', type: 'pistes', guid, pistes }, '*');
  }

  function urlDe(ressource) {
    if (typeof ressource === 'string') return ressource;
    if (ressource && typeof ressource.url === 'string') return ressource.url;
    return String(ressource);
  }

  const fetchOrigine = window.fetch;
  window.fetch = function (...args) {
    const reponse = fetchOrigine.apply(this, args);
    try {
      const url = urlDe(args[0]);
      if (guidDePlay(url)) {
        reponse.then((r) => r.clone().json()).then((json) => signaler(url, json)).catch(() => {});
      }
    } catch (e) {
      // ne jamais casser le lecteur
    }
    return reponse;
  };

  const ouvrir = XMLHttpRequest.prototype.open;
  XMLHttpRequest.prototype.open = function (methode, url, ...reste) {
    this.__vocabUrl = String(url);
    return ouvrir.call(this, methode, url, ...reste);
  };
  const envoyer = XMLHttpRequest.prototype.send;
  XMLHttpRequest.prototype.send = function (...args) {
    if (guidDePlay(this.__vocabUrl)) {
      this.addEventListener('load', () => {
        try {
          const json = this.responseType === 'json' ? this.response : JSON.parse(this.responseText);
          signaler(this.responseURL || this.__vocabUrl, json);
        } catch (e) {
          // réponse non JSON : on ignore
        }
      });
    }
    return envoyer.apply(this, args);
  };
})();
