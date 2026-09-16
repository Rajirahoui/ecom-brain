// Génère fiche-pc.dc.html et fiche-mobile.dc.html pour chaque produit, à partir de la
// maquette validée le 2026-09-07. Chaque substitution est vérifiée : si un motif de la
// maquette ne correspond plus, le script échoue au lieu de produire une page qui garde
// la copie de démonstration (suspension travertin, table de 160 cm, etc.).
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { PRODUCTS } from './products.data.mjs';

const here = path.dirname(fileURLToPath(import.meta.url));
const validated = path.join(here, '..', 'maquette-src', 'valide', '2026-09-07-fiche-produit');

let context = '';
const fail = (label, extra) => { throw new Error(`[${context}] substitution « ${label} » : ${extra}`); };

function count(text, pattern) {
  if (typeof pattern === 'string') return text.split(pattern).length - 1;
  const m = text.match(new RegExp(pattern.source, pattern.flags.includes('g') ? pattern.flags : pattern.flags + 'g'));
  return m ? m.length : 0;
}

// Remplace en exigeant un nombre d'occurrences exact (1 par défaut).
function sub(text, pattern, replacement, label, expected = 1) {
  const n = count(text, pattern);
  if (n !== expected) fail(label, `${n} occurrence(s) trouvée(s), ${expected} attendue(s)`);
  if (typeof pattern === 'string') return text.split(pattern).join(replacement);
  return text.replace(new RegExp(pattern.source, pattern.flags.includes('g') ? pattern.flags : pattern.flags + 'g'), replacement);
}

// Remplace au moins une occurrence, sans en fixer le nombre.
function subAll(text, pattern, replacement, label) {
  const n = count(text, pattern);
  if (n < 1) fail(label, 'aucune occurrence trouvée');
  if (typeof pattern === 'string') return text.split(pattern).join(replacement);
  return text.replace(new RegExp(pattern.source, pattern.flags.includes('g') ? pattern.flags : pattern.flags + 'g'), replacement);
}

const lit = (value, indent = 6) => JSON.stringify(value, null, 2).split('\n').join(`\n${' '.repeat(indent)}`);
const rows = entries => entries.map(([k, v]) => ({ k, v }));
const esc = s => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');

const KINDS = ['disc', 'cord', 'lip', 'inner', 'box', 'cloth'];

// Un nom de fichier nu vit dans le dossier du produit ; un chemin relatif (../carrousels/...)
// pointe vers une serie generee et se prend tel quel.
const asset = (p, file) => file.includes('/')
  ? `../../assets/products/${p.assetDir}/${file}`.replace(`products/${p.assetDir}/../`, '')
  : `../../assets/products/${p.assetDir}/${file}`;

function views(p) {
  if (p.views.length > 9) fail('galerie', `${p.views.length} vues : la maquette validée en accepte 9 au maximum`);
  return p.views.map(([file, cap, alt]) => ({ src: asset(p, file), cap, tag: cap, alt }));
}

function sizes(p, mobile) {
  return p.sizes.map(s => ({
    key: s.key, label: s.label, forWhat: s.forWhat, cm: s.cm,
    table: s.table, note: s.note, px: mobile ? s.pxMobile : s.pxPc
  }));
}

function crossSellFor(p) {
  const others = PRODUCTS.filter(o => o.dir !== p.dir);
  const ordered = others.filter(o => o.category === p.category).concat(others.filter(o => o.category !== p.category));
  return ordered.slice(0, 4).map(o => ({
    material: o.category, name: o.name,
    src: `../../assets/products/${o.assetDir}/${o.views[0][0]}`, alt: o.views[0][2]
  }));
}

// Sur mobile, la colonne des puces fait 324 px a 15 px : au-dela de 42 caracteres,
// la puce passe sur deux lignes. Mesure faite au rendu, pas estimee.
const BULLET_MAX = 42;

// Le canvas n'inline une image que si son src est un nom de fichier litteral :
// un src passe par un trou ({{t.src}}) reste vide. On ecrit donc les vues en dur,
// et on ne pilote que leur affichage par un style, qui, lui, peut etre un trou.
const shots = (p, fit, indent) => views(p).map((v, i) =>
  `${' '.repeat(indent)}<img src="${v.src}" alt="${esc(v.alt)}" style="{{shots.${i}.${fit}}}">`).join('\n');

const thumbList = (p, indent, tag) => views(p).map((v, i) => {
  const pad = ' '.repeat(indent);
  const label = tag
    ? `\n${pad}  <div style="position: absolute; left: 0; right: 0; bottom: 4px; text-align: center; font-size: 9px; letter-spacing: .08em; text-transform: uppercase; color: #8A7A63;">${esc(v.tag)}</div>`
    : '';
  return `${pad}<div class="thumb tap" style="{{thumbs.${i}.style}}" onClick="{{thumbs.${i}.pick}}">\n${pad}  <img src="${v.src}" alt="${esc(v.alt)}" style="width: 100%; height: 100%; object-fit: cover; display: block;">${label}\n${pad}</div>`;
}).join('\n');

