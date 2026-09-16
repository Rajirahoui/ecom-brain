// Rend un .dc.html en HTML autonome : execute renderVals(), resout sc-if / sc-for / {{holes}}.
// Les balises sc-* sont appariees en comptant l'imbrication, pas par regex non-greedy.
import fs from 'node:fs';

const file = process.argv[2], out = process.argv[3];
const src = fs.readFileSync(file, 'utf8');

const helmet = (src.match(/<helmet>([\s\S]*?)<\/helmet>/) || [, ''])[1];
const tpl = src.match(/<x-dc>([\s\S]*?)<\/x-dc>/)[1].replace(/<helmet>[\s\S]*?<\/helmet>/, '');
const js = (src.match(/<script data-dc-script[^>]*>([\s\S]*?)<\/script>/) || [, ''])[1];

class DCLogic { constructor(p) { this.props = p || {}; } setState() {} forceUpdate() {} }
const Component = new Function('DCLogic', js + '\nreturn Component;')(DCLogic);
const inst = new Component({});
const vals = inst.renderVals ? inst.renderVals() : {};

const look = (scope, path) =>
  path.split('.').reduce((o, k) => (o == null ? undefined : o[k]), scope);

// Trouve l'index du </tag> qui ferme le <tag ...> ouvert a `openEnd`.
function matchClose(html, tag, openEnd) {
  const open = new RegExp(`<${tag}\\b`, 'g'), close = new RegExp(`</${tag}>`, 'g');
  let depth = 1, i = openEnd;
  while (i < html.length) {
    open.lastIndex = i; close.lastIndex = i;
    const o = open.exec(html), c = close.exec(html);
    if (!c) return -1;
    if (o && o.index < c.index) { depth++; i = o.index + 1; }
    else { depth--; if (depth === 0) return c.index; i = c.index + 1; }
  }
  return -1;
}

function expand(html, scope) {
  // sc-for
  for (;;) {
    const m = /<sc-for\s+list="\{\{\s*([\w.$]+)\s*\}\}"\s+as="(\w+)"[^>]*>/.exec(html);
    if (!m) break;
    const bodyStart = m.index + m[0].length;
    const closeAt = matchClose(html, 'sc-for', bodyStart);
    if (closeAt < 0) throw new Error('sc-for non ferme dans ' + file);
    const body = html.slice(bodyStart, closeAt);
    const arr = look(scope, m[1]) || [];
    const rendered = arr
      .map((it, i) => expand(body, Object.assign({}, scope, { [m[2]]: it, $index: i })))
      .join('');
    html = html.slice(0, m.index) + rendered + html.slice(closeAt + '</sc-for>'.length);
  }
  // sc-if
  for (;;) {
    const m = /<sc-if\s+value="\{\{\s*([\w.$]+)\s*\}\}"[^>]*>/.exec(html);
    if (!m) break;
    const bodyStart = m.index + m[0].length;
    const closeAt = matchClose(html, 'sc-if', bodyStart);
    if (closeAt < 0) throw new Error('sc-if non ferme dans ' + file);
    const body = html.slice(bodyStart, closeAt);
    const keep = look(scope, m[1]) ? expand(body, scope) : '';
    html = html.slice(0, m.index) + keep + html.slice(closeAt + '</sc-if>'.length);
  }
  // holes
  return html.replace(/\{\{\s*([\w.$]+)\s*\}\}/g, (m, p) => {
    const v = look(scope, p);
    return v === undefined || v === null || typeof v === 'function' ? '' : String(v);
  });
}

const body = expand(tpl, vals);
for (const t of ['sc-for', 'sc-if', '{{']) {
  if (body.includes(t)) { console.error('RESIDU', t, 'dans', file); process.exit(1); }
}
fs.writeFileSync(out,
  `<!doctype html><html><head><meta charset="utf-8">${helmet}</head><body>${body}</body></html>`);
console.log('ok', out);
