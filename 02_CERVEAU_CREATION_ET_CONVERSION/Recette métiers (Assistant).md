---
type: methode
title: Recette métiers (Assistant) : persona, angles, offre, copy, images, brouillon en chantiers typés
cerveau: CREATION
updated: 2026-11-23
tags: [creation, persona, angles, offre, copy, images, brouillon, cortex, recette]
---

# 🧱 Recette métiers (Assistant)

> Suivie par la tâche Mac de Cortex (chantier `persona`, `angles`, `offre`, `copy`, `images` ou `brouillon`), étapes 2b à 6 du `📖 PLAYBOOK`. Un métier = un livrable JSON vérifié + son jumeau Markdown. C'est la version lisible des consignes que Cortex génère côté serveur : si les deux divergent, la consigne fait foi pour la tâche et cette recette se corrige. Le contrat machine fait foi sur les formes : l'en-tête de `_Scripts/verifier_metier.py`. Hub : [[02_CERVEAU_CREATION_ET_CONVERSION/00_Cerveau CREATION]].
> Chaîne décidée par Raji le 2026-11-23 : persona, angles, offre, copy, images, brouillon. Chaque métier se valide dans la carte de l'Assistant avant que le suivant ne parte. Aucun n'ouvre une niche, aucun ne publie : la mise en ligne reste le SHIP GATE et le tap de Raji, hors chantier.

## 0. Arrêts communs (avant d'écrire quoi que ce soit)

