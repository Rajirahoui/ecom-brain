# Corrections Ramzi page d'accueil : plan d'exécution

**But :** appliquer sur le thème en ligne de le-sac-chat les points du retour de Ramzi que Raji a validés le 2026-11-03.

**Source :** `Audit Ramzi 2026-10-28/Retour vidéo Ramzi — page d'accueil (2026-11-03).md`. Réponses de Raji : 1 oui (« du chaton au gros chat »), 2 oui, 3 oui, 4 non, 5 plus tard, 6 oui, 7 oui, 8 non, 9 oui, 10 oui, 11 oui, 12 oui, 13 oui, 14 oui. Il a aussi ordonné de dédoublonner les liens de l'accueil.

**Méthode :** l'Admin GraphQL (`outils-boutique/admin.py`, `themeFilesUpsert`) écrit dans le thème en ligne 194385117524. Pour chaque fichier : relire la version en ligne, vérifier qu'elle n'a pas bougé depuis le téléchargement, la sauvegarder dans `outils-boutique/sauvegardes-2026-11-03/theme-avant-ramzi/`, pousser, relire la page.

## Contraintes

- Le texte SEO du bas (`seo_text_univers_001`) n'est pas touché, ni son texte ni ses liens (question 1 encore ouverte).
- Le texte du H1 reste « Sac de transport pour chat », mot pour mot.
- Les prix barrés et la bannière -20 % ne sont pas touchés.
- Aucune nouvelle couleur. Palette : rose #f7888a, violet #2e2b55, noir, gris.
- Les points 4 (photos), 5 (couleurs) et 8 (texte du bloc confort) ne sont pas touchés.

## Tâches

1. **Hero** (`sections/herodepro.liquid`, `templates/index.json`)
   - Sous-titre : « Du chaton au gros chat ».
   - H1 visible : `<div class="hero-title"><h1 class="hero-title-h1">Sac de transport pour chat</h1> <span class="highlight">…</span></div>`. Le h1 hérite du style du titre, donc le rendu ne change pas. Le H1 caché et le `<p aria-hidden>` sont retirés.
   - Étoiles : un `<button type="button">` qui fait défiler jusqu'aux avis (`#avis`). Pas de lien, pour ne pas ajouter un « / » en double.
   - Badge « Livraison gratuite » et étoiles moins hauts : padding du badge 10×18 → 6×14, marge 24 → 14, texte 14 → 13 px. Padding des étoiles 12×20 → 7×14, marge au-dessus 25 → 16 (mobile 20 → 12).
2. **Avis** (`sections/testimonials.liquid`) : `id="avis"` sur la section, titres des avis `h4` → `p` (même classe, même style).
3. **Cartes produits** (`sections/grille-produit.liquid`, `templates/index.json`) : un seul lien `<a class="product-card">` qui englobe toute la carte. Titre en `h3` sans lien, bouton en `span`. Texte du bouton : « Voir le sac ».
4. **Blog** (`snippets/article-card.liquid`) : le bloc titre en double (caché par le CSS quand l'article a une image) n'est plus produit. Résultat : 1 lien et 1 H3 par article.
5. **Ordre et blocs** (`templates/index.json`)
   - Bouton du bloc grand chat → `/collections/sac-de-transport-pour-chat-xxl`.
   - « Pour les grands chats (7-10 kg) » remonte entre « Confort et ventilation » et « Le meilleur sac… ».
   - Bloc « Le meilleur sac… » : surtitre « NOTRE HISTOIRE » au lieu de « EXTENSIBLE • AVION • SAC À DOS », bouton en contour violet au lieu du rose plein des collections.
6. **Quiz** (`templates/index.json`, bloc `quiz_sac_001`) : « Voir ce sac » sans `href="#"` tant qu'il n'y a pas de résultat. Titre du résultat `h3` vide → `p`.
7. **Panier vide** (`snippets/cart-drawer.liquid`, `sections/main-cart-items.liquid`) : « Continuer les achats » → `/collections/tous-nos-sacs`.
8. **Images des cartes collections** (`sections/carrousel-sacs.liquid` + 2 images de collection)
   - Corriger le bug qui écrit « center center » en texte après chaque image.
   - Ajouter `sizes` pour que le navigateur charge la petite taille.
   - Recompresser les originaux « 2 chats » (776 Ko) et « Caisse » (439 Ko) en WebP de 1200 px, avec le même texte alternatif.

## Vérification

Sur la page d'accueil en ligne, dans le contenu (hors menu et pied de page) :
- Aucune erreur Liquid.
- Un seul H1, au texte « Sac de transport pour chat ». Aucun H3 vide, aucun H4.
- 1 lien par produit, 1 lien par article.
- Les doublons restants viennent tous du texte SEO (question 1).
- Captures ordinateur et mobile.
- Une collection, le blog et le panier vide s'affichent sans erreur.
