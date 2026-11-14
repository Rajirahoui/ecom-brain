async (page) => {
  // AIDE « UNE PAGE À LA FOIS » (14/11/2026). À charger APRÈS tt-helpers.js, après chaque redémarrage du navigateur :
  //   browser_run_code_unsafe avec filename = ce fichier.
  // Usage : async (page) => await page.context().__ttPage('<clé>', '<niche TT ou null>', {filtres}, '<tri>')
  //   - 1 recherche (1 page de 48) par appel ; le curseur de la page suivante est gardé dans ctx.__ttCur['<clé>'].
  //   - garde-fous : rien n'est envoyé si un RATE_LIMITED est en cours (ctx.__ttUntil) ou si la dernière
  //     recherche date de moins de 4 min (ctx.__ttLast) — une recherche envoyée pendant un blocage le prolonge.
  //   - le résultat est enregistré dans C:/Users/redle/.claude/early-travail/tt-site-courant.json
  //     (puis : python -I tt-site-tri.py voir / ajouter, dans early-travail).
  const ctx = page.context();
  ctx.__ttPage = async (cle, niche, extra, sortField) => {
    const h = () => new Date().toLocaleTimeString('fr-FR');
    if (ctx.__ttUntil && Date.now() < ctx.__ttUntil) return { attente: 'bloqué jusqu à ' + new Date(ctx.__ttUntil).toLocaleTimeString('fr-FR'), heure: h() };
    if (ctx.__ttLast && Date.now() - ctx.__ttLast < 4 * 60000) return { attente: 'dernière recherche il y a ' + Math.round((Date.now() - ctx.__ttLast) / 1000) + ' s (min 240 s)', heure: h() };
    const tt = ctx.pages().find(x => x.url().includes('app.trendtrack.io'));
    if (!tt) return { erreur: 'aucun onglet TrendTrack : recharger tt-helpers.js' };
    ctx.__ttCur = ctx.__ttCur || {};
    if (ctx.__ttCur[cle] === null) return { fin: 'plus de page pour ' + cle, heure: h() };
    const f = Object.assign({}, ctx.__ttNiche(niche), extra);
    const body = { workspaceId: '2e2c00c6-4ff6-4c01-8e59-5c2a0b6c495c', filters: f, sort: { field: sortField, direction: 'desc' }, limit: 48 };
    if (ctx.__ttCur[cle]) body.cursor = ctx.__ttCur[cle];
    ctx.__ttLast = Date.now();
    const r = await tt.evaluate(async (b) => { const x = await fetch('/api/v1/explorer/websites/search', { method: 'POST', headers: { 'content-type': 'application/json', 'x-trendtrack-workspace-slug': 'w-hamais-workspace-q1g5X66' }, body: JSON.stringify(b) }); return x.json(); }, body);
    if (!r || !r.items) { const s = JSON.stringify(r); const m = /retryAfterSeconds\\?":(\d+)/.exec(s); if (m) ctx.__ttUntil = Date.now() + (+m[1] + 90) * 1000; return { heure: h(), err: s.slice(0, 200) }; }
    ctx.__ttCur[cle] = (r.pagination && r.pagination.nextCursor) || null;
    const rows = r.items.map(x => { const s = x.metaAdsSeries || []; const w = s.find(k => (k.value || 0) >= 3); const b = (x.bestSellingProducts || [])[0] || {};
      return { d: x.domain, a: x.activeAds, tot: x.totalAds, p: x.productsCount, cr: (x.createdAt || '').slice(0, 10), w1: w ? w.date : null, v: x.monthlyVisits, cur: x.defaultCurrency, cc: x.countryCode, lg: x.language, courbe: x.activeAdsCurve, t: b.title || '', pr: b.price != null ? b.price : (b.priceUsd != null ? b.priceUsd : null), u: b.url || b.productUrl || null }; });
    const dl = tt.waitForEvent('download', { timeout: 20000 });
    await tt.evaluate((s) => { const a = document.createElement('a'); a.href = URL.createObjectURL(new Blob([s], { type: 'application/json' })); a.download = 'tt.json'; document.body.appendChild(a); a.click(); a.remove(); }, JSON.stringify({ filtres: f, total: r.total && r.total.value, rows }));
    const d = await dl; let fichier = 'C:/Users/redle/.claude/early-travail/tt-site-courant.json';
    try { await d.saveAs(fichier); } catch (e) { fichier = 'C:/Users/redle/.claude/early-travail/tt-site-' + Date.now() + '.json'; await d.saveAs(fichier); } // 14/11 : EPERM ponctuel sur le fichier courant -> copier ensuite le fichier de secours sur tt-site-courant.json
    return { heure: h(), total: r.total && r.total.value, n: rows.length, suite: !!ctx.__ttCur[cle], fichier };
  };
  return 'aide __ttPage prête';
}
