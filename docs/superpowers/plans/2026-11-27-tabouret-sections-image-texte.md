# Fiche tabouret : deux sections image + texte — plan d'implémentation

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans (Raji : pas de sous-agents pour la production). Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal :** remplacer le schéma de la section hauteur par une vraie photo et ajouter une section « solidité » image + texte, communes à toutes les fiches.

**Architecture :** deux sections Liquid écrites à la main dans `theme-src/manuel/sections/`. Elles écrasent la section générée et `tb_theme_build.py` les copie dans `build/`. Chaque photo est un `image_picker` dont la valeur se règle dans `templates/product.json` (`shopify://shop_images/<fichier>`). Le CSS va dans `manuel/assets/tb-commun.css`.

**Tech Stack :** Liquid (Shopify OS 2.0), pytest, Codex CLI pour les images, Admin GraphQL (`_Scripts/shopify_admin.py`).

**Spec :** `docs/superpowers/specs/2026-11-27-tabouret-sections-image-texte-design.md`

## Global Constraints

- Chaque H2 contient « tabouret(s) de bar ».
- Le texte est vrai sur toutes les fiches. La charge s'écrit « quand le fabricant la donne ».
- Aucun `<strong>` en double entre les sections de la fiche.
- Ni « Chine », ni « Temu », ni « China » nulle part.
- Les images viennent de Codex et ne montrent aucun modèle de tabouret reconnaissable.
- Rien n'est publié sans le « go » de Raji. On travaille sur un thème dupliqué.

## Review Focus

- Sur mobile à 390 px, l'image passe au-dessus du texte et rien ne déborde.
- Une fiche sans `tbar.faq` ni avis garde les deux sections.
- Les fichiers Shopify portent un nom en mots-clés et un texte alternatif descriptif.
- Le jeu des devinettes, avec « tabouret », « bar » et les images masqués, doit faire deviner le sujet par un devineur neutre.
- Si la photo n'est pas réglée, la section reste propre (bloc `.tb-vide`).

---

### Task 1 : tests

**Files :** Modify `_Scripts/test_tb_theme_build.py`

- [ ] Ajouter `"tb-p-solidite"` à la boucle de `test_titres_des_sections_produit_contiennent_tabouret_de_bar`.
- [ ] Écrire `test_fiche_sections_image_texte`. Pour `tb-p-hauteur` et `tb-p-solidite`, via `_corps` :
  - `"section.settings.image"` est dans le corps ;
  - `<svg` n'y est pas ;
  - `count("<strong>") >= 4` ;
  - mots ≥ 90 ;
  - pas de `chine`, `china` ni `temu` (insensible à la casse).
- [ ] Écrire `test_fiche_ordre_et_images`. `product.json` a l'ordre `main, avis, hauteur, etapes, solidite, …`. Les réglages `image` de `hauteur` et de `solidite` commencent par `shopify://shop_images/`.
- [ ] Écrire `test_fiche_aucun_gras_en_double`, sur le modèle de `test_accueil_aucun_gras_en_double`, en parcourant `product.json`.
- [ ] Lancer `python -I -m pytest -q _Scripts/test_tb_theme_build.py`. Les nouveaux tests doivent échouer.

### Task 2 : images

**Files :** briefs et sorties dans `Niches/tabouret-de-bar/assets/sections-fiche/`.

- [ ] Brief 1, `hauteur-ilot-metre.txt` : un îlot de cuisine claire et un mètre ruban déroulé du sol jusqu'au dessus du plateau. Une main tient le mètre. Lumière du jour, format carré, aucun tabouret, aucun texte.
- [ ] Brief 2, `solidite-adulte-ilot.txt` : un adulte installé à un îlot, détendu, cadré au-dessus de l'assise pour qu'aucun tabouret ne se voie. Même cuisine, format carré, aucun texte.
- [ ] Lancer `_Scripts/codex_image_cli.sh`. Contrôler chaque image : anatomie, aucune trace « ChatGPT », aucun modèle de tabouret visible. Convertir en JPEG de moins de 600 Ko, aux noms `tabouret-de-bar-hauteur-ilot-metre.jpg` et `tabouret-de-bar-solide-ilot.jpg`.

### Task 3 : sections, CSS, gabarit

**Files :**
- Create : `manuel/sections/tb-p-hauteur.liquid` et `manuel/sections/tb-p-solidite.liquid`.
- Modify : `manuel/assets/tb-commun.css` et `manuel/templates/product.json`.

- [ ] Les deux sections ont un schéma avec `image_picker` `image` et `text` `alt`, plus un preset. Le HTML suit le modèle de `.hauteurs-bloc` de l'accueil : `div.photo` puis `div.txt` sur fond crème.
- [ ] La photo s'affiche avec `image_url: width: 1200 | image_tag: loading: 'lazy', widths: '400,600,800,1200', sizes`.
- [ ] Le texte vient du persona (`Persona et verbatims (2026-11-11).md`), avec ses mots exacts.
- [ ] Mettre `solidite` après `etapes` dans `product.json`.
- [ ] Lancer `python -I _Scripts/tb_theme_build.py`, puis pytest. Tout doit passer.

### Task 4 : jeu des devinettes

- [ ] Masquer « tabouret », « bar » et leurs variantes dans chaque texte. Les donner à un devineur neutre, qui ne connaît pas le contexte. Réécrire tant qu'il ne devine pas.

### Task 5 : copie, préversion, go

- [ ] Envoyer les 2 JPEG dans Files avec `fileCreate`, alt rempli.
- [ ] Dupliquer le thème MAIN. Envoyer les 4 fichiers et contrôler les MD5.
- [ ] En préversion, vérifier `Shopify.theme`, à 1440 px et 390 px, les Hn et l'absence de débordement.
- [ ] Montrer les captures et le lien à Raji, puis attendre le « go ». Publier, vérifier en ligne, mettre à jour le journal, `_index` et la mémoire, puis commit.
