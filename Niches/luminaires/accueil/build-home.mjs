// Génère la page d'accueil Estrora à partir de la maquette validée (maquette-src/Main.dc.html
// et Mobile.dc.html) et du catalogue réel (produits/products.data.mjs).
// Même discipline que produits/build-pages.mjs : chaque substitution est vérifiée, et un
// contrôle final refuse toute page qui garderait la copie de démonstration ou une promesse
// de service non décidée.
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { PRODUCTS } from '../produits/products.data.mjs';

const here = path.dirname(fileURLToPath(import.meta.url));
const templates = path.join(here, '..', 'maquette-src');

let context = '';
const fail = (label, extra) => { throw new Error(`[${context}] substitution « ${label} » : ${extra}`); };

function count(text, pattern) {
  if (typeof pattern === 'string') return text.split(pattern).length - 1;
  const re = new RegExp(pattern.source, pattern.flags.includes('g') ? pattern.flags : pattern.flags + 'g');
  return (text.match(re) || []).length;
}
function sub(text, pattern, replacement, label, expected = 1) {
  const n = count(text, pattern);
  if (n !== expected) fail(label, `${n} occurrence(s) trouvée(s), ${expected} attendue(s)`);
  if (typeof pattern === 'string') return text.split(pattern).join(replacement);
  return text.replace(new RegExp(pattern.source, pattern.flags.includes('g') ? pattern.flags : pattern.flags + 'g'), replacement);
}
function subAll(text, pattern, replacement, label) {
  if (count(text, pattern) < 1) fail(label, 'aucune occurrence trouvée');
  if (typeof pattern === 'string') return text.split(pattern).join(replacement);
  return text.replace(new RegExp(pattern.source, pattern.flags.includes('g') ? pattern.flags : pattern.flags + 'g'), replacement);
}
const lit = (value, indent = 4) => JSON.stringify(value, null, 2).split('\n').join(`\n${' '.repeat(indent)}`);
const esc = s => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');

// — catalogue ---------------------------------------------------------------
const UNIVERS = [
  { key: 'suspensions', label: 'Suspensions', note: 'Au-dessus de la table, dans l’entrée', category: 'Suspensions' },
  { key: 'appliques', label: 'Appliques murales', note: 'Couloir, miroir, façade', category: 'Appliques murales' },
  { key: 'plafonniers', label: 'Plafonniers', note: 'Chambre, couloir, plafond bas', category: 'Plafonniers' },
  { key: 'abatjour', label: 'Abat-jour', note: 'À monter sur un kit existant', category: 'Abat-jour' }
];
const keyOf = p => {
  const u = UNIVERS.find(u => u.category === p.category);
  if (!u) throw new Error(`univers inconnu : ${p.category}`);
  return u.key;
};
// Un nom de fichier nu vit dans le dossier du produit ; un chemin relatif
// (../carrousels/...) designe une serie generee et remonte d'un cran.
const imageOf = p => {
  const file = p.views[0][0];
  return file.includes('/')
    ? `../assets/${file.replace(/^(?:\.\.\/)+/, '')}`
    : `../assets/products/${p.assetDir}/${file}`;
};
const altOf = p => p.views[0][2];

const CATALOGUE = PRODUCTS.map(p => ({
  key: keyOf(p), name: p.name, badge: p.badges[0],
  src: imageOf(p), alt: altOf(p)
}));

// Une photo par univers : la première pièce du catalogue qui y appartient.
// La vitrine d'un univers est choisie à la main : la photo la plus lisible du lot,
// pas simplement la première pièce rencontrée.
const VITRINE = {
  suspensions: 'ae-1005009508646245',
  appliques: 'ae-1005007059518926',
  plafonniers: 'ae-1005007456795468',
  abatjour: 'temu-601103756215229'
};
const UNIVERS_VIEW = UNIVERS.map(u => {
  const pick = PRODUCTS.find(p => p.dir === VITRINE[u.key]);
  if (!pick || keyOf(pick) !== u.key) throw new Error(`vitrine invalide pour l’univers ${u.label}`);
  return { key: u.key, title: u.label, note: u.note, src: imageOf(pick), alt: altOf(pick) };
});

