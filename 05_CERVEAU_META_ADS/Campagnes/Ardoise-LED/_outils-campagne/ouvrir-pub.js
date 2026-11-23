// Ouvre dans l'éditeur la pub nommée page.__ouvrir (arbre de gauche), ferme « Publier les éléments en brouillon ? » s'il s'ouvre.
async (page) => {
  const nom = page.__ouvrir; if (!nom) return 'arguments manquants';
  const r = await page.evaluate(async (nom) => {
    const sleep = ms => new Promise(r => setTimeout(r, ms));
    const clic = el => ['pointerdown', 'mousedown', 'pointerup', 'mouseup', 'click'].forEach(t => el.dispatchEvent(new MouseEvent(t, { bubbles: true })));
    const gauche = e => { const r = e.getBoundingClientRect(); return r.width > 0 && r.left > 90 && r.left < 460; };
    const feuille = () => [...document.querySelectorAll('span,div')].find(e => e.children.length === 0 && gauche(e) && e.textContent.trim() === nom);
    let f = feuille();
    if (!f) { const any = [...document.querySelectorAll('span,div')].find(e => e.children.length === 0 && gauche(e) && /^(B00\d – |\d\.\d – )/.test(e.textContent.trim())); let box = any; while (box && !(box.scrollHeight > box.clientHeight + 50 && /auto|scroll/.test(getComputedStyle(box).overflowY))) box = box.parentElement; for (let y = 0; box && y <= box.scrollHeight + 200 && !f; y += 200) { box.scrollTop = y; await sleep(400); f = feuille(); } }
    if (!f) return 'introuvable'; f.scrollIntoView({ block: 'center' }); clic(f); return 'clic';
  }, nom);
  if (r !== 'clic') return 'STOP ' + r;
  const enTete = () => page.evaluate((nom) => [...document.querySelectorAll('span,div')].some(e => e.children.length === 0 && e.textContent.trim() === nom && (() => { const r = e.getBoundingClientRect(); return r.width > 0 && r.top < 45 && r.left > 460; })()), nom);
  for (let i = 0; i < 50 && !await enTete(); i++) await page.waitForTimeout(300);
  await page.waitForTimeout(3000);
  if (await page.getByText('Publier les éléments en brouillon', { exact: false }).count()) await page.getByRole('button', { name: 'Fermer', exact: true }).last().click({ force: true });
  return (await enTete()) ? 'ouverte ' + nom + ' ' + page.url().match(/selected_ad_ids=(\d+)/)?.[1] : 'STOP pas ouverte';
}
