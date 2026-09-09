---
type: gabarit
niche: "Arbre à chat"
title: "Gabarit article de blog Chateliers : la base à reprendre pour chaque nouveau guide"
created: 2026-09-09
updated: 2026-09-09
tags: [ecom, niche, blog, gabarit, seo]
---

# Gabarit article de blog Chateliers (base)

> Base validée par Raji le 2026-09-09, après la mise en ligne du bloc Conseils et du gabarit pour toutes les pages. **Chaque nouveau guide part d'ici.** Ce qui est général à toutes les niches (2 000 mots, H3 jamais seul, PAA verbatim, intro en trois temps) vit dans `01_CERVEAU_INTENTION_ET_VEILLE/Referencement_Semantique/Recette article de blog (norme La Meute)`. Ici : ce qui est propre à Chateliers, et le squelette HTML exact que le thème attend.
> Référence visuelle en ligne : `https://chateliers.com/blogs/conseils/arbre-a-chat-maine-coon` (le plus complet) et `chat-griffe-canape` (2 616 mots, le plus long).

## 1. Ce que le thème rend tout seul (ne pas le réécrire dans le corps)

`sections/ch-article.liquid` est monté par défaut sur tout article (`templates/article.json`). Il pose, dans cet ordre :

| Zone | Source | Détail |
|---|---|---|
| Fil d'Ariane | `blog`, `article` | Accueil / Conseils / titre |
| Kicker terra en capitales | **premier tag par ordre alphabétique** | `article.tags.first`, sinon CONSEILS. Shopify trie les tags : le kicker voulu doit être alphabétiquement avant les deux autres |
| H1 Young Serif à gauche | `article.title` | 44 px desktop, 30 mobile |
| Signature et dates | `article.author`, `published_at`, `updated_at` | « Par Raji R. · Publié le 4 septembre 2026 », dates en français par `snippets/ch-date-fr` |
| Image à la une | `article.image` | paysage, largeur 1120, coins 16 px |
| Corps | `article.content` | 820 px, Figtree 16,5 px, interligne 1,72 |
| Encart de partage | fixe | WhatsApp, Facebook, e-mail, copier le lien |
| Maillage produit | métachamp `custom.collection` | « Les {collection} dont parle ce guide » : la collection + ses 2 premiers produits |
| À lire ensuite | `blog.articles` | 3 autres guides, même carte que l'accueil (`snippets/ch-carte-guide`), rangée à glisser sur mobile |
| FAQPage JSON-LD | métachamp `custom.faq` | jamais parsé depuis le corps |

Le même article alimente trois cartes ailleurs : accueil (3 derniers), index `/blogs/conseils`, bas des autres articles. La carte lit `article.image` en **16:9 recadré au centre**, `article.excerpt` (résumé) tronqué à 170 caractères, et calcule le temps de lecture (200 mots/min).

## 2. Le squelette HTML du corps (à coller, puis remplir)

Les classes sont celles que `ch-article.liquid` stylise. Le sommaire reste **vide** : le JS le remplit depuis les H2. Aucun `<h1>` dans le corps.

```html
<p>Réponse directe en première phrase. Deux à trois phrases.</p>
<p>La nuance : ce qui change selon le cas.</p>
<p>L'ouverture : ce que le guide va couvrir, en une phrase par H2.</p>

<div class="ch-retenir">
  <span class="ch-retenir-t">À RETENIR</span>
  <ul>
    <li>Quatre puces d'une ligne, un fait chacune.</li>
    <li>…</li>
    <li>…</li>
    <li>…</li>
  </ul>
</div>

<div class="ch-toc"><span class="ch-toc-t">SOMMAIRE</span></div>

<h2>Première section</h2>
<p>…</p>
<h3>Sous-point</h3>
<p>…</p>
<h3>Deuxième sous-point (un H3 ne vit jamais seul)</h3>
<p>…</p>

<div class="ch-encart">
  <span class="ch-encart-t">Titre court de l'encart</span>
  <p>Un point isolé au milieu du texte : la faute fréquente, le cas limite, le chiffre qui surprend.</p>
</div>

<img src="https://cdn.shopify.com/s/files/1/1028/6730/4831/files/….webp" alt="Ce que montre l'image, en une phrase" width="1400" height="1176" loading="lazy">

<h2>Les trois repères, en un tableau</h2>
<table>
  <thead><tr><th>Repère</th><th>Valeur</th><th>Pourquoi</th></tr></thead>
  <tbody><tr><td>…</td><td>…</td><td>…</td></tr></tbody>
</table>

<h2>Les questions que Google pose sur cette recherche</h2>
<h3>Question PAA reprise mot pour mot ?</h3>
<p>Réponse en 2 à 4 lignes.</p>
<h3>Deuxième PAA ?</h3>
<p>…</p>

<h2>Nos {produits} pour {le cas du guide}</h2>
<p><a href="/collections/{handle}">Ancre descriptive vers la collection</a> puis une phrase qui dit pourquoi.</p>
<p>Un ou deux produits nommés, <a href="/products/{handle}">ancre descriptive</a>, avec la cote qui justifie le choix.</p>
<p>Chute courte.</p>
```

