// Prompts 15 à 18, envoyés par Raji en un seul message le 16 décembre 2026 à 0 h 30.
// Texte recopié tel quel (aucune correction).
module.exports = [
  {
    n: "15",
    lignes: [
      "PROMPT 1 · Prompt de départ : contexte, rôle et contrôle des consignes",
      "Je suis étudiant en première année (Bac 1) du bachelier en Marketing à la Haute École HELMo, en Belgique, classe ML8. Dans le cadre du cours de Technique d'apprentissage (Mme Senterre), je dois rendre une recherche documentaire sur le sujet suivant : le marché de la nourriture pour chats en Belgique en 2026. Dépôt sur Learn le vendredi 18 décembre 2026 à minuit, en PDF ou en Word.",
      "Les consignes sont dans le PDF des consignes du travail, dans les slides des séances 1 à 8 et dans mes notes de cours, que je t'ai envoyés. Mon rapport actuel est le fichier « ML8 - Tahraoui - Reda - Recherche documentaire nourriture pour chats Belgique 2026 ».",
      "Rôle : tu es un correcteur exigeant qui applique les consignes de Mme Senterre à la lettre, et un documentaliste qui maîtrise les normes APA 7.",
      "Tâche : contrôler mon rapport point par point et le corriger jusqu'à ce qu'il respecte toutes les consignes.",
      "Étape par étape :",
      "1. Relis le PDF des consignes, puis chaque slide, une par une, puis mes notes. Fais la liste de toutes les exigences : forme, structure, nombre de pages, partie 1, partie 2, 5 sources, 7 critères, cote, limite, bibliographie, annexes, déclaration d'IA.",
      "2. Compare mon rapport à cette liste, exigence par exigence. Pour chacune, écris : respectée, à corriger ou absente, avec la page du rapport.",
      "3. Corrige tout ce qui est à corriger, sans dépasser 7 pages de contenu (page de garde, bibliographie et annexes non comprises).",
      "Respecte ces règles :",
      "• Ne me donne jamais une référence, un chiffre ou une citation que tu n'as pas vérifié dans une source consultée.",
      "• Ne change pas le sujet et n'ajoute aucune analyse du marché : c'est un rapport de méthode, la question de recherche ne reçoit pas de réponse.",
      "• La déclaration d'utilisation de l'IA doit rester exacte : outil, version, dates, étapes, ce qui a été vérifié, numéros d'annexe des prompts.",
      "• Distingue clairement ce qui est exigé par les consignes, ce qui est un conseil des slides et ce qui est ton avis.",
      "• Écris simplement, avec des phrases courtes, comme un étudiant de Bac 1. Pas de tirets longs.",
    ],
  },
  {
    n: "16",
    lignes: [
      "PROMPT 2 · Module E : évaluer à nouveau chaque source",
      "Pour chacune des 5 sources du rapport (annexes 1 à 5), refais l'évaluation sans te fier à ce qui est déjà écrit :",
      "1. Ouvre la source et relis-la. Si tu ne peux pas l'ouvrir, dis-le et ne l'évalue pas à l'aveugle.",
      "2. Pour chacun des 7 critères (pertinence, fiabilité, expertise et crédibilité de l'auteur, validité, objectivité, exactitude, actualité), cite l'élément exact que tu as observé : auteur, date, méthode, financement, page.",
      "3. Applique la méthode SIFT : qui publie et dans quel intérêt ? D'autres sources fiables confirment-elles l'information ? Où se trouve l'information d'origine ?",
      "4. Fais le test des 3 chiffres sur chaque source : le lien s'ouvre-t-il, le chiffre est-il dans la page, de quand date-t-il ?",
      "5. Signale les biais possibles : intérêt commercial, échantillon petit, autre pays, données anciennes, titre qui exagère.",
      "6. Vérifie que la cote sur 10, la limite et l'amélioration de chaque tableau sont cohérentes avec les 7 critères. Je veux des sources cotées 8/10 au moins, mais ne gonfle jamais une cote : si une source ne vaut pas 8, dis-le et propose une source plus fiable, selon la hiérarchie du cours (statistiques officielles, institutions publiques, bases de l'école, fédérations, recherche, presse, entreprises).",
      "7. Vérifie que chaque capture d'annexe est lisible et montre bien l'information utilisée.",
      "Corrige le rapport si une information ne se trouve pas mot pour mot dans sa source.",
    ],
  },
  {
    n: "17",
    lignes: [
      "PROMPT 3 · Module F : bibliographie et citations APA 7",
      "1. Relis dans les slides et les consignes toutes les règles de la bibliographie et des citations : APA 7, bibliographie seule sur sa page, ordre alphabétique, pas de numérotation, même interligne, retrait à partir de la deuxième ligne, IA citée, date de consultation quand elle est demandée.",
      "2. Vérifie chaque référence, élément par élément : auteur, date, titre, italique, type de document entre crochets, éditeur, DOI ou lien direct qui s'ouvre. Ne complète jamais un auteur ou une date que tu n'as pas vus dans la source.",
      "3. Vérifie que chaque citation dans le texte (auteur, année) figure dans la bibliographie, et que chaque référence de la bibliographie est citée dans le texte, avec la même orthographe et la même année.",
      "4. Vérifie la référence de Claude selon les exemples de l'APA pour l'IA donnés dans les slides.",
      "Présente le résultat dans un tableau : Référence | Problème trouvé | Correction | Règle (slide ou page des consignes).",
    ],
  },
  {
    n: "18",
    lignes: [
      "PROMPT 4 · Relecture finale et auto-évaluation",
      "1. Relis tout le rapport comme Mme Senterre : orthographe, accents, numérotation des tableaux et des annexes, renvois (« voir tableau 3 », « annexe 6 »), mise en page, pages blanches, numéros de page.",
      "2. Exporte le PDF et vérifie-le page par page : 7 pages de contenu au maximum, bibliographie sur une seule page, chaque annexe lisible.",
      "3. Crée une grille de 10 critères à partir des consignes (dont la bibliographie, la justification des sources et la déclaration d'IA). Note le rapport sur 10 pour chaque critère, corrige, puis recommence jusqu'à ce qu'il n'y ait plus rien à corriger.",
      "4. Termine par : la liste de tout ce que tu as changé, avec la page ; ce que tu n'as pas pu vérifier ; ce que je dois faire moi-même avant le dépôt.",
      "Rappelle-moi que je reste responsable de chaque information et de chaque source citée.",
    ],
  },
];
