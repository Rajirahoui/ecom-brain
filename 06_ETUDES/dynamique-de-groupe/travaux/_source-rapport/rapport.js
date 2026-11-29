const fs = require("fs");
const path = require("path");
const {
  Document, Packer, Paragraph, TextRun, HeadingLevel, AlignmentType, ImageRun,
  Table, TableRow, TableCell, WidthType, ShadingType, BorderStyle, Footer, Header,
  PageNumber, LevelFormat, PageBreak,
} = require("docx");

const OUT = process.argv[2];
const LOGO = process.argv[3];
const RESEAU = path.join(__dirname, "reseau.png");

// Espaces insécables de la typographie française
const nb = (s) => s
  .replace(/« /g, "« ").replace(/ »/g, " »")
  .replace(/ ([:;?!])/g, " $1");

const DARK = "2D2A50";
const ORANGE = "F28705";

// runs : chaînes ou objets {t, b, i}
function runs(parts) {
  return parts.map((p) => typeof p === "string"
    ? new TextRun({ text: nb(p) })
    : new TextRun({ text: nb(p.t), bold: !!p.b, italics: !!p.i }));
}
const P = (...parts) => new Paragraph({ alignment: AlignmentType.JUSTIFIED, children: runs(parts) });
const H1 = (t) => new Paragraph({ heading: HeadingLevel.HEADING_1, children: [new TextRun(nb(t))] });
const H2 = (t) => new Paragraph({ heading: HeadingLevel.HEADING_2, children: [new TextRun(nb(t))] });
const NUM = (ref, ...parts) => new Paragraph({ alignment: AlignmentType.JUSTIFIED, numbering: { reference: ref, level: 0 }, children: runs(parts) });
const C = (t, opts = {}) => new Paragraph({ alignment: AlignmentType.CENTER, spacing: { after: opts.after ?? 80 }, children: [new TextRun({ text: nb(t), bold: !!opts.b, size: opts.size, color: opts.color, italics: !!opts.i })] });
const pageBreak = () => new Paragraph({ children: [new PageBreak()] });

// ---------- Page de garde ----------
const cover = [
  new Paragraph({ alignment: AlignmentType.CENTER, spacing: { before: 200, after: 300 },
    children: [new ImageRun({ type: "png", data: fs.readFileSync(LOGO), transformation: { width: 150, height: 150 },
      altText: { title: "Logo HELMo", description: "Logo de la Haute École Libre Mosane", name: "logo-helmo" } })] }),
  C("Haute École Libre Mosane · Campus Guillemins", { size: 24 }),
  C("Département économique et juridique · Cursus Marketing", { size: 22, after: 500 }),
  C("Rapport réflexif", { size: 28, color: DARK, after: 60 }),
  C("« Moi dans le groupe »", { b: true, size: 44, color: DARK, after: 400 }),
  C("Cours : Dynamique de groupe (UE Outils collaboratifs)", { size: 23 }),
  C("Professeure : Géraldine Senterre", { size: 23, after: 300 }),
  C("Groupe analysé : mon équipe de la Semaine digitale (12 au 16 octobre 2026)", { size: 23 }),
  C("Client : Domaine des Terres du Val, Wanze", { size: 23, after: 500 }),
  C("Reda Tahraoui", { b: true, size: 26 }),
  C("Classe ML8 · Bac1 Marketing", { size: 23 }),
  C("Année académique 2026-2027", { size: 23, after: 500 }),
  new Paragraph({
    alignment: AlignmentType.JUSTIFIED,
    shading: { type: ShadingType.CLEAR, color: "auto", fill: "FDF1E2" },
    border: { left: { style: BorderStyle.SINGLE, size: 24, color: ORANGE, space: 8 } },
    spacing: { before: 200 },
    children: runs([{ t: "Utilisation de l'intelligence artificielle. ", b: true },
      "Moi, Reda Tahraoui (ML8), j'ai utilisé l'IA Claude, d'Anthropic, pour m'aider à rédiger ce devoir. Le détail de cet usage figure à la fin du rapport."]),
  }),
  pageBreak(),
];