const HERO = PRODUCTS.find(p => p.category === 'Suspensions');
const MANIFESTE_SRC = (() => {
  const p = PRODUCTS.find(p => p.dir === 'ae-1005010305622556');
  return { src: `../assets/products/${p.assetDir}/${p.views[5][0]}`, alt: p.views[5][2] };
})();

const FAQ = [
  { q: 'En combien de temps suis-je livré ?',
    a: 'Le délai n’est pas encore affiché. Il le sera décomposé — préparation puis acheminement — une fois le mode d’approvisionnement arrêté. Tant qu’il ne l’est pas, nous préférons ne rien annoncer plutôt qu’annoncer faux.' },
  { q: 'Puis-je retourner une pièce ?',
    a: 'Oui, sous 14 jours après réception et sans avoir à vous justifier : c’est le droit de rétractation. Les modalités de prise en charge des frais de renvoi figureront dans les conditions générales de vente.' },
  { q: 'Les ampoules sont-elles fournies ?',
    a: 'Cela dépend de la pièce, et c’est écrit sur chaque fiche. Certaines sont des luminaires à LED intégrée, d’autres des abat-jour seuls, livrés sans câble, sans douille et sans ampoule. Quand le fournisseur indique le culot, il figure dans les caractéristiques.' },
  { q: 'L’installation est-elle compliquée ?',
    a: 'Chaque fiche liste ce que contient le carton et ce qu’il ne contient pas. Pour un raccordement au plafond ou en extérieur, l’intervention d’un électricien reste recommandée.' }
];

// Le canvas n'inline une image que si son src est un nom de fichier litteral :
// on deroule donc les boucles qui portent une photo.
function expandFor(text, listName, items) {
  const open = new RegExp(`( *)<sc-for list="\\{\\{${listName}\\}\\}" as="(\\w+)"[^>]*>\\n([\\s\\S]*?)\\n *<\\/sc-for>`);
  const m = open.exec(text);
  if (!m) return null;
  const [whole, pad, as, body] = m;
  const rendered = items.map((item, i) => body
    .replace(new RegExp(`\\{\\{${as}\\.(src|alt|title|note|name|badge|material)\\}\\}`, 'g'),
      (_, key) => esc(item[key] === undefined ? '' : String(item[key])))
    .replace(new RegExp(`\\{\\{${as}\\.(\\w+)\\}\\}`, 'g'), (_, key) => `{{${listName}.${i}.${key}}}`)
  ).join('\n');
  return text.slice(0, m.index) + rendered + text.slice(m.index + whole.length);
}

