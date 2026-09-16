---
type: cerveau
title: Cerveau CRÉATION & CONVERSION — hub
cerveau: CREATION
updated: 2026-08-08
tags: [hub, persona, offre, copywriting]
aliases:
  - CREATION
  - Cerveau 02
---

# 🧪 Cerveau CRÉATION & CONVERSION

> **Mission** — fabriquer ce qui fait acheter : *qui est le client* (persona), *ce qu'on lui propose* (offre), *avec quels mots* (copy). C'est l'usine à idées du système : rien ne se construit en aval sans que ce cerveau ait livré.
> **Entrées** — une niche validée et son dossier `Niches/<niche>/` ouvert ; le marché brut (avis, forums, concurrents) ; les coûts réels du fournisseur ; la mémoire du wiki.
> **Sorties** — `Niches/<niche>/BRIEF NICHE.md` complet (offre incluse) et `Niches/<niche>/Copy.md`. Deux fichiers. Tout le reste du pipeline s'appuie dessus.
> Arbitrage, gates et ordre de passage : `00_CERVEAU_MERE/00_Orchestrateur` — [[00_CERVEAU_MERE/00_Orchestrateur]].

---

## 1. Ce que ce cerveau produit, et rien d'autre

| Produit | Fichier livré | Qui le consomme ensuite |
|---|---|---|
| Le BRIEF NICHE (persona, awareness, angle, preuve, SEO seed, DA, concurrents) | `Niches/<niche>/BRIEF NICHE.md` §1-3, §5-9 | tous les cerveaux aval, sans exception |
| La section offre du BRIEF (prix, stack, garantie, urgence réelle, variantes A/B) | `Niches/<niche>/BRIEF NICHE.md` §4 | design (mise en scène), build Shopify (exécution), média (test) |
| Tous les textes du store (hero, fiches, FAQ, pages, microcopy, emails) | `Niches/<niche>/Copy.md` | build Shopify (injection), passe SEO, gate d'expédition |
| La charte éditoriale de la marque | `Niches/<niche>/Charte éditoriale.md` | tout ce qui s'écrit ensuite, ads et emails compris |

Ce cerveau ne construit pas de pages, ne configure pas Shopify, n'achète pas de média. Il livre de la matière décidée.

## 2. La chaîne interne — un sens unique, jamais l'inverse

```
        marché brut (avis, Reddit, TikTok, concurrents, coûts fournisseur)
                                  │
                          [ persona ]  ← racine d'artefact
                                  │  produit le BRIEF §1-3, §5-9
                                  ▼
                          BRIEF NICHE  ────────────────┐
                                  │                    │
                          [ offres ]                   │ champs consommés :
                                  │  remplit §4        │ douleurs · désirs · objections
                                  ▼                    │ awareness · angle · vocabulaire
                          BRIEF NICHE complet          │ prix psychologique · preuve · DA
                                  │                    │
                          [ copy ]  ───────────────────┘
                                  │  verbalise tout
                                  ▼
                    Copy.md + Charte éditoriale
```

| Maillon | Décide | Ne décide jamais | Blocage si… |
|---|---|---|---|
| persona | qui, quelle douleur n°1, quel angle, quel vocabulaire, quelle DA, quel prix psychologique | le prix final, les textes | pas de mining réel → pas de BRIEF, on ne « complète pas au feeling » |
| offres | prix, stack, garantie, bundle, urgence réelle ou aucune | le persona, la formulation vendeuse | prix psychologique ou objections absents du BRIEF → retour à persona |
| copy | les mots exacts, le registre, l'ordre des arguments | le prix, la garantie, l'angle | offre §4 vide ou blueprint absent → on n'écrit pas |

**Règle de la chaîne :** aucun maillon ne réinvente ce que le maillon amont a décidé. Un texte qui invente un bénéfice, une offre qui invente une douleur, un persona rétro-ajusté pour justifier un prix : trois façons de casser le système.

## 3. Pourquoi ces trois-là vivent dans le même cerveau

Ils sont séparables sur le papier, inséparables en pratique :

