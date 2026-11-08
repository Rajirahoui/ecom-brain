---
name: shopify-liquid
description: Écrire, cloner et corriger des sections et des blocs Liquid pour un thème Shopify (Online Store 2.0) — anatomie d'une section, schema et settings, blocs de section et theme blocks, clonage propre d'une section concurrente, et la procédure de publication fail-closed (thème dupliqué, préversion, feu vert explicite). À ouvrir AVANT d'écrire la première ligne de Liquid, avant de cloner une section vue chez un concurrent, et avant toute modification d'un fichier de thème.
---

# Sections et blocs Liquid — le manuel de l'atelier

> **Règle qui prime sur tout ce fichier : on ne publie jamais un thème sans feu vert explicite
> de l'utilisateur, à chaque fois.** On travaille sur un **thème dupliqué**, on montre une
> **préversion**, on attend. Détail en §8.

Source de vérité : `shopify.dev` (vérifié le 22/09/2026). Quand un champ ou une mutation manque,
on ne devine pas : `search_docs_chunks`, `graphql_schema` et `validate_graphql_codeblocks` sont
là pour ça.

---

## 1. Où vivent les fichiers

| Dossier | Ce qu'il contient |
|---|---|
| `sections/` | les sections — un fichier `.liquid` = une section |
| `blocks/` | les **theme blocks** (OS 2.0 récent), réutilisables entre sections |
| `snippets/` | les morceaux réutilisables, appelés par `{% render %}` |
| `templates/` | les gabarits `.json` (produit, collection, page…) qui **assemblent** des sections |
| `sections/*.json` | les **section groups** (en-tête, pied de page) |
| `layout/` | `theme.liquid`, le squelette de toutes les pages |
| `assets/` | CSS, JS, images |
| `config/` | `settings_schema.json` (réglages globaux) et `settings_data.json` (leurs valeurs) |
| `locales/` | les traductions, y compris celles du thème editor (`*.schema.json`) |

**Un gabarit produit s'appelle `product.<suffixe>.json`.** Ce suffixe est ce qui relie un produit
à son gabarit — c'est lui que le verrou de publication exige, et sans lui on ne publie rien.

---

## 2. Anatomie d'une section

```liquid
{%- comment -%} sections/marque-benefices.liquid {%- endcomment -%}

<div class="marque-benefices" style="--gap: {{ section.settings.gap }}px">
  {%- if section.settings.titre != blank -%}
    <h2 class="marque-benefices__titre">{{ section.settings.titre | escape }}</h2>
  {%- endif -%}

  <ul class="marque-benefices__liste">
    {%- for block in section.blocks -%}
      {%- case block.type -%}
        {%- when 'benefice' -%}
          <li class="marque-benefices__item" {{ block.shopify_attributes }}>
            {%- if block.settings.icone -%}
              {{ block.settings.icone | image_url: width: 96 | image_tag: loading: 'lazy', alt: '' }}
            {%- endif -%}
            <p>{{ block.settings.texte }}</p>
          </li>
      {%- endcase -%}
    {%- endfor -%}
  </ul>
</div>

{% schema %}
{
  "name": "t:sections.marque_benefices.name",
  "tag": "section",
  "class": "section-marque-benefices",
  "settings": [
    { "type": "text",  "id": "titre", "label": "Titre", "default": "Why it works" },
    { "type": "range", "id": "gap", "label": "Espacement", "min": 8, "max": 48, "step": 4, "default": 24, "unit": "px" }
  ],
  "max_blocks": 6,
  "blocks": [
    {
      "type": "benefice",
      "name": "Bénéfice",
      "settings": [
        { "type": "image_picker", "id": "icone", "label": "Icône" },
        { "type": "inline_richtext", "id": "texte", "label": "Texte", "default": "No refills, no batteries." }
      ]
    }
  ],
  "presets": [
    { "name": "MARQUE — Bénéfices", "blocks": [ { "type": "benefice" }, { "type": "benefice" }, { "type": "benefice" } ] }
  ]
}
{% endschema %}
```

Les règles dures, et elles cassent le thème si on les rate :

- **UN SEUL `{% schema %}` par fichier**, du **JSON strictement valide**, **jamais imbriqué dans
  un autre tag Liquid**. Aucun Liquid ne s'exécute dedans. Deux schemas ou un schema imbriqué =
  erreur de syntaxe à l'enregistrement.
- **Aucun commentaire JSON, aucune virgule finale.** Valider le JSON avant d'envoyer.
- **Les `id` de settings sont uniques dans la section.** Deux `id` identiques = erreur.
- **`{{ block.shopify_attributes }}` sur l'élément racine de chaque bloc**, sinon le thème editor
  ne sait plus sélectionner ni réordonner le bloc.
- **Ne jamais coder en dur l'`id` d'un bloc** (`{% if block.id == 'J6d9jV' %}`) : il est généré
  dynamiquement et change. On teste `block.type`.