// Deroule une boucle sc-for en markup litteral : indispensable des qu'elle porte
// un src d'image, que le canvas ne resout pas depuis un trou.
function expandFor(text, listName, items) {
  const open = new RegExp(`( *)<sc-for list="\\{\\{${listName}\\}\\}" as="(\\w+)"[^>]*>\\n([\\s\\S]*?)\\n *<\\/sc-for>`);
  const m = open.exec(text);
  if (!m) return null;
  const [whole, pad, as, body] = m;
  const rendered = items.map(item => body.replace(new RegExp(`\\{\\{${as}\\.(\\w+)\\}\\}`, 'g'),
    (_, key) => esc(item[key] === undefined ? '' : String(item[key])))).join('\n');
  return text.slice(0, m.index) + rendered + text.slice(m.index + whole.length);
}

// Zoom : les vues empilees a la verticale, dans une colonne qui defile.
const zoomColumn = (p, indent, maxWidth) => views(p).map(v =>
  `${' '.repeat(indent)}<img src="${v.src}" alt="${esc(v.alt)}" style="width: 100%; max-width: ${maxWidth}; display: block; margin: 0 auto;">`).join('\n');

function render(template, p, mobile) {
  for (const b of p.bullets) {
    if (b.length > BULLET_MAX) fail('puces bénéfice', `« ${b} » fait ${b.length} caractères, ${BULLET_MAX} au maximum`);
  }

  let out = template;
  const V = views(p);
  const cross = crossSellFor(p);

  // — vente croisée et panier : de vraies pièces, avec leur photo ------------
  out = subAll(out, /<div class="xart" style="\{\{x\.artStyle\}\}">\n\s+<div style="\{\{x\.cordStyle\}\}"><\/div>\n\s+<div style="\{\{x\.domeStyle\}\}"><\/div>\n\s+<div style="\{\{x\.lipStyle\}\}"><\/div>\n\s+<\/div>|<div style="\{\{x\.artStyle\}\}"><div style="\{\{x\.cordStyle\}\}"><\/div><div style="\{\{x\.domeStyle\}\}"><\/div><div style="\{\{x\.lipStyle\}\}"><\/div><\/div>/,
    '<img src="{{x.src}}" alt="{{x.alt}}" style="position: absolute; inset: 0; width: 100%; height: 100%; object-fit: contain;">',
    'photo de vente croisée');
  out = subAll(out, /(<div style="font-size: 1[46]px;">)\[NOM DU PRODUIT\](<\/div>\n\s+<div style="font-size: 1[46]px;">)\[PRIX\] €/,
    '$1{{x.name}}$2PRIX À FIXER', 'carte de vente croisée');
  if (!mobile) out = subAll(out, />Toutes les suspensions</, '>Toutes les pièces<', 'lien de vente croisée');
  out = subAll(out, /<div style="position: absolute; left: 50%; top: 1[0-9]px; transform: translateX\(-50%\);">\n?\s*<div style="\{\{a\.domeStyle\}\}"><\/div><div style="\{\{a\.lipStyle\}\}"><\/div>\n?\s*<\/div>/,
    '<img src="{{a.src}}" alt="{{a.alt}}" style="position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover;">',
    'photo du panier');

  // — identité, prix, catégorie ------------------------------------------------
  out = subAll(out, '[NOM DU PRODUIT]', p.name, 'nom du produit');
  out = subAll(out, '[PRIX]', 'PRIX À FIXER', 'prix');
  out = subAll(out, /PRIX À FIXER ?€/g, 'PRIX À FIXER', 'euro orphelin');
  out = sub(out, "this.state = { navOpen: false, view: 0, material: 'travertin'",
    `this.state = { navOpen: false, view: 0, material: '${p.defaultColor}'`, 'état initial (desktop)', mobile ? 0 : 1);
  out = sub(out, "material: 'travertin'", `material: '${p.defaultColor}'`, 'état initial (mobile)', mobile ? 1 : 0);

  // — palette de couleurs -----------------------------------------------------
  out = subAll(out, /  mat\(key\) \{[\s\S]*?\n  \}\n\n  dome/,
    `  mat(key) {\n    return ${lit(p.colors, 4)}[key];\n  }\n\n  dome`, 'table des couleurs');
  out = subAll(out, "['travertin', 'albatre', 'ceramique', 'verre', 'laiton']",
    lit(Object.keys(p.colors), 0), 'listes de couleurs');

  // — tailles, vues -----------------------------------------------------------
  out = subAll(out, /    var SIZES = \[[\s\S]*?\n    \];/, `    var SIZES = ${lit(sizes(p, mobile), 4)};`, 'tailles');
  out = subAll(out, /    var VIEWS = \[[\s\S]*?\n    \];/, `    var VIEWS = ${lit(V, 4)};`, 'vues');

  // — libellés des sélecteurs -------------------------------------------------
  out = subAll(out, />Matière</g, `>${esc(p.colorLabel)}<`, 'libellé sélecteur couleur');
  out = subAll(out, />Diamètre</g, `>${esc(p.sizeLabel)}<`, 'libellé sélecteur taille');
  out = subAll(out, /'Ø ' \+ cur\.cm \+ ' cm'/g, 'cur.label', 'libellé de taille calculé');

  // — echelle typographique du fold : titre et prix moins imposants ---------
  // Titre et prix passent en Jost : le serif de la maquette n'a pas convaincu Raji.
  out = subAll(out, mobile ? /font-family: Marcellus, Georgia, serif; font-weight: 400; font-size: 28px; line-height: 1\.14;">/ : /font-family: Marcellus, Georgia, serif; font-weight: 400; font-size: 36px; line-height: 1\.12;">/,
    mobile ? "font-family: Jost, 'Helvetica Neue', sans-serif; font-weight: 400; font-size: 23px; line-height: 1.28; letter-spacing: -0.005em;\">"
           : "font-family: Jost, 'Helvetica Neue', sans-serif; font-weight: 400; font-size: 28px; line-height: 1.26; letter-spacing: -0.005em;\">",
    'police et taille du titre');
  out = subAll(out, mobile ? /<div style="font-family: Marcellus, Georgia, serif; font-size: 28px;">/ : /<div style="font-size: 32px; font-family: Marcellus, Georgia, serif;">/,
    mobile ? '<div style="font-family: Jost, \'Helvetica Neue\', sans-serif; font-weight: 400; font-size: 21px;">'
           : '<div style="font-family: Jost, \'Helvetica Neue\', sans-serif; font-weight: 400; font-size: 23px;">',
    'police et taille du prix');

  // — l'accroche courte est retiree du fold ---------------------------------
  out = subAll(out, /\n\s*<p style="margin: (?:0|2px 0 0); font-size: 1[56]px; color: #554C41; line-height: 1\.6;">\{\{shortDesc\}\}<\/p>\n/,
    '\n', 'accroche courte');

  // — plus de tiret cadratin dans la copie visible ---------------------------
  out = subAll(out, /avis — nous /, 'avis : nous ', 'mention avis');
  if (mobile) out = subAll(out, /Lun — ven/, 'Lun à ven', 'horaires du pied de page');
  out = subAll(out, /9h — 18h/g, '9h à 18h', 'horaires');
  out = subAll(out, /\[SECTION AVIS — s'active/, "[SECTION AVIS : s'active", 'encart avis');
  out = subAll(out, /© 2026 Estrora — Rue des Eburons/, '© 2026 Estrora, Rue des Eburons', 'mentions du pied de page');
  if (!mobile) out = subAll(out, ' — {{viewCaption}}', ', {{viewCaption}}', 'légende du zoom');

  // — titre, accroche, puces, badges -----------------------------------------
  out = subAll(out, /\{\{materialLabel\}\}<\/h1>|— Ø \{\{sizeCm\}\} cm \| \{\{materialLabel\}\}/,
    '', 'titre h1 (nettoyage)');
  out = subAll(out, new RegExp(`${p.name.replace(/[.*+?^${}()|[\\]\\\\]/g, '\\\\$&')}\\s*</h1>`),
    `${esc(p.heading)}</h1>`, 'titre h1');
  out = subAll(out, /shortDesc: '[^']*',/, `shortDesc: ${JSON.stringify(p.shortDesc)},`, 'accroche');
  out = subAll(out, /(\n\s{6}bullets: )\[[\s\S]*?\n\s{6}\],/, `$1${lit(p.bullets.map(text => ({ text })))},`, 'puces bénéfice');
  // Les caracteristiques restent dans la section Caracteristiques : la bande de
  // badges de spec est retiree du fold.
  out = subAll(out, /(\n\s{6}specBadges: )\[[\s\S]*?\n\s{6}\],/, '$1[],', 'badges');
  out = subAll(out, /\n\s*<div style="display: flex; flex-wrap: wrap; gap: [78]px;[^"]*">\n\s*<sc-for list="\{\{specBadges\}\}"[\s\S]*?<\/sc-for>\n\s*<\/div>\n/,
    '\n', 'bande de badges');

  // — cartes déroulantes, détails, engagements, FAQ ---------------------------
  const infos = [
    { title: 'Description', lines: p.descriptionLines.map(text => ({ text })) },
    { title: 'Expédition et retours', lines: p.infosShipping.map(text => ({ text })) },
    { title: 'Garantie', lines: p.infosWarranty.map(text => ({ text })) }
  ];
  out = subAll(out, /(\s+infos: \(function \(\) \{\n\s+var I = )\[[\s\S]*?\n\s+\];/, `$1${lit(infos, 8)};`, 'cartes déroulantes');
  out = subAll(out, /(\s+details: \(function \(\) \{\n\s+var D = )\[[\s\S]*?\n\s+\];/,
    `$1${lit(p.details.map(([title, body], i) => ({ title, body, kind: KINDS[i % KINDS.length] })), 8)};`, 'détails d’usage');
  out = subAll(out, /(\n\s{6}engagements: )\[[\s\S]*?\n\s{6}\],/, `$1${lit(ENGAGEMENTS)},`, 'engagements');

  // — panier : pas de vente croisée tant que le catalogue n'est pas figé ------
  const addons = cross.slice(0, 2).map(x => ({ title: x.name, src: x.src, alt: x.alt }));
  out = subAll(out, /cartAddons: \(function \(\) \{[\s\S]*?\n\s+\}\)\(\),/,
    `cartAddons: ${lit(addons)}.map(function (a) {\n        return { title: a.title, src: a.src, alt: a.alt, add: function () {} };\n      }),`,
    'ventes additionnelles panier');
  out = subAll(out, /crossSell: \[[\s\S]*?\n\s+\}\),?\n/, `crossSell: ${lit(cross)},\n`, 'vente croisée');
  out = subAll(out, /Choisissez une matière et un diamètre, puis (?:touchez Ajouter|ajoutez la pièce)\. La livraison est offerte dès le premier article\./,
    esc(p.emptyCartText), 'panier vide');
  out = subAll(out, /<span>Livraison<\/span><span style="color: #8A6220;">Offerte<\/span>/,
    '<span>Livraison</span><span>À confirmer</span>', 'ligne livraison du panier');
  out = subAll(out, />Voir les suspensions</, `>${esc(p.emptyCartButton)}<`, 'bouton panier vide');

  out = subAll(out, />Lampes à poser</g, '>Abat-jour<', 'navigation (abat-jour)');
  out = subAll(out, />Par matière</, `>${esc(p.colorLabel)}<`, 'entête du menu couleurs');

  // — bloc garantie sous le bouton -------------------------------------------
  out = subAll(out, />Pas le bon diamètre \? On la reprend\.</, `>${esc(p.guarantee.title)}<`, 'titre garantie');
  out = subAll(out, /C’est la seule vraie raison de renvoyer une suspension\. Vous avez 14 jours[^<]*|14 jours, renvoi à notre charge, sans condition de montant\. Et si vous nous écrivez avant[^<]*/,
    esc(p.guarantee.body), 'texte garantie');

  // — simulateur d'échelle ----------------------------------------------------
  out = subAll(out, />Le bon diamètre</, `>${esc(p.scale.kicker)}<`, 'accroche simulateur');
  out = subAll(out, />Voyez-la au-dessus de votre table</, `>${esc(p.scale.title)}<`, 'titre simulateur');
  out = subAll(out, /C'est l'erreur la plus fréquente à l'achat d'une suspension[^<]*|La table dessinée fait 160 cm, la taille d'une table pour six\./,
    esc(p.scale.intro), 'introduction simulateur');
  out = subAll(out, />table 160 cm</, `>${esc(p.scale.reference)}<`, 'repère d’échelle');
  out = subAll(out, /note: s\.key === 's'[\s\S]*?,\n(\s+)style:/, 'note: s.note,\n$1style:', 'note des tailles');
  out = subAll(out, /scaleVerdict: st\.size === 's'[\s\S]*?,\n(\s+)([a-zA-Z]+):/,
    `scaleVerdict: (SIZES.filter(function (s) { return s.key === st.size; })[0] || {}).verdict || '',\n$1$2:`, 'verdict d’échelle');
  out = subAll(out, /(\n\s+)<div class="lamp" style="\{\{scaleLampStyle\}\}">\n\s+<div style="\{\{scaleDomeStyle\}\}"><\/div>\n\s+<div style="\{\{scaleLipStyle\}\}"><\/div>\n\s+<\/div>/,
    `$1<div class="lamp" style="{{scaleLampStyle}}"><img src="{{scaleImage}}" alt="{{scaleAlt}}" style="width: 100%; display: block;"></div>`,
    'objet du simulateur');

  // — bénéfices ---------------------------------------------------------------
  out = subAll(out, />Une lumière qui ne pique pas</, `>${esc(p.benefits[0][0])}<`, 'bénéfice 1 (titre)');
  out = subAll(out, />Trois diamètres, pas trente</, `>${esc(p.benefits[1][0])}<`, 'bénéfice 2 (titre)');
  out = subAll(out, /On ne vend que les trois formats qui correspondent à une vraie pièce[^<]*|Un chevet, une table, un volume\. Le reste ne sert qu'à gonfler un catalogue\./,
    esc(p.benefits[1][1]), 'bénéfice 2 (texte)');
  out = subAll(out, />Le délai est écrit, pas suggéré</, `>${esc(p.benefits[2][0])}<`, 'bénéfice 3 (titre)');
  out = subAll(out, /Préparation et acheminement sont annoncés séparément\. Vous savez ce qui dépend de nous et ce qui dépend du transporteur\.|Vous savez ce qui dépend de nous et ce qui dépend du transporteur\./,
    esc(p.benefits[2][1]), 'bénéfice 3 (texte)');

  // — galerie : la colonne de vignettes ne doit pas dépasser l'image principale --
  if (mobile) {
    out = sub(out, '<div style="display: flex; flex-direction: column; gap: 8px; width: 58px; flex-shrink: 0;">',
      '<div style="display: flex; flex-direction: column; gap: 8px; width: 58px; flex-shrink: 0; max-height: 322px; overflow-y: auto;">',
      'colonne de vignettes');
  } else {
    out = sub(out, '<div style="display: flex; flex-direction: column; gap: 14px;">\n        <sc-for list="{{thumbs}}"',
      '<div style="display: flex; flex-direction: column; gap: 14px; max-height: 560px; overflow-y: auto;">\n        <sc-for list="{{thumbs}}"',
      'colonne de vignettes');
  }

  // — bandeau de tête sur la fiche mobile : la maquette validée n'en avait pas
  if (mobile) {
    out = subAll(out, /(\n  <!-- HEADER)/,
      '\n  <!-- BANDEAU -->\n  <div style="display: flex; align-items: center; justify-content: center; height: 40px; padding: 0 16px; background: #241F19; color: #EFE7DA; font-size: 11px; letter-spacing: 0.06em; text-transform: uppercase; text-align: center;">Livraison gratuite</div>\n$1',
      'bandeau de tête (mobile)');
  }

  // — promesses de service : rien qui ne soit pas encore décidé ---------------
  // La maquette validée porte des promesses de démonstration (livraison offerte,
  // expédition sous 2 jours). Tant que le mode d'approvisionnement et la politique
  // tarifaire ne sont pas arrêtés, elles sont neutralisées sur les fiches produit.
  out = sub(out, />Livraison offerte</g, '>Livraison<', 'bandeau livraison', 2);
  out = sub(out, />France et Belgique</g, '>Frais affichés avant paiement<', 'bandeau zone de livraison', 2);
  out = sub(out, />Retour gratuit sous 14 jours</g, '>Rétractation sous 14 jours<', 'bandeau retours', 2);
  out = sub(out, />Renvoi à notre charge</g, '>Droit légal, sans justification<', 'bandeau frais de retour', 2);
  out = sub(out, />Expédition sous 2 jours</g, '>Délai d’expédition<', 'bandeau expédition', 2);
  out = sub(out, />Jours ouvrés</g, '>À confirmer avant mise en ligne<', 'bandeau délai', 2);
  if (mobile) {
    out = subAll(out, / · livraison offerte</, ' · frais affichés au panier<', 'barre fixe mobile');
  }
  out = subAll(out, /Livraison offerte, sans minimum de commande/, 'Frais de livraison affichés au panier', 'panier livraison');
  out = subAll(out, /Retours gratuits sous 14 jours · Paiement chiffré/, 'Rétractation sous 14 jours · Paiement chiffré', 'pied de panier');
  if (!mobile) {
    out = subAll(out, /<span>Livraison offerte en France et en Belgique<\/span><span style="opacity: 0\.35;">\/<\/span><span>Retours gratuits sous 14 jours<\/span>/,
      '<span>Livraison gratuite</span>', 'bandeau de tête');
  }

  // — trois sections pleine largeur : une image, un texte, en alternance -----
  // Format releve sur les huit fiches concurrentes disequees le 07/09 : un bloc de
  // preuve = un visuel plein cadre + un texte court, jamais trois colonnes serrees.
  if (p.sections && p.sections.length === 3) {
    const bodies = [
      p.colors[p.defaultColor].pitch,
      p.benefits[1][1],
      p.benefits[2][1]
    ];
    const sections = p.sections.map(([file, alt], i) => {
      const n = String(i + 1).padStart(2, '0');
      const image = mobile
        ? `      <div style="position: relative; aspect-ratio: 1 / 1; overflow: hidden; background: #F3EDE2;"><img src="${asset(p, file)}" alt="${esc(alt)}" style="position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover;"></div>`
        : `      <div style="position: relative; aspect-ratio: 1 / 1; overflow: hidden; background: #F3EDE2;"><img src="${asset(p, file)}" alt="${esc(alt)}" style="position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover;"></div>`;
      const text = mobile
        ? `      <div style="display: flex; flex-direction: column; gap: 12px; padding: 28px 20px 34px;">
        <div style="font-size: 11px; letter-spacing: .22em; text-transform: uppercase; color: #8A6220;">${n}</div>
        <h2 style="margin: 0; font-family: Marcellus, Georgia, serif; font-weight: 400; font-size: 26px; line-height: 1.22;">${esc(p.benefits[i][0])}</h2>
        <p style="margin: 0; font-size: 15px; line-height: 1.7; color: #554C41;">${esc(bodies[i])}</p>
      </div>`
        : `      <div style="display: flex; flex-direction: column; justify-content: center; gap: 20px; padding: 0 96px;">
        <div style="font-size: 12px; letter-spacing: .22em; text-transform: uppercase; color: #8A6220;">${n}</div>
        <h2 style="margin: 0; font-family: Marcellus, Georgia, serif; font-weight: 400; font-size: 34px; line-height: 1.2;">${esc(p.benefits[i][0])}</h2>
        <p style="margin: 0; font-size: 17px; line-height: 1.75; color: #554C41; max-width: 460px;">${esc(bodies[i])}</p>
      </div>`;
      const inner = mobile ? `${image}\n${text}` : (i % 2 === 0 ? `${image}\n${text}` : `${text}\n${image}`);
      const wrap = mobile
        ? '<div style="display: flex; flex-direction: column; border-top: 1px solid #E6DED1;">'
        : '<div style="display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); border-top: 1px solid #E6DED1;">';
      return `    ${wrap}\n${inner}\n    </div>`;
    }).join('\n');
    const band = mobile
      ? /  <!-- BENEFICES -->\n  <div style="display: flex; flex-direction: column; margin-top: 44px[\s\S]*?\n  <\/div>\n\n\n  <!-- LES DETAILS -->/
      : /  <!-- BENEFICES -->\n  <div style="display: grid; grid-template-columns: repeat\(3[\s\S]*?\n  <\/div>\n\n\n  <!-- LES DETAILS -->/;
    out = subAll(out, band, `  <!-- SECTIONS -->\n${sections}\n\n\n  <!-- LES DETAILS -->`, 'sections pleine largeur');
  }

  // — cadres carres : les visuels sont carres, les cadres doivent l'etre aussi
  out = subAll(out, mobile ? /(<div class="tap" style="position: relative; flex-grow: 1; )height: 322px;/ : /(<div class="zoomable" style="position: relative; )height: 560px;/,
    '$1aspect-ratio: 1 / 1;', 'cadre de l’image principale');
  out = subAll(out, mobile ? /(position: relative; )height: 190px;( background: #FFFFFF)/ : /(class="xframe" style="position: relative; )height: 300px;( background: #FFFFFF)/,
    '$1aspect-ratio: 1 / 1;$2', 'cadres de vente croisée');

  // — image principale, vignettes, zoom, simulateur ---------------------------
  const thumbImg = '<img src="{{t.src}}" alt="{{t.alt}}" style="width: 100%; height: 100%; object-fit: cover; display: block;">';
  const imgVals = `      viewCaption: VIEWS[st.view].cap,
      mainImage: VIEWS[st.view].src,
      mainAlt: VIEWS[st.view].alt,
      scaleImage: VIEWS[0].src,
      scaleAlt: VIEWS[0].alt,
      prevView: function () { self.setState({ view: (st.view + VIEWS.length - 1) % VIEWS.length }); },
      nextView: function () { self.setState({ view: (st.view + 1) % VIEWS.length }); },
      shots: VIEWS.map(function (v, i) {
        return {
          cover: 'position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; display: ' + (i === st.view ? 'block' : 'none') + ';',
          contain: 'position: absolute; inset: 0; width: 100%; height: 100%; object-fit: contain; display: ' + (i === st.view ? 'block' : 'none') + ';'
        };
      }),`;
  out = subAll(out, /      viewCaption: VIEWS\[st\.view\]\.cap,/, imgVals, 'valeurs d’image');

  if (mobile) {
    // Barre d'achat collante : la vraie photo et une seule ligne de prix.
    out = subAll(out, /<div style="position: absolute; left: 50%; top: 14px; transform: translateX\(-50%\);">\n\s*<div style="\{\{miniDomeStyle\}\}"><\/div><div style="\{\{miniLipStyle\}\}"><\/div>\n\s*<\/div>/,
      '<img src="{{mainImage}}" alt="{{mainAlt}}" style="position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover;">',
      'vignette de la barre d’achat');
    out = subAll(out, /PRIX À FIXER · frais affichés au panier/, 'PRIX À FIXER', 'prix de la barre d’achat');
    out = subAll(out, /© 2026 Estrora, Rue des Eburons 66, Boîte 01, 4000 Liège</,
      '© 2026 Estrora, Rue des Eburons 66, Boîte 01, 4000 Liège, Belgique<', 'mentions du pied de page mobile');
    // Les surcouches se calent sur la hauteur du cadre : dans un artboard de 7 900 px,
    // « inset: 0 » etire le menu sur toute la page. On les borne a un ecran de telephone.
    // Un artboard deplie prend la largeur de la fenetre : une surcouche en
    // « left: 0; right: 0 » s'etale avec lui. On la cale sur les 390 px du telephone.
    out = subAll(out, /position: fixed; inset: 0;/g,
      'position: fixed; top: 0; left: 50%; transform: translateX(-50%); width: 390px; height: 844px; max-height: 100%;',
      'surcouches mobiles');

    // Le menu du site n'a pas a porter les variantes de la piece affichee.
    out = subAll(out, /\n\s*<div style="display: flex; flex-direction: column; gap: 14px; padding: 30px 20px;">\n\s*<div style="font-size: 11px[^"]*">[^<]*<\/div>[\s\S]*?<\/sc-for>\n\s*<\/div>\n\s*<\/div>\n/,
      '\n', 'variantes dans le menu mobile');

    out = subAll(out, /    var SPECS = \[[\s\S]*?\n    \];/, `    var SPECS = ${lit(rows(p.specs), 4)};`, 'caractéristiques');
    out = subAll(out, /    var CARTON = \[[\s\S]*?\n    \];/, `    var CARTON = ${lit(rows(p.carton), 4)};`, 'contenu du carton');
    out = subAll(out, /    var POSE = \[[\s\S]*?\n    \];/, `    var POSE = ${lit(rows(p.pose), 4)};`, 'installation');
    out = subAll(out, /    var FAQ = \[[\s\S]*?\n    \];/, `    var FAQ = ${lit(p.faqs.map(([q, a]) => ({ q, a })), 4)};`, 'FAQ');
    out = subAll(out, /      thumbs: VIEWS\.map\(function \(v, i\) \{[\s\S]*?\n      \}\),/,
      `      thumbs: VIEWS.map(function (v, i) {
        return {
          src: v.src, alt: v.alt, cap: v.cap,
          style: 'position: relative; width: 100%; aspect-ratio: 1 / 1; flex: 0 0 auto; overflow: hidden; background: #FFFFFF; border: 1px solid ' + (i === st.view ? '#8A6220' : '#E6DED1') + ';',
          dotStyle: 'width: ' + (i === st.view ? '18px' : '6px') + '; height: 6px; border-radius: 3px; background: ' + (i === st.view ? '#8A6220' : '#D6CBB9') + '; transition: width .2s ease;',
          pick: function () { self.setState({ view: i }); }
        };
      }),`, 'vignettes');
    out = subAll(out, /      <sc-for list="\{\{thumbs\}\}"[\s\S]*?<\/sc-for>/,
      thumbList(p, 6, false), 'vignettes verticales');
    out = subAll(out, /      <div class="stage"[\s\S]*?      <\/div>\n      <div style="position: absolute; left: 12px; top: 12px;/,
      `${shots(p, 'cover', 6)}\n      <div style="position: absolute; left: 12px; top: 12px;`, 'image principale');
    out = subAll(out, /<div style="\{\{zoomLampStyle\}\}">[\s\S]*?\{\{zoomLipStyle\}\}"><\/div>\n\s+<\/div>/,
      zoomColumn(p, 10, mobile ? '100%' : '900px'), 'zoom');
  } else {
    out = subAll(out, /      specs: \[[\s\S]*?\n      \],/, `      specs: ${lit(rows(p.specs))},`, 'caractéristiques');
    out = subAll(out, /(\s+faqs: \(function \(\) \{\n\s+var F = )\[[\s\S]*?\n\s+\];/,
      `$1${lit(p.faqs.map(([q, a]) => ({ q, a })), 8)};`, 'FAQ');
    out = subAll(out, /    var thumbs = VIEWS\.map\(function \(v, i\) \{[\s\S]*?\n    \}\);/,
      `    var thumbs = VIEWS.map(function (v, i) {\n      return {\n        tag: v.tag, src: v.src, alt: v.alt,\n        style: 'position: relative; width: 100%; aspect-ratio: 1 / 1; flex: 0 0 auto; overflow: hidden; background: #FFFFFF; border: 1px solid ' + (i === st.view ? '#8A6220' : '#E6DED1') + ';',\n        pick: function () { self.setState({ view: i }); }\n      };\n    });`, 'vignettes');
    out = subAll(out, /        <sc-for list="\{\{thumbs\}\}"[\s\S]*?<\/sc-for>/,
      thumbList(p, 8, true), 'vignettes verticales');
    out = subAll(out, /        <div class="stage"[\s\S]*?        <div style="\{\{grainStyle\}\}"><\/div>/,
      shots(p, 'cover', 8), 'image principale');

    // Fleches de carrousel, posees a gauche et a droite de l'image.
    const arrow = (side, handler, path) => `        <div class="tap" style="position: absolute; ${side}: 20px; top: 50%; transform: translateY(-50%); z-index: 3; display: flex; align-items: center; justify-content: center; width: 42px; height: 42px; background: rgba(250,246,239,.92); border: 1px solid #E1D8C8;" onClick="{{${handler}}}"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#554C41" stroke-width="1.5"><path d="${path}"/></svg></div>`;
    out = subAll(out, /(        <div style="position: absolute; left: 22px; bottom: 22px; padding: 8px 14px;)/,
      `${arrow('left', 'prevView', 'M15 5l-7 7 7 7')}\n${arrow('right', 'nextView', 'M9 5l7 7-7 7')}\n$1`,
      'flèches de carrousel');

    // La loupe et le zoom n'existent qu'en mobile : en desktop, l'image est deja
    // grande, et le survol suffit.
    out = subAll(out, /\n *<div class="zoombtn"[\s\S]*?<\/div>/, '', 'bouton loupe (desktop)');
    out = subAll(out, /(<div class="zoomable" style="position: relative; aspect-ratio: 1 \/ 1; overflow: hidden;) cursor: zoom-in;(") onClick="\{\{openZoom\}\}"/,
      '$1$2', 'ouverture du zoom (desktop)');
    out = subAll(out, /\n  <!-- ZOOM[^\n]*\n  <sc-if value="\{\{zoomOpen\}\}"[\s\S]*?\n  <\/sc-if>\n/, '\n', 'surcouche de zoom (desktop)');

    // desktop : fil d'ariane, carton et installation sont écrits en dur dans le HTML
    out = subAll(out, /<span class="tap">Suspensions<\/span><span style="opacity: \.5;">\/<\/span><span>\{\{materialLabel\}\}<\/span>/,
      `<span class="tap">${esc(p.category)}</span><span style="opacity: .5;">/</span><span>{{materialLabel}}</span>`, 'fil d’Ariane');
    const cartonCells = p.carton.map(([k, v]) =>
      `<div style="display: flex; align-items: center; gap: 12px; padding: 16px; border: 1px solid #E6DED1; font-size: 15px;"><svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="#8A6220" stroke-width="1.4"><path d="M4 12.5 9.5 18 20 7"/></svg>${esc(k)} : ${esc(v)}</div>`
    ).join('\n          ');
    out = subAll(out, /<div style="display: flex; align-items: center; gap: 12px; padding: 16px; border: 1px solid #E6DED1; font-size: 15px;"><svg width="17"[\s\S]*?La notice, en français<\/div>/,
      cartonCells, 'grille contenu du carton');
    out = subAll(out, /Ampoule : \[À COMPLÉTER APRÈS SOURCING\]\./, esc(p.bulbLine), 'ligne ampoule');
    const steps = p.installSteps.map((s, i) =>
      `<div style="display: flex; gap: 18px;"><div style="font-family: Marcellus, Georgia, serif; font-size: 22px; color: #8A6220; width: 26px; flex-shrink: 0;">${i + 1}</div><div style="font-size: 15px; color: #554C41; line-height: 1.65;">${esc(s)}</div></div>`
    ).join('\n          ');
    out = subAll(out, /<div style="display: flex; gap: 18px;"><div style="font-family: Marcellus, Georgia, serif; font-size: 22px; color: #8A6220; width: 26px; flex-shrink: 0;">1<\/div>[\s\S]*?rétablissez le courant\.<\/div><\/div>/,
      steps, 'étapes d’installation');
    out = subAll(out, /Vous n'êtes pas à l'aise avec un raccordement au plafond \?[^<]*/, esc(p.installNote), 'note d’installation');
  }

  // La vente croisee porte aussi des src : on deroule sa boucle.
  {
    const expanded = expandFor(out, 'crossSell', cross);
    if (!expanded) fail('vente croisée litté', 'boucle crossSell introuvable');
    out = expanded;
  }

  // Le cadre du zoom defile a la verticale, et ses puces n'ont plus d'objet.
  if (mobile) {
    // La surcouche de zoom passe au-dessus de tout, fond compris : sinon l'en-tete
    // du site reste visible au travers.
    out = subAll(out, /(<div style="position: fixed; top: 0; left: 50%; transform: translateX\(-50%\); width: 390px; height: 844px; max-height: 100%; )z-index: 90;">/,
      '$1z-index: 200; background: #1C1813;">', 'surcouche de zoom');

    // Plein cadre : sur un telephone, la photo va d'un bord a l'autre.
    out = subAll(out, /<div style="flex-grow: 1; position: relative; overflow: hidden;">/,
      '<div style="flex-grow: 1; overflow-y: auto; overscroll-behavior: contain; display: flex; flex-direction: column; gap: 8px; padding: 0 0 24px; background: #1C1813;">',
      'cadre du zoom');
  }
  out = out.replace(/\n *<div style="[^"]*">\n *<sc-for list="\{\{zoomDots\}\}"[\s\S]*?<\/sc-for>\n *<\/div>/, '');
  out = out.replace(/\n *<div style="position: absolute; left: 50%; top: 46%[^"]*"><\/div>/, '');

  // Derniers src encore portes par un trou : le zoom et la barre d'achat.
  out = out.replace(/( *)<img src="\{\{mainImage\}\}" alt="\{\{mainAlt\}\}" style="position: absolute; inset: 0; width: 100%; height: 100%; object-fit: contain;">/,
    (m, pad) => zoomColumn(p, pad.length, mobile ? '100%' : '900px'));
  out = out.replace(/<img src="\{\{mainImage\}\}" alt="\{\{mainAlt\}\}" style="position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover;">/,
    `<img src="${views(p)[0].src}" alt="${esc(views(p)[0].alt)}" style="position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover;">`);
  for (const hole of ['{{mainImage}}', '{{t.src}}', '{{x.src}}']) {
    if (out.includes(hole)) fail('images litterales', `${hole} subsiste : le canvas ne resoudra pas ce src`);
  }

  // Les commentaires du gabarit ne sont pas de la copie visible.
  out = out.replace(/(\/\/[^\n]*)—/g, '$1,');

  // — la galerie ne porte plus de legende ni de compteur ---------------------
  out = out.replace(/\n *<div style="[^"]*">\{\{viewCaption\}\}<\/div>/g, '');
  out = out.replace(/\n *<div style="[^"]*">\{\{viewCounter\}\}<\/div>/g, '');
  for (const hole of ['{{viewCaption}}', '{{viewCounter}}']) {
    if (out.includes(hole)) fail('légende de galerie', `${hole} subsiste`);
  }

  // — coins arrondis : cadres d'image et cartes ------------------------------
  out = out.replace(/aspect-ratio: 1 \/ 1;/g, 'aspect-ratio: 1 / 1; border-radius: 16px;');
  out = out.replace(/border: 1px solid #E6DED1;/g, 'border: 1px solid #E6DED1; border-radius: 12px;');
  out = out.replace(/border: 1px solid #E1D8C8;/g, 'border: 1px solid #E1D8C8; border-radius: 10px;');

  // Aucune trace de la copie de démonstration ne doit survivre.
  for (const leak of ['travertin', 'albatre', 'Travertin', 'Albâtre', 'À COMPLÉTER APRÈS SOURCING',
    '[VALEUR]', '[APRÈS SOURCING]', 'jours ouvrés', 'livraison offerte', 'livraison est offerte', 'retour gratuit', 'retours gratuits', '>Offerte<', '—']) {
    const at = out.toLowerCase().indexOf(leak.toLowerCase());
    if (at >= 0) fail('contrôle final', `« ${leak} » subsiste : ...${out.slice(Math.max(0, at - 70), at + 70).replace(/\n/g, ' ')}...`);
  }
  return out;
}

const ENGAGEMENTS = [
  { no: 'Pas de prix barré inventé', instead: 'Le prix reste à fixer ; aucun prix de référence jamais pratiqué ne sera affiché.' },
  { no: 'Pas d’avis fournisseur repris', instead: 'La section avis reste vide jusqu’à la première évaluation client vérifiée.' },
  { no: 'Pas de compte à rebours', instead: 'Aucune urgence artificielle n’est ajoutée à cette fiche.' },
  { no: 'Pas de stock inventé', instead: 'La disponibilité sera reliée au mode d’approvisionnement réel.' },
  { no: 'Pas de délai non vérifié', instead: 'Le produit reste en brouillon tant que le délai client n’est pas confirmé.' }
];

let written = 0;
for (const p of PRODUCTS) {
  for (const [source, target, mobile] of [
    ['Fiche.dc.html', 'fiche-pc.dc.html', false],
    ['FicheMobile.dc.html', 'fiche-mobile.dc.html', true]
  ]) {
    context = `${p.dir} · ${mobile ? 'mobile' : 'desktop'}`;
    const template = fs.readFileSync(path.join(validated, source), 'utf8');
    fs.mkdirSync(path.join(here, p.dir), { recursive: true });
    fs.writeFileSync(path.join(here, p.dir, target), render(template, p, mobile));
    written++;
  }
}
console.log(`Pages générées : ${written}`);
