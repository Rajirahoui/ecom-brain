# Cortex, maquette mobile 390 px : design

Date : 2026-11-16. Canvas : https://claude.ai/artifact/4ZP1p6xsGnLcy3kpnX6F6F (V3). Approuvé par Raji le 16/11 (choix de la navigation).

## Intention

Raji fait 80 % de son trafic sur téléphone et l'équipe consultera Cortex au téléphone (spec `2026-11-15-cockpit-interface-design.md`). La V3 n'a que des planches bureau 1440 px. Sous 760 px, la barre latérale s'empile en haut de chaque page (logo, store, liens qui défilent, compte) et pousse le contenu d'environ 250 px. Il faut une version mobile pensée pour le pouce, sur les 21 écrans routés.

## Objectifs, non-objectifs, anti-objectifs

- Objectif : les 21 écrans routés lisibles et utilisables à 390 px, avec une vraie navigation mobile, visibles sur le canvas à côté du bureau.
- Non-objectif : toucher au code `~/Documents/ecom-cockpit` dans cette passe. Planches sans route (Composants, Logos, Mascottes, Mascottes2, Arbre, AssistantPanel) : pas de version mobile.
- Anti-objectif : un rendu bureau 1440 px qui bouge d'un pixel ; du contenu caché sous la barre du bas ; un débordement horizontal.

## Approches

1. **Retenue : enveloppes + `@media` dans la page bureau.** Chaque écran reçoit `<Page>Mobile.dc.html`, enveloppe de quelques lignes qui `dc-import` la page à 390 px (gabarit Calinuage). Tout le travail mobile vit dans les règles `@media` de la planche bureau et de `Sidebar`. Une seule source par écran ; le convertisseur `dc2jsx` du portage garde les règles du `helmet`, donc le mobile passe dans le code sans double saisie.
2. Écartée : planches mobiles recopiées et redessinées. 21 doublons qui divergent à la première retouche, contraire à « un motif, un composant ».

## Navigation (choix de Raji)

Sous 760 px, `Sidebar` rend :

- **Barre du haut** (dans le flux, non collante) : logo Cortex, sélecteur de store en pastille compacte, avatar qui ouvre le menu compte vers le bas.
- **Barre d'onglets fixe en bas** : Accueil, Niches, Assistant (pastille dégradé vert), Actions (pastille « 2 » comme le bureau), Menu. Cibles de 44 px au moins, libellés sous les icônes, marge de sûreté `env(safe-area-inset-bottom)`.
- **Menu** ouvre une feuille du bas : Recherche, Ventes, SEO & Contenu, Google, Meta, Créas, Réglages, Mon compte, Équipe, Se déconnecter. Une page de la feuille active l'onglet Menu et met son entrée en évidence dans la feuille.
- Les liens verticaux du bureau sont cachés sous 760 px. Au-dessus de 760 px, rien ne change.

Les règles qui touchent l'enveloppe de la barre latérale dans chaque page passent par une classe ajoutée à ce `div` (`sbw`), stylée une seule fois dans le `helmet` de `Sidebar` : bordure droite retirée, `overflow` visible (sinon le menu du store est coupé), et `main` reçoit un bas de page qui dégage la barre d'onglets.

## Règles par écran (sous 900 px, déjà le seuil des pages)

- Zéro débordement horizontal à 390 px, mesuré (`scrollWidth`).
- Titre `h1` de 40 px ramené autour de 30 px ; actions d'en-tête en pleine largeur ou en rangée qui passe à la ligne.
- Segments, onglets et filtres : une rangée qui défile à l'horizontale, sans barre visible.
- Tableaux courts : en cartes empilées. Tableaux larges (classeur 28 colonnes de Recherche et Campagne) : défilement horizontal, première colonne figée.
- Grilles de cartes et d'indicateurs : 1 colonne, ou 2 pour les petits indicateurs chiffrés.
- Fenêtres (pop-up) : en feuille du bas pleine largeur.
- Connexion n'a pas de barre latérale : seulement ses propres règles.

## Canvas

21 enveloppes `<Page>Mobile.dc.html`, `w` 390, `h` = hauteur mesurée du rendu, `title` « <titre bureau>, mobile », `is_interactive` comme la page. Nouvelle rangée sous le canvas existant, dans l'ordre de la navigation, avec un titre de rangée « Mobile 390 px ». Aucune planche existante déplacée.

## Contrôle

Rendu local (`dc-runtime.js` servi en `support.js`, `_Scripts/cdp_headless.py`, `mobile=False`) : capture 390 de chaque écran, `scrollWidth` ≤ 390, aucun élément visible sous la barre du bas ; capture 1440 avant et après identique au pixel près pour chaque écran.

## Suite côté code (hors passe)

Le portage (`design-v3`, commit `d61ed06`) a déjà codé `Shell` et `Sidebar` sans nav mobile. Après validation de la maquette : recopier les planches dans `design/maquette-v3/`, reprendre `Sidebar`/`Shell` pour la barre d'onglets, puis continuer les tâches 4 à 12 du plan de portage.
