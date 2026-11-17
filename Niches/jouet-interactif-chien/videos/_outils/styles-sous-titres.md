---
type: mesures-sous-titres
sujet: sous-titres des pubs Lekverk sources des créas ardoise 2 à 8
created: 2026-11-17
outil: "_outils/sous_titres_concurrent.py (--preset B00N)"
---

# Sous-titres des pubs concurrentes, mesurés au pixel

Toutes les sources font 720 × 1280 à 30 images par seconde. Nos fichiers .ass travaillent dans un repère de 1080 × 1920 (facteur 1,5). Avec `\an2`, la position y désigne le bas de la boîte de ligne. Ce n'est pas la ligne de base.

Méthode de mesure :
- On détecte le remplissage de la légende image par image : blanc ou bleu au contact d'un contour noir pour le style A, jaune pour le style B.
- On rend la légende par libass, avec le même moteur que le montage final (ffmpeg `subtitles`), sur la même image source.
- On cherche la taille, l'étirement et la position qui maximisent le recouvrement (IoU).

Contrôle : `controle-style-A.jpg` et `controle-style-B.jpg`, une ligne par cas. La ligne montre la source, puis notre rendu du même texte norvégien posé sur l'image source, puis les masques superposés.

## Style A : créas 3, 4, 5, 7 et 8

| Source | Créa | Taille | Étirement X | Contour | Position (`\an2`) | Bas des capitales (sur 1280) | Écart mesuré |
|---|---|---|---|---|---|---|---|
| Lekverk 1820992266006842 | B003 | 118,5 | 97 % | 12 | 540, 1345,5 | 885 | 0 px, largeur ±0 px |
| Lekverk 2082712205711650 | B004 | 118,5 | 97 % | 12 | 540, 1346 | 885 | 0 px, largeur ±0 px |
| Lekverk 4575817132735418 | B007 | 118,5 | 97 % | 12 | 540, 1345,5 | 885 | 0 px, largeur ±1 px |
| Lekverk 2373107846840581 | B005 | 106 | 97 % | 11 | 540, 1343 | 884 | 0 px, largeur ±0 px |
| Lekverk 998841653226228 | B008 | 97,5 | 97 % | 10,5 | 540, 997 | 654 | 0 px (bas à 1 px), largeur ±1 px |

Les cinq sources partagent le même modèle de sous-titres. Seuls changent la taille (B005 = 0,895 × B003, B008 = 0,82 × B003) et, pour B008, la hauteur : le texte y est placé à environ 51 % de l'image au lieu de 69 %.

**Police : Komika Axis (Apostrophic Labs).** C'est un gratuiciel. Sa notice autorise l'usage commercial et demande seulement un don à une œuvre caritative en cas de profit. Le fichier est `polices/KOMIKAX_.ttf` et la notice `polices/Komika.txt`.
- Comment on l'a trouvée : elle a été reconnue à l'œil sur des agrandissements (J, G, K et Ø caractéristiques, inclinaison dessinée dans la police), puis confirmée à la mesure. Avec la taille 118,5 et un étirement de 97 %, la largeur de « DU BARE TRYKKER » est égale à la source (446 px) et la hauteur des capitales aussi (43 px). L'IoU du remplissage vaut 0,90.
- Candidates écartées à l'œil : Luckiest Guy, Bangers, Poppins Black Italic, Komika Title et Komika Text.
- Pas de gras ajouté et pas d'italique ajouté : la police est déjà inclinée.

