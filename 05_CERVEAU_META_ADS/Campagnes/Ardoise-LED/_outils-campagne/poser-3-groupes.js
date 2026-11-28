// Sur la pub ouverte : pose la vidéo des 3 groupes de placements (0 = Fils en 4:5, 1 = Stories/Reels et 2 = Colonne de droite en 9:16),
// fichiers déjà dans la bibliothèque. Vérifie l'ancien fichier de chaque groupe avant de changer. Ne publie rien.
// page.__pose = { nom: '2.2 – Hook 2', avant: ['B002-2-hook2-4x5.mp4', 'B002-2-hook2.mp4'], apres: ['B002-2-hook2-50-4x5.mp4', 'B002-2-hook2-50.mp4'] }
async (page) => {
  const a = page.__pose; if (!a) return 'arguments manquants';
  const log = [a.nom];
  const F = { timeout: 8000, force: true };
  const dtxt = () => page.evaluate(() => ([...document.querySelectorAll('[role="dialog"]')].pop()?.innerText || '').replace(/\u200b/g, '').replace(/[\u00a0\u202f]/g, ' '));
  const haut = async () => ((await dtxt()).match(/Contenu multimédia\n([^\n]+)\n([^\n]+)/) || []).slice(1).join(' ');
  const d = () => page.locator('[role="dialog"]').last();
  const enTete = await page.evaluate((nom) => [...document.querySelectorAll('span,div')].some(e => e.children.length === 0 && e.textContent.trim() === nom && (() => { const r = e.getBoundingClientRect(); return r.width > 0 && r.top < 45 && r.left > 460; })()), a.nom);
  if (!enTete) return 'STOP pub non ouverte';
  for (let g = 0; g < 3; g++) {
    const fichier = g === 0 ? a.apres[0] : a.apres[1], ancien = g === 0 ? a.avant[0] : a.avant[1];
    const ok = await page.evaluate(async () => {
      const sleep = ms => new Promise(r => setTimeout(r, ms));
      const box = [...document.querySelectorAll('div')].filter(e => e.scrollHeight > e.clientHeight + 200 && /auto|scroll/.test(getComputedStyle(e).overflowY) && e.getBoundingClientRect().left >= 455 && e.getBoundingClientRect().left < 520 && e.getBoundingClientRect().width > 400).sort((x, y) => y.scrollHeight - x.scrollHeight)[0];
      for (let y = 0; box && y <= box.scrollHeight; y += 250) { box.scrollTop = y; await sleep(600); const t = [...document.querySelectorAll('span,div')].filter(e => e.children.length === 0 && e.textContent.trim() === 'Fils, In-stream').find(e => e.getBoundingClientRect().width > 0); if (t) { t.scrollIntoView({ block: 'center' }); await sleep(800); return true; } }
      return false;
    });
    if (!ok) return log.concat('STOP groupes invisibles');
    await page.getByRole('button', { name: 'Modifier le groupe', exact: true }).locator('visible=true').nth(g).click(F);
    await page.waitForTimeout(2500);
    const h0 = await haut();
    if (!h0.startsWith(ancien + ' ') && !h0.startsWith(fichier + ' ')) return log.concat(`STOP groupe ${g} inattendu: ${h0}`);
    if (!h0.startsWith(fichier + ' ')) {
      await d().getByText('Changer', { exact: true }).first().click(F);
      await page.waitForTimeout(3000);
      const champ = d().getByPlaceholder('Rechercher du contenu multimédia').first();
      await champ.focus(); await champ.fill(fichier.replace('.mp4', ''));
      await page.waitForTimeout(3500);
      const cartes = [...new Set(((await dtxt()).split('Rechercher du contenu multimédia')[1] || '').match(/B00\d-\d-[a-z0-9]+(-50|-noel)?(-4x5)?\.mp4/g) || [])];
      if (!cartes.includes(fichier)) return log.concat(`STOP groupe ${g} cartes=` + JSON.stringify(cartes));
      await d().getByText(fichier, { exact: true }).last().click(F);
      await page.waitForTimeout(3000);
    }
    const h = await haut();
    if (!h.startsWith(fichier + ' ') || !h.includes(g === 0 ? '720 × 900' : '720 × 1280')) return log.concat(`STOP groupe ${g} mauvais fichier: ${h}`);
    await d().getByRole('button', { name: 'Enregistrer', exact: true }).last().click(F);
    await page.waitForTimeout(3500);
    const reste = await page.evaluate(() => [...document.querySelectorAll('[role="dialog"]')].map(x => x.innerText.replace(/\u200b/g, '').slice(0, 80)).filter(x => !x.startsWith('Notifications')));
    if (reste.length) return log.concat(`STOP groupe ${g} dialogue resté: ` + JSON.stringify(reste));
    log.push(`groupe ${g}: ${h0.split(' ')[0]} -> ${h}`);
  }
  return log;
}
