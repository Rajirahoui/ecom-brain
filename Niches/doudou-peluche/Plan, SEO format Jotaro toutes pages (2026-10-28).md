---
niche: doudou-peluche
marque: Calinuage
type: plan-seo
date: 2026-10-28
etape: 7a passe SEO
source: Search Console 26/10, inventaire Admin API 28/10, wiki La Meute 9.7, 9.8, 9.9, 9.12 (format Jotaro)
---

# Passe SEO format Jotaro, toutes les pages

Lié : [[BRIEF NICHE]] · [[SEO menu et collections]]

## Pourquoi

Search Console du 26/10 : rien de cassé, mais 20 fiches sur 106 hors index, dont 8 « explorées, non indexées ». Les pages sont saines techniquement : c'est le contenu qui est mince. Inventaire du 28/10 :

| Type | État | Cible Jotaro |
|---|---|---|
| 106 fiches produit | 50 à 110 mots, zéro H2/H3, zéro gras, aucun lien dans le texte | puces, H2, P, H3, P, 150 à 200 mots |
| 34 collections non vides | bloc SEO de 40 à 80 mots, zéro H3, zéro gras | H2, intro, 3 ou 4 H3 tirés des vraies questions Google, liens vers les collections sœurs |
| Accueil | title « Calinuage » seul, aucune meta description | title et meta rédigés |
| 11 pages (légales, aide, sécurité, plan) | aucune meta | title et meta rédigés |
| Meta descriptions fiches et collections | commencent par « Une… », « Doudou… » | verbe à l'infinitif, moins de 155 caractères |

Les 19 collections vides restent en noindex (cl-meta, règle du 21/10) : on n'y touche pas. Les 5 articles de blog en brouillon sont hors passe.

## Décisions de Raji (28/10)

1. Publication directe, derrière un gate automatique ; Raji relit en ligne.
2. Périmètre : collections, fiches, metas des pages et de l'accueil.
3. H3 des collections : vraies « Autres questions posées » Google, une question ne sert qu'une fois sur tout le site.
4. Fiches : 150 à 200 mots, format Jotaro.

## Règles d'écriture (Jotaro + vault)

- `<strong>` uniquement sur les mots-clés SEO dans les `<p>`, 2 à 4 par page ; `<b>` pour les caractéristiques (taille, matière) ; jamais de gras dans un Hn.
- H2 de fiche = synonyme du H1, jamais la même formule. H3 naturel.
- Un lien interne dans le texte, en contexte, vers la collection la plus précise du produit (pas une ligne collée en fin).
- Matière factuelle : titre, description actuelle, métachamps `matiere`, `dimensions`, `entretien`, `pastille`. **Aucun chiffre, aucune norme, aucun âge, aucune promesse de sécurité absents de ces données** (gate HALAL : zéro affirmation inventée). L'expertise passe par le conseil d'usage vrai (choisir la taille, laver selon l'étiquette, doudou en double), pas par des certifications.
- Anti-quasi-doublons : les familles en couleurs (15 kawaii, 6 oies, 11 doudous plats, 16 doudous oie personnalisés, 5 plaids, 5 couvertures, dinos) reçoivent chacune un angle différent par fiche (moment, destinataire, usage).
- Règles anti-IA de Raji : zéro tiret cadratin, ton le plus fort d'emblée, pas de formules creuses.
- Règle anti-cannibalisation de `SEO menu et collections` : une fiche ne prend jamais en tête le mot-clé d'une collection.

## Où ça s'écrit

| Contenu | Champ | Rendu |
|---|---|---|
| Fiche | `descriptionHtml` | accordéon « Description » ouvert, `.cl-texte-seo` |
| Collection | `cal.seo_h2` (garde), `cal.seo_texte` (rich text, réécrit) | bloc SEO sous la grille |
| Metas fiches, collections, pages | `global.title_tag`, `global.description_tag` | cl-meta |
| Accueil | repli dans `cl-meta` quand `request.page_type == 'index'`, texte en réglage de thème | cl-meta |

Les puces `cal.benefices` et les cartes `cal.pourquoi` ne bougent pas.

## Exécution

1. **Relevé PAA** : `_Scripts/paa_google.py` (Chrome visible, 8 s entre requêtes) sur la requête de chaque collection non vide ; en même temps, nombre de mots des 3 premiers résultats pour caler la longueur du texte. Sortie JSON dans `_donnees/sourcing-seo/`.
2. **Rédaction** dans des fichiers de données versionnés (`build-theme/donnees/seo_jotaro_*.py`), une famille à la fois.
3. **Gate automatique** avant toute écriture, page par page : nombre de mots, chiffres présents dans les données d'origine, 2 à 4 strong, zéro gras dans les Hn, zéro tiret cadratin, lien interne présent et non cassé, title 60 caractères au plus, meta 155 au plus et commençant par un infinitif, unicité des questions H3.
4. **Écriture** via `build-theme/outils/` (sauvegarde JSON de l'existant d'abord, dans `backup-seo-2026-10-28/`), puis relecture API et contrôle sur la page servie.
5. **Search Console** : demander l'indexation des 20 fiches hors index une fois les textes en ligne (Raji, compte loris, ou Inspection d'URL depuis le Chrome debug).

## Laissé au rédacteur

