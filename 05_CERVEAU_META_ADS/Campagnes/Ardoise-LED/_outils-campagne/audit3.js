// Audit LECTURE SEULE n° 3 : pour chaque pub, ouvre le panneau « Examiner les paramètres par défaut »
// (colonne d'aperçu, sans rien modifier) et relève les réglages automatiques encore actifs.
// Tâche de fond dans la page : résultats dans window.__audit3.
async (page) => {
  return await page.evaluate(() => {
    const H = { 1: [2, 3], 2: [2, 3], 3: [1, 2], 4: [2, 3], 5: [1, 3], 6: [2, 3], 7: [1, 3], 8: [1, 2] };
    const PUBS = [];
    for (let n = 1; n <= 8; n++) PUBS.push(`${n}.1 – Complète`, `${n}.2 – Hook ${H[n][0]}`, `${n}.3 – Hook ${H[n][1]}`);
    const sleep = ms => new Promise(r => setTimeout(r, ms));
    const clic = el => ['pointerdown', 'mousedown', 'pointerup', 'mouseup', 'click'].forEach(t => el.dispatchEvent(new MouseEvent(t, { bubbles: true })));
    const scrollable = el => { let s = el; while (s && !(s.scrollHeight > s.clientHeight + 50 && /auto|scroll/.test(getComputedStyle(s).overflowY))) s = s.parentElement; return s; };
    const gauche = e => { const r = e.getBoundingClientRect(); return r.width > 0 && r.left > 90 && r.left < 460; };
    const feuilles = () => [...document.querySelectorAll('span,div')].filter(e => e.children.length === 0 && gauche(e));
    const feuille = name => feuilles().find(e => e.textContent.trim() === name);
    async function trouver(name) {
      let f = feuille(name); if (f) return f;
      const any = feuilles().find(e => /^(B00\d – |\d\.\d – )/.test(e.textContent.trim()));
      const box = any && scrollable(any); if (!box) return null;
      for (let y = 0; y <= box.scrollHeight + 200; y += 200) { box.scrollTop = y; await sleep(400); f = feuille(name); if (f) return f; }
      return null;
    }
    async function attendre(fn, ms = 15000) { const t0 = Date.now(); while (Date.now() - t0 < ms) { const v = fn(); if (v) return v; await sleep(300); } return null; }
    const panneau = () => [...document.querySelectorAll('div')].filter(e => e.innerText && e.innerText.startsWith('Examiner les paramètres par défaut\nCes paramètres')).map(e => e.innerText.replace(/​/g, '').split('\n').slice(2).filter(x => x.trim() && x !== 'Modifier').join(' / ')).slice(-1)[0];
    window.__audit3 = { etat: 'en cours', pubs: [], erreurs: [] };
    (async () => {
      for (const nom of PUBS) {
        try {
          const f = await trouver(nom); if (!f) { window.__audit3.erreurs.push('introuvable ' + nom); continue; }
          f.scrollIntoView({ block: 'center' }); clic(f);
          const enTete = () => [...document.querySelectorAll('span,div')].some(e => e.children.length === 0 && e.textContent.trim() === nom && (() => { const r = e.getBoundingClientRect(); return r.width > 0 && r.top < 45 && r.left > 460; })());
          if (!await attendre(enTete)) { window.__audit3.erreurs.push('non ouverte ' + nom); continue; }
          await sleep(2000);
          let p = panneau();
          if (!p) {
            const b = [...document.querySelectorAll('span,div')].find(e => e.children.length === 0 && e.textContent.trim() === 'Examiner les paramètres par défaut');
            if (b) { clic(b); p = await attendre(panneau, 6000); }
          }
          window.__audit3.pubs.push({ nom, defauts: p || '?' });
        } catch (e) { window.__audit3.erreurs.push(nom + ': ' + e.message); }
      }
      window.__audit3.etat = 'fini';
    })();
    return 'lancé';
  });
}