**Couleurs mesurées** (médiane à l'intérieur des lettres) :
- blanc : (252, 252, 253), soit du blanc pur après compression, `&H00FFFFFF` ;
- bleu du mot surligné : (104, 114, 249), soit `&H00F97268` dans le style et `&HF97268&` dans les balises.

**Contour et ombre.** Le contour est noir et plein, de 12 dans le repère 1080 (8 px sur 720) pour la taille 118,5. On a vérifié le profil de luminance à 1, 2, … 21 px du bord des lettres, et le contour vaut environ 10 % de la taille. Il n'y a **aucune ombre** : la luminance au-delà du contour reste égale au fond, des quatre côtés.

**Découpe des légendes :**
- les mots sont en **MAJUSCULES** et la ponctuation est gardée ;
- une nouvelle légende commence dans quatre cas :
  - après un mot qui finit une phrase (. ! ? …) ;
  - quand la voix fait un **blanc de 0,30 s ou plus** (exemple : « DATTEREN MIN, » puis « MEN NÅ HAR JEG », avec 0,42 s de blanc) ;
  - quand un mot de plus dépasserait **17 caractères** (« SKJERMER SOM IPAD », « LYSER ALT OPP SOM ») ;
  - quand un mot de plus dépasserait **4 mots** ;
- un mot seul reste seul : la source ne fusionne pas (« MAGI. », « OPPSLUKT. », « SELVLYSENDE ») ;
- une virgule ne coupe pas à elle seule : « LED-LYS BAK, OG », « TIL JUL, BURSDAG ».

Une simulation de ces règles sur les mots norvégiens de B003 redonne la plupart des légendes vues : « JEG KJØPTE DENNE », « EGENTLIG TIL », « DATTEREN MIN, », « LYSER ALT OPP SOM », « HVER KVELD. », « SKJERMER SOM IPAD »…

**Surlignage, façon karaoké :**
- Le mot **en train d'être dit** est bleu, et tous les autres sont blancs. Un seul mot est bleu à la fois.
- Le bleu suit la voix et passe au mot suivant à son début. Il est à mi-bleu environ 0,03 s avant le début du mot reconnu par whisper ; l'écart mesuré va de 0,01 à 0,06 s.
- Image par image, à chaque changement de mot :
  - à l'image du changement, l'ancien mot est déjà redevenu blanc et le nouveau est à mi-bleu ;
  - à l'image suivante, le nouveau mot est tout bleu.
- Quand une légende apparaît, son premier mot est déjà à mi-bleu (B003 image 13, B007 image 33).
- Le dernier mot reste bleu jusqu'à la légende suivante.
- **Pas d'animation de taille.** La largeur est identique d'une image à l'autre, de l'apparition à la disparition. Une légende chasse la précédente d'un coup sec.

**Timing des légendes :**
- elles s'enchaînent bout à bout, **sans aucune image vide** du premier mot à la fin de la vidéo (vérifié sur B003 et B005) ;
- la légende suivante apparaît au début de son premier mot ;
- la dernière légende reste jusqu'à la fin.

**Exception non reproduite :** dans B007, de 2,4 à 4,5 s, les trois légendes « JEG TRODDE FØRST AT », « DET BARE VAR ET » et « BARNEPRODUKT, MEN » sont dans une **autre police**, droite, plus large, avec plus d'espace entre les lettres. On ne l'a pas identifiée : ni Komika Title, ni Komika Text, ni Luckiest Guy, ni Bangers. Ce passage reste en Komika Axis chez nous, comme le reste de B007 et comme le même passage dans B003.

## Style B : créas 2 et 6

| Source | Créa | Police | Taille | Contour | Ombre (vers le bas) | Jaune | Position (`\an2`) | Écart mesuré |
|---|---|---|---|---|---|---|---|---|
| Lekverk 1079848934963556 | B002 | Poppins Bold | 108 | 3 | 4,5 | (245, 248, 32), `&H0020F8F5` | 540, 1389 | 0-1 px, largeur ±1 px |
| Lekverk 1803990384275543 | B006 | Poppins Bold | 128,5 | 3,6 | 5,4 | (247, 248, 21), `&H0015F8F7` | 540, 1420,5 | 0-1 px, largeur ±1 px |

**B006 n'a pas les paramètres de B002.** Le texte y est **19 % plus grand** : « ikke kan motstå. » mesure 411 px contre 344 px aux réglages de B002, et la hauteur passe de 34 à 40 px. Il est aussi **un peu plus bas** : bas du jaune à 915-916 px sur 1280. Le jaune est un peu plus pur.

Le contour et l'ombre suivent la taille : 3,6 et 5,4. Le pixel sombre mesuré sous le jaune vaut 6 px dans la source et chez nous, et au-dessus 3 px dans la source contre 2 à 3 px chez nous.

**Découpe.** On garde les règles de B002 (validées par Raji le 17-11) :
- ponctuation gardée ;
- coupe après une virgule dès que la légende a 2 mots ;
- pas de mot seul en fin de phrase s'il tient avec le précédent ;
- fin de phrase tenue 1 s au plus ;
- seul « cinq » s'écrit en chiffre (« top 5 »).

Limites selon la source :
- B002 : 20 caractères et 4 mots au plus ;
- B006 : 21 caractères et 5 mots au plus (« Så hvis du vil skaffe », « og til og med øve »).

B006 n'a aucun trou entre légendes, de 0,03 s à la fin de la vidéo.

## Utilisation

```
python -I -X utf8 _outils/sous_titres_concurrent.py --preset B005 \
    --script <script de la voix .txt> --mots <mots-voix.json> [--voix <voix-calee.wav>] \
    [--placement <placement.json>] --duree <durée vidéo> --sortie <B005-sous-titres.ass>
ffmpeg -i tdn-B005-ardoise.mp4 -i voix-calee.wav -vf "subtitles=B005-sous-titres.ass:fontsdir=<chemin de _outils/polices>" ...
```

- `--mots` est la sortie de faster-whisper, avec les temps de chaque mot, sur **notre** voix française calée. Si le fichier manque et que `--voix` est donné, l'outil le calcule.
- Le script texte fait foi pour l'orthographe. Les temps viennent de whisper, alignés mot à mot avec difflib.
- La ponctuation isolée à la française (« : », « ! ») et les guillemets sont collés au mot voisin.
- Contrôle de non-régression : `--preset B002` sur les fichiers de B002 redonne exactement `B002-sous-titres-concurrent.ass`, mêmes 42 légendes et mêmes temps.
