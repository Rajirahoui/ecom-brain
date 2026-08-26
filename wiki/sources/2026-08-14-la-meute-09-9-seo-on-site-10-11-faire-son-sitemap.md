---
type: source
title: "La Meute 9.11 — Faire son sitemap HTML"
created: 2026-08-26
updated: 2026-08-26
tags: [seo, la-meute, sitemap, liquid, shopify, crawl]
sources: "[[raw/transcripts/2026-08-14-la-meute-09-9-seo-on-site-10-11-faire-son-sitemap]]"
auteur: "La Meute — intervenant non nommé (le même que 9.4 à 9.10)"
publie: 2026-06
duree: environ 00:07:00
conflit_interet: "aucun"
---

# La Meute 9.11 — Faire son sitemap HTML

## Résumé

Distinction entre **sitemap XML** (généré automatiquement par Shopify, à laisser tel quel) et **sitemap HTML** (une page à créer soi-même, listant collections, produits et articles, liée depuis le footer).

L'argument central est le même que celui de la leçon précédente : **le sitemap HTML est le filet de sécurité contre les pages orphelines**. Si une page n'a reçu aucun lien entrant, elle reste atteignable par là.

La leçon apporte aussi un usage détourné utile : `@00:01:47`, le sitemap XML d'un site **est le moyen de récupérer toutes ses URL produit** — donc de scraper un concurrent proprement.

## Claims

- **[00:00:00]** `asserted` — **Deux types de sitemap** : le **XML**, généré automatiquement, et le **HTML**, à créer soi-même.
- **[00:00:26]** `asserted` — **Définition** : une page qui référence toutes les pages disponibles du site. Le crawler y arrive et **parcourt toutes les URL une par une**.
- **[00:00:42]** `asserted` — ⭐ **Second intérêt, et c'est le vrai** : **éviter les pages isolées**. Une page vers laquelle personne ne pointe est invisible pour le bot — « le sitemap viendra vous sauver la mise ». → concepts: [[Page orpheline]]
- **[00:01:25]** `asserted` — **Le sitemap XML de Shopify se consulte à `/sitemap.xml`** et se subdivise : un sitemap **produits**, un **pages**, un **collections**, un **blogs**.
- **[00:01:47]** `asserted` — ⭐ **Usage annexe assumé** : « si mon objectif c'est de **scraper**, de récupérer toutes ces pages produits, je peux faire ça ». Le sitemap XML expose la liste complète des URL d'un site.
- **[00:01:47]** `asserted` — **Le sitemap XML est une bonne pratique SEO** et se laisse en place — « au contraire ».
- **[00:02:23]** `asserted` — ⛔⭐ **Règle de sécurité, répétée** : **dupliquer le thème avant toute modification de code**, et **le nommer à la date du jour**. Motif : une ligne modifiée au mauvais endroit peut casser le thème sans qu'on retrouve l'erreur. Précision importante `@00:02:45` : **développer sur le thème EN LIGNE**, pas sur la copie, sinon les modifications ne sont pas visibles — la copie sert d'archive.
- **[00:03:04]** `asserted` — **Procédure, partie 1** : `Modifier le code → Templates → Nouveau fichier` nommé **`page.sitemap.liquid`**, y coller le code fourni sous la vidéo.
- **[00:03:54]** `asserted` — **Procédure, partie 2** : `Sections → Nouveau fichier` nommé **`sitemap.liquid`**, même chose.
- **[00:04:17]** `asserted` — **Procédure, partie 3** : `Pages → Ajouter une page`, l'appeler par exemple **« Plan du site »**, la mettre **visible**, et **sélectionner le modèle `sitemap`**.
- **[00:04:41]** `asserted` — ⚠️ **Défaut connu de la configuration par défaut** : **les articles de blog ne s'affichent pas** chez tout le monde. Correction : `Personnaliser → page du plan du site → identifiant du blog`, qui vaut **`info`** par défaut ; y coller le **handle réel du blog**, lisible dans l'URL (`/blogs/<nom>`).
- **[00:05:54]** `asserted` — ⭐ **Dernière étape, et sans elle tout le reste ne sert à rien** : **faire un lien vers la page**, via `Contenu → Menus`, dans le **menu du footer** (exemple : « menu information »). Sans ce lien, le sitemap est lui-même une page orpheline.
- **[00:06:36]** `asserted` — Une fois en place, **plus rien à faire** : la page vit dans le footer et le bot s'en sert pour accéder à toutes les pages.

## Contradictions repérées

Aucune contradiction interne, ni avec le wiki existant, ni avec les primaires Google.

⚠️ **Une claim à encadrer, sans la refuser.** `@00:01:47` : lire le sitemap XML d'un concurrent pour récupérer ses URL produit. C'est de la **lecture de données publiques**, volontairement exposées par le site — rien à voir avec le piratage de contenu déjà refusé le 2026-08-23 dans le corpus EcomBoss, ni avec l'envoi de faux trafic refusé au module 5. **Licite comme moyen d'analyse concurrentielle** ; ce qu'on en fait ensuite relève du gate — relever des prix et une arborescence, oui ; recopier des descriptions, non.

⚠️ **Cohérence à noter avec 9.10.** Le sitemap HTML est présenté comme le filet contre les pages orphelines, pas comme un substitut au maillage. Les deux leçons se répondent : **9.10 construit le parcours, 9.11 pose la sécurité.** Un sitemap ne dispense d'aucun lien contextuel.

⚠️ **Dette de contenu, identique à 9.8 et 9.9.** Les **deux blocs de code Liquid sont fournis sous la vidéo** et jamais lus. Ils ne sont récupérables ni par le transcript ni par les frames. La logique reste simple à réécrire (boucler sur `collections`, `products`, `blogs`), donc ce n'est pas bloquant.

## Ce que la couche visuelle ajoute

**Non lue. 19 images.** Chemins et noms de fichiers verbalisés ; le code, absent de l'écran comme du son. Priorité visuelle **basse**.

## Hook opérationnel

`knowledge_domain: technical`

- **Cerveau TECHNIQUE** — claim `@00:03:04` : **page.sitemap.liquid + sitemap.liquid + une page au modèle sitemap + un lien dans le footer.** Quatre étapes, à inscrire telles quelles dans la recette build.
- **Cerveau TECHNIQUE** — claim `@00:02:23` : ⛔ **dupliquer le thème avant chaque édition de code, nommer la copie à la date, et travailler sur le thème en ligne.** Règle transverse, déjà rencontrée en 9.8 — à poser une fois pour toutes.
- **Cerveau TECHNIQUE** — claim `@00:04:41` : vérifier que **les articles de blog remontent bien** dans le sitemap HTML ; corriger l'identifiant du blog si nécessaire.
- **Cerveau INTENTION** — claim `@00:01:47` : le `/sitemap.xml` d'un concurrent donne **son arborescence complète**. Outil d'analyse gratuit, à ajouter au teardown concurrent.
