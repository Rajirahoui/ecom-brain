# Méga-menu Chateliers, option B — Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal :** Remplacer le méga-menu à un seul panneau par l'arborescence B (Arbres à chat · Arbres muraux · Griffoirs · Conseils · Notre histoire), avec une ligne de pied « Compléter » sur les trois panneaux desktop (B1), un bloc « Compléter » replié par famille dans le tiroir mobile (B2), et la pastille Accessoires sur les pages collection.

**Architecture :** Les trois panneaux desktop partagent un seul snippet Liquid `ch-mega-panneau.liquid`, piloté par une collection : titres, prix, images, sous-titres et compteur viennent du catalogue, aucun libellé produit n'est écrit en dur. Même principe côté mobile avec `ch-drawer-famille.liquid`. Le JS d'ouverture du méga passe d'un déclencheur unique à N déclencheurs adressés par `data-mega-trigger`.

**Tech Stack :** Shopify Liquid (thème Horizon, section custom `ch-header`), Admin GraphQL API pour le push (`push_sections.py`) et pour `menuUpdate`, curl + grep sur `https://chateliers.com` pour la vérification.

**Spec :** maquette validée par Raji le 2026-08-31, https://claude.ai/code/artifact/2a4cf60b-130f-4935-aafc-cc62239d6df3 (option B, desktop B1 + mobile B2). Blueprint historique : `Niches/arbre-a-chat/Méga-menu et arborescence.md`.

## Global Constraints

- Racine de travail : `Niches/arbre-a-chat/build-theme/`. Toutes les commandes se lancent depuis ce dossier.
- `build_header.py` et `build_assemble.py` sont hors service (ils lisent des scratchpads de sessions mortes). **Les sections se patchent directement dans `sections/` et se poussent avec `python3 push_sections.py <chemin>`.**
- Le store est public : `https://chateliers.com`. La vérification de chaque tâche est un `curl` + `grep` sur la page réelle après push, jamais une lecture du fichier local.
- **Sessions parallèles** : une autre session peut réécrire `ch-header.liquid`. Avant chaque push, `git diff --stat` sur le fichier ; après chaque push, curl la page.
- `ch-header.liquid` porte des modifications non commitées (bouton Commander désactivé sur panier vide, bandeau de consentement). **Ne pas les écraser.**
- Liquid : les handles à tiret ne passent pas en notation pointée. Toujours `collections['arbres-a-chat']`, jamais `collections.arbres-a-chat`.
- Zéro tiret cadratin dans tout texte visible. Bullets sur une ligne.
- Gate HALAL : aucun prix, aucun délai, aucun compteur qui ne soit pas lu du catalogue. Une pièce non sourcée s'affiche « en sourcing », jamais avec un prix.
- Palette figée du thème : `#FDFBF7` crème, `#F5EFE6` sable, `#E2D7C3` filet, `#2B1F14` encre, `#8A7860` gris chaud, `#5C4B3A` corps, `#B4532A` terracotta, `#EDE4D3` carte.
- Catalogue en ligne au 2026-08-31 : `arbres-a-chat` 6 visibles, `arbres-muraux` 2, `griffoirs` 3, `accessoires` 2, `pieces-de-rechange` 0.

---

### Task 1 : Pastille Accessoires sur les pages collection

La collection `accessoires` existe, porte le gabarit `ch-collection`, contient 2 produits en ligne, et n'est atteignable depuis aucune page. Deux chaînes à corriger, desktop et mobile.

**Files:**
- Modify: `Niches/arbre-a-chat/build-theme/sections/ch-collection-generique.liquid:11` (desktop) et `:72` (mobile)
- Test: curl sur `https://chateliers.com/collections/griffoirs`

**Interfaces:**
- Consumes: rien
- Produces: `/collections/accessoires` devient atteignable depuis les 5 pages collection. Les tâches suivantes s'appuient dessus pour que la ligne « Compléter » du menu ne soit pas le seul chemin.

- [x] **Step 1 : Vérifier l'état avant, pour savoir ce qu'on prouve**

```bash
cd "Niches/arbre-a-chat/build-theme"
curl -s -A "Mozilla/5.0" https://chateliers.com/collections/griffoirs | grep -c 'collections/accessoires'
```

Attendu : `0`. Si le compte est déjà supérieur à 0, une autre session est passée avant, relire le fichier avant d'éditer.

- [x] **Step 2 : Ajouter la pastille desktop**

Ligne 11, remplacer :

```liquid
      {% assign pills = 'arbres-a-chat:Arbres à chat,griffoirs:Griffoirs,arbres-muraux:Muraux,pieces-de-rechange:Pièces de rechange' | split: ',' %}
```

par :

```liquid
      {% assign pills = 'arbres-a-chat:Arbres à chat,griffoirs:Griffoirs,arbres-muraux:Muraux,accessoires:Accessoires,pieces-de-rechange:Pièces de rechange' | split: ',' %}
```

- [x] **Step 3 : Ajouter la pastille mobile**

Ligne 72, remplacer :

```liquid
      {% assign pills_m = 'arbres-a-chat:Arbres à chat,griffoirs:Griffoirs,arbres-muraux:Muraux,pieces-de-rechange:Pièces' | split: ',' %}
```

par :

```liquid
      {% assign pills_m = 'arbres-a-chat:Arbres à chat,griffoirs:Griffoirs,arbres-muraux:Muraux,accessoires:Accessoires,pieces-de-rechange:Pièces' | split: ',' %}
```

- [x] **Step 4 : Pousser**

```bash
python3 push_sections.py sections/ch-collection-generique.liquid
```

