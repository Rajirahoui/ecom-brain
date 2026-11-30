// Tests du robot d'indexation _Scripts/gsc_indexer.mjs : node --test _Scripts/test_gsc_indexer.mjs
// 30/11 : l'onglet Search Console, gelé par Chrome en arrière-plan, n'a jamais répondu. Le robot est resté
// 5 h 25 sur la 1re page sans rien écrire, jusqu'à la fermeture de Chrome. Un faux Chrome rejoue la panne :
// il accepte la connexion de l'onglet mais ne répond à aucune commande.
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { createServer } from 'node:http';
import { createHash } from 'node:crypto';
import { spawn } from 'node:child_process';
import { mkdtempSync, writeFileSync, readFileSync, existsSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';

const ROBOT = join(dirname(fileURLToPath(import.meta.url)), 'gsc_indexer.mjs');

function fauxChromeGele() {
  const journal = [];
  const serveur = createServer((req, res) => {
    const port = serveur.address().port;
    if (req.url === '/json/list') {
      res.end(JSON.stringify([{ id: 'T1', type: 'page', url: 'https://search.google.com/search-console?resource_id=sc-domain%3Ax',
        webSocketDebuggerUrl: `ws://127.0.0.1:${port}/devtools/page/T1` }]));
    } else if (req.url.startsWith('/json/activate/')) {
      journal.push('activate ' + req.url.slice('/json/activate/'.length));
      res.end('Target activated');
    } else { res.statusCode = 404; res.end(); }
  });
  serveur.on('upgrade', (req, socket) => {   // poignée de main WebSocket, puis silence : l'onglet gelé
    journal.push('connexion');
    const cle = createHash('sha1').update(req.headers['sec-websocket-key'] + '258EAFA5-E914-47DA-95CA-C5AB0DC85B11').digest('base64');
    socket.write(`HTTP/1.1 101 Switching Protocols\r\nUpgrade: websocket\r\nConnection: Upgrade\r\nSec-WebSocket-Accept: ${cle}\r\n\r\n`);
    socket.on('error', () => {});
  });
  return new Promise(r => serveur.listen(0, '127.0.0.1', () => r({ serveur, journal, port: serveur.address().port })));
}

function lancer(port, dossier) {
  writeFileSync(join(dossier, 'urls.txt'), 'https://le-tabouret-de-bar.com/products/a\n');
  const registre = join(dossier, 'registre.tsv');
  const p = spawn(process.execPath, [ROBOT, join(dossier, 'urls.txt'), registre, '--demander'],
    { env: { ...process.env, GSC_PORT: String(port), GSC_DELAI_CDP_MS: '1500' } });
  let sortie = '';
  p.stdout.on('data', d => sortie += d); p.stderr.on('data', d => sortie += d);
  return new Promise(r => {
    const garde = setTimeout(() => { p.kill(); r({ code: 'bloqué', sortie, registre }); }, 15000);
    p.on('exit', code => { clearTimeout(garde); r({ code, sortie, registre }); });
  });
}

test("onglet qui ne répond plus : le robot s'arrête vite, en erreur, sans rien écrire au registre", async () => {
  const { serveur, port } = await fauxChromeGele();
  try {
    const r = await lancer(port, mkdtempSync(join(tmpdir(), 'gsc-')));
    assert.notEqual(r.code, 'bloqué', 'le robot attend encore après 15 s');
    assert.notEqual(r.code, 0);
    assert.match(r.sortie, /ne répond plus/);
    assert.ok(!existsSync(r.registre) || readFileSync(r.registre, 'utf8') === '', 'une page a été notée sans réponse de Chrome');
  } finally { serveur.close(); }
});

test("le robot active l'onglet Search Console avant de s'y brancher (Chrome gèle les onglets d'arrière-plan)", async () => {
  const { serveur, journal, port } = await fauxChromeGele();
  try {
    await lancer(port, mkdtempSync(join(tmpdir(), 'gsc-')));
    assert.deepEqual(journal.slice(0, 2), ['activate T1', 'connexion']);
  } finally { serveur.close(); }
});
