# Spec : pages Chateliers, correctifs on-page après l'audit du 2026-11-08

**Origine :** `Niches/arbre-a-chat/Analyse volume attendu contre obtenu, Chateliers (2026-11-08).md` § 6 (audit on-page vérifié) et § 1 à 5 (le constat : collections à la position 57 à 86, articles en page 1, autorité réelle zéro). Lots validés par Raji le 2026-11-08 : titles, metas et ancres · collections (texte remonté, FAQPage, liens depuis les articles) · technique (grille unique, pagination, alt). Le lot « catalogue griffoirs 6 → 12 » est écarté.

## Ce qu'on change, et pourquoi sous cette forme

1. **Accueil et collection ne visent plus la même tête.** L'accueil passe en marque d'abord ; il porte aujourd'hui « Arbre à chat en bois et sisal pour le salon », qui contient en plus une chaîne interdite depuis le 17/09 (« arbre à chat en bois »). Ce title vit dans les Préférences de la boutique en ligne, hors API : geste de Raji. La collection `arbres-a-chat` prend un title qui promet (matière, hauteurs) et reçoit des ancres internes au singulier exact « arbre à chat » depuis l'accueil, le tiroir panier et le bloc collection de chaque article.
2. **Le texte de collection remonte sous le H1.** Le premier bloc H2 du texte de bas de page (150 à 200 mots) passe dans `collection.description`, déjà rendu sous le H1 par la section ; il quitte `custom.texte_seo` pour ne pas exister deux fois. Sur mobile, le bloc est pincé à cinq lignes par CSS avec un lien « Lire le guide complet » vers le texte du bas ; le texte entier reste dans le DOM.
3. **La FAQ visible devient un FAQPage.** Un métachamp `custom.faq` (JSON `[{q, a}]`, même format que les articles) est posé sur chaque collection depuis la même source que le texte visible ; le snippet de schéma le rend comme pour les articles. Jamais de parsing du corps en Liquid : un balisage décalé d'une question est pire qu'absent.
4. **Les articles lient la collection principale avec l'ancre exacte.** Le bloc « LA COLLECTION » de `ch-article.liquid` dit « Voir la collection arbre à chat » quand la collection de l'article est `arbres-a-chat`, et ajoute une carte vers `arbres-a-chat` quand elle ne l'est pas. Une modification de Liquid, zéro édition d'article.
5. **Une seule grille.** `ch-collection-generique.liquid` rend aujourd'hui deux blocs complets (`.ch-desk` et `.ch-mob`), l'un masqué par CSS : 149 liens produit pour 33 uniques. Le bloc desktop devient le seul, le mobile se fait en media queries. Le H1 redevient un vrai `<h1>` sur mobile (c'est un `div role=heading` aujourd'hui).
6. **Pagination fantôme.** `?page=N` rend la même page et se déclare `index, follow`. La chaîne robots de `ch-schema.liquid` reçoit une branche `current_page > 1` → `noindex, follow`.
7. **Titles sous 60 caractères rendus, collections seulement.** 68 articles sur 70 dépassent parce que le thème ajoute « – Chateliers » à un title_tag déjà calibré à 50-60 ; Raji a tranché le 2026-11-08 de ne pas y toucher. Quatre collections sont réécrites par `build_seo_meta.py` depuis un fichier source daté, jamais depuis `seo_meta.json` qui est périmé par rapport au live.
8. **Alt et ancres vides.** Les vignettes de guides (`ch-carte-guide.liquid`) prennent le titre de l'article en alt ; les deux ancres overlay de l'accueil reçoivent un texte masqué visuellement.
9. **`collections/frontpage`** sort du canal Boutique en ligne : noindex aujourd'hui mais dans le sitemap.

## Hors périmètre, et pourquoi

- `Organization.logo` : aucun fichier logo n'existe, le header est un mot en texte. `sameAs` : écarté par Raji le 11/10.
- Catalogue griffoirs : décision produit, pas de thème.
- Titles des 70 articles : inchangés, décision de Raji (le suffixe reste).

## Contraintes

- GATE HALAL : zéro chiffre, avis ou délai inventé ; les cotes des titles et metas viennent des fiches (71,8 cm, 252 et 256 cm). Chaînes interdites de `build-theme/interdits.py` refusées au push par `garde_gmc.py`.
- Zéro tiret cadratin dans tout texte écrit.
- Aucun passage en ligne de Liquid sans relecture par Raji sur un thème d'aperçu ; aucun texte nouveau en ligne sans sa relecture du fichier source.
- Toute page se juge d'abord à 390 px.
- Les fichiers du thème se tirent du MAIN avant d'être patchés (le live peut être en avance sur le dépôt), et se vérifient sur la page servie après le push, pas par relecture API.
