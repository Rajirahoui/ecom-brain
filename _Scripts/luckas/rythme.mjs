// Rythme d'une personne qui lit puis tape : le délai suit la longueur de la réponse.
export function delaiFrappe(texte, alea = Math.random) {
  const lecture = 1500 + alea() * 1000;
  const brut = lecture + String(texte).length * 20;
  return Math.round(Math.min(brut * (0.85 + alea() * 0.3), 9000));
}

// Au-delà de deux phrases, deux messages, comme quelqu'un qui tape en deux fois.
// On coupe seulement sur une fin de phrase suivie d'une majuscule : une adresse mail n'est jamais coupée.
export function decouper(texte) {
  const phrases = String(texte).trim().split(/(?<=[.!?…])\s+(?=[A-ZÀ-ÖØ-Þ0-9«])/);
  if (phrases.length <= 2) return [String(texte).trim()];
  const coupe = Math.ceil(phrases.length / 2);
  return [phrases.slice(0, coupe).join(' '), phrases.slice(coupe).join(' ')];
}
