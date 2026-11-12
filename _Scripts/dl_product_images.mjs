#!/usr/bin/env node
// dl_product_images.mjs — récupère TOUTES les photos d'une fiche produit (AliExpress, Temu, générique).
//
// Usage:
//   node _Scripts/dl_product_images.mjs <url_produit> <dossier_sortie>
//
// Pourquoi ce script et pas curl : sur AliExpress comme sur Temu, la galerie principale est
// dans le HTML servi, mais les images de variantes (SKU) et surtout les images de description
// (le bas de fiche) sont injectées en JavaScript après coup. Un curl ne voit que 1 à 6 images.
//
// Méthode :
//   1. Lance (ou réutilise) un Chrome réel avec --remote-debugging-port=9222.
//   2. Pilote la page via CDP : navigation, puis scroll complet pour déclencher le lazy-load.
//   3. Capture le trafic réseau (Network.responseReceived) : toute image effectivement chargée.
//   4. AliExpress : intercepte l'URL signée `desc.htm?...&key=...&token=...` qui sert la
//      description, puis la refetch en direct pour en extraire les images (le conteneur DOM
//      #product-description reste vide, les images n'y sont jamais attachées).
//   5. Classe en galerie / variantes / description, déduplique par identifiant de base,
//      télécharge en résolution maximale (suffixes _220x220q75.jpg_.avif retirés).
//
// Sortie : <dossier>/galerie/ , <dossier>/variantes/ , <dossier>/description/
// Les photos clients des avis ne sont PAS téléchargées (ce n'est pas le produit).