- **L'offre se construit dans le prix psychologique miné par persona.** Un prix calculé sur la marge seule ignore le seuil « trop cher » et le seuil « trop cheap pour être bon » — deux chiffres qui n'existent que dans les verbatims. Sans persona, l'offre est une feuille de calcul.
- **Le copy ne fait que verbaliser l'offre.** « Satisfait ou remboursé 30 jours » n'est pas une trouvaille de rédaction, c'est une décision d'offre. Le copy qui invente une garantie invente un engagement que personne n'honorera.
- **Le retour est constant.** Le copy bute sur une objection mal traitée → retour offres (ajouter une garantie) ou retour persona (l'objection était mal minée). Ce va-et-vient serait un ping-pong inter-cerveaux s'ils étaient séparés ; ici c'est une boucle interne, tenue dans le même dossier, sur le même artefact.

D'où la règle de liaison : **un seul artefact partagé (le BRIEF), une seule voix (la charte), un seul dossier de niche.** Les trois s'appellent en permanence, ils ne se dupliquent jamais.

## 4. Carte des fichiers du cerveau

| Fichier | Type | Rôle |
|---|---|---|
| [[02_CERVEAU_CREATION_ET_CONVERSION/marque]] | cerveau exécutant | **Une niche = une marque = un store.** Construit nom, mission, valeurs, positionnement, voix et promesse de la marque de cette niche. Remplit le BRIEF §0, avant le persona. |
| [[02_CERVEAU_CREATION_ET_CONVERSION/persona]] | cerveau exécutant | Racine d'artefact. Mine le marché, classe douleurs/désirs/objections, diagnostique l'awareness, formule l'angle, dérive la DA. Produit le BRIEF §1-3 et §5-8. |
| [[02_CERVEAU_CREATION_ET_CONVERSION/offres]] | cerveau exécutant | Transforme un produit fournisseur en proposition évidente : prix plancher, stack de valeur justifiable, garantie soutenable, urgence réelle ou aucune. Remplit le BRIEF §4. |
| [[02_CERVEAU_CREATION_ET_CONVERSION/copy]] | cerveau exécutant | Convertit chaque bloc du blueprint en texte final, dans la voix du persona. Produit `Copy.md`. Passe humanizer obligatoire. |
| [[02_CERVEAU_CREATION_ET_CONVERSION/BRIEF NICHE (template)]] | gabarit | Le réceptacle de l'artefact racine. Copié dans `Niches/<niche>/` à l'ouverture de la niche. |
| [[02_CERVEAU_CREATION_ET_CONVERSION/Angles_Marketing/Recette angle par produit (Google)]] | méthode | **un angle par produit, pas par marque** : où le trouver dans ce que le concurrent tait, comment le valider sur les verbatims AVANT de l'écrire, les 9 sections d'une fiche d'angle, les contraintes rédactionnelles Google 30/90, et ce qui ne s'écrit pas tant que le produit n'est pas sourcé |
| [[02_CERVEAU_CREATION_ET_CONVERSION/Angles_Marketing/Arguments_Psychologiques]] | méthode | Bibliothèque des leviers de persuasion, chacun avec sa forme licite et sa forme interdite. Sert à dériver l'angle depuis la douleur n°1 et à le décliner hero / fiche / ad. |
| [[02_CERVEAU_CREATION_ET_CONVERSION/Copywriting_Usine/Charte_Editoriale]] | gabarit | La voix de la marque figée par niche : registre, tu/vous, mots signature, mots bannis, ponctuation, CTA, ton des erreurs et des emails. |
| [[02_CERVEAU_CREATION_ET_CONVERSION/Copywriting_Usine/Page produit (template)]] | gabarit | Structure canonique d'une fiche produit : ordre des blocs, emplacement des objections, des specs et du CTA. |

Ordre d'usage sur une niche neuve : BRIEF NICHE (template) → persona → offres → Charte_Editoriale → copy (avec Arguments_Psychologiques et Page produit (template) sous la main).

> [!important] L'angle se valide sur les verbatims avant d'être écrit
> Sur luminaires, un angle bâti sur les guides du secteur — « quel diamètre pour votre table » — s'est effondré face à 1 180 verbatims : la taille pesait 2 à 3 % des avis dans trois corpus indépendants. Voir [[02_CERVEAU_CREATION_ET_CONVERSION/Angles_Marketing/Recette angle par produit (Google)]] § 7.

## 5. Position dans le pipeline

| Étape | Ce qui se passe | Fichier du cerveau | Sortie de niche | Condition de passage |
|---|---|---|---|---|
| 2 | Recherche + persona + angle | persona | BRIEF §1-3, §5-9 | test de l'inconnu passé : un tiers pourrait écrire une pub crédible avec le BRIEF seul |
| 3 | Construction de l'offre | offres | BRIEF §4 | l'offre tient en une phrase dictable au copy |
| 5 | Rédaction complète | copy + charte | `Copy.md`, `Charte éditoriale.md` | zéro bloc sans champ du BRIEF cité, passe humanizer faite |

Entre 3 et 5 s'intercale l'étape 4 (blueprint design, autre cerveau) : le copy a besoin de savoir *quelles sections existent* avant d'écrire *ce qu'elles disent*. Écrire avant le blueprint produit du texte orphelin qu'il faudra jeter.

En aval : l'étape 6 injecte les textes dans Shopify, l'étape 7 valide le SEO, l'étape 8 passe le gate d'expédition, l'étape 9 réutilise angle et voix en acquisition, l'étape 10 fait remonter ce qui a réellement converti vers le wiki — et la niche suivante démarre avec cette avance.

## 6. Contrats d'interface (ce qu'on transmet, sous quelle forme)

| Frontière | Ce qui traverse | Format imposé |
|---|---|---|
| persona → offres | prix psychologique (3 chiffres sourcés), objections, table concurrents | champs du BRIEF, jamais un résumé oral de session |
| offres → copy | l'offre en une phrase : « [produit + stack] à [prix], garanti [garantie], [urgence réelle ou rien] » | BRIEF §4 rempli, chaque ligne citant son champ source |
| persona → copy | vocabulaire exact, awareness, angle, objections | verbatims entre guillemets avec origine |
| copy → aval | un bloc par section du blueprint, avec ID `[BP-...]` et `brief_applique` | `Copy.md` |
| ce cerveau → wiki | verbatims bruts, teardowns, offre retenue et son résultat | dépôt dans `raw/` puis ingest |

Rien ne traverse par la conversation. Ce qui n'est pas écrit dans le BRIEF ou dans `Copy.md` n'existe pas à la session suivante.

## 7. Contraintes transverses appliquées ici, pas au gate final

Le gate d'expédition et la conformité halal vivent dans le cerveau mère ; ce cerveau les applique **en amont**, parce qu'un angle mensonger ou une offre invérifiable coûtent une passe complète s'ils sont découverts à la fin.

| Contrainte | Où elle mord dans ce cerveau |
|---|---|
| Zéro chiffre, avis ou témoignage inventé | persona (preuve disponible à J0), offres (valeur du stack justifiable ou pas de chiffre), copy (aucun compteur, aucun avis fabriqué) |
| Zéro fausse urgence, zéro fausse rareté | offres §urgence réelle : mécanisme daté et vrai, ou « aucune » — jamais flou |
| Prix barré seulement s'il a réellement existé | offres : `compareAtPrice` renseigné uniquement si le prix a été pratiqué (droit conso EU : référence = plus bas des 30 derniers jours) |
| Délai annoncé ≤ 30 jours et tenu, transparence sur-commande | copy : FAQ livraison et emails transactionnels disent le délai réel |
| Images : aucun visage d'homme visible, aucune femme | persona (DA et références visuelles), et toute recommandation créative des angles |
| FR/EU | prix TTC, rétractation 14 jours, RGPD, mentions légales — rédigés à l'étape 5, factuels, jamais « vendus » |

Un livrable de ce cerveau qui viole une de ces lignes est refusé ici. On ne le transmet pas en espérant que le gate le rattrape.

## 8. Anti-patterns

1. **Sauter le persona pour « gagner du temps »** — un BRIEF au feeling coûte le store entier, pas une demi-journée.
2. **Décider le prix avant le persona** — le prix devient un calcul de marge déconnecté de ce que le client accepte de payer.
3. **Écrire la copy avant le blueprint** — texte orphelin, sections inventées, réécriture complète à l'étape 6.
4. **Inventer en aval ce qui manque en amont** — un copy qui invente une garantie, une offre qui invente une douleur : la chaîne se casse silencieusement.
5. **Deux voix dans le même store** — tutoiement sur la fiche, vouvoiement dans l'email : la charte n'a pas été figée ou pas été lue.
6. **Livrer un bloc sans champ du BRIEF cité** — c'est de la décoration, invérifiable et non réutilisable.
7. **Garder la matière de recherche dans la session** — verbatims et teardowns non déposés dans `raw/` = niche suivante repartie de zéro.

## 9. Definition of done — le cerveau a fini sa passe quand

- [ ] `Niches/<niche>/BRIEF NICHE.md` existe, toutes sections remplies, §4 incluse — aucun champ « à compléter ».
- [ ] Douleur n°1 désignée par comptage d'occurrences, angle qui l'attaque frontalement, awareness diagnostiqué avec son implication hero.
- [ ] Offre dictable en une phrase, prix ≥ plancher calculé, garantie soutenable, `urgence_reelle` renseignée (mécanisme daté ou « aucune »).
- [ ] `Niches/<niche>/Charte éditoriale.md` remplie, décision tu/vous unique et appliquée partout.
- [ ] `Niches/<niche>/Copy.md` couvre chaque section du blueprint, chaque bloc avec son ID et son `brief_applique`.
- [ ] Chaque objection du BRIEF a sa réponse localisable sur une page ou en FAQ.
- [ ] Zéro claim invérifiable dans les trois livrables : chaque chiffre, spec, délai et badge est vrai et traçable.
- [ ] Verbatims bruts, teardowns et rapports de recherche déposés dans `raw/`, ingest wiki proposé.

## Passage de relais

Le pipeline est un **cycle** : la boucle de feedback referme le wiki sur la niche suivante. Ce cerveau n'est ni le premier ni le dernier.

| | Cerveau | Ce qui transite |
|---|---|---|
| **← recoit de** | [[04_CERVEAU_NICHE_ET_SOURCING/00_Cerveau NICHE|Cerveau NICHE]] | niche validee, produit source, marges et delais reels (etapes 0-1) |
| **→ transmet a** | [[03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/00_Cerveau TECHNIQUE|Cerveau TECHNIQUE]] | BRIEF NICHE rempli (marque, persona, angle, offre, DA) + Copy finale (etapes 2-3, 5) |

Un relais ne se court-circuite pas : si l'entree manque, la demande remonte au cerveau amont via [[00_CERVEAU_MERE/00_Orchestrateur]], elle ne se comble pas au jugé.
