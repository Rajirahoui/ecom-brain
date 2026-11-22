// Client MCP minimal : lance @playwright/mcp --extension (jeton dans TOK) et exécute un code Playwright.
// Usage : TOK=... node mcp-ext.cjs <fichier-code.js> <sortie.txt> [arg JSON passé au code via __ARG__]
const { spawn } = require('child_process');
const fs = require('fs');

const [codeFile, outFile, arg] = process.argv.slice(2);
let code = fs.readFileSync(codeFile, 'utf8').replace('__ARG__', arg || 'null');

const child = spawn('cmd', ['/c', 'npx', '-y', '@playwright/mcp@latest', '--extension'], {
  env: { ...process.env, PLAYWRIGHT_MCP_EXTENSION_TOKEN: process.env.TOK, PLAYWRIGHT_MCP_PROFILE_DIR_NAME: process.env.PROFIL || 'Profile 1' },
  stdio: ['pipe', 'pipe', 'pipe'],
});
child.stderr.on('data', d => process.stderr.write('[srv] ' + d));
let buf = '', id = 0;
const waiting = {};
child.stdout.on('data', d => {
  buf += d;
  let i;
  while ((i = buf.indexOf('\n')) >= 0) {
    const line = buf.slice(0, i); buf = buf.slice(i + 1);
    if (!line.trim()) continue;
    let m; try { m = JSON.parse(line); } catch (e) { continue; }
    if (m.id != null && waiting[m.id]) { waiting[m.id](m); delete waiting[m.id]; }
  }
});
const send = (method, params, notif) => new Promise(res => {
  const msg = { jsonrpc: '2.0', method, params };
  if (!notif) { msg.id = ++id; waiting[id] = res; } else res();
  child.stdin.write(JSON.stringify(msg) + '\n');
});

(async () => {
  const t = setTimeout(() => { console.error('TIMEOUT global'); child.kill(); process.exit(2); }, 25 * 60 * 1000);
  await send('initialize', { protocolVersion: '2025-06-18', capabilities: {}, clientInfo: { name: 'releve', version: '1' } });
  await send('notifications/initialized', {}, true);
  const r = await send('tools/call', { name: 'browser_run_code_unsafe', arguments: { code } });
  const txt = (r.result?.content || []).map(c => c.text || '').join('\n') || JSON.stringify(r.error || r);
  fs.writeFileSync(outFile, txt);
  console.log('OK', outFile, txt.length, 'car.', r.result?.isError ? 'ERREUR OUTIL' : '');
  clearTimeout(t);
  child.kill();
  process.exit(0);
})();
