# Remplacements par les « Autres questions » de Google (source P), relevées le 2026-11-11 (google_paa.json, 75 recherches sur 127).
# Chaque ligne : page, question remplacée (None = question ajoutée en 4e), nouvelle question H2, question Google exacte.
# Le sujet de la question Google est parfois ramené à la page (« meuble » → « chaise de bar ») ; la question exacte reste en référence.
PATCH = [
  ('chaise de bar bois', 'Bois massif ou placage : comment reconnaître une vraie chaise de bar en bois ?', 'Comment reconnaître une chaise de bar en bois massif ?', 'Comment reconnaître un vrai meuble en bois massif ?'),
  ('chaise de bar rotin', 'Rotin ou osier : quelle différence ?', "Quelle est la différence entre l'osier et le rotin ?", "Quelle est la différence entre l'osier et le rotin ?"),
  ('chaise de bar rotin', 'Comment entretenir une chaise de bar en rotin ?', "Qu'est-ce que le rotin ?", "Qu'est-ce que le rotin ?"),
  ('chaise de bar pliante', 'Où ranger des chaises de bar pliantes ?', 'Comment ranger des chaises de bar pliantes ?', 'Comment ranger les chaises pliantes ?'),
  ('chaise de bar réglable', 'Une chaise de bar réglable tient-elle en position haute ?', 'Pourquoi une chaise de bar ne tient plus en position haute ?', 'Pourquoi une chaise de bar ne tient plus en position haute ?'),
  ('chaise de bar noire', 'Métal noir ou bois noirci : que choisir ?', 'Pourquoi choisir le métal noir ?', 'Pourquoi choisir le métal noir ?'),
  ('chaise de bar verte', 'Quel vert choisir : sauge, olive ou émeraude ?', 'Quelle nuance de vert choisir ?', 'Quelle nuance de vert choisir ?'),
  ('chaise de bar verte', 'Le vert se marie-t-il avec le bois ?', 'Quelles couleurs associer avec des meubles en bois ?', 'Quelles couleurs associer avec des meubles en bois ?'),
  ('chaise de bar tissu', 'Comment nettoyer une tache sur une chaise de bar en tissu ?', 'Comment enlever une tache de vin ou de café sur une chaise en tissu ?', 'Comment enlever une tache de vin ou de café sur une chaise en tissu ?'),
  ('chaise de bar cuir', 'Cuir véritable, croûte de cuir ou simili : comment faire la différence ?', 'Quelle est la différence entre le cuir et le simili cuir ?', 'Quelle est la différence entre le cuir et le simili cuir ?'),
  ('chaise de bar scandinave', 'Qu’est-ce qui définit le style scandinave ?', "Qu'est-ce que le design scandinave ?", "Qu'est-ce que le concept de design scandinave ?"),
  ('chaise de bar confortable', 'Est-ce confortable de manger sur une chaise de bar tous les jours ?', 'Les tabourets de bar conviennent-ils comme sièges du quotidien ?', 'Les tabourets de bar conviennent-ils comme sièges du quotidien ?'),
  ('chaise de bar cuisine', 'Une chaise de bar convient-elle aux enfants ?', 'Quelle hauteur de chaise ou de tabouret pour un enfant ?', 'Quelle hauteur de chaise ou de tabouret pour un enfant ?'),
  ('chaise de bar avec accoudoir', None, "Quelle est la hauteur d'assise idéale pour une personne âgée ?", "Quelle est la hauteur d'assise idéale pour une personne âgée ?"),
  ('chaise de bar 65 cm', 'Comment mesurer la bonne hauteur d’assise ?', "Comment bien prendre les dimensions d'une chaise ?", "Comment bien prendre les dimensions d'une chaise ?"),
  ('chaise de bar velours', 'Comment entretenir une chaise de bar en velours ?', 'Comment protéger une chaise en velours ?', 'Comment protéger un meuble en velours ?'),
  ('chaise de bar velours', 'Velours côtelé ou velours ras ?', 'Quels sont les différents types de velours ?', 'Quels sont les différents types de velours ?'),
  ('chaise de bar en osier', 'L’osier supporte-t-il l’humidité d’une cuisine ?', "Est-ce que l'osier craint l'eau ?", "Est-ce que l'osier craint l'eau ?"),
  ('tabouret de bar rotin', 'Rotin naturel ou synthétique : que choisir ?', 'Quelle est la différence entre le rotin et le polyrotin ?', 'Quelle est la différence entre le rotin et le polyrotin ?'),
  ('tabouret de bar osier', 'L’osier se casse-t-il avec le temps ?', "Pourquoi faire tremper l'osier ?", "Pourquoi faire tremper l'osier ?"),
  ('tabouret de bar velours', 'Velours et chat : bonne idée ?', 'Quel tissu choisir quand on a un chat ou un chien ?', 'Quel tissu choisir quand on a un chat ou un chien ?'),
  ('tabouret de bar transparent', 'Un tabouret transparent se raye-t-il ?', 'Comment nettoyer le plexiglas sans le rayer ?', 'Comment nettoyer le plexiglas sans le rayer ?'),
  ('tabouret de bar transparent', None, 'Comment enlever des rayures sur du plexiglas transparent ?', 'Comment enlever des rayures sur du plexiglas transparent ?'),
  ('tabouret de bar avec accoudoir', 'Quelle largeur prévoir par tabouret à accoudoirs ?', 'Quelle est la largeur des tabourets de bar ?', 'Quelle est la largeur des tabourets de bar?'),
  ('tabouret de bar noir et bois', 'Noir et bois : style industriel ou scandinave ?', "Qu'est-ce que le style industriel scandinave ?", "Qu'est-ce que le style industriel scandinave ?"),
  ('tabouret de bar rouge', 'Avec quelle cuisine associer des tabourets rouges ?', 'Quelle couleur associer au rouge dans une cuisine ?', 'Quelle couleur associer au rouge dans une cuisine ?'),
  ('tabouret de bar design', 'Comment choisir un tabouret de bar design ?', "Peut-on mixer des tabourets de styles différents autour d'un même bar ?", "Peut-on mixer des tabourets de styles différents autour d'un même bar ?"),
  ('tabouret de bar moderne', 'Quel tabouret moderne pour une cuisine ouverte ?', 'Comment intégrer des tabourets de bar dans un espace ouvert ?', 'Comment intégrer des tabourets de bar dans un espace ouvert ?'),
]

def appliquer(S):
    for pg, old, new, ref in PATCH:
        qs = S[pg]['q']
        if old is None:
            qs.append((new, 'P', ref)); continue
        i = [q for q, _, _ in qs].index(old)
        qs[i] = (new, 'P', ref)
    return S
