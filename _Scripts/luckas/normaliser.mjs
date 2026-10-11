// Normalisation d'une phrase française en jetons comparables.
// Le moteur de Luckas ne compare jamais deux phrases brutes : il compare leurs jetons.

const SMS = {
  koi: 'quoi', kwa: 'quoi', pk: 'pourquoi', pq: 'pourquoi', pourkoi: 'pourquoi',
  cb: 'combien', cmb: 'combien', combi1: 'combien', qd: 'quand', kan: 'quand', kand: 'quand',
  tt: 'tout', tte: 'toute', ts: 'tous', bcp: 'beaucoup', mm: 'meme', ds: 'dans', pr: 'pour',
  vs: 'vous', ac: 'avec', avc: 'avec', tjs: 'toujours', dsl: 'desole',
  slt: 'salut', wsh: 'salut', bjr: 'bonjour', bsr: 'bonsoir', cc: 'coucou',
  mrc: 'merci', mci: 'merci', thx: 'merci', stp: 'svp',
  cmd: 'commande', cde: 'commande', ya: 'y a', jsp: 'je sais pas', cest: 'c est', ces: 'c est', jsuis: 'je suis',
  chui: 'je suis', chuis: 'je suis', jai: 'j ai', jveux: 'je veux', jvoudrais: 'je voudrais',
  pb: 'probleme', pbm: 'probleme', prob: 'probleme', qqch: 'quelque chose', qqn: 'quelqu un',
  oki: 'ok', okay: 'ok', dac: 'ok', daccord: 'ok', rep: 'reponse', dispo: 'disponible',
  info: 'information', infos: 'information', tel: 'telephone', num: 'numero', adr: 'adresse',
  email: 'mail', emails: 'mail', courriel: 'mail', mails: 'mail'
};

export const VIDES = new Set((
  'a ai aie aient ais ait as au aux avais avait avec avez avoir avons ' +
  'c ca ce ceci cela celle celles celui ces cet cette ceux d de des du ' +
  'elle elles en es est et etais etait etes etre eu eux il ils j je l la le les leur leurs lui ' +
  'm ma me mes moi mon n ne nos notre nous on ont qu que quel quelle quelles quels quoi ' +
  's sa se ses si son sont suis t ta te tes toi ton tu un une vos votre vous y ' +
  'pour par sur dans chez vers svp please alors donc bah euh ben genre puis ' +
  'voudrais voudrait voulais veux veut souhaite souhaiterais aimerais savoir dire pourriez pouvez peux ' +
  // Mots de liaison, auxiliaires et tournures orales : ils ne portent pas le sujet de la question,
  // et un mot inconnu fait baisser la couverture (voir index.mjs).
  'aurai aura aurais aurait aurez auront serai sera serais serait serez seront etre ete fut ' +
  'faudra faudrait faut fasse fassent dois doit devez devrais ' +
  'hier demain aujourd hui soir matin lendemain maintenant train beaucoup infiniment quelque chose ' +
  'propose proposes proposee proposees proposez fais fait faire faites font plus aller ' +
  'peut puis pourrai pourrais pourra possible bout aussi encore deja tres trop juste vraiment exactement ' +
  'moi meme toi lui eux leur ceux ici mais car ni or comme cela ceci voila ' +
  'estce ah oh bon ben hein til tils ti'
).split(' '));

const SUFFIXES = [
  'issements', 'issement', 'ements', 'ement', 'ations', 'ation', 'atrices', 'atrice',
  'ateurs', 'ateur', 'euses', 'euse', 'eurs', 'eur', 'ables', 'able', 'ibles', 'ible',
  'ances', 'ance', 'ences', 'ence', 'ites', 'ite', 'iques', 'ique',
  'ees', 'ee', 'es', 'er', 'ez', 'e', 's', 'x'
];

export const sansAccents = s => s.normalize('NFD').replace(/[̀-ͯ]/g, '');

export function jetons(texte) {
  const brut = sansAccents(String(texte).toLowerCase().replace(/œ/g, 'oe').replace(/æ/g, 'ae'))
    .replace(/[’'`]/g, ' ')
    .replace(/[^a-z0-9]+/g, ' ')
    .trim();
  if (!brut) return [];
  const mots = [];
  for (const m of brut.split(/\s+/)) {
    const deplie = SMS[m];
    if (deplie) mots.push(...deplie.split(' '));
    else mots.push(m);
  }
  return mots.filter(m => !VIDES.has(m) && (m.length > 1 || /\d/.test(m)));
}

// Racine légère : retire un suffixe à la fois jusqu'à stabilité, sans descendre sous 4 lettres.
export function racine(mot) {
  let m = mot;
  for (;;) {
    if (m.length <= 4 || /\d/.test(m)) return m;
    const s = SUFFIXES.find(x => m.endsWith(x) && m.length - x.length >= 4);
    if (!s) return m;
    m = m.slice(0, -s.length);
  }
}
