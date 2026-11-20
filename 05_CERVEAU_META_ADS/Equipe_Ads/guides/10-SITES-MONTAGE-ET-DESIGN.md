# 10 · Sites de référence : montage vidéo, motion design, design de pages

> Note donnée par Malocom le 2026-11-20, rangée telle quelle ci-dessous (12 sites, pas 3 comme annoncé dans son message).
> **Qui s'en sert** : **ziad** pour les effets, transitions et animations des vidéos (Remotion, HyperFrames, GSAP) ; **yassine** pour la structure et les animations des pages (sites 4, 5, 6, 7, 8, 9, 10, 11). On recrée les effets en code, on ne recopie pas les prompts payants.

---

# Sites de référence pour le montage vidéo, le motion design et le design de pages

> Note à lire par Claude (Claude Code) : ces 12 sites sont des bibliothèques d'exemples d'effets, de transitions, d'animations et de design de pages.
> Ta mission quand l'utilisateur te le demande : parcourir le site, regarder les exemples, puis reproduire les effets EN CODE
> (Remotion, HyperFrames, GSAP, CSS, canvas) dans ses vidéos publicitaires. Tu reformules et tu recrées : tu ne recopies
> pas les prompts ou le contenu des auteurs mot pour mot. Rien de payant n'est à contourner.

## 1. Prompt Motion — https://www.prompt-motion.com/
- Ce que c'est : une galerie de transitions et d'effets de motion design, chaque effet avec la description / le prompt qui l'a produit.
- À en tirer : transitions entre plans (zoom, morphing de formes, balayages, masques), animations de texte, gestes et ressorts (springs).
- Comment l'utiliser : faire un catalogue (nom de l'effet, rendu, technique, durée), puis créer un composant réutilisable par effet utile pour la pub.

## 2. Skillry — https://skillry.dev/ai-videos/opus-5-5
- Ce que c'est : une galerie de plusieurs centaines de vidéos réalisées entièrement en code par Claude (canvas, SVG, three.js, shaders, GSAP), classées par catégorie (motion, interactive, 3D, explainer) avec tags techniques.
- À en tirer : idées d'effets « wow » réalisables en code, sans crédit IA : compteurs, révélations de texte, particules, transitions d'interface, effets 2,5D.
- Comment l'utiliser : filtrer la catégorie « motion », noter pour chaque fiche l'effet dominant et la technique, puis recréer ceux qui servent une pub produit (les scènes 3D/jeux sont rarement utiles).

## 3. Eye Cannndy — https://eyecannndy.com/
- Ce que c'est : une bibliothèque de techniques visuelles de cinéma et de montage (plus d'une centaine), chacune avec un nom et des exemples.
- À en tirer : le vocabulaire des plans et des effets (types de cuts, mouvements de caméra, effets de lumière, rythmes), pour écrire des prompts vidéo précis et monter de façon plus dynamique.
- Comment l'utiliser : faire une fiche par technique (nom, à quoi ça sert dans une pub, comment l'obtenir : en code ou dans le prompt d'un générateur vidéo IA).

## 4. Landing.love — https://www.landing.love/sites/
- Ce que c'est : une galerie de pages d'accueil classées par secteur.
- À en tirer : la structure et l'ordre des sections (hero, preuve, bénéfices, offre, FAQ), les mises en page et les animations d'entrée.
- Comment l'utiliser : choisir le secteur proche de ton produit, noter l'ordre des sections de 5 à 10 sites, puis s'en servir comme gabarit de page. Le fond (arguments, preuves, offre) reste à toi : ces sites montrent l'habillage, pas la structure de vente.

## 5. getdesign.md — https://getdesign.md/claude/design-md
- Ce que c'est : plus de 550 fiches de design de sites connus (couleurs, polices, boutons, espacements), au format DESIGN.md.
- À en tirer : des palettes et des systèmes de design complets, prêts à adapter.
- Comment l'utiliser : demander à ton Claude de créer un DESIGN.md pour ta marque au même format (couleurs, polices, rayons, boutons, espacements), puis de l'utiliser comme source unique pour ton site, tes visuels et tes vidéos. Règle utile : une seule couleur pour le bouton d'achat, des couleurs à part pour le prix et la promo.

