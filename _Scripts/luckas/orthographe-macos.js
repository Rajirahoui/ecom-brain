// Correcteur français intégré à macOS : reçoit des mots en arguments, renvoie ceux qu'il ne connaît pas.
// Vérification mot par mot : checkSpellingOfStringStartingAt reboucle au début d'une phrase et ne finirait jamais.
ObjC.import('AppKit');
function run(argv) {
  const sc = $.NSSpellChecker.sharedSpellChecker;
  sc.setLanguage('fr');
  return JSON.stringify(argv.filter(w => sc.checkSpellingOfStringStartingAt(w, 0).length > 0));
}
