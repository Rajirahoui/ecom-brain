async (page) => {
  // Prepare la lecture de la Bibliothèque Meta par CHARGEMENT NORMAL de la page (jamais d'appel forge),
  // dans l'onglet Meta laisse en ARRIERE-PLAN, page chargee EN ENTIER (aucun blocage : Meta le prend pour un bloqueur de pubs).
  // A charger une fois par session (browser_run_code_unsafe avec filename). Ensuite, appel court :
  //   async (page) => JSON.stringify(await page.context().__metaCheck([{q:'baxtertail.com'}, {q:'x.com', max:'J90'}]))
  // Champs d'une demande : q, status ('active' | 'inactive'), country ('ALL' | 'FR'), exact (expression exacte),
  //   max ('J90' | 'J30' | 'AAAA-MM-JJ' : pubs diffusees avant cette date), scroll (defaut 2).
  const ctx = page.context();
  const day = (n) => new Date(Date.now() - n * 864e5).toISOString().slice(0, 10);
  ctx.__metaCheck = async (jobs) => {
    let p = ctx.__metaPage;
    if (!p || p.isClosed()) {
      const exist = ctx.pages().find(x => x.url().includes('facebook.com/ads/library') && !x.url().includes('/ads/library/api'));
      p = exist || await ctx.newPage();
      // PLUS DE BLOCAGE des images / videos / polices (06/11 00h30) : Meta le prend pour un bloqueur de pubs
      // (fenetre « Désactivez le bloqueur de publicités » vue par le user). La page se charge en entier, comme a la main.
      ctx.__metaPage = p;
      // seulement si on vient d'ouvrir un onglet : on rend la main a TrendTrack (sinon on ne touche pas au premier plan)
      if (!exist) { const front = ctx.pages().find(x => x !== p && x.url().includes('trendtrack')); if (front) await front.bringToFront(); }
    }
    const J30 = day(30), J90 = day(90), out = [];
    for (const j of jobs) {
      const max = j.max === 'J90' ? J90 : j.max === 'J30' ? J30 : j.max;
      const q = j.exact ? '"' + j.q + '"' : j.q;
      const url = 'https://www.facebook.com/ads/library/?active_status=' + (j.status || 'active') + '&ad_type=all&country=' + (j.country || 'ALL')
        + '&media_type=all&search_type=' + (j.exact ? 'keyword_exact_phrase' : 'keyword_unordered') + '&q=' + encodeURIComponent(q)
        + (max || j.min ? '&start_date[min]=' + (j.min === 'J90' ? J90 : (j.min || '2016-01-01')) + '&start_date[max]=' + (max || '') : '');
      const texts = [];
      const h = async (r) => { try { if (r.url().includes('/api/graphql') || r.request().resourceType() === 'document') texts.push(await r.text()); } catch (e) {} };
      p.on('response', h);
      const t0 = Date.now();
      try { await p.goto(url, { waitUntil: 'domcontentloaded', timeout: 45000 }); } catch (e) {}
      const rnd = (a, b) => a + Math.floor(Math.random() * (b - a));
      await p.waitForTimeout(rnd(4000, 7000)); // le temps de « lire » le haut de la page
      // defilement par petits pas, comme une personne qui fait defiler la liste (chaque pas peut charger les pubs suivantes)
      for (let i = 0; i < (j.scroll ?? 2); i++) {
        for (let k = 0; k < 3; k++) { try { await p.mouse.wheel(0, rnd(500, 900)); } catch (e) {} await p.waitForTimeout(rnd(900, 1800)); }
        try { await p.evaluate(() => window.scrollTo(0, document.body.scrollHeight)); } catch (e) {}
        await p.waitForTimeout(rnd(2500, 4500));
      }
      p.off('response', h);
      const all = texts.join('\n');
      const counts = [...all.matchAll(/"search_results_connection":\{"count":(\d+)/g)].map(m => +m[1]);
      const ads = {};
      const parts = all.split('"ad_archive_id":"');
      for (let i = 1; i < parts.length; i++) {
        const id = parts[i].slice(0, parts[i].indexOf('"')); const c = parts[i].slice(0, 15000);
        const sd = (c.match(/"start_date":(\d+)/) || [])[1];
        const lu = ((c.match(/"link_url":"([^"]*)"/) || [])[1] || '').replace(/\\\//g, '/');
        const pn = (c.match(/"page_name":"([^"]*)"/) || [])[1] || '';
        if (sd && !ads[id]) ads[id] = { sd: new Date(+sd * 1000).toISOString().slice(0, 10), lu: lu.split('?')[0].replace(/^https?:\/\/(www\.)?/, '').slice(0, 70), pn };
      }
      const L = Object.values(ads).sort((a, b) => a.sd < b.sd ? -1 : 1);
      const top = (k) => { const m = {}; L.forEach(a => { m[a[k]] = (m[a[k]] || 0) + 1; }); return Object.entries(m).sort((a, b) => b[1] - a[1]).slice(0, 4).map(([x, n]) => n + '× ' + x).join(' | '); };
      out.push({ q: j.q + (j.status === 'inactive' ? ' [inactives]' : '') + (j.country && j.country !== 'ALL' ? ' [' + j.country + ']' : '') + (max ? ' [avant ' + max + ']' : ''),
        count: counts.length ? Math.max(...counts) : null, lues: L.length,
        plusAncienne: L[0] ? L[0].sd : null, avantJ30: L.filter(a => a.sd < J30).length, avantJ90: L.filter(a => a.sd < J90).length,
        dates: L.slice(0, 3).map(a => a.sd).join(','), liens: top('lu'), pages: top('pn'), s: Math.round((Date.now() - t0) / 1000),
        // 06/11 14h : resume par DOMAINE (decouverte Early native : quels sites ont des pubs lancees dans la fenetre)
        doms: (() => { const m = {}; L.forEach(a => { const d = (a.lu.split('/')[0] || '').toLowerCase(); if (!d) return; const o = m[d] || (m[d] = { n: 0, old: a.sd, pn: a.pn }); o.n++; if (a.sd < o.old) o.old = a.sd; }); return Object.entries(m).sort((a, b) => b[1].n - a[1].n).slice(0, 25).map(([d, o]) => o.n + ' ' + d + ' (' + o.old + ', ' + o.pn.slice(0, 18) + ')'); })() });
      // rythme entre deux pages : ctx.__metaPace = [min, max] en ms (defaut = rythme HUMAIN du 06/11 00h50 : 25 a 45 s).
      // Test du user le 06/11 07h30 : retour au rythme « un peu moins » du 05/11 22h20 -> ctx.__metaPace = [9000, 12000],
      // 10 pages par lot, ~3 min entre deux lots. SI BLOCAGE (temoin 46 / 0 lue) : consigne du user (06/11 07h47) =
      // ARRET de Meta pendant 2 h, puis reprise au rythme HUMAIN (ctx.__metaPace = null : 25-45 s, 8 pages, ~10 min entre lots).
      const pace = ctx.__metaPace || [25000, 45000];
      if (j !== jobs[jobs.length - 1]) await p.waitForTimeout(rnd(pace[0], pace[1]));
    }
    return out;
  };
  ctx.__metaCheck.__brut = true; // marque la fonction de base : meta-rythme.js l'enveloppe sans jamais s'envelopper lui-meme
  return 'metaCheck pret (J-30 = ' + day(30) + ', J-90 = ' + day(90) + ')';
}
