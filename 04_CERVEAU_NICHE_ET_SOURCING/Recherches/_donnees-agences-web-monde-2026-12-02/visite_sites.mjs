// Visite le site de chaque agence candidate : capture ordinateur + mobile, et relevé des leviers de conversion
// (boutons au-dessus de la ligne de flottaison, téléphone, formulaire, étapes, prix, simulateur, avis, chat, prise de rendez-vous).
// Visite aussi la page de prix si le site en a une. Reprend là où il s'est arrêté.
// usage : node visite_sites.mjs candidats.json visites.json <dossier captures>
import { createRequire } from 'node:module';
import fs from 'node:fs';
const require = createRequire('C:/Users/redle/AppData/Local/npm-cache/_npx/9833c18b2d85bc59/node_modules/');
const { chromium, devices } = require('playwright-core');

const [, , IN, OUT, CAP] = process.argv;
const cands = JSON.parse(fs.readFileSync(IN, 'utf8'));
const res = fs.existsSync(OUT) ? JSON.parse(fs.readFileSync(OUT, 'utf8')) : {};
fs.mkdirSync(CAP, { recursive: true });
const sleep = ms => new Promise(r => setTimeout(r, ms));
const COOKIE = ['Tout accepter', 'Accepter tout', 'Accepter', "J'accepte", 'Accept all', 'Accept All', 'Accept', 'Allow all', 'I agree', 'Agree', 'Got it', 'OK', 'Alle akzeptieren', 'Aceptar', 'Accetta'];

async function fermerCookies(page) {
  for (const t of COOKIE) {
    const b = page.getByRole('button', { name: t, exact: true }).first();
    try { if (await b.count() && await b.isVisible()) { await b.click({ timeout: 2000 }); await sleep(800); return t; } } catch {}
  }
  return null;
}

