---
type: credits
titre: "PIZZA — origine des visuels"
created: 2026-09-21
updated: 2026-09-21
---

# Origine des visuels

**Les dix-sept images de la page sont générées par Codex** (ChatGPT.app,
bundle `com.openai.codex`), le 2026-09-21, une par emplacement, un chat neuf par
image. Aucun droit de tiers, aucune attribution à porter.

Pilotage : `_Scripts/codex_image.sh`. Chaque appel ouvre un chat neuf par le menu
Fichier, colle la consigne depuis le presse-papiers et l'envoie. Codex écrit le
fichier lui-même dans le dépôt — on ne récupère rien à l'écran, on surveille le
disque.

| Emplacement | Fichier |
|---|---|
| héros | `img/pizza-hero.jpg` |
| les six pizzas | `img/pizza-margherita.jpg` · `-marinara` · `-quattro` · `-diavola` · `-ortolana` · `-tartufo` |
| procédé | `img/chambre-froide.jpg` · `img/braises.jpg` · `img/pizza-four.jpg` |
| le four | `img/four-bouche.jpg` |
| galerie | `img/mains-pate.jpg` · `img/sauce-bol.jpg` · `img/mozza-lait.jpg` · `img/comptoir.jpg` |
| divers | `img/pate.jpg` · `img/mascotte.png` (transparence) |

Les originaux PNG pleine résolution restent dans `img/_src/` (~40 Mo, non
publiés). Ce qui est servi est du JPEG 1400 px qualité 78, ~7 Mo au total.

## Ce qui reste dessiné au code

La section **assemblage** garde sa pizza SVG générée par `buildPizza()` : elle a
besoin de couches séparées — pâte, sauce, fromage, garniture, cuisson — que le
scroll révèle une par une. Une photographie ne se décompose pas ainsi.

Les générateurs `SCENE[...]` restent dans `app.js` comme repli : si un fichier
image manque, la scène dessinée reprend sa place sans que la page casse.

## Note sur les fausses pistes

- Openverse (96 candidats testés) : le fonds libre ne tient que sur le feu, le
  reste est de la photographie d'amateur incohérente. Écarté.
- Higgsfield : `0` crédit, plan `free`. Inutilisable.
- Codex **génère bien des images** malgré ses menus d'agent de code. C'est la
  voie qui a fonctionné.
