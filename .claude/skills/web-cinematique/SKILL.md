---
name: web-cinematique
description: Construire une landing ou une page produit « cinématique, niveau site primé » — hero scrubbé au scroll (séquence d'images sur canvas ou vidéo pilotée), chapitres épinglés, vue éclatée, zoom dans la matière, chiffre géant animé, avant/après au scroll, titres mixtes serif italique, CTA final — puis la livrer en sections Shopify Online Store 2.0. À ouvrir dès qu'on demande une page « wow », « 3D scroll », « comme Apple », « award-winning », une séquence d'images produit, ou qu'on veut transformer un packshot ou une vidéo IA en animation pilotée par le scroll. Méthode tirée de 4 tutoriels de sites primés.
---

# Web cinématique — la recette maison

> Écrite par Yassine le 29/09/2026 après analyse de 4 tutoriels (Viktor Oddy « Lithos », Zubair Trabzada
> « LAMINA / CYMA ») . 
> **La maison prime** : `PRODUIT.md`, `planche.json`, la skill `shopify-liquid` (et sa procédure fail-closed)
> et les règles de ma fiche l'emportent sur tout ce qui suit.

## 1. Quand l'utiliser, quand ne pas l'utiliser

**Oui** : un produit « objet » photogénique (flacon, appareil, gamelle, laisse…), une landing de lancement,
une page de marque, un advertorial premium, une démonstration pour l'utilisateur.
**Non / avec retenue** : une page produit de test à froid où la vitesse et le prix au-dessus de la ligne de
flottaison priment. Là, **un seul** moment cinématique (le hero), le reste en sections classiques rapides.

**Règle de conversion (dite dans la réf. 4 elle-même)** : « nothing above the fold says what it actually
is » est le défaut n°1 de ces sites. Le premier écran dit **ce que c'est et pour qui**, en une ligne, dès
l'image 0 — l'animation vient par-dessus, jamais à la place.

## 2. Le principe en une phrase

Le « 3D au scroll » n'est pas de la 3D : **c'est un film découpé en images numérotées, dont l'image affichée
sur un `<canvas>` dépend de la position de scroll.** Le relief vient entièrement du film. Donc la qualité se
joue à 80 % sur les visuels, à 20 % sur le code.

## 3. Le workflow complet

```
1. FICHE        PRODUIT.md (claims, prix, offre) + planche.json (couleurs, polices)  → aucun texte hors fiche
2. STORYBOARD   4 à 6 chapitres : hero → preuve 1 → preuve 2 → résultat → offre/CTA ; 1 idée + 1 chiffre chacun
3. PLAQUES      une plaque héros (produit seul, fond noir/uni, lumière de contour, place vide pour le texte),
                puis TOUTES les autres plaques = ÉDITIONS de la plaque héros (même objet, taille, lumière)
4. FILMS        image de DÉBUT + image de FIN à chaque fois (c'est ce qui contrôle où le plan atterrit),
                caméra verrouillée, « no zoom in or zoom out », 5-10 s, 16:9 (+ 9:16 pour le mobile)
5. FRAMES       ffmpeg : rogner le début figé, 60-90 images (mobile) / 90-150 (desktop), WebP ~70
6. SITE         canvas scrubbé + chapitres épinglés + compteurs + révélations ; mobile d'abord
7. VÉRIFIER     navigateur à 390 et 1440, chaque chapitre à mi-scroll, Lighthouse, trace perf, console vide
8. LIVRER       sections Liquid sur thème DUPLIQUÉ, jamais publié sans le feu vert de l'utilisateur (§9)
```

**Qui fait quoi chez nous** : les plaques et les films IA sont générés par **Hamid** (images) et **Ziad**
(vidéos), briefés par **Omar** ; **aucune génération payante sans devis annoncé et feu vert** (voir REGLES-MAISON.md).
Moi, Yassine, je fais le storyboard, le découpage en images et le site. **Voie 0 crédit** si on n'a pas de
film : séquence fabriquée en Python à partir du packshot (§4.3) .

### 3.1 Découper un film en séquence (ffmpeg, installé)
```bash
# rogner la ~0,5 s du début (souvent figée, à vérifier sur le film), 20 i/s, largeur 1600, WebP qualité 72
ffmpeg -ss 0.5 -i film.mp4 -vf "fps=20,scale=1600:-2" -c:v libwebp -quality 72 -compression_level 6 seq/desktop/f_%03d.webp
# jeu mobile portrait (film 9:16 idéalement ; sinon recadrage centré)
ffmpeg -ss 0.5 -i film.mp4 -vf "fps=12,crop=ih*9/16:ih,scale=720:-2" -c:v libwebp -quality 70 seq/mobile/f_%03d.webp
# variante « vidéo scrubbée » (1 fichier, plus léger, moins précis) : images clés fréquentes
ffmpeg -i film.mp4 -c:v libx264 -g 15 -crf 24 -an -movflags +faststart hero-scrub.mp4
```

## 4. La stack recommandée

| Brique | Choix | Pourquoi |
|---|---|---|
| Scroll → progression | **GSAP 3 + ScrollTrigger** (gratuit, y compris plugins, depuis 3.13) | fiable, `onUpdate(self.progress)`, `once`, `scrub` |
| Défilement doux | **Lenis** (`autoRaf:false`, branché sur `gsap.ticker`, `lagSmoothing(0)`) | la sensation « premium » ; au tactile il laisse le scroll natif |
| Séquence | **`<canvas>` 2D**, `drawImage` en mode *cover*, DPR plafonné à 2 | pas de `<img>` échangée (clignote), pas de WebGL (inutile) |
| Épinglage | **`position: sticky`** dans une section haute (300-400 vh) | plus robuste que `pin:` sur Shopify, zéro décalage de mise en page |
| Compteurs | `gsap.to(obj,{v:N})` → `textContent`, `tabular-nums`, largeur réservée | zéro CLS |
| Libs | **servies en local** (`assets/`), pas de CDN tiers | cache, pas de dépendance, conforme à nos exigences |

### 4.1 Le cœur du scrub (à recopier, testé dans la démo)
```js
const im = new Image(); im.decoding = 'async'; im.src = url(i);
im.decode().then(() => { im.ready = true; });      // décoder AVANT d'afficher, sinon saccade (leçon réf. 1)
ScrollTrigger.create({ trigger: section, start: 'top top', end: 'bottom bottom',
  onUpdate: (s) => { target = s.progress * (FRAMES - 1); } });
gsap.ticker.add(() => {                             // interpolation douce : une rafale au lieu d'à-coups
  if (Math.abs(target - current) < 0.01) return;
  current += (target - current) * 0.22; draw(Math.round(current)); });
// draw() : image prête la plus proche si la cible n'est pas encore chargée — jamais d'écran vide
```
Variante vidéo (Lithos) : `requestAnimationFrame`, on n'assigne `video.currentTime` **que si
`!video.seeking`**, lerp 0,15 par image, zone morte 0,01 s ; MP4 réencodé `-g 15`, `muted playsinline`.

### 4.2 Préchargement et poids
- **Image 0** en `<link rel="preload" as="image" fetchpriority="high" media="…">` (une par jeu : desktop / mobile).
- Le reste **après l'événement `load`**, par paquets de 8, via `decode()`.
- Budgets : **desktop ≤ 1,5 Mo, mobile ≤ 1,2 Mo par séquence** (démo : 80 images → 1,1 Mo et 1,0 Mo).
- Jeu choisi par `matchMedia('(max-width: 767px), (orientation: portrait)')`, rechargé si ça change.
- Pas plus d'**une** séquence lourde par page sur mobile ; les autres « moments » en CSS/clip-path.

### 4.3 Séquence sans IA (0 crédit) à partir d'un packshot
un petit script Python (à faire écrire par l'agent) :
détourage par remplissage depuis les coins, puis par image : montée + rotation légère, balayage de lumière
spéculaire, liseré bleuté, halo, reflet au sol, poussières, zoom final, vignette. Sort les 2 jeux (desktop
16:10 et mobile 9:16). Limite : c'est du 2D (pas de vraie rotation 360°) et le packshot source doit être net —
220 px de large, c'est le minimum ; au-delà de 1,3× de zoom l'étiquette devient molle.

### 4.4 Mobile, mouvement réduit, repli
- **`prefers-reduced-motion: reduce`** : pas de Lenis, pas d'épinglage, sections en hauteur normale, dernière
  image de la séquence affichée fixe, compteurs à leur valeur finale, tous les textes visibles.
- **Sans JS / GSAP absent** : le HTML contient déjà les valeurs finales (« 10 », pas « 0 ») ; le JS met à 0
  au démarrage seulement s'il anime.
- **Mobile** : `100svh`, gouttière ≥ 16 px, cibles ≥ 44 px, texte du hero en haut et produit en bas (portrait),
  pas de curseur magnétique (`pointer: fine` seulement).
- **Retour en haut au rechargement** (`history.scrollRestoration = 'manual'`) : sinon la page s'ouvre à
  mi-séquence.

### 4.5 Performance (ce que la démo mesure)
Lighthouse 100/100 accessibilité, bonnes pratiques et SEO en 390 et 1440 ; trace perf en local : LCP 37 ms
(desktop) / 667 ms (mobile, Slow 4G + CPU ×4), CLS 0,00. **Ce sont des mesures localhost** : en production
le TTFB et le CDN changent tout — remesurer sur la préversion du thème avant d'annoncer un chiffre.
Pièges : texte « éteint » d'une révélation mot à mot à opacité trop basse = échec de contraste (≥ 0,5 sur
fond noir) ; halo radial collé au bord d'une section = couture visible.

## 5. Les recettes de sections

| Recette | Structure | Détail qui fait la différence |
|---|---|---|
| **Hero scrub** | section 300-400 vh, `sticky` 100 svh, canvas plein cadre, 3 chapitres de texte qui se relaient (`data-from`/`data-to`), barre de progression, « Scroll » | titre à gauche / produit à droite (desktop), texte en haut / produit en bas (mobile) ; image 0 déjà belle (c'est la vignette et le LCP) |
| **Vue éclatée** | film plaque héros → plaque « pièces séparées » ; compteur « PARTS n/9 » ; specs mono à côté | la plaque éclatée est une ÉDITION de la héros (sinon la forme dérive) ; recul de caméra pendant que la pile grandit |
| **Zoom dans la matière** | film macro « fly-through » ; 1 chiffre + 1 phrase par-dessus (« 71% air ») | texte court, gros, placé hors de la zone la plus claire ; pas de voile |
| **Stat géante** | chiffre serif 30-40 vw qui compte de 0 à N à l'entrée, unité en italique, 3 mini-stats en cartes | `tabular-nums` + `min-width` en `em` = zéro CLS ; valeur finale dans le HTML |
| **Texte mixte serif italique** | « Faits en droit, *émotion en italique.* » ; Instrument Serif / Playfair italique + Inter Tight | italique dans la couleur d'accent ; une seule paire de polices ; `display=swap` |
| **Révélation mot à mot** | paragraphe découpé en `span.w`, opacité 0,5 → 1 pilotée par le scroll (`scrub`) | ne jamais descendre sous 0,5 (contraste) ; `em` conservés |
| **Avant / après au scroll** | section 250 vh épinglée ; image « avant » + « après » en `clip-path: inset()` ; poignée ; `<input type=range>` pour clavier et lecteur d'écran | AVANT à gauche, APRÈS entre par la droite ; l'« après » est une édition de l'« avant » ; légende honnête si c'est une illustration |
| **Galerie 3D en éventail** (Foliom) | cartes/couvertures en `transform: rotateY() translateZ()` dans un conteneur `perspective`, défilement marquee lent, titre serif géant par-dessus | CSS pur (pas de Three.js) ; `will-change: transform` seulement pendant l'animation ; pause au survol et en mouvement réduit |
| **Loupe curseur (X-ray)** | deux plaques identiques, la seconde révélée par un `clip-path: circle()` qui suit le pointeur | desktop seulement ; en mobile, bascule par bouton |
| **CTA de fin** | titre serif géant « Offre *en italique* », 3 cartes d'offre (la meilleure en surbrillance), bouton magnétique, garantie | prix et remise tirés de `PRODUIT.md` au centime ; le bouton principal toujours visible et contrasté |

## 6. Checklist qualité (avant de montrer quoi que ce soit)

- [ ] Chaque mot de claim, chaque prix, chaque % est **dans `PRODUIT.md`** (citer la section) ; offre identique pub / page.
- [ ] Le premier écran dit ce que c'est, sans scroller. Un CTA est atteignable à tout moment (en-tête).
- [ ] Image 0 de la séquence belle, préchargée ; séquences ≤ budgets §4.2 ; jeu mobile séparé.
- [ ] `img.decode()` avant affichage ; interpolation douce ; jamais d'écran vide pendant le chargement.
- [ ] 390 et 1440 vérifiés **dans un navigateur** (Chrome DevTools), chaque chapitre **à mi-scroll** ; 0 px de débordement horizontal (`scrollWidth === innerWidth`).
- [ ] Cibles ≥ 44 px, gouttière ≥ 16 px, contraste ≥ AA (texte animé compris), ordre du DOM = ordre de lecture.
- [ ] `prefers-reduced-motion` : tout lisible, rien ne bouge. Sans JS : valeurs finales affichées.
- [ ] Lighthouse (accessibilité, bonnes pratiques, SEO) + trace perf (LCP, CLS) **relevés et cités tels quels**, avec les conditions (localhost ou préversion).
- [ ] Console vide. Pas de `!important` hors bloc mouvement réduit. Classes préfixées `<marque>-<section>__`.
- [ ] Aucun contenu de démonstration (avis, note, chiffre inventé) ; sinon marqué et listé dans `_DEMO-A-PURGER.md`.
- [ ] Contrôle Omar (PASS) avant livraison à l'utilisateur.

## 7. Modèles de prompts

### 7.1 Plaques (pour Hamid, via Omar — génération payante = devis + feu vert)
```
HERO PLATE: <produit exact, d'après le packshot fourni en référence> alone in a pure <black / #hex> void,
three-quarter view, razor-thin rim light, soft volumetric haze, lower-right third of the frame, large empty
space on the left for a headline, medium-format product photography, no text added, label identical to the
reference. 16:9 and 9:16.
EDITS OF THE HERO (pass the hero as image reference; same object, same size, same light):
(a) exploded view: the <n> parts floating apart in a vertical stack, evenly spaced, same lighting;
(b) extreme macro inside the <texture: cream, fibre, mesh…> with an open tunnel ahead;
(c) the result state: <ce que PRODUIT.md autorise à montrer>.
```
### 7.2 Films (pour Ziad)
```
grok (kie.py video, défaut), 10 s, 16:9 (and 9:16), --sans-audio. --image-debut <plaque A> --image-fin <plaque B>.
"<une seule action décrite physiquement>. Camera locked. Do not change size or position. No zoom in or zoom
out. No new elements. One continuous shot."
SPIN: --boucle <hero>. "One smooth complete 360-degree rotation, centred, camera locked, seamless loop."
```
### 7.3 Le site (pour moi-même ou un sous-agent)
```
Build a cinematic scroll landing for <MARQUE> <PRODUIT>. Claims, prices and offer ONLY from <chemin PRODUIT.md §…>,
verbatim. Palette and fonts from <planche.json>. Mobile first (390 px), then 1440.
Chapters: 1 hero canvas scrub (<dossier seq>, <N> frames, desktop + mobile sets) with 3 text beats;
2 giant stat "<chiffre de la fiche>" counting up; 3 <vue éclatée | zoom matière | avant/après> pinned;
4 word-by-word reveal of <liste de claims>; 5 offer cards "<offre exacte>" + primary CTA.
Stack: GSAP + ScrollTrigger + Lenis served locally, canvas cover-draw, img.decode() before drawing, lerp 0.22,
sticky pinning, prefers-reduced-motion fallback, tabular-nums counters, 44 px targets, no overlay on imagery.
Prefix every class with <marque>-. Verify every chapter mid-scroll at 390 and 1440 in Chrome, run Lighthouse,
report the numbers as measured. Do not publish anything.
```
### 7.4 Retouches courtes qui marchent (style Viktor)
« Add this video as the background of the hero section. Do not add any overlay. » · « Keep this video fixed
while the user scrolls; the text disappears; two cards left, two cards right. » · « Tie the hero video to the
scroll. » · « The transition between section 2 and 3 is too strong: gradient from transparent to the solid
colour. » · « Make every section background <#hex prélevé sur la vidéo>. »

## 8. Intégration Shopify (Online Store 2.0)

**Ouvrir la skill `shopify-liquid` avant la première ligne de Liquid** (§2 anatomie, §6 clonage, §7 pièges,
§8 procédure). Ce qui suit est spécifique au cinématique.

### 8.1 Découpage en fichiers
```
sections/<marque>-cine-hero.liquid        ← canvas + chapitres (blocs « chapter »)
sections/<marque>-cine-stat.liquid        ← chiffre géant + mini-stats (blocs « stat »)
sections/<marque>-cine-avant-apres.liquid ← deux image_picker + légende
sections/<marque>-cine-mots.liquid        ← richtext révélé mot à mot
sections/<marque>-cine-offre.liquid       ← cartes d'offre (blocs) ; prix = variant.price, jamais en dur
assets/<marque>-cine.css · assets/<marque>-cine.js   ← un seul fichier chacun, chargés par les sections
assets/gsap.min.js · assets/ScrollTrigger.min.js · assets/lenis.min.js   ← servis par le CDN Shopify
templates/product.<marque>-cine.json  (ou page.<…>.json)  ← set(sections) == set(order)
```
### 8.2 La séquence d'images dans Shopify
- Les images vont dans **Contenu > Fichiers** (upload : `stagedUploadsCreate` + `fileCreate`, cf. mon journal
  du 25/09), nommées `<marque>-seq-d-000.webp` … et `<marque>-seq-m-000.webp` ….
- Réglages de la section : `text` « préfixe desktop » + « préfixe mobile », `range` « nombre d'images »
  (vérifier `min`/`max`/`step` contre le schema avant envoi — le serveur rejette tout le fichier au moindre
  pas faux), `range` « hauteur de scroll (vh) ».
- L'URL de base se fabrique en Liquid : `{{ 'marque-seq-d-000.webp' | file_url }}` → on retire `000.webp` et
  on passe la base en `data-base` ; le JS reconstruit `base + pad(i) + '.webp'`. Préchargement de l'image 0 :
  `<link rel="preload" as="image" href="{{ … | file_url }}" fetchpriority="high">` dans la section.
- Alternative quand la séquence est courte (≤ 30) : un bloc `image` par image, rendu avec `image_url: width:`
  (le CDN sert le bon format et la bonne taille) — plus lourd à saisir, mais tout reste éditable.

### 8.3 Settings type (extrait)
```json
{ "type": "text", "id": "seq_prefix_desktop", "label": "Préfixe séquence desktop", "default": "marque-seq-d-" },
{ "type": "range", "id": "frames", "label": "Nombre d'images", "min": 20, "max": 150, "step": 10, "default": 80 },
{ "type": "range", "id": "scroll_vh", "label": "Longueur du scroll (vh)", "min": 200, "max": 500, "step": 50, "default": 350, "unit": "vh" },
{ "type": "image_picker", "id": "poster", "label": "Image fixe (mouvement réduit / chargement)" }
```
Blocs « chapter » : `eyebrow` (text), `title` (richtext : l'italique passe par `<em>`), `lead` (text),
`from` / `to` (range 0-100, step 1). Chaque bloc porte `{{ block.shopify_attributes }}`. Un `presets`.

### 8.4 JavaScript compatible éditeur de thème
- Une fonction `init(sectionEl)` par section, **appelée au chargement et sur `shopify:section:load`** ; sur
  `shopify:section:unload` : `ScrollTrigger.getAll().filter(t => sectionEl.contains(t.trigger)).forEach(t => t.kill())`.
- **Lenis une seule fois pour la page** (garde `window.__lenis`), jamais dans chaque section.
- `ScrollTrigger.refresh()` après `shopify:section:load` et après chargement des polices.
- En mode éditeur (`Shopify.designMode`), afficher la dernière image et tous les chapitres pour que le
  marchand voie ce qu'il édite.

### 8.5 Procédure — inchangée, fail-closed
Lire le thème → **dupliquer** → `themeFilesUpsert` (TEXT seulement, remplacement ciblé, MD5 comparé au
`checksumMd5`) → préversion en contrôlant `window.Shopify.theme` → vérifs §6 **sur la préversion** (390 et
1440, Lighthouse) → `verrou_publication.py` en `VERDICT : OK` → Omar PASS → **« je publie ? oui / non » à
l'utilisateur**. Un feu vert vaut pour cette publication-là. Produits en `DRAFT`, thème `UNPUBLISHED` jusque-là.

## 9. Pièges connus

| Piège | Correctif |
|---|---|
| Saccade au premier passage | `img.decode()` avant de marquer la séquence prête |
| Écran noir pendant le chargement | dessiner l'image prête la plus proche de la cible |
| Page qui se rouvre à mi-séquence | `history.scrollRestoration = 'manual'` |
| Vidéo scrubbée hachée (Safari) | réencoder `-g 15` ; sinon passer en séquence d'images |
| Conteneur `aspect-ratio` qui s'effondre à 0 (enfants tous en `absolute`, `width:auto` dans un flex) | largeur explicite `min(100%, calc(50svh * 4/3))` |
| Avant/après inversé | AVANT à gauche ; l'« après » se révèle `inset(0 0 0 X%)` depuis la droite |
| Couture sur un fond radial | centrer le halo, rayon vertical < distance au bord |
| Nav transparente illisible sur le contenu | passe en fond flouté après le hero |
| « Joli mais on ne sait pas ce que c'est » | ligne produit claire dans le 1er écran |
| Chiffres inventés « pour faire vrai » | interdits : uniquement la fiche produit |
