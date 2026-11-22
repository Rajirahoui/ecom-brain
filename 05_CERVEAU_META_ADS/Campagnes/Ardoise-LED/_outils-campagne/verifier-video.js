// Ouvre « Modifier la vidéo » sur la pub ouverte, lit le nom du fichier posé, puis annule.
async (page) => {
  const m = page.getByRole('button', { name: 'Modifier le contenu multimédia' }).first();
  await m.evaluate(e => e.scrollIntoView({ block: 'center' }));
  await m.click({ timeout: 8000 });
  await page.waitForTimeout(1000);
  await page.getByRole('menuitem', { name: 'Modifier la vidéo' }).first().click({ timeout: 8000 });
  await page.waitForTimeout(2500);
  const nom = await page.evaluate(() => { const d = [...document.querySelectorAll('[role="dialog"]')].pop(); return (d.innerText.match(/B00\d-\d-[a-z0-9]+\.mp4/) || ['?'])[0]; });
  await page.locator('[role="dialog"]').last().getByRole('button', { name: 'Annuler', exact: true }).last().click({ timeout: 8000 });
  await page.waitForTimeout(1200);
  const pub = await page.evaluate(() => [...document.querySelectorAll('input[placeholder*="nom de votre publicité"]')].map(e => e.value)[0]);
  return { pub, video: nom };
}
