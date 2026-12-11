---
type: creas-video
niche: le-sac-chat
date: 2026-12-11
statut: "scripts écrits, vidéos non générées (pas de clé Gemini dans la session cloud)"
format: "9:16 vertical, 8 s par clip (limite d'une génération Veo 3.1)"
tags: [video, veo, gemini, reels, tiktok, meta]
---

# le-sac-chat : 5 vidéos courtes + prompts Veo (2026-12-11)

Demande de Raji : « fais-moi des scripts vidéo et des petites vidéos via Gemini vidéo ».

**Pourquoi le-sac-chat :** c'est le seul store `live` du DASHBOARD. Le jouet chien est abandonné (05-12), l'arbre à chat et le tabouret sont encore en build.

**L'angle :** « le sac à la taille de votre chat ». Il vient de `Photos, bullet points et angle 2026-10-29` : c'est le premier bullet des best-sellers, la première plainte des clients, et ton produit n° 1 (le sac 10 kg).

**Le ton :** celui du compte Instagram. On aide, on fait sourire, et le chat narrateur raconte une scène que le spectateur reconnaît. On ne prétend jamais l'avoir vécue (gate HALAL, `Gabarit d'écriture Instagram (mesuré)`).

## Règles tenues dans les 5 scripts

- Pas de faux avis, pas de « client satisfait », pas de chiffre inventé.
- Aucune promesse santé : on ne dit pas que le sac « calme » ou « supprime le stress ».
- Seules les fonctions **visibles sur la photo fournisseur** sont montrées : laisse intérieure clipsée au harnais, porte avant, côtés en maille, poches, bandoulière (sac confort gris/cognac, `refs-sac/sac-de-transport-confort-pour-chat__porte-ouverte.png`).
- Pas de poids chiffré pour le sac confort tant que sa fiche n'est pas relue. Le « 10 kg » ne s'écrit que sur le sac 10 kg bleu, dont on n'a pas encore de photo propre dans `refs-sac/`.
- Aucun texte généré par Veo dans l'image (il l'écrit mal). Les textes à l'écran se posent au montage (CapCut, Instagram).
- Son : ambiance réelle + voix. Pas de musique demandée à Veo, tu en ajoutes une au montage si tu veux.

## Comment générer (Gemini / Veo 3.1)

Le plus fiable est **image → vidéo** : tu donnes la vraie photo du sac en image de départ, sinon Veo invente un autre sac, et la pub ne montre plus le produit vendu.

- **Dans l'app Gemini** (gemini.google.com, bouton Vidéo, abonnement Google AI Pro ou Ultra) : tu joins la photo du sac, tu colles le prompt anglais, format portrait.
- **Par l'API Gemini** (clé AI Studio, facturation activée) : modèle `veo-3.1-generate-preview` ou `veo-3.1-fast-generate-preview`, `aspectRatio: "9:16"`, `durationSeconds: 8`, image de départ = la photo du sac.

Les prompts sont en anglais (Veo les suit mieux) ; les répliques restent en français, entre guillemets.

---

## Vidéo 1 · « Il tient en entier »  (angle taille, pub Meta)

**Le but :** montrer qu'un grand chat se couche en entier dans le sac.

| Temps | Image | Son / voix | Texte à l'écran (montage) |
|---|---|---|---|
| 0-2 s | Gros chat gris à poil long devant le sac ouvert, il le regarde, sceptique | voix off homme, calme : « Ton chat est grand ? » | **Ton chat est grand ?** |
| 2-5 s | Il entre par la porte avant, se tourne, s'allonge | « Son sac doit l'être aussi. » | **Son sac aussi.** |
| 5-8 s | Plan serré : il est couché en entier, la tête posée sur les pattes, il cligne des yeux | bruit de tissu, ronronnement | le-sac-chat.com |

**Prompt Veo :**
```
Vertical 9:16 video, 8 seconds, natural daylight in a cozy French living room, light beige carpet. Start image: the grey travel cat carrier with cognac leather trim and open front door shown in the reference photo; keep the bag exactly as in the photo (same colors, trims, pockets, mesh sides). A large fluffy grey long-haired cat sits in front of the open carrier and looks at it with a skeptical expression. It steps in through the front door, turns around once and lies down fully stretched out inside, head resting on its paws, then slowly blinks at the camera. Camera: handheld phone feel, slow push-in at the end. A calm male French voice-over says: "Ton chat est grand ?" then "Son sac doit l'être aussi." Sounds: fabric rustling, soft purring. No music, no on-screen text, no logos.
```

---

## Vidéo 2 · « Il a sorti le sac »  (chat narrateur, Reels / TikTok)

**Le but :** la scène que tout propriétaire reconnaît, le chat qui disparaît dès qu'on sort le sac. Humour, le sac n'est qu'un accessoire.

| Temps | Image | Son / voix | Texte à l'écran |
|---|---|---|---|
| 0-3 s | Un jeune homme pose le sac ouvert au milieu du salon. Le chat, sur le canapé, se fige, oreilles en arrière | voix intérieure du chat, pince-sans-rire : « Il croit que je ne l'ai pas vu. » | **Le jour du véto** |
| 3-6 s | Le chat file sous le canapé, seuls ses yeux dépassent | « Je ne suis pas là. » | |
| 6-8 s | Le chat ressort tout doucement et renifle le coussin du sac | « …Bon. Je vérifie juste le coussin. » | **Tu connais ce moment ?** |

**Prompt Veo :**
```
Vertical 9:16 video, 8 seconds, warm afternoon light in a small Parisian apartment living room. A young man in a casual sweater places the grey and cognac cat carrier from the reference photo, front door open, on the floor in the middle of the room, then steps out of frame. A tabby cat sitting on the sofa freezes, ears flattened back, staring at the carrier. The cat quickly darts under the sofa, only its wide eyes visible in the shadow. Then it slowly creeps back out and cautiously sniffs the cushion inside the carrier. Comedic timing, handheld smartphone look. A deadpan French male voice speaking as the cat's inner thoughts says: "Il croit que je ne l'ai pas vu." then "Je ne suis pas là." then "Bon. Je vérifie juste le coussin." Ambient room sound. No music, no on-screen text.
```

---

## Vidéo 3 · « Il reste dans son sac »  (fonction, retargeting)

**Le but :** montrer la laisse intérieure, la vraie fonction visible sur la photo.

| Temps | Image | Son / voix | Texte à l'écran |
|---|---|---|---|
| 0-3 s | Gros plan : une main clipse le mousqueton de la laisse intérieure sur le harnais du chat, déjà couché dans le sac | « clic » net ; voix off : « Un clic sur son harnais… » | **Laisse intérieure** |
| 3-6 s | La main ouvre la porte avant, le chat sort la tête mais reste retenu, tranquille | « …et il reste à l'intérieur quand vous ouvrez. » | |
| 6-8 s | Le chat regarde la caméra, la main lui gratte le front | léger ronronnement | le-sac-chat.com |

**Prompt Veo :**
```
Vertical 9:16 close-up video, 8 seconds, soft daylight. Start image: the grey and cognac cat carrier from the reference photo with a grey British Shorthair lying inside wearing a black harness. A hand reaches in and clips the carrier's built-in black leash with metal snap hook onto the cat's harness, with a crisp click sound. The hand then fully opens the front mesh door; the cat calmly pokes its head out but stays inside, held by the short leash. The cat looks at the camera and the hand gently scratches its forehead. Macro detail on the clip and the mesh. A calm French female voice-over says: "Un clic sur son harnais…" then "…et il reste à l'intérieur quand vous ouvrez." Soft purring. No music, no on-screen text.
```

---

## Vidéo 4 · « Le quai de gare »  (usage, pub Meta)

**Le but :** le sac porté, les mains libres, le chat qui regarde à travers la maille.

| Temps | Image | Son / voix | Texte à l'écran |
|---|---|---|---|
| 0-3 s | Un homme marche sur un quai de gare, le sac en bandoulière | annonce de gare lointaine ; voix off : « Bandoulière réglable, mains libres. » | **Train, voiture, véto** |
| 3-6 s | Plan serré sur la maille latérale : le chat regarde passer les gens | « Deux poches pour ses affaires. » | |
| 6-8 s | L'homme s'assoit sur un banc, pose le sac à côté, le chat cligne des yeux | « Et lui, il regarde le monde. » | le-sac-chat.com |

**Prompt Veo :**
```
Vertical 9:16 video, 8 seconds, bright morning light on a French train station platform, slightly blurred travelers in the background. A man in a navy coat walks along the platform carrying the grey and cognac cat carrier from the reference photo on his shoulder with its adjustable strap, hands free. Cut to a close-up of the side mesh panel: a ginger cat inside calmly watches people walk by. The man sits on a bench and places the carrier beside him; the cat slowly blinks. Keep the carrier identical to the reference photo (front pockets with cognac flaps, mesh sides). Natural camera movement. A calm French male voice-over says: "Bandoulière réglable, mains libres." then "Deux poches pour ses affaires." then "Et lui, il regarde le monde." Distant station announcement, footsteps. No music, no readable signs or text.
```

---

## Vidéo 5 · « Il l'a acheté pour le véto »  (chat narrateur, organique)

**Le but :** le moment le plus partagé de la banque, le chat qui adopte le sac comme lit. C'est un sourire, pas une pub.

| Temps | Image | Son / voix | Texte à l'écran |
|---|---|---|---|
| 0-3 s | Le sac neuf, posé ouvert dans le salon. Le chat noir et blanc s'en approche | voix du chat, fière : « Il l'a acheté pour le véto. » | **Il l'a acheté pour le véto.** |
| 3-6 s | Il entre, tourne trois fois et se roule en boule | « Moi, j'ai décidé que c'était mon lit. » | |
| 6-8 s | Le soir, lumière de lampe, il dort dedans, le jeune homme le regarde depuis le canapé et soupire | humain : « D'accord. » | **Le sac reste au salon.** |

**Prompt Veo :**
```
Vertical 9:16 video, 8 seconds, cozy living room. Daytime: the grey and cognac cat carrier from the reference photo sits open on a terracotta throw blanket. A black and white tuxedo cat walks up, steps inside through the front door, turns around three times and curls up into a ball. Transition to evening lamp light: the cat sleeps peacefully inside the carrier while a young man on the sofa looks at it and sighs with a resigned smile. Gentle comedic tone, handheld smartphone look. A proud French voice speaking as the cat says: "Il l'a acheté pour le véto." then "Moi, j'ai décidé que c'était mon lit." Then the young man says softly in French: "D'accord." Ambient room sounds. No music, no on-screen text.
```

---

## Légendes prêtes (Instagram / TikTok)

1. Grand chat, grand sac. Il doit pouvoir se coucher en entier. 👉 le-sac-chat.com
2. Tu sors le sac. Il disparaît. Tu connais ? 🐈
3. Un clic sur son harnais et il reste dedans quand vous ouvrez la porte.
4. Train, voiture, véto : le sac se porte à l'épaule, et lui regarde passer le monde.
5. Il l'a acheté pour le véto. Le chat a d'autres plans. 😼

## À vérifier avant de lancer en pub

- La capacité du sac confort (poids du chat) sur sa fiche, avant toute mention de poids.
- Que la laisse intérieure et les poches du sac confort sont bien sur le produit livré (elles sont sur la photo fournisseur).
- Chaque vidéo générée : le sac doit être identique à la photo. Un sac déformé ou d'une autre couleur = clip à refaire, on ne publie pas un produit qu'on ne livre pas.
