import test from 'node:test';
import assert from 'node:assert/strict';
import { assembler, textesAVerifier } from './assembler.mjs';

const CONFIG = { mail: 'contact@estrora.com', seuils: { reponse: 0.45, ecart: 0.1, precision: 0.25 } };
const SPECIAUX = `## _repli
> Je n'ai pas la réponse. Écrivez-nous à contact@estrora.com, nous vous répondons sous 24 h ouvrées.
## _precision
> Vous parlez {sujetA} ou {sujetB} ?
## _modele
> Vous parlez de quel modèle ?
## _produit-seul
> Que voulez-vous savoir sur {designation} ?
## _bonjour
> Bonjour !
## _accueil
> Bonjour, je suis Luckas.
`;
const PRODUIT = `@type produit
## produit-dimensions
@sujet des dimensions
@champ dimensions
- quelles dimensions
- quelle taille
- combien de haut
> {Designation} mesure {dimensions}.
>? Je n'ai pas les mesures de {designation}.
`;
const PRODUITS = [
  { handle: 'a', nom: 'Atelier 27', designation: 'l’abat-jour Atelier 27', surnoms: ['atelier'], champs: { dimensions: '27 cm de diamètre' } },
  { handle: 'b', nom: 'Colonne 183', designation: 'la lampe Colonne 183', surnoms: ['colonne'], champs: {} }
];
const ok = (extra = '') => [{ nom: 'speciaux.md', texte: SPECIAUX }, { nom: 'produit.md', texte: PRODUIT + extra }];

test('base valide : aucune erreur, typographie appliquée', () => {
  const { base, erreurs, stats } = assembler({ fichiers: ok(), produits: PRODUITS, config: CONFIG });
  assert.deepEqual(erreurs, []);
  assert.equal(stats.intentions, 1);
  assert.equal(base.mail, 'contact@estrora.com');
  assert.ok(base.textes.repli[0].includes('n’ai'));
  assert.ok(base.textes.precision[0].endsWith(' ?'));
});

test('identifiant en double', () => {
  const { erreurs } = assembler({ fichiers: [...ok(), { nom: 'x.md', texte: PRODUIT }], produits: PRODUITS, config: CONFIG });
  assert.ok(erreurs.some(e => /produit-dimensions/.test(e) && /double/.test(e)));
});

test('texte spécial manquant', () => {
  const { erreurs } = assembler({ fichiers: [{ nom: 'produit.md', texte: PRODUIT }], produits: PRODUITS, config: CONFIG });
  assert.ok(erreurs.some(e => /_repli/.test(e)));
});

test('repli sans le mail', () => {
  const sansMail = SPECIAUX.replace('contact@estrora.com', 'nous');
  const { erreurs } = assembler({ fichiers: [{ nom: 's.md', texte: sansMail }, { nom: 'p.md', texte: PRODUIT }], produits: PRODUITS, config: CONFIG });
  assert.ok(erreurs.some(e => /mail/.test(e)));
});

test('motif interdit avec son emplacement', () => {
  const { erreurs } = assembler({ fichiers: ok('\n## produit-x\n@champ dimensions\n- a\n- b\n- c\n> Notre fournisseur dit {dimensions}.\n>? Non.'), produits: PRODUITS, config: CONFIG });
  assert.ok(erreurs.some(e => /produit\.md:\d+/.test(e) && /revente/.test(e)));
});

test('gabarit qui ne se remplit pas pour un produit', () => {
  const { erreurs } = assembler({ fichiers: ok('\n## produit-y\n@champ dimensions\n- a\n- b\n- c\n> {poids}\n>? Non.'), produits: PRODUITS, config: CONFIG });
  assert.ok(erreurs.some(e => /poids/.test(e) && /Atelier 27/.test(e)));
});

test('intention produit avec champ mais sans réponse sinon', () => {
  const { erreurs } = assembler({ fichiers: ok('\n## produit-z\n@champ dimensions\n- a\n- b\n- c\n> {dimensions}'), produits: PRODUITS, config: CONFIG });
  assert.ok(erreurs.some(e => /produit-z/.test(e) && />\?/.test(e)));
});

test('moins de 3 formulations', () => {
  const { erreurs } = assembler({ fichiers: ok('\n## general-w\n@type general\n- a\n> Oui.'), produits: PRODUITS, config: CONFIG });
  assert.ok(erreurs.some(e => /general-w/.test(e) && /formulations/.test(e)));
});

test('textesAVerifier remplit les réponses produit pour chaque produit', () => {
  const { base } = assembler({ fichiers: ok(), produits: PRODUITS, config: CONFIG });
  const t = textesAVerifier(base);
  assert.ok(t.includes('L’abat-jour Atelier 27 mesure 27 cm de diamètre.'));
  assert.ok(t.includes('Je n’ai pas les mesures de la lampe Colonne 183.'));
  assert.ok(t.every(x => !x.includes('{')));
});

test('un produit en ligne absent de produits.json bloque la compilation', () => {
  const { erreurs } = assembler({ fichiers: ok(), produits: PRODUITS, config: CONFIG, handlesEnLigne: ['a', 'b', 'nouveau-produit'] });
  assert.ok(erreurs.some(e => /nouveau-produit/.test(e)), erreurs.join('\n'));
});

test('repli : le lien vers la page contact suffit (sans le mail)', () => {
  const avecLien = SPECIAUX.replace("Écrivez-nous à contact@estrora.com", "Écrivez-nous via notre [page contact](/pages/contact)");
  const { erreurs } = assembler({ fichiers: [{ nom: 's.md', texte: avecLien }, { nom: 'p.md', texte: PRODUIT }], produits: PRODUITS, config: { ...CONFIG, contact: '/pages/contact' } });
  assert.deepEqual(erreurs.filter(e => /_repli/.test(e)), []);
});

test('lien vers une adresse extérieure : refusé', () => {
  const lienExterieur = SPECIAUX.replace("Écrivez-nous à contact@estrora.com", "Écrivez-nous à contact@estrora.com ou [ici](https://exemple.com)");
  const { erreurs } = assembler({ fichiers: [{ nom: 's.md', texte: lienExterieur }, { nom: 'p.md', texte: PRODUIT }], produits: PRODUITS, config: CONFIG });
  assert.ok(erreurs.some(e => /lien/.test(e)), erreurs.join('\n'));
});

test('textesAVerifier : un lien est vérifié comme son seul texte', () => {
  const avecLien = SPECIAUX.replace("Écrivez-nous à contact@estrora.com", "Écrivez-nous via notre [page contact](/pages/contact)");
  const { base } = assembler({ fichiers: [{ nom: 's.md', texte: avecLien }, { nom: 'p.md', texte: PRODUIT }], produits: PRODUITS, config: { ...CONFIG, contact: '/pages/contact' } });
  const t = textesAVerifier(base);
  assert.ok(t.some(x => x.includes('notre page contact')));
  assert.ok(t.every(x => !x.includes('](')));
});
