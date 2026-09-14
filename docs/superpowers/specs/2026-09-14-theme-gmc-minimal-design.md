---
type: spec
title: Thème GMC minimal pour chateliers.com
niche: arbre-a-chat
etape: 7b (Merchant Center)
created: 2026-09-14
tags: [ecom, gmc, merchant-center, theme, arbre-a-chat]
---

# Spec : le thème « GMC minimal »

Un second thème, copie du thème en ligne, débarrassé de tout ce qui vend plus que le produit seul : bloc formules, case d'ajout de l'herbe à chat, mentions « offert ». Raji le publie lui même pour la revue Merchant Center. Le thème actuel reste intact et sert de retour arrière.

Toutes les décisions ci dessous ont été prises par Raji le 2026-09-14 au soir.

---

## 1. Les décisions qui tiennent le chantier

| # | Décision | Conséquence |
|---|---|---|
| 1 | Le thème en ligne `199887847807` n'est **jamais** modifié | Tout push vise le duplicata. Retour arrière = republier l'ancien thème |
| 2 | Sur la fiche : formules, bump herbe à chat et mentions OFFERT partent. Le reste reste | Galerie, prix unique, variantes, bouton, accordéons, bandes de contenu, FAQ, bande gamme sont conservés |
| 3 | Les 4 remises automatiques `CH-REMISE-*` sont **désactivées** pendant la revue | Au moment de la publication, pas avant. Réactivation par script au retour du bloc formules |
| 4 | « Guide des 7 premiers jours offert » part partout. « Livraison offerte » reste | La livraison à 0 € en France est vraie au checkout, GMC exige justement cette égalité |
| 5 | **Raji publie** dans l'admin | Je livre un thème d'aperçu vérifié et son lien. Un veilleur détecte la bascule et coupe les remises |

## 2. Ce qui est retiré, fichier par fichier

Les fichiers se lisent **depuis le thème GMC** au moment du retrait, jamais depuis `build-theme/sections/` (règle du 11/09 : les copies locales sont en retard sur le live). Chaque substitution affirme son nombre d'occurrences et s'arrête au premier écart.

| Fichier | Bloc | Occurrences | Geste |
|---|---|---|---|
| `sections/ch-fiche-produit.liquid` | `<div data-ch-bloc="formules">` … `</div>` | 2 (desk, mob) | supprimé |
| idem | `{%- if herbe_v and herbe_v.available and product.handle != 'herbe-a-chat-sechee' -%}` `<label data-ch-bloc="bump" …>` … `</label>` `{%- endif -%}` | 2 | supprimé |
| `sections/ch-fiche.liquid` (Le Massif) | `<div data-ch-bloc="formules">` … `</div>` | 2 | supprimé |
| idem | `<!-- Bump -->` `{% if herbe_v and herbe_v.available %}` `<label …>` … `</label>` `{% endif %}` | 2 | supprimé |
| `sections/ch-header.liquid` | bandeau image du tiroir panier, du `<div style="position: relative; height: 96px; …">` au `</div>` fermant, texte « Chaque arbre = le guide des 7 premiers jours offert » | 1 | supprimé en entier |
| `sections/ch-panier.liquid` | `<div class="ch-pan-reass-l">` portant « Le guide des 7 premiers jours … offert avec chaque arbre » | 1 | supprimé |
| `sections/ch-guide7.liquid` | `GUIDE OFFERT AVEC CHAQUE ARBRE` | 1 | devient `GUIDE À LIRE EN LIGNE` |
| idem | `GUIDE OFFERT, À LIRE EN LIGNE` | 1 | devient `GUIDE À LIRE EN LIGNE` |

Les bornes exactes de chaque bloc se lisent par équilibrage de balises depuis la ligne d'ouverture, jamais par une regex gourmande (incident du 03/09 : 428 lignes emportées). Un garde fou de volume refuse toute écriture qui perd plus de lignes que le bloc visé.

## 3. Ce qui reste en place, exprès

- `snippets/ch-formules.liquid` : plus rendu par personne, laissé tel quel. Le supprimer n'apporte rien et compliquerait le retour arrière.
- CSS et JS du bump dans les deux sections de fiche, JS du header qui cherche `input[name="ch-formule"]:checked` et `.ch-bump:checked` : les sélecteurs rendent `null`, le repli « produit seul, une ligne » est déjà codé et testé.
- Le réglage de section `pre_selection` : sans bloc, il ne pilote plus rien.
- Les métachamps `fiche.paliers` et `fiche.offerts` : données, pas affichage. Ils servent au retour du bloc formules.
- Les templates `product.*.json` : mêmes sections montées, rien à changer.
- Toute mention « Livraison offerte » (bandeau, tiroir, panier, méga menu).
- Le comparatif « Où Chateliers gagne » du Massif (lignes Livraison / Offerte / Souvent offerte) : sujet « à arbitrer » du tri de la sweep, hors périmètre ici.
- Les 13 produits bundle en DRAFT et le bundle Durabilité : restent en DRAFT.

