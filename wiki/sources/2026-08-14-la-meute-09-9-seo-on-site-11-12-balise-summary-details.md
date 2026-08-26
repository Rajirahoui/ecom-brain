---
type: source
title: "La Meute 9.12 — La balise summary / details"
created: 2026-08-26
updated: 2026-08-26
tags: [seo, la-meute, html, accordeon, page-accueil, metadescription, lsi]
sources: "[[raw/transcripts/2026-08-14-la-meute-09-9-seo-on-site-11-12-balise-summary-details]]"
auteur: "La Meute — intervenant non nommé (le même que 9.4 à 9.11)"
publie: 2026-06
duree: environ 00:07:00
conflit_interet: "démonstration faite sur un « shop poubelle » que l'auteur qualifie lui-même de non travaillé"
---

# La Meute 9.12 — La balise summary / details

## Résumé

Une technique en deux temps pour donner du texte à Google sur la page d'accueil **sans alourdir la page pour le visiteur** : un premier texte court et brandé, puis un **bouton `<summary>`** qui déplie un second texte, celui-là optimisé SEO, dans une balise `<details>`.

Deux choses la rendent intéressante. D'abord **une observation empirique** (`@00:02:13`) : après avoir mis ce bloc en place, **Google a ignoré la meta description fournie et en a composé une à partir du texte replié** — preuve que le contenu est bien lu et pondéré malgré le repli. Ensuite, la reprise de la **technique des noms propres** déjà vue en 9.7, ici expliquée par un cas vécu et par sa conséquence mesurée.

L'auteur montre sa propre page en la critiquant : trop de gras, tournures manifestement générées, tirets caractéristiques de ChatGPT.

## Claims

- **[00:00:00]** `asserted` — **Définition** : `<details>` / `<summary>` est une balise HTML native qui **cache le texte à l'utilisateur mais pas au crawler**. « On ne va pas vraiment le cacher » — l'utilisateur y accède **en cliquant sur un bouton**.
- **[00:00:24]** `asserted` — ⭐ **Raison d'être** : au lancement, une page d'accueil n'a **que des produits et peu de texte**. Il faut donner « de la matière » à Google — un texte optimisé **et porteur de quelques liens** vers les collections. → concepts: [[Maillage interne]]
- **[00:00:50]** `asserted` — ⭐ **Structure en deux temps** : un premier texte **brandé** visible, puis un bouton (« en savoir plus sur… ») qui déplie un **second texte, celui-là optimisé SEO**.
- **[00:01:12]** `asserted` — **Autocritique** : la démonstration se fait sur un « shop poubelle ». L'auteur pointe ses propres défauts — **trop de gras**, tournures « vraiment cramées » (« des matières rassurantes au cœur des saisons »), et **les tirets que ChatGPT seul aime utiliser**. Consigne : **retravailler les textes de façon plus humaine**. → concepts: [[Contenu IA]]
- **[00:02:13]** `asserted` — ⭐⭐ **Observation empirique, la claim la plus intéressante de la leçon** : après la mise en place du bloc, **Google a abandonné la meta description fournie** et en a **composé une à partir du texte replié**, en reprenant des phrases et des mots-clés. Conclusion tirée : **le texte dans `<details>` est bien pris en compte**.
- **[00:02:56]** `asserted` — ⭐ **Corollaire rassurant** : « il ne faut pas paniquer si votre meta description n'est pas celle que vous avez indiquée — c'est qu'il a trouvé sur votre site un contenu **plus intéressant** ». → concepts: [[CTR]]
- **[00:03:16]** `asserted` — **Mise en œuvre** : le premier texte via une section **« texte enrichi »** standard ; le bouton via une section **« Liquid personnalisé »**, où l'on colle le code fourni sous la vidéo.
- **[00:03:57]** `asserted` — **Anatomie** : la balise `<details>` contient le bloc ; la balise `<summary>` porte **le libellé du bouton**.
- **[00:04:16]** `asserted` — ⭐ **Optimiser le libellé du bouton** : y mettre un **mot-clé**, « pour que ce texte soit affilié à ce mot-clé ». Exemple donné : remplacer « en savoir plus sur notre démarche » par **« en savoir plus sur gigoteuse turbulette »**.
- **[00:04:38]** `asserted` — **Le style du bouton est modulable** (couleur, survol, flèche) via le bloc `<style>`. Pour qui ne code pas : passer le code et les couleurs de la marque à ChatGPT — La Meute fournit un **GPT « expert Liquid »**.
- **[00:05:02]** `asserted` — ⭐⭐ **Technique des noms propres, avec un cas vécu.** Sur une niche de vêtements de luxe, l'auteur a cité dans son texte **des marques, des montres, des événements et des sports associés au luxe (le golf)**. Motif : « l'IA ne le fait jamais par défaut — jamais elle n'ira citer des noms de concurrents, des marques, des sports ». Effet prêté : Google « remarque que ça, c'est de l'humain ». → concepts: [[Contenu IA]]
- **[00:06:07]** `asserted` — **Et c'est ce texte-là que Google a repris** dans la meta description — « évidemment il n'a pas repris les noms des concurrents, mais il a repris les phrases autour ». L'auteur rattache la technique aux **LSI**, appliqués aux noms propres. → concepts: [[LSI]]
- **[00:06:33]** `asserted` — **Ordre de travail conseillé** : rédiger le texte d'abord, **puis** demander à l'IA de le convertir en HTML et de l'insérer dans la balise.

