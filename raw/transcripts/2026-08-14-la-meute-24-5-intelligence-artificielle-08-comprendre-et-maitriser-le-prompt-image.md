---
type: transcript
title: "Comprendre et maîtriser le prompt image"
cours: "5 - Intelligence Artificielle"
source: "Skool — La Meute"
source_url: "https://www.skool.com/la-meute/classroom/bd310c03?md=cf5dcd2566e34f82951f9dd4ed3a9bb5"
duree: 00:05:29
capture: 2026-08-14
methode: whisper (whisper-large-v3-turbo) + 9 images cles
mots: 1086
tags: [ecom, raw, transcript, la-meute]
---

# Comprendre et maîtriser le prompt image

> 5 - Intelligence Artificielle · leçon 8 · 00:05:29

> [!note] Couche visuelle — 9 images cles dans `raw/skool-la-meute/frames/la-meute-24-5-intelligence-artificielle-08-comprendre-et-maitriser-le-prompt-image/`
> Non encore decrites : la lecture des gestes et des valeurs saisies se fait a l'ingest, module par module.
**[00:00:00]** Assalamu alaykum wa rahmatullah. Les frères, on est avec la troisième vidéo, comprendre et maîtriser le prompt image. On entre maintenant dans la partie technique, celle que la plupart des gens évitent. Et c'est exactement pour ça qu'ils restent bloqués. Dans cette vidéo, on va comprendre comment l'IA interprète un prompt, pas juste comment écrire des mots, mais comment l'IA les décode. Parce que la différence entre un résultat générique et un résultat dirigé, ce n'est pas le hasard, c'est la structure.

**[00:00:00]** Au programme, on aura le mécanisme de décomposition en quatre couches, la structure d'un prompt en cinq bloc, la hiérarchisation des informations, les mots clés essentiels à maîtriser et les erreurs qui tuent un prompt. Tout d'abord, l'IA ne voit pas, elle déconne. Point de départ fondamental, l'IA ne voit pas des choses comme toi. Quand tu regardes une photo, tu perçois l'ensemble, l'ambiance, les émotions, le contexte.

**[00:00:29]** L'IA, elle, elle décompose. Elle analyse ton prompt en quatre couches simultanées. La couche 1, le sujet principal, ce qui est au centre de l'attention. Le personnage, l'objet, la scène, c'est la couche avec le poids maximum. Ce que tu mets en premier dans ton prompt définit le résultat dominant. Deuxième couche, le style visuel, la signature esthétique, la lumière, le grain, la texture, palette de couleurs, c'est ce qui transforme une image correcte en image reconnaissable.

**[00:00:59]** Troisièmement, la composition et le cadrage, la profondeur de champ, l'angle de vue, la disposition des éléments, souvent négligé, toujours visible dans le résultat. Et quatrièmement, le contexte ambiant, l'époque, le lieu géographique, l'atmosphère générale, c'est ça qui donne la cohérence globale à l'image. Et donc retiens ça, un prompt vague égale une moyenne générique. Mais un prompt précis égale un résultat dirigé.

**[00:01:26]** La structure d'un prompt en cinq blocs. Maintenant qu'on sait comment lier à des codes, voilà la structure exacte d'un prompt efficace. Le bloc 1, le sujet principal, ce qui est au centre. Exemple, une bouteille en verre sur un surface en marbre. Le deuxième bloc, court, précis et sans ambiguïté. L'ambiance et la lumière. Donc par exemple, soft natural light, warm shadow, ce genre de choses. C'est là que tes mots-clés issus de l'analyse moodboard entre en jeu.

**[00:01:53]** Le bloc 3, le style visuel. Par exemple, éditorial photographie, film grain, le registre esthétique global. Le bloc 4, la palette et la texture. Par exemple, cream, side green, les détails qui donnent de la profondeur. Et le bloc 5, les paramètres techniques. C'est quelque chose d'optionnel, mais c'est toujours recommandé de le mettre. Vous pouvez même voir avec l'autre pour qu'il l'ajoute dans votre prompt. C'est ce qui va concerner le format et la version du modèle.

