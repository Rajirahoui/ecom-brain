// Mode des juges du jeu des devinettes (voir test_chatgpt_devinette_mode.mjs).
// Raji, 2026-12-06 : chaque texte part dans un CHAT ÉPHÉMÈRE « Non personnalisé » (ni mémoire, ni
// instructions, ni historique). chatgpt_devinette.mjs n'envoie rien tant que modeGaranti() est faux.
export const URL_CONVERSATION = 'https://chatgpt.com/?temporary-chat=true';

// Bouton qui ouvre le menu « Personnalisé / Non personnalisé » (libellé « Personnalisation » depuis décembre 2026).
export const estBoutonPersonnalisation = texte => /^(Personnalisation|Personnalisé|Non personnalisé)$/.test(String(texte).trim());

// ephemere : la page montre le bouton « Désactiver le Chat éphémère » ; banniere : texte de la zone principale.
export function modeGaranti({ ephemere, banniere } = {}) {
  const t = String(banniere || '');
  return ephemere === true && t.includes('Ce chat ignorera la mémoire') && t.includes('apparaîtra pas dans votre historique');
}

// Réessaie fn() toutes les `pas` ms jusqu'à une valeur vraie (rendue telle quelle), au plus `essais` fois.
// Une erreur (page en chargement) compte comme « pas encore ». Rend la dernière valeur fausse sinon.
export async function attendre(fn, { essais = 20, pas = 500 } = {}) {
  let v = false;
  for (let i = 0; i < essais; i++) {
    try { v = await fn(); } catch { v = false; }
    if (v) return v;
    if (i < essais - 1) await new Promise(r => setTimeout(r, pas));
  }
  return v;
}
