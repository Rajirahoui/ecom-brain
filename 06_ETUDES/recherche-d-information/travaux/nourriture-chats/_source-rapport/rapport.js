const fs = require("fs");
const path = require("path");
const {
  Document, Packer, Paragraph, TextRun, HeadingLevel, AlignmentType, ImageRun,
  Table, TableRow, TableCell, WidthType, ShadingType, BorderStyle, Footer,
  PageNumber, LevelFormat, PageBreak, VerticalAlign, TableLayoutType,
} = require("docx");

const OUT = process.argv[2];
const ETUDES = "/Users/redle/Desktop/Ecom Brain/06_ETUDES";
const LOGO = path.join(ETUDES, "dynamique-de-groupe/travaux/_source-rapport/helmo-logo.png");
const ANX = path.join(ETUDES, "recherche-d-information/travaux/nourriture-chats/annexes");
const MINDMAP = path.join(__dirname, "mindmap.png");

const FONT = "Calibri";
const DARK = "2D2A50";
const ORANGE = "F28705";
const LIGHT = "FDF1E2";
const HEAD = "E8E6F2";
const W = 9638; // largeur utile A4 avec 2 cm de marge (DXA)
const PX = 642; // la même largeur en pixels (96 dpi)

// Typographie française : apostrophe courbe, espaces insécables.
const nb = (s) => s
  .replace(/'/g, "’")
  .replace(/« /g, "« ").replace(/ »/g, " »")
  .replace(/ ([:;?!])/g, " $1");

// parts : chaînes ou objets {t, b, i, raw}
function runs(parts, size) {
  return parts.map((p) => {
    if (typeof p === "string") return new TextRun({ text: nb(p), size, font: FONT });
    return new TextRun({ text: p.raw ? p.t : nb(p.t), bold: !!p.b, italics: !!p.i, size, font: FONT, color: p.color });
  });
}
const P = (...parts) => new Paragraph({ alignment: AlignmentType.JUSTIFIED, spacing: { after: 100 }, children: runs(parts) });
const Pk = (...parts) => new Paragraph({ alignment: AlignmentType.JUSTIFIED, keepNext: true, spacing: { after: 100 }, children: runs(parts) });
const H1 = (t) => new Paragraph({ heading: HeadingLevel.HEADING_1, children: [new TextRun(nb(t))] });
const H2 = (t) => new Paragraph({ heading: HeadingLevel.HEADING_2, children: [new TextRun(nb(t))] });
const H3 = (...parts) => new Paragraph({ heading: HeadingLevel.HEADING_3, children: runs(parts) });
const BUL = (...parts) => new Paragraph({ alignment: AlignmentType.JUSTIFIED, numbering: { reference: "puces", level: 0 }, spacing: { after: 60 }, children: runs(parts) });
const pageBreak = () => new Paragraph({ children: [new PageBreak()] });
const C = (t, o = {}) => new Paragraph({ alignment: AlignmentType.CENTER, spacing: { after: o.after ?? 60 },
  children: [new TextRun({ text: nb(t), bold: !!o.b, size: o.size, color: o.color, italics: !!o.i, font: FONT })] });
const caption = (t) => new Paragraph({ alignment: AlignmentType.CENTER, spacing: { before: 40, after: 140 },
  children: [new TextRun({ text: nb(t), italics: true, size: 19, font: FONT, color: "555555" })] });

// ---------- tableaux ----------
const border = { style: BorderStyle.SINGLE, size: 4, color: "A9A6BF" };
const borders = { top: border, bottom: border, left: border, right: border };
const noB = { style: BorderStyle.NONE, size: 0, color: "FFFFFF" };
const noBorders = { top: noB, bottom: noB, left: noB, right: noB };

function cell(content, width, o = {}) {
  const size = o.size ?? 19;
  const paras = (Array.isArray(content) && content.length && (Array.isArray(content[0]) || content[0] instanceof Paragraph)
    ? content : [content]).map((c) => c instanceof Paragraph ? c
      : new Paragraph({ spacing: { after: 0 }, children: runs(Array.isArray(c) ? c : [c], size) }));
  return new TableCell({
    width: { size: width, type: WidthType.DXA },
    borders: o.noBorders ? noBorders : borders,
    shading: o.fill ? { type: ShadingType.CLEAR, color: "auto", fill: o.fill } : undefined,
    margins: { top: 30, bottom: 30, left: 80, right: 80 },
    verticalAlign: o.vcenter ? VerticalAlign.CENTER : undefined,
    children: paras,
  });
}
// rows : tableau de lignes ; chaque case = chaîne, objet ou tableau de parts
function table(widths, header, rows, o = {}) {
  const size = o.size ?? 19;
  const trs = [];
  if (header) trs.push(new TableRow({ tableHeader: true, cantSplit: true,
    children: header.map((h, i) => cell([{ t: h, b: true }], widths[i], { fill: HEAD, size })) }));
  rows.forEach((r) => trs.push(new TableRow({ cantSplit: true,
    children: r.map((c, i) => cell(Array.isArray(c) ? c : [c], widths[i], {
      size, fill: (o.firstColFill && i === 0) ? LIGHT : undefined,
    })) })));
  return new Table({ width: { size: widths.reduce((a, b) => a + b, 0), type: WidthType.DXA }, columnWidths: widths, rows: trs });
}

// ---------- images ----------
function pngSize(file) {
  const b = fs.readFileSync(file);
  return { w: b.readUInt32BE(16), h: b.readUInt32BE(20) };
}
function image(file, widthPx, maxHeightPx, title) {
  const s = pngSize(file);
  let w = widthPx, h = Math.round(widthPx * s.h / s.w);
  if (maxHeightPx && h > maxHeightPx) { h = maxHeightPx; w = Math.round(maxHeightPx * s.w / s.h); }
  const jpg = path.join(__dirname, "jpg", path.basename(file).replace(/\.png$/, ".jpg"));
  const useJpg = fs.existsSync(jpg);
  return new ImageRun({ type: useJpg ? "jpg" : "png", data: fs.readFileSync(useJpg ? jpg : file), transformation: { width: w, height: h },
    altText: { title, description: title, name: path.basename(file) } });
}
const imgPara = (file, widthPx, maxH, title) => new Paragraph({ alignment: AlignmentType.CENTER, spacing: { before: 60, after: 40 },
  children: [image(file, widthPx, maxH, title)] });
// deux colonnes d'images, sans bordure ; chaque colonne = liste de [fichier, légende]
function imageGrid(cols, colWidthPx, maxH) {
  const cw = Math.floor(W / cols.length);
  return new Table({
    width: { size: cw * cols.length, type: WidthType.DXA }, columnWidths: cols.map(() => cw),
    rows: [new TableRow({ children: cols.map((items) => new TableCell({
      width: { size: cw, type: WidthType.DXA }, borders: noBorders,
      margins: { top: 0, bottom: 0, left: 60, right: 60 },
      children: items.flatMap(([f, leg, mh]) => [imgPara(f, colWidthPx, mh || maxH, leg), caption(leg)]),
    })) })],
  });
}

// ---------- encadré ----------
const box = (parts, o = {}) => new Paragraph({
  alignment: o.center ? AlignmentType.CENTER : AlignmentType.JUSTIFIED,
  shading: { type: ShadingType.CLEAR, color: "auto", fill: LIGHT },
  border: { left: { style: BorderStyle.SINGLE, size: 24, color: ORANGE, space: 8 } },
  spacing: { before: 80, after: 120 },
  keepNext: !!o.keepNext,
  children: runs(parts, o.size),
});

// =====================================================================
// PAGE DE GARDE
// =====================================================================
const cover = [
  new Paragraph({ alignment: AlignmentType.CENTER, spacing: { before: 100, after: 240 },
    children: [new ImageRun({ type: "png", data: fs.readFileSync(LOGO), transformation: { width: 140, height: 140 },
      altText: { title: "Logo HELMo", description: "Logo de la Haute École Libre Mosane", name: "logo-helmo" } })] }),
  C("Haute École Libre Mosane (HELMo)", { size: 26, b: true, color: DARK }),
  C("Campus Guillemins", { size: 24, after: 500 }),
  C("Technique d'apprentissage : la recherche documentaire", { size: 24 }),
  C("Professeure : Géraldine Senterre", { size: 22, after: 500 }),
  C("Le marché de la nourriture pour chats", { b: true, size: 44, color: DARK, after: 0 }),
  C("en Belgique en 2026", { b: true, size: 44, color: DARK, after: 160 }),
  C("Recherche documentaire : préparer la recherche, la réaliser et justifier ses sources", { size: 24, i: true, after: 700 }),
  table([3000, 4200], null, [
    [[{ t: "Nom", b: true }], "Tahraoui"],
    [[{ t: "Prénom", b: true }], "Reda"],
    [[{ t: "Classe", b: true }], "ML8"],
    [[{ t: "Cursus", b: true }], "Bachelier en marketing, bloc 1"],
    [[{ t: "Campus", b: true }], "Guillemins"],
    [[{ t: "Année académique", b: true }], "2026-2027"],
    [[{ t: "Session", b: true }], "Session de janvier 2027"],
  ], { size: 22, firstColFill: true }),
];

// =====================================================================
// INTRODUCTION ET DÉCLARATION D'UTILISATION DE L'IA (page à part)
// =====================================================================
const intro = [
  pageBreak(),
  H1("Introduction"),
  P("Ce rapport présente la recherche documentaire que j'ai menée sur le marché de la nourriture pour chats en Belgique en 2026. Il ne répond pas à la question de recherche et il n'analyse pas le marché : il montre comment j'ai cherché et pourquoi je peux faire confiance à mes sources. La partie 1 prépare la recherche, la partie 2 la réalise et justifie les 5 sources retenues."),
  H2("Déclaration d'utilisation de l'intelligence artificielle"),
  P("J'ai utilisé ", { t: "Claude", b: true }, " (Anthropic, modèle Opus 5.5, version payante), dans l'application Claude Code, le 15 décembre 2026, aux étapes suivantes :"),
  BUL({ t: "Choix du sujet (partie 1). ", b: true }, "Je n'avais pas de sujet. J'ai demandé une idée « simple, par rapport aux animaux » : Claude a proposé la nourriture pour chats et je l'ai choisie. Je lui ai ensuite demandé si ce produit n'était pas trop compliqué à cause des règles ; après sa réponse, j'ai gardé le sujet."),
  BUL({ t: "Recherche des sources (partie 2). ", b: true }, "Claude a lancé les recherches dans mon propre navigateur, connecté à mes accès HELMo (Passport, Statista, Belga Press, LSA), et sur les sites officiels, avec les mots-clés du tableau 2. Il a ouvert et lu les documents complets, relevé les auteurs, les dates et les méthodes, et réalisé les captures des annexes 1 à 5."),
  BUL({ t: "Vérification. ", b: true }, "J'ai exigé de ne garder que des sources sûres à 100 %, lues en entier. J'ai ensuite demandé de vérifier, source par source, que chaque information se trouve mot pour mot dans le document d'origine et que les auteurs sont exacts. Écartés : Statista (pas d'accès, document non lu), une page de l'AFSCA (trop générale), l'indice des prix de Statbel (catégorie qui mêle nourriture et accessoires), une page de la Wallonie (une seule Région) et les résultats de Belga Press et de LSA (voir partie 2). L'article de la source 5 n'a été gardé qu'après la lecture de son texte complet, en libre accès."),
  BUL({ t: "Rédaction. ", b: true }, "Claude a rédigé le texte de ce rapport, y compris la liste du brainstorming, la carte mentale et les tableaux, à partir des consignes, des slides du cours et de mes demandes (Anthropic, 2026). Il n'est jamais cité comme source d'information : chaque information vient d'une source présentée en annexe."),
  P("Avant de déposer ce travail, j'ai ouvert et relu moi-même les 5 sources (annexes 1 à 5) et vérifié chaque référence de la bibliographie. Les prompts utilisés, tels que je les ai écrits, figurent en annexes 6 à 9."),
];

// =====================================================================
// PARTIE 1
// =====================================================================
const partie1 = [
  pageBreak(),
  H1("Partie 1 : Préparer la recherche"),
  H2("1. Délimiter le travail"),
  H3("a. Nature du travail"),
  P("Je prépare une recherche documentaire sur le thème du marché de la nourriture pour chats en Belgique en 2026, afin de réunir 5 sources de qualité pour une future analyse macro et micro externe de ce marché, dans le cadre du cours de technique d'apprentissage (Bac 1 Marketing)."),
  P("Les consignes demandent un rapport de 7 pages au maximum qui prépare la recherche, la réalise, justifie 5 sources avec un tableau de 7 critères et les référence selon les normes APA 7. L'objectif est de répondre à la question « Comment ai-je cherché, et pourquoi puis-je faire confiance à mes sources ? » : je ne réponds pas à la question de recherche, je ne résume pas les sources et je n'analyse pas le marché."),
  H3("b. Choix du sujet"),
  P("J'ai choisi un bien : la nourriture pour chats vendue en Belgique. C'est un produit de consommation courante, acheté souvent par de nombreux ménages, que je peux aussi observer moi-même en magasin. Il se prête bien à une étude de marché : le marché est suivi par une base de l'école (Passport), par la statistique publique belge et par une fédération professionnelle, et il est encadré par des règles européennes et belges. Je pouvais donc espérer des sources variées et vérifiables."),

  H2("2. Définir le sujet"),
  H3("a. Définitions"),
  Pk("Le règlement européen qui encadre la vente des aliments pour animaux en Belgique donne les définitions suivantes :"),
  BUL("« “animal familier”, un animal non producteur de denrées alimentaires appartenant à une espèce qui est nourrie, élevée ou détenue, mais qui, normalement, n'est pas utilisée pour la consommation humaine dans la Communauté » (Union européenne, 2009, art. 3) ;"),
  BUL("« “aliment complet pour animaux”, un aliment composé pour animaux qui, en raison de sa composition, suffit à assurer une ration journalière » (Union européenne, 2009, art. 3) ;"),
  BUL("« “aliment complémentaire pour animaux”, un aliment composé pour animaux qui a une teneur élevée en certaines substances mais qui, en raison de sa composition, n'assure la ration journalière que s'il est associé à d'autres aliments pour animaux » (Union européenne, 2009, art. 3)."),
  P({ t: "Ma définition. ", b: true }, "Dans ce travail, la nourriture pour chats désigne les aliments complets et complémentaires destinés aux chats, animaux familiers au sens du règlement, vendus aux ménages en Belgique."),
  table([4819, 4819], ["C'est", "Ce n'est pas"], [
    ["Les aliments complets et complémentaires pour chats : humides, secs, friandises, aliments diététiques", "La nourriture pour chiens ou pour d'autres animaux, les accessoires, la litière, les médicaments"],
    ["La vente aux ménages : supermarchés, animaleries, vétérinaires, vente en ligne", "La fabrication, les matières premières, l'exportation"],
    ["La Belgique et ses trois Régions", "Un autre pays, sauf une règle ou une donnée européenne qui inclut la Belgique"],
    ["Les données récentes (2024 à 2026) et les prévisions, présentées comme des prévisions", "L'histoire du marché, des conseils de nutrition aux propriétaires de chats"],
  ]),
  caption("Tableau 1. Les limites du sujet"),
  H3("b. Brainstorming"),
  Pk("Question de départ : « À quoi te fait penser la nourriture pour chats en Belgique ? ». Liste brute, sans tri :"),
  box(["croquettes · pâtée · sachets fraîcheur · boîtes · friandises · lait pour chats · bio · sans céréales · premium · chaton · senior · chat stérilisé · chat d'intérieur · poids · obésité · santé · vétérinaire · aliment diététique · étiquette · ingrédients · protéines · ration journalière · Whiskas · Felix · Sheba · Gourmet · Royal Canin · Hill's · Purina · Mars · Nestlé · marque de distributeur · Delhaize · Colruyt · Carrefour · Aldi · Lidl · Tom&Co · Maxi Zoo · Zooplus · vente en ligne · prix · promotions · inflation · budget des ménages · nombre de chats · refuges · adoption · stérilisation obligatoire · Wallonie · Flandre · Bruxelles · règles européennes · AFSCA · SPF Santé publique · emballage · recyclage · tendances · 2026"], { size: 20 }),
  H3("c. Carte mentale"),
  Pk("Je range les idées du brainstorming autour des six questions QQOQCP : quoi, qui, où, quand, comment, pourquoi."),
  imgPara(MINDMAP, 525, null, "Carte mentale QQOQCP du sujet"),
  caption("Figure 1. Carte mentale du sujet (méthode QQOQCP)"),

  H2("3. Formuler une question de recherche"),
  H3("a. La question de recherche"),
  box([{ t: "En quoi consiste le marché de la nourriture pour chats en Belgique en 2026, en vue d'évaluer la faisabilité du lancement d'une nouvelle gamme d'aliments pour chats par une PME belge active dans le secteur des produits pour animaux ?", b: true }], { keepNext: true }),
  P("Elle suit le modèle du cours : une seule phrase, claire et sans jugement, qui relie au moins deux variables (le marché belge en 2026 et la faisabilité d'un lancement). Je n'y réponds pas dans ce rapport."),
  H3("b. Tableau des concepts et des mots-clés"),
  table([1500, 2338, 2100, 1900, 1800], ["", "Concept 1 : nourriture pour chats", "Concept 2 : marché", "Concept 3 : Belgique", "Concept 4 : 2026"], [
    [[{ t: "Synonymes", b: true }], "aliment* pour chat* · croquettes · pâtée · « aliments pour animaux familiers »", "ventes · consommation · dépenses · distribution · parts de marché", "belge* · Wallonie · Flandre · Bruxelles", "2025 · 2024 · tendances · prévisions"],
    [[{ t: "Anglais", b: true }], "« cat food » · « pet food » · petfood", "market · sales · « market size » · expenditure", "Belgium · Belgian", "trends · forecast"],
    [[{ t: "Néerlandais", b: true }], "kattenvoer · « voeding voor katten »", "markt · verkoop · uitgaven", "België · Belg*", "trends · prognose"],
  ], { firstColFill: true }),
  caption("Tableau 2. Concepts et mots-clés"),
  P("Équation de recherche type : (« cat food » OU « pet food ») ET Belgi* ET (market OU sales). Le OU relie les synonymes d'un même concept, le ET relie les concepts ; l'astérisque tronque le mot et les guillemets imposent l'expression exacte."),
];

// =====================================================================
// PARTIE 2
// =====================================================================
const S1 = "Euromonitor International, 2026";
const partie2 = [
  pageBreak(),
  H1("Partie 2 : Réaliser la recherche documentaire"),
  H2("1. Les types de sources visés"),
  P("Le cours distingue les sources primaires, qui créent l'information, les sources secondaires, qui la reprennent ou l'expliquent, et les sources tertiaires, qui aident à repérer les documents. Pour couvrir l'analyse macro (environnement économique, démographique et légal) et micro externe (offre, concurrence, distribution, demande), je vise cinq catégories : une étude de marché d'une base de l'école, une statistique publique, une étude de fédération professionnelle, un document d'une autorité publique et un article scientifique évalué par les pairs. Les bases de données et les moteurs de recherche me servent d'outils tertiaires."),
  H2("2. Lancer la recherche : outils et mots-clés"),
  table([1650, 3350, 1900, 2738], ["Outil", "Mots-clés ou chemin", "Pourquoi cet outil", "Résultat"], [
    ["Passport (base de l'école)", "cat food Belgium", "Études de marché par pays", "« Cat Food in Belgium » : source 1"],
    ["Statista (base de l'école)", "cat food belgium", "Chiffres de marché", "Pas d'accès : rien lu, rien retenu"],
    ["Belga Press (base de l'école)", "« nourriture pour chats » ; kattenvoer ; petfood Belgique", "Presse belge en français et en néerlandais", "295, 1 et 6 résultats, aucun sur le marché"],
    ["LSA (base de l'école)", "petfood", "Presse de la distribution", "414 résultats sur le marché français : écarté"],
    ["Statbel", "Thèmes > Ménages > Budget des ménages", "Statistique officielle belge", "Enquête 2024 : source 2 ; indice des prix écarté"],
    ["FEDIAF", "About > Statistics", "Données des fabricants par pays", "Rapport 2026 : source 3"],
    ["Google", "site:health.belgium.be aliments pour animaux familiers étiquetage ; site:favv-afsca.be aliments pour animaux de compagnie", "Sites des autorités belges", "FAQ du SPF : source 4 ; page de l'AFSCA trop générale, écartée"],
    ["Google Scholar", "cat owners Belgium feeding pet food survey (depuis 2022), puis le titre exact entre guillemets", "Articles scientifiques", "Menniti et al. : source 5, texte complet sur PubMed Central"],
    ["EUR-Lex", "767/2009", "Texte officiel de la loi", "Définitions de la partie 1"],
  ]),
  caption("Tableau 3. Outils, mots-clés et résultats (recherche du 15 décembre 2026)"),
  P({ t: "Bruit et silence. ", b: true }, "Dans Belga Press, la recherche donnait le même nombre de résultats avec ou sans guillemets, surtout des articles sur des refuges : c'est du bruit, comme les études d'autres pays dans Google Scholar. « Kattenvoer » ne donnait qu'un article hors sujet et Statista n'était pas accessible : c'est du silence. Pour réduire le bruit, j'ai ajouté le concept « Belgique » et limité les dates. J'ai aussi écarté une page de la Wallonie sur la stérilisation des chats, qui ne concerne qu'une Région."),
  H2("3. Le portefeuille de lectures"),
  table([450, 4250, 2700, 2238], ["N°", "Source", "Catégorie", "Analyse"], [
    ["1", "Euromonitor International (2026), Cat food in Belgium", "Étude de marché ; secondaire", "Micro externe : offre, concurrence"],
    ["2", "Statbel (2025), enquête sur le budget des ménages", "Statistique publique ; primaire", "Macro (ménages) et demande"],
    ["3", "FEDIAF (2026), Annual report 2026", "Fédération professionnelle ; secondaire", "Demande, repère européen"],
    ["4", "SPF Santé publique (2026), FAQ sur le règlement 767/2009", "Autorité publique ; secondaire", "Macro : environnement légal"],
    ["5", "Menniti et al. (2026), Veterinary Record", "Article scientifique ; primaire", "Micro externe : offre en rayon"],
  ]),
  caption("Tableau 4. Les 5 sources retenues"),
  H2("4. Justifier la qualité des sources"),
  P("Chaque tableau applique les 7 critères du cours ; « moyen » signale un point à surveiller. La cote finale est sur 10."),
];

const JW = [1400, 5338, 2900];
const JH = ["Critère", "Ce que j'ai vérifié sur la source", "Mon appréciation"];
function justif(num, titleParts, rows, cote, limite, amelioration) {
  return [
    H3(...titleParts),
    table(JW, JH, rows.map(([c, v, a]) => [[{ t: c, b: true }], v, a]), { firstColFill: true }),
    new Paragraph({ alignment: AlignmentType.LEFT, spacing: { before: 60, after: 140 }, keepLines: true,
      children: runs([{ t: "Cote finale : " + cote + "/10. ", b: true, color: DARK }, { t: "Limite : ", b: true }, limite, { t: " Amélioration : ", b: true }, amelioration]) }),
  ];
}

const justifs = [
  ...justif(1, ["Tableau 5. Source 1 : ", { t: "Cat food in Belgium", i: true }, ` (${S1})`], [
    ["Fiabilité", "Bureau d'études de marché privé et indépendant, actif depuis plus de 50 ans dans plus de 100 pays ; rapport lu dans Passport, base de l'école.", "Bon : éditeur spécialisé et reconnu."],
    ["Crédibilité de l'auteur", "Aucun analyste nommé : l'auteur est l'organisation. Le rapport dit être rédigé avec l'aide de l'IA, puis relu par ses experts.", "Moyen : auteur individuel inconnu."],
    ["Validité", "Méthode non détaillée dans le rapport ; décrite en termes généraux sur le site de l'éditeur (sources multiples, entretiens avec la profession).", "Moyen : méthode connue dans ses grandes lignes."],
    ["Objectivité", "Rapport vendu aux entreprises et aux écoles ; Euromonitor ne vend pas de nourriture pour chats.", "Bon : pas d'intérêt lié au produit."],
    ["Exactitude", "Deux constats (le poids de l'humide, l'offre pour chats stérilisés) se retrouvent chez Menniti et al. (2026) ; les montants sont des estimations propres à Euromonitor.", "Moyen : recoupement partiel."],
    ["Actualité", "Mis en ligne le 15 juin 2026, données arrêtées le 27 avril 2026 ; l'année 2026 est une estimation.", "Bon : très récent."],
    ["Pertinence", "Seule source qui décrit tout le marché belge : taille, catégories, marques, entreprises, circuits de vente, prévisions.", "Bon : base de l'analyse micro externe."],
  ], 8, "aucun auteur nommé, chiffres 2026 estimés.", "confronter chaque chiffre clé à Statbel ou à la FEDIAF."),

  ...justif(2, ["Tableau 6. Source 2 : enquête sur le budget des ménages 2024 (Statbel, 2025)"], [
    ["Fiabilité", "Office belge de statistique (Direction générale Statistique du SPF Économie), qui suit le Code de bonnes pratiques de la statistique européenne.", "Bon : organisme public officiel."],
    ["Crédibilité de l'auteur", "Auteur institutionnel ; version belge de l'enquête européenne sur le budget des ménages (Eurostat), menée par des statisticiens publics.", "Bon : méthode européenne commune."],
    ["Validité", "Méthode publiée : 5 696 ménages interrogés, résultats extrapolés ; fichier Excel avec métadonnées. Mais la page dit « près de 5.500 ménages » et « tous les deux ans », le fichier « chaque année », et aucun taux de réponse n'est publié pour 2024.", "Bon, avec réserves : petites incohérences."],
    ["Objectivité", "Information publique, sans publicité ni intérêt commercial.", "Bon : neutre."],
    ["Exactitude", "Valeurs retrouvées à l'identique dans le fichier officiel. La part des ménages qui ont un chat diffère de celle de la FEDIAF (2026), qui suit une autre méthode.", "Bon : vérifiable ; écart à signaler."],
    ["Actualité", "Publié le 17 septembre 2025 ; données de 2024, l'enquête la plus récente.", "Moyen : données de deux ans."],
    ["Pertinence", "Part des ménages qui ont un chat, par Région, et dépense des ménages pour la nourriture et les médicaments pour chats.", "Bon : demande et analyse macro."],
  ], 9, "la dépense mêle nourriture et médicaments pour chats.", "isoler la nourriture avec Euromonitor et suivre la prochaine enquête."),

  ...justif(3, ["Tableau 7. Source 3 : ", { t: "Annual report 2026", i: true }, " (FEDIAF, 2026)"], [
    ["Fiabilité", "Fédération européenne des fabricants d'aliments pour animaux familiers : associations nationales (BEPEFA pour la Belgique) et, en direct, Nestlé Purina, Hill's, Mars Pet Care, WellPet et Affinity Petcare.", "Moyen : c'est l'organisation des fabricants."],
    ["Crédibilité de l'auteur", "Auteur collectif ; avant-propos de Rosa Carbonell, présidente. Données de 15 associations nationales, harmonisées par le cabinet Soulor Consulting.", "Moyen : professionnels du secteur, pas des chercheurs."],
    ["Validité", "Fournisseurs de données cités, mais ni méthode de calcul ni échantillon. Graphique de la page 35 sans légende (couleurs retrouvées pages 27 et 28).", "Pas bon : méthode peu expliquée."],
    ["Objectivité", "Rapport de représentation du secteur ; plusieurs membres sont des entreprises leaders du marché belge selon Euromonitor International (2026).", "Pas bon : intérêt commercial direct."],
    ["Exactitude", "Valeurs retrouvées dans le PDF, mais le site web et le PDF donnent des totaux européens différents ; écart avec Statbel (2025) sur les ménages qui ont un chat.", "Moyen : vérifiable, mais incohérent."],
    ["Actualité", "Publié en juin 2026 ; données de 2024.", "Moyen : données de deux ans."],
    ["Pertinence", "Nombre de chats en Belgique et part des ménages qui en ont un, comparables d'un pays européen à l'autre.", "Bon : seule source sur la population de chats."],
  ], 6, "source du secteur, méthode peu détaillée.", "toujours la présenter à côté de Statbel, en nommant la FEDIAF."),

  ...justif(4, ["Tableau 8. Source 4 : FAQ sur le règlement 767/2009 (SPF Santé publique, Sécurité de la Chaîne alimentaire et Environnement, 2026)"], [
    ["Fiabilité", "Service public fédéral belge : sa DG Animaux, Végétaux et Alimentation fixe les règles, l'AFSCA les contrôle. Document publié sur son site officiel.", "Bon : autorité compétente."],
    ["Crédibilité de l'auteur", "Aucune personne nommée : l'auteur est le SPF. Le nom dans les propriétés du PDF est celui du créateur du fichier, pas une signature.", "Bon : expertise de l'administration."],
    ["Validité", "Les réponses renvoient en marge aux articles du règlement ; j'ai lu les articles 3 et 13 sur EUR-Lex.", "Bon : sources indiquées et vérifiables."],
    ["Objectivité", "But : expliquer la loi aux entreprises ; aucun intérêt commercial.", "Bon : neutre."],
    ["Exactitude", "La règle sur les allégations correspond à l'article 13 du règlement (Union européenne, 2009). Dates discordantes : page du 6 mars 2026, document « avril 2026 », fichier de juin 2026.", "Bon : contenu conforme ; date à préciser."],
    ["Actualité", "Version d'avril 2026 ; règlement toujours en vigueur (version consolidée).", "Bon : à jour."],
    ["Pertinence", "Règles de vente : langues de l'étiquette selon la Région, numéro de contact gratuit, allégations à prouver.", "Bon : environnement légal (macro)."],
  ], 8, "document d'explication, qui ne remplace pas la loi ; dates incohérentes.", "vérifier chaque règle utilisée dans le règlement, sur EUR-Lex."),

  ...justif(5, ["Tableau 9. Source 5 : article de ", { t: "Veterinary Record", i: true }, " (Menniti et al., 2026)"], [
    ["Fiabilité", "Revue officielle de la British Veterinary Association (éditeur Wiley) ; évaluation par les pairs : reçu le 28 juillet 2025, accepté le 1er avril 2026.", "Bon : revue à comité de lecture."],
    ["Crédibilité de l'auteur", "Six vétérinaires et chercheurs ; autrice de correspondance : Myriam Hesta, professeure ordinaire de nutrition vétérinaire à l'Université de Gand (profil vérifié).", "Bon : expertise universitaire belge."],
    ["Validité", "Méthode détaillée : 13 magasins belges, 1 002 produits relevés, 918 analysés, tests statistiques. Date de collecte absente, faute de frappe dans le tableau 2.", "Bon : deux défauts mineurs."],
    ["Objectivité", "Aucun financement ; liens d'intérêts déclarés (Royal Canin, Dechra, honoraires de fabricants ; un auteur travaille aujourd'hui chez Hill's).", "Moyen : liens déclarés, mais réels."],
    ["Exactitude", "Valeurs retrouvées dans le texte complet (PubMed Central) ; l'offre décrite va dans le même sens qu'Euromonitor International (2026).", "Bon : vérifiable et recoupé."],
    ["Actualité", "Publié le 31 mai 2026 (vol. 199, n° 2) ; collecte antérieure à juillet 2025.", "Bon : récent."],
    ["Pertinence", "Seule source qui observe l'offre réelle en rayon en Belgique : fabricants, marques, types d'aliments, étiquettes.", "Bon : micro externe, observation indépendante."],
  ], 8, "porte sur les étiquettes, pas sur les ventes, dans 13 magasins seulement.", "compléter par des relevés de prix ou des données de ventes."),
];

// =====================================================================
// BIBLIOGRAPHIE (APA 7)
// =====================================================================
const ref = (...parts) => new Paragraph({
  spacing: { line: 480, before: 0, after: 0 },
  indent: { left: 720, hanging: 720 },
  children: runs(parts),
});
const biblio = [
  pageBreak(),
  new Paragraph({ alignment: AlignmentType.CENTER, spacing: { after: 240 }, children: [new TextRun({ text: "Bibliographie", bold: true, size: 28, font: FONT })] }),
  ref("Anthropic. (2026). ", { t: "Claude", i: true }, " [Grand modèle de langage]. https://claude.ai/"),
  ref("Euromonitor International. (2026, 15 juin). ", { t: "Cat food in Belgium", i: true }, " [Rapport]. Passport. ", { t: "https://www.portal.euromonitor.com/?U8nyd6oQZmcIk7iYejJjGR1ThY0c8hvV9IueAlb%2fcAr4t9v1F5NDAg%3d%3d", raw: true }),
  ref("FEDIAF. (2026). ", { t: "Annual report 2026", i: true }, ". https://europeanpetfood.org/wp-content/uploads/2026/06/FEDIAF_Annual-Report_2026_WEBv1.1.pdf"),
  ref("Menniti, M. F., Dewulf, A., Poblanno, F., Witzel-Rollins, A., Verbrugghe, A., & Hesta, M. (2026). An investigation of feeding instructions on cat food labels in Belgium and comparison with European industry energy intake recommendations. ", { t: "Veterinary Record, 199", i: true }, "(2), e87–e97. https://doi.org/10.1002/vetr.70802"),
  ref("SPF Santé publique, Sécurité de la Chaîne alimentaire et Environnement. (2026). ", { t: "Les questions fréquemment posées au sujet de la mise en application du règlement 767/2009 du 13 juillet 2009 concernant la mise sur le marché et l'utilisation des aliments pour animaux (avril 2026)", i: true }, ". https://www.health.belgium.be/fr/outils/faq-mise-marche-lutilisation-aliments-animaux"),
  ref("Statbel. (2025, 17 septembre). ", { t: "Le logement, premier poste de dépenses des Belges", i: true }, ". https://statbel.fgov.be/fr/themes/menages/budget-des-menages"),
  ref("Union européenne. (2009). ", { t: "Règlement (CE) n° 767/2009 du Parlement européen et du Conseil du 13 juillet 2009 concernant la mise sur le marché et l'utilisation des aliments pour animaux", i: true }, ". EUR-Lex. https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX%3A02009R0767-20181226"),
];

// =====================================================================
// ANNEXES
// =====================================================================
const A = (f) => path.join(ANX, f);
const annexTitle = (t) => new Paragraph({ heading: HeadingLevel.HEADING_2, children: runs([t]) });
const annexTitleBreak = (t) => new Paragraph({ heading: HeadingLevel.HEADING_2, pageBreakBefore: true, children: runs([t]) });
const annexRef = (...parts) => new Paragraph({ spacing: { after: 120 }, children: runs(parts, 20) });

const annexes = [
  pageBreak(),
  H1("Annexes"),
  annexTitle("Annexe 1. Source 1 : Euromonitor International (2026)"),
  annexRef({ t: "Cat food in Belgium", i: true }, ", rapport consulté dans Passport le 15 décembre 2026. Capture de la première page du rapport, qui est trop long pour être reproduit en entier."),
  imgPara(A("annexe-1-euromonitor-cat-food-in-belgium.png"), PX, null, "Annexe 1"),

  annexTitleBreak("Annexe 2. Source 2 : Statbel (2025)"),
  annexRef("Page « Budget des ménages » de Statbel, consultée le 15 décembre 2026 : publication du 17 septembre 2025 (en haut) et tableau de la possession d'animaux par Région (en bas)."),
  imgPara(A("annexe-2a-statbel-budget-des-menages-2024.png"), PX, null, "Annexe 2a"),
  caption("Annexe 2a. Publication du 17 septembre 2025"),
  imgPara(A("annexe-2b-statbel-possession-chat-2024.png"), PX, null, "Annexe 2b"),
  caption("Annexe 2b. Possession d'un chat ou d'un chien par Région, 2024"),

  annexTitleBreak("Annexe 3. Source 3 : FEDIAF (2026)"),
  annexRef({ t: "Annual report 2026", i: true }, ", PDF officiel : couverture, population de chats par pays (p. 28) et part des ménages qui ont un chien ou un chat (p. 35)."),
  imageGrid([
    [[A("annexe-3a-fediaf-annual-report-2026-couverture.png"), "Annexe 3a. Couverture", 400]],
    [[A("annexe-3b-fediaf-population-chats-2024.png"), "Annexe 3b. Population de chats (p. 28)", 400]],
  ], 300),
  imgPara(A("annexe-3c-fediaf-menages-chien-chat-2024.png"), 300, 400, "Annexe 3c"),
  caption("Annexe 3c. Ménages avec un chien ou un chat (p. 35)"),

  annexTitleBreak("Annexe 4. Source 4 : SPF Santé publique, Sécurité de la Chaîne alimentaire et Environnement (2026)"),
  annexRef("Page de téléchargement de la FAQ sur le site du SPF et pages 1, 6 et 7 du PDF (titre, numéro de contact et langues, allégations)."),
  imageGrid([
    [[A("annexe-4-spf-sante-page-faq.png"), "Annexe 4. Page du SPF", 400]],
    [[A("annexe-4a-spf-sante-faq-r767-2009-p1.png"), "Annexe 4a. FAQ, page 1", 400]],
  ], 300),
  imageGrid([
    [[A("annexe-4b-spf-sante-faq-r767-2009-p6.png"), "Annexe 4b. FAQ, page 6", 400]],
    [[A("annexe-4c-spf-sante-faq-r767-2009-p7.png"), "Annexe 4c. FAQ, page 7", 400]],
  ], 300),

  annexTitleBreak("Annexe 5. Source 5 : Menniti et al. (2026)"),
  annexRef("Page de l'article chez l'éditeur (Wiley) et texte complet en libre accès sur PubMed Central : début de l'article, méthodes, résultats."),
  imageGrid([
    [[A("annexe-5a-veterinary-record-2026-page-editeur.png"), "Annexe 5a. Page de l'éditeur", 790]],
    [[A("annexe-5b-pmc-texte-complet-debut.png"), "Annexe 5b. Texte complet, début", 250],
     [A("annexe-5c-pmc-methodes.png"), "Annexe 5c. Méthodes", 250],
     [A("annexe-5d-pmc-resultats.png"), "Annexe 5d. Résultats", 250]],
  ], 300),
];

// ---------- prompts (annexes 6 à 9), tels qu'écrits ----------
const PW = [500, 1400, 7738];
const promptTable = (rows) => table(PW, ["N°", "15 déc. 2026", "Prompt, tel que je l'ai écrit"],
  rows.map(([n, h, txt, pj]) => [n, h, pj ? [{ t: txt, raw: true }, { t: "  [" + pj + "]", i: true }] : [{ t: txt, raw: true }]]));

const prompts = [
  annexTitleBreak("Annexe 6. Prompts : choix du sujet et envoi des consignes"),
  annexRef("Prompts écrits à Claude (Anthropic, 2026), sans correction. Les pièces jointes sont indiquées entre crochets."),
  promptTable([
    ["1", "22 h 48", "tu sais exactement les devbori squer j'ai a rendre ?"],
    ["2", "22 h 52", "noj tu as bien riason sur plsuieur point on va s'attasué au devoir en recherche d'info regarde le consigne et dismoi nt abeosind e squoi stp"],
    ["3", "22 h 54", "je n'es pazs chois le sijet tu nas pas une idée ?"],
    ["4", "22 h 55", "un truc simple genre par rapoort au animaux"],
    ["5", "22 h 56", "oui la nouriture pour chat me va tu n'a as toute les consigne du cour ? selon moi si en plus des note que j'ai prise ?"],
    ["6", "23 h 02", "il te maqnue jsute ça ?", "pièces jointes : slides de la séance 5 (PDF) et capture d'écran de la page du cours sur Learn"],
    ["7", "23 h 03", "voila", "pièces jointes : consignes du travail, slides de la séance 6 et slides des séances 7-8 (PDF)"],
  ]),
  new Paragraph({ spacing: { after: 200 }, children: [] }),
  annexTitle("Annexe 7. Prompts : recherche des sources"),
  promptTable([
    ["8", "23 h 07", "pour l'intantn recherhce els 5 soruce 100 pourcent fiable tien \"PLAYWRIGHT_MCP_EXTENSION_TOKEN=[jeton de connexion personnel masqué]\""],
    ["9", "23 h 23", "ne emt pzds une source qui n'est pa ssur a 100 pourcent ok ?"],
  ]),
  new Paragraph({ spacing: { after: 200 }, children: [] }),
  annexTitle("Annexe 8. Prompts : avis sur le sujet et vérification des sources"),
  promptTable([
    ["10", "23 h 27", "jsp si c le meuulleur eproduit enft c cahud y'a pa sun rpoduit mloin compliqué, genre par ce que j'ia l'impression qe ce prod y'a trop de relgment ect ect dis moi ce que t'en pense"],
    ["11", "23 h 29", "ok regard ebien si c'est 5 source valkide comment la prod valide c'est source donc regarde si les source raconte bien apriel que tu ecrit que l'ia n'a rien modiufiu\"é.? veirife bien  aussi les auteur ect ect"],
  ]),
  new Paragraph({ spacing: { after: 200 }, children: [] }),
  annexTitle("Annexe 9. Prompt : rédaction du rapport"),
  promptTable([
    ["12", "23 h 37", "ok parfait passe a la suite et suis exactement les consigne ilf aut que ce slit parfaitement fais comme la prod le demande"],
  ]),
];

// =====================================================================
const footer = new Footer({ children: [new Paragraph({ alignment: AlignmentType.CENTER, children: [
  new TextRun({ text: "Reda Tahraoui · ML8 · Recherche documentaire · page ", size: 17, color: "777777", font: FONT }),
  new TextRun({ children: [PageNumber.CURRENT], size: 17, color: "777777", font: FONT }),
] })] });

const doc = new Document({
  creator: "Reda Tahraoui",
  title: "Recherche documentaire : la nourriture pour chats en Belgique en 2026",
  styles: {
    default: { document: { run: { font: FONT, size: 22 }, paragraph: { spacing: { after: 100, line: 259 } } } },
    paragraphStyles: [
      { id: "Heading1", name: "Heading 1", basedOn: "Normal", next: "Normal", quickFormat: true,
        run: { font: FONT, size: 30, bold: true, color: DARK }, paragraph: { spacing: { before: 120, after: 120 }, keepNext: true, outlineLevel: 0 } },
      { id: "Heading2", name: "Heading 2", basedOn: "Normal", next: "Normal", quickFormat: true,
        run: { font: FONT, size: 25, bold: true, color: DARK }, paragraph: { spacing: { before: 180, after: 80 }, keepNext: true, outlineLevel: 1 } },
      { id: "Heading3", name: "Heading 3", basedOn: "Normal", next: "Normal", quickFormat: true,
        run: { font: FONT, size: 22, bold: true, color: ORANGE }, paragraph: { spacing: { before: 120, after: 60 }, keepNext: true, outlineLevel: 2 } },
    ],
  },
  numbering: { config: [{ reference: "puces", levels: [{ level: 0, format: LevelFormat.BULLET, text: "•", alignment: AlignmentType.LEFT,
    style: { paragraph: { indent: { left: 400, hanging: 260 } } } }] }] },
  sections: [{
    properties: { titlePage: true, page: { margin: { top: 1134, bottom: 1134, left: 1134, right: 1134 } } },
    footers: { default: footer, first: new Footer({ children: [new Paragraph({ children: [] })] }) },
    children: [...cover, ...intro, ...partie1, ...partie2, ...justifs, ...biblio, ...annexes, ...prompts],
  }],
});

Packer.toBuffer(doc).then((buf) => { fs.writeFileSync(OUT, buf); console.log("écrit", OUT, buf.length); });
