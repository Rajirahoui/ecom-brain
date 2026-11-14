# 05 · Les IA génératives : laquelle pour quoi

Tout passe par **kie.ai**, avec un seul compte et un seul solde de crédits. **Vidéo : Grok Imagine Video 1.5.** Les agents lancent les générations avec `outils/kie.py`. Tu n'as rien à faire à la main, mais tu dois savoir ce qu'ils utilisent et pourquoi.

## Vidéo : Grok Imagine Video 1.5, partout par défaut
Depuis le 11/11/2026, **toute vidéo passe par Grok Imagine Video 1.5** (alias `grok`, modèle kie `grok-imagine-video-1-5-preview`). C'est le défaut de `kie.py video` : sans `--modele`, c'est Grok.

| Réglage | Valeur |
|---|---|
| Durée | 1 à 15 s (défaut 8) |
| Résolution | **480p** pour tester (2,4 crédits/s) · **720p** pour le rendu final (4,5 crédits/s) · 1080p si nécessaire (8 crédits/s, une seule image de référence) |
| Format | 9:16 par défaut ; avec **une seule image**, Grok suit le format de l'image : elle doit déjà être en 9:16 |
| Son | Natif, généré avec la vidéo (`--sans-audio` pour un plan muet) |
| Images | `--image-debut` / `--image-fin` (plan qui part d'une image validée), `--boucle` (même image au début et à la fin), `--ref` jusqu'à 7 images de référence, appelées `@image1`, `@image2`… dans le prompt |

Exemple : un plan de 8 s en 480p coûte environ **19 crédits (≈ 0,10 $)**, le même en 720p environ **36 crédits (≈ 0,18 $)**.

### La méthode qui fait économiser
1. **Image de départ validée d'abord** (Nano Banana Pro), au format final (9:16). Le modèle vidéo part de cette image : si elle est fausse, la vidéo le sera aussi.
2. **Tester en Grok 480p.** On vérifie le jeu, le geste et le son.
3. **Rendu final** du même prompt en **Grok 720p** (1080p seulement si le plan le demande).
4. **Après 2 essais ratés** sur un plan, on change d'approche (autre cadrage, prise plus courte, autre image de départ) au lieu de relancer à l'aveugle.

### Les règles Grok qui marchent
- **Le prompt commence par la caméra** : « Static, locked-off shot, no camera movement, no zoom, no push-in. » Sinon, le modèle bouge tout seul.
- **Prompt en anglais, 4 096 caractères au plus.** Les répliques parlées s'écrivent entre guillemets dans la langue de la pub.
- **Prises courtes pour les répliques**, de 3 à 6 s, environ 3 mots par seconde.
- **Une seule action par prise**, liée à un mot précis.
- **Fin muette** : « Then she stops talking, closes her mouth and keeps looking at [X] until the end. »
- **Aucun texte à l'écran demandé au modèle** : le texte se pose au montage.
- **Vérifier chaque prise** : transcription relue (aucun mot répété ou inventé), mains, produit, visage.

### Voix : ce que Grok ne fait pas
Grok **génère sa propre voix** : il ne prend pas un fichier audio en entrée. Pour une voix ElevenLabs précise, deux voies :
- **voix off** sur des plans où l'on ne voit pas la bouche (mains, produit, plan de dos) : Grok en `--sans-audio`, voix ElevenLabs posée au montage ;
- **face caméra** : Grok dit la réplique lui-même (son natif). La qualité du français se valide sur **une prise test** avant tout le lot.

### Modèles de secours (seulement si Grok ne sait pas faire le plan, et avec l'accord de l'utilisateur)
| Modèle (alias kie.py) | Seul cas d'usage restant |
|---|---|
| Wan 3.0 (`wan-3`) | Lip-sync piloté par **une voix ElevenLabs imposée** (`--ref-audio`), au-delà de 15 s |
| Kling 3.0 (`kling`) | Mouvement de produit très précis que Grok rate deux fois |
| Seedance 2.0 / 2.5 (`seedance`, `seedance-2.5`) | Suite longue de plans multi-références (jusqu'à 30 images) |
| Veo 3.1 (`veo`) | Non tarifé dans la config : bloqué par défaut |

## Images
| Modèle | Usage |
|---|---|
| **Nano Banana Pro** (`nano-banana-pro`) | **Le modèle par défaut** : statics, images de départ des vidéos, planches personnage, jusqu'à 8 images de référence (vrai packshot, avatar, décor). |
| Nano Banana Edit (`nano-banana-edit`) | Retouche ciblée d'une image existante : changer une personne, réécrire une pancarte, enlever un logo. Une seule retouche par image, jamais en chaîne. |
| GPT Image (via kie) | Mises en page riches en texte, si Nano Banana se trompe sur l'orthographe |

**Règles image** :
- le packshot est *placé* en référence, jamais décrit ;
- le texte exact est écrit entre guillemets ;
- quand on part d'une photo, aucun mot de qualité (« 4K », « realistic »), sinon la peau devient cireuse ;
- partir d'une **vraie photo** (prise au téléphone) et ne changer que la personne : c'est ce qui donne le rendu le plus réel.

## Son
| Outil | Usage |
|---|---|
| **ElevenLabs v4** | Toutes les voix : UGC, voix off, témoignages. Voir `07-VOIX-ULTRA-NATURELLE.md`. |
| ElevenLabs Music / Lyria (Gemini) | Musique de fond, jingles. Toujours « no vocals ». |
| Gemini TTS | Voix secondaire rapide, par exemple un intervieweur hors champ. |
| Demucs (gratuit) | Séparer la voix de la musique d'une piste. |

## Montage
| Outil | Usage |
|---|---|
| **ffmpeg** | Découpe, assemblage, sous-titres incrustés, mesure du volume (-14 LUFS), extraction des images |
| **Remotion** (plugin) | Montage en code : sous-titres karaoké, stickers, cartes de fin, motion design, incrustations |
| **HyperFrames** (plugin) | Vidéos en HTML : sous-titres incrustés, explainers, slideshows, recut d'une vidéo face caméra |

## Formats éprouvés à demander à ziad
| Format | Idée | Coût indicatif |
|---|---|---|
| Reproduction plan par plan | La pub concurrente refaite à l'identique avec tes avatars | 1 à 4 $ |
| Micro-trottoir « Change my mind » | Pancarte, quiz, passants qui se trompent, dégustation | ~5 $ |
| Tier list | Une fondatrice classe des habitudes, ton produit en A et une habitude gratuite en S | ~3 $ |
| Pub chantée au bureau | Complainte rimée sur les « règles » de la catégorie, B-roll dans des vignettes au mur | ~8 $ |
| Mécanisme Pixar | Personnage 3D sur fond uni, le mécanisme dessiné | faible en 480p |
