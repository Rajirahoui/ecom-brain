import test from 'node:test';
import assert from 'node:assert/strict';
import { creerLuckas } from './moteur.mjs';

const intention = (id, type, sujet, champ, formulations, reponses, sinon = []) =>
  ({ id, type, sujet, champ, formulations, reponses, sinon });

const BASE = {
  mail: 'contact@estrora.com',
  seuils: { reponse: 0.45, ecart: 0.1, precision: 0.25 },
  familles: [{ canon: 'livraison', motifs: ['livr*', 'expedi*'] }, { canon: 'retour', motifs: ['retour*', 'renvo*'] }],
  textes: {
    repli: ['Je n’ai pas la réponse. Écrivez-nous à contact@estrora.com.'],
    precision: ['Vous parlez {sujetA} ou {sujetB} ?'],
    modele: ['Vous parlez de quel modèle ?'],
    produitSeul: ['Que voulez-vous savoir sur {designation} ?'],
    bonjour: ['Bonjour !'],
    accueil: ['Bonjour, je suis Luckas.', 'Bonjour, une question sur {designation} ?']
  },
  intentions: [
    intention('salut', 'conversation', null, null, ['bonjour', 'salut', 'bonsoir'], ['Bonjour, que puis-je pour vous ?']),
    intention('livraison-delai', 'general', 'du délai de livraison', null,
      ['quel est le délai de livraison', 'combien de temps pour la livraison', 'je serai livré quand', 'livraison'],
      ['Comptez 2 à 9 jours ouvrés.']),
    intention('livraison-frais', 'general', 'des frais de livraison', null,
      ['combien coûte la livraison', 'frais de livraison', 'la livraison est payante', 'livraison'],
      ['La livraison est offerte.']),
    intention('retour-delai', 'general', 'du délai de retour', null,
      ['combien de temps pour retourner', 'délai de retour', 'je peux renvoyer'], ['Vous avez 14 jours.']),
    intention('produit-dimensions', 'produit', 'des dimensions', 'dimensions',
      ['quelles sont les dimensions', 'elle fait quelle taille', 'combien de haut'],
      ['{Designation} mesure {dimensions}.'], ['Je n’ai pas les mesures de {designation}.']),
    intention('produit-ampoule', 'produit', 'de l’ampoule', 'ampoule',
      ['l’ampoule est fournie', 'ampoule incluse', 'quelle ampoule'], ['{ampoule}'], ['Je ne sais pas pour {designation}.']),
    intention('produit-prix', 'produit', 'du prix', 'prix',
      ['quel est le prix', 'ça coûte combien', 'combien elle coûte'],
      ['{Designation} est à {prix}.'], ['Le prix de {designation} est sur sa fiche.']),
    intention('casse', 'general', null, null, ['test gabarit cassé'], ['{inconnu}'])
  ],
  produits: [
    { handle: 'atelier-27', nom: 'Atelier 27', designation: 'l’abat-jour Atelier 27', surnoms: ['atelier'],
      champs: { dimensions: '27 cm de diamètre', ampoule: null } },
    { handle: 'colonne-183', nom: 'Colonne 183', designation: 'la lampe Colonne 183', surnoms: ['colonne'],
      champs: { ampoule: ['La lampe Colonne 183 fonctionne avec une ampoule E27, non fournie.'] } }
  ]
};

test('question directe', () => {
  const r = creerLuckas(BASE).repondre('Quel est le délai de livraison ?');
  assert.deepEqual(r, { type: 'reponse', texte: 'Comptez 2 à 9 jours ouvrés.', intention: 'livraison-delai', produit: null });
});

test('fautes et langage SMS', () => {
  assert.equal(creerLuckas(BASE).repondre('c koi le delai de livrézon').intention, 'livraison-delai');
});

test('politesse puis question : « Bonjour ! » devant la réponse', () => {
  assert.equal(creerLuckas(BASE).repondre('Bonjour, quel est le délai de livraison ?').texte, 'Bonjour ! Comptez 2 à 9 jours ouvrés.');
});

test('salutation seule : réponse de conversation, sans préfixe', () => {
  const r = creerLuckas(BASE).repondre('bonjour');
  assert.equal(r.intention, 'salut');
  assert.equal(r.texte, 'Bonjour, que puis-je pour vous ?');
});

test('produit de la page', () => {
  const r = creerLuckas(BASE, { produitPage: { handle: 'atelier-27' } }).repondre('elle fait quelle taille ?');
  assert.equal(r.texte, 'L’abat-jour Atelier 27 mesure 27 cm de diamètre.');
  assert.equal(r.produit, 'atelier-27');
});

test('le produit cité l’emporte sur la page, donnée absente : réponse sinon', () => {
  const r = creerLuckas(BASE, { produitPage: { handle: 'atelier-27' } }).repondre('la colonne fait quelle taille');
  assert.equal(r.texte, 'Je n’ai pas les mesures de la lampe Colonne 183.');
  assert.equal(r.produit, 'colonne-183');
});

