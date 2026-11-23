// LECTURE SEULE : ouvre la pub page.__ouvrir dans l'éditeur (lien direct page.__adId), relit la vidéo des 3 groupes de placements (Annuler à chaque fois).
async (page) => {
  const nom = page.__ouvrir, id = page.__adId;
  page.once('dialog', d => d.accept().catch(() => {}));
  await page.goto(`https://adsmanager.facebook.com/adsmanager/manage/ads/edit/standalone?act=979626014755647&business_id=2121995444960358&selected_campaign_ids=120252135592370737&selected_ad_ids=${id}&current_step=0`, { waitUntil: 'commit' }).catch(() => null);
  const enTete = () => page.evaluate((nom) => [...document.querySelectorAll('span,div')].some(e => e.children.length === 0 && e.textContent.trim() === nom && (() => { const r = e.getBoundingClientRect(); return r.width > 0 && r.top < 45 && r.left > 460; })()), nom);
  for (let i = 0; i < 100 && !await enTete(); i++) await page.waitForTimeout(500);
  if (!await enTete()) return 'STOP pas ouverte ' + nom;
  await page.waitForTimeout(3000);
  const out = [nom];
  for (let g = 0; g < 3; g++) {
    await page.evaluate(async () => {
      const sleep = ms => new Promise(r => setTimeout(r, ms));
      const box = [...document.querySelectorAll('div')].filter(e => e.scrollHeight > e.clientHeight + 200 && /auto|scroll/.test(getComputedStyle(e).overflowY) && e.getBoundingClientRect().left >= 455 && e.getBoundingClientRect().left < 520 && e.getBoundingClientRect().width > 400).sort((x, y) => y.scrollHeight - x.scrollHeight)[0];
      for (let y = 0; box && y <= box.scrollHeight; y += 250) { box.scrollTop = y; await sleep(600); const t = [...document.querySelectorAll('span,div')].filter(e => e.children.length === 0 && e.textContent.trim() === 'Fils, In-stream').find(e => e.getBoundingClientRect().width > 0); if (t) { t.scrollIntoView({ block: 'center' }); await sleep(800); return; } }
    });
    await page.getByRole('button', { name: 'Modifier le groupe', exact: true }).locator('visible=true').nth(g).click({ timeout: 8000, force: true });
    await page.waitForTimeout(2500);
    const t = await page.evaluate(() => [...document.querySelectorAll('[role="dialog"]')].map(d => d.innerText.replace(/\u200b/g, '').replace(/[\u00a0\u202f]/g, ' ')).filter(t => t.startsWith('Modification de')).pop() || '');
    out.push(`g${g}: ` + ((t.match(/Modification de (\d+) placements/) || [])[1] || '?') + ' pl. ' + (t.match(/Contenu multimédia\n([^\n]+)\n([^\n]+)/) || []).slice(1).join(' '));
    await page.locator('[role="dialog"]').last().getByRole('button', { name: 'Annuler', exact: true }).last().click({ timeout: 8000, force: true });
    await page.waitForTimeout(1500);
    if (await page.getByText('Publier les éléments en brouillon', { exact: false }).count()) await page.getByRole('button', { name: 'Fermer', exact: true }).last().click({ force: true });
  }
  return out;
}
