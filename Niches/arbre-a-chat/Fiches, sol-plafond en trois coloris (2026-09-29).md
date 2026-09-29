---
type: livrable
title: Fiches, les trois sol-plafond terminées et corrigées
niche: arbre-a-chat
statut: EN LIGNE et terminées le 2026-09-30 (textes, avis, pastilles, bandes, slides corrigées)
updated: 2026-09-30
tags: [ecom, fiche, sol-plafond, coloris, avis, arbre-a-chat]
---

# Fiches, les trois sol-plafond (beige, vert, brun)

Demande de Raji du 2026-09-29 : finir le bas de page des fiches qui n'avaient ni bandes, ni
avis. Les trois sol-plafond étaient en ligne depuis le 25/09 avec leur galerie et leur
description seulement. En les finissant, deux fausses descriptions sont apparues, corrigées
le jour même.

| | Beige | Vert | Brun |
|---|---|---|---|
| Handle | `arbre-a-chat-sol-plafond-256-cm-beige` | `arbre-a-chat-sol-plafond-252-cm-vert` | `arbre-a-chat-sol-plafond-252-cm-brun` |
| Ancien handle (301) | inchangé | `...-256-cm-vert` | `...-256-cm-brun` |
| Modèle fabricant | `AMT0296BG` | `AMT0249GN` | `AMT0249BN` |
| Hauteur sous plafond | 237 à 256 cm | 230 à 252 cm (court : 190 à 210) | 230 à 252 cm (court : 190 à 210) |
| Base | 48 × 40 cm | 40 × 44 cm | 40 × 44 cm |
| Pastille | Beige `#E6DAC2` | Vert `#7C9A52` | Brun `#7B4A2A` |

## Ce qui était faux, et comment on l'a su

> [!danger] Vert et brun annonçaient les cotes du beige
> Les trois coloris sont vendus sous une seule annonce AliExpress (`1005009936581189`), et le
> seul visuel de cotes relevé le 22/09 était celui du beige. Il avait été copié dans les trois
> dossiers de référence. Or les annonces Amazon FR du fabricant portent les codes modèle exacts :
> `AMT0249GN` (vert, ASIN `B0F18R8SYF`) et `AMT0249BN` (brun, ASIN `B0F31XW17P`) sont un autre
> châssis, **230 à 252 cm** sur base 40 × 44. Le beige (`AMT0296BG`, ASIN `B0DRY1KWTR`) fait
> bien 237 à 256 cm.
>
> Conséquence concrète évitée : un client à 254 cm sous plafond achetait un vert qui ne se cale
> pas. Visuels archivés : `refs/chat-a7-palmier/produit/fabricant-cotes-AMT0249GN.jpg`,
> `refs/chat-a9-champignon/produit/fabricant-cotes-AMT0249BN.jpg`.

> [!danger] « Du sisal sur toute la hauteur », sur les trois
> Les packshots montrent autre chose. Beige : deux poteaux en sisal naturel, les deux grands
> poteaux en peluche crème. Vert : poteaux en peluche verte, **tronçons de sisal teinté vert**
> (le fabricant l'annonce « sisal 100 % naturel »), plateaux en peluche sable. Brun : poteaux en
> peluche brune, tronçons de sisal naturel, plateaux vert sauge, quatre pièces rouges.

Corrigé en ligne le 29/09 : titres (vert et brun passent à 252 cm), handles avec redirection
301 posée par Shopify (`redirectNewHandle`), descriptions, description SEO, grille
Caractéristiques. Contrôle sur les pages servies : zéro « 237 » sur vert et brun, les « 256 »
restants sont un hash et les liens vers la fiche beige.

### Les slides fausses

Relecture des trente slides : cinq disaient faux, une sixième en disait trop.

| Slide | Défaut | Correction |
|---|---|---|
| vert 03 | corde écrue sur planche nue, alors qu'elle est verte et le plateau en peluche | régénérée en entier, « Du sisal teinté vert. » |
| vert 05, brun 05 | gravé « 237 à 256 cm » | retouchée, « 230 à 252 cm, du sol au plafond. » |
| vert 09, brun 09 | synthèse « 237 à 256 cm » | rendue par code, 230 à 252 cm, « Sisal teinté vert » sur le vert |
| brun 03 | « Poteaux gainés de sisal. » sur un arbre à tronçons de sisal | retouchée, « Des tronçons de sisal naturel. » |

Décision de Raji : refaire d'abord, remplacer ensuite (la galerie reste en l'état pendant la
production). Remplacées le 30/09 à leur place, galeries relues dans l'ordre. Deux accidents en
route : la première retouche « brun 03 sans texte » a rendu une autre image (l'arbre entier avec
des chatons), refaite ; et le premier remplacement avait fait glisser l'ordre des galeries,
parce que les positions étaient calculées avant le détachement des anciennes slides. Corrigé
dans `medias_solplafond.py` (`ordonner()`, qui relit l'ordre). La consigne de la slide 03 imposait « corde NATURELLE, planche en bois » aux trois
coloris : le rendu du 25/09 avait obéi à la consigne, pas au produit. La consigne est
désormais propre à chaque coloris (`SCENE_PAR_COLORIS` dans `build-theme/carrousel_solplafond.py`).

## Ce qui a été ajouté

- **Bénéfices** : cinq lignes par fiche, la cinquième étant « Un canapé neuf ? 249 € minimum »
  comme sur tout le catalogue (source IKEA dans `fiche.source_prix`).
- **Pastilles** : beige, vert, brun sous « LE COLORIS », sur les trois fiches.
- **Avis** : même bloc sur les trois, décision de Raji. Voir plus bas.
- **Bandes** : cinq par fiche, trois angles distincts pour ne pas se cannibaliser.
  - Beige, il se fond : « Contre un mur blanc, on ne voit plus que le chat. »
  - Vert, il assume : « Vert sauge contre un mur blanc, c'est lui qui fait la couleur. »
  - Brun, il dit ce qu'il est : sa FAQ répond « Le brun est vraiment brun ? » par non, et le
    montre (plateaux vert sauge, quatre pièces rouges).
  - Les images de bande sont les slides validées **sans leur phrase** (décision du 27/09), et
    le packshot pour la bande des cotes.

## Les avis

Relevé du 29/09 sur l'annonce fournisseur : **5,0 sur 42 notes** (41 à cinq étoiles, une à
quatre), 14 avis écrits. Six cartes, reprises mot pour mot. Huit écartés, jamais coupés :

