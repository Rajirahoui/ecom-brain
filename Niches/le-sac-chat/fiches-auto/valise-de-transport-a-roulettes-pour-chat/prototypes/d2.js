await page.goto('https://admin.shopify.com/store/lechatofficiel-2/apps/aliexpress-review-importer/extensions/aliexpress_review_importer/reviews', { waitUntil: 'domcontentloaded', timeout: 60000 });
let f = null;
for (let i = 0; i < 40 && !f; i++) {
  await page.waitForTimeout(1000);
  for (const fr of page.frames()) { try { const t = await fr.evaluate(() => document.body ? document.body.innerText : ''); if (/Exporter les avis|Export reviews/.test(t)) { f = fr; break; } } catch (e) {} }
}
if (!f) return 'pas de frame';
await page.waitForTimeout(3000);
await f.getByRole('button', { name: 'Rechercher et filtrer' }).click();
await page.waitForTimeout(1500);
await f.locator('s-search-field input, s-text-field input').first().click(); await page.keyboard.type('Valise', { delay: 50 });
await page.waitForTimeout(6000);
const noms = ['Noëlle Marechal', 'Naudet Dumas', 'Agilberte Cordier', 'Charlaine Leclercq', 'Léopoldine Rolland', 'Fortuné Aubry'];
const log = [];
for (const nom of noms) {
  const rows = f.locator('s-grid', { hasText: nom }).filter({ hasText: 'Valise de transport à roulettes' });
  if (await rows.count() !== 1) { log.push(nom + ' : ' + (await rows.count()) + ' ligne(s), sauté'); continue; }
  await rows.first().getByRole('button', { name: /Supprimer|Delete/ }).click();
  await page.waitForTimeout(2000);
  await f.getByRole('button', { name: "Supprimer l'avis" }).last().click();
  await page.waitForTimeout(4000);
  log.push(nom + ' : ' + ((await f.locator('s-grid', { hasText: nom }).count()) === 0 ? 'supprimé' : 'ENCORE LÀ'));
}
const restants = await f.locator('s-grid', { hasText: 'Valise de transport à roulettes' }).evaluateAll(els => els.map(e => (e.querySelector('s-text') || {}).textContent));
return { log, restants: restants.length, noms: restants };
