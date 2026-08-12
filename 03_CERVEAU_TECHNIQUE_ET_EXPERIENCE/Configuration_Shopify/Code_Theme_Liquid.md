---
type: methode
title: Code thème Liquid — écrire du .liquid sans casser le gate
cerveau: TECHNIQUE
updated: 2026-08-12
tags: [liquid, theme, shopify, sections, a11y, performance]
---

# 🧩 Code thème Liquid

> **Mission.** Écrire le peu de Liquid qu'il faut, bien. Ce fichier ne réapprend pas Liquid — deux skills le font mieux — il fixe **ce qui, dans du code de thème, fait rater le gate** : un compteur qui ment, un prix HT, une image interdite, 300 ko de JS, un contraste illisible.
> **Entrées** : `Blueprint store` (sections ordonnées, IDs `[BP-...]`), tokens figés, budget de poids, `Copy.md`.
> **Sortie** : sections / blocks / snippets versionnés, budget respecté, zéro string codée en dur.
> **Hub du cerveau** : [[03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/00_Cerveau TECHNIQUE]].

> [!danger] Ce fichier couvre le **thème**. Liquid rend aussi tes e-mails.
> Shopify utilise Liquid dans quatre contextes de plus, et sa propre documentation les exclut explicitement de la référence des thèmes. Le gate, lui, ne les exclut pas — voir §4bis. Un store peut être irréprochable sur ses pages et mentir dans son e-mail de confirmation.

---

## 1. Quand écrire du Liquid — l'échelle de décision

Le Liquid est le **deuxième** barreau, jamais le premier.

| Barreau | Question | Si oui |
|---|---|---|
| 1 | Le thème natif sait-il déjà le faire ? | régler dans l'éditeur, ne rien coder |
| 2 | Une section / un snippet / un metafield résout-il en quelques dizaines de lignes ? | **coder ici** |
| 3 | Ni l'un ni l'autre ? | app tierce — dernier recours, coût mesuré |

Détail de l'arbitrage et du coût caché d'une app : [[03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Configuration_Shopify/Integrations_Apps]].

> [!warning] Le Liquid n'est pas gratuit non plus
> Chaque section sur mesure est du code à maintenir à chaque mise à jour de thème. On code quand le natif ne sait pas faire, pas quand le natif fait *presque*.

## 2. Anatomie du thème — vocabulaire partagé

```
sections/    modules pleine largeur avec {% schema %} — hero, grille produit, preuve
blocks/      composants imbriquables avec {% schema %} — slide, item, bloc texte
snippets/    fragments réutilisables via {% render %} — bouton, icône, helper image
layout/      enveloppe de page — doit contenir {{ content_for_header }} et {{ content_for_layout }}
templates/   fichiers JSON : quelles sections sur quel type de page
config/      settings_schema.json + settings_data.json — les réglages globaux
locales/     fr.json, fr.schema.json — TOUTES les chaînes visibles
assets/      CSS/JS/images statiques — à éviter, préférer {% stylesheet %} / {% javascript %}
```

| Besoin | Utiliser | Pourquoi |
|---|---|---|
| Module pleine largeur réglable dans l'éditeur | **section** | a un `{% schema %}`, apparaît dans l'éditeur, accueille des blocks |
| Petit composant imbriquable avec réglages | **block** | a un `{% schema %}`, s'imbrique dans sections et blocks |
| Logique réutilisable, non réglable par le marchand | **snippet** | pas de schema, appelé par `{% render %}`, prend des paramètres |
| Logique partagée entre blocks | **snippet** | un block ne peut pas `{% render %}` un autre block |

## 3. Les huit pièges qui coûtent une session

Ceux-là ne se devinent pas — ils viennent du moteur, pas du style.

1. **Pas de parenthèses** dans une condition — imbriquer des `{% if %}`.
2. **Pas de ternaire** — `{% if cond %}a{% else %}b{% endif %}`, toujours.
3. **`for` plafonne à 50 itérations** — au-delà, `{% paginate %}`.
4. **`contains` ne marche que sur des chaînes** — impossible de tester un objet dans un tableau.
5. **`{% stylesheet %}` et `{% javascript %}` n'interprètent pas le Liquid** — pour du CSS dynamique, c'est `{% style %}`.
6. **Un snippet ne voit pas la portée externe** — tout se passe en paramètre de `{% render %}`.
7. **`include` est déprécié** — `{% render %}` uniquement.
8. **Un seul `{% stylesheet %}` et un seul `{% javascript %}` par fichier** — le second lève une erreur.

