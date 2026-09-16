---
type: methode
title: Recette maquette — canvas Claude Design
cerveau: TECHNIQUE
updated: 2026-09-07
tags: [design, maquette, claude-design, artboards, prototype, mobile]
---

# 🎨 Recette maquette (Claude Design)

> **Mission.** Passer d'un teardown concurrent à une maquette cliquable que Raji valide avant qu'une ligne de Liquid soit écrite.
> **Entrées** : teardowns ([[03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Teardown concurrents (recette)]]), `BRIEF NICHE` § 0 et § 9 quand il existe, palette et typo ([[03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Design_et_UX/Design tokens]]).
> **Sortie** : un canvas publié, plus les artboards versionnés dans `Niches/<niche>/maquette-src/`, qui alimentent ensuite [[03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Configuration_Shopify/Code_Theme_Liquid]].
> **Étape du pipeline** : 4, blueprint design. Gate Brand + CRO, appliqué pendant, pas après.
> **Hub du cerveau** : [[03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/00_Cerveau TECHNIQUE]].

---

## 1. Le pipeline, quatre gestes

1. **Un fichier `.dc.html` par artboard**, écrit à la main dans `Niches/<niche>/maquette-src/`. Un artboard = une page à une largeur : `Main` (accueil desktop 1440), `Mobile` (390), `Fiche`, `FicheMobile`. Le nom du fichier est l'identité de l'artboard, il ne se renomme pas.
2. **`canvas.json`** pose la grille : `x`, `y`, `w`, `h` par artboard, `pages` pour séparer accueil et fiche, `launch` pour choisir la page d'ouverture, `annotations` pour les notes collantes.
3. **Assemblage** par le script du skill `design` (`seed-canvas.mjs --template … --artboard … --canvas canvas.json`), puis `--check` qui vérifie que la page parse.
4. **Publication** en artifact. Republier le même chemin garde la même URL — c'est ce qui permet d'itérer sans multiplier les liens chez Raji.

## 2. Le rendu de contrôle — indispensable, et non fourni

Un `.dc.html` ne s'affiche **pas** hors de l'éditeur : son runtime est injecté au moment du rendu. On ne voit donc pas son propre travail avant Raji, ce qui est intenable sur une page de 7 000 px.

`Niches/luminaires/maquette-src/render.mjs` résout ça : il exécute `renderVals()`, développe `sc-for` / `sc-if` / `{{holes}}`, et sort une page autonome que Chrome capture en mode headless.

```bash
node render.mjs Fiche.dc.html /tmp/f.html
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new \
  --hide-scrollbars --force-device-scale-factor=0.5 --window-size=1440,7600 \
  --screenshot=/tmp/fiche.png "file:///tmp/f.html"
```

> [!warning] Le rendu de contrôle est du code, il a ses propres bugs
> Sa première version appariait `</sc-for>` par regex non-greedy. Sur des boucles imbriquées — une liste de cartes dont chaque carte contient une liste de lignes — elle fermait la mauvaise balise et **supprimait deux sections entières** sans rien signaler. Une capture fausse est pire que pas de capture.
> Correctifs retenus : appariement des balises par comptage d'imbrication, et **refus de produire la page** s'il reste un `sc-for`, un `sc-if` ou un `{{` après expansion.

Le JavaScript injecté dans la page ne s'exécute pas en headless sur `file://` — un diagnostic de mise en page doit passer par du CSS, pas par un script.

## 3. Les cinq pièges qui coûtent une session

| Symptôme | Cause | Correctif |
|---|---|---|
| Un élément centré part sur le côté | une animation d'entrée qui finit sur `transform: none` **écrase** le `translateX(-50%)` inline qui assure le centrage | des keyframes dédiées qui conservent le décalage : `from { transform: translateX(-50%) translateY(20px) } to { transform: translateX(-50%) }` |
| Toute la page se déforme quand on ajoute une bande défilante | `width: max-content` dans une colonne de grille : une colonne refuse par défaut de descendre sous la largeur de son contenu | `minmax(0, 1fr)` sur la colonne **et** `min-width: 0` sur son contenu |
| Une bande scrollable élargit la page | même cause, dans une colonne flex | `min-width: 0; width: 100%; box-sizing: border-box` sur le conteneur à `overflow-x: auto` |
| Le menu mobile s'ouvre à la taille de la fenêtre, pas du téléphone | `position: fixed; inset: 0` se cale sur le viewport, pas sur l'artboard | `position: fixed; top: 0; bottom: 0; left: 50%; transform: translateX(-50%); width: 390px` |
| Une bande vide en bas de l'artboard, ou une page coupée | `h` dans `canvas.json` ne redimensionne rien : le surplus peint le fond, le déficit **coupe** | mesurer la hauteur réelle par capture, puis recaler `h` |

