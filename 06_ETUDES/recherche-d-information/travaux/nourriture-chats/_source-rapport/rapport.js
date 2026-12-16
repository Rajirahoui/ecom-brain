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
// DÉCLARATION D'UTILISATION DE L'IA (introduction, page à part)
// =====================================================================
const intro = [
  pageBreak(),
  H1("Déclaration d'utilisation de l'intelligence artificielle"),
  P("J'ai utilisé ", { t: "Claude", b: true }, " (Anthropic, 2026), modèle Opus 5.5, version payante, dans l'application Claude Code, les 15 et 16 décembre 2026, aux étapes suivantes :"),
  BUL({ t: "Choix du sujet (partie 1). ", b: true }, "Je n'avais pas de sujet. J'ai demandé une idée simple, liée aux animaux : Claude a proposé la nourriture pour chats et je l'ai choisie. Je lui ai ensuite demandé si ce produit n'était pas trop compliqué à cause des règles ; après sa réponse, j'ai gardé le sujet."),
  BUL({ t: "Recherche des sources (partie 2). ", b: true }, "Claude a cherché et trouvé les sources, dans les bases de l'école (Passport, Statista, Belga Press, LSA) et sur les sites officiels, avec les mots-clés des tableaux 2 et 3. Il a lu les documents complets, relevé les auteurs, les dates et les méthodes, et réalisé les captures des annexes 1 à 5."),
  BUL({ t: "Vérification. ", b: true }, "J'ai exigé de ne garder que des sources sûres à 100 %. J'ai ensuite demandé de vérifier, source par source, que chaque information se trouve mot pour mot dans le document d'origine et que les auteurs sont exacts. Écartés : Statista (pas d'accès, document non lu), une page de l'AFSCA (trop générale), une page de la Wallonie (une seule Région) et les résultats de Belga Press et de LSA (voir partie 2). L'indice des prix de Statbel sert seulement à contrôler la source 3. L'article de la source 5 n'a été gardé qu'après la lecture de son texte complet, en libre accès."),
  BUL({ t: "Remplacement de la source 3. ", b: true }, "Le rapport de la FEDIAF, d'abord retenu, n'obtenait que 6/10 : c'est la fédération des fabricants. J'ai demandé une source cotée 8 au moins ; Claude a proposé l'indice des prix d'Eurostat, l'a vérifié et a fait les captures de l'annexe 3."),
  BUL({ t: "Rédaction. ", b: true }, "Claude a rédigé le texte de ce rapport, y compris la liste du brainstorming, la carte mentale et les tableaux, à partir des consignes, des slides du cours et de mes demandes. Il n'est jamais cité comme source d'information : les informations viennent des documents lus, cités dans le texte et dans la bibliographie."),
  BUL({ t: "Contrôle final (16 décembre). ", b: true }, "J'ai demandé à Claude de rédiger quatre prompts de contrôle à partir des modèles du cours, puis je les lui ai envoyés (annexe 11). Claude a relu les consignes et les slides, rouvert les 5 sources, vérifié la bibliographie et corrigé le rapport : appréciations et cotes des tableaux justificatifs, références, longueur de la partie 2."),
  P("Avant de déposer ce travail, j'ai ouvert et relu moi-même les 5 sources (annexes 1 à 5) et vérifié chaque référence de la bibliographie. Les prompts figurent en annexes 6 à 11 : les prompts 1 à 14 tels que je les ai écrits, les prompts 15 à 18 tels que je les ai envoyés."),
];

