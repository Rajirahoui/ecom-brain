// Choix de l'onglet ChatGPT du robot blog (voir test_chatgpt_onglet.mjs).
// ChatGPT connecté ne sert qu'un chargement de page à la fois (2026-12-03) : le robot garde
// le premier onglet chatgpt.com, y navigue, et ferme les autres (souvent restés bloqués).
const estChatGPT = url => { try { return new URL(url).hostname === 'chatgpt.com'; } catch { return false; } };

export function repartirOnglets(urls) {
  const idx = urls.map((u, i) => (estChatGPT(u) ? i : -1)).filter(i => i >= 0);
  return { garder: idx.length ? idx[0] : -1, fermer: idx.slice(1) };
}
