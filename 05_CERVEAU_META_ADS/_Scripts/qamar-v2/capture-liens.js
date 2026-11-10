// À coller dans l'outil browser_run_code_unsafe du serveur playwright-meta (session learn.qamar-ecom.com connectée).
// Relève, pour chaque slug, le lien HLS Mux que la page charge d'elle-même (+ la durée si DUREE = true).
// ⚠️ Les liens expirent ~15 min après le relevé : par lots de 10, puis `python -P worker.py dl liens.json` AUSSITÔT.
// Sauvegarde : browser_evaluate(() => window.__fresh, filename=".playwright-mcp/liens.json"), puis déplacer le fichier hors du vault.
async (page) => {
  const slugs = [/* "1-la-strategie-de-recherche-produit", ... */];
  const DUREE = false;
  const out = [];
  for (const slug of slugs) {
    const rec = { slug };
    for (let a = 0; a < 2 && !rec.m3u8; a++) {
      try {
        const wait = page.waitForResponse(r => /stream\.mux\.com\/.+\.m3u8\?token=/.test(r.url()), { timeout: 20000 });
        await page.goto('https://learn.qamar-ecom.com/video/' + slug, { waitUntil: 'domcontentloaded' });
        rec.m3u8 = (await wait).url();
        if (DUREE) {
          await page.waitForFunction(() => { const v = document.querySelector('video'); return v && isFinite(v.duration) && v.duration > 0; }, null, { timeout: 15000 });
          rec.duration = Math.round(await page.evaluate(() => document.querySelector('video').duration));
        }
      } catch (e) { rec.err = String(e).slice(0, 120); }
    }
    out.push(rec); await page.waitForTimeout(800);
  }
  await page.evaluate(d => { window.__fresh = d; }, out);
  return out.map(r => r.slug + ' ' + (r.m3u8 ? 'OK' : 'KO')).join(' | ');
}
