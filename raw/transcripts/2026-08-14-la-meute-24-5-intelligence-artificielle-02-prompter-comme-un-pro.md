---
type: transcript
title: "Prompter comme un pro"
cours: "5 - Intelligence Artificielle"
source: "Skool — La Meute"
source_url: "https://www.skool.com/la-meute/classroom/bd310c03?md=4c4eb4f917484ef4b7d179e80ff60afe"
duree: 00:04:23
capture: 2026-08-14
methode: whisper (whisper-large-v3-turbo) + 7 images cles
mots: 986
tags: [ecom, raw, transcript, la-meute]
---

# Prompter comme un pro

> 5 - Intelligence Artificielle · leçon 2 · 00:04:23

> [!note] Couche visuelle — 7 images cles dans `raw/skool-la-meute/frames/la-meute-24-5-intelligence-artificielle-02-prompter-comme-un-pro/`
> Non encore decrites : la lecture des gestes et des valeurs saisies se fait a l'ingest, module par module.
**[00:00:00]** Salam alaykum wa khatamdallah. Aujourd'hui on se retrouve pour la deuxième vidéo comment bien prompter Claude. Premièrement, le mauvais réflexe que tout le monde a. Pourquoi tu es prompte ne donne pas ce que tu veux ? La plupart des gens tapent une question rapide et espèrent que Claude devine le reste. C'est comme appeler un prestataire et lui dire fais moi quelque chose de bien sans aucun brief. Comme si demain j'allais contacter par exemple un designer afin de lui demander de me créer un logo, mais sans que d'ailleurs je lui demande ce que moi je veux ou ce que je préfère.

**[00:00:27]** Claude il est intelligent mais il ne lit pas dans les pensées. Plus tu lui donnes de contexte, plus il te donne exactement ce que tu veux. Le vrai secret, traite Claude comme tu traiterais un collaborateur très compétent qui ne connaît pas encore ton business. On va directement attaquer la structure d'un bon prompt. Pour ce faire, on va partir sur trois niveaux. Du niveau débutant au niveau pro. Premièrement le niveau débutant.

**[00:00:43]** Les trois éléments de base. Étape 1. Poser le contexte. Qui tu es ? Quel est ton objectif ? Ce que Claude doit savoir sur ton business. Par exemple, gérer une boutique e-commerce, le sac de voyage premium ciblant les voyageurs fréquents. Étape 2. Définir la tâche. Quelle action précise tu veux que Claude fasse ? Écrire, analyser, comparer, coder. Plus c'est précis, meilleur est le résultat. Étape 3. Spécifier les règles.

**[00:01:03]** Quel ton ? Quel format ? Quelle longueur ? Des exemples à fournir ? Des mots à éviter. Un exemple complet. Donc ici on peut voir. Je suis le gérant de saccabine.com. On a déjà répondu à la première étape. Si tu es, quel est ton objectif ? Que Claude doit savoir sur ton business. Une boutique de sacs de voyage premium. Ensuite, on attaque avec l'étape 2. Définir la tâche. Rédige-moi une fiche produit pour ce sac à dos 40 litres.

**[00:01:20]** Puis l'étape 3. Spécifier les règles. Dans un ton direct et rassurant. Sans superlatif. En mettant en avant la légèreté et la conformité cabine. Dans un format avec telle accroche, X bénéfices, plus spec, etc. Voici un exemple de fiche que j'aime. Donc ici on peut même lui donner un exemple. Par exemple prendre directement une fiche produit sur le site de sa cabine. Et lui fournir comme exemple pour qu'il s'aide de cela.

**[00:01:39]** Donc ce prompt niveau débutant, il fonctionne. On aura quelque chose d'utilisable. Mais ce ne sera pas encore optimisé. Puis on va attaquer avec le niveau intermédiaire. Le prompt structuré. Tu appliques les 3 éléments de base qu'on a vu juste avant. Contexte, plus tâches, plus règles. Donc je gère une boutique e-com spécialisée dans les articles de voyage. Je dois rédiger des fiches produits SEO pour mon site. Rédige une fiche produit optimisée pour X produits de la collection X.

**[00:02:03]** Les règles de rédaction. Ton neutre, professionnel, factuel. Tu décris que tu n'embellis pas. Jamais de qualité, premium, confort, robustesse, durabilité, superlative. Utilise uniquement le, la, les, jamais, ce, c'est, nos, n'autres. 150 à 200 mots maximum. Format HTML. Liste à plus de caractéristiques en début texte. Ajouté avec le mot clé principal. Paragraphe, descriptif, factuel, etc. Donc ici on voit qu'on a encore plus structuré le prompt avec les 3 éléments de base.

**[00:02:27]** Et pour finir, le niveau pro avec le prompt complet avec la structure en 8 points. C'est celui qu'on utilise en production pour une boutique sérieuse. Chaque élément à sa place. Premièrement, le contexte de la tâche. Je gère une boutique e-com. Cette fiche produit sera publiée sur ma page produit Shopify. Il doit convertir tout en respectant les principes de BSLM. Aucune promesse non vérifiable, aucune exagération, description fidèle à la réalité uniquement.

**[00:02:48]** Ton contexte. Donc on va donner le contexte du ton. Le ton neutre, professionnel, direct. Jamais commercial ni agressif. Jamais de familiarité. Tu décris, tu n'embellis pas. Background data, documents et images. Voici les caractéristiques du produit copié depuis ma fiche fournisseur. Donc ici on va pouvoir lui donner les caractéristiques directement récupérées depuis la fiche fournisseur. Un exemple de fiche produit qu'on a déjà rédigé et qui correspond à ce style.

**[00:03:09]** Ou qu'on peut justement trouver sur le site sa cabine ou ailleurs. Le quatrième point. Décrire la tâche ainsi que les règles. Donc rédiger une fiche produit en HTML de 150 à 200 mots avec des règles strictes. Jamais qualité premium, confort, robustesse, durabilité, superlatif, jugement, subjectif. Jamais ce, c'est, no, nôtre. Uniquement le, la, les. Pas de mention de stock, pas de storytelling inutile, etc. Pour le cinquième point, on va directement donner un exemple.

**[00:03:33]** Voici un exemple de fiche dans le style exact que je veux. Le sixième point, immediate task description. Donc on va directement lui dire, rédige maintenant la fiche produit pour le nom du produit, la collection associée ainsi que les caractéristiques. Le septième point, lui donner le format obligatoire. En l'occurrence ici pour la description, on va proposer un format HTML avec une liste à plus de caractéristiques principales.

**[00:03:52]** H2 avec mot clé principal, paragraphe factuel descriptif, que ce soit le H3. Donc toute la balise à chaîne avec le majeur interne. Puis le huitième point, de lui dire avant de rédiger, vérifie mentalement que tu respectes tous les contacts. Que tu respectes toutes les contraintes, notamment l'absence de superlatif, les déterminants corrects, la longueur maximale de 200 mots. Donc ça va lui permettre de réfléchir étape par étape.

**[00:04:11]** Ici, on a la différence entre le niveau débutant et le niveau pro. C'est pas la complexité, mais la précision. Plus ton prompt est précis, moins tu passes de temps à corriger. Un bon prompt que tu construis une fois, tu l'utilises des centaines de fois. C'est pas la même chose.