Attendu : `1 fichier(s) pousse(s)`, zéro ligne `ERREURS`.

- [x] **Step 5 : Vérifier sur la page réelle**

```bash
curl -s -A "Mozilla/5.0" https://chateliers.com/collections/griffoirs | grep -o 'collections/accessoires' | wc -l
curl -s -A "Mozilla/5.0" https://chateliers.com/collections/accessoires | grep -o '<h1[^>]*>[^<]*' | head -1
```

Attendu : au moins `2` occurrences (desktop + mobile), et le H1 de la page accessoires qui répond. Si le H1 ne répond pas, la collection n'est pas publiée sur Online Store, le corriger avant de continuer.

- [x] **Step 6 : Commit**

```bash
git add "Niches/arbre-a-chat/build-theme/sections/ch-collection-generique.liquid"
git commit -m "feat(arbre-a-chat): pastille Accessoires sur les pages collection"
```

---

### Task 2 : Le snippet de panneau, piloté par la collection

Un seul snippet rend les trois panneaux desktop. Il ne contient aucun titre de produit, aucun prix et aucun compteur écrits à la main : le défaut « Voir les 3 arbres » quand il y en a 6 ne peut plus se reproduire.

**Files:**
- Create: `Niches/arbre-a-chat/build-theme/snippets/ch-mega-panneau.liquid`
- Test: rendu vérifié à la tâche 3, quand la section l'appelle

**Interfaces:**
- Consumes: rien
- Produces: le snippet `ch-mega-panneau`, appelé avec ces paramètres exacts :
  - `cle` (string) : identifiant du panneau, sert de valeur à `data-mega`. Valeurs : `arbres`, `muraux`, `griffoirs`
  - `handle_col` (string) : handle de la collection listée
  - `lab` (string) : libellé de la colonne de gauche, en capitales
  - `mot` (string) : nom pluriel des produits pour le lien de bas de colonne, ex. `arbres`
  - `handle_reco` (string) : handle du produit mis en carte
  - `reco_note` (string) : la phrase sous le titre de la carte

- [x] **Step 1 : Créer le fichier**

Créer `snippets/ch-mega-panneau.liquid` avec exactement ce contenu :

