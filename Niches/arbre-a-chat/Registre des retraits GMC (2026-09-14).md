---
type: livrable
niche: "Arbre à chat"
date: 2026-09-14
cerveau: INTENTION
tags: [ecom, gmc, arbre-a-chat, conformite, registre, reversible]
---

# Registre des retraits GMC du 14/09

> **À quoi ça sert.** Tout ce qui a été retiré du store pour passer Merchant Center, avec la chaîne **exacte** d'avant et celle d'après, et l'endroit précis. Demandé par Raji le 14/09 : « garde en mémoire tout ce qu'on retire pour les remettre plus facilement ».
> **Comment remettre.** `build-theme/gmc_restaurer.py`, en dry-run par défaut, avec `--parcours-seul` (6 occurrences), `--matiere` (13) ou `--retour` (2), puis `--ecrire`.
> **Une chose ne se restaure PAS par script : l'origine dans le thème.** Quatre retraits différents ont produit la même chaîne « Préparé à la commande », donc l'inverse est ambigu et un motif général abîmerait les occurrences légitimes. Le script refuse et renvoie aux sauvegardes. Pour un retour fidèle, repousser `backup-theme-2026-09-14/`, en sachant que `ch-fiche.liquid` a subi trois passes : la sauvegarde la plus ancienne ramène aussi « bois massif » et la référence AMT0279BG.
> Les suppressions de configuration (marché, zones, méthode de livraison) se recréent à la main, § 6.
> **Sauvegardes complètes** : `build-theme/backup-pages-2026-09-14/`, `backup-theme-2026-09-14/`, `backup-fiches-2026-09-14/`, `backup-bois-massif-2026-09-14/`, `backup-residus-2026-09-14/`.
> **Pourquoi c'est parti** : `Niches/arbre-a-chat/Audit GMC — 2026-09-14`.

## 1. L'origine annoncée, 33 occurrences

Motif : un seul produit sur vingt portait un entrepôt France documenté. Sur les dix neuf autres, la mention était fausse.

| Avant | Après | Où | Nb |
|---|---|---|---|
| `Expédié de France, livré en 2 à 9 jours*` | `Préparé à la commande, livré en 4 à 20 jours ouvrés` | `sections/ch-panier.liquid` | 1 |
| `Expédié de France, satisfait ou remboursé 30 jours` | `Préparé à la commande, satisfait ou remboursé 30 jours` | `sections/ch-accueil.liquid` | 2 |
| `Livraison offerte, expédié de France` | `Livraison offerte, préparé à la commande` | `ch-header.liquid`, `snippets/ch-mega-panneau.liquid` | 2 |
| `Expédié de France, à la commande` | `Préparé à la commande` | `sections/ch-fiche.liquid` | 1 |
| `Expédié de France` | `Préparé à la commande` | `ch-accueil.liquid` (4), `ch-header.liquid` (1) | 5 |
| `Préparé à la commande, puis expédié depuis la France.` | `Préparé à la commande.` | `ch-fiche.liquid` (4), `ch-fiche-produit.liquid` (2), `ch-aide.liquid` (2) | 8 |
| `Expédié depuis la France, préparé à la commande` | `Préparé à la commande` | `ch-fiche.liquid` (1), `ch-fiche-produit.liquid` (2) | 3 |
| `<h3>Expédié depuis la France, monté par vos soins</h3>` | `<h3>Préparé à la commande, monté par vos soins</h3>` | produit `parcours-mural-5-elements`, description | 1 |
| `Cet ensemble est expédié depuis la France.` | `Cet ensemble est préparé à la commande et part en un seul colis.` | même produit, description et métachamp `fiche.bandes` | 2 |
| `Expédié de France, un seul colis` | `Préparé à la commande, un seul colis` | même produit, métachamp `fiche.benefices` | 1 |
| `["Origine","expédié depuis la France"]` | `["Expédition","un seul colis, préparé à la commande"]` | même produit, métachamp `fiche.bandes` | 1 |
| `Un seul colis, expédié depuis la France, monté par vos soins.` | `Un seul colis, préparé à la commande, monté par vos soins.` | article `combien-de-m2-pour-un-chat-en-appartement` | 1 |

> [!important] Le seul retrait d'une mention qui était VRAIE
> Le **parcours mural 5 éléments** (5 occurrences ci dessus) était bien expédié de France : `Sourcing — tableau produits` donne un entrepôt France pour la référence `1005012961240617`. C'est le seul endroit du store où l'origine était sourcée. Elle est partie sur la consigne « remplacer partout » du 14/09. **Si un jour tu veux la remettre, c'est celle là et aucune autre.**

## 2. L'allégation de matière, 13 occurrences

Motif : la matière du Massif n'a jamais été relevée, et le produit de la même famille est en panneau de particules.

| Avant | Après | Où | Nb |
|---|---|---|---|
| `Le Massif · arbre à chat en bois massif` | `Le Massif · arbre à chat en bois` | titre du produit `le-massif` | 1 |
| `Le Massif, arbre à chat en bois massif` | `Le Massif, arbre à chat en bois` | `sections/ch-fiche.liquid`, H1 bureau et mobile | 2 |
| `Voir nos arbres à chat en bois massif` | `Voir nos arbres à chat en bois` | articles `arbre-a-chat-gifi`, `chat-qui-miaule-la-nuit`, `arbre-a-chat-lidl`, `arbre-a-chat-temu`, `arbre-a-chat-trixie`, `arbre-a-chat-petrebels`, `chat-et-sapin-de-noel` | 7 |
| `notre modèle en <strong>bois massif</strong>` | `notre modèle le plus lourd` | article `fabriquer-un-arbre-a-chat` | 1 |
| `arbre à chat en bois massif, dans un salon` | `arbre à chat en bois, dans un salon` | alt d'image, article `chat-court-partout-comme-un-fou` | 1 |
| `Arbre à chat en bois massif : la collection` | `Arbre à chat en bois : la collection` | **titre SEO** de la collection `arbres-a-chat` | 1 |

> [!warning] Deux occurrences de « bois massif » sont restées, exprès
> Le métachamp `fiche.bandes` de l'arbre 184 dit « la structure est en panneau de particules habillé de peluche, **pas en bois massif** » : démenti honnête, à ne jamais retirer. Et le guide `fabriquer-un-arbre-a-chat` conseille « prévoyez du bois massif ou du contreplaqué » à qui construit le sien : c'est un conseil, pas une description de produit vendu.
>
> **Pour remettre l'allégation un jour, il faut d'abord relever la matière réelle auprès du fournisseur.** Sans ce relevé, la remettre, c'est retomber sur le motif Misrepresentation.

## 3. Les références fournisseur, 5 occurrences

Motif : la marque du flux est Chateliers, la page nommait PAWZ Road. Et les identifiants mènent en une recherche au produit à 87 €.

| Avant | Après | Où |
|---|---|---|
| `Données : fiche fabricant PAWZ Road, jumeau Amazon FR B0CQXKC4FD, relevée le 28/08.` | `Données relevées sur la fiche technique du fournisseur le 28/08.` | arbre 184, métachamp `specs.matieres` |
| `Ces trois cotes viennent de la fiche fabricant PAWZ Road et de son jumeau vendu sur Amazon.` | `Ces trois cotes viennent de la fiche technique du fournisseur.` | arbre 184, métachamp `fiche.bandes` |
| `Données : fiche fournisseur AliExpress 1005008998367322, relevée le 30/08.` | `Données relevées sur la fiche technique du fournisseur le 30/08.` | arbre 170, métachamp `specs.matieres` |
| `Donnée relevée sur la fiche technique du fournisseur, réf. AMT0279BG.` | `Donnée relevée sur la fiche technique du fournisseur.` | `le-massif`, description |
| `Données : fiche technique fournisseur, réf. AMT0279BG.` | `Données : fiche technique fournisseur.` | `sections/ch-fiche.liquid`, 4 fois |

> Celles là **ne se remettent jamais**. Rien ne s'y gagne, et elles exposent le sourcing autant qu'elles contredisent la marque déclarée au flux.

## 4. La rétractation du pied de page, 2 occurrences

| Avant | Après | Où |
|---|---|---|
| `Rétractation 14 jours` | `Rétractation 30 jours` | `sections/ch-footer.liquid`, 2 fois |

Ce n'est pas un retrait mais une mise en cohérence : 14 jours est le minimum légal, et tout le reste du site annonce 30 jours. Le remettre à 14 recréerait la contradiction.

## 5. Les blocs de la page Livraison

**Avant**, sur `/pages/livraison` et `/policies/shipping-policy` :

```html
<p>Toutes les commandes sont préparées et expédiées dès que possible, et livrées <strong>sous 30 jours au plus</strong> à compter de votre paiement.</p>
<p>Chateliers livre dans les pays suivants : France métropolitaine.</p>
<p>Délai maximum de livraison : <strong>30 jours</strong> à compter du paiement.<br>Le délai réel de votre commande vous est confirmé par e-mail au moment de l'expédition, avec son numéro de suivi.</p>
```

**Après** :

