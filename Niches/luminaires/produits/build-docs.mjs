// Écrit, pour chaque produit, sources.json (traçabilité) et fiche.md (copie lisible).
// Les deux sont dérivés de products.data.mjs : une seule source de vérité pour le texte.
import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import { fileURLToPath } from 'node:url';
import { PRODUCTS } from './products.data.mjs';

const here = path.dirname(fileURLToPath(import.meta.url));
const rawRoot = path.join(here, '..', '..', '..', 'raw');

// Les captures fournisseur sont rangees par date de releve. Un produit aspire plus tard vit
// dans son propre dossier date : on cherche donc la capture dans tous les lots, du plus
// recent au plus ancien, au lieu de coder en dur le lot du 7 septembre.
const rawLots = fs.readdirSync(rawRoot)
  .filter(d => d.startsWith('aliexpress-luminaires-'))
  .sort()
  .reverse();

const findCapture = id => {
  for (const lot of rawLots) {
    const f = path.join(rawRoot, lot, `ae-${id}.json`);
    if (fs.existsSync(f)) return { file: f, checkedAt: lot.replace('aliexpress-luminaires-', '') };
  }
  throw new Error(`capture fournisseur introuvable pour ae-${id} dans raw/aliexpress-luminaires-*`);
};
const hash8 = u => crypto.createHash('sha1').update(u).digest('hex').slice(0, 8);

// Une image generee ne vient d'aucune galerie fournisseur : elle n'a pas d'URL source,
// elle a une serie et un PROMPTS.md. On la trace comme telle au lieu d'echouer.
const generatedFrom = file => {
  const m = file.match(/\.\.\/carrousels\/([^/]+)\//);
  return m ? m[1] : null;
};

function aliexpressSources(p) {
  const id = p.dir.replace('ae-', '');
  const found = findCapture(id);
  const capture = JSON.parse(fs.readFileSync(found.file, 'utf8'));
  const byHash = new Map(capture.gallery.map(u => [hash8(u), u]));
  const images = p.views.map(([file, , alt], i) => {
    const serie = generatedFrom(file);
    const local = `../../assets/products/${p.assetDir}/${file}`.replace(`products/${p.assetDir}/../`, '');
    if (serie) return { order: i + 1, local, source: null, generated: serie, alt };
    const source = byHash.get(file.replace(/^\d+-/, '').replace(/\.\w+$/, ''));
    if (!source) throw new Error(`${p.dir} : URL source introuvable pour ${file}`);
    return { order: i + 1, local: `../../assets/products/${p.assetDir}/${file}`, source, alt };
  });
  return {
    supplier: 'AliExpress',
    supplier_product_id: id,
    source_url: capture.url,
    supplier_title: capture.title,
    checked_at: found.checkedAt,
    supplier_delivery_notice: capture.delivery,
    images
  };
}

function temuSources(p) {
  const existing = JSON.parse(fs.readFileSync(path.join(here, p.dir, 'sources.json'), 'utf8'));
  return {
    supplier: existing.supplier,
    supplier_product_id: existing.supplier_product_id,
    supplier_reference: existing.supplier_reference,
    source_url: existing.source_url,
    checked_at: existing.checked_at || CHECKED_AT,
    supplier_delivery_notice: existing.supplier_delivery_notice || null,
    images: p.views.map(([file, , alt], i) => {
      const serie = generatedFrom(file);
      const local = `../../assets/products/${p.assetDir}/${file}`.replace(`products/${p.assetDir}/../`, '');
      if (serie) return { order: i + 1, local, source: null, generated: serie, alt };
      const prev = (existing.images || []).find(im => String(im.local || '').endsWith(`/${file}`));
      return { order: i + 1, local, source: prev ? prev.source : null, alt };
    })
  };
}

const bullet = lines => lines.map(l => `- ${l}`).join('\n');

function ficheMd(p) {
  const variants = [
    `- ${p.colorLabel} : ${Object.values(p.colors).map(c => c.label).join(', ')}`,
    `- ${p.sizeLabel} : ${p.sizes.map(s => s.label).join(', ')}`
  ].join('\n');
  return `# ${p.heading}

> Statut : **brouillon**. Prix de vente non fixé, produit à garder en DRAFT.
${p.blocking.length ? '>\n> **Bloquant :** ' + p.blocking.join(' · ') + '\n' : ''}
## Nom Estrora

${p.name}

## Accroche

${p.shortDesc}

## Bénéfices

${bullet(p.bullets)}

## Description longue

${p.descriptionLines.join('\n\n')}

## Caractéristiques techniques

| Caractéristique | Valeur relevée sur la fiche fournisseur |
|---|---|
${p.specs.map(([k, v]) => `| ${k} | ${v} |`).join('\n')}

## Variantes

${variants}

## Contenu du colis

${p.carton.map(([k, v]) => `- ${k} : ${v}`).join('\n')}

${p.bulbLine}

## Installation et entretien

${p.installSteps.map((s, i) => `${i + 1}. ${s}`).join('\n')}

${p.installNote}

## FAQ

${p.faqs.map(([q, a]) => `### ${q}\n\n${a}`).join('\n\n')}

## Textes alternatifs des images

${p.views.map(([file, , alt]) => `- \`${file}\` : ${alt}`).join('\n')}

## Prix

**PRIX À FIXER.** Aucun prix de vente, aucun prix barré, aucune remise ne figure sur la fiche tant que le prix TTC n’est pas arrêté.

## Informations encore inconnues

${bullet(p.unknowns)}

${p.blocking.length ? `## Points bloquants avant publication\n\n${bullet(p.blocking)}\n` : '## Points bloquants avant publication\n\nAucun point bloquant identifié à ce stade, hors prix de vente et délai client.\n'}`;
}

for (const p of PRODUCTS) {
  const dir = path.join(here, p.dir);
  const sources = p.dir.startsWith('ae-') ? aliexpressSources(p) : temuSources(p);
  sources.verified_specs = Object.fromEntries(p.specs);
  sources.variants = {
    [p.colorLabel]: Object.values(p.colors).map(c => c.label),
    [p.sizeLabel]: p.sizes.map(s => s.label)
  };
  sources.unknowns = p.unknowns;
  sources.blocking = p.blocking;
  fs.writeFileSync(path.join(dir, 'sources.json'), JSON.stringify(sources, null, 2) + '\n');
  fs.writeFileSync(path.join(dir, 'fiche.md'), ficheMd(p));
}
console.log(`Documents écrits : ${PRODUCTS.length * 2}`);
