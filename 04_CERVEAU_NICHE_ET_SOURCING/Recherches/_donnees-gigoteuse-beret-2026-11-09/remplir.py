import openpyxl, sys, os
R = sys.argv[1]; OUT = sys.argv[2]
wb = openpyxl.load_workbook(os.path.join(R, "2026-11-02 — Niches à vérifier (modèle La Meute).xlsx"))
ws = wb.active
SRC = "Volumes et SD : Ubersuggest France, 9 nov. 2026."
rows = {
 3: dict(
  B="Gigoteuse (bébé)",
  C=33100,
  D=186830,
  E=0.71,
  F="Transactionnelle, commerciale. Page 1 Google France (Ubersuggest, 9 nov. 2026) : réponse IA, puis topette-creation.com et petiteamelie.fr (boutiques), guide d'achat Vertbaudet, collection Cyrillus. Onglet Shopping (navigation privée, VPN France, 3 nov.) : 50 annonceurs, dont 42 avec une pub Shopping active depuis plus de 90 jours.",
  G3="5 ans : stable de 2022 à 2025 (moyenne 53, 48, 48, 50), en hausse en 2026 (55), record en octobre 2026.",
  G4="1 an : se vend toute l'année. Pics en septembre-octobre, janvier et mai ; creux en février et juillet (47 % du pic).",
  H="0,36 € (Keyword Planner, 3 nov. 2026 : moyenne des 100 mots de la niche pondérée par le volume). 0,41 € sur « gigoteuse ».",
  I="Prix pratiqués chez coconberceau.com : 11,90 à 51,90 € (médiane 27,90 €, 76 gigoteuses). Pour faire x3, la gigoteuse doit coûter 9 € au plus, port compris. Marge à confirmer avec le prix fournisseur.",
  J="Assez de produits. Les produits du concurrent sont trouvés chez le fournisseur.",
  K="Concurrent lancé récemment : coconberceau.com (que des gigoteuses, 76 produits), pub Shopping en France depuis le 3 février 2026, 250 000 à 300 000 affichages. Autres spécialistes récents : maisonmome-paris.com (mai 2026), molisandco.com (avril 2026), sansoti.com (juillet 2026). Les enseignes sont aussi sur Shopping (Vertbaudet, Kiabi, Cyrillus, IKEA…). Ma question : le concurrent ne monte pas son panier moyen (une gigoteuse par commande, pas de lot). Avec un panier de 28 € et un clic à 0,36 €, il faut environ 2,5 % de conversion pour être à l'équilibre. Selon vous, ça passe, ou faut-il construire des lots (été + hiver, 2 tailles) dès le départ ? " + SRC + " Volume total : somme à la main des 153 mots à 140 recherches et plus, sans les marques, les enseignes, les patrons de couture et les poupées.",
 ),
 5: dict(
  B="Béret",
  C=3600,
  D=46110,
  E=0.23,
  F="Commerciale (transactionnelle sur les variantes). Page 1 Google France (Ubersuggest) : Wikipédia en 1, bloc « Produits populaires », puis que des boutiques de chapeaux (bon-clic-bon-genre.fr, Laulhère, Gueuleton, beretbasque.fr, Le Béret Français, La Maison du Chapeau). Onglet Shopping (3 nov.) : 78 annonceurs, dont 60 validés.",
  G3="5 ans : stable de 2022 à 2026 (moyenne entre 51 et 56).",
  G4="1 an : se vend toute l'année. Pic en novembre-décembre ; creux en juin-juillet (50 % du pic).",
  H="0,44 € (Keyword Planner, 3 nov. 2026 : moyenne des 100 mots de la niche pondérée par le volume). 0,49 € sur « béret ».",
  I="Prix pratiqués : laboutiqueduchapeau.com 29,99 à 89,99 € (médiane 34,99 €, 39 bérets) ; monbeauberet.com environ 11 à 58 € (médiane 22 € en promo). Pour faire x3, le béret doit coûter 11 € au plus, port compris. Marge à confirmer avec le prix fournisseur.",
  J="Assez de produits. Les produits du concurrent sont trouvés chez le fournisseur.",
  K="Concurrent lancé récemment : laboutiqueduchapeau.com (chapeaux, le béret en tête), pub Shopping en France depuis le 2 juillet 2026, 250 000 à 300 000 affichages. Il monte son panier moyen. Un seul site 100 % béret sur Shopping : monbeauberet.com (depuis 2023, 9 à 10 millions d'affichages). Sur Shopping aussi : 18 chapeliers et beaucoup d'enseignes (La Redoute, Bonprix, Stetson, Oxbow…). Le mot le plus cherché est « béret homme » (12 100), devant « béret » (3 600). Ma question : le volume total est 4 fois plus petit que la gigoteuse et les grandes enseignes (Zalando, La Redoute) vendent des bérets. Selon vous, y a-t-il une place pour un spécialiste du béret ? " + SRC + " Volume total : somme à la main des 67 mots à 140 recherches et plus, sans les marques, les bérets militaires, le tricot et le crochet, les recettes (béret basque) et le vin « Le Petit Béret ».",
 ),
}
for r, v in rows.items():
    for col in "BCDEFHIJK":
        ws[f"{col}{r}"].value = v[col]
    ws[f"G{r}"].value = v["G3"]; ws[f"G{r+1}"].value = v["G4"]
for r in (3, 4, 5, 6):
    ws.row_dimensions[r].height = 150
wb.save(OUT)
print("ok", os.path.getsize(OUT))