// =====================================================================
// PARTIE 1
// =====================================================================
const partie1 = [
  pageBreak(),
  H1("Partie 1 : Préparer la recherche"),
  H2("1. Délimiter le travail"),
  H3("a. Nature du travail"),
  P("Je prépare une recherche documentaire sur le thème du marché de la nourriture pour chats en Belgique en 2026, afin de réunir 5 sources de qualité pour une future analyse macro et micro externe de ce marché, dans le cadre du cours de Technique d'apprentissage (Bac 1 Marketing)."),
  P("Les consignes demandent un rapport de 7 pages au maximum qui prépare la recherche, la réalise, justifie 5 sources avec un tableau de 7 critères et les référence selon les normes APA 7. L'objectif est de répondre à la question « Comment ai-je cherché, et pourquoi puis-je faire confiance à mes sources ? » : je ne réponds pas à la question de recherche, je ne résume pas les sources et je n'analyse pas le marché."),
  H3("b. Choix du sujet"),
  P("J'ai choisi un bien : la nourriture pour chats vendue en Belgique, un produit que je peux observer moi-même en magasin. Il se prête bien à une étude de marché : le marché est suivi par une base de l'école (Passport) et par la statistique publique belge et européenne, et il est encadré par des règles européennes et belges. Je pouvais donc espérer des sources variées et vérifiables."),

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
  P("Le cours distingue les sources primaires (elles créent l'information), secondaires (elles la reprennent) et tertiaires (elles aident à les trouver). Pour l'analyse macro et micro externe, je vise cinq catégories : une étude de marché d'une base de l'école, une statistique publique belge, une statistique publique européenne, un document d'une autorité publique et un article scientifique évalué par les pairs."),
  H2("2. Lancer la recherche : outils et mots-clés"),
  table([1550, 3600, 1750, 2738], ["Outil", "Mots-clés ou chemin", "Pourquoi cet outil", "Résultat"], [
    ["Passport (base de l'école)", "cat food Belgium", "Études de marché par pays", [{ t: "Cat food in Belgium", i: true }, " : source 1"]],
    ["Statista (base de l'école)", "cat food belgium", "Chiffres de marché", "Pas d'accès : rien lu, rien retenu"],
    ["Belga Press (base de l'école)", "« nourriture pour chats » ; kattenvoer ; petfood Belgique", "Presse belge bilingue", "295, 1 et 6 résultats, aucun sur le marché"],
    ["LSA (base de l'école)", "petfood", "Presse de la distribution", "414 résultats sur le marché français : écarté"],
    ["Statbel", "Thèmes > Ménages > Budget des ménages", "Statistique officielle belge", "Enquête 2024 : source 2 ; indice des prix : contrôle de la source 3"],
    ["FEDIAF", "About > Statistics", "Données des fabricants par pays", "Rapport 2026 lu, écarté : fédération des fabricants (6/10)"],
    ["Eurostat (base de données)", "Prix > IPCH ; Belgique ; produits pour animaux de compagnie", "Statistique officielle européenne", "Série prc_hicp_minr : source 3"],
    ["Google", "site:health.belgium.be aliments pour animaux familiers étiquetage ; site:favv-afsca.be aliments pour animaux de compagnie", "Sites des autorités belges", "FAQ du SPF : source 4 ; page de l'AFSCA trop générale, écartée"],
    ["Google Scholar", "cat owners Belgium feeding pet food survey (depuis 2022) ; puis le titre exact", "Articles scientifiques", "Menniti et al. : source 5, texte complet sur PubMed Central"],
    ["EUR-Lex", "767/2009", "Texte de la loi", "Définitions de la partie 1"],
  ]),
  caption("Tableau 3. Outils, mots-clés et résultats (recherches des 15 et 16 décembre 2026)"),
  P({ t: "Bruit et silence. ", b: true }, "Belga Press donnait surtout des articles sur des refuges, avec ou sans guillemets, et Google Scholar des études d'autres pays : c'est du bruit, réduit par le concept « Belgique » et une limite de dates. « Kattenvoer » ne donnait qu'un article hors sujet et Statista restait fermé : c'est du silence."),
  H2("3. Le portefeuille de lectures"),
  table([400, 4700, 2300, 2238], ["N°", "Source", "Catégorie", "Analyse"], [
    ["1", ["Euromonitor International (2026), ", { t: "Cat food in Belgium", i: true }], "Étude de marché ; secondaire", "Micro externe : offre, concurrence"],
    ["2", "Statbel (2025), enquête sur le budget des ménages", "Statistique publique ; primaire", "Macro (ménages) et demande"],
    ["3", "Eurostat (2026), indice des prix à la consommation harmonisé", "Statistique publique ; secondaire", "Macro : prix des produits pour animaux"],
    ["4", "SPF Santé publique, Sécurité de la Chaîne alimentaire et Environnement (2026), FAQ sur le règlement 767/2009", "Autorité publique ; secondaire", "Macro : environnement légal"],
    ["5", ["Menniti et al. (2026), article de ", { t: "Veterinary Record", i: true }], "Article scientifique ; primaire", "Micro externe : offre en rayon"],
  ]),
  caption("Tableau 4. Les 5 sources retenues"),
  H2("4. Justifier la qualité des sources"),
  P("Chaque tableau applique les 7 critères du cours : « Bon », « Bon, mais » (rempli avec une réserve) ou « Non ». La cote finale sur 10 tient compte du nombre et du poids des réserves."),
];

