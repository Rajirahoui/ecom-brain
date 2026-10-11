// Motifs interdits dans tout texte que lit un client d'Estrora.
const REGLES = [
  ['tiret long', /[—–]/],
  ['revente', /fournisseur|aliexpress|temu|dropshipping|grossiste/i],
  ['formule de centre d’appel', /n[’']h[ée]sitez pas|(je reste|nous restons) à votre disposition/i],
  ['exclamations en série', /!\s*!/],
  ['émoji', /\p{Extended_Pictographic}/u],
  ['antithèse', /\bpas\b[^.?!]{0,60},\s*c[’']est\b/i],
  ['se dit humain', /je suis (un |une )?(humain|humaine|vraie personne|personne réelle)/i],
  ['vie inventée', /je suis au bureau|je reviens de (ma )?pause|je d[ée]jeune/i]
];

export function motifsInterdits(texte) {
  return REGLES.filter(([, r]) => r.test(texte)).map(([nom]) => nom);
}
