// Distance d'édition (insertion, suppression, substitution, transposition de deux lettres voisines).
// S'arrête dès que la meilleure ligne dépasse `max` : la correction des fautes reste rapide.

// Pas de correction sous 6 lettres : « liege » devenait « siege », « venir » devenait « tenir ».
export const tolerance = n => (n >= 9 ? 2 : n >= 6 ? 1 : 0);

export function distance(a, b, max = Infinity) {
  if (a === b) return 0;
  if (Math.abs(a.length - b.length) > max) return max + 1;
  let avant = null;
  let prec = Array.from({ length: b.length + 1 }, (_, j) => j);
  for (let i = 1; i <= a.length; i++) {
    const ligne = [i];
    let mini = i;
    for (let j = 1; j <= b.length; j++) {
      const cout = a[i - 1] === b[j - 1] ? 0 : 1;
      let v = Math.min(prec[j] + 1, ligne[j - 1] + 1, prec[j - 1] + cout);
      if (avant && i > 1 && j > 1 && a[i - 1] === b[j - 2] && a[i - 2] === b[j - 1]) v = Math.min(v, avant[j - 2] + 1);
      ligne[j] = v;
      if (v < mini) mini = v;
    }
    if (mini > max) return max + 1;
    avant = prec;
    prec = ligne;
  }
  return prec[b.length] > max ? max + 1 : prec[b.length];
}