const JW = [1350, 5088, 3200];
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
    ["Fiabilité", "Bureau d'études privé et indépendant, actif depuis plus de 50 ans dans plus de 100 pays ; rapport lu dans Passport.", "Bon : éditeur spécialisé et reconnu, choisi par l'école."],
    ["Crédibilité de l'auteur", "Aucun analyste nommé : l'auteur est l'organisation. Rapport rédigé avec l'aide de l'IA, puis relu par ses experts.", "Bon, mais : auteur non nommé ; texte en partie écrit par une IA."],
    ["Validité", "Méthode non détaillée dans le rapport, seulement sur le site (sources multiples, entretiens avec la profession).", "Bon, mais partiel : méthode connue seulement dans ses grandes lignes."],
    ["Objectivité", "Rapport vendu aux entreprises et aux écoles ; Euromonitor ne vend pas de nourriture pour chats.", "Bon : rien à vendre sur ce marché, pas d'intérêt à favoriser une marque."],
    ["Exactitude", "Une partie de l'offre décrite se retrouve chez Menniti et al. (2026) ; les montants sont des estimations d'Euromonitor.", "Bon, mais partiel : l'offre se recoupe, les montants non."],
    ["Actualité", "Mis en ligne le 15 juin 2026, données arrêtées le 27 avril 2026 ; l'année 2026 est une estimation.", "Bon : rapport de cette année, données du printemps 2026."],
    ["Pertinence", "Seule source sur tout le marché belge : taille, catégories, marques, entreprises, circuits de vente, prévisions.", "Bon : base de l'analyse micro externe (offre, concurrence, distribution)."],
  ], 8, "aucun auteur nommé ; montants estimés par Euromonitor seul.", "confronter les chiffres clés aux statistiques publiques (Statbel, Eurostat)."),

  ...justif(2, ["Tableau 6. Source 2 : enquête sur le budget des ménages 2024 (Statbel, 2025)"], [
    ["Fiabilité", "Office belge de statistique (SPF Économie), qui suit le Code de bonnes pratiques de la statistique européenne.", "Bon : organisme public officiel, sans intérêt commercial."],
    ["Crédibilité de l'auteur", "Auteur institutionnel ; version belge de l'enquête européenne sur le budget des ménages.", "Bon : statisticiens publics, méthode européenne commune."],
    ["Validité", "5 696 ménages, résultats extrapolés. Page : « près de 5.500 ménages », « tous les deux ans » ; fichier : « chaque année ».", "Bon, mais : méthode publiée, avec de petites incohérences."],
    ["Objectivité", "Information publique, sans publicité ni intérêt commercial.", "Bon : il informe, sans rien vendre."],
    ["Exactitude", "Valeurs identiques dans le fichier officiel de Statbel.", "Bon : chaque valeur se vérifie."],
    ["Actualité", "Publié le 17 septembre 2025 ; données de 2024, l'enquête la plus récente.", "Bon, mais : enquête la plus récente, sur l'année 2024."],
    ["Pertinence", "Part des ménages qui ont un chat, par Région ; dépense pour la nourriture et les médicaments pour chats.", "Bon, mais partiel : éclaire la demande (macro), sans isoler la nourriture."],
  ], 8, "la dépense mêle nourriture et médicaments pour chats ; données de 2024.", "isoler la nourriture avec Euromonitor et suivre la prochaine enquête."),

  ...justif(3, ["Tableau 7. Source 3 : indice des prix des produits pour animaux de compagnie (Eurostat, 2026)"], [
    ["Fiabilité", "Office statistique de l'Union européenne ; base de données officielle, série avec un code (prc_hicp_minr) et un DOI.", "Bon : organisme public officiel, sans intérêt commercial."],
    ["Crédibilité de l'auteur", "Auteur institutionnel ; selon les métadonnées, l'indice belge est calculé par Statbel, puis publié par Eurostat.", "Bon : travail de statisticiens publics, belges et européens."],
    ["Validité", "Métadonnées : règles fixées par un règlement européen, classification ECOICOP, pondérations annuelles.", "Bon : méthode détaillée, la même dans tous les pays."],
    ["Objectivité", "Information publique, sans publicité ; mesure officielle de l'inflation dans la zone euro.", "Bon : le but est de mesurer les prix, pas de vendre."],
    ["Exactitude", "Valeurs de l'annexe 3a retrouvées dans le fichier de la base ; Statbel (2026) n'en est proche que certains mois.", "Bon, mais partiel : vérifiable ; recoupement avec Statbel partiel."],
    ["Actualité", "Mise à jour du 1er décembre 2026 ; données mensuelles jusqu'en octobre 2026.", "Bon : mis à jour chaque mois, données de cette année."],
    ["Pertinence", "Prix de tous les produits pour animaux de compagnie en Belgique (pas seulement la nourriture pour chats).", "Bon, mais partiel : prix (macro) d'une catégorie plus large que le sujet."],
  ], 8, "catégorie plus large que la nourriture pour chats ; un indice, pas un prix en euros.", "relever les prix de la nourriture pour chats en magasin."),

  ...justif(4, ["Tableau 8. Source 4 : FAQ sur le règlement 767/2009 (SPF Santé publique, Sécurité de la Chaîne alimentaire et Environnement, 2026)"], [
    ["Fiabilité", "Service public fédéral : sa DG Animaux, Végétaux et Alimentation fixe ces règles ; document publié sur son site.", "Bon : autorité publique compétente pour ces règles."],
    ["Crédibilité de l'auteur", "Aucune personne nommée : l'auteur est le SPF ; le nom dans les propriétés du PDF n'est pas une signature.", "Bon : expertise de l'administration qui applique le règlement."],
    ["Validité", "Les réponses renvoient en marge aux articles du règlement ; articles 3 et 13 vérifiés sur EUR-Lex.", "Bon : chaque réponse indique sa base légale."],
    ["Objectivité", "But : expliquer la loi ; aucun intérêt commercial.", "Bon : il informe, sans rien vendre."],
    ["Exactitude", "Allégations conformes à l'article 13 (Union européenne, 2009) ; dates discordantes (mars, avril, juin 2026).", "Bon, mais : contenu conforme à la loi ; date exacte incertaine."],
    ["Actualité", "Version d'avril 2026 ; loi en vigueur selon EUR-Lex.", "Bon : récente, loi en vigueur."],
    ["Pertinence", "Règles de vente : langues de l'étiquette selon la Région, numéro de contact gratuit, allégations à prouver.", "Bon, mais : éclaire l'environnement légal (macro), sans remplacer la loi."],
  ], 8, "document d'explication, qui ne remplace pas la loi ; dates incohérentes.", "vérifier chaque règle utilisée dans le règlement, sur EUR-Lex."),

  ...justif(5, ["Tableau 9. Source 5 : article de ", { t: "Veterinary Record", i: true }, " (Menniti et al., 2026)"], [
    ["Fiabilité", "Revue officielle de la British Veterinary Association (Wiley) ; article évalué par les pairs, accepté le 1er avril 2026.", "Bon : revue scientifique à comité de lecture."],
    ["Crédibilité de l'auteur", "Six auteurs, dont Myriam Hesta, professeure ordinaire de nutrition vétérinaire à l'Université de Gand (profil vérifié).", "Bon : spécialistes de la nutrition animale, dont une experte belge."],
    ["Validité", "13 magasins belges, 1 002 produits relevés, 918 analysés, tests statistiques ; date de collecte absente, une faute de frappe.", "Bon, mais : méthode détaillée, avec deux défauts mineurs."],
    ["Objectivité", "Aucun financement ; liens d'intérêts déclarés (Royal Canin, Dechra, fabricants ; un auteur travaille chez Hill's).", "Bon, mais : aucun financement ; liens réels avec des fabricants."],
    ["Exactitude", "Valeurs retrouvées dans le texte complet (PubMed Central) ; l'offre décrite rejoint Euromonitor International (2026).", "Bon : chiffres vérifiables et recoupés par une autre source."],
    ["Actualité", "Publié en ligne le 31 mai 2026 (vol. 199, n° 2) ; collecte antérieure à juillet 2025.", "Bon : article de cette année ; données d'avant juillet 2025."],
    ["Pertinence", "Seule source qui observe l'offre réelle en rayon en Belgique : fabricants, marques, types d'aliments, étiquettes.", "Bon, mais partiel : l'offre (micro externe), dans 13 magasins seulement."],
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
  ref("Euromonitor International. (2026, 15 juin). ", { t: "Cat food in Belgium", i: true }, ". Passport. ", { t: "https://www.portal.euromonitor.com/?U8nyd6oQZmcIk7iYejJjGR1ThY0c8hvV9IueAlb%2fcAr4t9v1F5NDAg%3d%3d", raw: true }),
  ref("Eurostat. (2026). ", { t: "Indice des prix à la consommation harmonisé (IPCH) - ECOICOP ver.2 - indices et taux de variation, données mensuelles", i: true }, " (prc_hicp_minr) [Jeu de données]. https://doi.org/10.2908/prc_hicp_minr"),
  ref("Menniti, M. F., Dewulf, A., Poblanno, F., Witzel-Rollins, A., Verbrugghe, A., & Hesta, M. (2026). An investigation of feeding instructions on cat food labels in Belgium and comparison with European industry energy intake recommendations. ", { t: "Veterinary Record, 199", i: true }, "(2), e87–e97. https://doi.org/10.1002/vetr.70802"),
  ref("SPF Santé publique, Sécurité de la Chaîne alimentaire et Environnement. (2026). ", { t: "Les questions fréquemment posées au sujet de la mise en application du règlement 767/2009 du 13 juillet 2009 concernant la mise sur le marché et l'utilisation des aliments pour animaux (avril 2026)", i: true }, ". https://www.health.belgium.be/sites/default/files/media/files/2026-06/2026-06_faq-r767-2009_fr-clean_0.pdf"),
  ref("Statbel. (2025, 17 septembre). ", { t: "Le logement, premier poste de dépenses des Belges", i: true }, ". https://statbel.fgov.be/fr/themes/menages/budget-des-menages"),
  ref("Statbel. (2026). ", { t: "Indice par groupe de produits", i: true }, " [Jeu de données]. https://statbel.fgov.be/fr/open-data/indice-par-groupe-de-produits"),
  ref("Union européenne. (2009). ", { t: "Règlement (CE) n° 767/2009 du Parlement européen et du Conseil du 13 juillet 2009 concernant la mise sur le marché et l'utilisation des aliments pour animaux, modifiant le règlement (CE) n° 1831/2003 du Parlement européen et du Conseil et abrogeant la directive 79/373/CEE du Conseil, la directive 80/511/CEE de la Commission, les directives 82/471/CEE, 83/228/CEE, 93/74/CEE, 93/113/CE et 96/25/CE du Conseil, ainsi que la décision 2004/217/CE de la Commission", i: true }, ". EUR-Lex. https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX%3A32009R0767"),
];

// =====================================================================
// ANNEXES
// =====================================================================
const A = (f) => path.join(ANX, f);
const annexTitle = (t) => new Paragraph({ heading: HeadingLevel.HEADING_2, children: runs([t]) });
const annexTitleBreak = (t) => new Paragraph({ heading: HeadingLevel.HEADING_2, pageBreakBefore: true, children: runs([t]) });
const annexRef = (...parts) => new Paragraph({ spacing: { after: 120 }, children: runs(parts, 20) });

const annexes = [
  new Paragraph({ heading: HeadingLevel.HEADING_1, pageBreakBefore: true, children: [new TextRun(nb("Annexes"))] }),
  annexTitle("Annexe 1. Source 1 : Euromonitor International (2026)"),
  annexRef({ t: "Cat food in Belgium", i: true }, ", rapport consulté dans Passport le 15 décembre 2026. Capture de la première page du rapport, qui est trop long pour être reproduit en entier."),
  imgPara(A("annexe-1-euromonitor-cat-food-in-belgium.png"), PX, null, "Annexe 1"),

  annexTitleBreak("Annexe 2. Source 2 : Statbel (2025)"),
  annexRef("Page « Budget des ménages » de Statbel, consultée le 15 décembre 2026 : publication du 17 septembre 2025 (en haut) et tableau de la possession d'animaux par Région (en bas)."),
  imgPara(A("annexe-2a-statbel-budget-des-menages-2024.png"), PX, null, "Annexe 2a"),
  caption("Annexe 2a. Publication du 17 septembre 2025"),
  imgPara(A("annexe-2b-statbel-possession-chat-2024.png"), PX, null, "Annexe 2b"),
  caption("Annexe 2b. Possession d'un chat ou d'un chien par Région, 2024"),

  annexTitleBreak("Annexe 3. Source 3 : Eurostat (2026)"),
  annexRef("Base de données d'Eurostat, consultée le 16 décembre 2026 : série prc_hicp_minr filtrée sur la Belgique et les produits pour animaux de compagnie (en haut), puis page des métadonnées de l'indice (en bas)."),
  imgPara(A("annexe-3a-eurostat-ipch-produits-animaux-belgique.png"), 540, null, "Annexe 3a"),
  caption("Annexe 3a. Indice 2025 = 100, Belgique, produits pour animaux de compagnie"),
  imgPara(A("annexe-3b-eurostat-metadonnees-ipch.png"), 330, null, "Annexe 3b"),
  caption("Annexe 3b. Métadonnées de l'IPCH : auteur et description des données"),

  annexTitleBreak("Annexe 4. Source 4 : SPF Santé publique, Sécurité de la Chaîne alimentaire et Environnement (2026)"),
  annexRef("Page de téléchargement de la FAQ sur le site du SPF (4a) et pages 1, 6 et 7 du PDF (4b à 4d : titre, numéro de contact et langues, allégations)."),
  imageGrid([
    [[A("annexe-4-spf-sante-page-faq.png"), "Annexe 4a. Page du SPF", 400]],
    [[A("annexe-4a-spf-sante-faq-r767-2009-p1.png"), "Annexe 4b. FAQ, page 1", 400]],
  ], 300),
  imageGrid([
    [[A("annexe-4b-spf-sante-faq-r767-2009-p6.png"), "Annexe 4c. FAQ, page 6", 400]],
    [[A("annexe-4c-spf-sante-faq-r767-2009-p7.png"), "Annexe 4d. FAQ, page 7", 400]],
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

// ---------- prompts (annexes 6 à 11) ----------
const P1518 = require("./prompts_15_18.js");
const PW = [500, 1400, 7738];
const promptTable = (rows, jour = "15 déc. 2026") => table(PW, ["N°", jour, "Prompt, tel que je l'ai écrit"],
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
    ["8", "23 h 07", "pour l'intantn recherhce els 5 soruce 100 pourcent fiable tien \"[code d'accès personnel masqué]\""],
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
  new Paragraph({ spacing: { after: 200 }, children: [] }),
  annexTitle("Annexe 10. Prompts : remplacement de la source 3"),
  promptTable([
    ["13", "0 h 08", "mais tu cote uen sorce a 6 c pas ouf je veux que tu m'en toruve des 8 minimum pk tu l'a pads fias je comprend pas"],
    ["14", "0 h 09", "oui bah chnage lka source c tout"],
  ], "16 déc. 2026"),
  annexTitleBreak("Annexe 11. Prompts : contrôle final du rapport"),
  annexRef("Prompts 15 à 18, rédigés par Claude à ma demande, à partir des modèles du cours (séance 5 : prompt de départ, bloc 1, modules E et F), puis envoyés en un seul message le 16 décembre 2026 à 0 h 30. Texte envoyé, sans correction."),
  ...P1518.flatMap((pr) => [
    new Paragraph({ keepNext: true, spacing: { before: 160, after: 60 }, children: runs([{ t: "Prompt " + pr.n, b: true, color: DARK }], 20) }),
    ...pr.lignes.map((l, k) => new Paragraph({
      shading: { type: ShadingType.CLEAR, color: "auto", fill: "F4F3F9" },
      border: { left: { style: BorderStyle.SINGLE, size: 12, color: "A9A6BF", space: 6 } },
      spacing: { after: 40 }, keepLines: true, keepNext: k < pr.lignes.length - 1,
      children: [new TextRun({ text: l, size: 19, font: FONT, bold: k === 0 })] })),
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
