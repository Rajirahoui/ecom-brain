// Ouvre un ensemble de pubs par son id, le renomme, puis relève ses 3 pubs (nom + id).
// Arguments : page.__tdn = { id: '1202…', nom: 'B002 – Vidéo – …' } posé avant l'appel.
async (page) => {
  const a = page.__tdn;
  if (!a) return 'arguments manquants';
  page.once('dialog', d => d.accept().catch(() => {}));
  await page.goto(`https://adsmanager.facebook.com/adsmanager/manage/adsets/edit/standalone?act=979626014755647&business_id=2121995444960358&selected_campaign_ids=120252135592370737&selected_adset_ids=${a.id}&nav_source=no_referrer`, { timeout: 45000 });
  await page.waitForTimeout(6000);
  const champ = page.locator('input[placeholder="Entrez le nom de votre ensemble de publicités ici..."]').first();
  await page.evaluate(() => {
    const el = [...document.querySelectorAll('span,div')].find(e => e.children.length === 0 && e.textContent.trim() === 'Lieu de conversion');
    let s = el; while (s && !(s.scrollHeight > s.clientHeight + 50 && getComputedStyle(s).overflowY.match(/auto|scroll/))) s = s.parentElement;
    if (s) s.scrollTop = 0;
  });
  await page.waitForTimeout(700);
  await champ.click({ timeout: 8000 });
  await page.keyboard.press('Control+A');
  await page.keyboard.type(a.nom, { delay: 15 });
  await page.keyboard.press('Tab');
  await page.waitForTimeout(2500);
  const nom = await champ.inputValue();
  // réglages clés de l'ensemble
  const reglages = await page.evaluate(() => {
    const el = [...document.querySelectorAll('span,div')].find(e => e.children.length === 0 && e.textContent.trim() === 'Lieu de conversion');
    let s = el; while (s && !(s.scrollHeight > s.clientHeight + 50 && getComputedStyle(s).overflowY.match(/auto|scroll/))) s = s.parentElement;
    const t = s.innerText.replace(/​/g, '').replace(/\n{2,}/g, '\n');
    const pick = (x, n) => { const i = t.indexOf(x); return i < 0 ? x + ' ?' : t.slice(i, i + n).replace(/\n/g, ' '); };
    const date = [...document.querySelectorAll('input[placeholder="jj/mm/aaaa"]')].map(e => e.value)[0];
    return [pick('Évènement\n', 20), 'date=' + date, pick('Entrer l’heure', 26), pick('Lieux\n', 22)].join(' | ');
  });
  // pubs de cet ensemble : groupe de l'arbre qui suit le nom de l'ensemble
  const pubs = await page.evaluate((nom) => {
    const a = [...document.querySelectorAll('div')].find(e => e.innerText && e.innerText.startsWith('CBO – Testing – Ardoise lumineuse\nB00'));
    if (!a) return null;
    const l = a.innerText.split('\nOuvrir')[0].split('\n');
    const i = l.indexOf(nom);
    return i < 0 ? 'introuvable: ' + l.join(' / ') : l.slice(i + 1, i + 4);
  }, nom);
  return { nom, reglages, pubs };
}