| Avis | Raison |
|---|---|
| PL, 02/04 | réserves (matière qui se détache, arbre plus court qu'annoncé) et livraison vers la Pologne |
| FR, 13/02 | « merci pour le super prix » : c'est le prix fournisseur, pas nos 179 € |
| FR, 22/04 | réserve sur les étiquettes de numérotation |
| IT, 29/05 | réserve sur la longueur des supports de plafond |
| ES, 01/04 | livraison vers l'Espagne, hors de notre marché |
| UA, 09/04 | « il vacille un peu » et renvoi à la photo |
| PL, 07/03 | traduction incompréhensible (« le manteau ») |
| FR, 10/03 | un emoji seul |

Photos : 21 relevées, six servies. Trois cartes portent la photo de leur propre auteur. Écartées :
un enfant dans le cadre, une tête et un bras de personne, une jambe, un carton ouvert, quatre
sous 300 px utiles. La photo du brun (a06) montrait au fond des affiches à personnages dessinés,
dont une silhouette possiblement féminine : **recadrée** sur le chat et le plateau, 855 × 1140,
les affiches hors cadre. `a11` rend 540 px utiles pour 560 demandés : gardée, c'est la photo de
l'auteur de sa carte.

## Outillage

| Script | Rôle |
|---|---|
| `build-theme/solplafond_contenu.json` | la copy des trois fiches, source unique |
| `build-theme/fiches_solplafond.py` | `--sauvegarder`, `--textes`, `--sections`, `--croisement`, `--restaurer` |
| `build-theme/avis_solplafond.py` | relevé, sélection, recadrage, pose des avis |
| `build-theme/bandes_solplafond.py` | dérive et téléverse les neuf images de bande |
| `build-theme/carrousel_solplafond.py` | `--vert03`, `--retouches`, `--syntheses-v2` |
| `build-theme/medias_solplafond.py` | `--remplacer` : échange une slide à sa place dans la galerie |

Tests hors réseau : `test_fiches_solplafond.py`, `test_ecriture_solplafond.py`,
`test_avis_solplafond.py`, `test_carrousel_solplafond.py`, `test_bandes_solplafond.py`.
Sauvegarde d'avant passe : `build-theme/backup-solplafond-fiches-2026-09-29/`.

## Vérifié le 30/09

- Pages servies (thème en ligne `200453063039`) : cinq bandes, trois images de bande en 200,
  six cartes d'avis, cinq bénéfices, pastilles, galerie dans l'ordre sur les trois fiches.
- Vert et brun : zéro « 237 », zéro « 48 × », zéro « sur toute la hauteur », texte et alts.
- Anciennes URL vert et brun : 301 vers les nouvelles.
- Capture mobile 390 px des trois fiches : aucun débordement horizontal, rendu conforme.
- 54 tests hors réseau, zéro échec.

## Reste ouvert

- **Le prix.** 179 € (vert, brun) et 190 € (beige), quand le fabricant vend les mêmes 107 € et
  140 € sur Amazon FR (`sourcing.plafond_public`). Aucune bande ne compare un prix, mais l'écart
  est là. À trancher par Raji.