```liquid
{% comment %}
  CHATELIERS — un panneau du méga-menu, piloté par une collection.
  Aucun titre, prix ni compteur n'est écrit en dur : tout vient du catalogue,
  donc le panneau ne peut pas mentir quand une fiche entre ou sort.
  Paramètres : cle, handle_col, lab, mot, handle_reco, reco_note
{% endcomment %}
{%- assign ch_col = collections[handle_col] -%}
{%- assign ch_reco = all_products[handle_reco] -%}
{%- assign ch_n = ch_col.products.size -%}
{%- assign ch_moitie = ch_n | plus: 1 | divided_by: 2 -%}
{%- assign ch_pieces = collections['pieces-de-rechange'] -%}
<div class="ch-mega" data-mega="{{ cle }}">
  <div style="background: #FDFBF7; border-top: 1px solid #E2D7C3; border-bottom: 1px solid #E2D7C3; box-shadow: 0 24px 40px -24px rgba(43,31,20,0.35); padding: 40px 0 26px 0;"><div style="max-width: 1280px; margin: 0 auto; padding: 0 32px;">
    <div style="display: grid; grid-template-columns: 1fr 1fr 1.05fr; gap: 44px;">

      <div style="display: flex; flex-direction: column; gap: 18px;">
        <div style="font-size: 11.5px; font-weight: 700; letter-spacing: 0.14em; color: #8A7860; text-transform: uppercase;">{{ lab }}</div>
        {%- for product in ch_col.products -%}{%- if forloop.index0 < ch_moitie -%}
        <a href="{{ product.url }}" style="color: inherit; display: block;">
          <div style="display: flex; justify-content: space-between; align-items: baseline; gap: 12px;">
            <span style="font-size: 15px; font-weight: 600; line-height: 1.3;">{{ product.title | escape }}</span>
            <span style="font-size: 13px; color: #8A7860; white-space: nowrap;">{{ product.price | money_without_currency }} €</span>
          </div>
          <span style="display: block; font-size: 12.5px; color: #8A7860; line-height: 1.4; margin-top: 3px;">{{ product.description | strip_html | truncate: 52 }}</span>
        </a>
        {%- endif -%}{%- endfor -%}
      </div>

      <div style="display: flex; flex-direction: column; gap: 18px;">
        <div style="font-size: 11.5px; font-weight: 700; letter-spacing: 0.14em; color: #8A7860;" aria-hidden="true">&nbsp;</div>
        {%- for product in ch_col.products -%}{%- if forloop.index0 >= ch_moitie -%}
        <a href="{{ product.url }}" style="color: inherit; display: block;">
          <div style="display: flex; justify-content: space-between; align-items: baseline; gap: 12px;">
            <span style="font-size: 15px; font-weight: 600; line-height: 1.3;">{{ product.title | escape }}</span>
            <span style="font-size: 13px; color: #8A7860; white-space: nowrap;">{{ product.price | money_without_currency }} €</span>
          </div>
          <span style="display: block; font-size: 12.5px; color: #8A7860; line-height: 1.4; margin-top: 3px;">{{ product.description | strip_html | truncate: 52 }}</span>
        </a>
        {%- endif -%}{%- endfor -%}
        <div style="border-top: 1px solid #E2D7C3; padding-top: 16px; margin-top: auto; display: flex; align-items: center; gap: 7px;">
          <a href="{{ ch_col.url }}" style="font-size: 14px; font-weight: 600; color: #B4532A;">Voir les {{ ch_n }} {{ mot }}</a>
          <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="#B4532A" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h13"></path><path d="M13 6l6 6-6 6"></path></svg>
        </div>
      </div>

      <div style="display: flex; flex-direction: column; gap: 14px;">
        <div style="font-size: 11.5px; font-weight: 700; letter-spacing: 0.14em; color: #8A7860;">CELUI QUE JE RECOMMANDE</div>
        <a href="{{ ch_reco.url }}" style="color: inherit;"><div style="background: #EDE4D3; border-radius: 14px; overflow: hidden; display: flex; align-items: stretch;">
          {%- if ch_reco.featured_image -%}
          <img src="{{ ch_reco.featured_image | image_url: width: 300 }}" alt="{{ ch_reco.featured_image.alt | default: ch_reco.title | escape }}" loading="lazy" style="width: 124px; min-height: 168px; object-fit: cover; display: block; flex: none;">
          {%- endif -%}
          <div style="padding: 16px 18px; display: flex; flex-direction: column; gap: 8px; justify-content: center;">
            <span style="font-size: 15.5px; font-weight: 700; line-height: 1.25;">{{ ch_reco.title | escape }}</span>
            <span style="font-size: 13px; color: #5C4B3A; line-height: 1.45;">{{ reco_note }}</span>
            <span style="font-size: 16px; font-weight: 700;">{{ ch_reco.price | money_without_currency }} €</span>
          </div>
        </div></a>
      </div>

    </div>

    <div style="border-top: 1px solid #E2D7C3; margin-top: 30px; padding-top: 17px; display: flex; align-items: center; gap: 14px; flex-wrap: wrap; font-size: 13.5px;">
      <span style="font-size: 11px; font-weight: 700; letter-spacing: 0.14em; color: #8A7860;">COMPLÉTER</span>
      {%- for product in collections['accessoires'].products limit: 3 -%}
      <a href="{{ product.url }}" style="color: inherit;"><span style="font-weight: 600;">{{ product.title | escape }}</span> <span style="color: #8A7860;">{{ product.price | money_without_currency }} €</span></a>
      <span style="color: #E2D7C3;" aria-hidden="true">·</span>
      {%- endfor -%}
      <a href="{{ ch_pieces.url }}" style="color: inherit;"><span style="font-weight: 600;">Pièces de rechange</span> <span style="color: #8A7860;">{% if ch_pieces.products.size > 0 %}{{ ch_pieces.products.size }} réf.{% else %}en sourcing{% endif %}</span></a>
      <a href="/collections/accessoires" style="margin-left: auto; font-weight: 600; color: #B4532A;">Voir les accessoires →</a>
    </div>

    <div style="border-top: 1px solid #E2D7C3; margin-top: 22px; padding-top: 20px; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 24px;">
      <div style="display: flex; align-items: center; gap: 10px;">
        <svg width="19" height="19" viewBox="0 0 24 24" fill="none" stroke="#B4532A" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 3l7 7-9 9H5v-7z"></path><path d="M13 8l3 3"></path></svg>
        <span style="font-size: 13px; font-weight: 500;">Cotes publiées : hauteur, empreinte, diamètre</span>
      </div>
      <div style="display: flex; align-items: center; gap: 10px;">
        <svg width="19" height="19" viewBox="0 0 24 24" fill="none" stroke="#B4532A" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M2 16V7h11v9"></path><path d="M13 10h4l3 3v3h-3"></path><circle cx="7" cy="18" r="2"></circle><circle cx="16.5" cy="18" r="2"></circle></svg>
        <span style="font-size: 13px; font-weight: 500;">Livraison offerte, expédié de France*</span>
      </div>
      <div style="display: flex; align-items: center; gap: 10px;">
        <svg width="19" height="19" viewBox="0 0 24 24" fill="none" stroke="#B4532A" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 12a9 9 0 1 1 3 6.7"></path><path d="M3 20v-5h5"></path></svg>
        <span style="font-size: 13px; font-weight: 500;">30 jours pour changer d'avis*</span>
      </div>
    </div>
  </div></div>
</div>
```

Note volontaire : la réassurance passe de 4 à 3 lignes. La quatrième disait « Pièces d'usure vendues à l'unité* » alors que zéro pièce n'est achetable. C'est une promesse sans produit derrière, elle tombe sous le gate HALAL. Elle revient le jour où le poteau sisal passe en ligne.

- [x] **Step 2 : Pousser le snippet seul, pour valider la syntaxe Liquid**

```bash
python3 push_sections.py snippets/ch-mega-panneau.liquid
```

Attendu : `1 fichier(s) pousse(s)`, zéro `ERREURS`. Shopify refuse un Liquid mal formé à l'upsert, c'est le contrôle de syntaxe.

- [x] **Step 3 : Commit**

```bash
git add "Niches/arbre-a-chat/build-theme/snippets/ch-mega-panneau.liquid"
git commit -m "feat(arbre-a-chat): snippet de panneau mega-menu pilote par la collection"
```

---

### Task 3 : Barre de nav à cinq entrées et JS multi-panneaux

Le JS actuel n'ouvre qu'un panneau, adressé par la classe `.ch-hd-item--mega`. Il faut passer à trois panneaux adressés par clé. Cette tâche pose la barre, le JS et le premier panneau ; les deux autres arrivent à la tâche 4.

**Files:**
- Modify: `Niches/arbre-a-chat/build-theme/sections/ch-header.liquid`, bloc `<nav class="ch-hd-nav">` lignes 16 à 23, bloc `<div class="ch-mega">` lignes 32 à 158, règle CSS `.ch-hd--open .ch-mega`, et le script d'ouverture du méga
- Test: curl sur `https://chateliers.com/`

