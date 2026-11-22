async (page) => {
  const A = __ARG__;
  const rnd = (a, b) => a + Math.floor(Math.random() * (b - a));
  const dump = { ssr: [], graphql: [] };
  const h = async (r) => { try {
    if (r.url().includes('/api/graphql')) { const t = await r.text(); if (t.includes('ad_archive_id')) dump.graphql.push(t); }
    else if (r.request().resourceType() === 'document') { const t = await r.text(); if (t.includes('ad_archive_id')) dump.ssr.push(t); }
  } catch (e) {} };
  page.on('response', h);
  try { await page.goto(A.url, { waitUntil: 'domcontentloaded', timeout: 60000 }); } catch (e) {}
  await page.waitForTimeout(rnd(5000, 7000));
  const ids = () => new Set((dump.ssr.join('') + dump.graphql.join('')).match(/"ad_archive_id":"\d+"/g) || []).size;
  let avant = -1, stable = 0, tours = 0;
  for (; tours < (A.tours || 40) && stable < 3; tours++) {
    for (let k = 0; k < 3; k++) { await page.evaluate((y) => window.scrollBy(0, y), rnd(600, 1000)); await page.waitForTimeout(rnd(700, 1400)); }
    await page.evaluate(() => window.scrollTo(0, document.body.scrollHeight));
    await page.waitForTimeout(rnd(2500, 4000));
    const n = ids(); if (n === avant) stable++; else stable = 0; avant = n;
  }
  page.off('response', h);
  const all = dump.ssr.join('') + dump.graphql.join('');
  const counts = [...all.matchAll(/"search_results_connection":\{"count":(\d+)/g)].map(m => +m[1]);
  dump.meta = { url: A.url, tours, ids: ids(), count: counts.length ? Math.max(...counts) : null,
    ecran: (await page.evaluate(() => document.body.innerText)).slice(0, 400) };
  return JSON.stringify(dump);
}
