// Relit la pub ouverte dans l'éditeur du Gestionnaire de publicités : nom, vidéo, URL, titre,
// description, bouton, début du texte, réglages par défaut encore actifs, arbre de la campagne.
async (page) => {
  await page.waitForTimeout(1500);
  return await page.evaluate(() => {
    const val = sel => [...document.querySelectorAll(sel)].map(e => e.value).filter(Boolean);
    const body = document.body.innerText.replace(/​/g, '');
    const media = (body.match(/B00\d-\d-[a-z0-9]+\.mp4/g) || []);
    const tp = document.querySelector('[role="combobox"][aria-label="Décrivez l’objet de votre publicité"]');
    const cta = [...document.querySelectorAll('[role="combobox"]')].map(e => e.getAttribute('aria-label') || '').find(a => a.startsWith('Sélectionnez un article'));
    const defauts = [...document.querySelectorAll('div')].filter(e => e.innerText && e.innerText.startsWith('Examiner les paramètres par défaut\nCes paramètres')).map(e => e.innerText.split('\n').slice(2).join(' / ')).slice(-1)[0];
    const arbre = [...document.querySelectorAll('div')].find(e => e.innerText && e.innerText.startsWith('CBO – Testing – Ardoise lumineuse\nB00'));
    return {
      nom: val('input[placeholder*="publicité"]'),
      url: val('input[placeholder^="Entrez l’URL"]'),
      titre: val('input[placeholder="Écrivez un court titre"]'),
      desc: [...document.querySelectorAll('textarea')].map(e => e.value).filter(Boolean),
      cta,
      texte: tp ? tp.innerText.slice(0, 50) + ' … ' + tp.innerText.slice(-30) : null,
      media: [...new Set(media)],
      defauts: defauts || 'aucun panneau',
      arbre: arbre ? arbre.innerText.split('\nOuvrir')[0] : null,
    };
  });
}