**Interfaces:**
- Consumes: `ch-mega-panneau` de la tâche 2, avec ses six paramètres
- Produces: `data-mega-trigger="<cle>"` sur chaque entrée de nav déroulante, `data-mega="<cle>"` sur chaque panneau, classe `.ch-mega--on` posée par le JS sur le panneau actif

- [x] **Step 1 : Contrôler que le fichier n'a pas bougé sous nos pieds**

```bash
cd "Niches/arbre-a-chat/build-theme"
git diff --stat sections/ch-header.liquid
```

Attendu : `52 insertions(+), 2 deletions(-)`, les modifications non commitées connues (bouton Commander, bandeau de consentement). Un autre chiffre veut dire qu'une session parallèle est passée : lire le diff complet avant de toucher au fichier.

- [x] **Step 2 : Remplacer la barre de nav**

Remplacer le bloc `<nav class="ch-hd-nav">` entier (de `<nav class="ch-hd-nav">` à `</nav>`) par :

```liquid
    <nav class="ch-hd-nav">
      <div class="ch-hd-item ch-hd-item--mega" data-mega-trigger="arbres">
        <a href="/collections/arbres-a-chat" style="color: inherit; display: flex; align-items: center; gap: 6px;"><span>Arbres à chat</span><svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 9l6 6 6-6"></path></svg></a>
      </div>
      <div class="ch-hd-item ch-hd-item--mega" data-mega-trigger="muraux">
        <a href="/collections/arbres-muraux" style="color: inherit; display: flex; align-items: center; gap: 6px;"><span>Arbres muraux</span><svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 9l6 6 6-6"></path></svg></a>
      </div>
      <div class="ch-hd-item ch-hd-item--mega" data-mega-trigger="griffoirs">
        <a href="/collections/griffoirs" style="color: inherit; display: flex; align-items: center; gap: 6px;"><span>Griffoirs</span><svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 9l6 6 6-6"></path></svg></a>
      </div>
      <a href="/blogs/conseils" style="color: inherit;">Conseils</a>
      <a href="/pages/notre-histoire" style="color: inherit;">Notre histoire</a>
    </nav>
```

`Contact` sort de la barre : il reste au pied de page et dans le menu Aide. `Conseils` pointe désormais l'index du blog et plus un article isolé.

- [x] **Step 3 : Remplacer le panneau unique par l'appel au snippet**

Supprimer tout le bloc du méga actuel, de la ligne `  <div class="ch-mega">` jusqu'à la ligne `  </div>` qui la referme juste avant `  <div class="ch-mega-backdrop"></div>`, et mettre à la place :

```liquid
  {% render 'ch-mega-panneau',
     cle: 'arbres', handle_col: 'arbres-a-chat',
     lab: 'Les arbres, du plus haut au plus compact', mot: 'arbres',
     handle_reco: 'le-massif',
     reco_note: "Réglable jusqu'à 180 cm, niche fermée, poteaux en sisal*" %}
```

- [x] **Step 4 : Corriger la règle CSS d'affichage**

Remplacer :

```css
.ch-hd--open .ch-mega, .ch-hd--open .ch-mega-backdrop { display: block; }
```

par :

```css
.ch-hd--open .ch-mega--on, .ch-hd--open .ch-mega-backdrop { display: block; }
```

- [x] **Step 5 : Remplacer le script d'ouverture du méga**

Remplacer le script qui commence par `var hd = document.querySelector('.ch-hd');` et contient `item.addEventListener('mouseenter', open);` par :

```javascript
(function(){
  var hd = document.querySelector('.ch-hd');
  if (!hd) return;
  var bar = hd.querySelector('.ch-hd-bar');
  var back = hd.querySelector('.ch-mega-backdrop');
  var panneaux = hd.querySelectorAll('.ch-mega');
  var t;
  function fermer(){
    t = setTimeout(function(){
      hd.classList.remove('ch-hd--open');
      panneaux.forEach(function(m){ m.classList.remove('ch-mega--on'); });
    }, 160);
  }
  function ouvrir(cle){
    clearTimeout(t);
    var haut = (bar.offsetTop + bar.offsetHeight) + 'px';
    panneaux.forEach(function(m){
      m.style.top = haut;
      m.classList.toggle('ch-mega--on', m.getAttribute('data-mega') === cle);
    });
    hd.classList.add('ch-hd--open');
  }
  hd.querySelectorAll('[data-mega-trigger]').forEach(function(it){
    var cle = it.getAttribute('data-mega-trigger');
    it.addEventListener('mouseenter', function(){ ouvrir(cle); });
    it.addEventListener('mouseleave', fermer);
    it.addEventListener('focusin', function(){ ouvrir(cle); });
  });
  panneaux.forEach(function(m){
    m.addEventListener('mouseenter', function(){ clearTimeout(t); });
    m.addEventListener('mouseleave', fermer);
  });
  if (back) back.addEventListener('click', function(){
    hd.classList.remove('ch-hd--open');
    panneaux.forEach(function(m){ m.classList.remove('ch-mega--on'); });
  });
  document.addEventListener('keydown', function(e){
    if (e.key !== 'Escape') return;
    hd.classList.remove('ch-hd--open');
    panneaux.forEach(function(m){ m.classList.remove('ch-mega--on'); });
  });
})();
```

- [x] **Step 6 : Pousser**

```bash
python3 push_sections.py sections/ch-header.liquid
```

Attendu : `1 fichier(s) pousse(s)`, zéro `ERREURS`.

- [x] **Step 7 : Vérifier sur la page réelle**

