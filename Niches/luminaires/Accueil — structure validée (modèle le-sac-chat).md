---
type: livrable
title: Accueil Estrora — structure validée (modèle le-sac-chat.com)
niche: luminaires
cerveau: TECHNIQUE
etape: 6
store: sduiz1-1g.myshopify.com
gabarit: templates/index.json
modele: https://le-sac-chat.com/
valide_par: Raji
valide_le: 2026-09-10
tags: [shopify, horizon, accueil, estrora, structure, seo]
---

# Accueil Estrora — structure validée

> Demande de Raji le **2026-09-10** : *« je veux la même structure … sur format mobile et puis sa structure sur format PC. Tout ça adapté dans notre design qu'on a déjà construit »*, complétée par *« je veux même que tu fasses les textes avec les image texte adapté pour le SEO »*.

## Le relevé, d'abord

Structure de `le-sac-chat.com` mesurée au CDP le 2026-09-10, aux deux largeurs.

| | PC 1280 | Mobile 390 |
|---|---:|---:|
| Sections visibles | 12 | 12 |
| Hauteur du document | 7 514 px | 8 378 px |

**Il n'y a pas deux structures.** Les 12 sections sont les mêmes, dans le même ordre, aux deux
largeurs ; seules les hauteurs changent parce que les colonnes se rempilent. Aucune section
n'est masquée en CSS d'un côté ou de l'autre. La demande « la structure mobile puis la
structure PC » se résout donc en **une seule ossature responsive**.

Motif des blocs image + texte du modèle : image en carte arrondie d'un côté, panneau teinté
de l'autre, surtitre en capitales espacées, H2 mot-clé, paragraphe à `<strong>`, trois puces
titre + sous-texte, un bouton. **Le troisième bloc inverse les côtés** — c'est l'alternance
qui donne le rythme, pas la répétition.

## Ossature retenue — 12 sections

| # | Clé | État | H2 rendu | Mot-clé visé (Ubersuggest FR, locId 2250) |
|---|---|---|---|---|
| 1 | `e_hero` | inchangé | *(H1)* Luminaires design : la bonne taille avant tout le reste | luminaire design 2 900 |
| 2 | `e_reassurance` | inchangé | — | — |
| 3 | `e_univers` | 3 → 4 tuiles | Appliques murales, suspensions et abat-jour | 3 têtes |
| 4 | `e_tailles` | inchangé | Quel diamètre pour votre pièce ? | — |
| 5 | `e_bloc_sdb` | **neuf** | Applique murale de salle de bain : au-dessus du miroir | applique murale salle de bain 5 400 **SD 16** |
| 6 | `e_grille_appliques` | **neuf** | Applique murale : nos trois modèles | applique murale **74 000** |
| 7 | `e_bloc_exterieur` | **neuf** | Applique murale d'extérieur : orientable sur 350° | applique murale exterieur 14 800 |
| 8 | `e_manifeste` | **inchangé** | Une lampe se choisit à la main, pas à l'écran | — |
| 9 | `e_bloc_abatjour` | **neuf**, image à droite | Abat-jour de suspension : vendu seul, douille E27 | abat jour 49 500 · abat jour suspension 5 400 |
| 10 | `e_grille_abatjour` | **neuf** | Abat-jour et suspension | abat jour · suspension luminaire |
| 11 | `e_faq` | inchangé | Questions fréquentes | — |
| 12 | `e_seotexte` | inchangé | *(pavé dépliable)* | — |

### Décisions de Raji, prises le 2026-09-10

- **Grilles sans prix, cotes à la place.** Les 7 produits sont à 0,00 € ; afficher « 0,00 € »
  sur l'accueil était exclu. La carte montre le nom et la cote.
- **Aucune section d'avis sur l'accueil.** Le modèle affiche « 4,8 ★ sur 127 avis » pour la
  boutique entière. Estrora n'a vendu à personne : ce chiffre serait inventé, gate HALAL.
  Les avis restent sur les fiches, rattachés à leur produit.
- **Pas de section blog.** Estrora n'a pas de blog. La place reste libre.
- **`e_manifeste` n'est pas fusionné.** Faute de réponse explicite, l'option non destructive
  a été prise : le texte de marque reste intact et séparé. D'où 12 sections et non 11.

### Écart assumé avec le modèle

