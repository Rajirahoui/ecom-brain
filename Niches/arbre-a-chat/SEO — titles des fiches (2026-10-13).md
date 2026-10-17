---
type: livrable
niche: arbre-a-chat
etape: 7a
date: 2026-10-13
outil_reference: ubersuggest
locId: 2250
tags: [ecom, seo, title, fiches-produit, arbre-a-chat]
---

# SEO : titles des fiches (2026-10-13)

> GO de Raji le 13/10 : réécrire le `seo.title` des fiches **ACTIVE**, rien d'autre. Handle, titre affiché, description, prix et fiches DRAFT intacts.
> Origine : la méthode chezneko (un produit = une requête d'attribut), consignée dans `SEO — teardown concurrents et trous de collection (2026-10-13).md`, section chezneko.

## Ce qui a été fait

- **24 fiches sur 27 ACTIVE** ont un nouveau `seo.title`, écrit par `productUpdate(product:{id, seo:{title, description}})`, une fiche à la fois.
- La description est renvoyée avec chaque title (valeur relue juste avant) : un update `seo:{title}` seul remet la meta description à null, constaté le 13/10 sur les collections. Relecture : 27 sur 27 conformes, descriptions identiques au snapshot, titres produit et handles inchangés.
- Snapshot d'avant écriture : `build-theme/snapshot-seo-titles-2026-10-13.json` (seo.title et seo.description des 27 fiches ACTIVE).
- Volumes : Ubersuggest FR, locId 2250, sans accents. Relevés du 13/10 sauf mention « carte », qui renvoie au relevé du 03/09 de `SEO — Carte mots-clés.md`. 30 rapports consommés.

## Comment le `<title>` est composé

Relevé sur deux pages servies avant écriture : Shopify rend `seo.title` puis ` – Chateliers` (13 caractères). Le nom de marque n'est donc jamais ajouté dans le champ. Les titles font 48 à 60 caractères, soit 61 à 73 une fois rendus : quand Google tronque, il coupe le suffixe de marque, jamais la requête, qui est en tête.

## Règles appliquées

- Une requête par fiche, jamais deux fiches sur la même.
- Aucune fiche sur la principale d'une collection : `arbre a chat` et `arbre a chat bois` (arbres-a-chat), `griffoir chat` et `griffoir chat mural` (griffoirs), `arbre a chat mural` (arbres-muraux), `arbre a chat plafond` et `arbre a chat sol plafond` (arbre-a-chat-sol-plafond), `piece detachee arbre a chat` (pieces-de-rechange), `herbe a chat` (accessoires).
- Aucune fiche sur la requête d'un guide en ligne : `arbre a chat design`, `arbre a chat solide`, `arbre a chat maine coon` restent aux articles.
- Gate vérité : chaque attribut sort d'un métachamp `specs` ou `fiche`, ou de la description publiée. Ni « bois massif », ni XXL, ni géant, ni maine coon, ni solide, ni prix, ni promo.
- Zéro tiret cadratin ou demi-cadratin, zéro astérisque, zéro barre verticale.

## Le tableau

| Handle | Ancien title | Nouveau title | Requête visée | Volume · SD | Attribut et source |
|---|---|---|---|---|---|
| `le-massif` | « Le Massif : arbre à chat, 144 à 180 cm » | **Arbre à chat 180 cm réglable dès 144 cm, Le Massif** | `arbre a chat 180 cm` | 110 · SD 19 | `specs.dimensions_grille` : hauteur réglable de 144 à 180 cm, sangle fournie à 180. « bois massif » non repris (retiré le 17/09) |
| `arbre-a-chat-184-cm-7-poteaux-sisal-2-condos-hamac` | « Arbre à chat 184 cm : 7 poteaux sisal, 2 niches » | **Arbre à chat avec hamac, 184 cm et 2 niches fermées** | `arbre a chat avec hamac` | 320 · SD 17 (carte § 10) | titre produit et `specs.nb_chats` : hamac, deux niches fermées, 184 cm annoncés |
| `arbre-a-chat-170-cm-multi-niveaux` | « Arbre à chat 170 cm multi-niveaux, sisal » | **Arbre à chat 170 cm sur plusieurs niveaux, poteaux sisal** | `arbre a chat 170 cm` | 50 · SD 36 (+ `1m70` 90) | `specs.dimensions_grille` 170 cm annoncés, `specs.matiere` poteaux habillés de sisal ; `sisal arbre a chat` (carte § 10) reste dans le title |
| `arbre-a-chat-du-sol-au-plafond-5-niveaux` | (vide, rendait « Arbre à chat du sol au plafond, 5 niveaux ») | **Arbre à chat colonne 5 niveaux, réglable sans percer** | `arbre a chat colonne` | 210 · SD 18 | `specs.dimensions_grille` : la colonne se cale entre le sol et le plafond ; description : se démonte sans percer, cinq niveaux |
| `arbre-a-chat-compact-2-configurations` | (vide, rendait « Petit arbre à chat compact, 2 configurations ») | **Petit arbre à chat compact, niche fermée et 2 montages** | `petit arbre a chat` | 1 600 · SD 25 (carte § 10) | `specs.dimensions` 71,8 cm de haut, niche 34 × 27 × 30 cm ; description : deux configurations |
| `arbre-a-chat-multi-niveaux-double-niche` | « Arbre à chat pour 2 chats  » | **Arbre à chat pour 2 chats, double niche et perchoir** | `arbre a chat pour 2 chats` | 170 · SD 14 (carte § 10) | description : la niche loge deux dormeurs, perchoir supérieur |
| `arbre-a-chat-nid-ferme-entree-de-gamme` | « Arbre à chat avec nid fermé, premier prix » | **Arbre à chat pour chaton, nid fermé en feutre et bois** | `arbre a chat chaton` | 140 · SD 18 (carte § 10) | `specs.nb_chats` un chaton ; `specs.matiere` feutre épais et bois |
| `griffoir-vertical-42-cm-base-stable` | « Griffoir vertical 42 cm, base large et stable » | **Griffoir vertical pour chat 42 cm, sisal et base de 30 cm** | `griffoir chat vertical` | 110 · SD 10 (carte § 10) | `specs.dimensions` 42 cm, base ronde de 30 cm ; poteau et base en sisal |
| `griffoir-mural-sisal-forme-feuille` | (vide, rendait « Griffoir mural chat en sisal, forme feuille ») | **Griffoir original pour chat, feuille en sisal à fixer au mur** | `griffoir chat original` | 110 · SD 14 | description : forme feuille, sisal naturel, fixation murale ; carte § 9.1 attribue cette requête aux fiches feuille et souris |
| `griffoir-mural-sisal-forme-souris` | (vide, rendait « Griffoir mural chat en sisal, forme souris ») | **Griffoir design pour chat, souris en sisal à fixer au mur** | `griffoir chat design` | 590 · SD 13 | description : forme souris, sisal, se fixe au mur, « ressemble à un objet » ; requête secondaire (H2) de la collection, pas sa principale |
| `planche-murale-sisal-lot-de-2` | « Planches murales en sisal pour chat, lot de 2 » | **Planche griffoir pour chat en sisal, 2 à fixer au mur** | `planche griffoir chat` | 50 · SD 44 | description : deux planches en sisal à fixer au mur |
| `parcours-mural-3-elements` | « Parcours mural pour chat en bois, 3 éléments » | **Pont suspendu pour chat, échelle, cachette et lit mural** | `pont suspendu chat` | 110 · SD 18 | description : pont suspendu, échelle, maison de cachette fermée, lit mural |
| `parcours-mural-5-elements` | « Parcours mural pour chat en pin massif » | **Parcours mural pour chat en pin massif, avec maisonnette** | `parcours mural chat` | 1 300 · SD 12 (carte § 10) | description : pin massif annoncé par le fabricant, maisonnette fermée |
| `hamac-mural` | « Hamac mural pour chat, près de la fenêtre » | **Hamac mural pour chat, à visser au mur sans ventouse** | `hamac chat mural` | 320 · SD 17 (carte § 9.1) | description : se visse au mur, pas de ventouse ; touche aussi `hamac chat fenetre sans ventouse` (90) |
| `herbe-a-chat-sechee` | « Herbe à chat séchée pour griffoir et arbre » | **Herbe à chat séchée en sachet, à saupoudrer sur griffoir** | `herbe a chat sachet` | 140 · SD 13 (carte § 10) ; `herbe a chat sechee` 70 | description : herbe séchée en sachet, à saupoudrer sur un griffoir |
| `jouet-a-macher-a-lherbe-a-chat` | (vide, rendait « Jouet à mâcher à l'herbe à chat ») | **Jouet à l'herbe à chat, peluche tête de chat sonore** | `jouet herbe a chat` | 260 · SD 12 | description : peluche en forme de tête de chat garnie d'herbe à chat, émet un son quand le chat la mord |
| `poteau-sisal-de-rechange` | « Poteau sisal de rechange pour arbre à chat » | **Poteau pour arbre à chat en sisal écru, 10 à 50 cm** | `poteau arbre a chat` | 720 · SD 16 (carte : `poteau pour arbre a chat` 880) | `specs.dimensions` longueurs 10 à 50 cm ; `fiche.couleur_nom` Écru, corde de sisal |
| `arbre-a-chat-sol-plafond-252-cm-vert` | (vide, rendait « Arbre à chat sol-plafond 252 cm, colonne verte et hamac ») | **Arbre à chat vert sol-plafond 252 cm, avec hamac** | `arbre a chat vert` | 260 · SD 19 | `specs.matiere` poteaux en peluche verte, sisal teinté vert ; `fiche.couleur_nom` Vert ; hauteur jusqu'à 252 cm |
| `arbre-a-chat-sol-plafond-256-cm-beige` | (vide, rendait « Arbre à chat sol-plafond 256 cm, beige et hamac ») | **Arbre à chat beige sol-plafond, réglable jusqu'à 256 cm** | `arbre a chat beige` | 1 300 · SD 19 | `fiche.couleur_nom` Beige, peluche crème et panneau clair ; `specs.dimensions_grille` 237 à 256 cm. `arbre a chat sol plafond beige` relevé à 0 |
| `arbre-a-chat-sol-plafond-252-cm-brun` | (vide, rendait « Arbre à chat sol-plafond 252 cm, brun et champignons ») | **Arbre à chat marron sol-plafond 252 cm, champignons** | `arbre a chat marron` | 260 · SD 19 (+ `champignon` 90) | `specs.matiere` poteaux en peluche brune ; titre produit : champignons ; hauteur jusqu'à 252 cm |
| `griffoir-cactus-chat-83-cm-base-verte` | « Griffoir cactus 83 cm pour chat, base verte » | **Griffoir cactus pour chat 83 cm, trois troncs, base verte** | `griffoir cactus` | 140 · SD 17 (+ `griffoir chat cactus` 110) | `specs.dimensions` troncs de 83, 58 et 33 cm ; `fiche.couleur_nom` Base verte |
| `griffoir-cactus-chat-83-cm-base-jute` | « Griffoir cactus 83 cm pour chat, base jute » | **Grand griffoir pour chat, cactus de 83 cm sur base jute** | `grand griffoir chat` | 140 · SD 15 | `specs.dimensions` grand tronc de 83 cm, base de 40 cm ; `fiche.couleur_nom` Base jute |
| `ensemble-mural-chat-5-pieces-bois-clair` | « Ensemble mural chat 5 pièces, bois clair » | **Étagères murales pour chat, bois clair, ensemble 5 pièces** | `etagere murale chat` | 390 · SD 19 | `specs.dimensions` plateformes, perchoir, escalier à fixer au mur ; `specs.matieres` contreplaqué clair |
| `ensemble-mural-chat-5-pieces-noir` | « Ensemble mural chat 5 pièces, bois foncé et noir » | **Arbre à chat noir et bois foncé, ensemble mural 5 pièces** | `arbre a chat noir` | 480 · SD 17 | `fiche.couleur_nom` Noir ; `specs.matieres` poteau sisal teinté noir, équerres noires, panneaux brun foncé : d'où « noir et bois foncé » |

## Fiches laissées telles quelles

| Handle | Title conservé | Raison |
|---|---|---|
| `poteau-sisal-de-rechange-vert` | « Poteau sisal vert de rechange pour arbre à chat » | variante de couleur du poteau : aucune requête colorée ne porte de volume, et la seule requête du produit (`poteau arbre a chat`, 720) est prise par la fiche écrue. Le title actuel est déjà vrai et distinct |
| `poteau-sisal-de-rechange-brun` | « Poteau sisal brun de rechange pour arbre à chat » | même raison |
| `poteau-jute-de-rechange` | « Poteau de rechange en jute pour arbre à chat » | même raison ; `corde jute chat` relevé à 0, `poteau de rechange arbre a chat` 50 et SD 36 ne justifie pas de déplacer un title exact |

## Écarts avec la carte mots-clés, et pourquoi

- **Griffoirs muraux feuille et souris.** La carte § 1 arbitrait `griffoir mural chat` (720) sur la souris. La consigne du 13/10 rend `griffoir chat mural` à la collection griffoirs, dont le title le porte déjà. La feuille prend `griffoir chat original` (110, déjà attribué aux deux fiches au § 9.1), la souris `griffoir chat design` (590, secondaire de la collection, pas sa principale).
- **Le Massif.** La carte § 10 lui donnait `arbre a chat bois massif` : l'allégation a été retirée le 17/09, elle ne revient pas. Il prend `arbre a chat 180 cm` (110), que le § 9.1 lui attribuait déjà.
- **170 cm.** Le § 10 visait `sisal arbre a chat` (170, SD 11). La fiche prend la hauteur, sa vraie distinction, et garde « sisal » dans le title.
- **Sol-plafond 5 niveaux.** `arbre a chat du sol au plafond` est trop proche de la principale de la nouvelle collection : la fiche passe sur `arbre a chat colonne` (210, transactionnelle).
- **Les trois sol-plafond colorés.** Les variantes `sol plafond + couleur` sont à 0 (`arbre a chat sol plafond beige` relevé ce jour). Chaque fiche prend la requête de couleur seule : beige 1 300, vert 260, marron 260.

## Points à surveiller

- `etagere murale chat` (ensemble bois clair) est aussi le cœur du candidat n°2 du teardown (collection étagères et perchoirs). Si cette collection s'ouvre, la fiche lui rend la requête.
- `arbre a chat noir` et `arbre a chat vert` sont lus « Informational » par Ubersuggest. SERP non relevée : à regarder dans GSC à quatre semaines.
- `planche griffoir chat` ne fait que 50 recherches : rien de mieux n'était libre et vrai.
- `build-theme/seo_meta.json` porte encore les anciens titles produit. Ne pas relancer `build_seo_meta.py` sur les produits sans le mettre à jour : il bornait le title rendu à 50-60 caractères et refuserait de toute façon les nouveaux.

## Retour arrière

Depuis `Niches/arbre-a-chat/build-theme/` :

```bash
python3 restaurer_seo_titles.py            # essai a blanc : liste les 24 fiches a restaurer
python3 restaurer_seo_titles.py --ecrire   # remet chaque seo.title du snapshot, relit
```

Le script renvoie toujours la description du snapshot avec le title. Pour les 8 fiches dont le title était vide avant la passe, il supprime le métachamp `global.title_tag` (une chaîne vide serait refusée), et Shopify revient au titre produit. Essai à blanc passé le 13/10 : 24 fiches listées, rien écrit.

## Vérification

- API : 27 fiches relues après écriture, 27 conformes (title attendu, description identique au snapshot, titre produit et handle inchangés, statut ACTIVE).
- Pages servies, `<title>` relu le 13/10 :
  - `/products/arbre-a-chat-sol-plafond-256-cm-beige` : « Arbre à chat beige sol-plafond, réglable jusqu'à 256 cm – Chateliers »
  - `/products/parcours-mural-5-elements` : « Parcours mural pour chat en pin massif, avec maisonnette – Chateliers »
  - `/products/griffoir-mural-sisal-forme-souris` : « Griffoir design pour chat, souris en sisal à fixer au mur – Chateliers »