// ---------- Partie 1 ----------
const partie1 = [
  H1("Partie 1 : Présenter le groupe"),
  P("Du lundi 12 au vendredi 16 octobre 2026, pendant la Semaine digitale, j'ai fait partie d'une équipe qui travaillait pour une vraie entreprise : le Domaine des Terres du Val, à Wanze. Notre but était de présenter au jury, le vendredi, un travail complet pour ce client : une analyse du marché, une analyse SWOT, un agent IA, une stratégie pour les réseaux sociaux et une solution à son problème principal, des réservations beaucoup plus faibles en semaine que le week-end. Les équipes étaient aussi en concours : la meilleure présentation remportait un prix."),
  P("Notre équipe devait compter sept membres, mais deux Bac1 ne sont jamais venus de la semaine. Nous avons donc travaillé à cinq. La structure formelle était celle prévue par l'école : Élodie (Bac3) était notre cheffe d'équipe, Émile et Lina (Bac2) étaient là en soutien, et Bryan et moi étions les deux Bac1. Nous travaillions sur place, à l'école, et nous communiquions par WhatsApp et par Teams. Une coach passait souvent nous voir, dès que nous avions besoin d'elle. Au sens d'Anzieu et Martin (1968), nous formions bien un groupe restreint : peu nombreux, en interaction directe, avec un but commun et le sentiment d'appartenir à la même équipe. C'était aussi un groupe fermé, puisque nous avons commencé et terminé la semaine ensemble."),
  P("En arrivant le lundi, mon but personnel était clair : je voulais montrer ce que je savais faire. J'ai déjà beaucoup d'expérience dans la création de boutiques en ligne et dans l'analyse de marché, et la semaine demandait justement de combiner l'IA et nos connaissances, deux choses que je maîtrise. Mon objectif était de gagner le prix. Je comprends aujourd'hui que ce but, très tourné vers le résultat et vers moi, a influencé toute ma façon d'être dans le groupe. J'y reviens dans la partie 3."),
  P("La frise des moments-clés de la semaine se trouve en annexe A. Elle sert de fil rouge à toute l'analyse."),
];

