// Monde isolé, dans chaque cadre : garde les pistes captées par capture.js, les remet au panneau,
// et envoie la position de la vidéo toutes les 250 ms tant qu'elle change.
(function () {
  'use strict';
  let derniere = null;
  let dernierT = -1;

  function envoyer(msg) {
    try {
      chrome.runtime.sendMessage(msg).catch(() => {});
    } catch (e) {
      // extension rechargée : ce script est orphelin, on se tait
    }
  }

  window.addEventListener('message', (e) => {
    const d = e.data;
    if (e.source !== window || !d || d.source !== 'vocab-series' || d.type !== 'pistes') return;
    derniere = { guid: d.guid, pistes: d.pistes };
    envoyer({ type: 'pistes-changees', guid: d.guid });
  });

  chrome.runtime.onMessage.addListener((msg, _expediteur, repondre) => {
    if (!msg) return;
    if (msg.type === 'donne-pistes' && derniere) {
      repondre(derniere);
    } else if (msg.type === 'donne-temps') {
      // Vidéo en pause : aucun « temps » n'est envoyé, le panneau demande donc la position.
      const v = videoPrincipale();
      if (v) repondre(v.currentTime);
    }
  });

  function videoPrincipale() {
    // La plus longue : une pub éventuelle joue dans un autre élément, plus court.
    let meilleure = null;
    for (const v of document.querySelectorAll('video')) {
      if (!meilleure || (v.duration || 0) > (meilleure.duration || 0)) meilleure = v;
    }
    return meilleure;
  }

  setInterval(() => {
    const v = videoPrincipale();
    if (!v || v.currentTime === dernierT) return;
    dernierT = v.currentTime;
    envoyer({ type: 'temps', t: dernierT });
  }, 250);
})();