```bash
curl -s -A "Mozilla/5.0" https://chateliers.com/ > /tmp/ch-home.html
grep -o 'data-mega-trigger="[a-z]*"' /tmp/ch-home.html | sort | uniq -c
grep -c 'Voir les 6 arbres' /tmp/ch-home.html
grep -c 'Voir les 3 arbres' /tmp/ch-home.html
grep -o 'Arbres muraux' /tmp/ch-home.html | wc -l
```

Attendu : `arbres`, `muraux` et `griffoirs` une fois chacun ; `Voir les 6 arbres` au moins 1 ; `Voir les 3 arbres` à `0` ; `Arbres muraux` au moins 1. Si `Voir les 6 arbres` rend `Voir les 0 arbres`, la collection n'est pas publiée sur Online Store ou le handle est faux.

- [x] **Step 8 : Commit**

```bash
git add "Niches/arbre-a-chat/build-theme/sections/ch-header.liquid"
git commit -m "feat(arbre-a-chat): barre a cinq entrees et mega-menu multi-panneaux"
```

---

### Task 4 : Les panneaux Arbres muraux et Griffoirs

Deux appels de plus au même snippet. C'est ce qui sort définitivement les parcours muraux du tiroir « Arbres à chat ».

**Files:**
- Modify: `Niches/arbre-a-chat/build-theme/sections/ch-header.liquid`, juste après l'appel `cle: 'arbres'` posé à la tâche 3
- Test: curl sur `https://chateliers.com/`

**Interfaces:**
- Consumes: `ch-mega-panneau` (tâche 2), les clés `data-mega-trigger` posées à la tâche 3
- Produces: trois panneaux `data-mega` dans le DOM, un par entrée déroulante

- [x] **Step 1 : Ajouter les deux appels**

Juste après le `{% render 'ch-mega-panneau', cle: 'arbres', ... %}`, ajouter :

```liquid
  {% render 'ch-mega-panneau',
     cle: 'muraux', handle_col: 'arbres-muraux',
     lab: 'Les parcours à fixer au mur', mot: 'parcours',
     handle_reco: 'parcours-mural-5-elements',
     reco_note: 'Pin massif : maisonnette, poteau sisal, échelle' %}

  {% render 'ch-mega-panneau',
     cle: 'griffoirs', handle_col: 'griffoirs',
     lab: 'Les griffoirs, du plus large au plus discret', mot: 'griffoirs',
     handle_reco: 'composition-feuille-souris',
     reco_note: 'Les deux motifs posés ensemble sur la zone que le chat a choisie' %}
```

- [x] **Step 2 : Pousser**

```bash
python3 push_sections.py sections/ch-header.liquid
```

Attendu : `1 fichier(s) pousse(s)`, zéro `ERREURS`.

- [x] **Step 3 : Vérifier que les trois panneaux existent et que rien de mural ne traîne chez les arbres**

```bash
curl -s -A "Mozilla/5.0" https://chateliers.com/ > /tmp/ch-home.html
grep -o 'data-mega="[a-z]*"' /tmp/ch-home.html | sort | uniq -c
grep -c 'Voir les 2 parcours' /tmp/ch-home.html
grep -c 'Voir les 3 griffoirs' /tmp/ch-home.html
python3 - <<'PY'
import re, sys
h = open('/tmp/ch-home.html', encoding='utf-8').read()
deb = h.index('data-mega="arbres"')
fin = h.index('data-mega="muraux"')
bloc = h[deb:fin]
fautes = [m for m in ('parcours-mural', 'griffoir-mural', 'composition-feuille') if m in bloc]
print("panneau arbres, produits etrangers :", fautes or "aucun")
sys.exit(1 if fautes else 0)
PY
```

Attendu : `arbres`, `muraux`, `griffoirs` une fois chacun ; `Voir les 2 parcours` et `Voir les 3 griffoirs` au moins 1 ; et le script Python sort `aucun` avec un code retour 0. C'est le test du défaut d'origine : plus aucun produit mural dans le panneau des arbres.

- [x] **Step 4 : Commit**

```bash
git add "Niches/arbre-a-chat/build-theme/sections/ch-header.liquid"
git commit -m "feat(arbre-a-chat): panneaux Arbres muraux et Griffoirs"
```

---

### Task 5 : Le tiroir mobile, accordéon à trois familles avec bloc Compléter

Le tiroir actuel déplie « Arbres à chat » en dur et laisse les autres entrées en simples liens. Il faut un accordéon, et le bloc « Compléter » à l'intérieur de chaque famille, replié avec elle.

**Files:**
- Create: `Niches/arbre-a-chat/build-theme/snippets/ch-drawer-famille.liquid`
- Modify: `Niches/arbre-a-chat/build-theme/sections/ch-header.liquid`, bloc `<div class="ch-drawer" ...>`, la liste des familles, plus une règle CSS et un script
- Test: curl sur `https://chateliers.com/`

**Interfaces:**
- Consumes: rien des tâches précédentes, sauf les mêmes handles de collection
- Produces: le snippet `ch-drawer-famille`, paramètres `handle_col`, `titre`, `mot`

- [x] **Step 1 : Créer le snippet mobile**

Créer `snippets/ch-drawer-famille.liquid` :