### Les attributs du schema d'une section

`name` · `tag` · `class` · `limit` · `settings` · `blocks` · `max_blocks` · `presets` ·
`default` · `locales` · `enabled_on` / `disabled_on`.

| Attribut | À quoi il sert |
|---|---|
| `tag` | l'élément HTML qui enveloppe la section (`section`, `div`, `article`…). Par défaut `div` |
| `class` | une classe ajoutée à cet élément — pratique pour cibler en CSS |
| `limit` | combien de fois cette section peut apparaître dans un gabarit |
| `presets` | **ce qui rend la section ajoutable dans le thème editor.** Sans preset, elle n'apparaît pas dans « Ajouter une section » |
| `default` | les valeurs de départ d'une section **statique** (posée dans `theme.liquid`) |
| `enabled_on` / `disabled_on` | restreindre la section à certains gabarits ou groupes. **Les deux sont mutuellement exclusifs** |
| `locales` | les traductions propres à la section |

### Les types de settings

**Saisie** : `text` · `textarea` · `richtext` · `inline_richtext` · `html` · `url` · `number` ·
`range` (exige `min`, `max`, `step`, `default`) · `checkbox` · `radio` · `select` ·
`color` · `color_background` · `color_scheme` · `font_picker` · `image_picker` · `video` ·
`video_url` · `text_alignment` · `liquid`.

**Ressources** : `product` · `product_list` · `collection` · `collection_list` · `blog` ·
`article` · `page` · `link_list` · `metaobject` · `metaobject_list`.

