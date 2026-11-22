// Audit LECTURE SEULE n° 2 : pour chaque pub, lit « Destinations personnalisées », le nombre de
// « paramètres par défaut » encore actifs, la case « Publicités multi-annonceurs » et le bouton.
// Tâche de fond dans la page : résultats dans window.__audit2.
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
    window.__audit2 = { etat: 'en cours', pubs: [], erreurs: [] };
    (async () => {
      for (const nom of PUBS) {
        try {
          const f = await trouver(nom); if (!f) { window.__audit2.erreurs.push('introuvable ' + nom); continue; }
          f.scrollIntoView({ block: 'center' }); clic(f);
          const enTete = () => [...document.querySelectorAll('span,div')].some(e => e.children.length === 0 && e.textContent.trim() === nom && (() => { const r = e.getBoundingClientRect(); return r.width > 0 && r.top < 45 && r.left > 460; })());
          if (!await attendre(enTete)) { window.__audit2.erreurs.push('non ouverte ' + nom); continue; }
          await sleep(2000);
          const lab = [...document.querySelectorAll('span,div,h3')].find(e => e.children.length === 0 && e.textContent.trim() === 'Identité') || [...document.querySelectorAll('span,div,h3')].find(e => e.children.length === 0 && e.textContent.trim() === 'Nom de la publicité');
          const box = lab && scrollable(lab);
          const r = { nom, destinations: '?', defauts: '?', multi: '?', cta: '?' };
          for (const pos of [0, 0.15, 0.3, 0.45, 0.6, 0.75, 0.9, 1]) {
            if (box) box.scrollTop = box.scrollHeight * pos; await sleep(900);
            const dz = [...document.querySelectorAll('span,div,h4')].find(e => e.children.length === 0 && e.textContent.trim() === 'Destinations personnalisées');
            if (dz && r.destinations === '?') { let s = dz; for (let i = 0; i < 3 && s; i++) s = s.parentElement; const t = s.innerText.replace(/​/g, ''); r.destinations = (t.match(/(Désactivé[^\n]*|Activé[^\n]*)/g) || []).join(' ; '); }
            const badge = [...document.querySelectorAll('div,span,[role="button"]')].find(e => /^Examiner les paramètres par défaut\s*\d*$/.test((e.innerText || '').trim()) && e.children.length <= 4);
            if (badge && r.defauts === '?') r.defauts = badge.innerText.replace(/\s+/g, ' ').trim();
            const mc = [...document.querySelectorAll('input[type="checkbox"]')].find(e => { let s = e, l = ''; for (let k = 0; k < 8 && s && l.length < 5; k++) { s = s.parentElement; l = (s?.innerText || '').trim(); } return l.startsWith('Publicités multi-annonceurs'); });
            if (mc && r.multi === '?') r.multi = String(mc.checked);
            const cta = [...document.querySelectorAll('[role="combobox"]')].map(e => e.innerText.trim()).find(x => ['Acheter', 'Voir les détails', 'En savoir plus'].includes(x));
            if (cta && r.cta === '?') r.cta = cta;
          }
          if (box) box.scrollTop = 0;
          window.__audit2.pubs.push(r);
        } catch (e) { window.__audit2.erreurs.push(nom + ': ' + e.message); }
      }
      window.__audit2.etat = 'fini';
    })();
    return 'lancé';
  });
}
