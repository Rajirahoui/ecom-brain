// Duplique rapidement l'élément ouvert dans l'éditeur (pub ou ensemble de pubs) dans son parent,
// en DÉCOCHANT toute recommandation proposée (Contenu publicitaire Advantage+, etc.).
// Retourne l'arbre de la campagne et l'id sélectionné après duplication.
async (page) => {
  await page.getByRole('button', { name: 'Menu d’actions' }).first().click({ timeout: 8000 });
  await page.waitForTimeout(1000);
  await page.getByRole('menuitem', { name: /Dupliquer rapidement/ }).first().click({ timeout: 8000 });
  await page.waitForTimeout(2500);
  const log = [];
  const d = page.locator('[role="dialog"]', { hasText: /Dupliquer/ }).last();
  if (await d.count()) {
    const cbs = d.locator('input[type="checkbox"]');
    const n = await cbs.count();
    for (let i = 0; i < n; i++) {
      if (await cbs.nth(i).isChecked()) { await cbs.nth(i).click({ force: true }); await page.waitForTimeout(400); }
    }
    for (let i = 0; i < n; i++) if (await cbs.nth(i).isChecked()) return 'STOP: case encore cochée';
    log.push('cases décochées: ' + n);
    await d.getByRole('button', { name: 'Dupliquer', exact: true }).click({ timeout: 8000 });
    await page.waitForTimeout(4500);
  } else log.push('pas de dialogue');
  const arbre = await page.evaluate(() => { const a = [...document.querySelectorAll('div')].find(e => e.innerText && e.innerText.startsWith('CBO – Testing – Ardoise lumineuse\nB00')); return a ? a.innerText.split('\nOuvrir')[0] : null; });
  const u = new URL(page.url());
  return { log, arbre, adset: u.searchParams.get('selected_adset_ids'), ad: u.searchParams.get('selected_ad_ids') };
}
