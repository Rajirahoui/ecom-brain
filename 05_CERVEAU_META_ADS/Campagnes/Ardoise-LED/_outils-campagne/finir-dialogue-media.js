// Termine le dialogue « contenu multimédia » d'une pub Meta (Gestionnaire de publicités) :
// avance étape par étape, coupe toute amélioration IA activée (sauf la vidéo elle-même),
// vérifie qu'aucun contenu généré par l'IA n'est sélectionné, puis valide.
// Usage : browser_run_code_unsafe avec filename = ce fichier.
async (page) => {
  const log = [];
  const GARDER = /Afficher le contenu multimédia importé|Vidéo d’origine/;
  const etat = () => page.evaluate(() => {
    const d = [...document.querySelectorAll('[role="dialog"]')].filter(x => !x.innerText.startsWith('Notifications')).pop();
    if (!d) return null;
    const t = d.innerText.replace(/​/g, '');
    const sw = [...d.querySelectorAll('input[type="checkbox"],[role="switch"]')].map((e, i) => {
      let s = e, lab = '';
      for (let k = 0; k < 8 && s && lab.length < 5; k++) { s = s.parentElement; lab = (s?.innerText || '').trim(); }
      return [lab.split('\n')[0], e.getAttribute('aria-checked'), i];
    });
    const btns = [...d.querySelectorAll('[role="button"],button')].map(b => b.innerText.trim())
      .filter(x => ['Suivant', 'Ignorer et continuer', 'Terminé', 'Enregistrer', 'Désactiver'].includes(x));
    const sel = (t.match(/(\d+) sélectionnés\nContenu multimédia généré/) || [])[1];
    return { head: t.split('\n').slice(8, 11).join(' / '), sw, btns, sel };
  });
  for (let k = 0; k < 20; k++) {
    const conf = page.getByRole('button', { name: 'Désactiver', exact: true });
    if (await conf.count()) { await conf.last().click({ timeout: 8000 }); await page.waitForTimeout(1200); log.push('confirmé'); continue; }
    const st = await etat();
    if (!st) { log.push('fermé'); break; }
    if (st.sel && st.sel !== '0') { log.push('STOP: contenu IA sélectionné'); break; }
    const on = st.sw.filter(([l, v]) => v === 'true' && !GARDER.test(l));
    if (on.length) {
      log.push('coupe: ' + on[0][0]);
      await page.locator('[role="dialog"]').last().locator('input[type="checkbox"],[role="switch"]').nth(on[0][2]).click({ timeout: 8000, force: true });
      await page.waitForTimeout(1200);
      continue;
    }
    log.push(st.head + ' | ' + st.btns.join(','));
    const b = st.btns.includes('Ignorer et continuer') ? 'Ignorer et continuer'
      : st.btns.includes('Suivant') ? 'Suivant'
      : st.btns.includes('Terminé') ? 'Terminé'
      : st.btns.includes('Enregistrer') ? 'Enregistrer' : null;
    if (!b) { log.push('pas de bouton'); break; }
    await page.locator('[role="dialog"]').last().getByRole('button', { name: b, exact: true }).last().click({ timeout: 8000 });
    await page.waitForTimeout(2500);
  }
  return log;
}
