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
const res = await f.evaluate(() => {
  const all = [];
  const walk = (root) => { for (const el of root.querySelectorAll('*')) { all.push(el); if (el.shadowRoot) walk(el.shadowRoot); } };
  walk(document);
  // repérer le conteneur d'un avis : élément dont le texte contient "Valise de transport à roulettes" et un bouton Supprimer, le plus petit possible
  const cand = all.filter(e => /Valise de transport à roulettes/.test(e.textContent || '') && /Supprimer/.test(e.textContent || ''));
  const small = cand.filter(e => !cand.some(o => o !== e && e.contains(o)));
  return small.map(e => {
    const icons = [...e.querySelectorAll('span[class*="Icon_"]')].filter(x => x.querySelector('svg path[d^="M5.2 18"]'));
    const judge = icons.filter(x => /colorJudgeme/.test(x.className)).length;
    const name = (e.querySelector('s-text') || {}).textContent || '';
    const uuid = ((e.innerHTML.match(/judgeme_review_uuid=([0-9a-f-]+)/) || [])[1]) || '';
    const txt = (e.textContent || '').replace(/\s+/g, ' ');
    const i = txt.indexOf('Il y a');
    return { name, note: judge, uuid, texte: txt.slice(i).replace(/ModifierSupprimer.*/, '') };
  });
});
return { n: res.length, res };
