---
type: concept
title: Voix IA
aliases: [Voix off IA, Voix synthétique, Voix ElevenLabs, TTS, Text-to-speech, Mixage voix off, Voix ultra naturelle, Chaîne micro iPhone]
topics: [[[Acquisition payante]]]
knowledge_domain: technical
cerveaux: [META]
relations:
  - {type: utilise, target: "[[ElevenLabs]]"}
  - {type: complète, target: "[[Hook body CTA]]"}
created: 2026-11-08
updated: 2026-11-08
tags: [ecom, concept, voix, audio, video, meta-ads]
---

# Voix IA

> Connaissance précise et durable. Une seule note par idée, enrichie au fil des sources. Alias : voir frontmatter.

## Définition synthétique

Voix de synthèse pour une voix off ou un UGC, et la chaîne qui la rend indiscernable d'une personne : un texte écrit comme on parle, des réglages qui laissent vivre l'intonation, une prise unique du script entier, un mixage propre normalisé à -14 LUFS. Dans le vault la voix est masculine (cerveau 05) et ne se présente jamais comme un client ou un témoin (gate).

## Points importants

- Réglages ElevenLabs v4 : stabilité 3 à 10 % (6 % au départ), similarité 91 à 96 % (94 %), balisage automatique si le texte n'a pas de balises, 3 générations du script entier, on garde la plus vivante ; export MP3 44,1 kHz 192 kbps. `asserted` (source: [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § 07-VOIX § 2)
- Ce qui rend la voix robotique : générer phrase par phrase, accélérer par atempo, forcer toutes les pauses à la même durée, poser un son studio sur un UGC, ne pas vérifier la transcription. `asserted` (source: [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § 07-VOIX § 3)
- Texte écrit comme on parle (« j'me », « c'qui », « l' »), une balise d'émotion en anglais par phrase au début ([curious], [sighs], [excited], [laughs], [warmly], [pause]), des mots de vraie personne ; ~90 mots pour 30 s, 3 mots par seconde au plus. `asserted` (source: [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § 07-VOIX § 1)
- Pauses entre phrases ≤ 0,35 s ; seules les plus longues sont ramenées à 0,30 s ; un texte plus court donne une pub plus courte, jamais étirée. `asserted` (source: [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § REGLES-MAISON § 4)
- Voix choisie dans la bibliothèque publique et écoutée avant ; jamais de Voice Design ni de conversion de voix bricolée ; un pilote validé à l'oreille avant de généraliser au lot. `asserted` (source: [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § ziad § 6)
- Lip-sync : voix seule en entrée, un morceau par clip ; décalage attendu 0,00 s ; un retard constant se corrige en démarrant le clip plus tard, une dérive qui grandit impose une prise plus courte. `asserted` (source: [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § ziad § 6)
- Traduction : jamais plus longue que la source ; au-dessus de 3 mots par seconde c'est trop dense. `asserted` (source: [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § omar § voix off)
- Vérification : passer la prise en Speech to Text et comparer au script mot pour mot ; mesurer les pauses par silencedetect. `asserted` (source: [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § 07-VOIX § 6)

## Méthodes

Nettoyage de la prise :

```bash
ffmpeg -i prise.mp3 -af "silenceremove=start_periods=1:start_threshold=-45dB:stop_periods=-1:stop_duration=0.3:stop_threshold=-42dB:stop_silence=0.22,highpass=f=85,equalizer=f=250:t=q:w=1.2:g=-2,equalizer=f=3200:t=q:w=1.0:g=2.5,deesser=i=0.35,acompressor=threshold=-20dB:ratio=3:attack=8:release=120:makeup=3,alimiter=limit=0.89" -ar 48000 voix_traitee.wav
```

Musique sous la voix avec ducking (T = durée de la voix + 2,3 s, F = T - 1,8) :

```bash
ffmpeg -i voix_traitee.wav -stream_loop 1 -i musique.mp3 -filter_complex "[0:a]adelay=700|700,apad=pad_dur=2[v];[v]asplit=2[vm][vsc];[1:a]aresample=48000,volume=-17dB,atrim=0:T,afade=t=in:d=0.4,afade=t=out:st=F:d=1.8[m];[m][vsc]sidechaincompress=threshold=0.03:ratio=6:attack=15:release=300[md];[vm][md]amix=inputs=2:duration=first:normalize=0,atrim=0:T,loudnorm=I=-14:TP=-1.5:LRA=9" -ar 48000 -c:a libmp3lame -b:a 256k VOIX-FINALE.mp3
```

Chaîne « micro iPhone » pour un UGC (après nettoyage) : passe-haut 120 Hz, passe-bas 11 kHz, +2 dB à 2 800 Hz, écho court, bruit brun à 0,25 ; écouter au casque et sur le haut-parleur du téléphone.

Contrôle du fond sonore : `ebur128` ; une plage dynamique ≥ 20 LU avec des crêtes proches de 0 dBTP signale des bruits de tournage, pas une musique ; ne jamais réutiliser la piste « sans voix » d'une source sous un montage recoupé.

## Chiffres

- 3 à 10 % stabilité, 91 à 96 % similarité : réglages ElevenLabs v4, 2026-10 `asserted` (source: [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § 07-VOIX § 2)
- 0,35 s : pause maximale entre deux phrases, 2026-10 `asserted` (source: [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § REGLES-MAISON § 4)
- -14 LUFS, crête -1,5 dB : niveau de la pub montée ; musique à -17 dB sous la voix, 2026-10 `asserted` (source: [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § 07-VOIX § 4)
- 85 Hz passe-haut, -2 dB à 250 Hz, +2,5 dB à 3 200 Hz, de-esser 0,35, compresseur -20 dB 3:1, 2026-10 `asserted` (source: [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § 07-VOIX § 4)

## Contradictions / points de vue

> Ne jamais supprimer une claim contredite : ajouter la nouvelle, garder l'ancienne, lier les deux.

- **[[wiki/sources/2026-07-20-qamar-creatives-module|Qamar 5.1 et 5.2]] § 054** : voix IA française « pas fan » (`cited`) ; **§ 069-070 (2026)** : validée partout. Évolution technologique notée par la page Qamar.
- **[[wiki/sources/2026-07-20-qamar-creatives-module|Qamar 5.1 et 5.2]] § verdict** : « pas de musique (structurel) » classé parmi les points compatibles avec le gate (`asserted`).
- **[[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § 07-VOIX § 4** : musique instrumentale « no vocals » mixée à -17 dB sous la voix (`asserted`). **Arbitrage de Raji du 2026-11-08** : alignement sur le cerveau 05, qui écrit déjà « musique libre de droits en second plan » (`05_CERVEAU_META_ADS/Creatives_et_Briefs/Briefs_UGC_et_Editeurs.md`). La ligne « pas de musique » était un positionnement Qamar, pas une règle du gate.
- **[[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § omar § G** : un avatar IA qui témoigne à la 1re personne se signale à l'utilisateur avant diffusion (`asserted`). Gate du vault : refusé, un visage ou une voix qui incarne un client qu'on n'a pas est un faux avis (`00_CERVEAU_MERE/04_Conformité HALAL` § 2).

## Sources

- [[wiki/sources/2026-11-08-la-meute-pack-agents-ads|pack La Meute]] § 07-VOIX-ULTRA-NATURELLE, REGLES-MAISON § 4, ziad § 6, omar § C.5 et § voix off : réglages, erreurs, mixage, contrôle.
- [[wiki/sources/2026-07-20-qamar-creatives-module|Qamar 5.1 et 5.2]] § 054, 069-070 : évolution du jugement sur la voix IA française ; § 5.2 : ElevenLabs dans le pipeline créas IA.

## Concepts liés

- [[ElevenLabs]] : l'outil ; la méthode ne dépend pas de lui mais ses curseurs sont les siens.
- [[Zone sûre 9:16]] : les sous-titres se calent sur cette voix.
- [[Hook body CTA]] : la voix porte le script ; un texte court donne une pub courte.
- [[Preuve invérifiable]] : la voix ne joue jamais un client.