Choix des angles par fiche, formulation des H2/H3, ancres des liens, mots-clés secondaires et LSI par collection (relevé Ubersuggest déjà dans `_donnees/`).

## Plan d'exécution

Exécution native (une session, un rédacteur) : les tâches s'enchaînent sur le même gate et la même voix, un relais entre agents casserait la cohérence du ton. Toute commande depuis `build-theme/`.

**Contrainte transverse : les générateurs ne doivent plus écraser la copy.** `fiches_peluches`, `fiches_couleurs`, `trio_naissance`, `arborescence` et `catalogue` réécrivent `descriptionHtml` et `seo_texte` à chaque relance. Ils lisent désormais d'abord `donnees/seo_jotaro.py` ; le texte Jotaro gagne quand il existe.

### Tâche 1 : moteur et gate (`donnees/seo_jotaro.py`, `tests/test_seo_jotaro.py`)

- [ ] Tests d'abord : `html(blocs)` rend `**x**` en `<strong>`, `__x__` en `<b>`, `[a](/collections/h)` en lien, `("h2"|"h3", texte)` en titre ; `rich(blocs)` rend le même contenu en JSON rich text Shopify (heading level 3, text bold, link) ; `gate_fiche(html, source, h1)` renvoie la liste des fautes : mots hors 150-200, strong hors 2-4, gras dans un Hn, tiret cadratin, chiffre absent de `source`, H2 identique au H1, aucun lien `/collections/` ; `gate_meta(title, desc)` : title de 70 caractères au plus, description de 155 au plus et premier mot en -er, -ir ou -re ; `gate_collection(blocs, vues)` : 3 ou 4 H3, aucune question déjà dans `vues`, 2 à 4 strong, au moins 2 liens `/collections/`.
- [ ] `python3 tests/test_seo_jotaro.py` rouge, puis code, puis vert ; `python3 tests/tous.py` vert.
- [ ] Brancher `FICHES.get(handle)` et `COLLECTIONS.get(handle)` dans les cinq générateurs ; `tests/tous.py` reste vert.

### Tâche 2 : relevé des questions Google

- [ ] `python3 _Scripts/paa_google.py --sortie Niches/doudou-peluche/_donnees/sourcing-seo/paa_collections_2026-10-28.json <requêtes>` par lots de 8, une requête par collection non vide (celle de son title). Un `erreur: captcha` = pause, pas de relance immédiate.
- [ ] Nombre de mots des 3 premiers résultats organiques de chaque requête, dans le même JSON (clé `longueur_top3`).

### Tâche 3 : collections (`donnees/seo_jotaro_collections.py`, `outils/poser_seo.py`)

- [ ] `COLLECTIONS[handle] = {"blocs": [...], "title": ..., "desc": ...}` pour les 34 collections non vides ; longueur calée sur la médiane `longueur_top3`, bornée 250-600 mots.
- [ ] `poser_seo.py collections` à blanc : gate sur les 34, zéro faute.
- [ ] `poser_seo.py collections --ecrire` : sauvegarde JSON dans `backup-seo-2026-10-28/`, `metafieldsSet` (seo_texte, title_tag, description_tag), relecture API, puis contrôle de 3 collections servies (H3 et strong présents dans le HTML).

### Tâche 4 : fiches (`donnees/seo_jotaro_fiches.py`)

- [ ] `FICHES[handle] = {"blocs": [...], "title": ..., "desc": ...}` pour les 106 fiches actives, famille par famille ; puces de caractéristiques en tête, reprises des données.
- [ ] `poser_seo.py fiches` à blanc, zéro faute ; puis `--ecrire` (sauvegarde, `productUpdate` descriptionHtml + seo, relecture : statut ACTIVE intact, médias inchangés).
- [ ] Contrôle servi sur 5 fiches dont 2 des 20 hors index.

### Tâche 5 : pages et accueil

- [ ] `PAGES[handle] = {"title", "desc"}` pour les 11 pages, écrit par `poser_seo.py pages --ecrire` (metafields global).
- [ ] `cl-meta.liquid` : si `request.page_type == 'index'`, titre et description viennent des réglages `accueil_titre` et `accueil_description` ; poussé seul, relu sur la page servie (thème MAIN vérifié par son id, liste des fichiers comparée).

### Tâche 6 : clôture

- [ ] Demandes d'indexation des 20 fiches hors index (Inspection d'URL, compte loris).
- [ ] Journal, DASHBOARD, `wiki/log` ; commit.

## Bilan (29/10)

Exécuté : tâches 1 à 5 en ligne, vérifiées sur la page servie (thème main). Écarts au plan :

- **Longueur des collections** : la capture du top organique dans `paa_google.py` a rendu des listes vides ; pas de médiane concurrente. Bornes fixées à 250-600 mots, textes écrits entre 250 et 300 mots.
- **Questions H3** : les requêtes animales rendent surtout des questions parasites (publicité d'une enseigne, Labubu, prix de la viande). Gardées quand elles servent l'acheteur (symbolique du lion, du tigre, du singe, girafon, pingouin, loutre protégée, taille et tissu du plaid, gigoteuse) ; questions d'achat rédigées sinon. Chaque question n'apparaît qu'une fois sur le site (gate).
- **Indexation** : demandes non faites, l'Inspection d'URL ne se pilote pas par CDP. À faire à la main (quota d'une dizaine par jour) : d'abord les 8 fiches « explorées, non indexées ».
