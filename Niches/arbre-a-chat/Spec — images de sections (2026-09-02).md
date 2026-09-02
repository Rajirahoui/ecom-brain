---
type: spec
title: Images de sections, hors galerie
niche: arbre-a-chat
etape: 4 (blueprint design) puis 6 (build)
created: 2026-09-02
tags: [ecom, design, images, fiche, arbre-a-chat]
---

# Spec : les images de sections des 21 fiches

Décision de Raji, 2026-09-02 : **on ne touche pas aux carrousels de galerie**. Cette spec ne concerne que les images affichées ailleurs sur la fiche : bandes du socle, onglets du Massif, bloc des offerts.

## 1. Le constat qui déclenche le travail

`sections/ch-fiche-socle.liquid` ligne 25 assigne `imgs = product.media`, puis chaque bande sert `imgs[b.image]`. **Le socle pioche dans le carrousel.** Les 60 emplacements des 20 fiches à socle sont donc des slides de galerie recadrées, et ces slides portent du texte gravé.

Conséquences mesurées le 02/09 :

| Emplacement | Fente | Source servie | Défaut |
|---|---|---|---|
| `.ch-so-large` | 1200 × 440 desktop, 358 × 300 mobile | slide carrée 1254² | recadrage 2,73:1 puis 1,19:1, le texte gravé sort du cadre |
| `.ch-so-carre` | 520 × 520 | slide carrée 1254² | ratio bon, texte gravé en doublon du HTML voisin |
| Onglet Livraison du Massif | 582 × 488 | `chatelier-massif-12-carton.png` | « Expédié de France, reçu en 2 à 7 jours. » coupé net |
| Onglet Matières du Massif | 582 × 488 | `chatelier-detail-sisal.jpg` 700² | source trop petite, ratio carré étiré en 1,19:1 |
| Onglet Infos du Massif | 582 × 400 `contain` | `chatelier-hero-produit.jpg` 805 × 1000 | l'arbre montré n'est pas celui vendu (4 plateaux, pas de bulles) |
| Bande Maison du Massif | 4 × 282 × 300 | 4 jpg de 644 à 805 px | 4 ratios différents dans 4 fentes identiques |

## 2. Le principe

**Une image dédiée par emplacement. Plus jamais une slide de galerie recadrée.** Le carrousel reste intact et garde ses 10 à 12 slides.

## 3. Découplage : le métachamp `src`

`ch-fiche-socle.liquid` gagne un repli, il n'en perd pas :

```liquid
{% if b.src != blank %}
  {% assign im_url = b.src %}
{% else %}
  {% assign im = imgs[b.image] %}
  {% assign im_url = im | image_url: width: 2400 %}
{% endif %}
```

`fiche.bandes[].src` (URL de fichier Shopify) et `fiche.bandes[].alt` sont optionnels. Une fiche non migrée continue de servir sa slide de galerie. Migration produit par produit, zéro régression, aucune URL CDN existante cassée puisque tous les fichiers sont neufs.

Les images vont dans **Files**, jamais dans `product.media` : y verser un fichier le ferait apparaître dans le carrousel.

## 4. Trois gabarits, pas trente

| Gabarit | Source | Sert | Zone sûre |
|---|---|---|---|
| **Bandeau** | 2400 × 880 | `.ch-so-large` | carré central 880 × 880 : c'est tout ce que le mobile garde |
| **Carré** | 1200 × 1200 | `.ch-so-carre`, vignettes des offerts | plein cadre |
| **Duo** | 1400 × 1176 | onglets du Massif, bande Maison | carré central 1176 × 1176 |

Le bandeau perd 64 % de sa largeur en mobile. Tout sujet posé hors du carré central disparaît sur téléphone : c'est la contrainte la plus dure de cette spec.

## 5. Ce que chaque image montre

Le sujet se lit dans le `kicker` et le `titre` de la bande, jamais ailleurs. Une image ne raconte rien que le HTML d'à côté ne dise déjà.

**Mutualisation par famille**, décidée le 02/09 : la scène appartient au produit, la macro appartient à la famille.

| Mutualisé | Slots | Fichiers |
|---|---|---|
| Matières des arbres : sisal naturel + peluche (A1, A2) | 2 | 1 |
| Matières des arbres : sisal beige + peluche grise (A4, A5) | 2 | 1 |
| « Avant de percer » (M1, M2, mur complet) | 3 | 1 |
| Tout le reste | 59 | 59 |

**66 emplacements servis par 62 fichiers**, plus les 8 vignettes des offerts (§ 7). Soit **70 fichiers** au total.

Le compte des 66 : 60 bandes de socle (20 fiches × 3) et 6 emplacements du Massif retenus au § 6.

## 6. Le Massif, cas à part

`sections/ch-fiche.liquid` est hors générateur. Ses 7 emplacements prennent 6 fichiers neufs au gabarit Duo :

1. onglet Matières : le sisal griffé, macro, sans texte
2. onglet Livraison : le carton ouvert, **sans la ligne gravée**
3. bande Maison ×4 : salon, sisal, bouclette, niche, tous au même ratio

**L'onglet Infos reste hors périmètre.** Les cotes y sont des surcouches HTML positionnées en absolu autour de l'image : changer le ratio déplace les étiquettes. C'est un couple image + HTML, il se refait d'un bloc, pas dans cette passe. À instruire à part, avec le fait que l'arbre affiché n'est pas celui vendu.

