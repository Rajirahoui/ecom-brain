async (page) => {
  // RYTHME META choisi par le user le 07/11/2026 vers 15h :
  //   50 pages par HEURE DE TRAVAIL, puis 10 min de PAUSE, et ainsi de suite, jour et nuit (pas de plafond par jour).
  //   Une « heure » commence a la 1re page qui suit une pause et dure 60 min ; au plus 50 pages dedans ; ensuite 10 min de pause.
  //   Les pages sont etalees : au plus 9 par lot (un lot = un passage du cron, toutes les 10 min) -> 9+9+9+9+9+5.
  // A charger APRES meta-check.js (lecture d'une page). Si ctx.__metaStatus est absent (navigateur relance), recharger les deux.
  // Appels :
  //   ctx.__metaStatus()      -> mode (heure-en-cours | pause | nouvelle-heure), pages restantes, taille du prochain lot
  //   ctx.__metaCheck(jobs)   -> lit les pages ; refuse si pause, si lot > 9 ou si l'heure n'a plus assez de pages ;
  //                              chaque resultat porte « suspect: true » si la page a un compteur > 0 (ou pas de compteur) mais 0 pub lue
  //   ctx.__metaTemoin()      -> lit le temoin trybullseyeblower.com (1 page, comptee dans l'heure)
  //   ctx.__metaBridage()     -> met Meta en pause 2 h (a appeler si le temoin est a 0 lue ET que ScrapeCreators voit ses pubs)
  const ctx = page.context();
  const CFG = { parHeure: 50, heureMs: 60 * 60000, pauseMs: 10 * 60000, maxParLot: 9, bridageMs: 2 * 3600000 };
  ctx.__metaCfg = CFG;
  ctx.__metaPace = [9000, 12000]; // 9 a 12 s entre deux pages (sinon meta-check.js retombe sur 25-45 s)
  if (typeof ctx.__metaCheck !== 'function') throw new Error('Charger meta-check.js avant meta-rythme.js');
  if (ctx.__metaCheck.__brut) ctx.__metaCheckOrig = ctx.__metaCheck;          // fonction de base fraichement chargee
  if (typeof ctx.__metaCheckOrig !== 'function') throw new Error('Fonction de base introuvable : recharger meta-check.js');
  const orig = ctx.__metaCheckOrig;                                             // jamais une enveloppe
  ctx.__metaLog = ctx.__metaLog || [];
  ctx.__metaCycle = ctx.__metaCycle || { debut: 0, pages: 0 };
  const fmt = (t) => new Date(t).toLocaleTimeString('fr-BE', { hour: '2-digit', minute: '2-digit' });
  const etat = (now) => {
    const c = ctx.__metaCycle;
    if (now < (ctx.__metaPauseUntil || 0)) return { mode: 'pause', raison: 'bridage', jusqua: ctx.__metaPauseUntil, reste: 0 };
    if (!c.debut || now >= c.debut + CFG.heureMs + CFG.pauseMs) return { mode: 'nouvelle-heure', reste: CFG.parHeure };
    if (now >= c.debut + CFG.heureMs) return { mode: 'pause', raison: '10 min apres une heure', jusqua: c.debut + CFG.heureMs + CFG.pauseMs, reste: 0 };
    return { mode: 'heure-en-cours', reste: Math.max(0, CFG.parHeure - c.pages), finHeure: c.debut + CFG.heureMs };
  };
  ctx.__metaStatus = () => {
    const now = Date.now(), e = etat(now), c = ctx.__metaCycle;
    return { mode: e.mode, raison: e.raison, jusqua: e.jusqua ? fmt(e.jusqua) : undefined, finHeure: e.finHeure ? fmt(e.finHeure) : undefined,
      debutHeure: c.debut ? fmt(c.debut) : null, pagesDeLHeure: e.mode === 'nouvelle-heure' ? 0 : c.pages, reste: e.reste,
      prochainLot: Math.min(CFG.maxParLot, e.reste), pages24h: ctx.__metaLog.filter(t => now - t < 864e5).length };
  };
  const ongletMeta = async () => {
    const premier = ctx.pages()[0];                                             // onglet 0 = celui du user : jamais
    if (!ctx.__metaPage || ctx.__metaPage.isClosed() || ctx.__metaPage === premier) {
      ctx.__metaPage = await ctx.newPage();
      const tt = ctx.pages().find(x => x !== ctx.__metaPage && x.url().includes('trendtrack'));
      if (tt) await tt.bringToFront();                                          // l'onglet Meta reste en arriere-plan
    }
  };
  const enveloppe = async (jobs) => {
    const now = Date.now(), e = etat(now);
    if (e.mode === 'pause') throw new Error('META EN PAUSE (' + e.raison + ') jusqu a ' + fmt(e.jusqua));
    const neuve = e.mode === 'nouvelle-heure';
    const reste = neuve ? CFG.parHeure : CFG.parHeure - ctx.__metaCycle.pages;
    if (jobs.length > CFG.maxParLot) throw new Error('LOT TROP GROS : ' + jobs.length + ' pages (max ' + CFG.maxParLot + ' par lot)');
    if (jobs.length > reste) throw new Error('HEURE PRESQUE PLEINE : il reste ' + reste + ' pages avant ' + fmt(ctx.__metaCycle.debut + CFG.heureMs));
    if (neuve) ctx.__metaCycle = { debut: now, pages: 0 };                     // l'heure ne demarre qu'avec un lot ACCEPTE
    await ongletMeta();
    ctx.__metaCycle.pages += jobs.length;                                       // compte AVANT de lire : un lot coupe en route reste compte
    jobs.forEach(() => ctx.__metaLog.push(now));
    ctx.__metaLog = ctx.__metaLog.filter(t => now - t < 864e5);
    const r = await orig(jobs);
    for (const x of r) x.suspect = !x.lues && (x.count === null || x.count >= 3); // 07/11 15h35 : un compteur a 1-2 est souvent approximatif (fausse alerte « cordless humidifier »)
    return r;
  };
  enveloppe.__rythme = true;
  ctx.__metaCheck = enveloppe;
  ctx.__metaTemoin = async () => (await enveloppe([{ q: 'trybullseyeblower.com', scroll: 1 }]))[0];
  ctx.__metaBridage = () => { ctx.__metaPauseUntil = Date.now() + CFG.bridageMs; return 'Meta en pause (bridage) jusqu a ' + fmt(ctx.__metaPauseUntil); };
  return JSON.stringify(ctx.__metaStatus());
}
