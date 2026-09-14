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