```liquid
{% comment %}
  CHATELIERS — une famille du tiroir mobile, dépliable.
  Produits et prix viennent du catalogue. Le bloc « Compléter » est replié
  avec la famille : il n'apparaît que quand on ouvre.
  Paramètres : handle_col, titre, mot
{% endcomment %}
{%- assign ch_col = collections[handle_col] -%}
{%- assign ch_n = ch_col.products.size -%}
{%- assign ch_pieces = collections['pieces-de-rechange'] -%}
<div class="ch-dw-fam">
  <button type="button" class="ch-dw-tete" aria-expanded="false" style="width: 100%; display: flex; align-items: center; justify-content: space-between; height: 56px; padding: 0; background: none; border: 0; border-bottom: 1px solid #E2D7C3; font: inherit; color: inherit; cursor: pointer; text-align: left;">
    <span style="font-size: 18px; font-weight: 700;">{{ titre }}</span>
    <svg class="ch-dw-chev" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#8A7860" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 9l6 6 6-6"></path></svg>
  </button>
  <div class="ch-dw-corps" hidden style="background: #F5EFE6; border-bottom: 1px solid #E2D7C3; padding: 6px 14px;">
    {%- for product in ch_col.products -%}
    <a href="{{ product.url }}" style="color: inherit; display: flex; align-items: baseline; justify-content: space-between; gap: 10px; padding: 13px 0; border-bottom: 1px solid #E7DDCB;">
      <span style="font-size: 15px; font-weight: 600; line-height: 1.3;">{{ product.title | escape }}</span>
      <span style="font-size: 13px; color: #8A7860; white-space: nowrap;">{{ product.price | money_without_currency }} €</span>
    </a>
    {%- endfor -%}
    <a href="{{ ch_col.url }}" style="display: flex; align-items: center; gap: 7px; padding: 14px 0; font-size: 15px; font-weight: 600; color: #B4532A;">Voir les {{ ch_n }} {{ mot }} →</a>
    <div style="border-top: 1px solid #D9CBB2; padding-top: 12px;">
      <div style="font-size: 10.5px; font-weight: 700; letter-spacing: 0.14em; color: #8A7860; padding-bottom: 4px;">COMPLÉTER</div>
      {%- for product in collections['accessoires'].products limit: 3 -%}
      <a href="{{ product.url }}" style="color: inherit; display: flex; align-items: baseline; justify-content: space-between; gap: 10px; padding: 11px 0; border-bottom: 1px solid #E7DDCB;">
        <span style="font-size: 14.5px; font-weight: 600;">{{ product.title | escape }}</span>
        <span style="font-size: 13px; color: #8A7860; white-space: nowrap;">{{ product.price | money_without_currency }} €</span>
      </a>
      {%- endfor -%}
      <a href="{{ ch_pieces.url }}" style="color: inherit; display: flex; align-items: baseline; justify-content: space-between; gap: 10px; padding: 11px 0 14px 0;">
        <span style="font-size: 14.5px; font-weight: 600;">Pièces de rechange</span>
        <span style="font-size: 13px; color: #A89678; font-style: italic; white-space: nowrap;">{% if ch_pieces.products.size > 0 %}{{ ch_pieces.products.size }} réf.{% else %}en sourcing{% endif %}</span>
      </a>
    </div>
  </div>
</div>
```

- [x] **Step 2 : Remplacer les familles dans le tiroir**

Dans `sections/ch-header.liquid`, à l'intérieur du `<div class="ch-drawer" ...>`, remplacer le bloc qui va de `<!-- Arbres à chat, déplié -->` jusqu'à la fin du lien `Pièces de rechange` (donc : le bloc déplié des arbres, la ligne Griffoirs, la ligne Pièces de rechange) par :

```liquid
    {% render 'ch-drawer-famille', handle_col: 'arbres-a-chat', titre: 'Arbres à chat', mot: 'arbres' %}
    {% render 'ch-drawer-famille', handle_col: 'arbres-muraux', titre: 'Arbres muraux', mot: 'parcours' %}
    {% render 'ch-drawer-famille', handle_col: 'griffoirs', titre: 'Griffoirs', mot: 'griffoirs' %}
```

Les lignes suivantes du tiroir restent telles quelles : Conseils, Notre histoire, Mon compte, Contact, Suivi de commande.

- [x] **Step 3 : Ajouter la règle CSS du chevron ouvert**

Dans le `<style>` de la section, après la ligne `.ch-drawer a { text-decoration: none; }`, ajouter :

```css
.ch-dw-fam .ch-dw-tete[aria-expanded="true"] { color: #B4532A; }
.ch-dw-fam .ch-dw-tete[aria-expanded="true"] .ch-dw-chev { transform: rotate(180deg); stroke: #B4532A; }
.ch-dw-chev { transition: transform .18s ease; }
@media (prefers-reduced-motion: reduce) { .ch-dw-chev { transition: none; } }
```

- [x] **Step 4 : Ajouter le script d'accordéon**

Juste avant le `{% schema %}` de fin de section, ajouter :

```html
<script>
(function(){
  var familles = document.querySelectorAll('.ch-drawer .ch-dw-fam');
  if (!familles.length) return;
  familles.forEach(function(fam){
    var tete = fam.querySelector('.ch-dw-tete');
    var corps = fam.querySelector('.ch-dw-corps');
    tete.addEventListener('click', function(){
      var ouvert = tete.getAttribute('aria-expanded') === 'true';
      familles.forEach(function(autre){
        autre.querySelector('.ch-dw-tete').setAttribute('aria-expanded', 'false');
        autre.querySelector('.ch-dw-corps').hidden = true;
      });
      if (!ouvert) {
        tete.setAttribute('aria-expanded', 'true');
        corps.hidden = false;
      }
    });
  });
  familles[0].querySelector('.ch-dw-tete').click();
})();
</script>
```

La dernière ligne ouvre la première famille au chargement, comme le tiroir actuel qui affichait « Arbres à chat » déplié.

- [x] **Step 5 : Pousser les deux fichiers**

