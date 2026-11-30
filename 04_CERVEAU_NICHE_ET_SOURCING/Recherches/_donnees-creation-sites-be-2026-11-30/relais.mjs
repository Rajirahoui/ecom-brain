// Relay: HTTP POST 127.0.0.1:PORT {"name","arguments"} -> Playwright MCP (extension mode) tools/call
// Token comes from env PLAYWRIGHT_MCP_EXTENSION_TOKEN.
import { spawn } from 'node:child_process';
import http from 'node:http';
const PORT = +(process.env.RELAY_PORT || 8768);
const child = spawn('npx', ['-y', '@playwright/mcp@latest', '--extension'], {
  env: process.env, stdio: ['pipe', 'pipe', 'inherit'],
});
let buf = '', nextId = 1;
const pending = new Map();
child.stdout.on('data', d => {
  buf += d.toString();
  let i;
  while ((i = buf.indexOf('\n')) >= 0) {
    const line = buf.slice(0, i).trim(); buf = buf.slice(i + 1);
    if (!line) continue;
    let m; try { m = JSON.parse(line); } catch { continue; }
    if (m.id != null && pending.has(m.id)) { pending.get(m.id)(m); pending.delete(m.id); }
  }
});
child.on('exit', c => { console.log('mcp exit', c); process.exit(1); });
function rpc(method, params) {
  const id = nextId++;
  child.stdin.write(JSON.stringify({ jsonrpc: '2.0', id, method, params }) + '\n');
  return new Promise(r => pending.set(id, r));
}
await rpc('initialize', { protocolVersion: '2025-03-26', capabilities: {}, clientInfo: { name: 'relay', version: '1' } });
child.stdin.write(JSON.stringify({ jsonrpc: '2.0', method: 'notifications/initialized' }) + '\n');
http.createServer((req, res) => {
  let b = ''; req.on('data', d => b += d);
  req.on('end', async () => {
    try {
      const { name, arguments: args } = JSON.parse(b);
      const r = await rpc('tools/call', { name, arguments: args || {} });
      res.writeHead(200, { 'content-type': 'application/json' }); res.end(JSON.stringify(r));
    } catch (e) { res.writeHead(500); res.end(String(e)); }
  });
}).listen(PORT, '127.0.0.1', () => console.log('relay on', PORT));