**[00:02:16]** Donc la règle dort à retenir. Le sujet, la lumière, puis le style, puis la palette, et puis les paramètres. Toujours dans cet ordre. Et je te dis quelque chose d'important. Ici, tu n'apprends pas juste à prompter, mais tu apprends à modifier. Parce que prompter, une IA peut le faire pour toi, mais sans comprendre la structure, tu resteras bloqué quand ça rate. L'ordre des mots change tout. Un des points les plus sous-estimés du prompting image, l'ordre des mots.

**[00:02:40]** Réorganiser un prompt sans changer un seul mot peut changer le résultat de 50%. Parce que l'IA donne plus de poids aux premiers éléments. Le début du prompt a le poids maximum. Ce que tu mets en premier définit le résultat dominant. Si tu commences par la palette de couleurs, l'IA va privilégier la couleur sur le contenu. Et si tu commences par le sujet, le sujet domine. Le milieu, le contexte et l'ambiance. Style, lumière, atmosphère.

**[00:03:03]** L'IA utilise ces mots pour habiller et contextualiser le sujet. La fin, donc les ajustements, les textures, les couleurs secondaires, les détails. Ça a un impact plus faible, mais essentiel pour la cohérence globale. On ne supprime pas cela, mais on les place correctement. La règle simple, ce qui est important, on met en premier. Le secondaire après et le superflu supprimé. Et maintenant les mots-clés essentiels à connaître par catégorie.

**[00:03:25]** Pour la lumière, on aura le soft light, hard light, studio lighting et autres. Pour le style photographique, on aura éditorial, commercial, lifestyle, backshot et autres. Pour l'ambiance, on aura moody, cinématique, minimaliste, etc. Et les mots à éviter absolument parce qu'ils sont trop vagues, c'est les mots comme nice, cool, beau, magnifique, ultra réaliste, parfait, etc. L'IA ne sait pas quoi faire avec ça, car ça veut tout et rien dire.

**[00:03:49]** Un mot précis vaudra toujours plus que 10 mots vagues. Ceux qui tuent un prompt, plus les erreurs fatales, plus le tableau des outils. Dernière partie de cette vidéo, on a les erreurs qui tuent un prompt et comment choisir le bon outil. Premièrement, quand c'est trop long. Au-delà de 8 mots-clés principaux, l'IA sature. Résultat, confusion et dilution du style. Va à l'essentiel. Deuxièmement, le mauvais ordre. Tu mets la palette avant le sujet.

**[00:04:13]** L'IA va privilégier la couleur sur le contenu. Toujours sujet en premier. Troisièmement, les mots contradictoires. Minimaliste et chargé. Sombre et lumineux. L'IA ne veut pas arbitrer entre des opposés. Elle produit une moyenne incohérente. L'erreur 4, aucune image de référence. Prompte seule et gagne résultat aléatoire. Prompte plus image de référence égale une direction contrôlée. Toujours utiliser une image quand tu peux.

**[00:04:34]** L'erreur 5, copier des promptes trouvés en ligne. Un prompt créé pour une autre marque et déconnecté de ta direction artistique. Tes mots-clés, c'est les tiens. Sur le choix des outils, mid-journée pour la direction artistique, lifestyle, ambiance. La novalana pour l'upscale et la retouche. L'homogénéisation catalogue. Cling et X-Build pour la génération vidéo et les motion content. Et Claude pour analyser, créer les briefs, extraire les mots-clés.

**[00:04:54]** Donc ici, j'ai mis des IA en particulier pour chaque rôle précis. Mais voilà pourquoi X-Build a un budget un minimum conséquent. Car aujourd'hui, directement avec X-Build, on a la possibilité de prendre une direction artistique, lifestyle et ambiance. On peut upscale et retoucher les images générées. On peut directement sur l'outil générer des vidéos avec SIDANCE 2.0 et faire du motion également. Et bien sûr, on garde Claude comme d'habitude pour analyser le brief, l'extraction des mots-clés, etc.

**[00:05:17]** Et donc, chaque outil a un rôle précis. Ne les confonds pas. Le bon outil, au bon moment, c'est des résultats 10 fois meilleurs. Un prompt n'est pas une phrase, mais un brief visuel condensé. Traite-le comme tel.
