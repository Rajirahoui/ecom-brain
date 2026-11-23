// Sur la pub ouverte : coupe les améliorations IA rallumées (« Contenu multimédia flexible »…) puis relit la vidéo des 3 groupes.
// page.__fils = { nom: '2.1 – Complète', fichier: 'B002-1-complete-50-4x5.mp4', original: 'B002-1-complete-50.mp4' }
// (extrait de fils-4x5.js, étapes 5-6, 23/11)
async (page) => {
  const a = page.__fils;
  if (!a) return 'arguments manquants';
  const log = [a.nom];
  const norm = s => (s || '').replace(/​/g, '').replace(/[  ]/g, ' ');
  const dlgTxt = () => page.evaluate(() => [...document.querySelectorAll('[role="dialog"]')].map(d => d.innerText.replace(/​/g, '').replace(/[  ]/g, ' ')).filter(t => t.startsWith('Modification de')).pop() || '');
  const enTete = () => page.evaluate((nom) => [...document.querySelectorAll('span,div')].some(e => e.children.length === 0 && e.textContent.trim() === nom && (() => { const r = e.getBoundingClientRect(); return r.width > 0 && r.top < 45 && r.left > 460; })()), a.nom);
  // fait défiler le formulaire jusqu'aux 3 groupes de placements (la section n'est rendue qu'à l'écran)
  const montrer = () => page.evaluate(async () => {
    const sleep = ms => new Promise(r => setTimeout(r, ms));
    const box = [...document.querySelectorAll('div')].filter(e => e.scrollHeight > e.clientHeight + 200 && /auto|scroll/.test(getComputedStyle(e).overflowY) && e.getBoundingClientRect().left >= 455 && e.getBoundingClientRect().left < 520 && e.getBoundingClientRect().width > 400).sort((x, y) => y.scrollHeight - x.scrollHeight)[0];
    const lab = () => [...document.querySelectorAll('span,div')].filter(e => e.children.length === 0 && e.textContent.trim() === 'Fils, In-stream').find(e => { const r = e.getBoundingClientRect(); return r.width > 0 && r.top > 60 && r.top < innerHeight - 160; });
    let l = lab(); if (l) return true;
    for (let y = 0; box && y <= box.scrollHeight; y += 250) { box.scrollTop = y; await sleep(600); const t = [...document.querySelectorAll('span,div')].filter(e => e.children.length === 0 && e.textContent.trim() === 'Fils, In-stream').find(e => e.getBoundingClientRect().width > 0); if (t) { t.scrollIntoView({ block: 'center' }); await sleep(800); return true; } }
    return false;
  });
  const cliquerGroupe = async (g) => {
    if (!await montrer()) throw new Error('groupes invisibles');
    await page.getByRole('button', { name: 'Modifier le groupe', exact: true }).locator('visible=true').nth(g).click({ timeout: 8000, force: true });
    await page.waitForTimeout(2500);
  };
  const panneau = () => page.evaluate(() => { const p = [...document.querySelectorAll('div')].filter(e => e.innerText && e.innerText.startsWith('Examiner les paramètres par défaut\nCes paramètres')).map(e => e.innerText.replace(/​/g, '').replace(/[  ]/g, ' ').split('\n').slice(2).filter(x => x.trim() && x !== 'Modifier').join(' / ')); return p.slice(-1)[0] || null; });
  const lirePanneau = async () => {
    let p = await panneau();
    if (p === null) { await page.getByText('Examiner les paramètres par défaut', { exact: true }).first().click({ timeout: 8000, force: true }).catch(() => {}); await page.waitForTimeout(2000); p = await panneau(); }
    return p;
  };
  // relit la vidéo des 3 groupes et conclut
  const relire = async (p) => {
    const groupes = [];
    for (let g = 0; g < 3; g++) {
      await cliquerGroupe(g);
      const t = await dlgTxt();
      groupes.push((t.match(/Contenu multimédia\n([^\n]+)\n([^\n]+)/) || []).slice(1).join(' '));
      await page.locator('[role="dialog"]').last().getByRole('button', { name: 'Annuler', exact: true }).last().click({ timeout: 8000, force: true });
      await page.waitForTimeout(1500);
      if (await page.getByText('Publier les éléments en brouillon', { exact: false }).count()) await page.getByRole('button', { name: 'Fermer', exact: true }).last().click();
    }
    const ok = groupes[0].startsWith(a.fichier) && groupes[0].includes('720 × 900') && groupes[1].startsWith(a.original + ' 720 × 1280') && groupes[2].startsWith(a.original + ' 720 × 1280') && p === 'Configuration du contenu publicitaire / Informations de l’App Store';
    return ['défauts: ' + p, 'groupes: ' + groupes.join(' || '), ok ? 'OK' : 'A VERIFIER'];
  };

  if (!await enTete()) return 'STOP pub non ouverte';
  // 5. couper les améliorations rallumées
  let p = await lirePanneau();
  if (p && p.includes('Améliorations du contenu publicitaire Advantage+')) {
    await page.evaluate(() => {
      const ps = [...document.querySelectorAll('div')].filter(e => e.innerText && e.innerText.startsWith('Examiner les paramètres par défaut\nCes paramètres'));
      const pn = ps[ps.length - 1];
      const lab = [...pn.querySelectorAll('span,div')].find(e => e.children.length === 0 && e.textContent.trim() === 'Améliorations du contenu publicitaire Advantage+');
      let s = lab; for (let i = 0; i < 5 && s; i++) { s = s.parentElement; const b = [...s.querySelectorAll('[role="button"],a,button')].find(x => x.textContent.trim() === 'Modifier'); if (b) { b.click(); return; } }
    });
    await page.waitForTimeout(2500);
    for (let k = 0; k < 10; k++) {
      const conf = page.getByRole('button', { name: 'Désactiver', exact: true });
      if (await conf.count()) { await conf.last().click({ timeout: 8000, force: true }); await page.waitForTimeout(1000); continue; }
      const on = await page.evaluate(() => { const dd = [...document.querySelectorAll('[role="dialog"]')].filter(x => !x.innerText.startsWith('Notifications')).pop(); if (!dd) return null; return [...dd.querySelectorAll('input[type="checkbox"],[role="switch"]')].map((c, i) => { let s = c, l = ''; for (let q = 0; q < 8 && s && l.length < 5; q++) { s = s.parentElement; l = (s?.innerText || '').trim(); } return [l.split('\n')[0], c.getAttribute('aria-checked') ?? String(c.checked), i]; }).filter(x => x[1] === 'true'); });
      if (on === null) return log.concat('STOP dialogue améliorations absent');
      if (!on.length) break;
      log.push('coupe: ' + on[0][0]);
      await page.locator('[role="dialog"]').last().locator('input[type="checkbox"],[role="switch"]').nth(on[0][2]).click({ force: true, timeout: 8000 });
      await page.waitForTimeout(1200);
    }
    await page.locator('[role="dialog"]').last().getByRole('button', { name: /^(Enregistrer|Terminé)$/ }).last().click({ timeout: 8000, force: true });
    await page.waitForTimeout(2500);
    p = await panneau();
  }
  // 6. relire la vidéo de chaque groupe
  return log.concat(await relire(p));
}
