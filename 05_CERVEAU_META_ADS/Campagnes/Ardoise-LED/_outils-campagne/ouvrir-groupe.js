// Sur la pub ouverte dans l'éditeur : ouvre « Modifier le groupe » du groupe de placements n° page.__groupe (0 = Fils, 1 = Stories/Reels, 2 = Colonne de droite)
// et renvoie le texte du dialogue (fichier posé). N'enregistre rien.
async (page) => {
  const g = page.__groupe || 0;
  const ok = await page.evaluate(async () => {
    const sleep = ms => new Promise(r => setTimeout(r, ms));
    const box = [...document.querySelectorAll('div')].filter(e => e.scrollHeight > e.clientHeight + 200 && /auto|scroll/.test(getComputedStyle(e).overflowY) && e.getBoundingClientRect().left >= 455 && e.getBoundingClientRect().left < 520 && e.getBoundingClientRect().width > 400).sort((x, y) => y.scrollHeight - x.scrollHeight)[0];
    for (let y = 0; box && y <= box.scrollHeight; y += 250) { box.scrollTop = y; await sleep(600); const t = [...document.querySelectorAll('span,div')].filter(e => e.children.length === 0 && e.textContent.trim() === 'Fils, In-stream').find(e => e.getBoundingClientRect().width > 0); if (t) { t.scrollIntoView({ block: 'center' }); await sleep(800); return true; } }
    return false;
  });
  if (!ok) return 'groupes invisibles';
  await page.getByRole('button', { name: 'Modifier le groupe', exact: true }).locator('visible=true').nth(g).click({ timeout: 8000, force: true });
  await page.waitForTimeout(2500);
  return await page.evaluate(() => [...document.querySelectorAll('[role="dialog"]')].map(d => d.innerText.replace(/\u200b/g, '').replace(/[\u00a0\u202f]/g, ' ')).filter(t => t.startsWith('Modification de')).pop() || '');
}
