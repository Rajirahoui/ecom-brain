// Importe UN fichier local dans le dialogue « Importer » ouvert (champ fichier capté par ouvrir-import).
// page.__up = { nom: 'B002-1-complete-50-4x5.mp4', chemin: 'C:/…/B002-1-complete-50-4x5.mp4' }
// Méthode du 22/11 : clic du champ capté (HTMLInputElement.prototype.click), fichier servi par page.route sur le même domaine,
// fetch natif d'un iframe vide, puis input.files + événements input ET change.
async (page) => {
  const a = page.__up; if (!a) return 'arguments manquants';
  const url = 'https://adsmanager.facebook.com/__tdn_up/' + encodeURIComponent(a.nom);
  await page.route(url, r => r.fulfill({ path: a.chemin, contentType: 'video/mp4' }));
  await page.evaluate(() => { window.__inp = null; if (!window.__origClick) { window.__origClick = HTMLInputElement.prototype.click; HTMLInputElement.prototype.click = function () { if (this.type === 'file') { window.__inp = this; return; } return window.__origClick.call(this); }; } });
  await page.locator('[role="dialog"]').last().getByRole('button', { name: 'Importer', exact: true }).first().click({ timeout: 8000 });
  await page.waitForTimeout(1500);
  const r = await page.evaluate(async ([url, nom]) => {
    if (!window.__inp) return 'champ non capté';
    const ifr = document.createElement('iframe'); ifr.style.display = 'none'; document.body.appendChild(ifr);
    const resp = await ifr.contentWindow.fetch(url); const b = await resp.blob(); ifr.remove();
    const dt = new DataTransfer(); dt.items.add(new File([b], nom, { type: 'video/mp4' }));
    window.__inp.files = dt.files;
    window.__inp.dispatchEvent(new Event('input', { bubbles: true }));
    window.__inp.dispatchEvent(new Event('change', { bubbles: true }));
    return 'envoyé ' + b.size;
  }, [url, a.nom]);
  await page.unroute(url);
  return r;
}
