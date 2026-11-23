// Enregistre le dialogue de groupe ouvert et vérifie qu'aucun dialogue ne reste.
async (page) => {
  await page.locator('[role="dialog"]').last().getByRole('button', { name: 'Enregistrer', exact: true }).last().click({ timeout: 8000, force: true });
  await page.waitForTimeout(3500);
  const reste = await page.evaluate(() => [...document.querySelectorAll('[role="dialog"]')].map(x => x.innerText.replace(/\u200b/g, '').slice(0, 80)).filter(x => !x.startsWith('Notifications')));
  return reste.length ? ['STOP dialogue resté', reste] : 'enregistré';
}
