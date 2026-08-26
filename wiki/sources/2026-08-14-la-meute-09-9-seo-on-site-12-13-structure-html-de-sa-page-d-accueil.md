---
type: source
title: "La Meute 9.13 — Structure HTML de la page d'accueil"
created: 2026-08-26
updated: 2026-08-26
tags: [seo, la-meute, structure-hn, liquid, shopify, dawn, audit]
sources: "[[raw/transcripts/2026-08-14-la-meute-09-9-seo-on-site-12-13-structure-html-de-sa-page-d-accueil]]"
auteur: "La Meute — intervenant non nommé ; la majeure partie est une vidéo réemployée de la version 2 de la formation"
publie: 2026-06
duree: environ 00:31:00
conflit_interet: "aucun ; l'auteur montre ses hésitations et ses erreurs sans les couper"
---

# La Meute 9.13 — Structure HTML de la page d'accueil

## Résumé

Audit et correction complète de la **hiérarchie Hn** d'une page d'accueil Shopify (thème Dawn), en direct et **sans préparation** — l'auteur cherche les fichiers devant caméra, se trompe, revient en arrière. C'est un défaut de forme et **une qualité de fond** : on y voit la méthode réelle, pas une démonstration lissée.

Trois apports au-delà du thème Dawn.
⭐ **Une méthode d'audit reproductible** : extension Detailed SEO pour lister les Hn, F12 pour identifier la zone, nom de classe CSS comme mot-clé de recherche dans le code, puis correction dans le `.liquid` — jamais dans le `.json`.
⭐ **Une règle de choix de balise** : `div` pour remplacer un Hn qui entoure une **image**, `p` pour un Hn qui entoure du **texte**.
⛔ **Un avertissement final, donné comme « le point le plus important »** : **ne jamais mettre à jour son thème après avoir modifié le code Liquid.**

Et un refus spontané de l'auteur : `@00:29:43`, il écarte un compteur de stock **« comme c'est pas vrai »**.

## Claims

- **[00:00:00]** `asserted` — **Objectif** : une seule balise **H1**, puis H2, H3 imbriqués dans l'ordre, sans doublon. → concepts: [[Structure Hn]]
- **[00:00:28]** `asserted` — **La démonstration se fait sur Dawn**, mais ce qui est transmis est **la méthodologie** et la justification de chaque décision.
- **[00:02:10]** `asserted` — ⭐ **Outil d'audit : l'extension Detailed SEO**, onglet **Headings**, qui liste toute la hiérarchie de la page.
- **[00:02:38]** `asserted` — ⛔ **Défauts relevés sur Dawn**, et ils sont tous structurels, pas éditoriaux :
  1. **Un H1 vide** contenant **le logo** (donc une image) et non le mot-clé ;
  2. un **H2 « Article ajouté au panier »** venu du panier en tiroir, invisible mais présent ;
  3. des **H3 en double** sur chaque carte collection et chaque carte produit — un pour le texte, un pour l'image ;
  4. **« Informations », « Liens utiles », « Subscribe to our emails »** en H2 dans le **footer**.
