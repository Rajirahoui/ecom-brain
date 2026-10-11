// Typographie française appliquée à la compilation : l'auteur tape au clavier, le client lit propre.
const FINE = ' ';
const INSEC = ' ';
const UNITES = 'cm|mm|m|kg|g|W|V|h|K|lm|jours?|ans?|mois|€|%';

export function typographier(texte) {
  return String(texte)
    .replace(/'/g, '’')
    .replace(/\s*([?!;])/g, `${FINE}$1`)
    .replace(/(\S)\s*:(?!\/\/)/g, `$1${INSEC}:`)
    .replace(/«\s*/g, `«${INSEC}`)
    .replace(/\s*»/g, `${INSEC}»`)
    .replace(new RegExp(`(\\d)[ ${INSEC}](${UNITES})(?=[\\s.,;:!?)${FINE}${INSEC}]|$)`, 'g'), `$1${INSEC}$2`)
    .replace(/ {2,}/g, ' ')
    .trim();
}
