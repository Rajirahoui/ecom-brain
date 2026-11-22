// Sur la pub ouverte dans l'éditeur : renomme la pub, remplace sa vidéo par celle de la bibliothèque,
// coupe les améliorations IA, puis relit le nom du fichier vidéo réellement posé.
// Arguments lus dans window.__tdnArg = { nom: '1.3 – Hook 3', video: 'B001-3-hook3.mp4' }.
async (page) => {
  const arg = await page.evaluate(() => window.__tdnArg);
  if (!arg || !arg.nom || !arg.video) return 'arguments manquants';
  const log = [];
  // 1. nom de la pub
  await page.evaluate(() => {
    const el = [...document.querySelectorAll('span,div,h3')].find(e => e.children.length === 0 && e.textContent.trim() === 'Nom de la publicité');
    let s = el; while (s && !(s.scrollHeight > s.clientHeight + 50 && getComputedStyle(s).overflowY.match(/auto|scroll/))) s = s.parentElement;
    if (s) s.scrollTop = 0;
  });
  await page.waitForTimeout(700);
  const champ = page.locator('input[placeholder="Entrez le nom de votre publicité ici..."], input[placeholder*="nom de votre publicité"]').first();
  await champ.click({ timeout: 8000 });
  await page.keyboard.press('Control+A');
  await page.keyboard.type(arg.nom, { delay: 15 });
  await page.keyboard.press('Tab');
  await page.waitForTimeout(1200);
  log.push('nom=' + await champ.inputValue());
  // 2. retirer la vidéo actuelle
  const sup = page.getByRole('button', { name: 'Supprimer le contenu multimédia' }).first();
  await sup.evaluate(e => e.scrollIntoView({ block: 'center' }));
  await sup.click({ timeout: 8000 });
  await page.waitForTimeout(1500);
  // 3. ajouter la nouvelle
  await page.getByRole('button', { name: 'Ajouter du contenu' }).first().click({ timeout: 8000 });
  await page.waitForTimeout(1000);
  await page.getByRole('menuitem', { name: 'Ajouter une vidéo' }).first().click({ timeout: 8000 });
  await page.waitForTimeout(2500);
  const rech = page.getByPlaceholder('Rechercher du contenu multimédia').first();
  await rech.click({ timeout: 8000 });
  await page.keyboard.type(arg.video.replace('.mp4', ''), { delay: 30 });
  await page.waitForTimeout(2500);
  const cartes = await page.evaluate(() => { const o = []; document.querySelectorAll('div,span').forEach(e => { if (e.children.length === 0 && /^B00\d-\d-/.test(e.textContent.trim())) o.push(e.textContent.trim()); }); return [...new Set(o)]; });
  if (cartes.length !== 1 || cartes[0] !== arg.video) return log.concat('STOP cartes=' + JSON.stringify(cartes));
  await page.getByText(arg.video.slice(0, 10), { exact: false }).first().click({ timeout: 8000 });
  await page.waitForTimeout(1200);
  log.push((await page.getByText(/sélectionnés/).allInnerTexts()).join('/'));
  return log;
}