```html
<p>Chateliers livre dans les pays suivants : France métropolitaine.</p>
<p>Votre commande passe par deux temps, et les deux sont comptés :</p>
<p><strong>Préparation</strong> : 1 à 3 jours ouvrés.<br><strong>Acheminement</strong> : 3 à 17 jours ouvrés.<br><strong>Total</strong> : 4 à 20 jours ouvrés à compter de votre paiement.</p>
<p>Le délai réel de votre commande vous est confirmé par e-mail au moment de l'expédition, avec son numéro de suivi.</p>
```

Et pour les frais :

| Avant | Après |
|---|---|
| `La livraison standard est offerte en France métropolitaine, quel que soit le montant de la commande. Une option « Express » à 10,99 € TTC figure à l'étape de paiement.` | `La livraison est offerte en France métropolitaine, quel que soit le montant de la commande. Aucune autre option de livraison n'est proposée.` |

Le bloc d'avant **ne se remet pas** : le total nu sans décomposition est le motif de blocage n° 1 du § 3 du pilote. Ce qui se remplacera, ce sont les **nombres**, dès qu'une commande réelle sera reçue.

## 6. Les suppressions de configuration, à recréer à la main

Elles ne sont pas du texte, aucun script ne les rejoue.

| Supprimé | Ce que c'était | Pour remettre |
|---|---|---|
| Marché **Francophone** | FR, BE, LU, CH, actif | Paramètres → Marchés → créer un marché avec ces quatre pays. **Et d'abord** écrire les frais réels sur la page Livraison et les cartes produit, sinon la livraison offerte redevient fantôme. |
| Zone **UE (Union Européenne)** | 26 pays, `Standard International` à 22,00 € | Paramètres → Expédition → ajouter la zone et le tarif |
| Zone **International** | 14 pays, `Standard International` à 29,00 € | idem, à 29,00 € |
| Méthode **Express** | 10,99 €, zone France, transit annoncé 1 à 2 jours | Paramètres → Expédition → zone France → ajouter un tarif. **Ne pas remettre le transit 1 à 2 jours** tant que le délai n'est pas constaté. |

## 7. Le noindex levé

`snippets/ch-schema.liquid` : les deux listes sont passées de `'livraison'` et `'shipping-policy'` à vides. À remettre seulement si les délais redevenaient incomplets.

```liquid
{%- assign incompletes = 'livraison' | split: ',' -%}
{%- assign pol_incompletes = 'shipping-policy' | split: ',' -%}
```

---

## 8. Les trois promesses intenables, 60 occurrences

Remontées par la sweep du 14/09, **vérifiées une par une contre l'Admin API avant écriture** : les agents de vérification de la sweep avaient tous échoué sur la limite de session, donc leurs trouvailles étaient brutes.

### 8.1 Le jouet annoncé offert, 30 occurrences

**Ce qui est constaté.** Aucune des quatre remises automatiques actives ne contient `jouet-a-macher-a-lherbe-a-chat`. `CH-REMISE-ARBRES` donne un griffoir vertical, `CH-REMISE-GRIFFOIRS` un griffoir mural, `CH-REMISE-MURAUX` un hamac, `CH-REMISE-PIECES` de l'herbe séchée. Le client voyait `OFFERT`, payait, et ne recevait rien.

| Avant | Après | Où |
|---|---|---|
| `"jouet"` dans la liste | liste sans `"jouet"` | métachamp `fiche.offerts` de **20 produits** (12 ACTIVE, 8 DRAFT) |
| `"offerts":[...,"jouet"]` | tableau sans `"jouet"` | métachamp `fiche.paliers` de **13 paliers** sur 12 produits ACTIVE |
| `"kicker":"Offert","titre":"Il part dans le carton de toute formule complète, sans rien demander"` | `"kicker":"Le prix","titre":"Quatre euros quatre-vingt-dix, à ajouter à la commande si vous le voulez"` | fiche du jouet, `fiche.bandes` |
| `["Il est offert, vraiment ?","Oui, avec toute formule complète du catalogue. Il apparaît dans la liste du carton sur chaque fiche concernée. Commandé seul, il est facturé 4,90 €."]` | `["Il se commande seul ?","Oui. Il coûte 4,90 € et s'ajoute à n'importe quelle commande, seul ou avec un arbre."]` | fiche du jouet, FAQ |
| `"alt":"Le jouet souris pose dans le carton d'un arbre, avant fermeture"` | `"alt":"Le jouet souris, posé à côté du carton d'un arbre"` | fiche du jouet |

> **Pour le remettre**, il ne suffit pas de remettre le mot. Il faut **créer une remise automatique** qui donne réellement `jouet-a-macher-a-lherbe-a-chat` à 100 %, puis vérifier sur un panier réel. Le contrôle 14 du harnais refuse l'un sans l'autre.
> L'image `ch-j1-offert.webp` montre encore le jouet dans un carton avant fermeture. Elle n'a pas été remplacée : à refaire si la promesse ne revient pas.

### 8.2 Le guide et le jouet annoncés dans le carton, 15 occurrences

**Ce qui est constaté.** La page Livraison dit : « votre arbre est commandé auprès de notre fabricant partenaire au moment de votre achat, puis expédié directement ». Le vendeur ne touche jamais le colis, il ne peut donc rien y glisser.

| Avant | Après | Où |
|---|---|---|
| `Toutes les pièces à plat, la visserie et la notice, le guide et le jouet à mâcher.` | `Toutes les pièces à plat, la visserie et la notice.` | `fiche.bandes`, FAQ carton de **12 produits** |
| `Tous les modules, les tenons et la notice, le guide et le jouet à mâcher.` | `Tous les modules, les tenons et la notice.` | `bundle-salon-nid-ferme` |
| `Lisible en ligne, envoyé avec chaque arbre` | `Lisible en ligne, dès la commande` | `sections/ch-header.liquid` |
| `GUIDE OFFERT, LIVRÉ AVEC CHAQUE ARBRE` | `GUIDE OFFERT, À LIRE EN LIGNE` | `sections/ch-guide7.liquid` |

> Le **guide n'est pas retiré** : il existe et il est lisible en ligne. Seul le mot « livré » était faux. « Chaque arbre = le guide des 7 premiers jours offert » reste, c'est vrai.

### 8.3 La charge et le diamètre annoncés sur chaque fiche, 11 occurrences

**Ce qui est constaté.** Zéro arbre sur sept ne publie de charge. Le diamètre n'existe que sur les 4 poteaux de rechange et 1 griffoir. Et **deux fiches disent le contraire mot pour mot** : « La charge supportée n'est pas publiée par le fabricant et nous ne l'annoncerons pas » (hamac mural), « Le fabricant ne publie ni l'empreinte au sol, ni la charge admissible du hamac » (sol au plafond). La promesse se contredisait elle-même sur le même site.

| Avant | Après | Où |
|---|---|---|
| `Hauteur, charge et diamètre des poteaux en clair` | `Les cotes constatées, en clair` | `ch-accueil.liquid` ×2 |
| `Chaque fiche publie la hauteur, la charge et le diamètre des poteaux.` | `Chaque fiche publie les cotes constatées, et dit lesquelles manquent.` | `ch-collection.liquid` ×2 |
| `Chaque fiche CHATELIERS publie la hauteur, la charge et le diamètre des poteaux.` | `Chaque fiche CHATELIERS publie les cotes constatées, et dit lesquelles manquent.` | `ch-guide.liquid` ×2 |
| `Hauteur totale, empreinte au sol, diamètre des poteaux et charge par plateau, en clair sur chaque fiche.` | `Les cotes constatées, en clair sur chaque fiche.` | `ch-histoire.liquid` ×2 |
| `Cotes publiées : hauteur, empreinte, diamètre` | `Les cotes constatées, publiées` | `ch-header.liquid`, `ch-mega-panneau.liquid` |

> **Pour remettre la promesse d'origine**, il faut d'abord **relever la charge par plateau et le diamètre des poteaux auprès du fournisseur**, puis les publier sur les sept arbres. Le relevé est ouvert depuis le 02/09 et n'a jamais été fait.
> Non touché, parce que vrai : `Des guides qui répondent en chiffres : charge par plateau, diamètre des poteaux, hauteur utile` dans `ch-conseils-cartes.liquid`. Ça parle des **guides du blog**, qui traitent bien ces deux chiffres, pas des fiches.

