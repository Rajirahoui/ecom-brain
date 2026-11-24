// TEST « +7 feutres une fois » (24/11). Onglet de test, pixels et statistiques bloqués (aucun évènement Meta/Shopify).
// page.__theme = id du thème à tester (préversion). Lit les prix des 3 paliers sans et avec l'option,
// puis ajoute le palier page.__palier (0, 1, 2 ; défaut 2) + option ; page.__garder = true laisse le panier rempli et lit le panier. Vide le panier à la fin.
// Attendu après correction : avec option 43,90 / 63,90 / 83,90 ; panier = 2 x 7 feutres + 1 x 14 feutres, 83,90 €.
async (page) => {
  const theme = page.__theme, PALIER = page.__palier === undefined ? 2 : page.__palier, GARDER = !!page.__garder;
  const bloque = /facebook\.(net|com)|monorail|web-pixels|wpm@|\/api\/collect|analytics|tiktok|google|doubleclick|clarity|hotjar/;
  await page.route('**/*', r => bloque.test(r.request().url()) ? r.abort() : r.continue());
  const base = 'https://tildane.com';
  await page.goto(base + '/cart', { waitUntil: 'domcontentloaded' });
  await page.evaluate(() => fetch('/cart/clear.js', { method: 'POST' }));
  await page.goto(`${base}/products/ardoise-lumineuse-led?preview_theme_id=${theme}`, { waitUntil: 'domcontentloaded' });
  await page.waitForSelector('[data-tdn-palier-prix]', { timeout: 30000 });
  await page.waitForTimeout(1500);
  const vu = await page.evaluate(() => (window.Shopify && Shopify.theme) ? Shopify.theme.id + ' ' + Shopify.theme.role : '?');
  if (!String(vu).startsWith(String(theme))) return 'STOP la préversion rend un autre thème : ' + vu;
  const lirePrix = () => page.evaluate(() => [...document.querySelectorAll('.tdn-palier')].map(l =>
    l.querySelector('[data-tdn-palier-prix]').textContent.replace(/\s/g, ' ') + ' (barré ' + l.querySelector('[data-tdn-palier-barre]').textContent.replace(/\s/g, ' ') + ')'));
  const sans = await lirePrix();
  const option = page.locator('[data-tdn-ajout]');
  await option.evaluate(e => { e.checked = true; e.dispatchEvent(new Event('change', { bubbles: true })); });
  const avec = await lirePrix();
  const titre = await page.evaluate(() => document.querySelector('[data-tdn-prix]').textContent.replace(/\s/g, ' '));
  await page.evaluate((k) => { const r = document.querySelectorAll('input[name="tdn-palier"]')[k]; r.checked = true; r.dispatchEvent(new Event('change', { bubbles: true })); }, PALIER);
  const form = await page.evaluate(() => { const f = document.getElementById('tdn-achat'); return { id: f.querySelector('[name=id]').value, qte: f.querySelector('[name=quantity]').value, plus: f.dataset.tdnPlus || '', base: f.dataset.tdnBase || '' }; });
  await page.locator('#tdn-achat [type=submit]').first().click({ force: true });
  let cart = null;
  for (let i = 0; i < 30; i++) {
    await page.waitForTimeout(1000);
    cart = await page.evaluate(() => fetch('/cart.js').then(r => r.json()));
    const ard = cart.items.filter(x => /feutres/.test(x.variant_title || '')).reduce((s, x) => s + x.quantity, 0);
    if (ard >= PALIER + 1 && i >= 4) break;
  }
  const panier = cart.items.map(x => `${x.quantity} x ${x.product_title.slice(0, 20)} | ${x.variant_title || '-'} | ${(x.final_line_price / 100).toFixed(2)}`);
  const total = (cart.total_price / 100).toFixed(2);
  if (!GARDER) await page.evaluate(() => fetch('/cart/clear.js', { method: 'POST' }));
  await page.unrouteAll({ behavior: 'ignoreErrors' });
  return { theme: vu, titre, sans, avec, form, panier, total };
}