```bash
python3 push_sections.py snippets/ch-drawer-famille.liquid sections/ch-header.liquid
```

Attendu : `2 fichier(s) pousse(s)`, zéro `ERREURS`.

- [x] **Step 6 : Vérifier le rendu mobile**

```bash
curl -s -A "Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X)" https://chateliers.com/ > /tmp/ch-mob.html
grep -c 'ch-dw-fam' /tmp/ch-mob.html
grep -o 'COMPLÉTER' /tmp/ch-mob.html | wc -l
grep -o 'en sourcing' /tmp/ch-mob.html | wc -l
grep -c '14,90' /tmp/ch-mob.html
```

Attendu : `ch-dw-fam` au moins 3 ; `COMPLÉTER` au moins 6 (3 panneaux desktop + 3 familles mobiles, le markup est servi aux deux) ; `en sourcing` au moins 6 ; `14,90` à `0`. Le zéro sur `14,90` est le test du prix inventé : il n'existe plus nulle part dans le header.

- [x] **Step 7 : Contrôler au navigateur que l'accordéon fonctionne vraiment**

Un `.click()` ne prouve rien si le bouton est recouvert. Faire un vrai hit-test :

```bash
python3 - <<'PY'
import sys
sys.path.insert(0, "_Scripts")
from cdp_headless import *
PY
```

Si `_Scripts/cdp_headless.py` ne s'importe pas depuis ce dossier, lancer le contrôle depuis la racine du vault. Ouvrir `https://chateliers.com/` en 390 px de large, cliquer le burger, puis pour chaque `.ch-dw-tete` : lire `elementFromPoint` au centre du bouton, vérifier que c'est bien le bouton ou un de ses enfants, envoyer `Input.dispatchMouseEvent`, puis relire `aria-expanded`.

Attendu : les trois têtes répondent, une seule famille ouverte à la fois, et le bloc COMPLÉTER visible dans la famille ouverte. Si un bouton n'est pas atteignable, c'est le bandeau de consentement qui recouvre : vérifier `--ch-consent-h`.

- [x] **Step 8 : Commit**

```bash
git add "Niches/arbre-a-chat/build-theme/snippets/ch-drawer-famille.liquid" "Niches/arbre-a-chat/build-theme/sections/ch-header.liquid"
git commit -m "feat(arbre-a-chat): tiroir mobile en accordeon avec bloc Completer par famille"
```

---

### Task 6 : Réaligner le menu Shopify sur la même arborescence

Le thème rend une nav écrite dans le Liquid, mais `main-menu` existe dans l'admin avec une autre arborescence : « Arbres muraux » et « Pièces de rechange » y sont rangés sous « Arbres à chat », et « Accessoires » sous « Griffoirs ». Tant que les deux divergent, toute modification faite dans l'admin sera invisible et trompeuse.

**Files:**
- Modify: menu Shopify `main-menu`, par `menuUpdate` sur l'Admin API
- Test: `graphql_query` sur le menu

**Interfaces:**
- Consumes: les URL de collection utilisées aux tâches 3 et 4
- Produces: un `main-menu` identique à la nav rendue

- [x] **Step 1 : Relever l'ID du menu et l'état avant**

```bash
cd "Niches/arbre-a-chat/build-theme"
python3 shopify.py - <<'EOF'
{ menus(first:10){ nodes { id handle title items { id title url items { id title url } } } } }
EOF
```

Noter l'`id` du menu de handle `main-menu`. Garder la sortie : c'est le point de retour si le `menuUpdate` casse quelque chose.

- [x] **Step 2 : Écrire la mutation**

Créer `/tmp/menu.graphql` :

```graphql
mutation($id: ID!, $title: String!, $handle: String!, $items: [MenuItemUpdateInput!]!) {
  menuUpdate(id: $id, title: $title, handle: $handle, items: $items) {
    menu { handle items { title url items { title url } } }
    userErrors { field message }
  }
}
```

Créer `/tmp/menu-vars.json`, en remplaçant `ID_DU_MENU` par l'id relevé au step 1 :

```json
{
  "id": "ID_DU_MENU",
  "title": "Main menu",
  "handle": "main-menu",
  "items": [
    { "title": "Arbres à chat", "type": "COLLECTION", "resourceId": "gid://shopify/Collection/703664423295" },
    { "title": "Arbres muraux", "type": "COLLECTION", "resourceId": "gid://shopify/Collection/703664488831" },
    { "title": "Griffoirs", "type": "COLLECTION", "resourceId": "gid://shopify/Collection/703664456063" },
    { "title": "Accessoires", "type": "COLLECTION", "resourceId": "gid://shopify/Collection/703664521599" },
    { "title": "Conseils", "type": "HTTP", "url": "/blogs/conseils" },
    { "title": "Notre histoire", "type": "HTTP", "url": "/pages/notre-histoire" },
    { "title": "Aide", "type": "HTTP", "url": "/pages/questions-frequentes", "items": [
      { "title": "Questions fréquentes", "type": "HTTP", "url": "/pages/questions-frequentes" },
      { "title": "Livraison", "type": "HTTP", "url": "/pages/livraison" },
      { "title": "Retours et rétractation", "type": "HTTP", "url": "/pages/retours" },
      { "title": "Contact", "type": "HTTP", "url": "/pages/contact" },
      { "title": "Suivi de commande", "type": "HTTP", "url": "/pages/suivi-de-commande" }
    ]}
  ]
}
```

Attention : `703664521599` est la collection `pieces-de-rechange` dans `collection_ids.json`, pas `accessoires`. La collection `accessoires` n'y figure pas. **Relever son vrai gid avant d'exécuter :**