## 4. Voir à taille réelle

`"expand": "fill"` dans `canvas.json` fait qu'un artboard déplié occupe la fenêtre et **défile**, au lieu d'être réduit pour tenir en entier — c'est la différence entre juger une page et regarder une vignette.

Il impose une racine fluide : `width: 100%; max-width: 1440px; margin: 0 auto` en desktop, `width: 390px; margin: 0 auto` en mobile avec un fond de page contrasté, qui donne l'aspect d'un téléphone posé sur une table.

## 5. Ce qu'on ne copie jamais à un concurrent

Un teardown sert à prendre une **structure**, pas un texte ni une pratique. Deux lignes rouges, dans les deux cas non négociables :

- **Le texte d'un autre.** Une reformulation trop proche compte. Repéré et réécrit sur luminaires : un hero disait « pour ce que le temps leur fait » quand la référence écrivait « des matériaux que le temps sublime ». Motif : `00_CERVEAU_MERE/01_Constantes_Operateur` § 2 bis axe 2 — c'est le travail d'un autre, que ça se voie ou non.
- **Les leviers interdits**, même quand ils font la conversion du modèle : prix barré et « Économisez X € », badge de remise permanent, compte à rebours, notes et témoignages sans client. Ils tombent sous `00_CERVEAU_MERE/04_Conformité HALAL` et sous la directive Omnibus.

Ce qui les remplace, et qui a tenu : une section **Engagements** qui écrit les pratiques qu'on s'interdit, un emplacement d'avis **vide et assumé**, et la **garantie légale de conformité** (2 ans, France comme Belgique) au lieu d'une garantie commerciale non souscrite.

## 6. Ce qui vaut d'être repris d'une fiche qui convertit

Ordre validé sur luminaires, tiré de deux références françaises :

1. La spec décisive **dans le titre** (`[NOM] — Ø 48 cm | Travertin`), pas enterrée dans les caractéristiques
2. Une mention d'avis honnête à la place des étoiles
3. Le prix, seul
4. **Quatre puces bénéfice** qui parlent de la scène, pas du produit — chacune désamorce une peur
5. Les badges de spec
6. Sélecteurs, puis bouton **portant le prix**
7. Moyens de paiement collés au bouton
8. **Une garantie ciblée sur l'objection n° 1 de la catégorie**, pas une garantie générique
9. Trois cartes déroulantes : Description, Expédition et retours, Garantie
10. Une bande de réassurance **pleine largeur** qui défile, jamais enfermée dans la colonne d'achat
11. Juste après le fold : **la preuve de la promesse** — pour un luminaire, un simulateur qui redessine la pièce au bon diamètre au-dessus d'une table de 160 cm, avec un verdict écrit

Le point 11 est le vrai différenciateur : aucun des huit concurrents relevés ne démontre sa promesse au-dessus de la ligne de flottaison.

## 7. Avant de présenter

1. Zéro `sc-for`, `sc-if` ou `{{` résiduel après expansion — le rendu de contrôle le refuse tout seul
2. Balises `<div>` appariées dans chaque artboard
3. Aucun trou du template sans valeur dans `renderVals()`
4. Une capture pleine page par artboard, **regardée**
5. Une capture du haut à taille réelle, où les défauts de centrage se voient
6. Les surcouches (menu, recherche, panier, zoom) capturées ouvertes, en forçant l'état à `true` dans une copie de travail
7. Les valeurs inconnues restent en `[PLACEHOLDER]` visible — jamais un prix, un délai ou une note inventés