test('champ en liste de variantes', () => {
  const r = creerLuckas(BASE).repondre('l’ampoule est fournie avec la colonne ?');
  assert.equal(r.texte, 'La lampe Colonne 183 fonctionne avec une ampoule E27, non fournie.');
});

test('phrase longue : politesse + produit + question', () => {
  const r = creerLuckas(BASE).repondre('Bonjour, je voudrais savoir si l’ampoule est fournie avec la Colonne svp');
  assert.equal(r.texte, 'Bonjour ! La lampe Colonne 183 fonctionne avec une ampoule E27, non fournie.');
});

test('sans produit connu : demande le modèle, puis répond', () => {
  const l = creerLuckas(BASE);
  const r1 = l.repondre('quelles sont les dimensions ?');
  assert.equal(r1.type, 'modele');
  assert.equal(r1.texte, 'Vous parlez de quel modèle ?');
  const r2 = l.repondre('l’atelier');
  assert.equal(r2.intention, 'produit-dimensions');
  assert.equal(r2.texte, 'L’abat-jour Atelier 27 mesure 27 cm de diamètre.');
});

test('se souvient du dernier produit', () => {
  const l = creerLuckas(BASE);
  l.repondre('quelle taille fait l’atelier ?');
  assert.equal(l.repondre('et le prix ?').texte, 'Le prix de l’abat-jour Atelier 27 est sur sa fiche.');
});

test('prix fourni par la page', () => {
  const l = creerLuckas(BASE, { produitPage: { handle: 'atelier-27', prix: '39,00 €' } });
  assert.equal(l.repondre('ça coûte combien ?').texte, 'L’abat-jour Atelier 27 est à 39,00 €.');
});

test('deux intentions à égalité : les deux réponses, sans redemander, puis la précision reste possible', () => {
  const l = creerLuckas(BASE);
  const r1 = l.repondre('livraison ?');
  assert.equal(r1.type, 'double');
  assert.match(r1.texte, /Comptez 2 à 9 jours ouvrés\./);
  assert.match(r1.texte, /La livraison est offerte\./);
  assert.doesNotMatch(r1.texte, /Vous parlez/);
  assert.equal(l.repondre('les frais').texte, 'La livraison est offerte.');
});

test('hors sujet : repli', () => {
  const r = creerLuckas(BASE).repondre('Vous vendez des voitures ?');
  assert.equal(r.type, 'repli');
  assert.match(r.texte, /contact@estrora\.com/);
});

test('nom de produit seul', () => {
  assert.equal(creerLuckas(BASE).repondre('atelier').texte, 'Que voulez-vous savoir sur l’abat-jour Atelier 27 ?');
});

test('ne répète pas deux fois de suite la même variante', () => {
  const base = structuredClone(BASE);
  base.intentions[1].reponses = ['Réponse A.', 'Réponse B.'];
  const l = creerLuckas(base, { alea: () => 0 });
  const a = l.repondre('quel est le délai de livraison').texte;
  const b = l.repondre('quel est le délai de livraison').texte;
  assert.notEqual(a, b);
});

test('un gabarit cassé ne fait jamais planter : repli', () => {
  assert.equal(creerLuckas(BASE).repondre('test gabarit cassé').type, 'repli');
});

test('accueil : nomme le produit de la page', () => {
  assert.equal(creerLuckas(BASE, { produitPage: { handle: 'atelier-27' } }).accueil(), 'Bonjour, une question sur l’abat-jour Atelier 27 ?');
});

test('accueil sans produit de page : texte sans gabarit', () => assert.equal(creerLuckas(BASE).accueil(), 'Bonjour, je suis Luckas.'));

test('un seul mot connu au milieu de mots inconnus : repli', () => {
  const base = structuredClone(BASE);
  base.seuils.couverture = 0.55;
  assert.equal(creerLuckas(base).repondre('payante instagram').type, 'repli');
});

test('réponse nette : pas de question de précision au-dessus du seuil de certitude', () => {
  const base = structuredClone(BASE);
  base.seuils.certitude = 0.75;
  assert.equal(creerLuckas(base).repondre('livraison').type, 'reponse');
});

test('score fort : la couverture ne bloque pas la réponse', () => {
  const base = structuredClone(BASE);
  base.seuils.couverture = 0.9;
  base.seuils.fort = 0.75;
  const r = creerLuckas(base).repondre('quel est le délai de livraison ampoule');
  assert.equal(r.intention, 'livraison-delai');
});

test('les répliques de conversation demandent un score plus élevé', () => {
  const base = structuredClone(BASE);
  base.intentions.push(intention('merci', 'conversation', null, null, ['merci', 'merci beaucoup', 'merci bien'], ['Avec plaisir.']));
  assert.equal(creerLuckas(base).repondre('merci pour la lampe').intention, 'merci');
  base.seuils.conversation = 0.9;
  assert.notEqual(creerLuckas(base).repondre('merci pour la lampe').intention, 'merci');
});