```bash
python3 shopify.py - <<'EOF'
{ collections(first:20){ nodes { id handle } } }
EOF
```

Mettre le gid de `accessoires` sur la ligne Accessoires, ajouter une entrée `Pièces de rechange` avec le gid de `pieces-de-rechange` en dernier enfant de `Accessoires`, et compléter `collection_ids.json` avec le handle manquant.

- [x] **Step 3 : Exécuter**

```bash
python3 shopify.py /tmp/menu.graphql /tmp/menu-vars.json
```

Attendu : `userErrors` vide, et le menu retourné qui liste les entrées dans l'ordre voulu.

- [x] **Step 4 : Vérifier**

```bash
python3 shopify.py - <<'EOF' | python3 -c "import json,sys; m=[n for n in json.load(sys.stdin)['data']['menus']['nodes'] if n['handle']=='main-menu'][0]; [print(i['title'],'->',i['url']) or [print('   ',s['title']) for s in i['items']] for i in m['items']]"
{ menus(first:10){ nodes { handle items { title url items { title url } } } } }
EOF
```

Attendu : les quatre entrées produit à plat, puis Conseils, Notre histoire et Aide. Plus aucun « Arbres muraux » imbriqué sous « Arbres à chat ».

- [x] **Step 5 : Mettre à jour `collection_ids.json` et commiter**

```bash
git add "Niches/arbre-a-chat/build-theme/collection_ids.json"
git commit -m "chore(arbre-a-chat): main-menu Shopify aligne sur l'arborescence du theme"
```

---

### Task 7 : Mettre le blueprint à jour

Le blueprint décrit encore 3 panneaux, un catalogue de 1 à 15 articles et une règle « aucune entrée vers une collection de moins de 3 produits » que l'arborescence B enfreint volontairement pour les muraux (2 produits). Un document qui ment sur ce qui est en ligne coûte plus cher qu'un document absent.

**Files:**
- Modify: `Niches/arbre-a-chat/Méga-menu et arborescence.md`
- Test: relecture, plus contrôle que les chiffres cités correspondent au relevé API

**Interfaces:**
- Consumes: l'arborescence livrée aux tâches 3 à 6
- Produces: rien de technique

- [x] **Step 1 : Relever le catalogue réel, pour ne pas écrire de chiffre de mémoire**

```bash
cd "Niches/arbre-a-chat/build-theme"
python3 shopify.py - <<'EOF' | python3 -c "
import json,sys
for c in json.load(sys.stdin)['data']['collections']['nodes']:
    vis=[p for p in c['products']['nodes'] if p['status']=='ACTIVE']
    print(c['handle'], len(vis), 'en ligne /', len(c['products']['nodes']), 'total')
"
{ collections(first:20){ nodes { handle products(first:30){ nodes { status } } } } }
EOF
```

- [x] **Step 2 : Réécrire les sections datées du blueprint**

Remplacer la section « Méga-menu au lancement, 3 panneaux » par l'arborescence B livrée : cinq entrées de barre, trois panneaux déroulants, la ligne « Compléter » desktop, le bloc « Compléter » mobile. Reporter les compteurs relevés au step 1.

Ajouter une entrée dans « Ce qui n'entre PAS au menu » pour `Contact`, sorti de la barre et gardé au pied de page et dans le menu Aide.

Amender la règle des 3 produits minimum : elle vaut pour une collection créée pour le SEO, pas pour une famille qui existe déjà et que le menu rendait invisible. `arbres-muraux` entre au menu avec 2 produits parce que la requête `arbre a chat mural` pèse 4 400 par mois et que 5 produits muraux sont en ligne au total, répartis entre `arbres-muraux` et `griffoirs`.

Ajouter une note : la réassurance du panneau est passée de 4 à 3 lignes, « Pièces d'usure vendues à l'unité* » retirée tant qu'aucune pièce n'est achetable.

Mettre `updated: 2026-08-31` en frontmatter.

- [x] **Step 3 : Commit**

```bash
git add "Niches/arbre-a-chat/Méga-menu et arborescence.md"
git commit -m "docs(arbre-a-chat): blueprint de navigation aligne sur l'option B livree"
```

---

## Self-Review

**Couverture de la spec**

| Demande de Raji | Tâche |
|---|---|
| Partir sur l'option B, la développer | 2, 3, 4 |
| Une ligne vers les accessoires à l'ouverture de chaque menu, desktop | 2 (ligne « Compléter » dans le snippet), 3, 4 |
| Bloc Compléter par famille, mobile | 5 |
| Ajouter les accessoires sur la page collection | 1 |
| Faire entrer les accessoires dans le méga-menu simplement | 2, 5 |
| Structurer les pièces de rechange | 2 et 5 (sous-section nommée, état réel au lieu du prix inventé) |
| Les muraux sortent du tiroir « Arbres à chat » | 4, avec un test qui échoue si un produit mural reste dans le panneau des arbres |

**Points ouverts assumés, à trancher par Raji, hors périmètre de ce plan**

- Le griffoir vertical 42 cm et le poteau sisal restent en DRAFT. Le panneau Griffoirs ne montre donc que du mural, et la ligne « Pièces de rechange » dit « en sourcing ». Le jour où ces deux fiches passent en ligne, les compteurs et le libellé se mettent à jour seuls, aucune reprise de code.
- La quatrième ligne de réassurance a été retirée pour cause de promesse sans produit. Elle revient telle quelle avec le poteau sisal.
- `Contact` quitte la barre de nav. Si Raji le veut visible en permanence, l'ajouter en sixième entrée coûte une ligne à la tâche 3.