// ---------- Partie 2 ----------
const partie2 = [
  H1("Partie 2 : Analyser le fonctionnement du groupe"),
  P("J'analyse le fonctionnement de mon groupe avec quatre lentilles : les deux lentilles obligatoires, le cycle de vie puis les rôles et le leadership, et deux lentilles que j'ai choisies parce qu'elles éclairent le mieux ce qui s'est passé chez nous, le conflit puis l'engagement."),

  H2("2.1 Le cycle de vie du groupe"),
  P("Le lundi ressemblait beaucoup au stade de la formation décrit par Tuckman (1965). En arrivant, nous avons découvert que nous n'étions que cinq sur sept, ce qui nous a mis un coup au moral. Nous avons quand même fait connaissance, dans une ambiance fluide et drôle. Élodie a posé beaucoup de questions à chacun pour connaître nos compétences, puis nous avons rédigé une charte : être tous à l'heure, travailler sérieusement, prendre une pause quand on veut à condition que le travail suive, et régler directement les problèmes (annexe B). La question implicite était « Est-ce que j'ai ma place ici ? ». Élodie a fait ce que le cours conseille à ce stade : elle a donné un cadre clair. Sur la tâche, nous sommes partis vite. Sur le climat, tout semblait aller bien, mais le cours prévient que le calme du début ne garantit rien. Pour ma part, j'ai trouvé ma place très vite, grâce à ma facilité à aller vers les autres et parce qu'Élodie a été surprise et contente de découvrir ce que je savais faire."),
  P("Dès le mardi, une tension s'est installée entre Élodie et Lina. Lina prenait souvent des pauses et restait parfois à la cafétéria pendant que nous travaillions. Élodie ne lui en a pas parlé directement, mais elle montrait qu'elle était fâchée, et elle se plaignait de Lina auprès de nous quand celle-ci n'était pas là. Le mercredi, la tension a encore grossi, et Élodie prenait sur elle pour ne pas exploser. Ces deux jours correspondent au stade de la tension (Tuckman, 1965), avec une particularité : la tension n'a jamais été exprimée. Le cours souligne cette limite du modèle : certains groupes évitent la phase de tension et la vivent plus tard, plus fort. C'est exactement ce qui nous est arrivé. Sur la tâche, le travail a continué normalement. Sur le climat, l'ambiance s'est alourdie et tout le monde le ressentait. Moi, je travaillais sur mes parties et je ne m'en mêlais pas."),
  P("Le jeudi, notre coach nous a dit qu'il fallait accélérer, car le diaporama n'était pas fini. Je lis ce moment avec le modèle de Gersick (1988) : vers la moitié du temps, le groupe prend conscience qu'il n'y arrivera pas comme ça et change de rythme. Chez nous, ce basculement est venu de l'extérieur, de la coach, et non d'un point de mi-parcours que nous aurions prévu nous-mêmes. Le groupe a accéléré. De mon côté, j'ai tout donné pour finir l'agent IA et rédiger un guide d'installation pour que l'entreprise puisse l'utiliser facilement. Le même jour, Lina est restée à la cafétéria pendant que nous travaillions, et Élodie a commencé à vouloir la confronter."),
  P("Le vendredi, la confrontation a eu lieu dix minutes avant la présentation. Élodie a dit à Lina ses quatre vérités, Lina est restée sans voix, et Élodie, submergée par ses émotions, est partie en pleurant. Émile et moi avons essayé de la calmer, puis nous avons répété ensemble, et la présentation s'est très bien passée. Le jury a semblé très satisfait, et même si nous n'avons pas gagné le prix, il nous a dit que nous n'étions pas loin du tout. Le groupe a donc atteint la performance au tout dernier moment. La dissolution (Tuckman et Jensen, 1977) s'est faite pendant la petite fête de clôture : j'ai surtout discuté et rigolé avec Élodie et Émile, mais nous n'avons pas fait de bilan en groupe, et Lina et Bryan n'étaient pas dans cette discussion. Ensuite, j'ai quitté le groupe WhatsApp, car je n'en voyais plus l'utilité. Le cours décrit ce piège : se séparer sans bilan, et risquer de répéter les mêmes erreurs au prochain projet."),

  H2("2.2 Les rôles et le leadership"),
  P("Pour Élodie, la structure formelle et la structure réelle se rejoignaient : son statut de cheffe d'équipe, son rôle et sa fonction réelle allaient dans le même sens. Elle donnait elle-même les consignes, mais elle demandait toujours notre avis avant. Chacun lui montrait ses résultats, puis elle tranchait. C'est le style démocratique décrit par Lewin, Lippitt et White (1939) et, pour les décisions, le mode « autorité après consultation » de Johnson et Johnson (2017). Son pouvoir était surtout légitime, lié à sa position (French et Raven, 1959). Pour moi, la leader officielle était aussi la leader réelle."),
  P("Il y avait pourtant une exception. Pour l'agent IA, Élodie ne savait pas comment s'y prendre, et c'est moi qui lui ai proposé de le faire. Sur cette partie, c'est moi qui décidais : c'est la décision par l'expert (Johnson et Johnson, 2017), appuyée sur un pouvoir d'expertise (French et Raven, 1959). Le leadership était donc en partie partagé selon les compétences, ce que Wang et al. (2014) associent à une meilleure efficacité quand la tâche est complexe. Notre réseau de communication restait pourtant très centralisé : toutes les décisions passaient par Élodie, comme dans la « roue » de Leavitt (1951). Le cours précise que, face à une tâche complexe, la personne au centre finit saturée. Je pense que c'est en partie ce qui est arrivé à Élodie, très stressée pendant toute la semaine. Le schéma de notre réseau se trouve en annexe C."),
  P("Les autres rôles étaient plus contrastés. Émile, Bac2, a vraiment rempli sa fonction de soutien. Il proposait des idées et il détendait l'ambiance quand Élodie et Lina étaient en tension : il était à la fois initiateur, un rôle centré sur la tâche, et encourageur et harmonisateur, deux rôles centrés sur le groupe (Benne et Sheats, 1948). Lina, l'autre Bac2, avait un statut plus élevé que le mien, mais sa fonction réelle était faible. Son comportement ressemblait au rôle individuel que Benne et Sheats appellent le « dilettante », celui qui se désintéresse et décroche. Le cours insiste cependant sur un point : un rôle dysfonctionnel est souvent le signal d'un besoin non satisfait. J'y reviens au point 2.4. Bryan, Bac1 comme moi, parlait peu. Il a réalisé une partie de l'analyse UX avec moi. Il illustre la théorie des attentes de statut (Berger et al., 1972) : les membres à statut faible parlent moins, et leurs idées circulent moins. Moi, enfin, j'avais le statut le plus bas, celui de Bac1, mais une fonction réelle d'expert. J'analyse ce décalage dans la partie 3."),

  H2("2.3 Lentille choisie : le conflit"),
  P("Le conflit entre Élodie et Lina est le phénomène le plus fort de notre semaine. Au départ, il portait sur l'organisation : qui travaille, quand, et combien. Selon la typologie de Jehn (1995), c'était donc un conflit de processus. Comme personne n'en parlait, il est devenu un conflit de relation : Élodie n'était plus seulement gênée par la façon de travailler de Lina, elle était fâchée contre Lina elle-même. Le cours montre que ce type de conflit est le plus nuisible à la satisfaction et à la confiance."),
  P("Ce conflit s'est d'abord joué sans paroles. Les pauses de Lina à la cafétéria disaient quelque chose au groupe, et l'attitude fâchée d'Élodie aussi. C'est le premier axiome de Watzlawick, Beavin et Jackson (1967) : on ne peut pas ne pas communiquer. Quand Élodie se plaignait de Lina auprès de nous, elle cherchait, sans doute sans le vouloir, des alliés. Dans le modèle d'escalade de Glasl (2020), cela correspond à la marche 4, « images et coalitions ». On sort alors de la recherche d'une solution gagnant-gagnant pour entrer dans une logique gagnant-perdant, où l'aide d'un tiers devient utile. Personne n'a pensé à demander l'aide de la coach, alors qu'elle passait souvent nous voir. Le vendredi, la confrontation devant le groupe, dix minutes avant le jury, se rapprochait de la marche 5, la « perte de face »."),
  P("Avec les styles de Thomas et Kilmann (1974), je lis le comportement d'Élodie comme de l'évitement pendant trois jours, suivi d'un passage brutal à la compétition. Notre charte disait pourtant qu'un problème devait se régler directement. L'enchaînement vu en séance 3, des valeurs aux normes, puis aux règles et aux comportements, aide à comprendre cet écart : une règle écrite ne suffit pas si la norme réelle du groupe va dans l'autre sens. Chez nous, la norme implicite était devenue « on se tait pour ne pas créer de dispute ». Sur la tâche, le conflit n'a pas empêché une bonne présentation. Sur le climat, il a pesé toute la semaine. Pour ma part, je faisais partie de ceux qui se taisaient. J'en analyse les raisons dans la partie 3."),

  H2("2.4 Lentille choisie : l'engagement et la performance"),
  P("Deux faits ont touché notre engagement. Le premier est l'absence des deux Bac1, qui ne sont jamais venus. Selon Steiner (1972), la productivité réelle d'un groupe est sa productivité potentielle moins les pertes liées à son fonctionnement. Chez nous, le potentiel lui-même était réduit dès le lundi : le même travail devait être fait par cinq personnes au lieu de sept. Cette absence a aussi « communiqué » quelque chose (Watzlawick et al., 1967), puisqu'elle nous a mis un coup au moral dès la première heure."),
  P("Le deuxième fait est le retrait de Lina. Le mercredi, elle s'est confiée à moi. Elle m'a expliqué que, comme elle n'avait pas beaucoup de compétences, elle ne voyait pas pourquoi elle devait rester aussi longtemps, et qu'elle hésitait même à ne plus venir du tout. Vu de l'extérieur, son comportement ressemblait à de la paresse sociale (Latané et al., 1979). Mais sa propre explication correspond à une cause décrite par Karau et Williams (1993) : on fournit moins d'effort quand on pense que son effort ne change rien au résultat. Lina ne se sentait pas utile, et elle a fini par se mettre en retrait."),
  P("Ce fait éclaire deux autres notions. D'abord la sécurité psychologique (Edmondson, 1999) : Lina a pu dire qu'elle ne servait à rien à moi seul, en privé, mais pas au groupe. Notre équipe n'était donc pas un endroit où l'on osait dire ce genre de chose. Ensuite le piège de l'information partagée (Stasser et Titus, 1985) : un groupe discute surtout de ce que tout le monde sait déjà, et les informations détenues par une seule personne circulent mal. J'étais le seul à connaître la raison du retrait de Lina. Élodie ne voyait que le comportement, et elle compensait en travaillant et en stressant davantage. Williams et Karau (1991) appellent cela la compensation sociale, et ils préviennent qu'à long terme, elle produit de l'épuisement et du ressentiment. Je pense que les larmes d'Élodie, le vendredi, montrent jusqu'où cela peut aller. Sur la tâche, la compensation a fonctionné. Sur le climat, elle a coûté cher. Pour moi, c'est le constat le plus difficile de ce rapport : j'avais, dès le mercredi, l'information qui aurait pu changer la situation."),
];