**Décoratifs** (pas de valeur, pas d'`id`) : `header` · `paragraph`.

> `richtext` attend du HTML de rich text — une valeur `default` invalide fait échouer
> l'enregistrement. `inline_richtext` est le bon choix pour une ligne avec gras/italique.

---

## 3. Blocs de section vs theme blocks

**Blocs de section** — déclarés dans le `blocks` du schema de la section, ils ne vivent que dans
elle. C'est le cas par défaut, et celui de l'exemple ci-dessus.

**Theme blocks** — un fichier par bloc dans `blocks/`, avec son propre `{% schema %}`
(`name`, `settings`, `blocks`, `presets`, `tag`, `class`). Ils sont **réutilisables entre
sections** et **imbriquables**. La section les accueille ainsi :

```liquid
{% content_for 'blocks' %}

{% schema %}
{
  "name": "Section libre",
  "blocks": [ { "type": "@theme" }, { "type": "@app" } ],
  "presets": [ { "name": "Section libre" } ]
}
{% endschema %}
```

- `{"type": "@theme"}` accepte tous les theme blocks · `{"type": "@app"}` accepte les blocs
  d'application. Lister des types nommés à côté de `@theme` les **met en avant** dans le
  sélecteur.
- **Accepter `@app` est une bonne pratique** : le marchand ajoute du contenu d'application sans
  toucher au code.

### Les limites de la plateforme — à connaître avant de concevoir

| Limite | Valeur |
|---|---|
| Sections par gabarit JSON | **25** |
| Blocs par section | **50** (abaissable avec `max_blocks`) |
| Blocs par gabarit JSON ou section group | 1 250 |
| Profondeur d'imbrication des theme blocks | 8 niveaux |
| Fichiers dans `blocks/` | 300 |
| Gabarits JSON par thème | 1 000 · Section groups par thème : 20 |

Les blocs rendus statiquement par `{% content_for %}` ne comptent pas dans ces limites.

---

## 4. Rendre une section

- **Dans un gabarit JSON** : c'est le cas normal, le marchand l'ajoute depuis l'éditeur.
- **Statiquement** : `{% section 'marque-benefices' %}` dans `theme.liquid`. ⚠️ Une section
  statique n'a **qu'une seule instance** : tous ses rendus partagent les mêmes valeurs de
  réglages, et elle n'a **pas de blocs modifiables**.
- **Un groupe de sections** : `{% sections 'header-group' %}`.
- **`{% render 'snippet' %}` pour un snippet** — jamais `{% include %}`, obsolète et fuyant en
  portée de variables.

---

## 5. CSS et JS d'une section

```liquid
{% stylesheet %}
  .marque-benefices__liste { display: grid; gap: var(--gap); }
{% endstylesheet %}

{% javascript %}
  document.addEventListener('shopify:section:load', (e) => { /* ré-initialiser */ });
{% endjavascript %}
```

Ces deux tags sont concaténés par Shopify dans un seul fichier de thème — pratique pour du CSS
court et local. **Pour du volume, on passe par `assets/`** (`{{ 'ma-section.css' | asset_url |
stylesheet_tag }}`) : c'est cachable et ça ne gonfle pas toutes les pages.

**Les événements du thème editor**, à écouter dès qu'une section a du JavaScript — sinon elle
casse dès que le marchand la déplace : `shopify:section:load` · `shopify:section:unload` ·
`shopify:section:select` · `shopify:section:deselect` · `shopify:section:reorder` ·
`shopify:block:select` · `shopify:block:deselect`.

---

## 6. Cloner proprement une section vue chez un concurrent

**On clone une STRUCTURE et une INTENTION, jamais des octets.** Copier le HTML/CSS d'un
concurrent, c'est copier son markup propriétaire, ses classes, parfois ses images — et importer
ses bugs. La méthode :

1. **Relever, pas aspirer.** Décrire la section en mots : quel bloc au-dessus de quel bloc, quel
   rythme vertical, combien de colonnes en desktop et en mobile, quelle hiérarchie
   typographique, quel élément porte la preuve, où est le CTA. Une capture d'écran + ce relevé
   valent mieux qu'un dump HTML.
2. **Reconstruire en settings, pas en dur.** Chaque chose qui varie d'une marque à l'autre —
   titre, texte, image, couleur, nombre d'items — devient un **setting** ou un **bloc**. Une
   section clonée avec du texte codé en dur n'est pas réutilisable et sera réécrite au premier
   changement d'offre.
3. **La palette et les polices viennent de la planche de marque** (`planche.json`), **jamais** du
   concurrent. Si elles sont vides, on demande — on n'invente pas une couleur de marque.
4. **Le texte vient de `PRODUIT.md`**, section par section : offre, garantie, délai, note et
   nombre d'avis. Rien de ce qui est dans `_DEMO-A-PURGER.md` n'entre dans une section.
   Aucun chiffre de preuve sociale autre que celui tranché dans la fiche.
5. **Préfixer ses classes** (`marque-benefices__item`) pour ne jamais entrer en collision avec
   celles du thème d'origine.
6. **Vérifier la responsivité soi-même** aux deux largeurs de référence, **375 px** et
   **1440 px**. Si aucun navigateur n'est branché, le dire explicitement dans le rapport plutôt
   que de cocher une case à vide.

---

## 7. Les pièges qui coûtent cher

| Piège | Ce qui se passe | Le réflexe |
|---|---|---|
| **Écrire sur le thème PUBLIÉ** | la boutique change en direct, sous les yeux des clients | **Toujours dupliquer d'abord**, travailler sur le thème `UNPUBLISHED` |
| **La préversion d'un thème brouillon rend le thème MAIN** | on valide une page qu'on n'a pas modifiée | Vérifier `window.Shopify.theme` (id et rôle) sur la préversion **avant** de conclure |
| **JSON du schema invalide** | erreur de syntaxe, section cassée dans l'éditeur | Valider le JSON hors du fichier avant d'envoyer |
| **Deux `{% schema %}`, ou un schema imbriqué** | erreur de syntaxe | Un seul, jamais dans un autre tag |
| **`id` de settings dupliqués** | erreur | Relire les `id` un par un |
| **`shopify_attributes` oublié** | le bloc devient insélectionnable dans l'éditeur | Sur l'élément racine de chaque bloc |
| **`block.id` codé en dur** | casse silencieusement quand l'id change | Tester `block.type` |
| **Pas de `presets`** | la section n'apparaît pas dans « Ajouter une section » | En ajouter un, avec ses blocs par défaut |
| **Renvoyer tout le fichier au lieu d'un remplacement ciblé** | on écrase des modifications faites ailleurs | Lire le fichier, `str.replace` ciblé, **comparer le MD5 au `checksumMd5`** avant et après |
| **Supprimer un gabarit ou une section référencée** | pages blanches en production | Chercher les références avant toute suppression |
| **Renommer un fichier de section** | les gabarits JSON qui le citent cassent | Créer à côté, migrer, puis retirer |

---

## 8. La procédure de publication — fail-closed

```
1. LIRE            themeFiles du thème concerné, en TEXT
2. DUPLIQUER       le thème (jamais le PUBLIÉ, jamais un dossier local)
3. ÉCRIRE          themeFilesUpsert — copie verbatim + remplacement ciblé
4. VÉRIFIER        MD5 recalculé == checksumMd5 renvoyé
5. PRÉVISUALISER   et contrôler window.Shopify.theme sur la préversion
6. DEMANDER        ──► feu vert explicite de l'utilisateur
7. PUBLIER         seulement après le feu vert
```

- **Un feu vert vaut pour CETTE modification-là, virgule comprise.** Pas pour la suivante.
- **On colle la sortie du verrou** dans le rapport. Pas de `VERDICT : OK` collé = pas de
  proposition de publication.
- Si une tâche semble écrire en ligne sans que l'utilisateur l'ait dit : **on s'arrête et on demande.**

---

## 9. Quand on ne sait pas

`search_docs_chunks` (documentation shopify.dev) · `graphql_schema` (découvrir un champ ou une
mutation) · `validate_graphql_codeblocks` (valider une opération avant de l'envoyer).
**On ne devine jamais un nom de champ ni une signature de mutation.**
