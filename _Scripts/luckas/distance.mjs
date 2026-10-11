// Distance de Damerau-Levenshtein complète : insertion, suppression, substitution, inversion de deux lettres,
// y compris quand une inversion et une autre faute se touchent (« prouydit » → « produit » = 2).
// Renvoie max + 1 dès que la distance dépasse `max` : la correction des fautes reste rapide.

export const tolerance = n => (n >= 9 ? 2 : n >= 6 ? 1 : 0);

export function distance(a, b, max = Infinity) {
  if (a === b) return 0;
  if (Math.abs(a.length - b.length) > max) return max + 1;
  const n = a.length;
  const m = b.length;
  const infini = n + m;
  const derniere = new Map(); // dernière ligne où chaque lettre de a a été vue
  // d[i + 1][j + 1] = distance entre les i premières lettres de a et les j premières de b
  const d = Array.from({ length: n + 2 }, () => new Array(m + 2).fill(0));
  d[0][0] = infini;
  for (let i = 0; i <= n; i++) { d[i + 1][0] = infini; d[i + 1][1] = i; }
  for (let j = 0; j <= m; j++) { d[0][j + 1] = infini; d[1][j + 1] = j; }
  for (let i = 1; i <= n; i++) {
    let db = 0;
    for (let j = 1; j <= m; j++) {
      const i1 = derniere.get(b[j - 1]) ?? 0;
      const j1 = db;
      const cout = a[i - 1] === b[j - 1] ? 0 : 1;
      if (cout === 0) db = j;
      d[i + 1][j + 1] = Math.min(
        d[i][j] + cout,
        d[i + 1][j] + 1,
        d[i][j + 1] + 1,
        d[i1][j1] + (i - i1 - 1) + 1 + (j - j1 - 1)
      );
    }
    derniere.set(a[i - 1], i);
  }
  const r = d[n + 1][m + 1];
  return r > max ? max + 1 : r;
}