- **[00:04:43]** `asserted` — ⭐⭐ **Arbitrage sur la FAQ, argumenté par le jus** : deux FAQ possibles — **classique** (sécurité, délais, rassurance) ou **SEO** (« quelle différence entre une gigoteuse et une turbulette ? »). L'auteur **recommande la FAQ classique** et de **retirer ses balises Hn** : « des balises Hn en plus sur votre page d'accueil, **ça consomme juste plus de puissance pour rien** ». → concepts: [[Jus SEO]], [[Trois piliers CRO]]
- **[00:06:27]** `asserted` — ⭐ **Méthode de localisation** : **F12**, sélectionner l'élément, **lire le nom de classe** (`header__heading`, `drawer__heading`, `card__heading`), et **utiliser ce nom comme terme de recherche** dans les fichiers du thème.
- **[00:07:16]** `asserted` — ⭐⭐ **Distinction fichiers** : les **`.json`** ne contiennent que les **paramètres** de la boutique (ce que règle l'éditeur visuel) — **rien à y modifier**. Le code est dans les **`.liquid`**.
- **[00:07:40]** `asserted` — **Correction 1 — `header.liquid`** : le **logo est enveloppé dans un H1**. « Une image n'a rien à faire dans une balise H1. » Remplacé par un **`div`**.
- **[00:09:35]** `asserted` — ⚠️ **Nuance apportée par ChatGPT et retenue** : sur la **page d'accueil uniquement**, il est **toléré** d'utiliser le logo comme H1, la marque étant l'élément central. Mais **sur les autres pages, non** — et ici on veut le mot-clé dans le H1, donc on remplace.
- **[00:10:41]** `asserted` — **Correction 2 — le panier en tiroir** : les H2 du `cart-drawer` (« Votre panier », « Total estimé », « Article ajouté au panier ») sont dans les **snippets**, pas dans les `.js` ni les `.css`. Trois H2 trouvés, trois corrigés.
- **[00:11:03]** `asserted` — ⭐ **Recommandation CRO au passage** : choisir le panier **en tiroir** plutôt qu'en page ou en notification — « c'est meilleur pour la conversion que de faire une redirection ». → concepts: [[Trois piliers CRO]]
- **[00:13:25]** `asserted` — ⭐⭐ **Règle de remplacement, corrigée en direct** : **`div` pour une image**, **`p` pour du texte** — « c'est la convention à avoir pour du texte ». L'auteur se reprend explicitement après avoir failli mettre un `div` sur du texte.
- **[00:14:20]** `asserted` — ⭐ **Principe de prudence** : « **n'essayez pas de régler des problèmes à l'avance** — si on ne rencontre pas de problème avec un fichier, on n'y touche pas ».
- **[00:15:08]** `asserted` — **Correction 3 — promouvoir un H2 en H1** : le texte de la section **`rich-text.liquid`** devient le H1 porteur du mot-clé.
- **[00:16:09]** `asserted` — **Correction 4 — cartes collection** : les doublons de H3 sont dans **`card-collection.liquid`** (et non dans `collection-list` ni `featured-collection`). Un H3 pour le texte, un pour l'image, un pour la flèche.
- **[00:19:08]** `asserted` — **Correction 5 — cartes produit** : même schéma dans **`card-product.liquid`**, avec « vraiment beaucoup de H3 » et des répétitions que l'auteur ne s'explique pas. Résolution : demander à ChatGPT **lequel retirer, sans le laisser modifier le code**.
- **[00:22:15]** `asserted` — ⚠️ **L'auteur constate que l'IA s'est trompée** sur l'un des choix et corrige lui-même.
- **[00:22:32]** `asserted` — **Correction 6 — articles de blog** : longue recherche infructueuse dans `article-card`, puis découverte que **le bon fichier est `featured-blog.liquid`**. Commentaire honnête : « on n'a pas été malin, on a appris des choses ».
- **[00:25:36]** `asserted` — **Correction 7 — FAQ et footer** : dans **`collapsible-content.liquid`**, passer tous les Hn en `p` ; idem dans le footer (sélecteur de langue, newsletter, titres de menus) — « dans le footer, on n'a pas besoin de balise Hn ».
- **[00:27:14]** `asserted` — ⭐ **Outil de vérification externe : `outiref.fr`**, une fois le site publié — inaccessible tant que la boutique est sous mot de passe. → entities: [[Outiref]]
- **[00:27:47]** `asserted` — **Insérer un bout de Liquid trouvé ailleurs** : `Personnaliser → Ajouter une section → Liquid personnalisé`, coller, puis **déplacer la section** à l'endroit voulu (exemple : sous le bouton d'achat) et ajuster les marges dans le bloc CSS.
- **[00:29:43]** `asserted` — ⛔⭐ **Refus spontané de l'auteur** : à propos d'un extrait de code affichant un **compteur de stock**, il écarte — « **comme c'est pas vrai, évitez trop de mettre ce genre de choses** ». → concepts: [[Fausse urgence]]
- **[00:30:00]** `asserted` — **GPT recommandé pour le Liquid** : `Liquid Programming Bot`, dans l'annuaire des GPT — « c'est ce qu'on aurait dû faire dès le départ ».
- **[00:30:21]** `asserted` — ⛔⭐ **« Le point le plus important », donné en toute fin** : **ne jamais mettre à jour son thème après avoir modifié le code Liquid.** Une mise à jour écrase les fichiers modifiés.

## Contradictions repérées