## Contradictions repérées

⚠️ **UNE TECHNIQUE À LA FRONTIÈRE, QUI TIENT — mais dont il faut nommer la limite.**
Mettre du texte SEO derrière un bouton relève d'un geste ancien et suspect : **écrire pour le robot ce qu'on n'assume pas de montrer au visiteur**. Trois éléments font que la technique **passe** ici :
1. Le contenu **n'est pas caché** — `<details>` est un élément d'interface natif, accessible en un clic, exploité par les lecteurs d'écran, et c'est un accordéon comme une FAQ.
2. `wiki/sources/2026-08-24-google-search-central-helpful-content` condamne le contenu **conçu pour manipuler le classement**, pas le contenu replié. Un texte de marque replié dans un accordéon n'est pas du cloaking — le cloaking consiste à servir **un contenu différent** au robot et à l'humain, ce qui n'est pas le cas.
3. L'observation `@00:02:13` montre que Google **le lit et l'utilise**, sans pénalité observée.

⛔ **La limite** : si le texte replié est du **remplissage de mots-clés que personne n'a l'intention de lire**, alors on retombe exactement dans ce que la primaire nomme signal d'alerte — et dans le grief de bourrage déjà en réserve dans [[SEO canal de capitalisation]]. **Le test est simple : le texte replié doit valoir d'être lu.** Un client qui clique doit y trouver quelque chose.

⚠️ **La technique des noms propres exige une vérification de véracité.** `@00:05:02` : citer des marques, des événements, des sports. Tant qu'on **décrit un contexte réel**, aucun problème. Dès qu'on suggère une **association, un partenariat ou une comparaison qui n'existe pas**, on bascule dans [[Preuve invérifiable]] et dans le `tadlis` du module 3 (3.4 `@00:21:18`). Citer « le golf » dans un texte sur le luxe est neutre ; laisser entendre qu'on équipe une marque connue ne l'est pas.

⚠️ **Le mécanisme prêté à Google est spéculatif.** « Google remarque que ça, c'est de l'humain » (`@00:05:02`) est un raisonnement de l'auteur, pas une mesure. Ce qui est **observé**, c'est que Google a repris ce texte pour la meta description — ce qui montre l'indexation, pas une détection d'humanité. Claim conservée, mécanisme signalé comme `speculation`.

Aucune contradiction interne.

## Ce que la couche visuelle ajoute

**Non lue. 13 images.** Le code est en description, comme partout dans ce module. Le rendu du bouton est décrit oralement. Priorité visuelle **basse**.

## Hook opérationnel

`knowledge_domain: technical`

- **Cerveau TECHNIQUE** — claim `@00:00:50` : ⭐ **bloc `<details>`/`<summary>` en fin de page d'accueil** — texte brandé visible, texte long replié. Section Liquid personnalisé, pas d'application tierce.
- **Cerveau TECHNIQUE** — claim `@00:04:16` : **mettre un mot-clé dans le libellé du bouton**, pas une formule creuse.
- **Cerveau INTENTION** — claim `@00:02:13` : **Google peut réécrire la meta description** à partir du contenu de la page. Ne pas s'en alarmer et ne pas traiter la meta comme une garantie d'affichage.
- **Cerveau CREATION** — claim `@00:05:02` : **citer des noms propres réels** pour sortir du texte générique — sous condition d'exactitude stricte.
- **Cerveau CREATION** — claim `@00:01:12` : **retirer les marqueurs d'IA** — excès de gras, tirets cadratins, formules d'ambiance. Contrôle à ajouter avant publication.
- ⚠️ **Cerveau MERE** — le texte replié doit **valoir d'être lu**. Un accordéon rempli de mots-clés est du bourrage, et le gate doit pouvoir le refuser.
