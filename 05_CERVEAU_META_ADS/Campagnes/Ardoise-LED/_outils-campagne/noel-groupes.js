// 28/11 (vidéos de Noël) : lire-groupes.js + poser-3-groupes.js + changer-groupe.js en un seul script, mais les boutons
// (« Modifier le groupe », Changer, Importer, carte du fichier, Enregistrer, Annuler) sont cliqués par événements DOM : le clic
// Playwright sur « Modifier le groupe » restait bloqué au défilement (section des groupes virtualisée, redessinée au scroll).
// page.__noel = { mode: 'lire' | 'poser', nom: '1.1 – Complète', adId: '120252135592390737',
//   avant: ['B001-1-complete-4x5.mp4', 'B001-1-complete.mp4'], apres: ['B001-1-complete-noel-4x5.mp4', 'B001-1-complete-noel.mp4'],
//   chemins: { 'B001-1-complete-noel-4x5.mp4': 'C:/…', … } }      // fichiers à importer s'ils ne sont pas dans la bibliothèque
// Groupes : 0 = Fils, In-stream (10 placements, 4:5) · 1 = Stories/Reels (7, 9:16) · 2 = Colonne de droite (2, 9:16). Ne publie rien.
async (page) => {
  const a = page.__noel; if (!a) return 'arguments manquants';
  const log = [a.nom];
  const PL = [10, 7, 2], DIM = ['720 × 900', '720 × 1280', '720 × 1280'];
  const norm = s => (s || '').replace(/\u200b/g, '').replace(/[\u00a0\u202f]/g, ' ');
  const dtxt = async () => norm(await page.evaluate(() => [...document.querySelectorAll('[role="dialog"]')].map(d => d.innerText).filter(t => t.replace(/\u200b/g, '').startsWith('Modification de')).pop() || ''));
  const haut = async () => ((await dtxt()).match(/Contenu multimédia\n([^\n]+)\n([^\n]+)/) || []).slice(1).join(' ');
  const nPl = async () => +(((await dtxt()).match(/Modification de (\d+) placements/) || [])[1] || 0);
  // clic DOM sur le dernier bouton du dernier dialogue ouvert (hors Notifications) dont le texte vaut `texte`
  const clicDlg = (texte) => page.evaluate((texte) => {
    const d = [...document.querySelectorAll('[role="dialog"]')].filter(x => !x.innerText.replace(/​/g, '').startsWith('Notifications') && x.getBoundingClientRect().width > 0).pop();
    if (!d) return 'pas de dialogue';
    const feuilles = [...d.querySelectorAll('span,div,a')].filter(e => e.children.length === 0 && e.textContent.replace(/\u200b/g, '').trim() === texte && e.getBoundingClientRect().width > 0);
    const f = feuilles.pop(); if (!f) return 'absent: ' + texte;
    const b = f.closest('[role=button],button,a,[tabindex]') || f;
    ['pointerdown', 'mousedown', 'pointerup', 'mouseup', 'click'].forEach(t => b.dispatchEvent(new MouseEvent(t, { bubbles: true })));
    return 'ok';
  }, texte);
  const ouvrirGroupe = (g) => page.evaluate(async (g) => {
    const sleep = ms => new Promise(r => setTimeout(r, ms));
    const box = [...document.querySelectorAll('div')].filter(e => e.scrollHeight > e.clientHeight + 200 && /auto|scroll/.test(getComputedStyle(e).overflowY) && e.getBoundingClientRect().left >= 455 && e.getBoundingClientRect().left < 520 && e.getBoundingClientRect().width > 400).sort((x, y) => y.scrollHeight - x.scrollHeight)[0];
    const lab = () => [...document.querySelectorAll('span,div')].filter(e => e.children.length === 0 && e.textContent.trim() === 'Fils, In-stream').find(e => e.getBoundingClientRect().width > 0);
    let t = lab();
    for (let y = 0; box && y <= box.scrollHeight && !t; y += 250) { box.scrollTop = y; await sleep(600); t = lab(); }
    if (!t) return 'groupes invisibles';
    t.scrollIntoView({ block: 'center' }); await sleep(1000);
    const btns = [...document.querySelectorAll('[data-surface$="pacer-item-button-edit"]')].filter(b => b.getBoundingClientRect().width > 0);
    if (btns.length !== 3) return 'boutons ' + btns.length;
    ['pointerdown', 'mousedown', 'pointerup', 'mouseup', 'click'].forEach(ty => btns[g].dispatchEvent(new MouseEvent(ty, { bubbles: true })));
    await sleep(2500);
    return 'ok';
  }, g);
  const fermerBrouillon = async () => { if (await page.getByText('Publier les éléments en brouillon', { exact: false }).count()) await page.getByRole('button', { name: 'Fermer', exact: true }).last().click({ force: true }).catch(() => {}); };
  const enTete = () => page.evaluate((nom) => [...document.querySelectorAll('span,div')].some(e => e.children.length === 0 && e.textContent.trim() === nom && (() => { const r = e.getBoundingClientRect(); return r.width > 0 && r.top < 45 && r.left > 460; })()), a.nom);

  // ouvre la pub (lien direct)
  if (!a.dejaOuverte) {
    page.once('dialog', d => d.accept().catch(() => {}));
    await page.goto(`https://adsmanager.facebook.com/adsmanager/manage/ads/edit/standalone?act=979626014755647&business_id=2121995444960358&selected_campaign_ids=120252135592370737&selected_ad_ids=${a.adId}&current_step=0`, { waitUntil: 'commit' }).catch(() => null);
    for (let i = 0; i < 100 && !await enTete(); i++) await page.waitForTimeout(500);
    if (!await enTete()) return 'STOP pas ouverte ' + a.nom;
    await page.waitForTimeout(5000);
  } else if (!await enTete()) return 'STOP pub non ouverte';

  for (let g = 0; g < 3; g++) {
    const r = await ouvrirGroupe(g);
    if (r !== 'ok') return log.concat(`STOP groupe ${g} : ${r}`);
    const n = await nPl(), h0 = await haut();
    if (n !== PL[g]) { await clicDlg('Annuler'); return log.concat(`STOP groupe ${g} : ${n} placements au lieu de ${PL[g]} (${h0})`); }
    const ancien = g === 0 ? a.avant[0] : a.avant[1], fichier = g === 0 ? a.apres[0] : a.apres[1];
    if (a.mode === 'lire') {
      log.push(`g${g}: ${n} pl. ${h0}`);
      await clicDlg('Annuler'); await page.waitForTimeout(1500); await fermerBrouillon();
      continue;
    }
    const dejaPose = h0.startsWith(fichier + ' ');
    if (!dejaPose) {
      if (!h0.startsWith(ancien + ' ')) { await clicDlg('Annuler'); return log.concat(`STOP groupe ${g} inattendu: ${h0}`); }
      const d = () => page.locator('[role="dialog"]').last();
      if (!await d().getByPlaceholder('Rechercher du contenu multimédia').count()) { await clicDlg('Changer'); await page.waitForTimeout(3000); }
      if (!await d().getByPlaceholder('Rechercher du contenu multimédia').count()) return log.concat(`STOP groupe ${g} : bibliothèque non ouverte`);
      const cartes = async () => [...new Set((norm(await page.evaluate(() => ([...document.querySelectorAll('[role="dialog"]')].pop()?.innerText || ''))).split('Rechercher du contenu multimédia')[1] || '').match(/B00\d-\d-[a-z0-9]+(-50|-noel)?(-4x5)?\.mp4/g) || [])];
      const chercher = async () => { const c = d().getByPlaceholder('Rechercher du contenu multimédia').first(); await c.focus(); await c.fill(fichier.replace('.mp4', '')); await page.waitForTimeout(3500); return cartes(); };
      let vus = await chercher();
      if (!vus.includes(fichier)) {
        const chemin = (a.chemins || {})[fichier];
        if (!chemin) return log.concat(`STOP groupe ${g} : ${fichier} absent de la bibliothèque, pas de chemin`);
        const url = 'https://adsmanager.facebook.com/__tdn_up/' + encodeURIComponent(fichier);
        await page.route(url, rt => rt.fulfill({ path: chemin, contentType: 'video/mp4' }));
        await page.evaluate(() => { window.__inp = null; if (!window.__origClick) { window.__origClick = HTMLInputElement.prototype.click; HTMLInputElement.prototype.click = function () { if (this.type === 'file') { window.__inp = this; return; } return window.__origClick.call(this); }; } });
        const ci = await clicDlg('Importer'); await page.waitForTimeout(1500);
        const taille = await page.evaluate(async ([url, nom]) => {
          if (!window.__inp) return 'champ non capté';
          const ifr = document.createElement('iframe'); ifr.style.display = 'none'; document.body.appendChild(ifr);
          const b = await (await ifr.contentWindow.fetch(url)).blob(); ifr.remove();
          const dt = new DataTransfer(); dt.items.add(new File([b], nom, { type: 'video/mp4' }));
          window.__inp.files = dt.files; window.__inp.dispatchEvent(new Event('input', { bubbles: true })); window.__inp.dispatchEvent(new Event('change', { bubbles: true }));
          return b.size;
        }, [url, fichier]);
        await page.unroute(url);
        let fini = false;
        for (let i = 0; i < 100 && !fini; i++) {
          await page.waitForTimeout(3000);
          fini = new RegExp(fichier.replace(/\./g, '\\.') + '\n720').test((norm(await page.evaluate(() => ([...document.querySelectorAll('[role="dialog"]')].pop()?.innerText || ''))).split('Rechercher du contenu multimédia')[1] || ''));
        }
        log.push(`import ${fichier} : bouton ${ci}, ${taille} octets, ${fini ? 'importé' : 'PAS FINI'}`);
        if (!fini) return log.concat('STOP import');
        vus = await chercher();
      }
      if (!vus.includes(fichier)) return log.concat(`STOP groupe ${g} cartes=` + JSON.stringify(vus));
      const cc = await page.evaluate((fichier) => {
        const d = [...document.querySelectorAll('[role="dialog"]')].pop();
        const f = [...d.querySelectorAll('span,div')].filter(e => e.children.length === 0 && e.textContent.trim() === fichier && e.getBoundingClientRect().width > 0).pop();
        if (!f) return 'carte absente';
        ['pointerdown', 'mousedown', 'pointerup', 'mouseup', 'click'].forEach(t => f.dispatchEvent(new MouseEvent(t, { bubbles: true })));
        return 'ok';
      }, fichier);
      await page.waitForTimeout(3000);
      if (cc !== 'ok') return log.concat(`STOP groupe ${g} : ${cc}`);
    }
    const h = await haut();
    if (!h.startsWith(fichier + ' ') || !h.includes(DIM[g])) return log.concat(`STOP groupe ${g} mauvais fichier: ${h}`);
    if (dejaPose) {   // 28/11 : déjà posé à un passage précédent, « Enregistrer » est grisé : on referme sans rien changer
      await clicDlg('Annuler'); await page.waitForTimeout(1500); await fermerBrouillon();
      log.push(`g${g} (${n} pl.): déjà ${h}`); continue;
    }
    const ce = await clicDlg('Enregistrer');
    for (let i = 0; i < 20; i++) { await page.waitForTimeout(1000); if (i >= 2 && !await dtxt()) break; }   // 28/11 : 2.1 (41 s) > 3,5 s
    if (await dtxt()) return log.concat(`STOP groupe ${g} : dialogue resté ouvert après Enregistrer (${ce})`);
    log.push(`g${g} (${n} pl.): ${h0.split(' ')[0]} -> ${h}`);
  }
  return log;
}