**Script** : `build-theme/gmc_promesses.py`, sauvegardes dans `backup-promesses-2026-09-14/`. **Contrôles qui les gardent** : 13 (promesses intenables) et 14 (rien d'annoncé offert sans être donné) de `verif_gmc.py`.

## 9. Les images de poteau coloré, 3 retraits

**Ce qui est constaté.** Les fiches vert, brun et jute servaient le **même fichier** que la fiche écrue pour `02-cinq-minutes` : même sha256, 1 436 999 octets, mesuré le 14/09. Il montre deux panneaux, « Le poteau usé se dévisse » et « Le neuf prend sa place », et **les deux poteaux sont en sisal naturel beige**. Sur la fiche verte, « le neuf » était donc écru, alors que la même page dit « Le sisal vert ne se cache pas. Là où la corde écrue disparaît… ».

| Geste | Où |
|---|---|
| Image `02-cinq-minutes` détachée de la fiche | `poteau-sisal-de-rechange-vert`, `-brun`, `poteau-jute-de-rechange` (8 images → 7) |

**Le fichier n'est pas supprimé** : il reste sur `poteau-sisal-de-rechange`, la fiche écrue, où il est vrai.

**Trois choses n'ont pas été touchées, et c'est délibéré.** `02a-use`, partagé aussi, montre le **vieux** poteau qu'on dévisse : remplacer un poteau usé écru par un neuf vert est exactement le geste décrit. `03-insert`, partagé aussi, montre l'insert métallique, identique quelle que soit la couleur de la corde. Et `01-packshot`, `02b-neuf`, `04-sisal`, `06-chat` étaient **déjà propres à chaque couleur**, empreintes distinctes vérifiées : la fiche verte garde donc un « neuf » réellement vert.

**Pour remettre** : rattacher le média à la fiche, ou mieux, générer une version par couleur. `gmc_poteaux_couleur.py` porte le constat et les identifiants.

## 10. Le thème GMC minimal et l'audit de cohérence, 14/09 au soir

Motif : Raji veut un thème sans bundles ni offres pour passer la revue Merchant Center, qu'il publie lui même. Thème `GMC minimal 2026-09-14`, id `200017871231`, copie du live `199887847807` prise à 20:49. Le live n'a pas été touché. Spec `docs/superpowers/specs/2026-09-14-theme-gmc-minimal-design.md`, plan `docs/superpowers/plans/2026-09-14-theme-gmc-minimal.md`.

### 10.1 Retiré du thème GMC seulement (8 fichiers)

| Avant | Après | Où | Nb |
|---|---|---|---|
| `<div data-ch-bloc="formules">…</div>` (bloc formules) | supprimé | `ch-fiche-produit.liquid`, `ch-fiche.liquid` | 2 + 2 |
| case « Ajouter l'herbe à chat séchée » (bump) | supprimé | `ch-fiche-produit.liquid`, `ch-fiche.liquid` | 2 + 2 |
| bandeau image « Chaque arbre = le guide des 7 premiers jours offert » | supprimé | `ch-header.liquid` (tiroir panier) | 1 |
| « Le guide des 7 premiers jours, offert avec chaque arbre » | supprimé | `ch-panier.liquid` | 1 |
| `GUIDE OFFERT AVEC CHAQUE ARBRE`, `GUIDE OFFERT, À LIRE EN LIGNE` | `GUIDE À LIRE EN LIGNE` | `ch-guide7.liquid` | 2 |
| « dès qu'il est constaté sur une commande réelle » | supprimé (le délai est publié depuis le 14/09 midi) | `ch-fiche-produit` (4), `ch-fiche` (5), `ch-aide` (2) | 11 |
| « En stock, livraison offerte » | « Disponible, livraison offerte » | `ch-fiche-produit` (2), `ch-fiche` (2) | 4 |
| « Expédition · depuis la France » | « Expédition · préparée à la commande » | `ch-fiche.liquid` (specs du Massif) | 2 |
| bloc « LE COMPARATIF · Où Chateliers gagne » (chiffres concurrents sans source) | supprimé | `ch-fiche.liquid`, desktop et mobile | 2 |
| « Les remises sont automatiques » + « la remise s'applique au panier… » | « Aucun code, aucune remise cachée » + « Le prix affiché est le prix payé, le même pour tout le monde. Aucun code à chercher, aucune condition. » | `ch-histoire.liquid` | 2 + 2 |
| « Du bois véritable » | « La matière dite en clair » (l'arbre 184 est en panneau de particules) | `ch-accueil.liquid` | 4 |

Originaux : `build-theme/backup-gmc-2026-09-14/sections__*.liquid` (état d'avant le retrait des formules) et `coherence__sections__*.liquid` (état d'avant l'audit). Scripts rejouables sur une copie fraîche : `gmc_minimal.py --theme <id> --ecrire` puis `gmc_coherence.py --theme <id> --ecrire`.

### 10.2 Corrigé dans les données de la boutique (vaut pour les deux thèmes)

Ces phrases étaient déjà fausses sur le live : aucune remise ne donne le jouet depuis le 14/09 midi, les bundles sont en DRAFT, le vendeur ne touche jamais le colis, aucune fiche n'affiche de délai.

| Avant | Après | Où |
|---|---|---|
| « Offert avec toute formule complète » (4 champs) | « Vendu à l'unité, 4,90 € », « S'ajoute à n'importe quelle commande » | `jouet-a-macher-a-lherbe-a-chat` : description, `seo.description`, `fiche.benefices`, `fiche.bandes` |
| « les deux existent d'ailleurs en pack sur la boutique » et variantes | clause supprimée | descriptions de `arbre-a-chat-170-cm-multi-niveaux`, `griffoir-vertical-42-cm-base-stable`, `planche-murale-sisal-lot-de-2`, `parcours-mural-3-elements`, `parcours-mural-5-elements` |
| « et le lot des deux existe à 71,90 € » | clause supprimée | `fiche.bandes` de `griffoir-mural-sisal-forme-feuille`, `-souris` |
| « Le guide « Les 7 premiers jours » part dans le carton » | « …, à lire en ligne, est là » | `fiche.bandes` de l'arbre 184, du 170, du sol au plafond |
| « délai d'expédition indiqué sur la fiche Produit… délai moyen… » | « délai publié sur la page Livraison, préparation puis acheminement, en jours ouvrés » | page `cgv` et policy `TERMS_OF_SERVICE` (identiques) |
| « …et sur la fiche de chaque produit » | supprimé | page `cgv`, policy, page `cgu`, corps de `questions-frequentes` |
| « numéro de tracking au bout de 72 heures » | « numéro de suivi au plus tard 3 jours ouvrés après votre commande » | page `cgu` |
| « quatorze (14) jours pour changer d'avis » (corps non affiché) | « quatorze jours de rétractation légale, étendus à trente jours » | corps de `questions-frequentes` |
| ancien texte de confidentialité (9 618 caractères) | copie mot pour mot de la policy Shopify `PRIVACY_POLICY` | page `confidentialite` |

État d'avant : `build-theme/backup-gmc-2026-09-14/jouet-avant.json` et `coherence-donnees-avant.json`. Scripts : `gmc_jouet.py`, `coherence_donnees.py`.

### 10.3 Ce qui se passe à la publication, et comment revenir

- Raji publie le thème dans l'admin. `veilleur_bascule.py` (lancé le 14/09 à 22:22, 12 h) voit la bascule, lance `remises_gmc.py --desactiver` (les 4 `CH-REMISE-*` passent `INACTIVE`) et diffe ancien / nouveau : 8 fichiers attendus.
- Les sections locales `build-theme/sections/` restent la version complète. `push_sections.py` et `pousser_sections.py` refusent désormais formules et bump vers un thème nommé « GMC minimal » (`garde_gmc.py`, sauf `--forcer`).
- **Pour remettre** : republier `199887847807` (`publier_theme.py --publier 199887847807`), puis `remises_gmc.py --reactiver`, dans cet ordre. Les données de 10.2 ne se remettent pas : elles étaient fausses.
- Gardé exprès : « expédié depuis la Pologne » du parcours 3 éléments (entrepôt Pologne au tableau de sourcing), « Livraison offerte » (0 € France au checkout), « Retour 14 jours » dans les CGV (délai légal), « En stock » du filtre natif de `/collections/frontpage`.

### 10.4 Passe Merchant Center du 14/09 au soir, angle « ce qui fait refuser »

Contrôlé et conforme : pages de variantes (`?variant=` rend le prix de la variante dans le JSON-LD, le bouton et `name=id` ; canonical nue ; `lang="fr"`), un seul `Offer` par page avec `priceCurrency` EUR, `availability`, `itemCondition`, `hasMerchantReturnPolicy` 30 jours retour gratuit et `shippingDetails` 0 € FR, aucun `aggregateRating` ni `Review`, `mm-google-shopping.custom_product` / `condition` / `google_product_category` sur les 19, catégorie Shopify posée, titres sans majuscules ni mot promotionnel, 19 images principales = packshots propres sur fond neutre, `robots.txt` ouvert, `meta robots index`, aucune icône Klarna servie, canal Google & YouTube pas encore installé (le flux se branchera plus tard).

| Avant | Après | Où |
|---|---|---|
| image « Expédié de France, reçu en 2 à 7 jours » (texte incrusté, faux) | détachée du produit, fichier conservé | `le-massif` #12, `gid://shopify/MediaImage/72403078185343` |
| image « Offert dès qu'un arbre est au panier » (texte incrusté, faux) | détachée | `jouet-a-macher-a-lherbe-a-chat` #4, `MediaImage/72410059833727` |
| 5 images « Livraison offerte en France » (texte promotionnel incrusté) | détachées | arbres 184, 170, sol au plafond, compact, nid : #10 chacune, ids dans `backup-gmc-2026-09-14/images-detachees.json` |
| image principale du jouet : cinq coloris du fabricant | packshot du rose seul, 1254 × 1254, recadré depuis la même photo ; l'ancienne passe en position 4 | `jouet-a-macher-a-lherbe-a-chat`, `jouet_packshot.py`, état d'avant `jouet-medias-avant.json` |
| « Le duo existe en composition sur la boutique. » | supprimé | description de `griffoir-mural-sisal-forme-souris` |
| « les packs existent sur la boutique » | supprimé | description de `hamac-mural` |
| bouton du formulaire de contact « Submit » | « Envoyer » | thème GMC, `templates/page.contact.json` |

**Le Massif est écrit en dur** : ses douze visuels sont référencés par URL dans `sections/ch-fiche.liquid`, détacher le média du produit n'y change rien (vu par Raji sur la page en ligne à 23 h 40). `gmc_massif_carton.py` a retiré le visuel des deux galeries de la section sur le thème en ligne (bloc desktop, balise mobile, compteur « / 11 »), état d'avant dans `backup-gmc-2026-09-14/carton__sections__ch-fiche.liquid`. La seconde photo de carton, `ch-massif-carton.webp` (bande Matières), est la même scène sans texte : gardée.

**Pour rattacher une image** : `fileUpdate` avec `referencesToAdd: [productId]` sur le `MediaImage` noté, puis `productReorderMedia` pour la position. **Réserve connue** : une trentaine d'images secondaires portent des cotes ou une phrase incrustée (« 22,2 kg au sol », « Les cotes », « Où le poser »). Ce n'est pas du texte promotionnel, Google le tolère en général, mais une application de flux tierce (Simprosys) permettrait de n'envoyer que les positions 1 à 3 si des images étaient refusées.

### 10.5 Résidus du rapport GMC transmis par Raji, 14/09 tard

Un rapport externe listait des contradictions que les audits du soir n'avaient pas toutes attrapées (motifs trop étroits : « en pack » sans « les packs », « constaté » sans « délai réel est écrit »). Vérifié ligne à ligne sur l'aperçu GMC, puis corrigé.

| Avant | Après | Où |
|---|---|---|
| « La vis tient dans le bois, pas dans l'aggloméré » | « La matière et la fixation, dites en clair » | thème GMC, `ch-accueil.liquid` (2) |
| « Le poteau vissé dans l'aggloméré prend du jeu… la vis tient dans le bois, les pièces d'usure… » | « Un poteau qui prend du jeu… la matière et la fixation sont dites en clair sur chaque fiche, les pièces d'usure… » | thème GMC, `ch-accueil.liquid` (2) |
| « le délai réel est écrit sur la fiche avant que vous payiez » | « le délai, préparation puis acheminement, est publié sur la page Livraison avant que vous payiez » | thème GMC, `ch-histoire.liquid` (2) |
| « Ce qui entre à l'atelier » (Notre histoire dit « je n'ai pas d'atelier ») | « Ce qui entre au catalogue » | thème GMC, `ch-fiche.liquid`, bloc newsletter du Massif (2) |
| « structure bois, bouclette et sisal naturel » | « structure bois ou panneau, dite en clair sur chaque fiche, bouclette et sisal naturel » | description de la collection `arbres-a-chat` |
| méta-description « …ce que nous refusons d'annoncer comme délai tant que nous ne l'avons pas mesuré » | « …préparation puis acheminement, en jours ouvrés, livraison offerte en France métropolitaine, suivi par e-mail » | page `livraison`, `global.description_tag` |
| « pin massif » sans source | « en pin massif annoncé par le fabricant » dans « Ce que vous recevez » ; bénéfice « Maisonnette en pin, matière annoncée par le fabricant » | `parcours-mural-5-elements`, description et `fiche.benefices` |
| page Confidentialité = gabarit Liquid de la policy (`{{ phone }}`, `{% if %}` servis bruts, régression du soir) | HTML rendu de `/policies/privacy-policy`, extrait par équilibrage de balises, espace rétabli avant l'e-mail | page `confidentialite` |

Gardé, avec sa raison : « DU BOIS, PAS DU CARTON » sur l'accueil (kicker, vise le griffoir en carton ; choix de Raji du 14/09 au soir) ; sur la fiche du Massif « le poteau vissé dans l'aggloméré prend du jeu… ici la vis tient dans le bois » (vrai pour le Massif, structure bois) ; « 14 jours » des CGV (délai légal) ; la phrase de `ch-legal.liquid` « la même valeur figure sur la fiche produit, dans le panier » n'est servie sur aucune page (bloc mort avec le marqueur `[DELAI_TOTAL]`).

Le harnais `verif_gmc_theme.py` porte désormais une liste `INTERDITS_SITE` (constaté, carton, aggloméré, délai réel, refusons, atelier, pack, boutique, lot des deux, En stock, Expédition depuis la France, bois véritable, remises automatiques, fiche de chaque produit, 72 heures, GUIDE OFFERT, comparatif, Submit, Liquid brut, e-mail collé) contrôlée sur les 19 fiches et 11 pages : 100 contrôles verts sur l'aperçu GMC le 14/09 à 23 h 30. État d'avant : `backup-gmc-2026-09-14/coherence3__*` et `coherence-donnees-3-avant.json`.

### 10.6 Bascule faite, 14/09 à 23 h 23

Raji a publié `GMC minimal 2026-09-14` (`200017871231`) à 23 h 23. Le veilleur a vu la bascule à 23 h 24 et coupé les 4 remises `CH-REMISE-*` : Shopify les passe en statut `EXPIRED` avec `endsAt` à l'instant (il n'existe pas de statut INACTIVE, le script attendait le mauvais mot et s'est arrêté avant le diff, corrigé). Contrôles après bascule, sur le live : `verif_gmc_theme.py --live` 100/100, `verif_gmc.py` 15/15, diff ancien / nouveau = les 9 fichiers attendus, panier réel arbre 170 + griffoir vertical = 258,00 € pour 258,00 € et remise 0. `THEME_LIVE` de `pousser_sections.py` = `200017871231`. L'ancien `199887847807` reste UNPUBLISHED : retour arrière = le republier puis `remises_gmc.py --reactiver`.

### 10.7 Après la bascule, ce que Raji a encore vu, 14/09 vers minuit

| Avant | Après | Où |
|---|---|---|
| visuel « Expédié de France, reçu en 2 à 7 jours » toujours affiché sur le Massif : la fiche est écrite en dur, ses 12 images sont des URL dans le Liquid, le détachement du média n'y changeait rien | bloc desktop et balise mobile retirés, compteur « / 11 » | thème en ligne, `sections/ch-fiche.liquid` (`gmc_massif_carton.py`, sauvegarde `carton__sections__ch-fiche.liquid`) |
| tiroir panier : ligne « Guide « Les 7 premiers jours » 0,00 € · INCLUS AVEC CHAQUE ARBRE » sous les articles, construite en JS | bloc retiré | thème en ligne, `sections/ch-header.liquid` (`gmc_tiroir_guide.py`, sauvegarde `tiroir__sections__ch-header.liquid`) |

Balayage complet des 65 visuels codés en dur dans le thème et les 11 articles (planche contact) : aucun autre ne parle de livraison, d'origine ou de cadeau. Restent des textes de cotes ou d'affirmations sur le kit (« Tout est numéroté, rien ne manque », « Pièces numérotées, une seule clé », « 144 cm : il tient seul, 180 cm : sangle fournie ») sur le Massif, non vérifiés mais hors livraison. Fausse alerte : `chatelier-poteau-sisal.png` en 404 sous `/files/` n'est référencé que par `sections/ch-collection.liquid`, section morte jamais montée (cartes fantômes à 179 €, 249 €, 34,90 €, « fiche à venir ») ; l'image de la collection Griffoirs vit sous `/collections/` et répond 200. Chaînes ajoutées au harnais : « INCLUS AVEC CHAQUE ARBRE », `ch-off-guide`, `massif-12-carton`, « fiche à venir », « en sourcing ».

### 10.8 Go de Raji, 15/09 vers 0 h 15 : les affirmations sur le kit, et la section morte

| Avant | Après | Où |
|---|---|---|
| visuels du Massif « 144 cm : il tient seul. 180 cm : sangle fournie. », « Tout est numéroté, rien ne manque. », « Pièces numérotées, une seule clé. » (affirmations non constatées, gravées) | retirés des deux galeries de la section (compteur « / 8 ») et détachés du produit (11 médias vers 8) ; fichiers conservés | thème en ligne `sections/ch-fiche.liquid` et produit `le-massif` (`gmc_massif_kit.py`, sauvegardes `kit__sections__ch-fiche.liquid`, `massif-kit-medias.json`) |
| `sections/ch-collection.liquid`, section morte à cartes fantômes (179 €, 249 €, 34,90 €, « fiche à venir » ×10, image en 404), montée par aucun template | supprimée du thème en ligne et du dépôt | `gmc_section_morte.py`, sauvegarde `morte__sections__ch-collection.liquid` ; les 5 pages de collection répondent 200 avec leurs produits |

Le JSON-LD du Massif cite les quatre premières images du produit (packshot, bois, poids, bulle) : inchangé. Le Massif garde 8 visuels : packshot, « Du bois, pas du carton », « 22,2 kg au sol », la bulle, le salon, le sisal, la niche, la synthèse des cotes.


---

## 11. Merchant Center approuve, les formules reviennent — 17/09

Raji : « je crois qu'on a passé le GMC ». Vérifié par l'Admin API : **19 fiches ACTIVE, 27 variantes, toutes publiées sur le canal Google & YouTube, 27 approuvées, 0 limitée, 0 refusée**. Le canal est installé, le flux est passé. Seul avertissement restant côté Shopify : aucun compte Google Ads lié, ce qui ne concerne que les campagnes, pas la conformité.

### 11.1 Ce qu'on n'a pas fait, et pourquoi

Raji demandait d'abord à republier l'ancien thème `199887847807`, renommé « after gmc ». Refusé, mesuré avant de répondre : **onze fichiers** séparent ce thème du thème en ligne, et ces onze portent aussi tout le travail postérieur. Le republier aurait effacé en silence la passe de cohérence du 15/09 (38 écritures, 16 contradictions), la passe perf de la fiche Massif (CLS 0,957 → 0, page 3,2 → 2,6 Mo), les visuels à texte gravé retirés et la suppression de `ch-collection.liquid`. Il aurait aussi remis les phrases fausses du § 10.1, que le gate halal refuse indépendamment de Google : « constaté sur une commande réelle », « Expédition depuis la France », « Du bois véritable », le comparatif sans source.

Méthode retenue : **substitution ciblée sur une copie du thème en ligne**, et Raji publie lui-même.

### 11.2 Le jouet, décision du 17/09

Le jouet passe de 4,90 € à **9,90 €** (`jouet_990.py`, coût 1,92 €, marge ×5,15). Le prix vivait à six endroits, tous repris : variante, `descriptionHtml`, `seo.description`, `global.description_tag`, `fiche.bandes` (dont un titre écrit en toutes lettres, « Quatre euros quatre-vingt-dix »), et le palier « seul » de sa propre fiche.

Il redevient **offert sur les paliers pack** des douze familles éligibles (`jouet_paliers.py`, patch ciblé, jamais une régénération). Le bloc affiche son prix barré lu du catalogue, donc 9,90 €.

**Il n'y aura pas de remise « jouet offert ».** Le 13/09, cette règle partageait ses produits déclencheurs avec les quatre `CH-REMISE-*`, et Shopify ne consomme une ligne que pour une seule règle : éprouvé sur trois paniers réels, la règle de famille gagnait et le jouet repartait facturé. Le jouet part donc du stock, ajouté à la commande, à la main. **Condition de vérité de la promesse, et elle est opérationnelle, pas technique :** chaque commande contenant un arbre, un griffoir ou un mural doit partir avec un jouet.

### 11.3 Remis sur la copie « Formules 2026-09-17 » (`200172011903`)

| Quoi | Où | Comment |
|---|---|---|
| `<div data-ch-bloc="formules">` + appel du snippet, et le bump « Ajouter l'herbe à chat séchée » | `ch-fiche-produit.liquid` (desktop et mobile), `ch-fiche.liquid` (desktop et mobile) | `formules_retour.py`, fragments repris mot pour mot de `backup-gmc-2026-09-14/` |
| libellé du guide « Guide « Les 7 premiers jours » » → « …, en ligne » | `snippets/ch-formules.liquid` | le guide n'est pas dans le carton ; badge OFFERT gardé, décision de Raji |
| `data-ch-bloc="bump"` posé sur les deux labels du Massif | `ch-fiche.liquid` | `massif_bump_attr.py` : la fiche écrite en dur ne portait pas la convention |
| « Aucun code, aucune remise cachée » → « Les remises sont automatiques » et son paragraphe | `ch-histoire.liquid` (×2) | `histoire_remises.py` : les remises sont rallumées, nier la remise serait la faute |
| accents de dix libellés de paliers (« canape », « la ou le chat griffe deja », « le coin fenetre ») | métachamps `fiche.paliers` des 11 fiches **et** `paliers.py` | `paliers_accents.py`, signes seuls, aucun mot déplacé |

Le CSS `.ch-bump` et le JavaScript du bloc n'avaient jamais été retirés du thème : seul le HTML manquait.

Les quatre remises `CH-REMISE-*` sont repassées **ACTIVE** le 17/09 (`remises_gmc.py --reactiver`), pour que Raji puisse éprouver le panier sur l'aperçu. Panier réel arbre 170 + griffoir vertical : **228,50 €**, remise de 29,50 € portée par `CH-REMISE-ARBRES`, exactement le prix que le bloc annonce.

### 11.4 Les outils, et un trou de couverture trouvé en chemin

- `verif_gmc_theme.py --formules` : le harnais exigeait l'**absence** du bloc, il exige maintenant sa présence quand on le lui demande. Hors de la zone du bloc, tous les contrôles d'origine s'appliquent à l'identique.
- **Le marqueur « économi » ne matchait rien.** Le badge rend « Economie de 29,50 € », sans accent. Le contrôle censé détecter un bloc formules servi par erreur en mode GMC minimal n'aurait jamais rien vu. Motif rendu insensible à la casse et à l'accent.
- `interdits.py` : la liste des chaînes interdites devient une source unique, lue par le harnais **et** par le garde-fou de push. Les deux listes avaient vocation à diverger.
- **`garde_gmc.py` retourné.** Il refusait le bloc formules vers un thème nommé « GMC minimal ». Cette règle est morte. Ce qu'elle protégeait ne l'est pas : les sections locales de `build-theme/sections/` sont restées à leur état d'avant le 14/09 et portent encore cinq phrases fausses (`constaté sur une commande réelle`, `En stock, livraison`, `bois véritable`, `Où Chateliers gagne`, `GUIDE OFFERT`). Le garde refuse désormais ces chaînes vers **n'importe quel** thème. Six tests dans `test_garde_gmc.py`.
- Deux contrôles de prix, complémentaires. `verif_prix_formules.py` **(statique, Admin API seule)** rejoue les quatre règles telles que Shopify les déclare contre chaque palier : **16 paliers pack, 0 écart**, lançable à tout moment. `verif_panier_formules.py` **(vrais paniers)** est le contrôle qui manquait le 13/09, mais il exige que le storefront ne limite pas l'adresse.
- **Le seul panier ambigu du catalogue : feuille + souris.** Deux articles y sont remisables à la fois. Une première version du contrôle statique figeait le déclencheur sur la première ligne et annonçait un faux écart de 5 €. La règle réelle, déjà établie sur paniers réels le 13/09, est que Shopify remise **le moins cher** des éligibles en prenant une autre ligne comme déclencheur. Avec elle, les 16 paliers tombent juste.
- Vérifié aussi, sans toucher au storefront : les **composants de tous les paliers sont ACTIVE, publiés sur le canal boutique et disponibles** (un composant en brouillon casserait l'ajout au panier en silence).
- `test_verif_gmc_theme.py` portait une attente périmée : la phrase du Massif « vissé dans l'aggloméré », gardée le 14/09, a été interdite partout par l'audit du 15/09 (§ C). Test aligné sur la décision la plus récente.

### 11.5 Reste à faire

- **Raji publie** `Formules 2026-09-17` (`200172011903`) après aperçu. Retour arrière : republier `GMC minimal 2026-09-14` (`200017871231`), les remises peuvent rester actives.
- **Le jouet dans chaque colis éligible**, sinon la promesse du bloc tombe.
- **Le mapping DSERS**, jamais terminé depuis le 30/08 : sans lui aucune commande ne part chez le fournisseur.
- Poids à 0 kg sur 18 des 19 fiches ACTIVE, Klarna à couper, description de boutique encore en « Cotes du fabricant publiées. » (hors API).

---

## 12. La couche avis et confiance — 17/09

Décidée et maquettée avec Raji le 17/09 (maquette `https://claude.ai/artifact/1eJCf5qCoBCW7t2zmtGj91`, spec `docs/superpowers/specs/2026-09-17-avis-et-confiance-design.md`, plan `docs/superpowers/plans/2026-09-17-avis-et-confiance.md`). Montée sur le thème **`Avis 2026-09-17` (`200190951807`)**, copie du thème Formules publié par Raji à 13 h 47. **En attente de publication par Raji.**

### 12.1 La règle, en une phrase

Chaque compteur porte le mot **fournisseur** : « 6 554 avis fournisseur », « 361 avis fournisseur ». Sans lui, la page attribue à Chateliers les clients d'un autre vendeur. Raji a d'abord retiré la mention du héros et le paragraphe d'introduction de la section avis, puis choisi cette forme courte quand la conséquence lui a été montrée. Le mot n'est pas un ornement, il est la condition de l'affichage.

### 12.2 Les chiffres, relevés le 17/09 et non recopiés

| Produit | Note | Notes | Avis écrits |
|---|---|---|---|
| Jouet à mâcher | 4,9 | 3 766 | 683 |
| Herbe à chat | 4,9 | 1 125 | 202 |
| Arbre 184 | 4,9 | 798 | 269 |
| Arbre 170 | 4,9 | 361 | 360 |
| Sol au plafond | 4,9 | 159 | 53 |
| Nid fermé | 4,9 | 145 | 30 |
| Compact | 4,8 | 101 | 101 |
| Le Massif | 4,8 | 76 | 76 |
| Hamac mural | 4,3 | 23 | 23 |
| **Agrégat du héros** | **4,9** | **6 554** | |

Ne comptent pas : l'arbre double niche, en brouillon donc pas en vente ; les deux parcours et les quatre griffoirs muraux, **aucune note** chez le fournisseur ; les quatre poteaux de rechange, sans référence fournisseur relevée. Ces dix fiches n'affichent aucune étoile, ce qui est le comportement voulu.

**Le vault avait dérivé** : il portait 876 avis pour le 184 et 82 pour le Massif, relevés le 28/08 ; le 17/09 les vrais chiffres sont 798 et 76. Un relevé est une mesure, il se refait, il ne se recopie pas.

**Le jouet pèse 57 % de l'agrégat** à lui seul. Écrit ici pour que personne ne le redécouvre en croyant à une erreur. Raji a choisi de l'inclure : c'est un produit de la boutique.

### 12.3 Les photos d'acheteurs

206 photos candidates relevées, 71 téléchargées et **regardées une par une** sur neuf planches contact. **Quatre écartées** : trois montrent une femme à côté de l'arbre 184, une montre quelqu'un de dos sur le compact, sexe indéterminable et produit à peine visible. Les 67 autres sont gardées et téléversées, préfixe `ch-avis-`.

**Le cadre image a été relu en chemin.** La première passe écartait toute personne, y compris une main. L'amendement du 29/08 autorise les hommes, visage compris, et n'interdit que les femmes : sept photos de mains ont donc été remises. C'est Raji qui l'a signalé.

### 12.4 Les cinq visuels « Livraison offerte en France » reviennent

Détachés le 14/09 avant la revue Merchant Center (§ 10.4), rattachés le 17/09 aux arbres 184, 170, sol au plafond, compact et nid (`gmc_images_rattacher.py`, retour arrière par `--detacher`). Ils n'avaient jamais été retirés pour mensonge : la livraison **est** offerte en France. Ils l'avaient été parce que Google n'aime pas le texte promotionnel incrusté, et que les 27 offres n'étaient pas encore approuvées.

**Ne reviennent pas, et chacun pour sa raison** : le carton du Massif, « Expédié de France, reçu en 2 à 7 jours », faux sur les deux moitiés ; le visuel du jouet, « Offert dès qu'un arbre est au panier », qui promet plus que la mécanique ne donne puisque le jouet n'est offert que sur les paliers pack ; les trois visuels du kit du Massif, affirmations que personne n'a constatées.

⚠️ **À surveiller deux jours** : le canal Google & YouTube envoie toutes les images d'un produit. Si une de ces cinq fiches est refusée, relancer `gmc_images_rattacher.py --detacher`.

### 12.5 Ce qui a été construit

| Fichier | Rôle |
|---|---|
| `avis_source.py` + `test_avis_source.py` | Parseur de la réponse d'avis, 8 tests. Sépare le nombre de **notes** du nombre d'avis **écrits**, le piège qui avait trompé le relevé du vault |
| `avis_collecte.py` | Relève les 16 références, écrit `avis/releve-<date>.json`. Ne compte que les produits en vente |
| `avis_photos.py` | Télécharge, réduit, et fabrique une planche contact par produit pour la revue à l'œil |
| `avis_televerser.py` | Téléverse chez Shopify, attend le statut `READY` sans quoi l'url est vide |
| `avis_metachamps.py` | Pose `fiche.note`, `fiche.avis_n`, `fiche.avis`. Les avis français passent devant les traductions automatiques |
| `avis_agregat.py` | Pose l'agrégat en métachamp de **boutique**, le héros ne parlant d'aucun produit |
| `snippets/ch-etoiles.liquid` | Une ligne d'étoiles, trois variantes. **Ne rend rien sans note** |
| `snippets/ch-avis.liquid` | La section avis : note, ventilation complète négatifs compris, trois cartes |
| `verif_avis.py` | Six contrôles sur les pages servies, 67 verts |
| `gmc_images_rattacher.py` | Les cinq visuels de livraison, et leur retour arrière |

Emplacements touchés : `ch-accueil.liquid` (héros, 2 branches), `ch-carte-produit.liquid` (accueil), `ch-collection-generique.liquid` (collections, 2 branches), `ch-fiche-produit.liquid` et `ch-fiche.liquid` (ligne d'étoiles au dessus du titre et section avis, 2 branches chacune).

### 12.6 Deux pièges trouvés en chemin

- **La carte de l'accueil ne sert pas les collections.** `ch-carte-produit.liquid` n'est montée que par `ch-accueil.liquid` ; les cinq collections portent le suffixe `ch-collection` et montent `ch-collection-generique.liquid`, qui a son propre gabarit de carte. Vérifier le template avant de patcher un snippet partagé.
- **`pousser_sections.py` refuse de créer un fichier absent du thème** sans `--creer`. C'est voulu et c'est bien : un nom de fichier mal orthographié créerait un doublon muet.

### 12.7 Reste ouvert

- **Le Massif**, toujours : ses avis fournisseur parlent de contreplaqué quand sa fiche dit « DU BOIS, PAS DU CARTON ». Ses avis sont publiés en l'état, décision non prise.
- **La page « Comment nous collectons les avis »**, promise par un lien de la maquette d'origine, pas écrite : le lien n'est donc pas posé.
- **La bascule vers les avis clients** à la première commande livrée : elle change la source et le compteur, elle ne se fera pas toute seule.
- **Les dates par avis**, coupées par Raji, prêtes dans un bloc commenté de `ch-avis.liquid`.

---

## 13. Le positionnement « bois contre carton » est retiré — 17/09

Décision de Raji le 17/09, après que la couche avis a rendu la contradiction visible sur la page même du produit vedette. L'audit de cohérence du 15/09 l'avait relevée (§ C) sans la trancher.

### 13.1 Pourquoi

Le site opposait le bois au carton comme argument de vente, alors que son catalogue n'est pas tout en bois : l'arbre 184 est en panneau de particules, et sa propre fiche le dit. Le site désignait donc comme défaut ce qu'il vend.

**Et une raison plus lourde est apparue en chemin.** Un avis fournisseur du Massif, à cinq étoiles, écrit : « La description indique que c'est en bois, mais ce qu'ils ne vous disent pas, c'est que les poteaux sont des cubes de carton recouverts de tissu ou de corde, avec des inserts en plastique. » Si c'est exact, le kicker dénonçait ce que le produit vedette **est**. ⚠️ **À vérifier auprès du fournisseur ou à la commande test** : ce n'est plus une question de vocabulaire, c'est ce qui est vendu 249 €.

### 13.2 Ce qui a été retiré, et remplacé

| Avant | Après | Où | Nb |
|---|---|---|---|
| kicker « DU BOIS, PAS DU CARTON » | « SON POSTE POUR REGARDER DEHORS » | `ch-accueil.liquid`, desktop et mobile | 2 |
| « Des arbres à chat en bois, assez beaux » | « Des arbres à chat assez beaux » | `ch-accueil.liquid` | 2 |
| « Le Massif, arbre à chat en bois » | « Le Massif, arbre à chat » | `ch-fiche.liquid`, H1 et titre mobile | 2 |
| « Ici la vis tient dans le bois, la base est large et posée à plat. » | « Ici la base est large et posée à plat. » | `ch-fiche.liquid` | 2 |
| « Du bois, pas du carton. Et des chiffres, pas des adjectifs. » | « Des chiffres, pas des adjectifs. » | `ch-guide.liquid` | 2 |
| alt « Le Massif, arbre à chat en bois et sisal » | « Le Massif, arbre à chat » | `ch-guide7.liquid`, `ch-header.liquid` | 3 |
| titre produit « Le Massif · arbre à chat en bois » | « Le Massif · arbre à chat » | catalogue | 1 |
| SEO « Le Massif : arbre à chat en bois, 144 à 180 cm » | « Le Massif : arbre à chat, 144 à 180 cm » | `seo.title` et `global.title_tag` | 2 |
| « structure bois, poteaux gainés de sisal naturel » | « poteaux gainés de sisal naturel » | description et `seo.description` | 2 |
| « L'arbre à chat en bois qui se règle à votre pièce » | « L'arbre à chat qui se règle à votre pièce » | description, H2 | 1 |

Script `bois_retrait.py`, rejouable, qui refuse d'écrire sur le thème en ligne.

**Le kicker** vient des cinq propositions faites à Raji, toutes en mots du persona. Il a choisi « SON POSTE POUR REGARDER DEHORS », tiré de la journée type du BRIEF : le chat seul la journée, qui cherche un poste en hauteur pour scruter dehors par la fenêtre. C'est le seul des cinq qui parle du chat plutôt que du meuble, et il ne promet rien à prouver.

### 13.3 Ce qui n'a PAS été retiré, et c'est délibéré

Les mentions de matière qui sont des **faits** et non un positionnement : « structure en panneau de particules, pas en bois massif » sur le 184, qui est un aveu et doit le rester ; « bois clair » des parcours muraux ; « pin massif annoncé par le fabricant ». Retirer un fait vrai serait l'erreur symétrique de garder une revendication fausse.

### 13.4 Trois avis du Massif écartés du rendu

`avis_metachamps.py` porte une liste `ECARTES`, chaque motif avec sa raison écrite. Aucune raison n'est « il est négatif » : les trois sont à cinq étoiles. Deux décrivent la matière autrement que la fiche, un est la traduction d'un avis portant sur des **ciseaux**, donc un autre article. La ventilation continue de compter tous les avis, négatifs compris : écarter du rendu n'est pas effacer du décompte.

### 13.5 La description de boutique, contournée par le thème

**Elle n'est modifiable par aucune mutation de l'Admin API** : vérifié le 17/09 sur la liste complète des mutations, il n'existe que `shopLocale*`, `shopPolicyUpdate` et `shopResourceFeedbackCreate`. Elle portait « Des arbres à chat en bois et sisal naturel » et « Cotes du fabricant publiées », les deux retirées du reste du site.

Elle n'est pourtant qu'un **repli** dans `snippets/meta-tags.liquid`. Un métachamp de boutique `fiche.meta_defaut` passe donc devant elle (`meta_boutique.py`), et le site sert :

> Des arbres à chat, griffoirs, parcours muraux et pièces de rechange, pensés pour rester dans le salon. Chaque cote affichée porte sa source.

**Deux pièges dans cette manœuvre, tous deux vus en mesurant la page servie et non en lisant le code.**

1. **Un simple `default:` ne gagne jamais sur l'accueil.** Shopify recopie la description de boutique dans `page_description`, qui est donc non vide : le repli n'est jamais atteint. La règle correcte ne demande pas « la page a-t-elle une description », elle demande « cette description est-elle celle de la boutique », et ne remplace que dans ce cas.
2. **La balise `description` et l'`og:description` étaient construites séparément.** La première sortait de `page_description`, la seconde de `og_description` : après le premier correctif, la page servait deux textes différents dans deux balises voisines. Les deux sortent maintenant de la même variable.

Reste vrai : le champ de l'admin garde son ancien texte, sans effet sur les pages, et c'est lui que Shopify montre dans ses propres aperçus. À corriger à la main un jour, sans urgence.

### 13.6 Un trou de couverture du harnais, fermé au passage

La collection `arbres-a-chat` annonçait « structure bois ou panneau, **dite** en clair sur chaque fiche ». La liste des interdits ne connaissait que le pluriel, « dites en clair sur chaque fiche », banni le 15/09 : le singulier passait depuis deux jours. Texte remplacé par « structure bois ou panneau selon le modèle », et les deux formes sont désormais interdites. C'est le même motif qu'au § 10.5, des motifs trop étroits qui laissent filer une variante.

### 13.7 Contrôles

`verif_gmc_theme.py --theme 200190951807 --formules` : **101 verts, 0 échec**, avec treize nouvelles chaînes interdites dans `interdits.py`, dont les cinq du positionnement bois. Le garde-fou de push les refuse désormais vers n'importe quel thème.

**Piège d'outillage à retenir** : `grep -c` qui compte zéro sort en code 1 et coupe une chaîne `&&`. Deux patchs de `interdits.py` ont ainsi été silencieusement sautés, en affichant le succès des commandes suivantes. Ne jamais enchaîner une écriture derrière un `grep -c`.


---

## 14. La section avis remonte sur la fiche du Massif — 18/09

Demande de Raji : la section avis doit être **la première après la présentation du produit**, photos et formules comprises.

### 14.1 Elle l'était déjà sur dix-huit fiches, pas sur la dix-neuvième

Le gabarit `product.ch-produit.json` monte **deux sections** : `ch-fiche-produit`, qui porte la galerie, la colonne d'achat et les accordéons, puis `ch-fiche-socle`, qui porte les bandes de contenu. La section avis étant posée à la fin de la première, elle tombait déjà entre les deux. Rien à changer.

Le Massif est le seul produit sur `product.chatelier.json`, une section unique écrite en dur qui contient **aussi** ses bandes. La section avis, posée en fin de fichier, arrivait donc après tout. C'était la page de la capture de Raji.

### 14.2 Une question mal posée, corrigée avant d'exécuter

J'ai proposé à Raji de faire passer la section avis « devant Le reste de la gamme » sur les fiches génériques, en décrivant ce bloc comme une bande de page. Il a accepté. **C'était faux** : `ch-gamme` est la dernière ligne de la pile d'accordéons, à l'intérieur de la colonne d'achat. Y insérer un bloc pleine largeur aurait cassé la colonne. Corrigé avant d'écrire, et dit à Raji.

### 14.3 Ce qui a été fait

Le Massif duplique toute sa page en une branche `.ch-desk` et une branche `.ch-mob`, masquées l'une ou l'autre par une requête média. La section avis est donc insérée **deux fois**, une par branche, juste après les accordéons de caractéristiques et avant la bande « PENSÉ NIVEAU PAR NIVEAU ».

**Deux ancres distinctes, et ce n'est pas un détail** : un `id="avis"` répété dans le DOM ferait pointer le lien « 76 avis fournisseur » de la branche mobile vers le bloc de la branche desktop, qui est masqué. `ch-avis.liquid` et `ch-etoiles.liquid` acceptent donc un paramètre `ancre`, et la branche mobile utilise `avis-mob`. Vérifié sur la page servie : une occurrence de chaque id, un lien vers chacun.

Ordre rendu, identique sur les deux branches : galerie et colonne d'achat, accordéons, **LA PREUVE**, PENSÉ NIVEAU PAR NIVEAU, TOUT EST DANS LE DÉTAIL, questions fréquentes.

### 14.4 Deux pièges d'outillage

- **`pousser_sections.py` a refusé le push**, à juste titre : son instantané `.live/<id>/` datait d'avant les écritures directes de `bois_retrait.py` et `meta_boutique.py`, qui passent par `themeFilesUpsert` sans le mettre à jour. Le garde a donc vu une divergence réelle. Résolu en relisant le thème, en refaisant le patch dessus et en réalignant l'instantané. **Tout script qui écrit un fichier de thème hors de `pousser_sections.py` devrait réaligner l'instantané**, sinon le prochain push légitime est bloqué.
- **Le contrôle 6 de `verif_avis.py` échouait sur une page juste.** Il retirait l'espace fine insécable du compteur du héros, alors que le rendu sert une espace ordinaire depuis l'ajout du séparateur de milliers. Un contrôle qui échoue à tort est aussi grave qu'un contrôle qui passe à tort : il apprend à ignorer le rouge. Toutes les espaces sont désormais normalisées.

### 14.5 Contrôles

`verif_avis.py` : **67 verts, 0 échec**. `verif_gmc_theme.py --formules` : **101 verts, 0 échec**.


---

## 15. Les quatre poteaux entrent dans la couche avis, six fiches restent dehors — 18/09

### 15.1 Les poteaux de rechange

Raji a fourni la référence fournisseur qui manquait à la feuille DSERS : `1005006319086043`, **4,6 sur 62 notes**. Ses avis parlent bien d'un poteau de remplacement, « remplacement parfait pour mon griffoir », « la vis était incluse ». Les quatre couleurs sont des variantes de cette seule annonce.

**Treize fiches sur dix-neuf portent désormais leurs étoiles**, contre neuf la veille.

### 15.2 Trois défauts trouvés en posant ces quatre fiches

- **L'agrégat comptait quatre fois la même annonce.** Les quatre poteaux partagent un listing : ses 62 notes entraient quatre fois dans le total du héros, qui annonçait 6 802 au lieu de 6 616. L'agrégat compte maintenant les **annonces distinctes**, pas les fiches.
- **Le même avis sortait deux fois sur une fiche.** Sur le poteau vert, « Bonjour, bonjour, bonjour… » occupait deux des trois cartes : la source renvoie parfois un doublon. Dédoublonnage par texte normalisé dans `avis_source.py`, avec un test qui le prouve.
- **Les quatre fiches montraient les trois mêmes avis.** Quatre pages manifestement recopiées. La sélection tourne maintenant d'une fiche à l'autre quand plusieurs partagent une annonce : mêmes avis disponibles, ordre décalé, chacun toujours mot pour mot.

S'y ajoute un **plancher de longueur** de 45 caractères dans le classement. « C'est bon. » et « bon griffoir » ne valent pas une carte. C'est un plancher de longueur, pas un filtre de sentiment : l'avis à quatre étoiles « facile à installer, mais il vacille » passe devant un « super » de trois mots, et c'est voulu.

### 15.3 Les six fiches sans avis, et pourquoi la recherche a échoué

Griffoir vertical 42, griffoir feuille, griffoir souris, planche lot de 2, parcours 3 et parcours 5. Leur annonce fournisseur existe et porte **zéro avis** : ce sont des mises en ligne récentes.

La consigne de Raji était de chercher la **même** annonce ailleurs, pour y rebasculer l'achat et rendre les avis légitimes. Trois chemins essayés, trois impasses :

1. **Recherche par mots-clés** (`avis_chercher_ref.py`, écrit pour l'occasion) : la recherche AliExpress répond sans captcha et rend soixante produits avec leur note. Mais sur trois produits testés, la feuille, le griffoir vertical et la planche, **aucun candidat n'est le même article**. Les planches contact le montrent sans ambiguïté.
2. **Recherche par image** : l'endpoint `wholesale?imageAddress=` n'accepte pas une URL externe, il rend zéro produit.
3. **Lecture de la fiche fournisseur** pour en tirer le titre exact : bloquée par le captcha sur toute page produit AliExpress, connu depuis le 30/08.

**Ce qui n'a pas été fait, et ne le sera pas sans décision** : afficher sur ces fiches les avis d'une annonce voisine. Les avis porteraient sur un autre article que celui vendu, et le mot « fournisseur » ne couvre pas ça.

### 15.4 Trois voies possibles, à trancher par Raji

1. **Les six restent sans étoiles.** Le socle le gère déjà : pas de ligne vide, pas de section avis, juste le prix. Rien à risquer.
2. **Re-sourcer ces six produits** vers des annonces qui portent des avis. C'est un travail de sourcing, pas de copy : il change le fournisseur, le prix d'achat et le mapping DSERS.
3. **Ouvrir les fiches fournisseur dans un Chrome visible** pour lire leur titre exact et chercher l'article identique. Incertain, et manuel.

### 15.5 Contrôles

`verif_avis.py` : **79 verts, 0 échec**, 13 fiches avec note, 6 sans, aucune étoile là où il n'y a pas de note.


---

## 16. Les photos d'avis reprises en qualité — 18/09

Remarque de Raji : les photos d'acheteurs manquent de qualité. Il avait raison, et la cause était une faute de méthode, pas un réglage trop bas.

### 16.1 Ce qui n'allait pas

Le script prenait le **plus petit format** du CDN fournisseur, `_480x480.jpg`, soit 360 × 480 pixels, puis le **redimensionnait à 520** en qualité 55. Un agrandissement n'ajoute aucun détail : il ne fait que rendre flou, et la compression finissait le travail. Résultat stocké : 390 × 520 pour 23 Ko.

Le CDN sert pourtant le fichier d'origine quand on ne met **aucun suffixe** : 1500 × 2000 pour 120 Ko sur les photos mesurées.

### 16.2 Ce qui a été fait

Téléchargement de l'original, **une seule** réduction à 1000 pixels de large, qualité 82. Résultat stocké : 750 × 1000 pour environ 125 Ko, cinq fois plus de matière.

Côté page, la vignette ne fait que 280 pixels : `ch-avis.liquid` laisse désormais le CDN Shopify servir la taille utile, avec un `srcset` en 280, 560 et 840. La page ne télécharge pas un fichier de 750 pixels pour une vignette de 280.

### 16.3 Un piège évité de justesse

Reprendre les originaux a **renuméroté les fichiers**, puisqu'ils étaient nommés par un compteur d'ordre. Or le relevé avait changé entre-temps, avec le dédoublonnage : une décision de tri écrite « écarter 2.jpg » aurait alors pointé sur une **autre photo**. Une image écartée parce qu'une femme y apparaît serait revenue sous un autre numéro, sans que rien ne le signale.

Les fichiers portent désormais un nom dérivé de l'empreinte de leur URL, stable d'un relevé à l'autre. La revue à l'œil a été **refaite entièrement**, treize planches contact, et les mêmes huit photos ont été écartées : trois femmes à côté de l'arbre 184, une silhouette de dos sur le compact, et quatre fois la même image abstraite sans rapport sur les quatre poteaux qui partagent une annonce.

Deuxième piège dans le piège : la planche contact **tronquait les noms à huit caractères** alors qu'ils en font dix. Les exclusions écrites depuis la planche ne correspondaient à aucun fichier et passaient sans erreur, laissant les huit photos en place. Vu au compte final, corrigé, et l'étiquette affiche maintenant le nom entier.

### 16.4 Ménage

`avis_menage.py` supprime les fichiers `ch-avis-` que plus aucune fiche ne référence, et eux seuls : tout fichier présent dans `urls.json` est conservé.

## 17. Photos d'avis, troisième passe (2026-09-18)

La passe 16 disait avoir supprimé l'agrandissement. Elle ne l'avait pas fait.

### 17.1 `sips -Z` agrandit

`sips -Z 1000` est documenté « aren't greater than », ce qui se lit comme une réduction seule. C'en est une dans un sens seulement : une image **plus petite** que la cible est **agrandie**. Vérifié, un original de 326 × 578 en ressort en 564 × 1000.

Les 91 photos stockées faisaient donc toutes exactement 1000 pixels de haut, alors que les originaux du fournisseur vont de 226 × 500 à 1500 × 2000 selon le téléphone de l'acheteur. Cinq fois plus d'octets, zéro détail de plus.

Second verrou : `avis_photos.py` ne téléchargeait que si le fichier était absent. Corriger le traitement ne changeait donc rien tant qu'on ne forçait pas. Le drapeau `--refaire` existe pour ça.

Le traitement est maintenant : mesurer, réduire **seulement** si le plus grand côté dépasse 1000, et ne pas re-encoder une image qui tient déjà dans le cadre.

### 17.2 Ce que la vraie taille a révélé

Une fois l'agrandissement retiré, 54 des 91 photos retenues faisaient moins de 400 pixels de large, pour une vignette qui en demande 560 sur un écran dense. La fiche 184 plafonnait à 284.

Deux leviers, tous deux appliqués :

- **Le tri.** `avis_metachamps.py` pose sur les trois cartes visibles les premières URL de la fiche. `avis_televerser.py` classe désormais les photos de la plus large à la plus étroite, donc les trois cartes prennent les plus nettes. L'ensemble retenu ne change pas, seul l'ordre change.
- **Le vivier.** `avis_collecte.py` ne lit que la première page d'avis du fournisseur, soit vingt. `avis_photos_plus.py` explore six pages sur les fiches sous le seuil et ne garde que les candidates à 500 pixels ou plus. 61 nouvelles candidates.

La largeur native entre dans le nom du fichier téléversé. À nom égal, Shopify aurait gardé l'ancien fichier et la page n'aurait rien changé.

### 17.3 Ce que la revue à l'œil avait laissé passer

La première revue n'avait filtré que les personnes, et mal. Étaient servies en ligne :

| Fiche | Ce qui s'affichait |
|---|---|
| 184 cm | une notice de montage, un arbre gris, une **acheteuse** sur une autre candidate retenue |
| du sol au plafond | un chat sur un plaid rose, aucun produit |
| hamac mural | des rouleaux sous film, qui sont des poteaux, pas un hamac |
| herbe à chat | des bocaux de marque, quand la fiche vend un sachet kraft |
| les 4 poteaux | une image abstraite violette |

La légende dit « photo d'un acheteur du même produit ». C'était faux. Le gate HALAL interdit la description fausse autant que l'avis inventé.

Revue refaite en trois passes, planche contact avec le packshot de la fiche en première tuile : personnes, puis autre article, puis teinte franchement différente. 91 retenues tombent à 78.

### 17.4 Le coloris, dit plutôt que masqué

Le fournisseur vend plusieurs teintes du même article sous **une** annonce, et ses acheteurs photographient la leur. Écarter toute teinte différente vidait cinq fiches. Les garder en silence laissait croire qu'on livre du gris sous une fiche beige.

`ch-avis.liquid` porte maintenant une ligne sous les cartes, affichée seulement s'il y a au moins une photo : « Photos prises par des acheteurs du même article chez notre fournisseur. Le coloris photographié n'est pas toujours celui vendu sur cette page. » Les teintes franches, rose, bleu, rouge, restent écartées : elles se lisent comme un autre produit.

### 17.5 Résultat servi

| Fiche | Largeurs des 3 photos |
|---|---|
| Le Massif, 184, 170, du sol au plafond, les 4 poteaux | 750, 750, 750 |
| jouet à mâcher | 750, 512, 384 |
| compact | 622, 540, 375 |
| nid fermé | 565, 562, 540 |
| hamac mural | 500, 225, 225 |
| herbe à chat séchée | aucune |

229 fichiers `ch-avis-` orphelins supprimés au total. Les 108 URL servies répondent toutes en 200. `verif_avis.py` et `verif_gmc_theme.py --formules` : 0 échec.

### 17.6 Un écart qui n'est pas une question de photo

**L'herbe à chat séchée n'affiche plus aucune photo**, et c'est le symptôme d'autre chose. Les acheteurs photographient tous un **pot en plastique de marque**, quand la fiche vend un **sachet kraft**. Ce n'est pas une teinte, c'est un emballage. Soit le packshot ne montre pas ce que le fournisseur expédie, soit l'annonce mappée n'est pas la bonne. À trancher avant la première commande, voir `Build — reste manuel`.

### 17.7 Un push peut réussir sans rien changer

Le premier push du snippet a été lu conforme par l'Admin API et n'a jamais atteint le storefront pendant huit minutes. Ni cache Cloudflare, ni cache de page, ni mauvais thème : tout a été vérifié. Repousser le **même** fichier a débloqué en 26 secondes.

À retenir : après un push, vérifier la **page servie**, jamais seulement la relecture par l'API.
