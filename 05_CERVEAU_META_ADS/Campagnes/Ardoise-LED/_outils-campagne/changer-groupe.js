// Dans le dialogue « Modification de N placements » ouvert (ouvrir-groupe.js) : « Changer », importe les fichiers absents
// de la bibliothèque (page.__chg.uploads = [{ nom, chemin }]), puis choisit page.__chg.fichier et relit le haut du dialogue.
// N'enregistre rien (bouton Enregistrer à cliquer ensuite).
async (page) => {
  const a = page.__chg; if (!a) return 'arguments manquants';
  const log = [];
  const dtxt = () => page.evaluate(() => ([...document.querySelectorAll('[role="dialog"]')].pop()?.innerText || '').replace(/\u200b/g, '').replace(/[\u00a0\u202f]/g, ' '));
  const haut = async () => ((await dtxt()).match(/Contenu multimédia\n([^\n]+)\n([^\n]+)/) || []).slice(1).join(' ');
  const d = () => page.locator('[role="dialog"]').last();
  if (!await d().getByPlaceholder('Rechercher du contenu multimédia').count()) {
    await d().getByText('Changer', { exact: true }).first().click({ timeout: 8000, force: true });
    await page.waitForTimeout(3000);
  }
  for (const u of (a.uploads || [])) {
    const url = 'https://adsmanager.facebook.com/__tdn_up/' + encodeURIComponent(u.nom);
    await page.route(url, r => r.fulfill({ path: u.chemin, contentType: 'video/mp4' }));
    await page.evaluate(() => { window.__inp = null; if (!window.__origClick) { window.__origClick = HTMLInputElement.prototype.click; HTMLInputElement.prototype.click = function () { if (this.type === 'file') { window.__inp = this; return; } return window.__origClick.call(this); }; } });
    await d().getByRole('button', { name: 'Importer', exact: true }).first().click({ timeout: 8000, force: true });
    await page.waitForTimeout(1500);
    const r = await page.evaluate(async ([url, nom]) => {
      if (!window.__inp) return 'champ non capté';
      const ifr = document.createElement('iframe'); ifr.style.display = 'none'; document.body.appendChild(ifr);
      const b = await (await ifr.contentWindow.fetch(url)).blob(); ifr.remove();
      const dt = new DataTransfer(); dt.items.add(new File([b], nom, { type: 'video/mp4' }));
      window.__inp.files = dt.files; window.__inp.dispatchEvent(new Event('input', { bubbles: true })); window.__inp.dispatchEvent(new Event('change', { bubbles: true }));
      return b.size;
    }, [url, u.nom]);
    await page.unroute(url);
    let fini = false;
    for (let i = 0; i < 100 && !fini; i++) {
      await page.waitForTimeout(3000);
      fini = new RegExp(u.nom.replace(/\./g, '\.') + '\n720').test((await dtxt()).split('Rechercher du contenu multimédia')[1] || '');
    }
    log.push(u.nom + ' ' + r + (fini ? ' importé' : ' PAS FINI'));
    if (!fini) return log.concat('STOP import');
  }
  const champ = d().getByPlaceholder('Rechercher du contenu multimédia').first();
  await champ.focus();
  await champ.fill(a.fichier.replace('.mp4', ''));
  await page.waitForTimeout(3500);
  const cartes = [...new Set(((await dtxt()).split('Rechercher du contenu multimédia')[1] || '').match(/B00\d-\d-[a-z0-9]+(-50|-noel)?(-4x5)?\.mp4/g) || [])];
  if (!cartes.includes(a.fichier)) return log.concat('STOP cartes=' + JSON.stringify(cartes));
  await d().getByText(a.fichier, { exact: true }).last().click({ timeout: 8000, force: true });
  await page.waitForTimeout(3000);
  return log.concat('cartes=' + JSON.stringify(cartes), 'haut = ' + await haut());
}
