// Constantes partagées par toutes les fiches produit Estrora.

// Le simulateur dessine un plan de 160 cm de large : 420 px en desktop, 250 px en mobile.
// px est calibré pour que l'objet soit rendu à la bonne échelle par rapport à ce repère.
export const pxPc = cm => Math.round(cm * 3.05);
export const pxMobile = cm => Math.round(cm * 1.74);
export const size = (key, label, forWhat, cm, note, verdict, table) => ({
  key, label, forWhat, cm, note, verdict, table, pxPc: pxPc(cm), pxMobile: pxMobile(cm)
});

export const SHIPPING_DRAFT = [
  'Cette fiche est un brouillon : le délai client sera affiché après validation du mode d’approvisionnement.',
  'Le droit de rétractation de 14 jours et les conditions de retour applicables seront ceux publiés dans les politiques Estrora.'
];
export const WARRANTY_LEGAL = [
  'La garantie légale de conformité s’applique à compter de la livraison.',
  'Aucune garantie commerciale supplémentaire n’est annoncée sur cette fiche.'
];
export const RETURN_GUARANTEE = {
  title: 'Pas le bon format ? On le reprend.',
  body: 'Vous avez 14 jours pour changer d’avis, sans avoir à vous justifier. Écrivez-nous avant de commander si vous hésitez entre deux formats : on compare avec les mesures de votre pièce.'
};
