---
type: script-voix-off
creative: B003 (ardoise lumineuse, Tildane)
source: "pub Lekverk 1820992266006842 (créa n°3 du relevé du 14-11), voix norvégienne transcrite le 15-11 (faster-whisper medium, corrigée avec les sous-titres de la vidéo)"
created: 2026-11-15
---

# B003 : voix française, calée sur la voix d'origine

Vidéo source : 41,9 s, 1 255 images à 30 i/s. La personne qui parle est une femme d'environ 45 ans. Dans notre version, c'est le **mannequin homme**, et la fille devient le **mannequin ado** (un garçon). « Ma fille » devient donc « **mon fils** ».

On voit la bouche bouger seulement dans deux plans : **P01** (0 → 4 s, phrase 1) et **P30** (37,7 → 41,8 s, phrase 10). Dans ces deux plans, la phrase française est donnée à Grok, qui fait bouger les lèvres dessus. Partout ailleurs, c'est une voix off.

Règle de longueur : la phrase française tient dans la fenêtre de la phrase d'origine, à environ 17 à 19 caractères par seconde, comme la voix norvégienne.

| # | Fenêtre (s) | Durée | Original (norvégien) | Français | Car. |
|---|---|---|---|---|---|
| 1 | 0,08 → 3,80 | 3,7 | Jeg kjøpte denne egentlig til datteren min, men nå har jeg lyst til å beholde den selv. | Je l'ai achetée pour mon fils… mais en fait, je la garde pour moi ! | 66 |
| 2 | 4,16 → 8,20 | 4,0 | Jeg trodde først at dette bare var et barneprodukt, men jeg ELSKER det! | Je pensais que c'était juste un jouet pour enfants… mais j'ADORE ! | 66 |
| 3 | 8,72 → 13,06 | 4,3 | Dette er Magic Sketch fra Fjoro, et gjennomsiktig tegnebrett med LED-lys bak. | C'est l'ardoise lumineuse Tildane : un tableau transparent éclairé par LED. | 75 |
| 4 | 13,44 → 17,26 | 3,8 | Og når du tegner med disse neon-tusjene, så lyser alt opp som magi! | Tu dessines avec ces feutres fluo, et tout s'illumine comme par magie ! | 71 |
| 5 | 17,88 → 22,82 | 4,9 | Jeg kjøpte det egentlig til datteren min, men så testet jeg det, og nå bruker jeg det nesten hver kveld. | Je l'avais prise pour mon fils, je l'ai testée… et je m'en sers presque tous les soirs. | 86 |
| 6 | 22,92 → 26,34 | 3,4 | Og det er så avslappende, nesten som en meditasjon. | Et c'est tellement relaxant… presque comme une méditation. | 58 |
| 7 | 26,34 → 30,72 | 4,4 | Og ja, det er selvfølgelig perfekt for barn også. Det blir brukt masse her hjemme. | Et oui, c'est parfait pour les enfants aussi. Chez nous, elle sert tout le temps. | 80 |
| 8 | 30,96 → 35,56 | 4,6 | Og man slipper skjermer som iPad og telefon. De kan sitte og tegne timesvis. | Fini les écrans, l'iPad, le téléphone… Ils peuvent dessiner pendant des heures. | 79 |
| 9 | 35,78 → 37,68 | 1,9 | Og så er det null søl. Du bare tørker det vekk! | Zéro saleté : tu essuies, et hop ! | 34 |
| 10 | 38,06 → 41,56 | 3,5 | Om du trenger en gave til jul, bursdag, eller bare ELSKER å være kreativ selv? | Pour Noël, un anniversaire… ou juste parce que tu ADORES créer ! | 64 |

## Texte à coller dans le générateur de voix (une ligne par phrase)

```
Je l'ai achetée pour mon fils… mais en fait, je la garde pour moi !
Je pensais que c'était juste un jouet pour enfants… mais j'ADORE !
C'est l'ardoise lumineuse Tildane : un tableau transparent éclairé par LED.
Tu dessines avec ces feutres fluo, et tout s'illumine comme par magie !
Je l'avais prise pour mon fils, je l'ai testée… et je m'en sers presque tous les soirs.
Et c'est tellement relaxant… presque comme une méditation.
Et oui, c'est parfait pour les enfants aussi. Chez nous, elle sert tout le temps.
Fini les écrans, l'iPad, le téléphone… Ils peuvent dessiner pendant des heures.
Zéro saleté : tu essuies, et hop !
Pour Noël, un anniversaire… ou juste parce que tu ADORES créer !
```

Générer une phrase à la fois et la poser au début de sa fenêtre. Les phrases 1 et 10 doivent suivre la bouche de P01 et P30 : on les cale sur la voix guide.

## Voix guide (pas pour la diffusion)

`_travail/voix-guide-FR.wav` : voix de synthèse Windows (Hortense), chaque phrase posée au début de sa fenêtre et ramenée à sa durée. Elle sert seulement de repère de temps pour caler la vraie voix. Elle ne va jamais sur la vidéo.
