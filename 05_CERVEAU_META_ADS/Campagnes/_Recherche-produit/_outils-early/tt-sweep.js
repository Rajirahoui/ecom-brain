async (page) => {
  // Injecte window.ttSweep dans l'onglet app.trendtrack.io (a relancer si l'onglet est recharge).
  // Usage ensuite (browser_evaluate, avec filename pour sauver l'export) :
  //   () => ttSweep({sp:{minProducts:1, maxProducts:10}, lo:10, hi:100000, since:'2026-11-05T19:18'})
  // sp = searchParams en plus des valeurs par defaut ; lo/hi = tranche d'ads (decoupee seule si > 1150 boutiques) ;
  // since (optionnel) = ne garder que indexed_at > since (balayage delta) ; body (optionnel) = champs du body (ex. {tab:'weekly-gems'}).
  // Sortie = {rows:[{d,acs,a,t,h,p,cur,cc,ix,best:[{t,pub,pr}]}], calls, lus, sature} -> format attendu par ftrend3.py / ftrend4.py.
  await page.evaluate(() => {
    window.ttSweep = async (cfg) => {
      const W = '2e2c00c6-4ff6-4c01-8e59-5c2a0b6c495c';
      const DEF = { tab: null, viewed: 'all', shopifyPlus: 'all', brandtracker: 'all', orderBy: 'relevance', sortBy: 'relevance', order: 'desc' };
      let calls = 0, lus = 0; const sature = []; const rows = {};
      const sleep = (ms) => new Promise(r => setTimeout(r, ms));
      // garde-fou (06/11 11h35) : plafond d'appels (cfg.maxCalls, defaut 1500) -- l'onglet top-scaling s'etait emballe 30 min
      const maxCalls = cfg.maxCalls || 1500;
      const call = async (sp) => {
        if (calls >= maxCalls) { sature.push('PLAFOND ' + maxCalls + ' appels'); return { websites: [], totalCount: 0 }; }
        calls++;
        const body = Object.assign({ searchParams: Object.assign({}, DEF, cfg.sp || {}, sp), tab: 'websites', skipCount: false, workspaceId: W }, cfg.body || {});
        for (let k = 0; k < 3; k++) {
          // 08/11 11h10 : delai de 20 s par requete. Une requete TT sans reponse a fige le delta n°38 (et tout le serveur MCP) 30 min.
          const ac = new AbortController(); const to = setTimeout(() => ac.abort(), 20000);
          try {
            const r = await fetch('/api/shops/trending', { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify(body), signal: ac.signal });
            if (r.status === 401 || r.status === 403) throw new Error('DECONNECTE ' + r.status);
            if (r.ok) { const jj = await r.json(); clearTimeout(to); window.__ttProgres = { calls, lus, t: new Date().toISOString().slice(11, 19) }; return jj; }
          } catch (e) { if (String(e).includes('DECONNECTE')) { clearTimeout(to); throw e; } }
          clearTimeout(to);
          await sleep(2000);
        }
        return { websites: [], totalCount: 0 };
      };
      const keep = (ws) => {
        for (const x of ws) {
          lus++;
          if (cfg.since && !((x.indexed_at || '') > cfg.since)) continue;
          const d = (x.domain || '').toLowerCase();
          rows[d] = {
            d, acs: x.ads_country_stats || {}, a: +x.fb_ad_number || 0, t: +x.total_ads || 0, h: x.ads_historic || {},
            p: +x.products_number || 0, cur: x.default_currency, cc: x.country_code, ix: x.indexed_at,
            best: (x.best_sellers_object || []).map(b => ({ t: b.title, pub: (b.shopify_published_at || '').slice(0, 10), pr: b.price, u: b.product_url }))
          };
        }
      };
      const range = async (lo, hi) => {
        const j = await call({ minAds: lo, maxAds: hi, page: 1 });
        const tot = j.totalCount || 0;
        if (tot > 1150 && hi > lo) {
          const mid = hi >= 100000 ? lo * 2 : Math.floor((lo + hi) / 2);
          await range(lo, mid); await range(mid + 1, hi); return;
        }
        if (tot > 1150) sature.push(lo + '-' + hi + ':' + tot);
        keep(j.websites || []);
        const n = Math.min(40, Math.ceil(tot / 30));
        for (let p = 2; p <= n; p++) { const jj = await call({ minAds: lo, maxAds: hi, page: p }); keep(jj.websites || []); await sleep(200); }
      };
      await range(cfg.lo || 10, cfg.hi || 100000);
      return JSON.stringify({ rows: Object.values(rows), calls, lus, sature });
    };
  });
  return 'ttSweep injecte';
}
