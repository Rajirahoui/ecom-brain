---
type: cerveau-executant
title: Marque — construire l'identité d'UNE niche
cerveau: CREATION
updated: 2026-08-27
tags: [marque, identite, positionnement, tonalite, naming]
---

# 🪪 Marque — l'identité d'une niche

> **Mission.** Construire l'identité de la marque **de cette niche** : nom, mission, valeurs, positionnement, voix, promesse. Une niche = une marque = un store.
> **Entrées** : contraintes de l'opérateur (`00_CERVEAU_MERE/01_Constantes_Operateur` — entité juridique, refus, planchers), grille de validation de la niche, premiers éléments de persona.
> **Sortie** : `BRIEF NICHE` § 0, rempli. Consommé ensuite par [[02_CERVEAU_CREATION_ET_CONVERSION/persona]], [[02_CERVEAU_CREATION_ET_CONVERSION/offres]], [[02_CERVEAU_CREATION_ET_CONVERSION/copy]] et par le blueprint design.
> **Hub du cerveau** : [[02_CERVEAU_CREATION_ET_CONVERSION/00_Cerveau CREATION]].

---

## 1. Ce que ce fichier décide, et ce qu'il ne décide pas

| Décidé ici, par niche | Décidé ailleurs, une fois pour toutes |
|---|---|
| nom de la marque, domaine, promesse en une phrase | raison sociale, SIREN, TVA, adresse de l'éditeur |
| mission de **cette** marque | refus non négociables (gate) |
| valeurs de **cette** marque (au-delà des 3 issues du gate) | plafond de délai 30 j, rétractation 14 j, prix TTC |
| positionnement, anti-positionnement, niveau de prix | règle image (zéro visage d'homme, aucune femme) |
| tonalité de voix, mots signature, mots bannis | ordre d'arbitrage HALAL > Brand > CRO > SEO > Perf |

> [!danger] Trois valeurs sont déjà arrêtées, sur toutes les marques
> Vérité de l'information · refus de la pression fabriquée · transparence sur la transaction. Elles descendent du gate (`00_CERVEAU_MERE/04_Conformité HALAL` §2-4-6), elles se recopient telles quelles dans le BRIEF et ne se rediscutent pas. Les valeurs propres à la marque viennent **en plus**, dans la limite de 5 au total.

## 2. Ordre d'exécution

L'identité se construit **après** le go/no-go de la niche et **avant** le persona détaillé — sinon le persona invente une marque pour se raccrocher à quelque chose.

```
niche validée (cerveau NICHE)
      ↓
  § 0 Marque          ← ce fichier
      ↓
  § 1-3 Persona, awareness, angle    (persona.md)
      ↓
  § 4 Offre                          (offres.md)
      ↓
  § 7 Direction artistique           (persona.md, dérivée de la marque + du persona)
```

Une exception assumée : le **nom** peut rester provisoire jusqu'à l'offre. Le reste, non — mission, valeurs et positionnement conditionnent l'angle.

## 3. Nom et domaine

| Critère | Test | Échec typique |
|---|---|---|
| Prononçable à l'oral sans épeler | le dire au téléphone | assemblage de consonnes, chiffre au milieu |
| Disponible en `.fr` ou `.com` | vérification registrar avant tout design | nom arrêté, logo dessiné, domaine pris |
| Aucune marque tierce, aucune imitation | recherche INPI + EUIPO | « inspiré de » — refus du gate, et illégal |
| Ne verrouille pas la niche à un seul produit | tenir si le catalogue s'élargit d'un cran | `PlanteVerte24` quand on vendra aussi des pots |
| Porte la marque avant le mot-clé | le nom tient-il comme marque sans le mot-clé ? | EMD pur : `sac-cabine.com` — lisible comme site jetable (décision du 27/08 ci-dessous) |
| Pas de promesse dans le nom | un nom qui promet devient une allégation | `SommeilGaranti`, `Minceur…` |

> [!check] Arbitrage de Raji du 2026-08-27 — le mot-clé dans le nom : un bonus résiduel, jamais un motif
> La question « faut-il un nom de domaine contenant le mot-clé de la niche » (*exact match domain*) est tranchée. **Ce n'est pas une pénalité** — le filtre que Google applique depuis 2012 visait les abus, domaines à rallonge et achat en masse pour saturer les résultats, pas l'usage normal d'un nom qui contient un mot. **Ce n'est pas non plus un levier** : le bonus est résiduel et **décroît avec le temps**.
> **Règle qui en découle : le nom se choisit sur le branding, et le mot-clé ne sert qu'à départager deux candidats équivalents par ailleurs.** Il ne motive jamais un choix à lui seul, et aucune stratégie d'acquisition ne se fonde dessus.
> **Trois familles, et l'ordre de préférence.** Le **semi-EMD** est le compromis retenu — un mot-clé plus un élément de marque, sur le modèle *Gym Shark* (« Gym » pour le terme, « Shark » pour la marque) : il garde le résidu de bonus tout en restant un nom qu'on peut porter. Le **branding pur** est également valide et n'a rien à racheter. L'**EMD pur** (`sac-cabine.com`) est celui qu'on évite — non pour le SEO, mais parce qu'« ça fait un peu dropshipping, un peu site jetable », ce qui contredit le modèle une niche = une marque = un store.
> **Procédure de repli, dans l'ordre** : tenter le semi-EMD ; si le terme exact est pris, garder un des deux mots et changer l'autre ; ajouter un article devant ; sinon partir sur un nom brandé, en y calant un mot-clé si c'est naturel. Une conséquence d'architecture à ne pas oublier : **le mot-clé porté par le domaine sature la page d'accueil et ne peut plus devenir une collection** (`01_CERVEAU_INTENTION_ET_VEILLE/Referencement_Semantique/Mots_Cles_SEO_GEO.md` § 5). Sources et divergences : `wiki/concepts/Exact match domain`.

> [!warning] Allégation dans le nom
> Un nom qui contient une promesse de résultat (santé, minceur, gain) transforme chaque page du store en allégation. Meta et Google refusent, et le gate aussi. Le nom décrit ou évoque — il ne promet pas.

## 4. Mission

| Question | Réponse attendue |
|---|---|
| Pourquoi cette marque existe, au-delà de gagner de l'argent | `<…>` |
| Ce qui serait perdu pour l'acheteur si elle fermait demain | `<…>` |
| Mission en une phrase : sujet + pour qui + résultat concret | `<…>` |
| Ce qui est hors mission, même si rentable | `<…>` |

Contrainte de rédaction, **inversée par rapport à une marque ombrelle** : la mission doit être **étroite**. Elle parle de cette niche, de ce client, de ce problème. Une mission qui pourrait servir à n'importe quel commerce ne sert à rien — et avec une marque par niche, rien n'oblige plus à la garder générique.

## 5. Valeurs — les 4 tests

Une valeur qui ne passe pas les quatre est décorative : elle se retire plutôt que de figurer en vitrine.

| Test | Question | Échec typique |
|---|---|---|
| **Refus** | Cette valeur a-t-elle déjà fait refuser un produit, une pratique ou une vente rentable ? | « la qualité » qui n'a jamais fait écarter un fournisseur |
| **Inverse** | Un concurrent sérieux pourrait-il revendiquer l'inverse ? | « nous respectons nos clients » — personne ne revendique l'inverse |
| **Coût** | Que coûte-t-elle en euros, en délai ou en conversion ? | valeur gratuite = slogan |
| **Trace** | Où se voit-elle concrètement sur le store — page, process, ligne de CGV, réponse SAV type ? | valeur invisible pour l'acheteur = interne, pas valeur de marque |

Format dans le BRIEF : une ligne par valeur, avec `ce qu'elle interdit` et `où ça se voit`. **5 maximum, gate compris.** Au-delà, aucune n'arbitre plus rien.

## 6. Positionnement

| Élément | Formulation |
|---|---|
| Pour qui — le persona de cette niche, pas « tout le monde » | `<…>` |
| Catégorie revendiquée | `<…>` |
| Différence principale | `<…>` |
| Preuve de la différence — fait vérifiable, pas adjectif | `<…>` |
| Anti-positionnement — ce qu'on n'est pas | `<…>` |
| Niveau de prix assumé + justification réelle | `<entrée / milieu / premium>` |

**Test de substitution** : remplacer le nom de la marque par celui d'un concurrent de la niche. Si la phrase reste vraie, le positionnement n'existe pas encore.

> [!note] Le positionnement d'un store dropshipping
> La différence ne peut pas être « le produit », puisqu'il est disponible ailleurs. Elle se trouve dans ce qui est réellement tenu : sélection assumée, information honnête sur le délai, page produit qui répond aux objections, SAV joignable. Ce sont des différences vérifiables — donc utilisables.

## 7. Tonalité de voix

Grille arrêtée ici, puis figée dans [[02_CERVEAU_CREATION_ET_CONVERSION/Copywriting_Usine/Charte_Editoriale]] pour la niche. Une seule décision par ligne, appliquée à toutes les pages, emails et annonces **de ce store**.

| Paramètre | Décision | Notes |
|---|---|---|
| Registre | `<familier / courant / soutenu>` | doit tenir sur les objections les plus dures de la niche |
| Adresse au client | `<tutoiement / vouvoiement>` | décision unique ; l'alternance page/email est un défaut, pas un style |
| Longueur de phrase par défaut | `<courte et sèche / moyenne>` | mobile d'abord |
| Humour | `<aucun / discret / assumé>` | jamais aux dépens du client ni du produit |
| Personne employée | `<"nous" / "je" / 3ᵉ personne>` | cohérent avec la page « À propos » |
| Emoji dans la copy client | `<autorisé / interdit>` | interdit dans les pages légales dans tous les cas |
| Mots signature (5 à 10) | `<…>` | tirés du vocabulaire exact du persona, pas inventés |
| Mots bannis | `<…>` + jargon interne, superlatifs invérifiables, « révolutionnaire », « incroyable », « n°1 » sans preuve | un mot banni trouvé en relecture = réécriture |
| Formules bannies | promesse non chiffrable, urgence artificielle, « stock limité » non vérifié | issu du gate, pas une préférence de style |
| Référence sonore | `<marques dont le ton convient, et pourquoi>` | — |

La voix se **dérive du persona**, elle ne se choisit pas au goût. Les mots signature sortent du vocabulaire relevé sur le terrain — voir [[02_CERVEAU_CREATION_ET_CONVERSION/persona]].

## 8. Promesse de la marque

La promesse se formule ici, **sous** les planchers de l'opérateur (`00_CERVEAU_MERE/01_Constantes_Operateur` §3). Elle ne peut jamais les assouplir, seulement les préciser dans le sens du client.

| Champ | Contenu | Ce qui la rend tenable |
|---|---|---|
| Promesse principale, une phrase | `<…>` | `<contrainte fournisseur / logistique qui la garantit>` |
| Promesse de délai | `<X jours ouvrés>` — sous le plafond de 30 j | délai **constaté sur commande test**, décomposé (traitement + acheminement) |
| Promesse de retour | `<14 j minimum, ou mieux>` | politique réellement appliquée |
| Promesse de garantie | `<durée et périmètre réels>` | garantie réellement honorée, jamais décorative |

> [!danger] Le délai décomposé n'est pas un détail de forme
> Google Merchant Center exige que les délais affichés sur le site soient **identiques et décomposés** comme ceux déclarés : « traitement 2-4 j » + « acheminement 7-10 j ». Annoncer « environ 15 jours » ou le total seul expose au blocage du compte. Contrainte de plateforme et contrainte religieuse disent ici la même chose. Détail dans le cerveau INTENTION, fichier Google Merchant Center.

## 9. Anti-patterns

1. **Identité inventée pour combler un vide** — mission ou histoire écrite faute de matière. Un champ vide est un état valide ; une identité fictive se propage jusqu'à la page « À propos ».
2. **Marque recopiée d'une niche à l'autre** — c'est le réflexe de l'ancien modèle ombrelle. Deux niches, deux personas, deux marques : une voix qui marchait sur l'une sonne faux sur l'autre.
3. **Positionnement interchangeable** — échoue au test de substitution §6.
4. **Voix qui dérive** — tutoiement en page produit, vouvoiement en email, humour dans les CGV.
5. **Promesse calquée sur l'envie commerciale** — délai ou garantie annoncés sans que le fournisseur les garantisse. La promesse suit la réalité.
6. **Plus de 5 valeurs** — dont les 3 du gate. Au-delà, plus rien n'arbitre.
7. **Nom arrêté avant vérification du domaine et de l'antériorité de marque.**

## 10. Definition of done

- [ ] `BRIEF NICHE` § 0 complet, aucun `<…>` restant.
- [ ] Nom vérifié : domaine libre, aucune antériorité INPI/EUIPO, aucune promesse dans le nom.
- [ ] Choix de nom arbitré **sur le branding** ; si un mot-clé y figure, c'est un bonus résiduel assumé et non le motif du choix (décision du 27/08).
- [ ] Mission étroite — elle ne pourrait pas servir à la niche voisine.
- [ ] Valeurs : 5 maximum gate compris, chacune passant les 4 tests, avec preuve observable sur le store.
- [ ] Positionnement échouant au test de substitution du nom d'un concurrent.
- [ ] Grille de voix sans case vide, reportée dans la [[02_CERVEAU_CREATION_ET_CONVERSION/Copywriting_Usine/Charte_Editoriale]] de la niche.
- [ ] Promesse de délai décomposée et adossée à une commande test.