// ---------- Partie 3 ----------
const partie3 = [
  H1("Partie 3 : Ma place dans le groupe"),
  H2("3.1 Mon image et ma contribution réelle"),
  P("Je pense que je renvoyais à mon groupe l'image d'une personne qui sait beaucoup de choses, un peu « expert en tout ». Les retours reçus au cours vont dans le même sens, avec une nuance plus relationnelle. Dans l'exercice de la fenêtre de Johari (Luft et Ingham, 1955), les autres ont écrit dans ma zone aveugle que j'étais « sympa » et « drôle ». Lors de l'exercice 8, où nous avons rejoué la Semaine digitale (séance 4), on m'a dit que j'étais très à l'écoute, que je m'intéressais aux autres et que je me mettais à leur place. C'est l'empathie, l'une des attitudes de base de l'écoute active (Rogers, 1951). En séance 1, j'avais d'ailleurs choisi l'ours pour me décrire quand j'entre dans un groupe : posé et sociable."),
  P("Le feedback le plus direct est venu d'Élodie, à la fin de la semaine (annexe D). Elle m'a dit qu'elle était très contente de m'avoir dans son équipe, que c'était rare de voir des Bac1 aussi investis, et qu'elle était rassurée de m'avoir parce que je connaissais beaucoup de choses. Ce retour confirme mon image d'expert et ma contribution sur la tâche. Il a pourtant une limite : il est entièrement positif. Il ne me dit rien sur ce que j'aurais pu mieux faire, et il ne réduit donc pas vraiment ma zone aveugle. C'est en écrivant ce rapport que j'en ai découvert une partie."),
  P("Au-delà de l'image, ma contribution réelle a été importante pour la tâche. J'ai réalisé l'analyse de l'offre, puis l'agent IA, qui automatise la préparation des publications du domaine sur LinkedIn, Instagram et Facebook, propose des idées de contenu et corrige les fautes. C'était exactement ce que l'entreprise demandait. J'y ai ajouté un guide d'installation pour le client. J'ai aussi réalisé l'analyse UX du site, en partie avec Bryan, et j'ai modifié le site en local pour en construire une maquette présentable, terminée dès le mardi. Le vendredi, j'ai présenté toute la partie consacrée à l'agent IA et à l'UX, et j'ai répondu aux deux questions que le jury m'a posées."),
  P("Cette image aidait-elle le groupe à bien fonctionner ? Pour la tâche, oui : elle rassurait Élodie et nous faisait gagner du temps. Pour le climat, je n'en suis plus sûr. Berger et al. (1972) distinguent le statut attribué, lié par exemple à l'année d'études, et le statut acquis, gagné par les compétences. Chez nous, l'ordre s'est inversé : moi, Bac1, je suis devenu l'expert, alors que Lina, Bac2, ne trouvait pas sa place. Quand Lina m'a dit qu'elle ne servait à rien, je pense que voir un Bac1 prendre autant de place a pu renforcer ce sentiment."),

  H2("3.2 Mes rôles et ma fonction"),
  P("Selon Benne et Sheats (1948), j'ai surtout joué des rôles centrés sur la tâche. J'étais initiateur, puisque j'ai proposé moi-même de faire l'agent IA, et informateur, puisque j'apportais mon expérience des sites et de l'IA. Avec Belbin (1981), je me reconnais surtout comme spécialiste, et un peu comme propulseur. Le vendredi, j'ai aussi tenu un rôle centré sur le groupe, celui d'harmonisateur, en essayant de calmer Élodie. Émile, qui la connaissait mieux, y est mieux arrivé que moi, grâce à ce que French et Raven (1959) appellent le pouvoir de référence. Mon statut de Bac1 et ma fonction réelle d'expert ne coïncidaient donc pas du tout."),

  H2("3.3 Ma façon de communiquer et de réagir aux tensions"),
  P("Au test d'auto-diagnostic de Gordon (séance 2), mon profil dominant était l'assertivité (Alberti et Emmons, 1970). Je retrouve ce profil quand il s'agit de mon travail : j'ai osé proposer l'agent IA à Élodie et défendre mes choix. En revanche, face au conflit entre Élodie et Lina, je n'ai pas été assertif. J'ai choisi l'évitement (Thomas et Kilmann, 1974) : je ne m'en suis pas mêlé, et j'ai gardé pour moi ce que Lina m'avait confié. J'avais peur de créer une dispute encore plus grosse. J'appliquais, sans le savoir, l'une des affirmations du jeu des valeurs de la séance 3 : « Il vaut mieux se taire que de créer un conflit ». Ce style n'était pas adapté. Selon le cours, l'évitement ne convient que si l'enjeu est mineur, et un conflit évité revient souvent plus fort. Chez nous, il est revenu dix minutes avant le jury."),

  H2("3.4 Mes forces et mes freins"),
  P("Ma première force est mon expertise, qui a permis au groupe de livrer un agent IA et une maquette que le jury a appréciés. Ma deuxième force est ma facilité à créer le lien et à écouter : c'est à moi que Lina s'est confiée. Je sais aussi m'ajuster quand je perçois un malaise. Je voulais faire tout le diaporama moi-même, mais j'ai vu qu'Élodie sentait que ce travail allait lui échapper et qu'elle se sentait moins utile. Je l'ai donc laissée le faire."),
  P("Mon frein principal est le revers de ces forces : je voulais tout faire moi-même et me mettre en avant pour gagner le prix. J'ai proposé de faire l'agent IA, puis de corriger le site, puis j'ai voulu faire tout le diaporama. Ce comportement ressemble à la surcharge de rôle (Kahn et al., 1964), où une personne cumule trop de tâches. Pour le groupe, il a un effet moins visible : en concentrant l'expertise sur moi, je laissais moins de place aux autres, en particulier à Lina et à Bryan. Mes deux valeurs en équipe, l'entraide et l'écoute, se retrouvent dans ma semaine, mais seulement en partie. J'ai écouté Lina, mais je ne l'ai pas aidée à trouver sa place."),

  H2("3.5 Ma part de responsabilité"),
  P("Pendant la semaine, je me voyais en dehors du conflit : c'était une histoire entre Élodie et Lina, et je n'avais pas à m'en mêler. L'axiome de la ponctuation (Watzlawick et al., 1967) m'aide à voir les choses autrement : chacun découpe les faits depuis son point de vue, et l'on considère souvent son propre comportement comme une simple réaction à celui des autres. En réalité, mon silence était lui aussi un comportement. Dès le mercredi, je savais pourquoi Lina se mettait en retrait, et je n'ai rien fait de cette information pendant deux jours. Mon image d'expert a aussi pu renforcer son sentiment d'inutilité. Je ne suis pas responsable du conflit, mais j'en fais partie. Lewin (1944) décrit le groupe comme une totalité dynamique, où un changement dans une partie touche toutes les autres. Si j'avais agi autrement le mercredi, le vendredi aurait sans doute été différent."),
];

