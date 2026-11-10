/* ==========================================================================
   PIZZA — maquette v2. GSAP + ScrollTrigger + Lenis, particules en Canvas.

   Tous les visuels sont dessinés au code, pas photographiés : les pizzas par
   `buildPizza()`, les scènes de procédé par `SCENE[...]`. Chaque emplacement
   porte un attribut `data-slot` : c'est le point de remplacement quand les
   photos arrivent.
   ========================================================================== */
(() => {
'use strict';

const REDUCE = matchMedia('(prefers-reduced-motion: reduce)').matches;
const FINE   = matchMedia('(pointer:fine)').matches;
const qs  = (s, r = document) => r.querySelector(s);
const qsa = (s, r = document) => [...r.querySelectorAll(s)];

/* ==========================================================================
   1. GÉNÉRATEUR DE PIZZAS
   ========================================================================== */
function rng(seed){
  let s = seed >>> 0 || 1;
  return () => { s ^= s << 13; s ^= s >>> 17; s ^= s << 5; s >>>= 0; return s / 4294967296; };
}

// Sème n points dans le disque, en refusant ceux trop proches d'un déjà placé.
function scatter(rand, n, rad, min){
  const pts = []; let guard = n * 400;
  while (pts.length < n && guard--) {
    const a = rand() * Math.PI * 2, d = Math.sqrt(rand()) * rad;
    const x = 300 + Math.cos(a) * d, y = 300 + Math.sin(a) * d;
    if (pts.every(p => (p.x - x) ** 2 + (p.y - y) ** 2 > min * min)) pts.push({ x, y, a: rand() * 360, s: .82 + rand() * .46 });
  }
  return pts;
}

const T = {
  basil:   (p, w) => `<use href="#ic-basil" x="${p.x - 26 * w}" y="${p.y - 26 * w}" width="${52 * w}" height="${52 * w}" transform="rotate(${p.a} ${p.x} ${p.y})"/>`,
  rocket:  (p, w) => `<use href="#ic-basil" x="${p.x - 20 * w}" y="${p.y - 20 * w}" width="${40 * w}" height="${40 * w}" transform="rotate(${p.a} ${p.x} ${p.y})" opacity=".92"/>`,
  olive:   (p, w) => `<ellipse cx="${p.x}" cy="${p.y}" rx="${13 * w}" ry="${9 * w}" fill="#23301C" transform="rotate(${p.a} ${p.x} ${p.y})"/><ellipse cx="${p.x}" cy="${p.y}" rx="${6 * w}" ry="${3.4 * w}" fill="#6E6A4B" transform="rotate(${p.a} ${p.x} ${p.y})"/>`,
  chili:   (p, w) => `<path d="M${p.x - 11 * w} ${p.y - 3 * w}q${9 * w} -${8 * w} ${20 * w} ${1 * w}q-${8 * w} ${7 * w} -${20 * w} -${1 * w}Z" fill="#C4160E" transform="rotate(${p.a} ${p.x} ${p.y})"/>`,
  mush:    (p, w) => `<path d="M${p.x - 16 * w} ${p.y}a${16 * w} ${12 * w} 0 0 1 ${32 * w} 0Z" fill="#E4D2B2" transform="rotate(${p.a} ${p.x} ${p.y})"/><rect x="${p.x - 4 * w}" y="${p.y - 1 * w}" width="${8 * w}" height="${11 * w}" rx="${3 * w}" fill="#D2B98E" transform="rotate(${p.a} ${p.x} ${p.y})"/>`,
  beef:    (p, w) => `<path d="M${p.x} ${p.y - 11 * w}q${12 * w} ${2 * w} ${9 * w} ${11 * w}q-${3 * w} ${9 * w} -${13 * w} ${7 * w}q-${11 * w} -${2 * w} -${9 * w} -${11 * w}q${2 * w} -${8 * w} ${13 * w} -${7 * w}Z" fill="#65361F" transform="rotate(${p.a} ${p.x} ${p.y})"/>`,
  parm:    (p, w) => `<path d="M${p.x - 13 * w} ${p.y}q${6 * w} -${7 * w} ${13 * w} -${2 * w}q${7 * w} ${5 * w} ${13 * w} ${1 * w}q-${5 * w} ${8 * w} -${13 * w} ${4 * w}q-${8 * w} -${3 * w} -${13 * w} -${3 * w}Z" fill="#FAF3E0" opacity=".94" transform="rotate(${p.a} ${p.x} ${p.y})"/>`,
  truffle: (p, w) => `<ellipse cx="${p.x}" cy="${p.y}" rx="${14 * w}" ry="${4 * w}" fill="#2A211A" transform="rotate(${p.a} ${p.x} ${p.y})"/><ellipse cx="${p.x}" cy="${p.y - 1 * w}" rx="${10 * w}" ry="${1.6 * w}" fill="#57432F" transform="rotate(${p.a} ${p.x} ${p.y})"/>`,
  courg:   (p, w) => `<circle cx="${p.x}" cy="${p.y}" r="${13 * w}" fill="#4E7F32"/><circle cx="${p.x}" cy="${p.y}" r="${8 * w}" fill="#CFE0A8"/>`,
  pepper:  (p, w) => `<path d="M${p.x - 14 * w} ${p.y - 4 * w}q${14 * w} -${6 * w} ${28 * w} ${2 * w}q-${5 * w} ${7 * w} -${14 * w} ${6 * w}q-${10 * w} -${1 * w} -${14 * w} -${8 * w}Z" fill="#D9761F" transform="rotate(${p.a} ${p.x} ${p.y})"/>`,
  garlic:  (p, w) => `<ellipse cx="${p.x}" cy="${p.y}" rx="${7 * w}" ry="${12 * w}" fill="#F4EBD6" transform="rotate(${p.a} ${p.x} ${p.y})"/><ellipse cx="${p.x}" cy="${p.y}" rx="${3 * w}" ry="${8 * w}" fill="#DECDA9" transform="rotate(${p.a} ${p.x} ${p.y})"/>`,
  gorgo:   (p, w) => `<circle cx="${p.x}" cy="${p.y}" r="${16 * w}" fill="#F1E8D0"/><circle cx="${p.x - 5 * w}" cy="${p.y + 3 * w}" r="${3 * w}" fill="#57614F" opacity=".7"/><circle cx="${p.x + 5 * w}" cy="${p.y - 4 * w}" r="${2.2 * w}" fill="#57614F" opacity=".6"/>`
};

function buildPizza({ seed = 7, base = 'rossa', top = [], cheese = null, layered = false } = {}){
  const rand = rng(seed), uid = 'p' + seed;
  const L = (n, inner) => `<g data-l="${n}"${layered ? ' opacity="0"' : ''}>${inner}</g>`;

  const crust = `<circle cx="300" cy="300" r="286" fill="url(#gCrust)" filter="url(#w${uid})"/>
    <circle cx="300" cy="300" r="286" fill="none" stroke="#A8702F" stroke-width="3" opacity=".4" filter="url(#w${uid})"/>`;

  const charSpots = Array.from({ length: 18 }, () => {
    const a = rand() * Math.PI * 2, d = 250 + rand() * 30;
    const x = 300 + Math.cos(a) * d, y = 300 + Math.sin(a) * d;
    return `<ellipse cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" rx="${(7 + rand() * 14).toFixed(1)}" ry="${(5 + rand() * 9).toFixed(1)}" fill="#3A1F0C" opacity="${(.22 + rand() * .46).toFixed(2)}" transform="rotate(${(rand() * 180) | 0} ${x.toFixed(1)} ${y.toFixed(1)})"/>`;
  }).join('');

  const sauce = `<circle cx="300" cy="300" r="243" fill="${base === 'bianca' ? 'url(#gWhite)' : 'url(#gSauce)'}" filter="url(#w2${uid})"/>`;

  const nCheese = cheese === null ? (base === 'bianca' ? 15 : 12) : cheese;
  const cheeseLayer = scatter(rand, nCheese, 208, 58).map(p => {
    const r = (26 + rand() * 20) * p.s;
    return `<ellipse cx="${p.x.toFixed(1)}" cy="${p.y.toFixed(1)}" rx="${r.toFixed(1)}" ry="${(r * (.72 + rand() * .3)).toFixed(1)}" fill="url(#gMozz)" transform="rotate(${p.a | 0} ${p.x.toFixed(1)} ${p.y.toFixed(1)})"/>`;
  }).join('');

  let toppings = '';
  top.forEach(([kind, n, w = 1]) => {
    toppings += scatter(rand, n, 196, 46).map(p => (T[kind] || T.basil)(p, w * p.s)).join('');
  });

  const bake = scatter(rand, 10, 200, 60).map(p =>
    `<ellipse cx="${p.x.toFixed(1)}" cy="${p.y.toFixed(1)}" rx="${(10 + rand() * 17).toFixed(1)}" ry="${(7 + rand() * 11).toFixed(1)}" fill="#6B3D15" opacity="${(.12 + rand() * .22).toFixed(2)}" transform="rotate(${p.a | 0} ${p.x.toFixed(1)} ${p.y.toFixed(1)})"/>`).join('');

  return `<svg class="pz" viewBox="0 0 600 600" role="img" aria-label="Pizza ${base}">
    <defs>
      <filter id="w${uid}"><feTurbulence type="fractalNoise" baseFrequency="0.013" numOctaves="2" seed="${seed}" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="19" xChannelSelector="R" yChannelSelector="G"/></filter>
      <filter id="w2${uid}"><feTurbulence type="fractalNoise" baseFrequency="0.02" numOctaves="2" seed="${seed + 11}" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="13" xChannelSelector="R" yChannelSelector="G"/></filter>
      <radialGradient id="gCrust" cx=".42" cy=".36" r=".78"><stop offset="0" stop-color="#F2CE8B"/><stop offset=".62" stop-color="#DEAF61"/><stop offset="1" stop-color="#B27E35"/></radialGradient>
      <radialGradient id="gSauce" cx=".44" cy=".38" r=".8"><stop offset="0" stop-color="#D8341E"/><stop offset=".7" stop-color="#B92615"/><stop offset="1" stop-color="#8E1C10"/></radialGradient>
      <radialGradient id="gWhite" cx=".44" cy=".38" r=".8"><stop offset="0" stop-color="#F9F1DE"/><stop offset=".7" stop-color="#EFE2C6"/><stop offset="1" stop-color="#DBC9A4"/></radialGradient>
      <radialGradient id="gMozz" cx=".38" cy=".32" r=".8"><stop offset="0" stop-color="#FFFCF3"/><stop offset=".55" stop-color="#F7ECD6"/><stop offset="1" stop-color="#E2CFA6"/></radialGradient>
    </defs>
    ${L('dough', crust + charSpots)}${L('sauce', sauce)}${L('cheese', cheeseLayer)}${L('top', toppings)}${L('bake', bake)}
  </svg>`;
}

/* ==========================================================================
   2. SCÈNES DE PROCÉDÉ (emplacements photo, dessinés au code)
   Chaque scène rend un SVG 600×750. Le conteneur porte `data-slot` : c'est là
   qu'une photo Codex viendra se substituer.
   ========================================================================== */
const noise = (id, f, o = 2, sc = 0) => `<filter id="${id}"><feTurbulence type="fractalNoise" baseFrequency="${f}" numOctaves="${o}" seed="${(Math.random() * 90) | 0}" result="n"/>${sc ? `<feDisplacementMap in="SourceGraphic" in2="n" scale="${sc}"/>` : '<feColorMatrix type="saturate" values="0"/>'}</filter>`;
const box = inner => `<svg viewBox="0 0 600 750" preserveAspectRatio="xMidYMid slice" role="img">${inner}</svg>`;

const SCENE = {
  // Pâtons alignés en chambre froide
  chambre: () => {
    let balls = '';
    for (let r = 0; r < 4; r++) for (let c = 0; c < 3; c++) {
      const x = 130 + c * 170 + (r % 2 ? 14 : 0), y = 190 + r * 140;
      balls += `<ellipse cx="${x}" cy="${y + 16}" rx="62" ry="20" fill="#0A0D10" opacity=".5"/>
        <circle cx="${x}" cy="${y}" r="62" fill="url(#gDough)"/>
        <ellipse cx="${x - 20}" cy="${y - 22}" rx="24" ry="15" fill="#fff" opacity=".22" transform="rotate(-22 ${x - 20} ${y - 22})"/>`;
    }
    return box(`<defs>
        <linearGradient id="gCold" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2C3B43"/><stop offset="1" stop-color="#0E1619"/></linearGradient>
        <radialGradient id="gDough" cx=".38" cy=".3" r=".8"><stop offset="0" stop-color="#F6EEDB"/><stop offset=".7" stop-color="#E2D3B4"/><stop offset="1" stop-color="#B9A882"/></radialGradient>
        ${noise('nCold', .9, 3)}
      </defs>
      <rect width="600" height="750" fill="url(#gCold)"/>
      <g opacity=".5">${[0,1,2,3].map(r => `<rect x="86" y="${120 + r * 140}" width="430" height="128" rx="8" fill="none" stroke="#5B7078" stroke-width="3"/>`).join('')}</g>
      ${balls}
      <rect width="600" height="750" filter="url(#nCold)" opacity=".16"/>
      <rect width="600" height="750" fill="url(#gVig)"/>
      <defs><radialGradient id="gVig" cx=".5" cy=".45" r=".78"><stop offset=".45" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".62"/></radialGradient></defs>`);
  },

  // Lit de braises
  braises: () => {
    let e = '';
    for (let i = 0; i < 74; i++) {
      const x = Math.random() * 600, y = 330 + Math.random() * 420, r = 6 + Math.random() * 26;
      const hot = Math.random();
      e += `<ellipse cx="${x | 0}" cy="${y | 0}" rx="${r | 0}" ry="${(r * .66) | 0}" fill="${hot > .72 ? '#FFC24A' : hot > .42 ? '#E8621A' : '#5B1E09'}" opacity="${(.55 + hot * .45).toFixed(2)}"/>`;
    }
    return box(`<defs>
        <radialGradient id="gEmb" cx=".5" cy=".92" r=".9"><stop offset="0" stop-color="#FFB03A"/><stop offset=".38" stop-color="#B83C10"/><stop offset="1" stop-color="#150A05"/></radialGradient>
        ${noise('nEmb', 1.1, 3)}
      </defs>
      <rect width="600" height="750" fill="#120907"/>
      <rect y="250" width="600" height="500" fill="url(#gEmb)"/>
      ${e}
      <rect width="600" height="750" filter="url(#nEmb)" opacity=".2"/>`);
  },

  // Pizza en cuisson, vue dans la gueule du four
  cuisson: () => {
    const pts = scatter(rng(404), 13, 128, 52);   // fromage réparti, pas aggloméré
    const cheese = pts.map(p => `<ellipse cx="${(p.x - 300).toFixed(0)}" cy="${(p.y - 300).toFixed(0)}" rx="${(20 * p.s).toFixed(0)}" ry="${(15 * p.s).toFixed(0)}" fill="#F8EFD8"/>`).join('');
    const char = Array.from({ length: 18 }, () => {
      const a = Math.random() * 6.28, d = 158 + Math.random() * 20;
      return `<ellipse cx="${(Math.cos(a) * d) | 0}" cy="${(Math.sin(a) * d) | 0}" rx="${(9 + Math.random() * 13) | 0}" ry="${(7 + Math.random() * 9) | 0}" fill="#2E1607" opacity="${(.4 + Math.random() * .5).toFixed(2)}"/>`;
    }).join('');
    return box(`<defs>
      <radialGradient id="gOv" cx=".5" cy="1" r="1"><stop offset="0" stop-color="#FFD170"/><stop offset=".34" stop-color="#E6771F"/><stop offset=".72" stop-color="#6B2409"/><stop offset="1" stop-color="#100804"/></radialGradient>
      <radialGradient id="gPz" cx=".4" cy=".34" r=".8"><stop offset="0" stop-color="#F0C97F"/><stop offset=".6" stop-color="#D49B4C"/><stop offset="1" stop-color="#8E5C1F"/></radialGradient>
      ${noise('nOv', .8, 3)}
    </defs>
    <rect width="600" height="750" fill="url(#gOv)"/>
    <ellipse cx="300" cy="712" rx="380" ry="96" fill="#FFCE6A" opacity=".45"/>
    <g transform="translate(300 400) rotate(-7)">
      <ellipse cx="0" cy="196" rx="186" ry="34" fill="#1B0D05" opacity=".6"/>
      <circle r="182" fill="url(#gPz)"/>
      <circle r="144" fill="#B3311A"/>
      ${cheese}${char}
    </g>
    <path d="M300 566h300v18H300Z" fill="#2B1A0D" opacity=".7"/>
    <rect width="600" height="750" filter="url(#nOv)" opacity=".16"/>`);
  },

  // Abaisse sur marbre
  pate: () => box(`<defs>
      <linearGradient id="gMar" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#EDEAE3"/><stop offset=".5" stop-color="#DFDBD2"/><stop offset="1" stop-color="#C9C4B9"/></linearGradient>
      <radialGradient id="gDo2" cx=".38" cy=".32" r=".82"><stop offset="0" stop-color="#F8F1DE"/><stop offset=".68" stop-color="#E7D9BB"/><stop offset="1" stop-color="#C2B08A"/></radialGradient>
      ${noise('nMar', .02, 4, 26)}
    </defs>
    <rect width="600" height="750" fill="url(#gMar)"/>
    <g filter="url(#nMar)" stroke="#A9A499" fill="none" opacity=".5">
      <path d="M-20 180q160 60 300 10t340 40" stroke-width="3"/>
      <path d="M-20 430q200-70 330-10t310-20" stroke-width="2"/>
      <path d="M-20 620q180 40 320-20t320 30" stroke-width="2.4"/>
    </g>
    <ellipse cx="300" cy="420" rx="230" ry="38" fill="#8C857A" opacity=".3"/>
    <circle cx="300" cy="384" r="228" fill="url(#gDo2)"/>
    <circle cx="300" cy="384" r="228" fill="none" stroke="#B9A67F" stroke-width="5" opacity=".6"/>
    ${Array.from({length:120},()=>`<circle cx="${(Math.random()*600)|0}" cy="${(Math.random()*750)|0}" r="${(Math.random()*4.4).toFixed(1)}" fill="#fff" opacity="${(.3+Math.random()*.6).toFixed(2)}"/>`).join('')}`),

  // San Marzano écrasées dans un bol inox
  sauce: () => box(`<defs>
      <linearGradient id="gSt" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#C9CCCE"/><stop offset=".45" stop-color="#8E9396"/><stop offset="1" stop-color="#5C6265"/></linearGradient>
      <radialGradient id="gSau2" cx=".42" cy=".36" r=".82"><stop offset="0" stop-color="#D8351D"/><stop offset=".7" stop-color="#AE2312"/><stop offset="1" stop-color="#75160C"/></radialGradient>
      ${noise('nSau', .04, 3, 18)}
    </defs>
    <rect width="600" height="750" fill="#2A2724"/>
    <circle cx="300" cy="390" r="262" fill="url(#gSt)"/>
    <circle cx="300" cy="390" r="232" fill="#3C4144"/>
    <circle cx="300" cy="390" r="224" fill="url(#gSau2)" filter="url(#nSau)"/>
    ${Array.from({length:40},()=>{const a=Math.random()*6.28,d=Math.sqrt(Math.random())*196;const x=300+Math.cos(a)*d,y=390+Math.sin(a)*d;return `<ellipse cx="${x|0}" cy="${y|0}" rx="${(14+Math.random()*26)|0}" ry="${(10+Math.random()*18)|0}" fill="#${Math.random()>.5?'C82C17':'8E1B0D'}" opacity=".85" transform="rotate(${(Math.random()*180)|0} ${x|0} ${y|0})"/>`}).join('')}
    <ellipse cx="228" cy="292" rx="66" ry="30" fill="#fff" opacity=".12" transform="rotate(-28 228 292)"/>`),

  // Fior di latte dans son petit-lait
  mozza: () => box(`<defs>
      <linearGradient id="gWh" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#EDEDE2"/><stop offset="1" stop-color="#CFD3C6"/></linearGradient>
      <radialGradient id="gBall" cx=".36" cy=".3" r=".82"><stop offset="0" stop-color="#FFFFFA"/><stop offset=".62" stop-color="#F4EEDE"/><stop offset="1" stop-color="#D3CBB4"/></radialGradient>
      ${noise('nWh', .03, 3, 14)}
    </defs>
    <rect width="600" height="750" fill="#20241E"/>
    <circle cx="300" cy="390" r="266" fill="#9AA092"/>
    <circle cx="300" cy="390" r="242" fill="url(#gWh)" filter="url(#nWh)"/>
    ${[[220,320,96],[382,300,80],[300,460,104],[196,494,66],[420,468,62]].map(([x,y,r])=>
      `<ellipse cx="${x}" cy="${y+r*.18}" rx="${r}" ry="${r*.5}" fill="#8F9587" opacity=".5"/>
       <circle cx="${x}" cy="${y}" r="${r}" fill="url(#gBall)"/>
       <ellipse cx="${x-r*.3}" cy="${y-r*.34}" rx="${r*.3}" ry="${r*.19}" fill="#fff" opacity=".85" transform="rotate(-26 ${x-r*.3} ${y-r*.34})"/>`).join('')}
    <circle cx="300" cy="390" r="242" fill="none" stroke="#fff" stroke-width="3" opacity=".25"/>`),

  // Comptoir face au four, salle vide
  comptoir: () => box(`<defs>
      <linearGradient id="gRoom" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1B2A20"/><stop offset=".62" stop-color="#0D1A12"/><stop offset="1" stop-color="#070F0A"/></linearGradient>
      <linearGradient id="gTop" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#E6E1D6"/><stop offset=".5" stop-color="#CFC9BC"/><stop offset="1" stop-color="#A9A296"/></linearGradient>
      ${noise('nRoom', .9, 3)}
    </defs>
    <rect width="600" height="750" fill="url(#gRoom)"/>
    <g opacity=".5" stroke="#2C4434" stroke-width="2" fill="none">
      ${Array.from({length:9},(_,i)=>`<rect x="${20+i*66}" y="70" width="58" height="58" rx="4"/>`).join('')}
      ${Array.from({length:9},(_,i)=>`<rect x="${20+i*66}" y="134" width="58" height="58" rx="4"/>`).join('')}
    </g>
    <ellipse cx="300" cy="330" rx="150" ry="132" fill="#2A1509"/>
    <ellipse cx="300" cy="352" rx="118" ry="104" fill="url(#gArch2)"/>
    <defs><radialGradient id="gArch2" cx=".5" cy=".9" r="1"><stop offset="0" stop-color="#FFC768"/><stop offset=".45" stop-color="#D4621C"/><stop offset="1" stop-color="#3B1405"/></radialGradient></defs>
    <rect x="0" y="470" width="600" height="46" fill="url(#gTop)"/>
    <rect x="0" y="516" width="600" height="234" fill="#13221A"/>
    <g stroke="#B9A67F" stroke-width="7" stroke-linecap="round" fill="none" opacity=".85">
      <path d="M492 150v210"/><circle cx="492" cy="392" r="34" fill="#B9A67F" stroke="none"/>
    </g>
    <rect width="600" height="750" filter="url(#nRoom)" opacity=".18"/>`)
};

/* ==========================================================================
   2 bis. LES PHOTOGRAPHIES
   Générées par Codex (ChatGPT.app) le 2026-09-21, une par emplacement. Les
   générateurs SVG ci-dessus restent en place : ils tiennent la section
   assemblage, qui a besoin de couches séparées qu'une photo ne donne pas, et
   ils servent de repli si un fichier manque.
   ========================================================================== */
const IMG = {
  'pizza-hero': 'img/pizza-hero.jpg',
  'pizza-margherita': 'img/pizza-margherita.jpg',
  'pizza-marinara': 'img/pizza-marinara.jpg',
  'pizza-quattro': 'img/pizza-quattro.jpg',
  'pizza-diavola': 'img/pizza-diavola.jpg',
  'pizza-ortolana': 'img/pizza-ortolana.jpg',
  'pizza-tartufo': 'img/pizza-tartufo.jpg',
  'chambre-froide': 'img/chambre-froide.jpg',
  'braises': 'img/braises.jpg',
  'pizza-four': 'img/pizza-four.jpg',
  'four-bouche': 'img/four-bouche.jpg',
  'mains-pate': 'img/mains-pate.jpg',
  'sauce-bol': 'img/sauce-bol.jpg',
  'mozza-lait': 'img/mozza-lait.jpg',
  'comptoir': 'img/comptoir.jpg',
  'pate': 'img/pate.jpg',
  'mascotte': 'img/mascotte.png'
};
const photo = (slot, alt = '') =>
  IMG[slot] ? `<img src="${IMG[slot]}" alt="${alt}" loading="lazy" decoding="async">` : '';

// la scène dessinée reste le repli quand aucune photo n'existe pour l'emplacement
const visuel = (slot, sceneKey, alt) =>
  IMG[slot] ? photo(slot, alt) : ((SCENE[sceneKey] || (() => ''))());

/* ==========================================================================
   3. LA CARTE
   ========================================================================== */
const MENU = [
  { n: 'Margherita',       p: '12', f: 'rossa',  d: 'San Marzano, fior di latte, basilic, huile d’olive de Sicile.', seed: 21, top: [['basil', 7, 1]] },
  { n: 'Marinara',         p: '10', f: 'rossa',  d: 'Tomate, ail en lamelles, origan de montagne. Sans fromage.',    seed: 34, cheese: 0, top: [['garlic', 9, 1.9], ['chili', 5, 1.9]] },
  { n: 'Quattro Formaggi', p: '15', f: 'bianca', d: 'Fior di latte, gorgonzola doux, taleggio, parmesan 24 mois.',   seed: 48, top: [['gorgo', 6, 1.5], ['parm', 7, 1.7]] },
  { n: 'Diavola di Manzo', p: '16', f: 'rossa',  d: 'Bœuf épicé au piment de Calabre, fior di latte, origan.',       seed: 57, top: [['beef', 11, 2.1], ['chili', 7, 1.9]] },
  { n: 'Ortolana',         p: '14', f: 'rossa',  d: 'Courgette, poivron grillé, olives taggiasche, roquette.',       seed: 63, top: [['courg', 6, 1.7], ['pepper', 5, 1.9], ['olive', 6, 1.7], ['rocket', 5, 1.15]] },
  { n: 'Tartufo',          p: '19', f: 'bianca', d: 'Crème de truffe noire, champignons de Paris, parmesan.',        seed: 79, top: [['mush', 8, 1.9], ['truffle', 8, 1.7], ['parm', 5, 1.6]] }
];

function paint(){
  const grid = qs('#carteGrid');
  if (grid) grid.innerHTML = MENU.map(m => `
    <article class="pcard" data-f="${m.f}" data-cursor="Goûter" data-slot="pizza-${m.n.toLowerCase().split(' ')[0]}">
      <span class="pcard__tag">${m.f === 'rossa' ? 'Rossa' : 'Bianca'}</span>
      <div class="pcard__img">${photo('pizza-' + m.n.toLowerCase().split(' ')[0], m.n) || buildPizza({ seed: m.seed, base: m.f, top: m.top, cheese: m.cheese ?? null })}</div>
      <div class="pcard__top"><h3>${m.n}</h3><span class="pcard__price">${m.p} €</span></div>
      <p>${m.d}</p>
    </article>`).join('');

  const stage = qs('#asmStage');
  if (stage) stage.insertAdjacentHTML('afterbegin', buildPizza({ seed: 101, base: 'rossa', top: [['basil', 7, 1.05]], layered: true }));
  const hero = qs('#heroStage');
  if (hero) hero.innerHTML = photo('pizza-hero', 'Pizza margherita') || buildPizza({ seed: 21, base: 'rossa', top: [['basil', 8, 1.05]] });

  qsa('[data-scene]').forEach(el => {
    const slot = el.closest('[data-slot]')?.dataset.slot;
    const html = visuel(slot, el.dataset.scene, '');
    if (html) el.insertAdjacentHTML('afterbegin', html);
  });

  // mascotte : l'autocollant dessiné laisse la place à celui généré
  // la poignée du loader garde le SVG : le PNG, dessiné pour le grand format,
  // s'écrase à 58 px et son liseré blanc devient illisible
  if (IMG.mascotte) qsa('.mascotte svg').forEach(svg => {
    const i = document.createElement('img');
    i.src = IMG.mascotte; i.alt = ''; i.decoding = 'async';
    svg.replaceWith(i);
  });
}

/* ==========================================================================
   4. HORAIRES (calculés, jamais inventés)
   ========================================================================== */
const SCHEDULE = [
  { d: 'Lundi',    s: null },
  { d: 'Mardi',    s: [[720, 870], [1140, 1380]] },
  { d: 'Mercredi', s: [[720, 870], [1140, 1380]] },
  { d: 'Jeudi',    s: [[720, 870], [1140, 1380]] },
  { d: 'Vendredi', s: [[720, 870], [1140, 1410]] },
  { d: 'Samedi',   s: [[720, 900], [1140, 1410]] },
  { d: 'Dimanche', s: [[720, 900], [1140, 1350]] }
];
const hhmm = m => String((m / 60) | 0).padStart(2, '0') + 'h' + (m % 60 ? String(m % 60).padStart(2, '0') : '');

function paintHours(){
  const list = qs('#hoursList'), state = qs('#hoursState');
  if (!list) return;
  const now = new Date(), today = (now.getDay() + 6) % 7, mins = now.getHours() * 60 + now.getMinutes();
  list.innerHTML = SCHEDULE.map((r, i) =>
    `<li class="${i === today ? 'is-today' : ''}"><span>${r.d}</span><span>${r.s ? r.s.map(x => hhmm(x[0]) + '–' + hhmm(x[1])).join('  ·  ') : 'Fermé'}</span></li>`).join('');
  const slots = SCHEDULE[today].s || [];
  const cur = slots.find(r => mins >= r[0] && mins < r[1]);
  const next = slots.find(r => mins < r[0]);
  state.classList.toggle('is-open', !!cur);
  state.querySelector('span').textContent = cur ? 'Ouvert · service jusqu’à ' + hhmm(cur[1])
    : next ? 'Fermé · ouvre à ' + hhmm(next[0]) : 'Fermé aujourd’hui';
}

/* ==========================================================================
   5. PARTICULES CANVAS
   ========================================================================== */
function particles(cv, opt){
  const ctx = cv.getContext('2d');
  const dpr = Math.min(devicePixelRatio || 1, 2);
  let w = 0, h = 0, parts = [], live = false, raf = 0;

  const size = () => {
    const r = cv.getBoundingClientRect();
    w = Math.max(1, r.width); h = Math.max(1, r.height);
    cv.width = w * dpr; cv.height = h * dpr; ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
  };
  const spawn = () => ({
    x: Math.random() * w,
    y: opt.from === 'bottom' ? h + Math.random() * 40 : Math.random() * h,
    r: opt.r[0] + Math.random() * (opt.r[1] - opt.r[0]),
    vy: -(opt.vy[0] + Math.random() * (opt.vy[1] - opt.vy[0])),
    vx: (Math.random() - .5) * opt.drift,
    a: .2 + Math.random() * .8,
    t: Math.random() * 6.28
  });

  const frame = () => {
    raf = requestAnimationFrame(frame);
    ctx.clearRect(0, 0, w, h);
    if (!live) return;
    if (parts.length < opt.n) parts.push(spawn());
    for (const p of parts) {
      p.t += .02; p.y += p.vy; p.x += p.vx + Math.sin(p.t) * .35; p.a -= opt.fade;
      if (p.y < -20 || p.a <= 0) Object.assign(p, spawn());
      ctx.globalAlpha = Math.max(0, Math.min(1, p.a)) * opt.alpha;
      ctx.fillStyle = opt.color(p);
      ctx.beginPath(); ctx.arc(p.x, p.y, p.r, 0, 6.2832); ctx.fill();
    }
    ctx.globalAlpha = 1;
  };

  size(); addEventListener('resize', size);
  frame();
  return { on: v => { live = v; }, stop: () => cancelAnimationFrame(raf) };
}

/* ==========================================================================
   6. DÉCOUPE DE TEXTE
   ========================================================================== */
function split(el, mode){
  if (el.dataset.done) return qsa('.split__c', el);
  const words = el.textContent.trim().split(/\s+/);
  el.textContent = ''; el.classList.add('split');
  words.forEach((word, wi) => {
    const w = document.createElement('span'); w.className = 'split__w';
    (mode === 'words' ? [word] : [...word]).forEach(u => {
      const m = document.createElement('span'); m.className = 'split__m';
      const c = document.createElement('span'); c.className = 'split__c';
      c.textContent = u; m.appendChild(c); w.appendChild(m);
    });
    el.appendChild(w);
    if (wi < words.length - 1) el.appendChild(document.createTextNode(' '));
  });
  el.dataset.done = '1';
  return qsa('.split__c', el);
}


// Le masque `overflow:hidden` ne sert que le temps du reveal ; laissé en place il
// rogne les jambages (p, g, q) d'Alfa Slab. On le rouvre dès l'animation finie.
function unmask(el){ qsa('.split__m', el).forEach(m => m.style.overflow = 'visible'); }

/* ==========================================================================
   7. DÉMARRAGE
   ========================================================================== */
paint();
paintHours();
setupFilters();

const form = qs('#form');
if (form) form.addEventListener('submit', e => {
  e.preventDefault();
  const note = qs('#formNote');
  const ok = ['#f-date', '#f-time', '#f-n', '#f-name'].every(s => qs(s).value);
  note.textContent = ok ? 'Demande enregistrée. Maquette : aucun message n’est réellement envoyé.' : 'Complétez les quatre champs.';
});

const burger = qs('#burger'), drawer = qs('#drawer');
if (burger) burger.addEventListener('click', () => {
  const open = burger.getAttribute('aria-expanded') === 'true';
  burger.setAttribute('aria-expanded', String(!open));
  drawer.classList.toggle('is-open', !open);
  drawer.setAttribute('aria-hidden', String(open));
});

function degrade(){
  document.documentElement.classList.remove('is-loading');
  document.body.classList.remove('is-loading');
  const l = qs('#loader'); if (l) l.remove();
  qsa('[data-reveal]').forEach(e => e.style.opacity = 1);
  qsa('.pz g[data-l]').forEach(g => g.setAttribute('opacity', 1));
  qsa('.asm__step').forEach(s => s.style.opacity = 1);
  qsa('.split__m').forEach(m => m.style.overflow = 'visible');
  // sans JS d'animation, l'odomètre reste vide : on pose le chiffre en clair
  qsa('.odo').forEach(e => { if (!e.textContent.trim()) e.textContent = e.dataset.to || ''; });
  qsa('.tile__media, .four__img').forEach(e => e.style.clipPath = 'none');
  qsa('.outline').forEach(e => { e.style.color = 'inherit'; e.style.webkitTextStroke = '0'; });
}

if (REDUCE) { degrade(); return; }
addEventListener('load', boot);

/* ==========================================================================
   8. ANIMATIONS
   ========================================================================== */
function boot(){
  const gsap = window.gsap, ST = window.ScrollTrigger;
  if (!gsap || !ST) { degrade(); return; }
  gsap.registerPlugin(ST);

  /* ---------- scroll inertiel ---------- */
  let lenis = null;
  if (window.Lenis) {
    lenis = new window.Lenis({ duration: 1.15, easing: t => Math.min(1, 1.001 - Math.pow(2, -10 * t)), smoothWheel: true, touchMultiplier: 1.6 });
    lenis.stop();                       // rien ne défile tant que le loader est là
    lenis.on('scroll', ST.update);
    gsap.ticker.add(t => lenis.raf(t * 1000));
    gsap.ticker.lagSmoothing(0);
  }
  qsa('a[href^="#"]').forEach(a => a.addEventListener('click', e => {
    const t = qs(a.getAttribute('href')); if (!t) return;
    e.preventDefault();
    drawer && drawer.classList.remove('is-open');
    burger && burger.setAttribute('aria-expanded', 'false');
    lenis ? lenis.scrollTo(t, { offset: -64, duration: 1.3 }) : t.scrollIntoView({ behavior: 'smooth' });
  }));

  /* ---------- LOADER : la part se tire, et c'est ça qui charge ---------- */
  const word = qs('#loaderWord');
  word.innerHTML = [...word.textContent].map(c => `<span>${c}</span>`).join('');
  const num = qs('#loaderNum'), zone = qs('#loaderDrag'), piste = qs('.loader__track'),
        bouton = qs('#loaderKnob'), jauge = qs('#loaderFill'), aide = qs('#loaderHint');

  gsap.timeline()
    .from(word.children, { yPercent: 118, opacity: 0, duration: .95, stagger: .055, ease: 'expo.out' })
    .to('.loader__sub', { opacity: 1, duration: .5 }, '-=.4')
    .to(zone, { opacity: 1, duration: .5 }, '-=.25')
    .from(bouton, { scale: 0, rotate: -180, duration: .9, ease: 'back.out(1.7)' }, '-=.45')
    .fromTo(aide, { opacity: 0 }, { opacity: 1, duration: .4 }, '-=.3');

  let p = 0, ouvert = false, touche = false;
  const course = () => Math.max(1, piste.clientWidth - bouton.offsetWidth - 12);
  const pose = v => {
    p = Math.max(0, Math.min(1, v));
    gsap.set(bouton, { x: p * course(), rotate: p * 360 });
    gsap.set(jauge, { width: (p * 100) + '%' });
    num.textContent = Math.round(p * 100);
    bouton.setAttribute('aria-valuenow', Math.round(p * 100));
    if (p >= 1) sortie();
  };

  function debloque(){
    // Ordre imposé : relâcher le verrou, remettre à zéro, PUIS rendre la main à
    // Lenis. L'inverse laisserait la molette accumulée repartir d'où elle en était.
    document.documentElement.classList.remove('is-loading');
    document.body.classList.remove('is-loading');
    window.scrollTo(0, 0);
    if (lenis) { lenis.scrollTo(0, { immediate: true, force: true }); lenis.start(); }
    ST.refresh();
  }

  function sortie(){
    if (ouvert) return;
    ouvert = true;
    clearTimeout(secours);
    removeEventListener('wheel', surMolette, { passive: false });
    gsap.timeline({ onComplete: () => { const l = qs('#loader'); if (l) l.remove(); ST.refresh(); } })
      .to(bouton, { scale: 1.3, duration: .28, ease: 'back.out(2.4)' }, 0)
      .to(aide, { opacity: 0, duration: .22 }, 0)
      .to('.loader__inner, .loader__count', { opacity: 0, y: -16, duration: .42, ease: 'power2.in' }, .24)
      .to('.loader__panel--l', { xPercent: -100, duration: 1.05, ease: 'expo.inOut' }, .4)
      .to('.loader__panel--r', { xPercent: 100, duration: 1.05, ease: 'expo.inOut' }, '<')
      .add(debloque, '<.12')
      .add(heroIn, '<.05');
  }

  // — molette et doigt : c'est le defilement qui charge la page
  const COURSE = 1200;          // px de molette pour aller de 0 a 100
  let cumul = 0;
  const avance = d => {
    if (ouvert) return;
    cumul = Math.max(0, cumul + d);
    touche = true;
    aide.classList.add('is-gone');
    pose(cumul / COURSE);
  };
  const surMolette = e => { if (ouvert) return; e.preventDefault(); avance(e.deltaY); };
  addEventListener('wheel', surMolette, { passive: false });

  let doigtY = null;
  addEventListener('touchstart', e => { doigtY = e.touches[0].clientY; }, { passive: true });
  addEventListener('touchmove', e => {
    if (ouvert || doigtY === null) return;
    const d = doigtY - e.touches[0].clientY;
    doigtY = e.touches[0].clientY;
    avance(d * 2.4);
  }, { passive: true });

  // — glisser la part reste possible, en second
  let tire = false;
  const depuisX = e => {
    const r = piste.getBoundingClientRect();
    pose((e.clientX - r.left - bouton.offsetWidth / 2) / course());
  };
  const prend = e => {
    tire = true; touche = true; aide.classList.add('is-gone');
    try { bouton.setPointerCapture(e.pointerId); } catch {}
    depuisX(e);
  };
  bouton.addEventListener('pointerdown', prend);
  piste.addEventListener('pointerdown', prend);
  addEventListener('pointermove', e => { if (tire) depuisX(e); });
  addEventListener('pointerup', () => {
    if (!tire) return;
    tire = false;
    if (p < 1 && !ouvert) gsap.to({ v: p }, { v: 0, duration: .5, ease: 'power3.out', onUpdate() { pose(this.targets()[0].v); } });
  });

  // — clavier, pour qui n'a pas de souris
  bouton.addEventListener('keydown', e => {
    if (['ArrowRight', 'ArrowUp'].includes(e.key)) { touche = true; e.preventDefault(); pose(p + .12); }
    if (['ArrowLeft', 'ArrowDown'].includes(e.key)) { touche = true; e.preventDefault(); pose(p - .12); }
    if (['Enter', ' '].includes(e.key)) { touche = true; e.preventDefault(); gsap.to({ v: p }, { v: 1, duration: .6, ease: 'power2.inOut', onUpdate() { pose(this.targets()[0].v); } }); }
  });

  // — filet : personne ne reste coincé devant un rideau s'il n'a pas compris
  const secours = setTimeout(() => {
    if (touche || ouvert) return;
    gsap.to({ v: 0 }, { v: 1, duration: 2.2, ease: 'power2.inOut', onUpdate() { pose(this.targets()[0].v); } });
  }, 11000);

  pose(0);

  /* ---------- HERO ---------- */
  gsap.set('.hero__lede', { y: 22 });
  gsap.set('.mascotte--hero', { scale: 0, rotate: -60, opacity: 0 });

  function heroIn(){
    const tl = gsap.timeline();
    qsa('.hero__line[data-split]').forEach((line, i) =>
      tl.from(split(line), { yPercent: 116, duration: 1.15, ease: 'expo.out', stagger: .028, onComplete: () => unmask(line) }, i * .09));
    const poseScramble = scramble(qs('#heroScramble'));
    tl.to({ v: 0 }, { v: 1, duration: 1.35, ease: 'power2.inOut',
            onUpdate() { poseScramble(this.targets()[0].v); },
            onComplete() { poseScramble(1); } }, .28)
      .to(qsa('.hero__line.outline .split__c'), { color: '#161310', duration: .9, stagger: .03, ease: 'power2.out' }, .55)
      .from('#heroStage', { scale: .55, rotate: -32, opacity: 0, duration: 1.45, ease: 'expo.out' }, .1)
      .to('.doodle path', { strokeDashoffset: 0, duration: 1.1, stagger: .12, ease: 'power2.out' }, .5)
      .to('.hero__lede', { opacity: 1, y: 0, duration: .9, ease: 'expo.out' }, .6)
      .to('.mascotte--hero', { scale: 1, rotate: -12, opacity: 1, duration: 1.1, ease: 'back.out(1.6)' }, .75)
      .from('.hero__foot > *', { y: 26, opacity: 0, duration: .8, stagger: .1, ease: 'expo.out' }, .8);
  }

  gsap.timeline({ scrollTrigger: { trigger: '.hero', start: 'top top', end: '+=95%', pin: '.hero__pin', scrub: .7 } })
    .to('.hero__line--up', { yPercent: -70, opacity: .18, ease: 'none' }, 0)
    .to('.hero__line--dn', { yPercent: 70, opacity: .18, ease: 'none' }, 0)
    .to('#heroStage', { scale: 1.5, rotate: 48, ease: 'none' }, 0)
    .to('.mascotte--hero', { xPercent: -130, rotate: -40, ease: 'none' }, 0)
    .to('.hero__lede, .hero__foot, .hero__deco', { opacity: 0, ease: 'none' }, 0);

  const hstage = qs('#heroStage');
  if (FINE) qs('.hero__pin').addEventListener('mousemove', e => {
    const r = hstage.getBoundingClientRect();
    gsap.to(hstage, { x: (e.clientX - (r.left + r.width / 2)) * .05, y: (e.clientY - (r.top + r.height / 2)) * .05, duration: 1.1, ease: 'power3.out' });
  });

  /* ---------- HEADER / PROGRESSION ---------- */
  ST.create({ start: 'top -60', end: 99999, onToggle: s => qs('#head').classList.toggle('is-stuck', s.isActive) });
  const bar = qs('#progressBar');
  ST.create({ start: 0, end: 'max', onUpdate: s => gsap.set(bar, { width: (s.progress * 100).toFixed(2) + '%' }) });

  /* ---------- ASSEMBLAGE ---------- */
  const dust = particles(qs('#dust'), { n: 140, from: 'any', r: [.6, 2.6], vy: [.12, .55], drift: .25, fade: .0016, alpha: .55, color: () => '#FFF3DC' });
  const flies = qsa('.asm__fly');
  const SEATS = [[-1.05, -.78], [1.02, -.62], [-1.12, .52], [.96, .72], [-.16, -1.08], [.26, 1.04]];
  const seat = i => { const r = qs('#asmStage').getBoundingClientRect(); const u = Math.max(r.width, 260); return { x: SEATS[i][0] * u * .84, y: SEATS[i][1] * u * .8 }; };
  gsap.set(flies, { xPercent: -50, yPercent: -50, left: '50%', top: '50%', opacity: 0, scale: .5 });
  flies.forEach((f, i) => gsap.set(f, seat(i)));

  const steps = qsa('.asm__step');
  gsap.set(steps, { opacity: 0 }); gsap.set(steps[0], { opacity: 1 });
  let live = 0;
  const showStep = i => {
    if (i === live) return;
    // `overwrite` : un scroll rapide enchaîne les étapes, sans overwrite deux
    // textes restent à mi-opacité en même temps et plus rien n'est lisible.
    gsap.to(steps[live], { opacity: 0, y: -16, duration: .28, ease: 'power2.in', overwrite: true });
    live = i;
    gsap.fromTo(steps[i], { opacity: 0, y: 20 },
      { opacity: 1, y: 0, duration: .5, ease: 'expo.out', delay: .08, overwrite: true });
  };

  const line = qs('#asmLine'), dots = qsa('.asm__dots i');
  const tl = gsap.timeline({
    scrollTrigger: {
      trigger: '.asm', start: 'top top', end: '+=380%', pin: '.asm__pin', scrub: 1,
      onUpdate: s => {
        gsap.set(line, { strokeDashoffset: 1 - s.progress });
        const i = Math.min(3, (s.progress * 4.02) | 0);
        dots.forEach((d, j) => d.classList.toggle('is-on', j <= i));
        showStep(i);
      },
      onToggle: s => dust.on(s.isActive),
      onRefresh: () => flies.forEach((f, i) => gsap.set(f, seat(i)))
    }
  });
  const land = (f, at) => {
    tl.to(f, { opacity: 1, scale: 1, rotate: 180, duration: .1, ease: 'none' }, at)
      .to(f, { x: 0, y: 0, scale: .2, opacity: 0, rotate: 340, duration: .12, ease: 'power2.in' }, at + .1);
  };
  tl.fromTo('#asmStage .pz', { scale: .8, rotate: -16 }, { scale: 1, rotate: 0, duration: .24, ease: 'none' }, 0)
    .fromTo('#asmStage .pz [data-l="dough"]', { opacity: 0 }, { opacity: 1, duration: .08, ease: 'none' }, .02);
  land(flies[5], .04);
  tl.fromTo('#asmStage .pz [data-l="sauce"]', { opacity: 0 }, { opacity: 1, duration: .09, ease: 'none' }, .30);
  land(flies[0], .26);
  tl.fromTo('#asmStage .pz [data-l="cheese"]', { opacity: 0 }, { opacity: 1, duration: .09, ease: 'none' }, .55);
  land(flies[1], .51);
  tl.fromTo('#asmStage .pz [data-l="top"]', { opacity: 0 }, { opacity: 1, duration: .08, ease: 'none' }, .79);
  land(flies[2], .74); land(flies[3], .70); land(flies[4], .66);
  tl.fromTo('#asmStage .pz [data-l="bake"]', { opacity: 0 }, { opacity: 1, duration: .1, ease: 'none' }, .86)
    .to('#asmStage .pz', { scale: 1.08, rotate: 10, duration: .14, ease: 'none' }, .86);

  // impact : la pizza tombe sur la sole quand la section arrive
  ST.create({ trigger: '.asm', start: 'top 70%', once: true,
    onEnter: () => gsap.from('#asmStage', { y: -70, duration: 1.2, ease: 'elastic.out(1,.42)' }) });

  /* ---------- BANDEAUX CROISÉS ---------- */
  const marqs = [[qs('#marq1'), -50, 24], [qs('#marq2'), 50, 30]];
  const tls = marqs.map(([row, to, dur]) => {
    row.innerHTML += row.innerHTML;
    gsap.set(row, { xPercent: to > 0 ? -50 : 0 });
    return gsap.to(row, { xPercent: to > 0 ? 0 : -50, duration: dur, ease: 'none', repeat: -1 });
  });
  let vel = 1;
  ST.create({ start: 0, end: 'max', onUpdate: s => {
    // plafond bas : au-delà le texte du bandeau devient illisible
    const v = 1 + Math.min(Math.abs(s.getVelocity()) / 340, 3.4);
    if (v > vel) vel = v;
    tls.forEach(t => t.timeScale(vel * (s.direction === -1 ? -1 : 1)));
  }});
  gsap.ticker.add(() => { vel += (1 - vel) * .045; });

  /* ---------- LE PROCÉDÉ : tuiles ---------- */
  const tiles = qsa('.tile');
  tiles.forEach((tile, i) => {
    gsap.fromTo(tile.querySelector('.tile__media'), { clipPath: 'inset(0 0 100% 0)' },
      { clipPath: 'inset(0 0 0% 0)', duration: 1.3, ease: 'expo.out',
        scrollTrigger: { trigger: tile, start: 'top 84%', once: true } });
    gsap.from(tile.querySelector('.tile__body'), { y: 44, opacity: 0, duration: 1, ease: 'expo.out',
      scrollTrigger: { trigger: tile, start: 'top 84%', once: true } });
    // la carte recule et s'assombrit quand la suivante vient se poser dessus
    // `fromTo` obligatoire : sans valeur de départ, GSAP interpole depuis
    // `filter: none` et la carte traverse des valeurs absurdes — elle devenait noire.
    if (i < tiles.length - 1) gsap.fromTo(tile,
      { scale: 1, filter: 'brightness(1)' },
      { scale: .95 - i * .012, filter: 'brightness(.74)', ease: 'none',
        scrollTrigger: { trigger: tiles[i + 1], start: 'top 92%', end: 'top 34%', scrub: true } });
  });
  qsa('.odo').forEach(buildOdo);
  qsa('[data-spark]').forEach(cv => {
    const sp = particles(cv, { n: 46, from: 'bottom', r: [.8, 2.4], vy: [.5, 1.9], drift: .5, fade: .004, alpha: .9,
      color: p => p.r > 1.8 ? '#FFD27A' : '#FF8A2B' });
    ST.create({ trigger: cv, start: 'top bottom', end: 'bottom top', onToggle: s => sp.on(s.isActive) });
  });

  /* ---------- LES VAGUES ---------- */
  qsa('.wave').forEach(w => {
    gsap.fromTo(w.querySelector('svg'), { scaleY: .55 }, { scaleY: 1.25, ease: 'none', transformOrigin: w.classList.contains('wave--up') ? '50% 100%' : '50% 0%',
      scrollTrigger: { trigger: w, start: 'top bottom', end: 'bottom top', scrub: true } });
  });

  /* ---------- CARTE ---------- */
  ST.batch('.pcard', { start: 'top 90%',
    onEnter: b => gsap.fromTo(b, { opacity: 0, y: 56, rotate: -3, scale: .95 },
      { opacity: 1, y: 0, rotate: 0, scale: 1, duration: 1.05, ease: 'expo.out', stagger: .09, overwrite: true }) });

  /* ---------- LE FOUR ---------- */
  gsap.fromTo('#fourImg', { clipPath: 'inset(0 0 100% 0)' }, { clipPath: 'inset(0 0 0% 0)', duration: 1.5, ease: 'expo.out',
    scrollTrigger: { trigger: '.four', start: 'top 74%', once: true } });
  gsap.to('#fourImg', { yPercent: -9, ease: 'none', scrollTrigger: { trigger: '.four', start: 'top bottom', end: 'bottom top', scrub: true } });

  /* ---------- GALERIE ÉPARPILLÉE ---------- */
  const ROT = [-5, 3.5, -2.5, 5], OFF = [-24, 30, -12, 36];
  qsa('.shot').forEach((el, i) => {
    gsap.set(el, { rotate: ROT[i], y: OFF[i] });
    gsap.fromTo(el, { y: OFF[i] + 90, opacity: 0, rotate: ROT[i] * 2.4 },
      { y: OFF[i], opacity: 1, rotate: ROT[i], duration: 1.2, ease: 'expo.out', delay: i * .1,
        scrollTrigger: { trigger: '.gal__set', start: 'top 86%', once: true } });
  });
  dragRow(qs('#galDrag'), qs('#galSet'));
  imageTrail(qs('.gal'), qs('#trail'));
  const gw = qs('.gal__word');
  gsap.to(gw, { xPercent: -50, duration: 34, ease: 'none', repeat: -1 });
  gsap.to(gw, { xPercent: '-=14', ease: 'none', scrollTrigger: { trigger: '.gal', start: 'top bottom', end: 'bottom top', scrub: true } });

  /* ---------- RÉVÉLATIONS ---------- */
  qsa('[data-reveal]').filter(e => !e.closest('.hero')).forEach(el =>
    gsap.fromTo(el, { opacity: 0, y: 26 }, { opacity: 1, y: 0, duration: 1, ease: 'expo.out',
      scrollTrigger: { trigger: el, start: 'top 90%', once: true } }));

  qsa('[data-split]').filter(e => !e.closest('.hero')).forEach(el => {
    const chars = split(el);
    const tlx = gsap.timeline({ scrollTrigger: { trigger: el, start: 'top 88%', once: true } });
    tlx.from(chars, { yPercent: 110, duration: 1.05, ease: 'expo.out', stagger: .024, onComplete: () => unmask(el) });
    if (el.classList.contains('outline'))
      tlx.to(chars, { color: el.classList.contains('outline--cream') ? '#FFF3DC' : '#161310', duration: .8, stagger: .035, ease: 'power2.out' }, .45);
  });

  qsa('[data-split-words]').forEach(el =>
    gsap.from(split(el, 'words'), { yPercent: 106, opacity: 0, duration: .95, ease: 'expo.out', stagger: .045,
      onComplete: () => unmask(el),
      scrollTrigger: { trigger: el, start: 'top 86%', once: true } }));

  /* ---------- FOOTER ---------- */
  gsap.fromTo('.foot__word', { yPercent: 36, opacity: 0 }, { yPercent: 0, opacity: 1, ease: 'none',
    scrollTrigger: { trigger: '.foot', start: 'top 92%', end: 'bottom bottom', scrub: .8 } });
  gsap.from('.foot__cols > *', { y: 30, opacity: 0, duration: .9, stagger: .08, ease: 'expo.out',
    scrollTrigger: { trigger: '.foot', start: 'top 84%', once: true } });

  /* ---------- BOUTONS MAGNÉTIQUES ---------- */
  if (FINE) qsa('.magnet').forEach(el => {
    el.addEventListener('mousemove', e => {
      const r = el.getBoundingClientRect();
      gsap.to(el, { x: (e.clientX - r.left - r.width / 2) * .35, y: (e.clientY - r.top - r.height / 2) * .45, duration: .5, ease: 'power3.out' });
    });
    el.addEventListener('mouseleave', () => gsap.to(el, { x: 0, y: 0, duration: .8, ease: 'elastic.out(1,.4)' }));
  });

  /* ---------- CURSEUR ---------- */
  if (FINE) {
    document.body.classList.add('has-cursor');
    const cur = qs('#cursor'), dot = qs('.cursor__dot'), ring = qs('.cursor__ring'), label = qs('.cursor__label');
    const p = { x: innerWidth / 2, y: innerHeight / 2 }, r = { ...p };
    addEventListener('mousemove', e => { p.x = e.clientX; p.y = e.clientY; gsap.set(dot, { x: p.x, y: p.y }); });
    gsap.ticker.add(() => { r.x += (p.x - r.x) * .14; r.y += (p.y - r.y) * .14; gsap.set(ring, { x: r.x, y: r.y }); });
    qsa('a, button, [data-cursor], .pcard').forEach(el => {
      el.addEventListener('mouseenter', () => { cur.classList.add('is-hot'); label.textContent = el.dataset.cursor || ''; });
      el.addEventListener('mouseleave', () => cur.classList.remove('is-hot'));
    });
  }

  manifeste();
  railHorizontal();
  accordDeTeinte();
  skewVitesse();

  if (document.fonts) document.fonts.ready.then(() => { lenis && lenis.resize(); ST.refresh(); });
  addEventListener('resize', () => { lenis && lenis.resize(); ST.refresh(); });
}


/* ==========================================================================
   8 bis. LES SÉQUENCES AJOUTÉES
   Chacune est autonome : elle trouve ses éléments, ou ne fait rien.
   ========================================================================== */

/* Décodage de texte. Chaque lettre reçoit une case dont la largeur est figée sur
   la lettre finale : sans ça le mot se remesure à chaque image et tremble — c'est
   ce qui rendait « brucia » bancal au chargement. Renvoie un poseur de progression
   que la timeline pilote, plutôt qu'une tween autonome qui démarrerait toute seule. */
function scramble(el){
  if (!el) return () => {};
  const cible = [...el.textContent];
  const pool = 'abcdefghijklmnopqrstuvwxyz';
  el.textContent = '';
  const cases = cible.map(c => {
    const sp = document.createElement('span');
    sp.className = 'sc'; sp.style.display = 'inline-block'; sp.style.textAlign = 'center';
    sp.textContent = c; el.appendChild(sp); return sp;
  });
  // mesure APRÈS insertion, sur la lettre définitive
  cases.forEach(sp => { sp.style.width = sp.getBoundingClientRect().width.toFixed(2) + 'px'; });
  return p => {
    const n = p * cases.length;
    cases.forEach((sp, i) => { sp.textContent = i < n ? cible[i] : pool[(Math.random() * pool.length) | 0]; });
  };
}

/* Odomètre — une colonne de chiffres par rang, qui fait un tour complet avant
   de s'arrêter sur le bon. Piloté au scrub, donc réversible. */
function buildOdo(el){
  const gsap = window.gsap, ST = window.ScrollTrigger;
  const cible = el.dataset.to || '0';
  const rangs = [...cible].map(Number);
  el.innerHTML = rangs.map(() =>
    `<span class="odo__c"><span class="odo__r">${Array.from({ length: 21 }, (_, i) => `<span>${i % 10}</span>`).join('')}</span></span>`).join('');
  const cols = [...el.querySelectorAll('.odo__r')];
  ST.create({
    trigger: el.closest('.tile') || el, start: 'top 86%', end: 'bottom 58%', scrub: .6,
    onUpdate: s => cols.forEach((c, i) => gsap.set(c, { y: -((10 + rangs[i]) * s.progress) + 'em' }))
  });
}

/* Manifeste — chaque mot passe de l'encre pâle à l'encre pleine au scroll.
   Deux mots portent un aperçu : les survoler fait apparaître la scène. */
function manifeste(){
  const gsap = window.gsap, ST = window.ScrollTrigger;
  const el = document.querySelector('#maniTxt');
  if (!el) return;

  // on découpe en mots sans casser les <b>, en remplaçant les nœuds texte
  const marche = n => {
    [...n.childNodes].forEach(c => {
      if (c.nodeType === 3) {
        const frag = document.createDocumentFragment();
        c.textContent.split(/(\s+)/).forEach(t => {
          if (!t.trim()) return frag.appendChild(document.createTextNode(t));
          const w = document.createElement('span'); w.className = 'w'; w.textContent = t;
          frag.appendChild(w);
        });
        n.replaceChild(frag, c);
      } else if (c.nodeType === 1) {
        c.classList.add('w');
      }
    });
  };
  marche(el);

  const mots = [...el.querySelectorAll('.w')];
  ST.create({
    trigger: el, start: 'top 78%', end: 'bottom 52%', scrub: .4,
    onUpdate: s => {
      const seuil = s.progress * mots.length;
      mots.forEach((m, i) => gsap.set(m, { color: i < seuil ? '#161310' : 'rgba(22,19,16,.15)' }));
    }
  });

  // aperçu flottant sur les mots marqués
  const peek = document.querySelector('#peek');
  if (!peek || !matchMedia('(pointer:fine)').matches) return;
  const pos = { x: 0, y: 0 };
  addEventListener('mousemove', e => { pos.x = e.clientX; pos.y = e.clientY; });
  gsap.ticker.add(() => gsap.set(peek, { x: pos.x + 130, y: pos.y, xPercent: -50, yPercent: -50 }));
  el.querySelectorAll('[data-peek]').forEach(b => {
    b.addEventListener('mouseenter', () => {
      peek.innerHTML = photo(b.dataset.peek === 'cuisson' ? 'pizza-four' : 'pate') || (SCENE[b.dataset.peek] || SCENE.pate)();
      gsap.fromTo(peek, { opacity: 0, scale: .82, rotate: -6 }, { opacity: 1, scale: 1, rotate: -3, duration: .5, ease: 'expo.out' });
    });
    b.addEventListener('mouseleave', () => gsap.to(peek, { opacity: 0, scale: .9, duration: .3 }));
  });
}

/* La carte en rail horizontal : le scroll vertical pousse la rangée de côté.
   Désactivé sous 861 px, où la grille redevient verticale. */
function railHorizontal(){
  const gsap = window.gsap;
  gsap.matchMedia().add('(min-width: 861px)', () => {
    const rail = document.querySelector('#rail'), track = document.querySelector('#carteGrid');
    if (!rail || !track) return;
    const dist = () => Math.max(0, track.scrollWidth - innerWidth + 48);
    const t = gsap.to(track, {
      x: () => -dist(), ease: 'none',
      scrollTrigger: { trigger: rail, start: 'top 14%', end: () => '+=' + (dist() + innerHeight * .5),
                       pin: true, scrub: 1, invalidateOnRefresh: true, anticipatePin: 1 }
    });
    return () => { t.scrollTrigger && t.scrollTrigger.kill(); t.kill(); gsap.set(track, { x: 0 }); };
  });
}

/* Rangée tirable à la main, avec inertie. */
function dragRow(wrap, inner){
  if (!wrap || !inner) return;
  const gsap = window.gsap;
  let x = 0, v = 0, down = false, lastX = 0, max = 0;
  const mesure = () => { max = Math.max(0, inner.scrollWidth - wrap.clientWidth); };
  mesure(); addEventListener('resize', mesure);
  const borne = n => Math.max(-max, Math.min(0, n));

  wrap.addEventListener('pointerdown', e => {
    down = true; lastX = e.clientX; v = 0;
    wrap.classList.add('is-grabbing'); wrap.setPointerCapture(e.pointerId);
  });
  wrap.addEventListener('pointermove', e => {
    if (!down) return;
    const d = e.clientX - lastX; lastX = e.clientX;
    v = d; x = borne(x + d);
    gsap.set(inner, { x });
  });
  const relache = () => { down = false; wrap.classList.remove('is-grabbing'); };
  wrap.addEventListener('pointerup', relache);
  wrap.addEventListener('pointercancel', relache);
  gsap.ticker.add(() => {
    if (down || Math.abs(v) < .1) return;
    v *= .93; x = borne(x + v);
    gsap.set(inner, { x });
  });
}

/* Traînée d'images : bouger la souris dans la galerie sème des plans
   qui s'effacent derrière le curseur. */
function imageTrail(zone, couche){
  if (!zone || !couche || !matchMedia('(pointer:fine)').matches) return;
  const gsap = window.gsap;
  const kinds = ['pate', 'sauce-bol', 'mozza-lait', 'comptoir', 'braises'];
  let lastX = 0, lastY = 0, k = 0, vivants = 0;
  zone.addEventListener('mousemove', e => {
    if (Math.hypot(e.clientX - lastX, e.clientY - lastY) < 130 || vivants > 10) return;
    lastX = e.clientX; lastY = e.clientY;
    const d = document.createElement('div');
    d.className = 'tr';
    const kind = kinds[k++ % kinds.length];
    d.innerHTML = photo(kind) || (SCENE[kind] || SCENE.pate)();
    couche.appendChild(d); vivants++;
    gsap.fromTo(d,
      { x: e.clientX, y: e.clientY, scale: .5, rotate: (Math.random() - .5) * 26, opacity: 0 },
      { scale: 1, opacity: 1, duration: .38, ease: 'expo.out' });
    gsap.to(d, { opacity: 0, scale: .82, y: e.clientY + 40, duration: .7, delay: .38, ease: 'power2.in',
      onComplete: () => { d.remove(); vivants--; } });
  });
}

/* L'en-tête, le curseur et la barre prennent la teinte de la section traversée. */
function accordDeTeinte(){
  const ST = window.ScrollTrigger;
  const head = document.querySelector('#head'), cur = document.querySelector('#cursor'), bar = document.querySelector('#progressBar');
  const SOMBRE = { green: 1, char: 1, red: 1 };
  const pose = t => {
    const sombre = !!SOMBRE[t];
    head.classList.toggle('on-dark', sombre);
    cur && cur.classList.toggle('on-dark', sombre);
    if (bar) bar.style.background = t === 'red' ? '#FFF3DC' : t === 'cream' ? '#E01B13' : '#F2B33D';
  };
  document.querySelectorAll('[data-tone]').forEach(sec => ST.create({
    trigger: sec, start: 'top 64px', end: 'bottom 64px',
    onEnter: () => pose(sec.dataset.tone), onEnterBack: () => pose(sec.dataset.tone)
  }));
  pose('cream');
}

/* Inclinaison à la vélocité : les cartes penchent selon la vitesse du scroll. */
function skewVitesse(){
  const gsap = window.gsap, ST = window.ScrollTrigger;
  // uniquement les visuels : incliner du texte le rend illisible dès que ça va vite
  const cibles = [...document.querySelectorAll('.pcard__img, .tile__media, .shot > div')];
  if (!cibles.length) return;
  let cible = 0, actuel = 0;
  ST.create({ start: 0, end: 'max', onUpdate: s => { cible = Math.max(-3.5, Math.min(3.5, s.getVelocity() / -560)); } });
  gsap.ticker.add(() => {
    cible += (0 - cible) * .06;
    if (Math.abs(cible - actuel) < .02) return;
    actuel += (cible - actuel) * .16;
    gsap.set(cibles, { skewY: actuel });
  });
}

/* ==========================================================================
   9. FILTRES DE LA CARTE
   ========================================================================== */
function setupFilters(){
  const wrap = qs('#filters'); if (!wrap || wrap.dataset.on) return;
  wrap.dataset.on = '1';
  const pill = qs('#pill'), btns = qsa('button', wrap);
  const move = b => { pill.style.width = b.offsetWidth + 'px'; pill.style.transform = `translateX(${b.offsetLeft - 5}px)`; };
  requestAnimationFrame(() => move(btns[0]));
  addEventListener('resize', () => move(qs('button.is-on', wrap)));
  btns.forEach(b => b.addEventListener('click', () => {
    btns.forEach(x => x.classList.toggle('is-on', x === b));
    move(b);
    const f = b.dataset.f;
    qsa('.pcard').forEach(c => c.classList.toggle('is-off', f !== 'all' && c.dataset.f !== f));
    window.ScrollTrigger && window.ScrollTrigger.refresh();
  }));
}

})();
