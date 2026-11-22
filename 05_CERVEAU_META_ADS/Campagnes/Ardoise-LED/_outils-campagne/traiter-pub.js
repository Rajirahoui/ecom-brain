// Traite UNE pub copiée d'un ensemble : l'ouvre depuis l'arbre, la renomme, remplace sa vidéo,
// coupe les améliorations IA, puis relit le fichier vidéo réellement posé.
// Arguments : page.__tdn = { ensembleId, ensemble: 'B002 – Vidéo – Calme', avant: '1.1 – Complète',
//                            nom: '2.1 – Complète', video: 'B002-1-complete.mp4' }
async (page) => {
  const a = page.__tdn;
  if (!a) return 'arguments manquants';
  const log = [];
  // 1. ouvrir la pub depuis l'arbre (groupe qui suit le nom de l'ensemble)
  const clic = await page.evaluate(({ ensemble, avant }) => {
    const arbre = [...document.querySelectorAll('div')].find(e => e.innerText && e.innerText.startsWith('CBO – Testing – Ardoise lumineuse\nB00'));
    if (!arbre) return 'pas d’arbre';
    const feuilles = [...arbre.querySelectorAll('span,div')].filter(e => e.children.length === 0 && e.textContent.trim() && !['Dupliquer', 'Menu d’actions'].includes(e.textContent.trim()));
    const i = feuilles.findIndex(e => e.textContent.trim() === ensemble);
    if (i < 0) return 'ensemble introuvable';
    const suite = feuilles.slice(i + 1); const fin = suite.findIndex(e => /^B00\d – /.test(e.textContent.trim())); const cible = (fin < 0 ? suite : suite.slice(0, fin)).find(e => e.textContent.trim() === avant);
    if (!cible) return 'pub introuvable';
    cible.scrollIntoView({ block: 'center' });
    ['pointerdown', 'mousedown', 'pointerup', 'mouseup', 'click'].forEach(t => cible.dispatchEvent(new MouseEvent(t, { bubbles: true })));
    return 'ok';
  }, a);
  if (clic !== 'ok') return 'STOP ' + clic;
  await page.waitForTimeout(3500);
  const u = new URL(page.url());
  if (u.searchParams.get('selected_adset_ids') !== a.ensembleId || !u.pathname.includes('/ads/')) return 'STOP mauvaise pub ouverte: ' + u.pathname + ' adset=' + u.searchParams.get('selected_adset_ids');
  const champ = page.locator('input[placeholder*="nom de votre publicité"]').first();
  if ((await champ.inputValue()) !== a.avant) return 'STOP nom inattendu: ' + await champ.inputValue();
  // 2. renommer
  await page.evaluate(() => {
    const el = [...document.querySelectorAll('span,div,h3')].find(e => e.children.length === 0 && e.textContent.trim() === 'Nom de la publicité');
    let s = el; while (s && !(s.scrollHeight > s.clientHeight + 50 && getComputedStyle(s).overflowY.match(/auto|scroll/))) s = s.parentElement;
    if (s) s.scrollTop = 0;
  });
  await page.waitForTimeout(600);
  await champ.click({ timeout: 8000 });
  await page.keyboard.press('Control+A');
  await page.keyboard.type(a.nom, { delay: 15 });
  await page.keyboard.press('Tab');
  await page.waitForTimeout(1200);
  log.push('nom=' + await champ.inputValue());
  // 3. remplacer la vidéo
  const sup = page.getByRole('button', { name: 'Supprimer le contenu multimédia' }).first();
  await sup.evaluate(e => e.scrollIntoView({ block: 'center' }));
  await sup.click({ timeout: 8000 });
  await page.waitForTimeout(1500);
  await page.getByRole('button', { name: 'Ajouter du contenu' }).first().click({ timeout: 8000 });
  await page.waitForTimeout(1000);
  await page.getByRole('menuitem', { name: 'Ajouter une vidéo' }).first().click({ timeout: 8000 });
  await page.waitForTimeout(2500);
  await page.getByPlaceholder('Rechercher du contenu multimédia').first().click({ timeout: 8000 });
  await page.keyboard.type(a.video.replace('.mp4', ''), { delay: 30 });
  await page.waitForTimeout(2500);
  const cartes = await page.evaluate(() => { const o = []; document.querySelectorAll('div,span').forEach(e => { if (e.children.length === 0 && /^B00\d-\d-/.test(e.textContent.trim())) o.push(e.textContent.trim()); }); return [...new Set(o)]; });
  if (cartes.length !== 1 || cartes[0] !== a.video) return log.concat('STOP cartes=' + JSON.stringify(cartes));
  await page.getByText(a.video.slice(0, 10), { exact: false }).first().click({ timeout: 8000 });
  await page.waitForTimeout(1200);
  // 4. finir le dialogue en coupant toute amélioration IA
  const GARDER = /Afficher le contenu multimédia importé|Vidéo d’origine/;
  for (let k = 0; k < 20; k++) {
    const conf = page.getByRole('button', { name: 'Désactiver', exact: true });
    if (await conf.count()) { await conf.last().click({ timeout: 8000 }); await page.waitForTimeout(1200); log.push('confirmé'); continue; }
    const st = await page.evaluate(() => {
      const d = [...document.querySelectorAll('[role="dialog"]')].filter(x => !x.innerText.startsWith('Notifications')).pop();
      if (!d) return null;
      const t = d.innerText.replace(/​/g, '');
      const sw = [...d.querySelectorAll('input[type="checkbox"],[role="switch"]')].map((e, i) => { let s = e, lab = ''; for (let q = 0; q < 8 && s && lab.length < 5; q++) { s = s.parentElement; lab = (s?.innerText || '').trim(); } return [lab.split('\n')[0], e.getAttribute('aria-checked'), i]; });
      const btns = [...d.querySelectorAll('[role="button"],button')].map(b => b.innerText.trim()).filter(x => ['Suivant', 'Ignorer et continuer', 'Terminé', 'Enregistrer'].includes(x));
      const sel = (t.match(/(\d+) sélectionnés\nContenu multimédia généré/) || [])[1];
      return { sw, btns, sel };
    });
    if (!st) break;
    if (st.sel && st.sel !== '0') return log.concat('STOP contenu IA sélectionné');
    const on = st.sw.filter(([l, v]) => v === 'true' && !GARDER.test(l));
    if (on.length) {
      log.push('coupe: ' + on[0][0]);
      await page.locator('[role="dialog"]').last().locator('input[type="checkbox"],[role="switch"]').nth(on[0][2]).click({ timeout: 8000, force: true });
      await page.waitForTimeout(1200);
      continue;
    }
    const b = st.btns.includes('Ignorer et continuer') ? 'Ignorer et continuer' : st.btns.includes('Suivant') ? 'Suivant' : st.btns.includes('Terminé') ? 'Terminé' : st.btns.includes('Enregistrer') ? 'Enregistrer' : null;
    if (!b) return log.concat('STOP pas de bouton');
    await page.locator('[role="dialog"]').last().getByRole('button', { name: b, exact: true }).last().click({ timeout: 8000 });
    await page.waitForTimeout(2500);
  }
  // 5. vérifier le fichier posé
  const m = page.getByRole('button', { name: 'Modifier le contenu multimédia' }).first();
  await m.evaluate(e => e.scrollIntoView({ block: 'center' }));
  await m.click({ timeout: 8000 });
  await page.waitForTimeout(1000);
  await page.getByRole('menuitem', { name: 'Modifier la vidéo' }).first().click({ timeout: 8000 });
  await page.waitForTimeout(2500);
  const pose = await page.evaluate(() => { const d = [...document.querySelectorAll('[role="dialog"]')].pop(); return (d.innerText.match(/B00\d-\d-[a-z0-9]+\.mp4/) || ['?'])[0]; });
  await page.locator('[role="dialog"]').last().getByRole('button', { name: 'Annuler', exact: true }).last().click({ timeout: 8000 });
  await page.waitForTimeout(1000);
  log.push('video=' + pose + (pose === a.video ? ' OK' : ' ERREUR'));
  return log;
}