## 4. Architecture

Cinq scripts dans `Niches/arbre-a-chat/build-theme/`, chacun une responsabilité, tous en dry run par défaut quand ils écrivent.

| Script | Fait | Consomme | Produit |
|---|---|---|---|
| `apercu_theme.py "GMC minimal 2026-09-14"` (existant) | duplique le MAIN, attend `processing: false` | Admin API | id numérique du thème GMC |
| `gmc_minimal.py --theme <id> [--ecrire]` | les 12 substitutions du § 2, 5 fichiers | fichiers lus sur le thème GMC | fichiers poussés sur le thème GMC, originaux dans `backup-gmc-2026-09-14/`, rapport des occurrences |
| `remises_gmc.py --etat / --desactiver / --reactiver` | `discountAutomaticDeactivate` / `discountAutomaticActivate` sur les 4 ids `CH-REMISE-*`, relit le statut après | Admin API | statut avant / après |
| `verif_gmc_theme.py --theme <id> / --live` | les contrôles du § 6 | `paliers.py` (20 handles), lecteurs de `verif_gmc_prix.py` (flux, JSON-LD, bouton, ouvreur avec cookie d'aperçu) | une ligne OK / ECHEC par contrôle, code 1 si un seul échoue |
| `veilleur_bascule.py <id GMC> <id ancien>` | sonde le thème MAIN toutes les 30 s ; à la bascule : `remises_gmc.py --desactiver`, diff `checksumMd5` ancien vs nouveau, journal ; s'arrête seul après 12 h | Admin API | `veilleur_bascule.log`, code 0 à la bascule traitée, 3 si expiré |

Deux scripts existants reçoivent un garde fou : `push_sections.py` et `pousser_sections.py` refusent de pousser vers un thème dont le nom commence par `GMC minimal` un fichier qui contient `data-ch-bloc="formules"`, `class="ch-bump"` ou `render 'ch-formules'`, sauf drapeau `--forcer`. Motif : les sections locales restent la version complète ; un push par défaut (thème MAIN) après la bascule réinjecterait tout ce que ce chantier retire, sans aucune erreur.

Un troisième geste sur l'existant : `THEME_LIVE` de `pousser_sections.py` passe sur l'id du thème GMC après la bascule. Sinon ce script pousse sur un thème mort en croyant viser le live.

## 5. Séquence

**Avant la bascule (moi).**

1. Prévenir les sessions voisines (`ecom-brain-04`, `ecom-brain-81`) : copie prise à telle heure, tout push sur le live après cette heure doit m'être signalé.
2. `apercu_theme.py` : thème GMC créé. Empreintes `checksumMd5` de tous les fichiers du live relevées à la seconde de la copie, paginées (plafond 250), gardées dans `backup-gmc-2026-09-14/empreintes-live.json`.
3. `gmc_minimal.py --theme <id>` en dry run : 12 blocs trouvés aux comptes attendus, 5 fichiers. Puis `--ecrire`. Relecture distante de chaque fichier poussé, taille et contenu, jamais la seule réponse de la mutation.
4. `verif_gmc_theme.py --theme <id>` : tout vert.
5. Ajout au panier réel en headless sur une fiche standard et sur Le Massif, desktop puis mobile, avec `preview_theme_id`, par `verif_ajout_panier.py <url> <mode> 0 0 <id>` : une ligne, bonne variante, prix égal. Un Chrome neuf par run (throttle du storefront).
6. Diff `checksumMd5` thème GMC vs live : exactement les 5 fichiers du § 2 diffèrent. Un sixième = push tiers après la copie, à rejouer sur une copie fraîche (retour à l'étape 2, le script est rejouable puisqu'il affirme ses comptes).
7. Lancer `veilleur_bascule.py` en arrière plan. Livrer à Raji : lien d'aperçu `https://chateliers.com/?preview_theme_id=<id>`, lien admin du thème, consigne « publie dans la foulée ».

**La bascule (Raji).** Boutique en ligne, Thèmes, « GMC minimal 2026-09-14 », Publier.

**Après la bascule (moi, réveillé par le veilleur).**

8. Remises : statut relu, 4 × `INACTIVE`.
9. `verif_gmc_theme.py --live`, puis `verif_gmc.py` (les 12 contrôles GMC existants, sur le live).
10. Diff ancien thème vs nouveau MAIN : au delà des 5 fichiers, tout écart est un push tiers arrivé entre la copie et la bascule, à rejouer sur le thème GMC par substitution ciblée.
11. `THEME_LIVE` de `pousser_sections.py` mis à jour ; garde fou en place ; sessions voisines prévenues du nouvel id.
12. Vault : `Registre des retraits GMC (2026-09-14)` § 7, `_index.md` (`etape_suivante`, `updated`), DASHBOARD « Prochaine action », Journal sessions. Commits `--only` sur `fiche-produit-socle`.

## 6. Contrôles, `verif_gmc_theme.py`

Sur chacune des 20 fiches publiques (`FICHES + EXCLUES + SANS_PACK` de `paliers.py`, la même liste que `verif_gmc_prix.py`), page servie sans JS, espacement 1,2 s, code HTTP lu avant tout (un 429 se déguise en page vide) :

| # | Contrôle | Attendu |
|---|---|---|
| 1 | `name="ch-formule"` | 0 |
| 2 | `data-ch-bloc="formules"` et `data-ch-bloc="bump"` | 0 |
| 3 | `class="ch-bump"` dans le HTML rendu (les règles CSS `.ch-bump` sont tolérées) | 0 |
| 4 | `OFFERT`, `offert` hors `offerte` ; `<s ` ; `économi` | 0 |
| 5 | prix JSON-LD `Offer.price` = prix de la variante par défaut dans `/products.json` | égal au centime |
| 6 | prix du bouton `.ch-cta-prix` au chargement = ce même prix | égal au centime |
| 7 | le bouton d'achat et le champ `name="id"` existent | présents |

Puis, une fois chacun :

| # | Contrôle | Attendu |
|---|---|---|
| 8 | page racine avec cookie d'aperçu : le thème rendu est bien celui demandé | id égal |
| 9 | `/cart` : aucun « guide », aucun « offert » hors « offerte » | 0 |
| 10 | tiroir dans le header servi : aucun « guide des 7 premiers jours » | 0 |
| 11 | `/pages/guide-7-premiers-jours` : aucun `OFFERT` | 0 |

Mode `--live` : mêmes contrôles sans cookie, le thème rendu doit être l'id GMC.

Critère de fin du chantier : 11 contrôles verts en `--theme`, puis verts en `--live` après la bascule, `verif_gmc.py` vert, 4 remises `INACTIVE`, diff limité aux 5 fichiers.

## 7. Erreurs et pièges connus

- **`themeDuplicate` est asynchrone** : rien ne se pousse avant `processing: false`. `apercu_theme.py` le garantit.
- **Le storefront throttle** : une page de 8 Ko servie sans erreur, ou « Verifying your connection ». Lire le code HTTP, espacer, un Chrome neuf par run headless.
- **`themeFilesUpsert` accepte sans confirmer** : la preuve est la relecture distante (taille et contenu).
- **Sessions parallèles** : le live peut bouger entre la copie et la bascule. Les deux diffs (étapes 6 et 10) l'attrapent ; le veilleur rejoue le second.
- **Regex gourmande** : bornes par équilibrage de balises, garde fou de volume.
- **`pousser_sections.py` cible un id en dur** : à mettre à jour après la bascule, sinon les pushes suivants partent sur l'ancien thème.
- **`push_sections.py --theme` refuse le MAIN** : après la bascule, le thème GMC se vise par le chemin par défaut. C'est là que le garde fou du § 4 agit.
- **Un `mot de passe` storefront** peut retomber seul : vérifié en fin de session comme au début, sans rapport avec ce chantier mais dans la même fenêtre.

## 8. Retour arrière

Deux gestes, aucun fichier à restaurer : republier l'ancien thème `199887847807` (`publier_theme.py --publier 199887847807`, ou l'admin), puis `remises_gmc.py --reactiver`. Dans cet ordre, sinon le bloc formules annonce des économies qui ne tombent pas au panier. `THEME_LIVE` de `pousser_sections.py` revient sur l'ancien id.

## 9. Fichiers du vault

| Fichier | Geste |
|---|---|
| `build-theme/gmc_minimal.py`, `remises_gmc.py`, `verif_gmc_theme.py`, `veilleur_bascule.py` | créer |
| `build-theme/push_sections.py`, `pousser_sections.py` | garde fou, puis `THEME_LIVE` |
| `build-theme/backup-gmc-2026-09-14/` | originaux des 5 fichiers + empreintes du live |
| `Niches/arbre-a-chat/Registre des retraits GMC (2026-09-14).md` | § 7 « Thème GMC minimal » : ce qui est parti, comment revenir |
| `Niches/arbre-a-chat/_index.md`, `🗂️ DASHBOARD.md`, `📜 Journal sessions.md` | état et journal |
| `docs/superpowers/plans/2026-09-14-theme-gmc-minimal.md` | plan d'exécution |

## 10. Hors périmètre

Klarna dans Shopify Payments (geste de Raji), le comparatif du Massif, les 8 majeurs ouverts du tri de la sweep, le poids à 0 kg des fiches, le mapping DSERS, la commande test #1001. Aucun n'est traité ici, aucun ne bloque la publication du thème.
