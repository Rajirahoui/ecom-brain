---
type: maquette
titre: "PIZZA — maquette pizzeria napolitaine"
statut: v7
created: 2026-09-21
updated: 2026-09-21
tags: [maquette, portfolio, design]
---

# PIZZA — maquette pizzeria (démonstration portfolio)

Page d'accueil seule, hors Shopify, hors pipeline usine. Objet : montrer un niveau
d'exécution front à quelqu'un qui demande « tu sais faire un site ? ».

Ouvrir `index.html` — aucun serveur, aucun build. GSAP, ScrollTrigger et Lenis
viennent du CDN : **il faut être connecté**. Hors ligne, la page se dégrade
proprement (tout le contenu s'affiche, sans animation).

## Direction, et d'où elle vient

La v1 était crème + serif Fraunces + terre cuite — la signature exacte des pages
générées par IA. Refusée, à juste titre. La direction actuelle est bâtie sur des relevés
faits dans le CSS de vrais vendeurs de pizza :

| Marque | Palette relevée |
|---|---|
| [Pizza Pilgrims](https://www.pizzapilgrims.co.uk) | `#00572e` vert bouteille · `#003019` · `#fff4d8` crème |
| [Big Mamma](https://www.bigmammagroup.com) | `#321108` brun noir · `#fffdf4` · `#bf1422` rouge profond |
| [Roberta's](https://www.robertaspizza.com) | `#050505` noir · `#25fc54` vert acide |
| [Crav Burgers](https://www.cravburgers.shop/) | crème · rouge pur saturé · jaune |

Aucun n'emploie de serif élégant. D'où : **vert bouteille dominant, rouge tomate,
crème chaude, noir charbon, jaune croûte**, et **Alfa Slab One** en display —
un slab de poster, pas un serif de luxe. Texte courant en **Chivo**.

Structure et gestes repris de Crav, relevés en descendant sa page : titres en
contour blanc, mascotte autocollant, photos inclinées qui se chevauchent, vagues
organiques entre les sections, photo plein cadre en appétit.

## Fichiers

| Fichier | Rôle |
|---|---|
| `index.html` | structure, sprite SVG des ingrédients, mascotte |
| `style.css` | jetons, typographie, mises en page |
| `app.js` | générateur de pizzas, scènes de procédé, particules, animations |
| `PROMPTS-CODEX.md` | les 16 prompts photo prêts à coller, un par emplacement |
| `CREDITS.md` | origine des dix-sept visuels |
| `fetch_images.mjs` | récupère des candidats photo libres via Openverse, sans clé |
| `img/` | les dix-sept visuels servis, originaux dans `img/_src/` |

## Dix-sept visuels générés par Codex

Toutes les images de la page sont générées, une par emplacement, par Codex
(ChatGPT.app) via `_Scripts/codex_image.sh` : chat neuf, consigne collée,
Codex écrit le fichier dans le dépôt. Détail : `CREDITS.md`.

Servi en JPEG 1400 px qualité 78 (~7 Mo au total) ; les PNG d'origine restent
dans `img/_src/`. La mascotte reste en PNG pour sa transparence.

**Ce qui reste dessiné** : la pizza de la section assemblage, qui a besoin de
couches séparées que le scroll révèle une par une. Les générateurs SVG
(`buildPizza()`, `SCENE[...]`) restent en place comme repli : un fichier image
absent et la scène dessinée reprend sa place sans casser la page.

Ajouter une pizza : une entrée dans `MENU` (`app.js`), une image dans `IMG`.

## Sections et animations

| # | Section | Fond | Animation |
|---|---|---|---|
| 0 | Loader | vert | **c'est le défilement qui charge** : la molette remplit la barre, la part avance le long du rail, le rideau s'ouvre à 100 %. Le geste se poursuit naturellement dans la page. Doigt, glissement de la part et clavier acceptés aussi. Filet : au bout de 11 s sans geste, la barre se termine seule |
| 1 | Hero | crème | titre découpé, contour qui se remplit, **`brucia` se décode** en caractères aléatoires avant de se fixer, pizza élastique, mascotte, parallaxe souris ; épinglé : les moitiés du titre s'écartent, la pizza grossit et tourne |
| 2 | **Manifeste** | crème | **surlignage mot par mot au scroll** — chaque mot passe de l'encre pâle à l'encre pleine · deux mots portent un **aperçu flottant** qui suit le curseur |
| 3 | Assemblage | vert | épinglée sur 380 %, scrub : ingrédients qui volent et se posent, couches révélées une par une, **tracé SVG qui se dessine** et allume ses quatre points d'étape, farine en particules Canvas |
| 4 | Bandeaux | rouge + jaune | deux marquees en sens opposés, vitesse et sens pilotés par la vélocité |
| 5 | Le procédé | noir | **cartes qui s'empilent** — chaque tuile se colle sous la précédente, recule et s'assombrit quand la suivante se pose · **odomètres** : les chiffres roulent, réversibles au scrub · braises en particules |
| 6 | La carte | crème | **rail horizontal épinglé** — le scroll vertical pousse les six pizzas de côté · filtre à pastille glissante · hover : lévitation et passage au vert. Redevient vertical sous 861 px |
| 7 | Le four | noir | reveal `clip-path`, titre mot par mot, braises, parallaxe |
| 8 | Galerie | vert | **rangée tirable à la main** avec inertie · **traînée d'images au curseur** · `NAPOLI` géant en contour qui défile derrière |
| 9 | Le lieu | crème | horaires calculés (jour courant, état ouvert/fermé réel), plan SVG en parallaxe |
| 10 | Réserver | rouge | labels flottants, bouton magnétique |
| 11 | Footer | noir | `PIZZA` géant en contour, révélé en parallaxe |

Transverse : **inclinaison à la vélocité** du scroll sur les cartes · **accord de teinte** — l'en-tête, le curseur et la barre de progression prennent la couleur de la section traversée · curseur personnalisé à libellé · grain film · scroll inertiel Lenis.

Vagues SVG entre les sections, qui s'étirent au scroll.

## Lisibilité pendant les animations rapides

Les petits textes devaient rester lisibles même quand une séquence passe vite.
Quatre réglages, tous mesurés sur le même défaut :

- **l'inclinaison à la vélocité ne touche plus aucun texte** — uniquement les
  visuels (`.pcard__img`, `.tile__media`, `.shot > div`), et son amplitude
  descend de ±7° à ±3,5° ;
- **plafond du bandeau abaissé** de ×8 à ×3,4 : au-delà les mots devenaient
  illisibles ;
- **étapes de l'assemblage en `overwrite`** : sans ça, un scroll rapide laissait
  deux textes à mi-opacité en même temps ;
- **gris sourds remontés** — `--on-cream-3` de .34 à .5, `--on-dark-3` de .34 à
  .56, `--on-dark-2` de .66 à .76, encre pâle du manifeste de .15 à .26.

## Le « brucia » qui tremblait

Le décodage remplaçait le mot entier à chaque image. Les lettres d'Alfa Slab
n'ayant pas la même chasse, le mot se remesurait soixante fois par seconde et
tremblait. Corrigé : **une case par lettre, largeur figée sur la lettre finale**,
mesurée après insertion. Le décodage est aussi devenu un poseur de progression
piloté par la timeline, au lieu d'une tween autonome qui démarrait avant l'heure.

## Le verrou de défilement

Défaut relevé en v2 : la molette passée **pendant** le loader faisait démarrer la
page au milieu, et un rechargement restaurait la position précédente. Trois causes
cumulées, corrigées ensemble :

1. `overflow:hidden` était posé sur `body` seul — or c'est `<html>` qui porte le
   défilement ici, donc rien n'était verrouillé. Mesuré : `scrollHeight = 13 599`
   pendant le loader au lieu de `900`.
2. Lenis était instancié **en marche**. Il accumulait la molette et repartait de
   là une fois le loader parti.
3. `history.scrollRestoration` était sur `auto`.

Correctif : `scrollRestoration = 'manual'` posé en ligne dans le `<head>` avant
tout rendu · verrou sur `html` **et** `body` · `lenis.stop()` à la construction,
`start()` seulement à la fin du loader, après un `scrollTo(0, 0)`.

Vérifié à la sonde : hauteur `900` pendant le loader, `scrollY = 0` après huit
coups de molette, `scrollY = 0` à la sortie.

## Garde-fous appliqués

- `prefers-reduced-motion` : loader supprimé, tout visible, aucune animation.
- Sans JavaScript ou CDN injoignable : contenu complet affiché.
- **Zéro avis client, zéro note, zéro compteur de ventes, zéro fausse rareté.**
  La preuve repose sur les chiffres du procédé, qui se vérifient.
- **Aucune charcuterie de porc** à la carte.
- Aucun visage, aucune personne représentée — y compris dans les prompts photo.
- Le formulaire n'envoie rien et le dit.
- Adresse, téléphone et année de fondation sont **fictifs** : c'est une maquette.

## Contrôle

Les captures pleine page ne rendent pas les sections épinglées. Le script de
contrôle capture le viewport à plusieurs positions de scroll et relève la console :

```
STOPS="0,.25,.5,.75,1" node <scratchpad>/check.mjs "file:///…/index.html" <dossier> 1440
```

Vérifié le 2026-09-21 en 1440 px et 390 px : aucune erreur console, aucun
débordement horizontal, huit pizzas rendues, loader retiré, verrou de défilement
actif pendant le chargement.
