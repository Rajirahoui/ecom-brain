async (page) => {
  // 10/11/2026 : TrendTrack v3. L'ancienne route POST /api/shops/trending repond 401 (abandonnee par le site),
  // l'appli utilise POST /api/v1/explorer/websites/search (cookies de la page + en-tete x-trendtrack-workspace-slug,
  // pagination par curseur, 48 boutiques par page). Ce fichier REMPLACE tt-sweep.js : il injecte window.ttSweep
  // avec la meme signature et le meme format de sortie, pour que lire-courbe.py, accel.py, panier.py, coach-tri.py... marchent.
  // Usage (browser_evaluate, avec filename pour sauver l'export) :
  //   () => ttSweep({sp:{minProducts:1, maxProducts:10, languages:['fr'], currencies:['EUR'], minDate:'2026-08-01', maxDate:'2026-10-31',
  //                      minBestSellerPrice:20, maxBestSellerPrice:80}, lo:10, hi:100000, maxCalls:300, sort:'activeAds'})
  // Filtres v3 verifies le 10/11 : minProductsCount/maxProductsCount, createdAfter/createdBefore (ISO), languages, currencies,
  // minActiveAds/maxActiveAds, minBestSellerPrice/maxBestSellerPrice. cfg.f = filtres v3 bruts ajoutes tels quels.
  // ⚠️ Plus de champ indexed_at en v3 : cfg.since (balayage delta) est IMPOSSIBLE -> erreur explicite.
  // Sortie = {rows:[{d,acs,a,t,h,p,cur,cc,ix,cr,lang,l30,g30,best:[{t,pub,pr,u}]}], calls, lus, sature}.
  await page.evaluate(() => {
    window.ttSweep = async (cfg) => {
      cfg = cfg || {};
      if (cfg.since) throw new Error('SINCE IMPOSSIBLE EN V3 (plus de indexed_at)');
      const W = '2e2c00c6-4ff6-4c01-8e59-5c2a0b6c495c', SLUG = 'w-hamais-workspace-q1g5X66';
      let calls = 0, lus = 0; const sature = []; const rows = {};
      const sleep = (ms) => new Promise(r => setTimeout(r, ms));
      const maxCalls = cfg.maxCalls || 1500;
      const sp = cfg.sp || {};
      const iso = (d, fin) => d ? (String(d).length <= 10 ? d + (fin ? 'T23:59:59.999Z' : 'T00:00:00.000Z') : d) : undefined;
      const arr = (v) => v == null ? undefined : (Array.isArray(v) ? v : String(v).split(',').map(s => s.trim()).filter(Boolean));
      const base = {};
      if (sp.minProducts != null) base.minProductsCount = sp.minProducts;
      if (sp.maxProducts != null) base.maxProductsCount = sp.maxProducts;
      if (sp.minDate) base.createdAfter = iso(sp.minDate, false);
      if (sp.maxDate) base.createdBefore = iso(sp.maxDate, true);
      if (sp.languages) base.languages = arr(sp.languages);
      if (sp.currencies) base.currencies = arr(sp.currencies);
      if (sp.minBestSellerPrice != null) base.minBestSellerPrice = sp.minBestSellerPrice;
      if (sp.maxBestSellerPrice != null) base.maxBestSellerPrice = sp.maxBestSellerPrice;
      Object.assign(base, cfg.f || {});
      const sort = { field: cfg.sort || 'activeAds', direction: cfg.dir || 'desc' };
      const call = async (filters, cursor) => {
        if (calls >= maxCalls) { sature.push('PLAFOND ' + maxCalls + ' appels'); return { items: [], total: { value: 0 }, pagination: {} }; }
        calls++;
        const body = { workspaceId: W, filters, sort, limit: 48 };
        if (cursor) body.cursor = cursor;
        for (let k = 0; k < 3; k++) {
          // delai de 20 s par requete (une requete TT sans reponse avait fige le serveur MCP 30 min le 08/11)
          const ac = new AbortController(); const to = setTimeout(() => ac.abort(), 20000);
          try {
            const r = await fetch('/api/v1/explorer/websites/search', { method: 'POST', headers: { 'content-type': 'application/json', 'x-trendtrack-workspace-slug': SLUG }, body: JSON.stringify(body), signal: ac.signal });
            if (r.status === 401 || r.status === 403) throw new Error('DECONNECTE ' + r.status);
            if (r.ok) { const jj = await r.json(); clearTimeout(to); window.__ttProgres = { calls, lus, t: new Date().toISOString().slice(11, 19) }; return jj; }
          } catch (e) { if (String(e).includes('DECONNECTE')) { clearTimeout(to); throw e; } }
          clearTimeout(to);
          await sleep(2000);
        }
        return { items: [], total: { value: 0 }, pagination: {} };
      };
      const keep = (ws) => {
        for (const x of ws) {
          lus++;
          const d = (x.domain || '').toLowerCase(); if (!d) continue;
          const acs = {}; for (const c of (x.adsCountryStats || [])) acs[c.countryCode] = c.count;
          const h = {}; for (const s of (x.metaAdsSeries || [])) h[s.date] = s.value;
          rows[d] = {
            d, acs, a: +x.activeAds || 0, t: +x.totalAds || 0, h, p: +x.productsCount || 0, cur: x.defaultCurrency, cc: x.countryCode,
            ix: null, cr: (x.createdAt || '').slice(0, 10), lang: x.language, l30: x.adsLaunched30d, g30: x.metaAdsGrowth30d,
            best: (x.bestSellingProducts || []).map(b => ({ t: b.title, pub: (b.publishedAt || '').slice(0, 10), pr: b.price, u: b.productUrl }))
          };
        }
      };
      const CAP = 1900; // 40 pages x 48
      const range = async (lo, hi) => {
        const f = Object.assign({}, base, { minActiveAds: lo }); if (hi < 100000) f.maxActiveAds = hi;
        let j = await call(f, null);
        const tot = (j.total && j.total.value) || 0;
        if (tot > CAP && hi > lo) {
          const mid = hi >= 100000 ? lo * 2 : Math.floor((lo + hi) / 2);
          await range(lo, mid); await range(mid + 1, hi); return;
        }
        if (tot > CAP) sature.push(lo + '-' + hi + ':' + tot);
        keep(j.items || []);
        let p = 1;
        while (j.pagination && j.pagination.hasMore && j.pagination.nextCursor && p < 40) {
          await sleep(200);
          j = await call(f, j.pagination.nextCursor); keep(j.items || []); p++;
        }
      };
      await range(cfg.lo || 10, cfg.hi || 100000);
      return JSON.stringify({ rows: Object.values(rows), calls, lus, sature });
    };
  });
  return 'ttSweep v3 injecte';
}
