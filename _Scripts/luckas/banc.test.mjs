import test from 'node:test';
import assert from 'node:assert/strict';
import { lireBanc, evaluer } from './banc.mjs';

test('lireBanc : tours, attendu, produit et page', () => {
  assert.deepEqual(lireBanc('# titre\n- elle fait combien ? => produit-dimensions #atelier-27 @atelier-27\n- quelle taille || l’atelier => produit-dimensions\n- des voitures ? => repli'), [
    { tours: ['elle fait combien ?'], attendu: 'produit-dimensions', produit: 'atelier-27', page: 'atelier-27' },
    { tours: ['quelle taille', 'l’atelier'], attendu: 'produit-dimensions', produit: null, page: null },
    { tours: ['des voitures ?'], attendu: 'repli', produit: null, page: null }
  ]);
});

test('evaluer compte les bons et liste les échecs', () => {
  const base = {
    mail: 'm@x.fr', seuils: { reponse: 0.45, ecart: 0.1, precision: 0.25 }, familles: [],
    textes: { repli: ['Écrivez à m@x.fr.'], precision: ['{sujetA} ou {sujetB} ?'], modele: ['Quel modèle ?'], produitSeul: ['{designation} ?'], bonjour: ['Bonjour !'], accueil: ['Bonjour.'] },
    intentions: [{ id: 'retour', type: 'general', sujet: null, champ: null, formulations: ['délai de retour', 'retourner', 'renvoyer un article'], reponses: ['14 jours.'], sinon: [] }],
    produits: []
  };
  const r = evaluer(base, lireBanc('- délai de retour ? => retour\n- vous vendez des pizzas => repli\n- délai de retour => repli'));
  assert.equal(r.total, 3);
  assert.equal(r.bons, 2);
  assert.equal(r.echecs.length, 1);
  assert.equal(r.echecs[0].obtenu, 'retour');
});