// ---------- Partie 4 ----------
const partie4 = [
  H1("Partie 4 : Agir sur le groupe"),
  H2("4.1 Si c'était à refaire"),
  P("Le moment-clé où notre groupe a coincé est le mercredi, quand Lina s'est confiée à moi. Si c'était à refaire, je lui proposerais une tâche avec Bryan et moi, sur l'analyse UX ou sur l'agent IA. Je le formulerais avec un message-je (Gordon, 1970), dans l'esprit de la communication non violente (Rosenberg, 2015), par exemple : « Quand tu me dis que tu ne sers à rien, ça me touche, parce que j'ai besoin que toute l'équipe se sente utile. Tu veux faire la partie UX avec Bryan et moi ? » Je proposerais ensuite d'inscrire cette tâche, avec son nom, dans un tableau de répartition visible par tout le groupe."),
  P("J'attends de cette action trois effets. D'abord, Lina aurait eu un rôle précis et visible, et son effort aurait compté, ce qui est le remède à la paresse sociale proposé par Karau et Williams (1993). Ensuite, Élodie aurait vu Lina travailler, ce qui aurait pu désamorcer le conflit avant le vendredi et alléger sa propre charge. Enfin, j'aurais partagé mon expertise au lieu de la garder pour moi, ce qui correspond au troisième critère d'efficacité d'une équipe selon Hackman (2002) : le développement de ses membres. Cette action montre qu'un membre sans statut particulier peut, lui aussi, faire évoluer une équipe."),
  H2("4.2 Mes engagements pour mon prochain groupe"),
  P("Pour mon prochain projet de groupe, en Bac2, je prends trois engagements :"),
  NUM("engagements", "Lors de la première réunion, je demanderai à chacun ce qu'il veut apprendre pendant le projet, et je confierai au moins une partie de ma spécialité (l'IA ou le site) à un autre membre, que j'accompagnerai."),
  NUM("engagements", "Quand un membre me confiera un malaise, je lui proposerai dans les 24 heures une action concrète : une tâche à faire avec moi, ou en parler ensemble au chef d'équipe."),
  NUM("engagements", "Quand je remarquerai une tension entre deux membres, je la nommerai avec un message-je au lieu de me taire, par exemple : « Quand je vous vois ne plus vous parler, je m'inquiète, parce que j'ai besoin qu'on arrive ensemble à la présentation. On en parle à la pause ? »"),
];