⭐ **UNE CLAIM QUI CONVERGE AVEC LE GATE, ET ELLE VIENT DE LA SOURCE ELLE-MÊME.**
`@00:29:43` : l'auteur écarte un compteur de stock **parce qu'il est faux**. C'est exactement le motif de [[Fausse urgence]] et du veto de `00_CERVEAU_MERE/04_Conformité HALAL`. À noter, parce que **le même corpus fait l'inverse ailleurs** — compteur de panier à 10 minutes (9.2 `@00:09:27`), prix barrés permanents, « Black Friday illimité ». La ligne existe donc chez l'auteur ; elle n'est simplement pas tenue partout. Utile pour l'arbitrage : ce n'est pas une divergence de principe avec le vault, c'est une inconstance d'application.

⚠️ **Une nuance qui corrige une simplification courante.** `@00:09:35` : le **logo en H1 sur la page d'accueil est toléré**, la marque y étant l'élément central. Beaucoup d'audits SEO le comptent comme une erreur systématique. La position retenue reste défendable — mettre le mot-clé en H1 plutôt que la marque — mais **ce n'est pas la correction d'une faute, c'est un choix**. À écrire comme tel.

⚠️ **Un raisonnement à surveiller : « les Hn consomment du jus ».** `@00:05:10` justifie de retirer les Hn de la FAQ pour économiser de la puissance. **Aucune source primaire n'établit qu'une balise de titre consomme du PageRank** — le jus circule par les **liens**, pas par les titres (9.10 `@00:11:57` le dit d'ailleurs correctement). Ce qui est vrai : **une hiérarchie Hn trop bavarde dilue le sujet de la page** et brouille la compréhension. Le geste est bon, **le mécanisme invoqué est faux**. Claim conservée, mécanisme signalé.

⚠️ **Tension résolue avec 9.7.** 9.7 `@00:20:31` constatait que le titre de collection pouvait se retrouver mal placé ; cette leçon donne la méthode générale pour le corriger. Les deux vont ensemble.

Aucune contradiction avec le wiki existant.

## Ce que la couche visuelle ajoute

**Non lue. 114 images — le plus gros volume de tout le corpus La Meute ingéré à ce jour.** La leçon est **entièrement** une session de code en direct : arborescence du thème, recherches `Ctrl+F`, inspecteur, extension Detailed SEO.

Ce qui est **déjà capturé par le texte** : tous les noms de fichiers, toutes les classes CSS servant de repère, la règle `div`/`p`, l'ordre des corrections. Ce qui manque : le rendu de l'extension et l'état exact du code avant/après.

**Priorité visuelle : moyenne.** Contre-intuitif vu le volume d'images, mais l'auteur verbalise tout ce qu'il fait — c'est précisément parce qu'il cherche en direct qu'il nomme chaque étape à voix haute.

## Hook opérationnel

`knowledge_domain: technical`

- **Cerveau TECHNIQUE** — claim `@00:02:38` : ⭐ **checklist d'audit Hn sur Dawn** — H1 sur le logo (`header.liquid`), H2 du panier tiroir (snippets `cart-drawer`), H3 doublés (`card-collection.liquid`, `card-product.liquid`, `featured-blog.liquid`), Hn du footer et de la FAQ (`collapsible-content.liquid`). À exécuter à chaque build, avant tout contenu.
- **Cerveau TECHNIQUE** — claim `@00:13:25` : **`div` pour une image, `p` pour du texte.** Règle simple, à ne pas inverser.
- **Cerveau TECHNIQUE** — claim `@00:06:27` : **méthode de localisation par nom de classe** (F12 → classe → recherche dans le thème). Transposable à n'importe quel thème.
- **Cerveau TECHNIQUE** — claim `@00:07:16` : **`.json` = réglages, `.liquid` = code.** Ne jamais chercher une balise dans un `.json`.
- **Cerveau TECHNIQUE** — claim `@00:30:21` : ⛔ **ne jamais mettre à jour le thème après modification du Liquid.** À porter au même niveau que « dupliquer avant d'éditer » (9.8, 9.11).
- **Cerveau TECHNIQUE** — claim `@00:27:14` : **`outiref.fr`** comme vérification externe après mise en ligne.
- **Cerveau TECHNIQUE** — claim `@00:11:03` : **panier en tiroir**, meilleur pour la conversion qu'une redirection.
- **Cerveau MERE** — claim `@00:29:43` : la source **écarte elle-même** un compteur de stock faux. Argument utile à opposer au reste du corpus.
