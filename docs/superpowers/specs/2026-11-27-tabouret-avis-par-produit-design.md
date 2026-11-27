# Tabouret de bar : avis du produit en bas de chaque fiche (design, 2026-11-27)

Approuvé par Raji le 2026-11-27 (« go »).

## Intention

Raji : « mets les avis aussi en bas pour chaque produit, les avis des produits, produit par produit, tout en bas ». Il a validé le haut de fiche (étoiles carrées façon Tildane sous le titre, 4 avis choisis sous le bandeau). Le bas de fiche doit donner une vraie page d'avis au « 247 avis » du haut, dans la présentation de la section avis de Tildane (`Niches/jouet-interactif-chien/lekverk/cadeaux-23-11/src/sections/tdn-avis.liquid`).

## Objectifs

- Une section d'avis propre à chaque fiche, tout en bas (après la FAQ, avant la bande de réassurance).
- Résumé : note et nombre d'avis identiques aux étoiles du haut (`tbar.note`, `tbar.nb_avis`), barres par étoile en pourcentage de la vraie répartition des avis lus.
- Cartes : avis 4-5★ avec texte, 30 au plus par fiche, 6 visibles puis « Voir plus d'avis » par 6.
- Formulaire « Écrire un avis » par le formulaire de contact, comme Tildane.
- Les étoiles sous le titre renvoient à cette section.

## Non-objectifs

- Pas de photos d'avis (version 1) : certaines montrent probablement des cartons Temu, à contrôler une par une plus tard.
- Pas de titre de carte, pas de date, pas de pays.
- Pas de ligne d'origine des avis (choix de Raji du 2026-11-24), pas de JSON-LD.
- Pas d'application d'avis (Raji : « pas via Judge.me »).

## Anti-objectifs

- Un avis qui trahit le drop (Temu, vendeur, AliExpress, plateforme) ou qui parle d'une autre couleur que celle de la fiche.
- Un nom complet de particulier affiché tel quel.
- Une traduction qui invente ou retire un fait.

## Approches considérées

1. **Metafield JSON par produit `tbar.avis` + une section qui le lit** (retenue) : un seul fichier de thème pour toutes les fiches, données poussées par script depuis `refs/temu-<id>/avis.json`, comme `tbar.note` aujourd'hui.
2. Métaobjets « avis » référencés par une liste : éditables un par un dans l'admin, mais lourds à créer (des milliers d'entrées) pour un bénéfice nul aujourd'hui.
3. Judge.me : refusé par Raji.

## Décisions

- Données : `refs/temu-<temu>/avis.json` de la fiche (les copies partagent le `temu` de leur original). Fiche sans avis retenu : pas de metafield, pas de section.
- Sélection : score ≥ 4, texte non vide ; écartés : textes qui citent Temu, AliExpress, vendeur/vendeuse, plateforme, ou une couleur absente de la couleur de la fiche. Ordre : originaux en français d'abord, puis avis de la même variante de couleur, puis les textes les plus riches. 30 au plus.
- Traduction : avis non français traduits en français naturel, sens et ton gardés, rien d'ajouté ; français d'origine mot pour mot. Les traductions sont stockées dans le vault (`Niches/tabouret-de-bar/avis-fiches/traductions.json`, clé = id de l'avis) pour ne jamais retraduire.
- Noms : nom masqué de Temu (« cc***19 ») gardé ; nom complet ramené au prénom + initiale (« Mariam H. »).
- Répartition : comptée sur tous les avis lus du modèle (`avis.json`), affichée en pourcentage ; note et total affichés = `tbar.note` / `tbar.nb_avis`.
- Présentation : mise en page de la section Tildane, couleurs et polices du thème tabouret, étoiles carrées `tb-etoiles` déjà validées.
- Thème : nouvelle section `tb-p-avis-produit` dans `theme-src/manuel/` et `theme-src/build/`, ajoutée à `templates/product.json` ; poussée sur la copie `212551172421` (non publiée). Publication seulement sur le « go » de Raji.
- Portée : fiches en ligne et brouillons qui ont des avis (un brouillon publié plus tard a déjà ses avis).

## Laissé au constructeur

Seuils exacts de « texte riche », liste des mots de couleur, mise en page mobile fine (vérifiée en 390 px et 1536 px).