const SIGNAUX = () => {
  const vh = window.innerHeight;
  const vis = el => { const r = el.getBoundingClientRect(); const s = getComputedStyle(el); return r.width > 0 && r.height > 0 && s.visibility !== 'hidden' && s.display !== 'none' && r.top < vh && r.bottom > 0; };
  const txt = document.body ? document.body.innerText : '';
  const liens = [...document.querySelectorAll('a,button')].map(a => ({ el: a, x: (a.innerText || a.getAttribute('aria-label') || '').trim().replace(/\s+/g, ' '), h: a.getAttribute('href') || '' })).filter(o => o.x && o.x.length < 50);
  const RX_CTA = /devis|quote|proposal|estimat|soumission|contact|book|réserv|rendez|call|appel|start|démarr|commencer|get started|let.?s talk|parlons|discuss|consult|free|gratuit|audit|projet|project|hire|work with/i;
  const ctaFold = [...new Set(liens.filter(o => vis(o.el) && RX_CTA.test(o.x + ' ' + o.h)).map(o => o.x))].slice(0, 8);
  const btn = liens.find(o => vis(o.el) && /devis|quote|proposal|estimat|contact|book|call|start|talk|parlons|projet|project|consult/i.test(o.x));
  let ctaStyle = null;
  if (btn) { const s = getComputedStyle(btn.el); ctaStyle = { radius: s.borderRadius, bg: s.backgroundColor, color: s.color, texte: btn.x }; }
  const forms = [...document.querySelectorAll('form')].map(f => ({ champs: f.querySelectorAll('input:not([type=hidden]),select,textarea').length, fold: vis(f) })).filter(f => f.champs > 1);
  const html = document.documentElement.outerHTML;
  const h1 = document.querySelector('h1');
  const fonte = el => el ? getComputedStyle(el).fontFamily.split(',')[0].replace(/["']/g, '').trim() : null;
  const res = performance.getEntriesByType('resource').reduce((s, e) => s + (e.transferSize || 0), 0);
  const nav = performance.getEntriesByType('navigation')[0];
  return {
    url: location.href, titre: document.title,
    h1: h1 ? h1.innerText.trim().replace(/\s+/g, ' ').slice(0, 140) : null,
    meta: (document.querySelector('meta[name=description]') || {}).content || null,
    ctaFold, ctaStyle,
    telFold: [...document.querySelectorAll('a[href^="tel:"]')].some(vis),
    tel: document.querySelectorAll('a[href^="tel:"]').length > 0,
    whatsapp: /wa\.me|api\.whatsapp/.test(html),
    forms, formFold: forms.some(f => f.fold),
    etapes: /step \d+ (of|\/)|étape \d+|\b1\s*\/\s*[3-9]\b.*question|multi-?step/i.test(txt) || /gform_page|multi-?step|step-indicator|progress-bar/i.test(html),
    prix: (txt.match(/(€|\$|£|CHF)\s?[0-9][0-9 .,kK]*|[0-9][0-9 .,]*\s?(€|\$|£|CHF)/g) || []).slice(0, 6),
    pagePrix: (liens.find(o => /pricing|tarif|prix|packages|forfait|nos-offres|formules|plans|pricing/i.test(o.h) || /^(pricing|tarifs|prix|packages|forfaits|nos offres|formules|plans)$/i.test(o.x)) || {}).h || null,
    simulateur: (liens.find(o => /calculat|estimat|simulat|configurat|cost-calculator|devis-en-ligne|quiz/i.test(o.h + ' ' + o.x)) || {}).h || null,
    avis: (txt.match(/[0-9][.,][0-9]\s*(\/\s*5|\s?★|stars?|étoiles)|[0-9][0-9,. ]*\+?\s*(avis|reviews|Google reviews|five-star|5-star|reseñas|Bewertungen)/gi) || []).slice(0, 5),
    widgetAvis: (html.match(/elfsight|trustindex|trustpilot|reviews\.io|judge\.me|embedsocial|birdeye|podium|grade\.us|clutch\.co\/widgets|sortlist/gi) || []).slice(0, 3),
    chat: (html.match(/intercom|crisp\.chat|tawk\.to|driftt|livechatinc|tidio|hs-scripts|zendesk|gorgias|chatbot/gi) || []).slice(0, 2),
    rdv: (html.match(/calendly|cal\.com|meetings\.hubspot|tidycal|savvycal|acuityscheduling/gi) || []).slice(0, 2),
    portfolio: /portfolio|réalisations|our work|case stud|projets|work\b/i.test(txt),
    mots: txt.split(/\s+/).length,
    fontes: { h1: fonte(h1), corps: fonte(document.body) },
    poidsKo: Math.round(res / 1024), domMs: nav ? Math.round(nav.domContentLoadedEventEnd) : null,
  };
};

const browser = await chromium.launch({ channel: 'chrome', headless: true });
for (const c of cands) {
  if (res[c.id]) continue;
  const r = { ...c };
  // ordinateur
  const ctx = await browser.newContext({ viewport: { width: 1440, height: 900 }, locale: 'fr-FR', userAgent: undefined });
  const page = await ctx.newPage();
  try {
    await page.goto(c.site, { timeout: 35000, waitUntil: 'domcontentloaded' });
    await sleep(5500);
    r.cookies = await fermerCookies(page);
    await sleep(1200);
    await page.screenshot({ path: `${CAP}/${c.id}-d.jpg`, type: 'jpeg', quality: 72 });
    r.signaux = await page.evaluate(SIGNAUX);
    // page de prix
    if (r.signaux.pagePrix && !r.signaux.pagePrix.startsWith('#')) {
      try {
        const u = new URL(r.signaux.pagePrix, page.url()).href;
        await page.goto(u, { timeout: 30000, waitUntil: 'domcontentloaded' });
        await sleep(4000);
        await fermerCookies(page);
        r.prixPage = await page.evaluate(() => {
          const t = document.body.innerText.replace(/\n{2,}/g, '\n');
          const i = t.search(/(€|\$|£|CHF)\s?[0-9]|[0-9]\s?(€|\$|£|CHF)/);
          return { url: location.href, extrait: i < 0 ? t.slice(0, 600) : t.slice(Math.max(0, i - 500), i + 1400) };
        });
        const el = page.locator('text=/(€|\\$|£)\\s?[0-9]|[0-9]\\s?(€|\\$|£)/').first();
        if (await el.count()) { await el.scrollIntoViewIfNeeded({ timeout: 3000 }).catch(() => {}); await sleep(1500); }
        await page.screenshot({ path: `${CAP}/${c.id}-p.jpg`, type: 'jpeg', quality: 72 });
      } catch (e) { r.prixPage = { erreur: e.message.slice(0, 100) }; }
    }
  } catch (e) { r.erreur = e.message.slice(0, 160); }
  await ctx.close();
  // mobile
  if (!r.erreur) {
    const m = await browser.newContext({ ...devices['iPhone 13'], locale: 'fr-FR' });
    const p = await m.newPage();
    try {
      await p.goto(c.site, { timeout: 35000, waitUntil: 'domcontentloaded' });
      await sleep(5000);
      await fermerCookies(p);
      await sleep(1000);
      await p.screenshot({ path: `${CAP}/${c.id}-m.jpg`, type: 'jpeg', quality: 72 });
      r.mobile = await p.evaluate(() => {
        const vh = window.innerHeight;
        const vis = el => { const b = el.getBoundingClientRect(); return b.width > 0 && b.height > 0 && b.top < vh && b.bottom > 0; };
        const fixes = [...document.querySelectorAll('a,button')].filter(el => vis(el) && /fixed|sticky/.test(getComputedStyle(el.closest('[style],header,nav,div') || el).position));
        return {
          telFold: [...document.querySelectorAll('a[href^="tel:"]')].some(vis),
          ctaFold: [...new Set([...document.querySelectorAll('a,button')].filter(vis).map(a => (a.innerText || '').trim()).filter(x => x && x.length < 40 && /devis|quote|contact|call|appel|book|start|talk|projet|project|estimat/i.test(x)))].slice(0, 5),
          debordement: document.documentElement.scrollWidth > window.innerWidth + 5,
        };
      });
    } catch (e) { r.mobileErreur = e.message.slice(0, 100); }
    await m.close();
  }
  res[c.id] = r;
  fs.writeFileSync(OUT, JSON.stringify(res, null, 1));
  console.log(new Date().toTimeString().slice(0, 8), c.id, r.erreur ? 'ERREUR ' + r.erreur.slice(0, 60) : 'ok');
}
console.log('FINI');
await browser.close();
process.exit(0);