Le modèle porte **deux grilles produit génériques** parce qu'il a des dizaines de références.
Estrora en a **sept**. Deux grilles génériques auraient affiché deux fois les mêmes pièces.
Les grilles sont donc **scindées par univers** — 3 appliques d'un côté, 3 abat-jour + la
suspension de l'autre. Aucun produit n'apparaît deux fois, et chaque grille gagne son H2.

## Architecture technique — deux fichiers, cinq instances

| Fichier | Instances | Rôle |
|---|---:|---|
| `blocks/estrora-bloc-image-texte.liquid` | 3 | Image + panneau texte. Réglage `image_droite` pour l'alternance. |
| `blocks/estrora-grille-produits.liquid` | 2 | Jusqu'à 4 cartes produit, cote au lieu du prix. |

Rien d'autre n'est créé. `assets/estrora.css` reçoit un ajout **en fin de fichier** — jamais
de découpe au milieu, règle du vault après deux purges par regex qui avaient détruit du code
voisin.

### Contrat de données

Nouveau métachamp **`custom.cote`** (`single_line_text_field`), une ligne de dimensions par
produit. Il alimente la carte de grille. Sans lui, la carte n'affiche pas de ligne de cote —
elle ne l'invente pas.

| Produit | `custom.cote` |
|---|---|
| Galet | Ø 13,5 cm · profondeur 8,2 cm |
| Trait | 40, 60, 80 ou 100 cm |
| Pivot 350 | 20, 30, 40 ou 50 cm · orientable 350° |
| Atelier 27 | Ø 27 cm · douille E27 |
| Nébuleuse 32 | 32 × 19,5 cm |
| Nuage | Ø 35, 48 ou 65 cm annoncés |
| Waveline | 100 cm · hauteur réglable |

**IP65 volontairement absent.** La fiche Pivot 350 publie l'indice, mais sous réserve
explicite — *« annoncé par le fournisseur … sera confirmé par la documentation de conformité
avant toute mise en vente »*. Répété sur l'accueil, le chiffre perdrait sa réserve et
deviendrait une affirmation. Il y reviendra une fois la conformité au dossier.

`custom.sous_titre` n'est **pas** réutilisé : sa seule valeur renseignée dit « Verre soufflé &
aluminium », matière que le fournisseur contredit et que Raji avait fait retirer de la fiche.

## Images

Prises dans les fichiers Shopify déjà en place (100 images, 1254×1254, texte alternatif écrit).

| Bloc | Fichier |
|---|---|
| 5 — salle de bain | `01-boutique-hotel-miroir.png` |
| 7 — extérieur | `pivot350-rendu-03-acces-pietonnier-facade.png` |
| 9 — abat-jour | `04-cuisine-trois-coloris.png` |

Gate HALAL vérifié sur les trois : aucun visage d'homme visible, aucune femme.

## Ce que ça coûte

L'accueil passe d'environ 2 400 px à ~5 500 px en desktop. Page longue pour un catalogue de
sept pièces. Si elle paraît creuse à l'usage, le repli est écrit d'avance : retirer le bloc 7
et la grille 10, ce qui ramène à 10 sections sans toucher au reste.

## Trois pièges rencontrés au build, et leur cause

**`concat` avale un objet sans rien dire.** La grille construisait son tableau de produits
avec `produits | concat: s[k]`. `concat` attend un **tableau** en argument, pas un objet
produit : il échoue en silence, `produits.size` restait à 0 et les deux grilles ne
s'affichaient pas du tout. Corrigé en comptant les emplacements remplis, puis en bouclant
sur les quatre réglages — aucun tableau n'est construit.

**Shopify supprime un réglage que le schéma ne connaît pas encore.** `collection4` avait été
écrit dans `templates/index.json` avant que le bloc `estrora-univers` ne déclare ce réglage.
Shopify a accepté l'enregistrement **et retiré la clé**. La quatrième tuile manquait sans
message d'erreur. Ordre correct : publier le schéma d'abord, le gabarit ensuite.

**Spécificité CSS — `.estrora h2` bat `.estrora-duo__titre`.** Une classe seule vaut 0,1,0 ;
une classe plus un élément vaut 0,1,1. La règle générale `\.estrora h2, .estrora h3 { margin:0 }`
écrasait donc toutes les marges de titre des nouveaux blocs — mesuré à `0px` au CDP. Requalifié
en `h2.estrora-duo__titre`, même poids, et l'ordre du fichier tranche. Même correctif pour
`h3.estrora-grille__nom` et `h3.e-card__label`.

