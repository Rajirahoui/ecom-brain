// Lit un fichier Markdown de la base de Luckas (format décrit dans Niches/luminaires/luckas/README.md).
const SPECIAUX = { repli: 'repli', precision: 'precision', modele: 'modele', 'produit-seul': 'produitSeul', bonjour: 'bonjour', accueil: 'accueil' };

export function lireBase(texte, fichier = '') {
  const res = { intentions: [], textes: {}, familles: [] };
  const lignes = texte.split(/\r?\n/);
  let typeDefaut = 'general';
  let cur = null;          // intention en cours
  let special = null;      // clé de texte spécial en cours
  let dansFamilles = false;
  let i = 0;
  if (lignes[0]?.trim() === '---') {
    i = 1;
    while (i < lignes.length && lignes[i].trim() !== '---') i++;
    i++;
  }
  for (; i < lignes.length; i++) {
    const l = lignes[i].trim();
    const ou = `${fichier}:${i + 1}`;
    if (!l || /^%%.*%%$/.test(l) || (/^#(?!#)/.test(l))) continue;
    let m;
    if ((m = l.match(/^##\s+(.+)$/))) {
      const titre = m[1].trim();
      cur = null; special = null; dansFamilles = false;
      if (titre === '@familles') dansFamilles = true;
      else if (titre.startsWith('_')) {
        special = SPECIAUX[titre.slice(1)];
        if (!special) throw new Error(`${ou} : texte spécial inconnu « ${titre} »`);
        res.textes[special] ??= [];
      } else {
        cur = { id: titre, type: typeDefaut, sujet: null, champ: null, formulations: [], reponses: [], sinon: [], source: ou };
        res.intentions.push(cur);
      }
    } else if ((m = l.match(/^@type\s+(general|produit|conversation)$/))) {
      if (cur) cur.type = m[1]; else typeDefaut = m[1];
    } else if ((m = l.match(/^@sujet\s+(.+)$/)) && cur) {
      cur.sujet = m[1].trim();
    } else if ((m = l.match(/^@champ\s+(\w+)$/)) && cur) {
      cur.champ = m[1];
    } else if ((m = l.match(/^-\s+(.+)$/)) && dansFamilles) {
      const [canon, motifs] = m[1].split(':');
      if (!motifs) throw new Error(`${ou} : famille sans « : »`);
      res.familles.push({ canon: canon.trim(), motifs: motifs.split(',').map(s => s.trim()).filter(Boolean) });
    } else if ((m = l.match(/^-\s+(.+)$/)) && cur) {
      cur.formulations.push(m[1].trim());
    } else if ((m = l.match(/^>\?\s*(.+)$/)) && cur) {
      cur.sinon.push(m[1].trim());
    } else if ((m = l.match(/^>\s*(.+)$/)) && (cur || special)) {
      if (cur) cur.reponses.push(m[1].trim()); else res.textes[special].push(m[1].trim());
    } else {
      throw new Error(`${ou} : ligne non reconnue « ${l} »`);
    }
  }
  return res;
}
