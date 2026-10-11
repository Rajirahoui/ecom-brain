#!/usr/bin/env node
// Construit le bundle navigateur : node _Scripts/luckas/widget/construire.mjs <sortie.js>
import { build } from 'esbuild';
import { fileURLToPath } from 'node:url';

const sortie = process.argv[2];
if (!sortie) { console.error('Usage : node _Scripts/luckas/widget/construire.mjs <sortie.js>'); process.exit(2); }
await build({
  entryPoints: [fileURLToPath(new URL('./entree.mjs', import.meta.url))],
  bundle: true, format: 'iife', minify: true, target: ['es2020'], outfile: sortie, legalComments: 'none'
});
console.log(`Écrit : ${sortie}`);