## 4. HALAL dans le code — où le mensonge s'écrit physiquement

C'est la section qui justifie ce fichier. Les interdits du gate ne sont pas abstraits : ils ont une forme en Liquid, et c'est presque toujours la solution la plus facile à écrire.

| Interdit | La forme qu'il prend en code | Ce qu'on fait à la place |
|---|---|---|
| **Fausse urgence** | `setInterval` dans `{% javascript %}` qui réinitialise un compte à rebours à chaque visite ; `{% assign deadline = 'now' | date: '%s' | plus: 3600 %}` | une promotion à date de fin **réelle**, stockée en metafield, qui expire vraiment — ou aucun compteur |
| **Fausse rareté** | `{% assign stock = 7 %}` codé en dur ; « plus que X en stock » affiché sans lire `variant.inventory_quantity` | afficher l'inventaire **réel** via `variant.inventory_quantity`, ou ne rien afficher |
| **Prix barré fictif** | `compare_at_price` renseigné dans l'admin sans que ce prix ait été pratiqué | `{% if variant.compare_at_price > variant.price %}` **seulement** si le prix de référence a réellement été appliqué, avec sa période |
| **Faux avis** | metafield `reviews` peuplé à la main, `{% for review in section.settings.fake_reviews %}` | pas de bloc avis sur un store neuf. Assumer l'absence : c'est licite et ça se dit |
| **Image interdite** | `image_picker` dont le visuel par défaut montre un visage ; `placeholder_svg_tag` figuratif | produit seul, mains, plans d'objet. **Zéro visage d'homme, aucune femme** — filtrer avant l'upload, pas après |
| **Délai flou** | `{{ 'shipping.fast' | t }}` = « livraison rapide » | délai **décomposé** et constaté : traitement + acheminement. Voir `01_CERVEAU_INTENTION_ET_VEILLE/Google_Ads_Search_PMax/Merchant_Center_et_Flux_Produit` |

> [!danger] Le test du code
> Avant de committer une section : **est-ce que ce que ce code affiche serait encore vrai si le client pouvait voir la base de données ?** Si non, c'est un mensonge, quelle que soit son élégance technique. On supprime, on ne déguise pas.

## 4bis. Liquid hors du thème — le point aveugle du gate

Source : `wiki/sources/2026-08-12-shopify-dev-liquid-reference`, label `cited`. Concept : `wiki/concepts/Liquid`.

| Contexte | Ce qu'il rend | Couvert par la référence des thèmes ? |
|---|---|---|
| **Thème** | les pages du store | oui — c'est l'objet de ce fichier |
| **Notification templates** | **e-mails transactionnels** : confirmation de commande, expédition, remboursement | **non** |
| **Shopify Flow** | contenu dynamique des automatisations | **non** |
| **Order printer templates** | documents de commande imprimés | **non** |
| **Packing slip templates** | bons de livraison | **non** |

La documentation officielle le dit mot pour mot : « **These variations aren't included in this reference.** » Maîtriser le Liquid de thème ne donne donc **aucune** garantie sur un e-mail transactionnel — objets différents, filtres différents, aucun `{% schema %}`, aucun `{% stylesheet %}`.

> [!danger] Ce que ça change pour le gate
> `00_CERVEAU_MERE/01_Constantes_Operateur` §2 exige la transparence dropshipping « en page produit, page livraison, FAQ **et email de confirmation** ». Cet e-mail est un *notification template*. Tant qu'on ne l'ouvre pas, la conformité s'arrête à la porte du checkout — le client découvre le fonctionnement réel après avoir payé, ce qui est exactement l'opacité que le gate interdit.

**Conséquence opérationnelle** — quatre vérifications à faire dans les notification templates, pas seulement dans le thème :

1. **Mention dropshipping / sur-commande** présente dans l'e-mail de confirmation.
2. **Délai annoncé décomposé** (traitement + acheminement), identique au mot près à la page Livraison et au flux Merchant Center.
3. **Zéro promesse ajoutée** par l'e-mail que le store ne fait pas — un « livraison express » de template par défaut est une promesse que personne n'a validée.
4. **Aucune image interdite** dans les en-têtes d'e-mail : mêmes règles que partout, zéro visage d'homme, aucune femme.