test('un mot seul sans formulation proche ne suffit pas : repli', () => {
  const base = structuredClone(BASE);
  const page = { produitPage: { handle: 'atelier-27' } };
  assert.equal(creerLuckas(base, page).repondre('haut').type, 'reponse');
  base.seuils.motSeul = 0.9;
  assert.equal(creerLuckas(base, page).repondre('haut').type, 'repli');
  assert.equal(creerLuckas(base, page).repondre('prix').type, 'reponse');
  assert.equal(creerLuckas(base, page).repondre('livraison').type, 'double');
});

test('fiche d’un produit absent de la base : question produit → repli, jamais « quel modèle ? »', () => {
  const r = creerLuckas(BASE, { produitPage: { handle: 'produit-ajoute-apres-compilation' } }).repondre('quelles sont les dimensions ?');
  assert.equal(r.type, 'repli');
});

test('salutation mal orthographiée suivie d’une question : la question est traitée', () => {
  assert.equal(creerLuckas(BASE).repondre('Bonjours, quel est le délai de livraison ?').texte, 'Bonjour ! Comptez 2 à 9 jours ouvrés.');
});

test('salutation avec une faute (« Bonjourrs ») : reconnue comme salutation', () => {
  assert.equal(creerLuckas(BASE).repondre('Bonjourrs, quel est le délai de livraison ?').texte, 'Bonjour ! Comptez 2 à 9 jours ouvrés.');
});

test('estPreambule : une salutation ou « j’ai une question » seuls sont des préambules, pas une vraie question', () => {
  const base = structuredClone(BASE);
  base.preambules = ['salut'];
  const l = creerLuckas(base);
  assert.equal(l.estPreambule('bonjour'), true);
  assert.equal(l.estPreambule('Bonjours'), true);
  assert.equal(l.estPreambule('salut'), true);
  assert.equal(l.estPreambule('bonjour, quel est le délai de livraison ?'), false);
  assert.equal(l.estPreambule('quel est le délai de livraison ?'), false);
});

test('filet de sécurité : un sujet connu dans une question mal comprise donne la réponse de ce sujet', () => {
  const base = structuredClone(BASE);
  base.seuils.couverture = 0.95;
  const question = 'et le retour il est faisable chez vous trucmuche';
  assert.equal(creerLuckas(base).repondre(question).type, 'repli');
  base.sujetsParDefaut = { retour: 'retour-delai' };
  const r = creerLuckas(base).repondre(question);
  assert.equal(r.intention, 'retour-delai');
  assert.equal(r.texte, 'Vous avez 14 jours.');
});

test('filet de sécurité : seulement si presque tous les mots sont compris (seuil secours)', () => {
  const base = structuredClone(BASE);
  base.seuils.couverture = 0.95;
  base.seuils.secours = 0.8;
  base.sujetsParDefaut = { retour: 'retour-delai' };
  assert.equal(creerLuckas(base).repondre('retour trucmuche machinchose').type, 'repli');
});

test('la pièce citée par le client remplit {pieceClient} ; sans pièce citée : « pièce »', () => {
  const base = structuredClone(BASE);
  base.pieces = { manger: 'salle à manger', salon: 'salon', chambre: 'chambre', cuisine: 'cuisine' };
  base.familles.push({ canon: 'piece', motifs: ['salon', 'chambre*', 'cuisine*', 'manger'] });
  base.intentions.push(intention('produit-piece', 'produit', 'de la pièce', null,
    ['elle irait dans mon salon', 'ça irait dans ma chambre', 'elle conviendrait chez moi'], ['Oui, {designation} ira très bien dans votre {pieceClient}.']));
  const l = () => creerLuckas(base, { produitPage: { handle: 'atelier-27' }, alea: () => 0 });
  assert.equal(l().repondre('ça irait dans mon salon ?').texte, 'Oui, l’abat-jour Atelier 27 ira très bien dans votre salon.');
  assert.equal(l().repondre('elle irait dans ma salle à manger ?').texte, 'Oui, l’abat-jour Atelier 27 ira très bien dans votre salle à manger.');
  assert.equal(l().repondre('elle conviendrait chez moi ?').texte, 'Oui, l’abat-jour Atelier 27 ira très bien dans votre pièce.');
});

test('« salon » n’est pas une salutation mal écrite', () => {
  const l = creerLuckas(BASE);
  assert.doesNotMatch(l.repondre('le délai de livraison pour mon salon').texte, /^Bonjour/);
  assert.equal(creerLuckas(BASE).estPreambule('salon'), false);
});

test('après une réponse double, une vraie nouvelle question est traitée pour elle-même', () => {
  const l = creerLuckas(BASE);
  assert.equal(l.repondre('livraison ?').type, 'double');
  assert.equal(l.repondre('délai de retour').intention, 'retour-delai');
});

test('après une réponse double, une relance courte choisit encore parmi les deux sujets', () => {
  const l = creerLuckas(BASE);
  l.repondre('livraison ?');
  assert.equal(l.repondre('les frais').intention, 'livraison-frais');
});
