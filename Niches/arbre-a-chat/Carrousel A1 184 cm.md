---
type: livrable
title: Carrousel produit, A1 184 cm (CHAT-A1-184)
niche: arbre-a-chat
statut: 10 slides générées le 2026-08-30, gate passé
updated: 2026-08-30
tags: [ecom, carrousel, images, arbre-a-chat]
---

# 🖼️ Carrousel A1, arbre 184 cm

> 10 slides, carré 1254 × 1254, grammaire « arbres » de la spec des carrousels.
> Verrou produit : `refs/chat-a1-184/produit/` (8 photos Amazon, **variante beige** `B0CQXKH5ZH`).
> Verrou vivant : `refs/vivants/`. Décor et typo : les quatre verrous du 29/08.

## Les 10 slides

| # | Idée unique | Texte gravé | Source de la valeur |
|---|---|---|---|
| 01 | le produit seul, pour le flux Shopping | **aucun texte** | — |
| 02 | il tient la hauteur sans manger le salon | Il monte, le salon reste à vous. | angle BRIEF |
| 03 | ce dont il est fait, macro | Panneau de particules, peluche. | fiche fournisseur |
| 04 | il ne bouge pas, base au sol | 10 kg une fois monté. | fiche fournisseur |
| 05 | la hauteur, deux repères dans la pièce | 184 cm, huit niveaux. | fiche fournisseur |
| 06 | les deux niches, chat dedans | Deux niches fermées. | fiche fournisseur |
| 07 | le chat griffe un poteau, macro sisal | Sept poteaux en sisal naturel. | fiche fournisseur |
| 08 | les pièces à plat, montage | Tout arrive à plat, à monter. | fiche fournisseur |
| 09 | synthèse quatre coins | 184 cm · 8 niveaux · 7 poteaux sisal · 10 kg | fiche fournisseur |
| 10 | le carton reçu | Livraison offerte en France. | réglage boutique |

## Ce qui ne se publie pas sur ce produit

- **La charge supportée** et le **diamètre des poteaux** : non publiés par le fabricant, non mesurés.
- **Le délai** : non constaté. Aucune slide ne l'annonce, la fiche non plus.
- **Le prix barré** : jamais dans l'image.

> [!warning] Contradiction de cotes à trancher
> La fiche Shopify dit **184 cm et 53 × 43 au sol** (tableau AliExpress). Le jumeau Amazon `B0CQXKH5ZH`
> dit **182 cm et 55 × 45**. Les deux sources décrivent le même objet. Tant que ce n'est pas mesuré,
> **seule la hauteur de 184 cm est gravée** (c'est la valeur déjà publique sur la fiche) et
> **les cotes au sol ne figurent sur aucune slide**.


## Production, 2026-08-30

Les 10 slides sont dans `assets/chat-a1-184/`, carré 1254 × 1254, un seul chat ChatGPT
(`chatgpt.com/c/6a945ac7-0714-83eb-87cc-f52da4482148`).

| Fichier | Slide | Texte gravé |
|---|---|---|
| `01-packshot.png` | packshot nu, fond #FDFBF7 | aucun |
| `02-salon.png` | le salon reste habitable, chat sur plateau haut | Il monte, le salon reste à vous. |
| `03-matiere.png` | macro peluche et sisal | Panneau de particules, peluche. |
| `04-stabilite.png` | vue basse sur la base | 10 kg une fois monté. |
| `05-hauteur.png` | plan large, porte et canapé en repères | 184 cm, huit niveaux. |
| `06-niche.png` | le chat dans la niche haute | Deux niches fermées. |
| `07-sisal.png` | le chat griffe un poteau | Sept poteaux en sisal naturel. |
| `08-pieces.png` | pièces à plat, vue du dessus | Tout arrive à plat, à monter. |
| `09-synthese.png` | quatre coins sur fond uni | Sisal naturel · 184 cm · 10 kg · 8 niveaux |
| `10-carton.png` | carton kraft neutre dans l'entrée | Livraison offerte en France. |

### Contrôles passés

- `md5 -q assets/chat-a1-184/*.png | sort | uniq -d` : aucun doublon.
- Les 10 fichiers ouverts un par un : chacun montre ce que son nom annonce.
- Halal : aucun humain dans les 10 images, aucune femme, aucun logo, aucune marque concurrente,
  aucune fausse urgence, aucun prix barré. Toute valeur gravée vient de la galerie fournisseur ou
  d'un réglage boutique. Les cotes au sol restent absentes, la contradiction 53 × 43 contre 55 × 45
  n'est toujours pas tranchée.

### Le piège qui a mordu

La slide 08 a été générée deux fois. La première reprenait **deux bols transparents en acrylique**
et un plan de montage montrant un autre arbre : le moteur avait recopié des éléments du Massif joint
en référence de mise en page. Correction : dire explicitement ce qui n'existe PAS sur le produit
(« aucun bol transparent, aucune capsule en acrylique, aucun élément en bois verni ») et joindre la
photo fournisseur plutôt que la slide maison. Même précaution reprise sur la slide 09, sans rechute.

**Règle à retenir** : une slide maison jointe en référence de mise en page apporte aussi la
géométrie de SON produit. Sur une famille où deux produits diffèrent, la référence se double d'une
liste d'exclusions.