> [!warning] Une mesure juste après un `PUT` d'asset ment
> Le premier relevé donnait encore `0px` alors que la règle corrigée était en ligne : le CDN
> Shopify servait la feuille précédente. Toujours relire les règles appliquées
> (`CSS.getMatchedStylesForNode`) avant de conclure qu'un correctif ne prend pas.

## Refonte du 2026-10-04 — « trop IA »

Raji a jugé la page « dégueulasse, trop IA » sur mobile et sur PC. Les 12 sections et leur ordre ne changent pas. Seuls la forme et les textes changent. Validé sur une copie non publiée du thème (`208991322442`, mobile puis PC), puis publié fichier par fichier sur le thème en ligne.

- **Un seul style de bouton**, celui de l'ajout au panier : brun `#241F19` plein, texte crème, Jost 15 px, sans capitales, angles vifs, pleine largeur sur mobile. Les trois boutons des blocs image + texte avaient un texte laiton presque illisible, parce que la règle `.estrora a` (0,1,1) battait `.estrora-duo__cta` (0,1,0). Le bouton du héros était crème.
- **Textes sans signature IA** : aucun tiret long, aucune tournure « pas X, c'est Y », aucun « c'est pourquoi nous l'écrivons ». Les mots-clés SEO sont gardés. La question FAQ « Pourquoi certaines caractéristiques ne sont-elles pas indiquées ? » est remplacée par le choix du diamètre.
- **Guide des tailles** : un tableau à filets fins remplace les quatre cartes arrondies, suivi du bouton « Voir les suspensions ». La légende de la photo est retirée. Sur PC, l'introduction, le tableau et le bouton sont dans la colonne de gauche, la photo à droite.
- **Filets plutôt que cartes** : FAQ avec un signe +, texte SEO sans pilule, photos à angles vifs.
- **Héros PC** : le texte est calé à gauche. `.estrora-wrap`, enfant flex sans largeur, se centrait et posait le texte sur le miroir.
- **Univers** : 4 colonnes dès 1000 px. `auto-fit` à 260 px laissait « Tous nos luminaires » seul sur sa ligne entre 1000 et 1150 px.
- **Grilles produits** : un titre « Trait — Applique… » s'affiche en nom puis description, sans tiret. Le titre du produit ne change pas.
- **Vignette de remplacement** (`image1` à `image4` du bloc grille) : elle ne change que la grille, jamais la fiche produit. Elle sert pour Nébuleuse 32, dont le packshot est sur fond beige. La version sur fond blanc est détourée avec le framework Vision de macOS, avec une ombre grise neutre et des bords nettoyés de leur teinte beige. Fichier : `accueil/vignettes/nebuleuse-32-fond-blanc.png`.

Captures avant et après : `screenshots/accueil-refonte-2026-10-04/`. Toutes les nouvelles règles CSS sont dans la dernière couche de `theme/assets/estrora.css` (« REFONTE ACCUEIL — 2026-10-04 »). Aucune autre page n'utilise ces classes, sauf `.e-btn--dark` dans le tiroir panier, que le sélecteur ne touche pas.

## Ce qui reste ouvert

- **Packshot beige de Nébuleuse 32** sur sa fiche et dans les collections. Seule la grille de l'accueil utilise la version sur fond blanc.
- **`0,00€` dans le tiroir panier.** Horizon y rend des cartes produit avec prix. Ce n'est pas
  une section de l'accueil et rien de ce document ne l'a introduit, mais le chiffre s'affiche
  dès que le tiroir s'ouvre. Il disparaîtra avec de vrais prix.
- **Titre produit incohérent.** Galet s'appelle « Applique murale en verre », sans nom de
  modèle, quand les six autres portent « Trait — … », « Pivot 350 — … ». Visible côte à côte
  dans la grille. Non corrigé : renommer un produit touche son référencement.
- **Texte alternatif approximatif** sur `01-couverture-anneau-ambre-x3.png` : il annonce « un
  mur clair », la photo montre une faïence verte.

## Vérification

```bash
curl -sSL https://estrora.com/ | python3 -c "
import sys,re; s=sys.stdin.read()
print([re.sub('<[^>]+>','',h).strip()[:60] for h in re.findall(r'<h2[^>]*>(.*?)</h2>',s,re.S)])
print('0,00' in s and 'ATTENTION prix nul affiche' or 'aucun prix nul')"
```