// ---------- Partie 5 ----------
const partie5 = [
  H1("Partie 5 : Conclusion"),
  P("Ce travail m'a d'abord appris qu'un groupe ne se résume pas à l'addition de ses membres. Pendant la Semaine digitale, je pensais simplement faire ma part, et la faire bien. En relisant la semaine avec la théorie, je vois que ma compétence, mon envie de gagner et mon silence ont tous agi sur le groupe, en bien comme en mal."),
  P("La notion qui m'a le plus aidé est le premier axiome de Watzlawick et al. (1967) : on ne peut pas ne pas communiquer. L'absence des deux Bac1, les pauses de Lina, la colère silencieuse d'Élodie, mon silence et même mon départ du groupe WhatsApp ont tous transmis un message. Sur moi-même, j'ai découvert que mon assertivité fonctionne bien quand je défends mon travail, mais qu'elle disparaît quand le conflit ne me concerne pas directement. Mon prochain défi sera de mettre mes compétences au service du groupe entier, pour que chaque membre y trouve sa place."),
  H2("Utilisation de l'intelligence artificielle"),
  P({ t: "Outil : ", b: true }, "Claude, l'IA d'Anthropic."),
  P({ t: "Usage : ", b: true }, "j'ai répondu, une question à la fois, à une série de questions sur ma Semaine digitale : les faits, ce que j'ai ressenti, mes choix. Claude a organisé mes réponses selon le plan demandé dans les consignes, a rédigé le texte à partir de ces réponses et l'a relié aux notions vues au cours. Les faits, les ressentis, les choix d'analyse et les engagements viennent de moi. J'ai relu le texte final et vérifié qu'il correspond à ce que j'ai vécu."),
];

