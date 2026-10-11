// Remplit « {cle} » dans une réponse. « {Cle} » met la première lettre en majuscule (début de phrase).
export function remplir(modele, valeurs) {
  return modele.replace(/\{(\w+)\}/g, (_, cle) => {
    const bas = cle[0].toLowerCase() + cle.slice(1);
    const v = valeurs[cle] ?? valeurs[bas];
    if (v == null) throw new Error(`Valeur manquante : ${bas}`);
    const s = String(v);
    const majuscule = cle[0] !== bas[0];
    return majuscule ? s[0].toUpperCase() + s.slice(1) : s;
  });
}