Les templates par défaut de Shopify sont rédigés pour un marchand qui expédie lui-même. Ils sont donc **faux par défaut** dans un modèle dropshipping : ils se relisent et se réécrivent, ils ne se laissent pas tels quels.

## 5. FR/EU dans le code

| Contrainte | Écriture Liquid |
|---|---|
| Prix **TTC** | `{{ product.price | money }}` avec la devise du marché réglée sur EUR et les taxes incluses dans le paramétrage boutique — jamais un calcul de TVA à la main dans le template |
| Frais de port annoncés avant checkout | bloc dédié en page produit, pas seulement au panier |
| Rétractation 14 j, CGV, mentions légales | pages réelles, liées depuis le footer de `layout/theme.liquid` |
| Langue | **toutes** les chaînes via le filtre `t`, `locales/fr.json` rempli. Une chaîne codée en dur est un défaut, même en français |
| Transparence dropshipping | mention en page produit, page livraison, FAQ et email de confirmation — mêmes mots partout |

## 6. Tokens → CSS

Les tokens décidés dans [[03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Design_et_UX/Design tokens]] ne se recopient pas en dur dans les composants. Ils descendent en variables CSS.

```liquid
{%- comment -%} statique : le composant, une seule fois {%- endcomment -%}
{% stylesheet %}
  .preuve { display: grid; gap: var(--space-3); color: var(--color-text); }
{% endstylesheet %}

{%- comment -%} dynamique : ce qui dépend d'un réglage {%- endcomment -%}
{% style %}
  .section-{{ section.id }} { background: {{ section.settings.bg }}; }
{% endstyle %}
```

Deux règles de mapping :

- **une seule propriété qui varie** → variable CSS inline : `<div style="--gap: {{ block.settings.gap }}px">`
- **plusieurs propriétés qui varient ensemble** → la valeur du `select` **est** la classe : `<div class="{{ block.settings.layout }}">`

Une couleur écrite en dur dans un composant est une dette : elle échappe au thème, au dark mode et à toute refonte.

## 7. Budget de poids

Le budget est fixé au blueprint, pas découvert à la fin — voir [[03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Design_et_UX/Optimisations_Vitesse_et_Mobile]].

- **CSS et JS au composant** : `{% stylesheet %}` / `{% javascript %}` dans le fichier de la section. Shopify les regroupe. Pas de fichier `assets/custom.css` fourre-tout.
- **Images** : toujours `image_url` avec une largeur, puis `image_tag` — jamais l'original. `loading="lazy"` sauf le visuel au-dessus de la ligne de flottaison, qui doit être `eager`.
- **Zéro dépendance** : pas de jQuery, pas de librairie de carrousel. Le JS d'une section tient en quelques dizaines de lignes ou la section est trop ambitieuse.
- **Boucles** : `{% paginate %}` au-delà de 50. Une boucle imbriquée sur `all_products` fait tomber le TTFB.

## 8. Accessibilité — le minimum opposable au gate

Le détail vit dans le skill `liquid-theme-a11y` (patterns WCAG 2.2 pour fiche produit, carrousel, tiroir panier, filtres, formulaires). Ce qui est **contrôlé au SHIP GATE § Brand** :

| Point | Seuil |
|---|---|
| Contraste texte normal | **4.5:1** |
| Contraste texte large (≥18px) et composants d'interface | **3:1** |
| Focus visible au clavier | obligatoire, contraste 3:1 |
| `prefers-reduced-motion` | bloc `@media` présent, animations neutralisées |
| Lien d'évitement + `<main id="main-content">` | présents dans le layout |
| Information portée par la couleur seule | interdite — toujours doubler d'un texte ou d'une icône |

Réflexe : **HTML sémantique d'abord, ARIA seulement quand le natif ne suffit pas.** `<details>/<summary>` pour un accordéon, `<dialog>` pour une modale — pas un `<div>` avec quinze attributs.

## 9. Traductions et documentation

- **Toute chaîne visible passe par `t`**. Clés en `snake_case`, hiérarchie à 3 niveaux max, groupées par composant : `sections.hero.heading`.
- Les labels de `{% schema %}` utilisent le préfixe `t:` et vivent dans `fr.schema.json`.
- **Tout snippet porte un `{% doc %}`** : description, `@param {type} nom`, `@example`. Un snippet sans doc est un snippet que la session suivante réécrira.