## 6. Motionsites — https://motionsites.ai/
- Ce que c'est : une vitrine de sites animés. Les prompts sont payants.
- À en tirer : le style (fonds animés, révélations, transitions de sections), en regardant la galerie publique.
- Comment l'utiliser : beaucoup de « fonds animés » sont en fait de courtes vidéos IA en boucle. Une boucle muette de 3 à 6 s et de moins de 2 Mo suffit, pas besoin d'acheter les prompts.

## 7. SceneAI — https://sceneai.art/
- Ce que c'est : des prompts pour des sections et des fonds animés. L'accès complet est payant.
- À en tirer : des idées de fonds et de sections animées, à partir de ce qui est visible gratuitement.
- Comment l'utiliser : décrire l'effet vu à ton Claude et lui demander de le recréer en code (CSS, GSAP) ou en vidéo IA courte.

## 8. Codrops Creative Hub — https://tympanus.net/codrops/hub/
- Ce que c'est : des démos d'animations en code, souvent avec un tutoriel (défilement, transitions, WebGL). Le code des démos est souvent en open source sur GitHub.
- À en tirer : des effets de défilement, de texte, d'images et de transitions de page, avec la technique derrière.
- Comment l'utiliser : choisir une démo, faire expliquer la technique à ton Claude, puis l'adapter à ta page ou à ta vidéo. Sur une page produit, garde un seul moment « wow » et le reste sobre.

## 9. GSAP — https://gsap.com/
- Ce que c'est : la bibliothèque d'animation web de référence, gratuite avec tous ses plugins, avec ses démos.
- À en tirer : animations au défilement (ScrollTrigger), animations de texte, compteurs, séquences.
- Comment l'utiliser : la demander en version figée et chargée seulement sur les pages qui animent. Sur Shopify, éviter ScrollSmoother (il casse l'en-tête, le panier et les pop-ups) et préférer le CSS quand c'est possible.

## 10. CodePen — https://codepen.io/
- Ce que c'est : des milliers de démos d'effets en HTML, CSS et JavaScript.
- À en tirer : boutons animés, bandeaux défilants, avant/après, compteurs, cartes, effets de texte. Environ 80 % des effets utiles se font en CSS pur.
- Comment l'utiliser : copier le lien du pen à ton Claude et lui demander de le refaire proprement pour ta page ou ta vidéo, léger et lisible sur mobile.

## 11. 21st.dev — https://21st.dev/
- Ce que c'est : des composants d'interface prêts à l'emploi. La formule gratuite permet d'en récupérer 2 par jour.
- À en tirer : des idées de composants (cartes, sliders, boutons, sections de prix, témoignages).
- Comment l'utiliser : regarder les catégories pour l'inspiration, puis faire réécrire le composant par ton Claude plutôt que d'en télécharger en masse.

## 12. MeiGen — https://www.meigen.ai/
- Ce que c'est : de l'inspiration pour les images et vidéos IA, avec le prompt de chaque visuel.
- À en tirer : la façon d'écrire un bon prompt image ou vidéo (style, lumière, cadrage, mouvement de caméra).
- Comment l'utiliser : relever les prompts qui ressemblent au rendu voulu, puis faire écrire les tiens avec ces règles :
  - une image de référence ne sert qu'à une seule chose (par exemple la forme et l'étiquette du produit) ;
  - pour un rendu « filmé au téléphone », lister ce qu'on ne veut pas (lumière trop travaillée, aspect 3D) ;
  - valider la liste des plans minutée avant de générer.

## Règles de montage qui marchent en pub
- Plans courts (0,8 à 1,5 s en motion, un changement de plan toutes les 2,5 à 3 s en UGC), transitions calées sur le beat.
- Hook visuel dans la première seconde, aucune saccade (un plan raté = coupé).
- Sous-titres dans la zone sûre du format 9:16, pas trop gros, dynamiques.