## 7. Le bloc des offerts

`ch-fiche.liquid` lignes 107 et 115 posent deux SVG génériques (un carré divisé, un livre) pour « Sangle de fixation murale » et « Guide Les 7 premiers jours ». `ch-fiche-produit.liquid` fait pareil sur les 20 autres fiches, à partir de la liste `fiche.offerts`.

Le relevé du 02/09 donne les clés réellement rendues, et elles sont huit :

| Clé | Fiches | Ce que montre la vignette |
|---|---|---|
| `guide` | 20 | le livret imprimé, posé à plat |
| `jouet` | 8 | la souris en peluche à l'herbe à chat |
| `visserie` | 7 | le sachet de vis et de clés, ouvert |
| `chevilles` | 7 | les chevilles murales, en tas |
| `sangle` | 1 (Massif, en dur) | la sangle à cliquet, enroulée |
| `tenons` | 1 | deux tenons de bois clair |
| `boucle` | 1 | la boucle de corde de sisal |
| `deux-planches` | 1 | les deux planches empilées |

Huit vignettes carrées 1200², servies à 18 px en desktop et 56 px en mobile, arrondi 8 px.

> [!note] Fausse alerte du 02/09, corrigée le 03/09
> J'avais annoncé que `ch-fiche-produit.liquid` n'avait pas de `{% when 'deux-planches' %}` et que la fiche des planches annonçait un carton amputé. **C'est faux.** Le `when` existe, aux lignes 126 et 357. Mon relevé cherchait `when '[a-z_]*'`, motif qui exclut le trait d'union. La ligne s'est toujours affichée.

## 8. Production

Régénération complète sur ChatGPT, **toujours avec une image de référence** : le text2img pur rend du visible IA. Une conversation par famille, l'univers reste celui du catalogue : un seul chat, une seule pièce, une seule lumière.

Vagues, dans cet ordre, chacune poussée en ligne dès qu'elle est prête :

| Vague | Famille | Emplacements | Fichiers |
|---|---|---|---|
| 1 | arbres (6 fiches) | 18 | 16 |
| 2 | griffoirs et muraux (7 fiches) | 21 | 20 |
| 3 | bundles (4 fiches) | 12 | 11 |
| 4 | herbe, jouet, poteau, Massif, offerts | 15 | 23 |
| | **total** | **66** | **70** |

La vague 4 produit plus de fichiers que d'emplacements : les 8 vignettes des offerts n'occupent aucune bande.

Le rythme réel est de 3 à 12 minutes par image, quota d'environ 90 par jour. 70 fichiers, c'est **deux jours de production** au mieux, étalés sur plusieurs sessions. Aucune vague ne dépend de la précédente.

Le quota ChatGPT Plus tourne autour de 90 générations par jour et la limite arrive déguisée en texte normal, pas en erreur. Une vague qui bute sur le quota s'arrête proprement et reprend le lendemain : rien d'autre ne dépend d'elle.

## 9. Optimisation

- export **WebP q82** aux dimensions du gabarit, PNG interdit sur ces images
- noms de fichiers parlants : `ch-<sku>-<bande>.webp`, fini les `1_212d3591`
- `width` et `height` posés sur chaque `<img>`, contre le CLS
- `loading="lazy"` sur toutes les images de section : aucune n'est au-dessus de la ligne de flottaison, le socle commence sous la buybox
- `alt` écrit par emplacement, jamais le titre du produit recopié
- `image_url: width:` calé sur le gabarit, pas laissé à 1040 quand la fente en demande 2400

## 10. Gate

Une vague n'est validée que si les six passent :

1. **HALAL** : aucun texte gravé, aucun chiffre, aucun délai, aucun avis dans le pixel. Zéro visage d'homme non consenti, aucune femme.
2. **Vérité produit** : l'objet montré est celui vendu, dans sa finition vendue.
3. **Découplage** : `verif_fiche.py` échoue si une bande sert encore `product.media` sur une fiche migrée.
4. **Géométrie** : le sujet tient dans la zone sûre, vérifié par capture CDP en 390 px et en 1440 px.
5. **Poids** : aucun fichier de section au-dessus de 250 Ko.
6. **Accessibilité** : aucun `alt` vide, aucun `alt` dupliqué sur une même fiche.

## 11. Hors périmètre, consigné

Deux slides de galerie du Massif violent le gate HALAL et restent en ligne. Raji les traite à part, décision du 02/09.

- `chatelier-massif-04-avis.png`, slide 4 : « 4,7/5 sur 82 avis » et « Mes chats l'ont direct adopté. » gravés. Les avis avaient été purgés du HTML le 29/08, pas du pixel.
- `chatelier-massif-12-carton.png`, slide 12 : « Expédié de France, reçu en 2 à 7 jours. » gravé, alors que la record card acte qu'aucun délai n'est constaté.

La version onglet du carton est remplacée par cette spec. La version galerie reste telle quelle.

Autres écarts relevés le 02/09, non traités ici :

- `chatelier-hero-produit.jpg` montre un autre arbre que Le Massif vendu.
- `assets/chat-m3-hamac/05-cotes.png` grave « Cotes publiées par le fournisseur. Elles seront remplacées par nos mesures. », un aveu banni, et écrit « Les cotes. » sans accent.

Racine des champs consommés : [[BRIEF NICHE]] § 7 pour la direction artistique.
