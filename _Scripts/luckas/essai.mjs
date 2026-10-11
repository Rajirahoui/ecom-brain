#!/usr/bin/env node
// Page d'essai locale de Luckas, pour tester avant toute mise en ligne. Rien n'est envoyé à la boutique.
// Lancer : node _Scripts/luckas/essai.mjs Niches/luminaires [port]
// Puis ouvrir http://localhost:<port> (ou l'adresse affichée pour un téléphone sur le même Wi-Fi).
// Chaque chargement relit le snippet, le bundle et la base : après une compilation, il suffit de rafraîchir.
import http from 'node:http';
import fs from 'node:fs';
import path from 'node:path';
import os from 'node:os';

const niche = process.argv[2];
const port = Number(process.argv[3] ?? 8765);
if (!niche) { console.error('Usage : node _Scripts/luckas/essai.mjs <dossier-niche> [port]'); process.exit(2); }
const lire = f => fs.readFileSync(path.join(niche, f), 'utf8');
const echapper = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[c]);

function page(handle) {
  const base = JSON.parse(lire('theme/assets/luckas-base.json'));
  const produit = base.produits.find(p => p.handle === handle) ?? base.produits[0];
  const snippet = lire('theme/snippets/estrora-luckas.liquid')
    .replace(/\{%-? comment -?%\}[\s\S]*?\{%-? endcomment -?%\}/g, '')
    .replace(/\{%-? if template\.name == 'product' -?%\}[\s\S]*?\{%-? endif -?%\}\s*(?=<style>)/,
      `<script type="application/json" data-lk-page>${JSON.stringify({ handle: produit.handle })}</script>\n`)
    .replace(/\{\{ 'luckas\.js' \| asset_url \| json \}\}/g, '"/luckas.js"')
    .replace(/\{\{ 'luckas-base\.json' \| asset_url \| json \}\}/g, '"/luckas-base.json"');
  const options = base.produits.map(p =>
    `<option value="${echapper(p.handle)}"${p.handle === produit.handle ? ' selected' : ''}>${echapper(p.nom)}</option>`).join('');
  return `<!doctype html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Essai Luckas</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Jost:wght@300;400&family=Marcellus&display=swap" rel="stylesheet">
<style>
  :root { --e-fond:#E9E3D8; --e-texte:#241F19; --e-laiton:#8A6220; --e-laiton-fonce:#5E4214; --e-serif:Marcellus,Georgia,serif; --e-sans:Jost,'Helvetica Neue',sans-serif; --e-trait:rgba(36,31,25,.18); }
  body { margin: 0; font-family: Jost, 'Helvetica Neue', sans-serif; background: #FAF6EF; color: #241F19; }
  .essai { max-width: 720px; margin: 0 auto; padding: 24px 16px 140px; }
  .essai__bandeau { padding: 10px 16px; background: #241F19; color: #FAF6EF; font-size: 14px; }
  .essai label { display: block; margin: 20px 0 6px; font-size: 13px; opacity: .8; }
  .essai select { width: 100%; padding: 10px; font: inherit; border: 1px solid #241F19; border-radius: 0; background: #fff; }
  .essai h1 { font-family: Marcellus, Georgia, serif; font-weight: 400; font-size: 30px; margin: 28px 0 8px; }
  .essai p { line-height: 1.5; }
  .essai button.essai__raz { margin-top: 12px; padding: 8px 12px; font: inherit; background: none; border: 1px solid #241F19; border-radius: 0; cursor: pointer; }
  .estrora-buy__cta, .estrora-barre__cta { width: 100%; height: 56px; border: none; border-radius: 0; background: #241F19; color: #FAF6EF; font: inherit; font-size: 15px; letter-spacing: .06em; cursor: pointer; }
  .essai__espace { height: 700px; border-left: 1px dashed rgba(36,31,25,.2); margin: 24px 0; padding-left: 12px; font-size: 13px; opacity: .6; }
  .estrora-barre { position: fixed; left: 0; right: 0; bottom: 0; z-index: 30; padding: 12px 16px; background: rgba(250,246,239,.94); border-top: 1px solid #E6DED1; }
  .estrora-barre[hidden] { display: none; }
  @media (min-width: 1001px) { .estrora-barre { display: none !important; } }
  .visually-hidden { position: absolute; width: 1px; height: 1px; overflow: hidden; clip: rect(0 0 0 0); }
</style></head><body>
<div class="essai__bandeau">Page d'essai locale de Luckas, rien n'est en ligne.</div>
<main class="essai">
  <label for="essai-produit">Fiche produit simulée</label>
  <select id="essai-produit" onchange="location.search = '?produit=' + encodeURIComponent(this.value)">${options}</select>
  <h1>${echapper(produit.nom)}</h1>
  <p>${echapper(produit.champs?.resume ?? '')}</p>
  <p>Ouvrez « Une question ? » en bas à droite et parlez à Luckas comme un client.</p>
  <button type="button" class="essai__raz" onclick="sessionStorage.clear(); location.reload()">Recommencer une conversation</button>
  <div class="essai__espace">Faites défiler : le bouton d'achat arrive plus bas. L'onglet du chat s'efface quand il passerait dessus.</div>
  <button type="button" class="estrora-buy__cta" data-essai-cta>Ajouter au panier</button>
  <div class="essai__espace">Sur mobile, la barre d'achat collante apparaît quand le bouton n'est plus à l'écran.</div>
</main>
<div class="estrora-barre" data-barre hidden><button type="button" class="estrora-barre__cta">Ajouter au panier</button></div>
<script>
  // Comme sur la vraie fiche : la barre collante s'affiche quand le bouton d'achat n'est plus visible.
  new IntersectionObserver(function (e) { document.querySelector('[data-barre]').hidden = e[0].isIntersecting; })
    .observe(document.querySelector('[data-essai-cta]'));
</script>
${snippet}
</body></html>`;
}

const serveur = http.createServer((req, res) => {
  const url = new URL(req.url, 'http://localhost');
  try {
    if (url.pathname === '/') {
      res.setHeader('content-type', 'text/html; charset=utf-8');
      return res.end(page(url.searchParams.get('produit')));
    }
    if (url.pathname === '/luckas.js') {
      res.setHeader('content-type', 'text/javascript; charset=utf-8');
      return res.end(lire('theme/assets/luckas.js'));
    }
    if (url.pathname === '/luckas-base.json') {
      res.setHeader('content-type', 'application/json; charset=utf-8');
      return res.end(lire('theme/assets/luckas-base.json'));
    }
    res.statusCode = 404;
    res.end();
  } catch (e) {
    res.statusCode = 500;
    res.end(String(e.message));
  }
});

serveur.listen(port, '0.0.0.0', () => {
  const ip = Object.values(os.networkInterfaces()).flat().find(i => i && i.family === 'IPv4' && !i.internal)?.address;
  console.log(`Essai Luckas : http://localhost:${port}`);
  if (ip) console.log(`Depuis un téléphone sur le même Wi-Fi : http://${ip}:${port}`);
});
