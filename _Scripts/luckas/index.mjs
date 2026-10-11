// Similarité TF-IDF cosinus entre la question et chaque formulation connue.
// Un mot absent de la base pèse lourd et fait baisser le score : Luckas préfère le repli au contresens.

export function creerIndex(docs) {
  const df = new Map();
  for (const d of docs) for (const t of new Set(d.termes)) df.set(t, (df.get(t) ?? 0) + 1);
  const n = docs.length;
  const idf = t => Math.log(1 + n / (df.get(t) ?? 0.5));

  function vecteur(termes) {
    const tf = new Map();
    for (const t of termes) tf.set(t, (tf.get(t) ?? 0) + 1);
    const v = new Map();
    let norme = 0;
    for (const [t, f] of tf) {
      const w = f * idf(t);
      v.set(t, w);
      norme += w * w;
    }
    norme = Math.sqrt(norme) || 1;
    for (const [t, w] of v) v.set(t, w / norme);
    return v;
  }

  const vecteurs = docs.map(d => ({ id: d.id, v: vecteur(d.termes) }));

  function couverture(termes) {
    let total = 0;
    let connu = 0;
    for (const t of new Set(termes)) { total += idf(t); if (df.has(t)) connu += idf(t); }
    return total ? connu / total : 0;
  }

  return {
    // couverture : part du poids de la question (idf) faite de mots que la base connaît. Un seul mot connu
    // au milieu de mots inconnus (« compte Instagram ») ne suffit pas à répondre ; un mot connu ailleurs
    // dans la base (« ou », « retour ») ne compte pas comme incompris.
    couverture,
    noter(termes) {
      const q = vecteur(termes);
      const couv = couverture(termes);
      const meilleurs = new Map();
      for (const d of vecteurs) {
        let s = 0;
        for (const [t, w] of q) {
          const x = d.v.get(t);
          if (x) s += w * x;
        }
        if (s > (meilleurs.get(d.id)?.score ?? 0)) meilleurs.set(d.id, { score: s, couverture: couv });
      }
      return [...meilleurs].map(([id, m]) => ({ id, ...m })).sort((a, b) => b.score - a.score);
    }
  };
}