// ---------- Annexes ----------
const W = [1700, 5272, 2100];
const border = { style: BorderStyle.SINGLE, size: 4, color: "C9C9C9" };
const borders = { top: border, bottom: border, left: border, right: border };
function cell(text, w, head = false) {
  return new TableCell({
    borders, width: { size: w, type: WidthType.DXA },
    shading: head ? { type: ShadingType.CLEAR, color: "auto", fill: "F28705" } : undefined,
    margins: { top: 80, bottom: 80, left: 110, right: 110 },
    children: [new Paragraph({ spacing: { after: 0, line: 252 }, children: [new TextRun({ text: nb(text), bold: head, color: head ? "FFFFFF" : undefined, size: 20 })] })],
  });
}
const rows = [
  ["Jour", "Ce qui s'est passé", "Lecture théorique"],
  ["Lundi 12 octobre", "Nous découvrons que nous sommes 5 sur 7. Élodie fait le tour des compétences de chacun. Rédaction de la charte. Ambiance fluide et drôle. On me confie l'analyse de l'offre.", "Formation (Tuckman, 1965)"],
  ["Mardi 13 octobre", "Le travail avance. Je termine la maquette du site. Début de la tension entre Élodie et Lina (pauses, cafétéria), jamais exprimée directement.", "Tension non exprimée ; conflit de processus (Jehn, 1995)"],
  ["Mercredi 14 octobre", "La tension grossit, Élodie prend sur elle. Lina se confie à moi ; je garde l'information pour moi. Le travail continue.", "Évitement ; information non partagée (Stasser et Titus, 1985)"],
  ["Jeudi 15 octobre", "La coach demande d'accélérer : le diaporama n'est pas fini. Je finis l'agent IA et son guide d'installation. Lina reste à la cafétéria ; Élodie veut la confronter.", "Basculement à mi-parcours (Gersick, 1988)"],
  ["Vendredi 16 octobre", "Confrontation dix minutes avant le jury ; Élodie part en pleurant. Émile et moi la calmons, nous répétons. Présentation réussie, prix manqué de peu. Petite fête, pas de bilan. Je quitte le groupe WhatsApp.", "Crise, performance, dissolution (Tuckman et Jensen, 1977)"],
];
const frise = new Table({
  width: { size: 9072, type: WidthType.DXA }, columnWidths: W,
  rows: rows.map((r, i) => new TableRow({ tableHeader: i === 0, children: r.map((t, j) => cell(t, W[j], i === 0)) })),
});

