await page.goto('https://admin.shopify.com/store/lechatofficiel-2/apps/aliexpress-review-importer/extensions/aliexpress_review_importer/reviews', { waitUntil: 'domcontentloaded', timeout: 60000 });
let f = null;
for (let i = 0; i < 40 && !f; i++) {
  await page.waitForTimeout(1000);
  for (const fr of page.frames()) { try { const t = await fr.evaluate(() => document.body ? document.body.innerText : ''); if (/Exporter les avis|Export reviews/.test(t)) { f = fr; break; } } catch (e) {} }
}
if (!f) return 'pas de frame';
const log = [];
await page.waitForTimeout(3000);
await f.getByText(/^(Import reviews|Importer des avis)$/).first().click();
await page.waitForTimeout(3000);
let choisi = false;
for (let essai = 0; essai < 3 && !choisi; essai++) {
  const inp = f.locator('s-text-field[placeholder*="ID"] input').first();
  await inp.click(); await page.keyboard.press('Meta+A'); await page.keyboard.press('Backspace');
  await page.keyboard.type('15845480759636', { delay: 60 });
  try { await f.getByText(/Valise de transport à roulettes pour chat/).first().waitFor({ timeout: 12000 }); await f.getByText(/Valise de transport à roulettes pour chat/).first().click(); choisi = true; } catch (e) { await page.waitForTimeout(2000); }
}
log.push('produit: ' + choisi);
if (!choisi) return log;
await page.waitForTimeout(2500);
const radio = f.getByRole('radio', { name: /Entrer l'URL/i });
await radio.check({ force: true });
await page.waitForTimeout(2000);
log.push('radio URL coché: ' + await radio.isChecked());
await f.locator('s-text-field[placeholder*="Collez votre URL"] input, s-text-field[label*="URL du produit"] input').first().click();
await page.keyboard.type('https://fr.aliexpress.com/item/1005007635558390.html', { delay: 10 });
await page.waitForTimeout(3000);
const tb = f.getByRole('textbox');
const nTb = await tb.count();
const tbs = [];
for (let i = 0; i < nTb; i++) tbs.push(await tb.nth(i).evaluate(e => (e.placeholder || '') + ' | val=' + e.value + ' | aria=' + (e.getAttribute('aria-label') || '')));
log.push('textboxes: ' + JSON.stringify(tbs));

const urlVal = await f.locator('s-text-field[placeholder*="Collez votre URL"] input').first().evaluate(e => e.value);
const prodVal = await f.locator('s-text-field[placeholder*="ID"] input').first().evaluate(e => e.value);
if (urlVal !== 'https://fr.aliexpress.com/item/1005007635558390.html' || prodVal !== 'Valise de transport à roulettes pour chat' || !(await f.getByRole('radio', { name: /Entrer l'URL/i }).isChecked())) return { log, stop: 'verification KO', urlVal, prodVal };
const btn = f.getByRole('button', { name: /^Importer des avis$/ }).last();
log.push('bouton actif: ' + await btn.isEnabled());
await btn.click();
await page.waitForTimeout(8000);
await page.screenshot({ path: 'c3apres.png' });
const t = await f.evaluate(() => document.body.innerText);
return { log, apres: t.slice(0, 1200) };
