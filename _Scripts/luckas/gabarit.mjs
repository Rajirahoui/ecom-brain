// Remplit « {cle} » dans une réponse. « {Cle} » met la première lettre en majuscule (début de phrase).
// Devant une valeur qui commence par « le » ou « les », « de » et « à » se contractent :
// « le prix de {designation} » donne « le prix du lampadaire », jamais « de le lampadaire ».
const CONTRACTIONS = { 'de le': 'du', 'de les': 'des', 'à le': 'au', 'à les': 'aux' };

export function remplir(modele, valeurs) {
  return modele.replace(/((?<!\p{L})(?:de|à) )?\{(\w+)\}/gu, (_, prep, cle) => {
    const bas = cle[0].toLowerCase() + cle.slice(1);
    const v = valeurs[cle] ?? valeurs[bas];
    if (v == null) throw new Error(`Valeur manquante : ${bas}`);
    let s = String(v);
    if (cle[0] !== bas[0]) s = s[0].toUpperCase() + s.slice(1);
    if (!prep) return s;
    const m = s.match(/^(les|le) /);
    const fusion = m && CONTRACTIONS[`${prep.trim()} ${m[1]}`];
    return fusion ? `${fusion} ${s.slice(m[0].length)}` : prep + s;
  });
}