const annexes = [
  pageBreak(),
  H1("Annexes"),
  H2("Annexe A : Frise des moments-clés"),
  frise,
  H2("Annexe B : Charte d'équipe rédigée le lundi"),
  NUM("charte", "Tout le monde est à l'heure."),
  NUM("charte", "On travaille sérieusement."),
  NUM("charte", "On peut prendre une pause quand on veut, mais le travail doit suivre."),
  NUM("charte", "On peut manger un bout si ça nous convient."),
  NUM("charte", "Si on a un problème, on le règle directement."),
  H2("Annexe C : Schéma du réseau de communication"),
  new Paragraph({ alignment: AlignmentType.CENTER, children: [new ImageRun({ type: "png", data: fs.readFileSync(RESEAU), transformation: { width: 600, height: 375 },
    altText: { title: "Réseau de communication", description: "Élodie au centre, reliée à Émile, Lina, Bryan et Reda ; binôme UX entre Reda et Bryan ; confidence privée entre Lina et Reda ; deux Bac1 absents.", name: "reseau" } })] }),
  P({ t: "Lecture : ", b: true }, "un réseau centralisé autour d'Élodie, comme la « roue » de Leavitt (1951). Deux liens se sont créés à côté : le binôme UX entre Bryan et moi, et la confidence de Lina, restée privée entre elle et moi."),
  H2("Annexe D : Feedback reçu"),
  P({ t: "Élodie (Bac3, cheffe d'équipe), à la fin de la semaine, à l'oral : ", b: true }, "elle était très contente de m'avoir dans son équipe ; c'est rare de voir des Bac1 aussi investis ; elle était rassurée de m'avoir parce que je connaissais beaucoup de choses ; elle était très contente du travail fourni."),
];

// ---------- Document ----------
const footer = new Footer({ children: [new Paragraph({ alignment: AlignmentType.CENTER, children: [
  new TextRun({ text: "Page ", size: 18, color: "777777" }), new TextRun({ children: [PageNumber.CURRENT], size: 18, color: "777777" }),
  new TextRun({ text: " sur ", size: 18, color: "777777" }), new TextRun({ children: [PageNumber.TOTAL_PAGES], size: 18, color: "777777" })] })] });
const header = new Header({ children: [new Paragraph({ alignment: AlignmentType.RIGHT, spacing: { after: 0 }, children: [
  new TextRun({ text: nb("Reda Tahraoui · ML8 · Dynamique de groupe · Rapport réflexif « Moi dans le groupe »"), size: 16, color: "888888" })] })] });

const doc = new Document({
  creator: "Reda Tahraoui",
  title: "Rapport réflexif « Moi dans le groupe »",
  styles: {
    default: { document: { run: { font: "Arial", size: 22 }, paragraph: { spacing: { after: 140, line: 276 } } } },
    paragraphStyles: [
      { id: "Heading1", name: "Heading 1", basedOn: "Normal", next: "Normal", quickFormat: true,
        run: { font: "Arial", size: 30, bold: true, color: DARK },
        paragraph: { spacing: { before: 360, after: 160 }, keepNext: true, keepLines: true, outlineLevel: 0,
          border: { bottom: { style: BorderStyle.SINGLE, size: 8, color: ORANGE, space: 4 } } } },
      { id: "Heading2", name: "Heading 2", basedOn: "Normal", next: "Normal", quickFormat: true,
        run: { font: "Arial", size: 24, bold: true, color: ORANGE },
        paragraph: { spacing: { before: 240, after: 100 }, keepNext: true, keepLines: true, outlineLevel: 1 } },
    ],
  },
  numbering: { config: [
    { reference: "engagements", levels: [{ level: 0, format: LevelFormat.DECIMAL, text: "%1.", alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 567, hanging: 340 } } } }] },
    { reference: "charte", levels: [{ level: 0, format: LevelFormat.BULLET, text: "•", alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 567, hanging: 340 } } } }] },
  ] },
  sections: [{
    properties: { titlePage: true, page: { margin: { top: 1417, bottom: 1417, left: 1417, right: 1417 } } },
    headers: { default: header, first: new Header({ children: [new Paragraph("")] }) },
    footers: { default: footer, first: new Footer({ children: [new Paragraph("")] }) },
    children: [...cover, ...partie1, ...partie2, ...partie3, ...partie4, ...partie5, ...annexes],
  }],
});

Packer.toBuffer(doc).then((buf) => { fs.writeFileSync(OUT, buf); console.log("écrit", OUT); });