## 10. Skills à invoquer

| Skill | Quand |
|---|---|
| `shopify-liquid-themes` | écrire une section, un block, un snippet — schema, réglages, `{% stylesheet %}`, LiquidDoc, traductions |
| `liquid-theme-a11y` | tout composant interactif : carrousel, tiroir panier, filtres, modale, formulaire |
| `shopify-plugin:shopify-liquid` | référence objets / filtres / tags officielle en cas de doute |
| `ui-ux-pro-max:ui-ux-pro-max` | avant de coder : la forme du composant, pas son code |

## 10bis. Outillage officiel — avant la relecture humaine

Trois outils Shopify, cités par la doc officielle (source: `wiki/sources/2026-08-12-shopify-dev-liquid-reference`) `cited`. Ils s'utilisent dans cet ordre.

| Outil | Ce qu'il fait | Quand |
|---|---|---|
| **Shopify CLI for Themes** — REPL | évalue une expression Liquid **sans déployer** | dès qu'on doute d'un filtre, d'un objet ou d'une chaîne de filtres |
| **Shopify CLI for Themes** — `theme dev` | serveur local avec rechargement à chaud sur le vrai store | pendant l'écriture des sections |
| **Theme Check** | linter en ligne de commande, aussi extension VS Code officielle | avant toute relecture humaine, et avant le gate |

> [!important] Le linter passe avant l'humain
> Ce que Theme Check attrape ne doit jamais consommer du temps de relecture : `include` déprécié, variable inexistante, traduction manquante, image sans dimension, JSON de schema invalide. La relecture humaine se réserve à ce qu'aucun outil ne voit — le §4, c'est-à-dire ce que le code **affirme au client**.

Ordre complet : **REPL** (je doute) → **`theme dev`** (je construis) → **Theme Check** (je nettoie) → **relecture §4** (je vérifie que ça ne ment pas) → **SHIP GATE**.

## 11. Anti-patterns

1. **Coder une section pour un besoin que le thème couvre déjà** — dette pure.
2. **Chaîne codée en dur** au lieu du filtre `t` — bloque toute traduction et tout réemploi.
3. **Couleur ou espacement en dur** dans un composant au lieu d'une variable de token.
4. **Liquid dans `{% stylesheet %}`** — ça ne s'interprète pas, et l'erreur est silencieuse.
5. **`include`** au lieu de `{% render %}`.
6. **Snippet sans `{% doc %}`**.
7. **Compteur, stock ou avis fabriqués** — §4, veto absolu.
8. **`<div>` cliquable** au lieu d'un `<button>` — inaccessible au clavier, et le gate le voit.
9. **Fichier `assets/custom.css` fourre-tout** — casse le regroupement par composant et le budget.
10. **Image servie en taille originale** — le poste n°1 du poids de page.

## 12. Definition of done

- [ ] Chaque section du blueprint porte son ID `[BP-...]` en commentaire Liquid.
- [ ] Zéro chaîne visible hors `locales/fr.json` — vérifié par recherche de texte brut dans les `.liquid`.
- [ ] Zéro couleur, taille de police ou espacement en dur : tout passe par une variable de token.
- [ ] Chaque snippet a son `{% doc %}` avec `@param` et `@example`.
- [ ] `{% stylesheet %}` / `{% javascript %}` par composant, aucun fichier fourre-tout, zéro dépendance externe.
- [ ] Toutes les images via `image_url` + largeur, `lazy` sauf au-dessus de la ligne de flottaison.
- [ ] Contraste 4.5:1, focus visible, `prefers-reduced-motion`, lien d'évitement, `<main>` unique.
- [ ] **Theme Check passé, zéro avertissement non traité** — le linter avant la relecture humaine, jamais l'inverse.
- [ ] **§4 relu ligne à ligne** : aucun compteur, stock, avis, prix barré ou délai qui ne soit adossé à un fait vérifiable.
- [ ] **§4bis fait** : notification templates relus — mention dropshipping présente, délai décomposé identique au site, aucune promesse ajoutée par le template par défaut, aucune image interdite en en-tête.
- [ ] Prix TTC, frais annoncés avant checkout, pages légales liées au footer.