Ordre observé sur les six guides en ligne : intro (3 p) → À retenir → sommaire → 6 à 10 H2 de fond, chacun avec 2 à 4 H3 → 1 à 2 images de corps → 1 tableau récap → H2 PAA (6 à 7 H3) → H2 commerciale. Longueur : 2 000 à 2 600 mots, soit 10 à 13 min de lecture affichées.

## 3. La fiche article côté Shopify

| Champ | Valeur attendue | Pourquoi |
|---|---|---|
| `blog` | `conseils` | seul blog rendu en accueil |
| `title` | question ou promesse concrète, mot-clé dedans, sans « Guide 2026 » | c'est aussi le titre de la carte (2 lignes max) |
| `handle` | le mot-clé sans accents, tirets | fixé une fois, jamais renommé |
| `author` | `Raji R.` | prénom + initiale, jamais « Chateliers » ni « l'équipe » |
| `tags` | 3 tags en minuscules ; **Shopify les trie par ordre alphabétique**, et le kicker est le premier dans cet ordre | ex. `canapé, comportement, griffoir` affiche CANAPÉ ; `ennui, occupation, stimulation` affiche ENNUI. Choisir les deux autres tags pour qu'ils passent après |
| `summary` (excerpt) | 140 à 160 caractères, phrase complète, sans point de suspension | rendu sur les trois cartes, tronqué à 170 |
| `image` | paysage, **sujet au centre**, 1600×900 idéal | la carte recadre en 16:9 centré ; un bandeau 1600×587 perd ses bords, un duo 1400×1176 perd le haut et le bas |
| `image.altText` | ce que montre l'image, une phrase | |
| `templateSuffix` | vide | le gabarit est le défaut ; `ch-guide` reste accepté |
| métachamp `global.title_tag` | 50 à 60 caractères | balise title (espace de noms `global`, pas `custom`) |
| métachamp `global.description_tag` | 140 à 155 caractères | meta description (espace de noms `global`) |
| métachamp `custom.collection` | handle de la collection cible (`arbres-a-chat`, `griffoirs`, `arbres-muraux`, `accessoires`) | maillage descendant automatique |
| métachamp `custom.faq` | JSON `[{"q":"…","a":"…"}]`, les PAA verbatim | FAQPage |

Publication : `articleCreate` en brouillon, puis `isPublished: false` **avec** `publishDate` futur pour programmer (l'inverse est refusé). Paris = UTC + 2 en été : 9 h Paris = `T07:00:00Z`. Outillage prêt : `build-theme/articles/lot2.json` (manifeste modèle), `verif_articles_lot2.py` (norme et gabarit, à passer avant), `creer_articles.py` (création et programmation). Récolte des PAA : `_Scripts/paa_google.py`. Voir `SEO — Carte mots-clés` § 12 quinquies et § 14.

## 4. Voix et interdits (rappel du BRIEF § 0)

- Vouvoiement, phrases courtes, un objet et un usage, jamais une émotion.
- Un chiffre n'entre que sourcé (fiche fournisseur, mesure, relevé). Sinon on écrit « nous ne l'avons pas mesuré », jamais une estimation.
- Zéro tiret cadratin. Un bullet = une ligne. 2 à 6 `<strong>` par article, jamais dans un Hn.
- Mots bannis : craquer, coup de cœur, indispensable, révolutionnaire, incontournable, nos amis les bêtes, tout superlatif non chiffré.
- Aucun visage d'homme ni aucune femme sur les images ; chats, objets, mains suffisent.

## 5. Vérifier avant de dire « en ligne »

```bash
cd "Niches/arbre-a-chat/build-theme"
python3 verif_conseils.py            # 11 contrôles : gabarit, dates FR, À lire ensuite, cartes, liens
python3 seo_audit.py --check maillage --url "https://chateliers.com/blogs/conseils/<handle>"
```

Puis à l'œil sur l'article : le kicker se lit, l'image à la une n'est pas coupée, le sommaire a au moins deux entrées, le bloc « Les … dont parle ce guide » affiche la bonne collection, et « À lire ensuite » ne montre pas l'article lui-même.