function render(template, mobile) {
  let out = template;
  const px = mobile
    ? { hero: [250, 320], manif: [220, 300] }
    : { hero: [520, 720], manif: [300, 420] };

  // — filtres et menu : les univers réels remplacent les matières de démonstration
  out = subAll(out, /    var MAT = \[[\s\S]*?\n    \];/,
    `    var MAT = ${lit(UNIVERS.map(u => ({ key: u.key, label: u.label, note: u.note })))};`, 'univers (filtres)');
  out = subAll(out, /    var TILE = \{[\s\S]*?\n    \};/,
    `    var TILE = ${lit(Object.fromEntries(UNIVERS_VIEW.map(u => [u.key, `url("${u.src}") center/cover no-repeat`])))};`, 'vignettes de menu');
  if (!mobile) {
    out = subAll(out, /\['travertin', 'albatre', 'ceramique', 'verre', 'laiton'\]/g,
      lit(UNIVERS.map(u => u.key), 0), 'liste des univers du menu');
  }
  out = subAll(out, /Toutes les matières|label: 'Tout' \}/, m => m === "label: 'Tout' }" ? "label: 'Tout' }" : 'Toutes les pièces', 'libellé du filtre');

  // — nos univers -------------------------------------------------------------
  out = subAll(out, /    var UNI = \[[\s\S]*?\n    \];/, `    var UNI = ${lit(UNIVERS_VIEW)};`, 'univers (données)');
  out = subAll(out, /    var universes = UNI\.map\(function \(u\) \{[\s\S]*?\n    \}\);/,
    `    var universes = UNI.map(function (u) {\n      return {\n        title: u.title, note: u.note, src: u.src, alt: u.alt,\n        frameStyle: 'position: relative; aspect-ratio: 1 / 1; background: #EDE4D5; overflow: hidden;',\n        glowStyle: 'display: none;',\n        pick: function () { self.setState({ filter: u.key, menuOpen: false }); }\n      };\n    });`,
    'univers (rendu)');
  out = subAll(out, /<div class="art" style="\{\{u\.artStyle\}\}">\n\s+<div style="\{\{u\.cordStyle\}\}"><\/div>\n\s+<div style="\{\{u\.domeStyle\}\}"><\/div>\n\s+<div style="\{\{u\.lipStyle\}\}"><\/div>\n\s+<\/div>|<div style="\{\{u\.artStyle\}\}">\n\s+<div style="\{\{u\.cordStyle\}\}"><\/div>\n\s+<div style="\{\{u\.domeStyle\}\}"><\/div>\n\s+<div style="\{\{u\.lipStyle\}\}"><\/div>\n\s+<\/div>/,
    '<img src="{{u.src}}" alt="{{u.alt}}" style="position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover;">',
    'photo d’univers');

  // — sélection ---------------------------------------------------------------
  out = subAll(out, /    var PROD = \[[\s\S]*?\n    \];/, `    var PROD = ${lit(CATALOGUE)};`, 'catalogue');
  out = subAll(out, /    var visible = PROD\.filter\(function \(p\) \{ return st\.filter === 'tous' \|\| p\.mat === st\.filter; \}\)/,
    "    var visible = PROD.filter(function (p) { return st.filter === 'tous' || p.key === st.filter; })", 'filtrage du catalogue');
  out = subAll(out, /    var products = visible\.map\(function \(p\) \{[\s\S]*?\n    \}\);/,
    `    var products = visible.map(function (p) {\n      return {\n        material: byKey[p.key], name: p.name, badge: p.badge, src: p.src, alt: p.alt,\n        add: function () { self.setState({ cart: st.cart.concat([{ material: p.name }]), cartOpen: true }); }\n      };\n    });`,
    'sélection (rendu)');
  out = subAll(out, /<div style="\{\{p\.artStyle\}\}">\n\s+<div style="\{\{p\.cordStyle\}\}"><\/div>\n\s+<div style="\{\{p\.domeStyle\}\}"><\/div>\n\s+<div style="\{\{p\.lipStyle\}\}"><\/div>\n\s+<\/div>/,
    '<img src="{{p.src}}" alt="{{p.alt}}" style="position: absolute; inset: 0; width: 100%; height: 100%; object-fit: contain; background: #FFFFFF;">',
    'photo de produit');
  out = subAll(out, /var count = st\.filter === 'tous' \? PROD\.length : PROD\.filter\(function \(p\) \{ return p\.mat === st\.filter; \}\)\.length;/,
    "var count = st.filter === 'tous' ? PROD.length : PROD.filter(function (p) { return p.key === st.filter; }).length;", 'compteur');
  out = subAll(out, /count \+ \(count > 1 \? ' pièces en ' : ' pièce en '\) \+ byKey\[st\.filter\]\.toLowerCase\(\)/,
    "count + (count > 1 ? ' pièces · ' : ' pièce · ') + byKey[st.filter].toLowerCase()", 'libellé du compteur');
  out = subAll(out, /\[NOM DU PRODUIT\]<\/div>\n(\s+)<div style="font-size: 1[56]px;">\[PRIX\] €<\/div>/,
    '{{p.name}}</div>\n$1<div style="font-size: 15px; color: #6E655A;">{{p.badge}}</div>\n$1<div style="font-size: 15px;">PRIX À FIXER</div>', 'nom et prix en vitrine');
  out = subAll(out, /\[PRIX\] €/g, 'PRIX À FIXER', 'prix restants');
  out = subAll(out, /\[NOM DU PRODUIT\]/g, '{{l.material}}', 'lignes de panier');

  // — FAQ ---------------------------------------------------------------------
  out = subAll(out, /    var FAQ = \[[\s\S]*?\n    \];/, `    var FAQ = ${lit(FAQ)};`, 'FAQ');

  // — hero et manifeste : une photo réelle à la place du dessin ---------------
  out = subAll(out, /<svg class="rise[^"]*" style="position: absolute;[\s\S]*?<\/svg>/,
    `<img class="rise" src="${HERO ? imageOf(HERO) : ''}" alt="${esc(HERO ? altOf(HERO) : '')}" style="position: absolute; ${mobile ? 'left: 50%; top: 0; transform: translateX(-50%);' : 'left: 800px; top: 0;'} width: ${px.hero[0]}px; height: ${px.hero[1]}px; object-fit: cover;">`,
    'illustration du hero');
  out = subAll(out, /<svg style="position: absolute; left: 50%; top: 0; transform: translateX\(-50%\);"[\s\S]*?<\/svg>/,
    `<img src="${MANIFESTE_SRC.src}" alt="${esc(MANIFESTE_SRC.alt)}" style="position: absolute; left: 50%; top: 0; transform: translateX(-50%); width: ${px.manif[0]}px; height: ${px.manif[1]}px; object-fit: cover;">`,
    'illustration du manifeste');

  // — grille des univers : quatre colonnes, quatre univers -------------------
  out = subAll(out, mobile ? /Nos univers<\/h2>/ : /<div style="display: grid; grid-template-columns: repeat\(3, minmax\(0, 1fr\)\); gap: 28px;">\n      <sc-for list="\{\{universes\}\}"/,
    mobile ? 'Nos univers</h2>' : '<div style="display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 24px;">\n      <sc-for list="{{universes}}"',
    'grille des univers');

  // — navigation : les univers réels du catalogue ----------------------------
  out = subAll(out, />Lampes à poser</g, '>Plafonniers<', 'navigation (plafonniers)');
  if (mobile) {
    out = subAll(out, /(<div class="tap" style="display: flex; align-items: center; height: 58px; border-bottom: 1px solid #EDE5D8; font-family: Marcellus, Georgia, serif; font-size: 22px;">Plafonniers<\/div>)/,
      '$1\n        <div class="tap" style="display: flex; align-items: center; height: 58px; border-bottom: 1px solid #EDE5D8; font-family: Marcellus, Georgia, serif; font-size: 22px;">Abat-jour</div>',
      'menu mobile (abat-jour)');
  } else {
    out = subAll(out, /(<span class="nav-lnk">Suspensions<\/span>\n(\s+)<span class="nav-lnk">Appliques<\/span>\n\s+<span class="nav-lnk">Plafonniers<\/span>)/,
      '$1\n$2<span class="nav-lnk">Abat-jour</span>', 'navigation (abat-jour)');
  }

  out = subAll(out, /(<a href="#" style="color: #C4B9A8; font-size: 1[45]px;">Plafonniers<\/a>)/,
    '$1\n        <a href="#" style="color: #C4B9A8; font-size: 15px;">Abat-jour</a>', 'pied de page (abat-jour)');

  // — surcouches mobiles : bornees a un ecran de telephone --------------------
  // Dans un artboard de 5 780 px de haut, « bottom: 0 » etire le menu sur toute
  // la page. On fixe la hauteur d'un ecran, et on laisse max-height la reduire
  // sur un vrai telephone.
  if (mobile) {
    out = subAll(out, /position: fixed; top: 0; bottom: 0; left: 50%;/g,
      'position: fixed; top: 0; height: 844px; max-height: 100%; left: 50%;', 'surcouches mobiles');
    out = subAll(out, /9h — 18h/, '9h à 18h', 'horaires du menu');
  }

  // — cadres carres, comme sur la fiche produit -------------------------------
  out = subAll(out, mobile ? /(<div style="position: relative; )height: 210px;( background: #FFFFFF)/ : /(<div class="frame" style="position: relative; )height: 330px;( background: #FFFFFF)/,
    '$1aspect-ratio: 1 / 1;$2', 'cadres produit');

  // — promesses de service non décidées ---------------------------------------
  out = subAll(out, />Livraison offerte</, '>Livraison<', 'bandeau livraison');
  out = subAll(out, />Retours gratuits</, '>Rétractation 14 jours<', 'bandeau retours');
  out = subAll(out, /France et Belgique, sans minimum|>France et Belgique</,
    m => m.startsWith('>') ? '>Frais affichés avant paiement<' : 'Frais affichés avant paiement', 'zone de livraison');
  out = subAll(out, /14 jours, frais de renvoi à notre charge|14 jours, à notre charge/,
    'Droit légal, sans justification', 'frais de retour');
  out = subAll(out, /Livraison offerte en France et en Belgique/g, 'Frais de livraison affichés au panier', 'panier livraison');
  out = subAll(out, /Livraison offerte · Retours gratuits (sous )?14 jours/g,
    'Livraison gratuite', 'bandeau de tête (mobile)');
  if (!mobile) {
    out = subAll(out, /<span>Frais de livraison affichés au panier<\/span>\n\s*<span style="opacity: 0\.35;">\/<\/span>\n\s*<span>Retours gratuits sous 14 jours<\/span>/,
      '<span>Livraison gratuite</span>', 'bandeau de tête');
  }

  if (!mobile) {
    // — pastilles du menu : une photo d'univers, plus une matière inventée
    out = subAll(out, /navMaterials: [\s\S]*?\n      \}\),/,
      `navMaterials: ${lit(UNIVERS_VIEW.map(u => ({ label: u.title, key: u.key, src: u.src })), 6)}.map(function (u) {
          return {
            label: u.label,
            chipStyle: 'width: 26px; height: 26px; border-radius: 50%; background: url("' + u.src + '") center/cover; border: 1px solid #C8BCA6; flex-shrink: 0;',
            pick: function () { self.setState({ filter: u.key, navOpen: false }); }
          };
        }),`, 'pastilles du menu');
  }

  // — les dessins CSS ne servent plus : les aides art()/mat() deviennent du code mort
  out = out.replace(/  art\(material, scale, top\) \{[\s\S]*?\n  \}\n\n/, '');
  out = out.replace(/  mat\(k\) \{[\s\S]*?\n  \}\n\n/, '');
  for (const dead of ['self.art(', 'this.art(', 'self.mat(', 'this.mat(']) {
    if (out.includes(dead)) fail('code mort', `${dead} est encore appelé alors que l'aide a été retirée`);
  }

  // Les deux grilles a photos deviennent litterales.
  for (const [name, items] of [['universes', UNIVERS_VIEW], ['products', CATALOGUE.slice(0, 4)]]) {
    const expanded = expandFor(out, name, items);
    if (!expanded) fail('boucle ' + name, 'introuvable');
    out = expanded;
  }
  for (const hole of ['{{u.src}}', '{{p.src}}']) {
    if (out.includes(hole)) fail('images litterales', `${hole} subsiste : le canvas ne resoudra pas ce src`);
  }

  // — coins arrondis : cadres d'image et cartes ------------------------------
  out = out.replace(/aspect-ratio: 1 \/ 1;/g, 'aspect-ratio: 1 / 1; border-radius: 16px;');
  out = out.replace(/border: 1px solid #E6DED1;/g, 'border: 1px solid #E6DED1; border-radius: 12px;');
  out = out.replace(/border: 1px solid #E1D8C8;/g, 'border: 1px solid #E1D8C8; border-radius: 10px;');

  for (const leak of ['travertin', 'albâtre', 'céramique', '[PRIX]', '[NOM DU PRODUIT]',
    'livraison offerte', 'retours gratuits', 'À COMPLÉTER APRÈS SOURCING', 'jours ouvrés']) {
    if (out.toLowerCase().includes(leak.toLowerCase())) fail('contrôle final', `« ${leak} » subsiste dans la page`);
  }
  return out;
}

for (const [source, target, mobile] of [
  ['Main.dc.html', 'accueil-pc.dc.html', false],
  ['Mobile.dc.html', 'accueil-mobile.dc.html', true]
]) {
  context = mobile ? 'accueil mobile' : 'accueil desktop';
  const template = fs.readFileSync(path.join(templates, source), 'utf8');
  fs.writeFileSync(path.join(here, target), render(template, mobile));
}
console.log('Pages d’accueil générées : 2');