import { spawnSync } from 'node:child_process';
import { mkdirSync, writeFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

// CDP_PORT : réutiliser un Chrome déjà ouvert (PC Windows, où chrome_invisible.sh,
// écrit pour macOS, ne lance rien). Défaut 9222.
const PORT = Number(process.env.CDP_PORT || 9222);
const UA_HEADERS = {
  'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/152.0.0.0 Safari/537.36',
};

const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

async function ensureChrome() {
  try {
    await fetch(`http://127.0.0.1:${PORT}/json/version`);
    return;
  } catch {}
  // Chrome INVISIBLE (ordre de Raji du 2026-11-11 : aucune fenêtre des robots à l'écran).
  // Le lanceur commun pose le mode headless et un User-Agent de Chrome normal.
  spawnSync('sh', [join(dirname(fileURLToPath(import.meta.url)), 'chrome_invisible.sh'),
    String(PORT), '/tmp/chrome-dl-product'], { stdio: 'ignore' });
  for (let i = 0; i < 20; i++) {
    await sleep(500);
    try { await fetch(`http://127.0.0.1:${PORT}/json/version`); return; } catch {}
  }
  throw new Error('Chrome ne répond pas sur le port ' + PORT);
}

// Ouvre un onglet, scrolle la page entière, renvoie {netImages, descUrl, domImages}.
// Identifiant produit servant à retrouver un onglet déjà ouvert sur la fiche.
function productKey(url) {
  const m = url.match(/(?:g-|item\/|goods_id=|spec_gallery_id=)(\d{8,})/);
  return m ? m[1] : null;
}

async function capture(url) {
  // Réutiliser un onglet déjà sur la fiche évite de relancer la détection anti-bot
  // (Temu sert un captcha « cliquez sur l'animal le plus proche du bus » aux visites répétées).
  const key = productKey(url);
  const tabs = await (await fetch(`http://127.0.0.1:${PORT}/json/list`)).json();
  const existing = key && tabs.find((t) => t.type === 'page' && t.url.includes(key) && !/login\.html|verify|captcha/i.test(t.url));
  const tab = existing || await (await fetch(`http://127.0.0.1:${PORT}/json/new?about:blank`, { method: 'PUT' })).json();
  if (existing) console.log('  onglet déjà ouvert réutilisé');
  const ws = new WebSocket(tab.webSocketDebuggerUrl);
  let id = 0;
  const pending = new Map();
  const netImages = [];
  const descUrls = [];

  const send = (method, params = {}) =>
    new Promise((res) => { const i = ++id; pending.set(i, res); ws.send(JSON.stringify({ id: i, method, params })); });
  const evaluate = (expression) =>
    send('Runtime.evaluate', { expression, returnByValue: true }).then((r) => r.result.value);

  ws.onmessage = (e) => {
    const m = JSON.parse(e.data);
    if (m.id && pending.has(m.id)) { pending.get(m.id)(m.result); pending.delete(m.id); return; }
    if (m.method === 'Network.responseReceived') {
      const r = m.params.response;
      if ((r.mimeType || '').startsWith('image/') && r.url.startsWith('http')) netImages.push(r.url);
      if (/desc\.htm\?/i.test(r.url)) descUrls.push(r.url);
    }
  };
  await new Promise((r) => (ws.onopen = r));
  await send('Network.enable');
  await send('Page.enable');
  if (!existing) {
    await send('Page.navigate', { url });
    await sleep(9000);
  } else if (/aliexpress\.|temu\./i.test(url)) {
    // AliExpress : la description ne s'obtient qu'en observant le trafic, donc il faut
    // recharger l'onglet réutilisé pour que la requête desc.htm repasse sur le réseau.
    // Temu : un onglet déjà chargé ne rejoue aucune requête image, la capture réseau
    // revient vide. Le rechargement est le seul moyen de revoir passer la galerie.
    await send('Page.reload');
    await sleep(9000);
  } else {
    await evaluate('window.scrollTo(0, 0)');
    await sleep(1000);
  }
  // Scroll complet : c'est ce qui déclenche le chargement de la description et des variantes.
  for (let i = 0; i < 40; i++) { await evaluate('window.scrollBy(0, 800)'); await sleep(500); }
  await sleep(4000);

  // AliExpress : `imagePathList` est la galerie officielle, dans le HTML servi. S'appuyer
  // dessus évite de ramasser les vignettes SKU et les badges qui traînent dans le DOM.
  const aliGallery = JSON.parse(await evaluate(`(() => {
    const m = document.documentElement.innerHTML.match(/"imagePathList":\\[(.*?)\\]/);
    if (!m) return '[]';
    return JSON.stringify([...m[1].matchAll(/"(https:[^"]+)"/g)].map(x => x[1]));
  })()`));

  const domImages = JSON.parse(await evaluate(`(() => {
    const grab = (sel) => [...document.querySelectorAll(sel)].map(i => i.src || i.dataset.src).filter(Boolean);
    return JSON.stringify({
      sku: grab('[class*="sku-item--image"] img, [class*="skuItem"] img, [class*="skuSwitch"] img, [class*="sku"] img'),
      gallery: grab('[class*="slider--img"] img, [class*="gallery"] img, [class*="image-view"] img, [class*="Gallery"] img'),
      all: grab('img'),
    });
  })()`));

  // Temu : rawData est peuplé après l'hydratation, donc on attend qu'il porte vraiment la galerie.
  // La galerie se remplit par vagues pendant l'hydratation : attendre qu'elle ne bouge plus
  // sur deux lectures consécutives, sinon on repart avec la seule image de la première vague.
  let stable = 0;
  let last = -1;
  for (let i = 0; i < 40; i++) {
    const n = await evaluate(`(() => {
      const g = window.rawData && window.rawData.store && window.rawData.store.goods;
      return g ? (g.gallery || []).length : 0;
    })()`);
    stable = n > 0 && n === last ? stable + 1 : 0;
    last = n;
    if (stable >= 2) break;
    await sleep(1000);
  }

  // Temu : les listes d'images vivent dans window.rawData.store, pas dans le DOM.
  const temu = JSON.parse(await evaluate(`(() => {
    const s = window.rawData && window.rawData.store;
    if (!s) return 'null';
    const g = s.goods || {};
    const u = (a) => (a || []).map(x => x && (x.url || x.imageUrl || x.thumbUrl)).filter(Boolean);
    return JSON.stringify({
      title: g.goodsName || '',
      goodsId: g.goodsId || '',
      gallery: u(g.gallery).concat(u(g.bannerList)),
      sku: (s.sku || []).map(k => k.specShowImageUrl || k.thumbUrl).filter(Boolean),
      detail: u(s.productDetailFlatList),
      video: (g.gallery || []).map(x => x.video && x.video.url).filter(Boolean),
    });
  })()`));

  // Fiche texte : specs, variantes, prix, vendeur. Nécessaire au BRIEF et à la fiche produit,
  // une image ne se cite pas. AliExpress ne l'expose que dans le DOM (pas dans _d_c_.DCData).
  await evaluate(`(() => {
    const btn = document.querySelector('[class*="specification--btn--"]');
    if (btn) btn.click();
  })()`);
  await sleep(1200);

  const fiche = JSON.parse(await evaluate(`(() => {
    const txt = (sel) => { const e = document.querySelector(sel); return e ? e.innerText.trim() : null; };
    const s = window.rawData && window.rawData.store;

    if (s && s.goods && s.goods.goodsId) {
      const g = s.goods;
      const prop = (a) => (a || []).map(x => ({
        nom: x.key || x.name || '',
        valeurs: (x.values || [x.value]).filter(Boolean),
      })).filter(x => x.nom);
      return JSON.stringify({
        plateforme: 'temu',
        id: String(g.goodsId),
        titre: g.goodsName || '',
        prix: g.minToMaxPriceStr || g.minOnSalePriceStr || '',
        vendus: g.soldQuantity || null,
        vendeur: (s.mall && (s.mall.mallName || s.mall.mall_name)) || null,
        // goodsProperty existe en double (racine + store) avec le même contenu.
        specs: (() => {
          const vus = new Set();
          return prop(g.goodsProperty).concat(prop(s.goodsProperty)).filter((x) => {
            const k = x.nom + '=' + x.valeurs.join('|');
            if (vus.has(k)) return false;
            vus.add(k);
            return true;
          });
        })(),
        variantes: (s.sku || []).map(k => ({
          specs: (k.specs || []).map(x => (x.specKey || '') + ': ' + (x.specValue || '')),
          prix: k.normalPriceStr || (k.salePrice && String(k.salePrice)) || '',
          stock: k.stockQuantity ?? null,
          image: k.specShowImageUrl || k.thumbUrl || '',
        })),
      });
    }

    const lignes = [...document.querySelectorAll('[class*="specification--line--"] [class*="specification--prop--"]')];
    return JSON.stringify({
      plateforme: 'aliexpress',
      id: (location.pathname.match(/(\\d{10,})/) || [])[1] || '',
      titre: txt('h1') || '',
      prix: txt('[class*="price-default--current--"]') || '',
      prix_barre: txt('[class*="price-default--original--"]') || '',
      vendeur: txt('[class*="store-detail--storeName--"]') || '',
      specs: lignes.map(l => ({
        nom: (l.querySelector('[class*="specification--title--"]') || {}).innerText || '',
        valeurs: [((l.querySelector('[class*="specification--desc--"]') || {}).innerText || '').trim()],
      })).filter(x => x.nom),
      variantes: [...document.querySelectorAll('[class*="sku-item--property--"]')].map(b => ({
        nom: ((b.querySelector('[class*="sku-item--title--"]') || {}).innerText || '').replace(/:.*$/, '').trim(),
        valeurs: [...b.querySelectorAll('[class*="sku-item--skus--"] [class*="sku-item--text--"], [class*="sku-item--skus--"] img')]
          .map(e => (e.innerText || e.alt || e.title || '').trim()).filter(Boolean),
      })).filter(x => x.nom),
    });
  })()`));

  const finalUrl = await evaluate('location.href');
  const blocked = await evaluate(`/V\u00e9rification de la s\u00e9curit\u00e9|Security (C|c)heck/.test(document.body.innerText)`);
  ws.close();
  return { netImages: [...new Set(netImages)], descUrl: descUrls[0] || null, domImages, aliGallery, temu, fiche, finalUrl, blocked };
}

// Retire les suffixes de redimensionnement du CDN pour obtenir l'original.
function fullSize(u) {
  if (/kwcdn\.com/.test(u)) return u.replace(/^http:/, 'https:').replace(/\?.*$/, ''); // Temu : sans query = original
  return u
    .replace(/^http:/, 'https:')
    .replace(/_\d+x\d+[a-z]*\d*\.(jpg|jpeg|png|webp)(_\.(avif|webp))?$/i, '')
    .replace(/\.(jpg|jpeg|png|webp)_\d+x\d+.*$/i, (m) => m.split('_')[0])
    .replace(/\?.*$/, '');
}
const baseId = (u) => {
  // Temu range ses images sous plusieurs préfixes (product/fancy/, product/open/, product/fmket/…) :
  // seul le dernier segment identifie le fichier.
  if (/kwcdn\.com/.test(u)) return u.split('?')[0].split('/').pop();
  const m = u.match(/\/(?:kf|product|fancy)\/([A-Za-z0-9-]+)/);
  return m ? m[1] : fullSize(u);
};

async function download(urls, dir) {
  mkdirSync(dir, { recursive: true });
  let n = 0;
  for (const [i, u] of urls.entries()) {
    try {
      const res = await fetch(u, { headers: { ...UA_HEADERS, Referer: new URL(u).origin + '/' } });
      if (!res.ok) { console.log(`  FAIL ${res.status} ${u}`); continue; }
      const buf = Buffer.from(await res.arrayBuffer());
      const ext = (u.match(/\.(png|webp|mp4|jpe?g)(?:$|\?)/i) || [, 'jpg'])[1].toLowerCase();
      writeFileSync(join(dir, String(i + 1).padStart(2, '0') + '.' + ext), buf);
      n++;
    } catch (e) { console.log(`  FAIL ${u} — ${e.message}`); }
  }
  return n;
}

const [url, out] = process.argv.slice(2);
if (!url || !out) {
  console.error('usage: node dl_product_images.mjs <url_produit> <dossier_sortie>');
  process.exit(1);
}

await ensureChrome();
console.log('capture de la page…');
const { netImages, descUrl, domImages, aliGallery, temu, fiche, finalUrl, blocked } = await capture(url);
console.log(`  ${netImages.length} images vues sur le réseau · desc.htm ${descUrl ? 'trouvé' : 'absent'}`);
if (blocked || /login\.html|\/verify|captcha/i.test(finalUrl)) {
  console.error(blocked ? '\nBLOQUÉ : captcha Temu affiché sur la page.' : `\nBLOQUÉ : redirection vers ${finalUrl.slice(0, 80)}`);
  console.error("Résous-le à la main dans le Chrome lancé sur le port 9222, laisse la fiche");
  console.error("chargée, puis relance ce script : il réutilisera l'onglet déjà ouvert.");
  process.exit(2);
}

// Description : sur AliExpress elle vient d'une URL signée, pas du DOM.
let descImages = [];
if (descUrl) {
  const html = await (await fetch(descUrl, { headers: { ...UA_HEADERS, Referer: 'https://fr.aliexpress.com/' } })).text();
  descImages = [...new Set((html.match(/https?:\/\/[a-z0-9.-]*(?:alicdn|aliexpress-media|kwcdn)[^"'<> \\]*\.(?:jpg|jpeg|png|webp)/gi) || []).map(fullSize))];
}

// Déduplication par catégorie, pas globale : sur Temu la même image sert de galerie, de
// bannière et de vignette de variante. Dédupliquer globalement viderait `variantes`.
const dedupe = (list) => {
  const seen = new Set();
  const out = [];
  for (const u of list.map(fullSize)) {
    const k = baseId(u);
    if (!seen.has(k)) { seen.add(k); out.push(u); }
  }
  return out;
};

// Ordre : galerie d'abord (elle définit les identifiants principaux), puis variantes, puis description.
const src = temu
  // Temu ne sépare pas galerie et description : les trois listes se recoupent, on les fusionne.
  ? { gallery: temu.gallery.concat(temu.detail), sku: temu.sku, desc: [] }
  : {
      gallery: aliGallery.length ? aliGallery : domImages.gallery.filter((u) => !/\/\d+x\d+\./.test(u)),
      sku: domImages.sku.filter((u) => !/\/\d+x\d+\./.test(u)),
      desc: descImages,
    };
if (temu) console.log(`  Temu ${temu.goodsId} — ${temu.title.slice(0, 70)}`);

const gallery = dedupe(src.gallery);
const variants = dedupe(src.sku);
const description = dedupe(src.desc);

mkdirSync(out, { recursive: true });
for (const [name, list] of [['galerie', gallery], ['variantes', variants], ['description', description]]) {
  if (!list.length) { console.log(`${name}: 0`); continue; }
  console.log(`${name}: ${await download(list, join(out, name))} images`);
}
// Fiche texte : un fichier par produit, dans SON dossier. Aucune donnée d'un produit ne doit
// se retrouver dans le dossier d'un autre — la compilation ultérieure repose là-dessus.
fiche.url_source = url;
fiche.recupere_le = new Date().toISOString().slice(0, 10);
fiche.images = { galerie: gallery.length, variantes: variants.length, description: description.length };
writeFileSync(join(out, 'fiche.json'), JSON.stringify(fiche, null, 2));

const bloc = (titre, lignes) => (lignes.length ? `\n## ${titre}\n\n${lignes.join('\n')}\n` : '');
const md = [
  `# ${fiche.titre || 'Produit ' + fiche.id}`,
  '',
  `- **Plateforme** : ${fiche.plateforme}`,
  `- **ID produit** : ${fiche.id}`,
  `- **Prix affiché** : ${fiche.prix || '—'}${fiche.prix_barre ? ` (barré ${fiche.prix_barre})` : ''}`,
  `- **Vendeur** : ${fiche.vendeur || '—'}`,
  fiche.vendus ? `- **Vendus** : ${fiche.vendus}` : null,
  `- **Images** : ${gallery.length} galerie · ${variants.length} variantes · ${description.length} description`,
  `- **Source** : ${url}`,
  `- **Récupéré le** : ${fiche.recupere_le}`,
  bloc('Spécifications', (fiche.specs || []).map((x) => `- **${x.nom}** : ${x.valeurs.join(', ')}`)),
  bloc(
    'Variantes',
    (fiche.variantes || []).map((v) =>
      v.specs ? `- ${v.specs.join(' · ')}${v.prix ? ` — ${v.prix}` : ''}` : `- **${v.nom}** : ${v.valeurs.join(' · ')}`
    )
  ),
  '',
  '> Specs relevées sur la fiche fournisseur. À vérifier avant toute reprise dans une fiche produit :',
  '> on exige une description vraie (état, matière, origine, dimensions réelles).',
].filter((l) => l !== null).join('\n');
writeFileSync(join(out, 'fiche.md'), md + '\n');
console.log(`fiche: ${(fiche.specs || []).length} specs · ${(fiche.variantes || []).length} variantes`);

if (temu && temu.video.length) {
  console.log(`vidéo: ${await download(temu.video, join(out, 'video'))} fichier(s)`);
}
console.log('→ ' + out);
process.exit(0);