- Lire d'abord, sans rien écrire : cette recette, la recette du métier (§ 2 à 7), le `BRIEF NICHE.md` s'il existe, le JSON du métier précédent.
- Le livrable de cette version existe déjà : on s'arrête et on le dit. Une version écrite n'est réécrite que par une correction de Raji, datée dans le Markdown jumeau.
- La niche n'a pas de `Niches/<niche>/_index.md` : on s'arrête.
- Le JSON du métier précédent manque ou son chantier n'est pas validé : on s'arrête et on dit lequel.
- Le gate HALAL passe avant toute mesure et avant toute écriture client : zéro chiffre, avis ou témoignage inventé, zéro fausse urgence ni fausse rareté, aucune femme sur les images (un visage d'homme seulement comme modèle, jamais comme client ni témoignage).
- Règle d'arrêt de toute la tâche : ne rien écrire hors du périmètre du métier, ne rien publier. Résultat attendu : les chemins écrits et la sortie de `verifier_metier.py`.

## 1. Le contrat commun

Tout se lance depuis la racine du vault.

| Quoi | Où |
|---|---|
| Livrables JSON | `Niches/<niche>/persona.json`, `angles.json`, `offre.json`, `copy.json`, `brouillon.json`, et `Niches/<niche>/images-<handle>.json` (un niveau sous la niche, c'est le seul que la synchro de Cortex monte) |
| Schéma | `"schema": 1` dans chaque fichier ; toute clé non marquée facultative est obligatoire |
| Vérificateur | `python3 _Scripts/verifier_metier.py <metier> Niches/<niche>` (`--handle <h>` pour `images`) |
| Règles de copy | `_Scripts/regles_copy.py`, appelé par le vérificateur sur tout texte client |

Le JSON s'écrit par le Mac, jamais à la main d'un humain ; le Markdown est la vue humaine et le lieu de la méthode. Sortie du vérificateur : `faute: <metier> : <texte>` bloque Valider, `avertissement: <metier> : <texte>` s'affiche. Une faute se corrige à la source, jamais en contournant le vérificateur ; une faute qu'on ne sait pas corriger : s'arrêter et dire pourquoi, sans prétendre à un fichier valide.

Correction : même niche, version suivante. Relire le JSON existant, appliquer la correction de Raji, réécrire, relancer le vérificateur.

## 2. Persona (étape 2b)

Méthode : [[02_CERVEAU_CREATION_ET_CONVERSION/persona]] ; marque : [[02_CERVEAU_CREATION_ET_CONVERSION/marque]] pour le § 0 s'il manque. Gabarit : [[02_CERVEAU_CREATION_ET_CONVERSION/BRIEF NICHE (template)]].

- **Entrées** : la niche ; le `candidats.json` du chantier recherche quand la niche en vient (clé `origine.candidat` de `_index.md`).
- **Mining des verbatims** par le Chrome du relais, dans cet ordre de repli : Amazon FR, avis AliExpress (compte connecté), avis publics des boutiques concurrentes (widgets d'avis), Trustpilot, Reddit, TikTok, forums. Les verbatims déjà dans `raw/` ou dans un BRIEF existant de la niche comptent. Un blocage (captcha, ban) : passer à la source suivante, l'écrire en clair.
- **Dépôt brut** : `raw/<date> — verbatims <niche>.md`, immuable.
- **30 verbatims minimum**, sinon s'arrêter et dire le compte. Décision de Raji du 2026-11-23 : seule une correction de Raji (« continue avec N ») abaisse le seuil, écrite par le Mac dans `params.seuil_verbatims`.
- **Écrit** : BRIEF § 0-3 et 5-8, `persona.json`. Le § 4 reste à l'offre. Ne change pas `statut_brief` : c'est Valider qui le fait.

Contrat de `persona.json` (extrait de l'en-tête de `verifier_metier.py`) :

```json
{"schema": 1,
 "verbatims": {"total": 0, "par_source": {"amazon": 0}, "chemin_raw": "raw/..."},
 "douleurs": [{"texte": "", "rang": 1, "occurrences": 0, "verbatims": [""]}],
 "desirs": [""], "objections": [{"objection": "", "reponse": ""}], "vocabulaire": [""],
 "awareness": "", "sophistication": "",
 "prix_psychologique": {"bas": 0, "median": 0, "haut": 0}, "canaux": [""],
 "direction_art": {"mood": "", "palette": [""], "references": [""], "anti_references": [""]},
 "seo_seed": [""], "concurrents": [{"domaine": "", "teardown": ""}], "sources": [""],
 "params": {"seuil_verbatims": 0}}
```

Règles qui font échouer `verifier_metier.py persona` : exactement une douleur de `rang` 1, désignée par le comptage des occurrences ; `verbatims.total` ≥ 30 (ou ≥ `params.seuil_verbatims`) ; `params` facultatif ; toute clé obligatoire absente.

## 3. Angles (étape 2b, fin)

Méthode : `02_CERVEAU_CREATION_ET_CONVERSION/Angles_Marketing/Arguments_Psychologiques` § 4-7, depuis la **douleur n°1** de `persona.json`. Écrit BRIEF § 3 et `angles.json`.

```json
{"schema": 1,
 "principal": {"phrase": "", "pourquoi": "", "douleur": "= un douleurs[].texte de persona.json", "levier": "", "forme_licite": ""},
 "secondaires": [{"phrase": "", "pourquoi": ""}, {"phrase": "", "pourquoi": ""}],
 "test_solidite": {"passe": true, "notes": ""},
 "declinaisons": {"hero": "", "fiche": "", "ad": ""}}
```

Fait échouer : `principal.douleur` qui n'est le texte d'aucune douleur de `persona.json` ; un nombre de `secondaires` différent de 2 ; une clé absente. Le levier (marketing-psychology) doit avoir une forme licite : aucune fausse urgence, aucun faux avis.

## 4. Offre (étape 3)

Méthode : [[02_CERVEAU_CREATION_ET_CONVERSION/offres]]. Écrit BRIEF § 4 (bloc yaml) et `offre.json`.

- **Coûts réels obligatoires** : coût livré (du `candidats.json` ou de la fiche fournisseur) et frais variables, avec leur source dans `couts.cogs_source`. Sans coûts, s'arrêter.
- **Prix barré** : `prix_barre_justifie: false`, sauf preuve datée d'une pratique de 30 jours ou plus (`pratique_depuis`, `preuve`). Décision de Raji du 2026-11-23. Sans preuve, `false`.
- **Urgence** : `"aucune"` ou un objet dont `type` est l'un de `URGENCES_LICITES` (`precommande_cloture`, `date_limite_fournisseur`, `stock_reel_verifie`) avec une preuve non vide.
- **`produits[]` est l'endroit où naissent les handles** : le produit héros, le bundle, les variantes. La copy les remplit, le brouillon les crée.

```json
{"schema": 1, "prix_ttc": 0,
 "prix_barre_justifie": false,
 "stack_valeur": [""], "bundle": null, "garantie": "",
 "urgence_reelle": "aucune",
 "couts": {"cout_livre": 0, "frais_variables_ht": 0, "cogs_source": ""},
 "marge_nette_pct": 0, "variantes_ab": [],
 "produits": [{"handle": "slug-unique", "titre_provisoire": "", "prix_ttc": 0,
               "variantes": [{"titre": "", "prix_ttc": 0, "sku": ""}], "stock_initial": 0}]}
```

Fait échouer : `marge_nette_pct` qui s'écarte de plus d'un point de `(prix_ttc/1.2 - cout_livre - frais_variables_ht) / (prix_ttc/1.2) * 100` ; un `prix_barre_justifie` objet dont `pratique_depuis` a moins de 30 jours ou dont `preuve` est vide ; une urgence hors liste ; `produits` vide, un handle qui n'est pas un slug ou qui se répète, une variante à prix nul ou négatif.

## 5. Copy (étape 5)

Méthode : [[02_CERVEAU_CREATION_ET_CONVERSION/copy]], `02_CERVEAU_CREATION_ET_CONVERSION/Copywriting_Usine/Charte_Editoriale`, `02_CERVEAU_CREATION_ET_CONVERSION/Copywriting_Usine/Page produit (template)`.

1. **Fiche fournisseur d'abord** : `Niches/<niche>/fournisseur-<handle>.md`, un fichier par produit de `offre.json.produits[]`, écrit avant toute copy : le tableau des specs recopié de la fiche AliExpress ou du fournisseur, avec le lien source. Chaque nombre avec unité de la copy doit y figurer.
2. **Cible** : `offre.json.produits[]`. Si le store relié porte déjà ces handles, la copy les remplit ; sinon le brouillon les crée.
3. **Écrit** : `Copy.md` (blocs `[BP-…]`), `Charte éditoriale.md`, `copy.json`. **Chaque bloc cite le champ du BRIEF qu'il applique** : c'est `brief_applique`, obligatoire sur chaque produit et sur le hero.
4. Pas d'avis, pas de note, pas de cadratin, pas de placeholder, aucun aveu d'ignorance : `_Scripts/regles_copy.py` tranche (mots bannis de `Charte éditoriale.md` inclus).

Forme de `copy.json` (clés détaillées dans l'en-tête de `verifier_metier.py`) : `charte{registre, tu_vous, mots_signature[], mots_bannis[], budget_puce?}`, `produits[{handle, titre, h1, accroche, benefices[], recevez[], description_html, faq[{q,r}], specs[{cle,valeur,source}], seo{title,description}, alt[], brief_applique}]`, `hero{headline, subheadline, cta, brief_applique}`, `pages{livraison, retours, a_propos}`, `sources{fournisseur}`.

Fait échouer : un handle absent de `offre.json` ; une puce de plus d'une ligne ou au-delà de `budget_puce` (42 par défaut) ; `seo.title` au-delà de 70 ou `seo.description` au-delà de 160 ; une FAQ sans question livraison ou sans question retour ; une `specs[].source` vide ; un nombre avec unité (cm, mm, kg, g, L, W, %, €, j, h) absent de `fournisseur-<handle>.md` et de `offre.json` (liste blanche : 14 j, 30 j, 24 h ; les nombres sans unité ne sont pas contrôlés) ; un texte client qui est du code (`<style`, `<script`, `{%`, `{{`, `/*`) ; une faute de `regles_copy.py`.

## 6. Images (étapes 4 et 6, visuels)

Méthode et script : `03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Design_et_UX/Recette carrousel produit (img2img ChatGPT)`, section « Chantier images (Assistant) ». Ici : le contrat.

- **Entrées** : refs concurrent (`_Scripts/dl_gallery.sh`) et vraies photos fournisseur dans `Niches/<niche>/refs/<handle>/produit/`. Sans les deux jeux, s'arrêter.
- **Un fil ChatGPT par image**, sur le Chrome du relais, port 9444. `nombre_vise = min(10, galerie du concurrent)`, plafond de 10 décidé par Raji le 2026-11-23. Cover d'abord, puis la cover en 3e référence des suivantes.
- **Sortie** : `Niches/<niche>/assets/<handle>/01..NN.webp`, `Niches/<niche>/images-<handle>.json`, et des vignettes de 600 px `<handle>-NN.webp` dans `$CORTEX_RELAIS_SORTIE` (20 pièces au plus).
- **Quota ChatGPT atteint** (message en texte à la place de l'image) : l'image concernée prend `etat: manquante`, la tâche s'arrête proprement et dit « N sur M, quota atteint, reprendre demain ». Jamais de vignette vide, jamais de fichier recopié.
- « Refais la 06 » : ne régénérer que les images nommées ou `etat: a_refaire` ; les autres gardent leur md5.

```json
{"schema": 1, "produit": "<handle>", "concurrent": {"domaine": "", "galerie_n": 0}, "nombre_vise": 10,
 "images": [{"n": 1, "fichier": "assets/<handle>/01.webp", "role": "cover", "fil_chatgpt": "url du fil",
             "refs": [""], "md5": "", "halal": {"femme": false, "logo_concurrent": false, "texte": false},
             "dimensions": [1254, 1254], "etat": "ok"}]}
```

`role` : `cover`, `benefice`, `detail`, `echelle`, `contexte`. `etat` : `ok`, `a_refaire`, `manquante`. Fait échouer : `nombre_vise` au-dessus de 10 ; un `fichier` absent du disque sans `etat: manquante` ; deux `md5` identiques ; `halal.femme` ou `halal.logo_concurrent` vrai.

## 7. Brouillon (étape 6)

Méthode et script : `03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Configuration_Shopify/Recette build Shopify (MCP)`, section « Brouillon sans tap : pousser_brouillon.py ». Ici : le contrat.

- **Entrées validées** : `offre.json` (prix, variantes), `copy.json`, `images-<handle>.json`. Store relié à la niche obligatoire.
- **Seul canal d'écriture Shopify** : `python3 _Scripts/pousser_brouillon.py <niche> fiches|images|pages|faq --ecrire`. Toute autre écriture (MCP Shopify, mutation GraphQL à la main, `curl`, un autre script) est interdite dans ce chantier. Décision de Raji du 2026-11-23.
- À blanc d'abord (sans `--ecrire`), puis `--ecrire`. `--seul <handle>` limite à un produit.
- **Écrit** `Niches/<niche>/brouillon.json` : l'état lu avant, la liste des écritures, les refus. Un refus du script est écrit tel quel, pas contourné.
- Pas de Valider ni de chantier suivant : le passage en ligne reste le SHIP GATE 5/5 et le tap de Raji.

Fait échouer `verifier_metier.py brouillon` : `etat_lu.mot_de_passe`, `theme_role` ou `actifs` faux ou absent ; une clé absente. Des `refus` non vides donnent un avertissement.

## 8. Fin de tâche

1. Le JSON du métier est écrit, `python3 _Scripts/verifier_metier.py <metier> Niches/<niche>` répond zéro faute.
2. Le Markdown jumeau est à jour (BRIEF §, `Copy.md`, `Charte éditoriale.md`).
3. S'arrêter. Le métier suivant attend le Valider de Raji dans la carte.
