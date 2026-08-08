---
type: gabarit
title: Identité de marque — socle constant toutes niches
cerveau: MERE
updated: 2026-08-08
tags: [identite, marque, positionnement, tonalite]
---

# 🪪 Identité de marque

> **Mission.** Fixer une fois pour toutes ce qui est vrai de la marque quelle que soit la niche : raison d'être, valeurs, positionnement, voix, promesse, refus. Aucun autre cerveau ne redéfinit ces champs — ils les consomment.
> **Entrées** : réponses de Raji (entretien §0.b), documents légaux réels (immatriculation, TVA), stores et ventes déjà réalisés.
> **Sorties** : socle cité par le brief de chaque niche (champs `direction_art`, `preuve`, ton), par les pages légales et « À propos » du store, par les créas. Contrôle final : [[00_CERVEAU_MERE/05_SHIP GATE]] § Brand.
> **Hub du cerveau** : [[00_CERVEAU_MERE/00_Orchestrateur]].

---

## 0. MÉTHODE — comment remplir ce fichier

### a. Règle de remplissage

Ce fichier contient des **données de Raji**, pas des hypothèses. Un champ inconnu reste marqué `À REMPLIR` : un champ inventé contamine tous les stores en aval (le persona, la copy et les ads citeront une identité fausse). Aucune valeur ne se déduit d'un modèle générique de marque.

### b. Où trouver l'information

| Champ à remplir | Source réelle | Qui tranche | Si la source manque |
|---|---|---|---|
| Nom, forme juridique, SIREN/SIRET, TVA intracom, adresse de l'éditeur | extrait d'immatriculation, avis INSEE, espace pro | administratif, aucune interprétation | bloquant : pas de mentions légales conformes → pas de live |
| Raison d'être, mission | entretien Raji (« pourquoi ce commerce et pas un autre », « qu'est-ce qui serait perdu si la marque fermait ») | Raji | rester vide plutôt que remplir avec une formule de brochure |
| Valeurs | comportements déjà observés : produits refusés, remboursements accordés, pratiques écartées | Raji, validé par le test §0.c | une valeur sans exemple passé = candidate, pas valeur |
| Positionnement | catalogue réel + observation directe des concurrents de chaque niche | Raji | marquer `hypothèse` et revalider après le premier store |
| Tonalité de voix | textes déjà écrits par Raji (messages clients, descriptions existantes) | Raji | à construire lors du premier store, puis figer ici |
| Promesse client | ce que la logistique et le fournisseur tiennent **réellement** aujourd'hui | contrainte fournisseur, pas envie marketing | promesse non tenable = promesse interdite ([[00_CERVEAU_MERE/04_Conformité HALAL]] §2) |
| Refus | [[00_CERVEAU_MERE/04_Conformité HALAL]] + arbitrages déjà rendus | gate religieux d'abord, Raji ensuite | les refus issus du gate sont déjà remplis (§7), ils ne se négocient pas |

### c. Test de validité d'une valeur (les 4 doivent passer)

Une valeur qui ne passe pas ces tests est décorative : elle se retire du fichier plutôt que de figurer en vitrine.

| Test | Question | Échec typique |
|---|---|---|
| **Refus** | Cette valeur a-t-elle déjà fait refuser un produit, une pratique ou une vente rentable ? | « la qualité » qui n'a jamais fait écarter un fournisseur |
| **Inverse** | Un concurrent sérieux pourrait-il revendiquer l'inverse ? | « nous respectons nos clients » — personne ne revendique l'inverse, donc ce n'est pas un positionnement |
| **Coût** | Que coûte-t-elle en euros, en délai ou en conversion ? | valeur gratuite = slogan |
| **Trace** | Où se voit-elle concrètement sur le store (page, process, ligne de CGV, réponse SAV type) ? | valeur invisible pour l'acheteur = interne, pas une valeur de marque |

### d. Cadence de mise à jour

Relecture à chaque nouvelle niche (l'identité doit tenir sans réécriture), révision de fond une fois par trimestre ou après tout arbitrage qui contredit une ligne existante. Toute modification met à jour `updated` en frontmatter.

---

## 1. État civil de la marque

| Champ | Valeur | Statut |
|---|---|---|
| Marque ombrelle (le cas échéant) | `<nom, ou "aucune — une marque par store">` | À REMPLIR |
| Modèle de nommage des stores | `<une marque par niche / déclinaison de la marque ombrelle>` | À REMPLIR |
| Raison sociale (éditeur) | `<…>` | À REMPLIR |
| Forme juridique | `<micro-entreprise / EURL / SASU / …>` | À REMPLIR |
| SIREN / SIRET | `<…>` | À REMPLIR |
| TVA intracommunautaire | `<FR… ou "franchise en base — mention obligatoire sur factures">` | À REMPLIR |
| Adresse de l'éditeur (mentions légales) | `<…>` | À REMPLIR |
| Directeur de la publication | `<…>` | À REMPLIR |
| Email de contact client | `<…>` | À REMPLIR |
| Hébergeur (mentions légales) | `<Shopify Inc. — coordonnées à recopier depuis la source officielle>` | À REMPLIR |
| Délégué / responsable RGPD | `<…>` | À REMPLIR |

> [!warning] Ces champs alimentent les mentions légales, les CGV et la politique de confidentialité de **chaque** store. Ils se recopient, ils ne se réécrivent pas store par store.

## 2. Raison d'être & mission

| Question | Réponse | Statut |
|---|---|---|
| Pourquoi cette marque existe (au-delà de « gagner de l'argent ») | `<…>` | À REMPLIR |
| Qu'est-ce qui serait perdu pour l'acheteur si elle fermait demain | `<…>` | À REMPLIR |
| Mission en une phrase (sujet + pour qui + résultat concret) | `<…>` | À REMPLIR |
| Ce qui est hors mission, même si rentable | `<…>` | À REMPLIR |

Contrainte de rédaction : la mission doit rester vraie sur une niche `<A>` et sur une niche `<B>` sans retouche. Si elle mentionne un produit, elle est trop étroite ; si elle pourrait servir à n'importe quel commerce, elle est trop large.

## 3. Valeurs

Les trois premières lignes découlent du gate religieux : elles sont **non négociables et déjà arrêtées**. Les suivantes sont à remplir par Raji et à soumettre aux 4 tests §0.c.

| Valeur | Ce qu'elle interdit concrètement | Preuve observable sur le store | Tests §0.c |
|---|---|---|---|
| **Vérité de l'information** ([[00_CERVEAU_MERE/04_Conformité HALAL]] §2-3) | avis, notes, témoignages, compteurs de ventes inventés ; specs embellies ; superlatif non prouvé | fiches produit alignées sur les données fournisseur ; absence d'avis assumée sur un store neuf | 4/4 |
| **Refus de la pression fabriquée** (HALAL §4) | compte à rebours qui se réinitialise, « plus que X en stock » non vérifié, prix barré fictif | aucun compteur artificiel ; promotions à date de fin réelle et respectée | 4/4 |
| **Transparence sur la transaction** (HALAL §6) | masquer le fonctionnement sur-commande, annoncer un délai non tenable, dissimuler les frais de port | délai réel affiché avant achat, mode de préparation expliqué en page livraison et en FAQ | 4/4 |
| `<valeur 4>` | `<ce qu'elle fait refuser>` | `<où ça se voit>` | `<refus / inverse / coût / trace>` |
| `<valeur 5>` | `<…>` | `<…>` | `<…>` |

Limite : **5 valeurs maximum**. Au-delà, aucune n'arbitre plus rien.

## 4. Positionnement

| Élément | Formulation | Statut |
|---|---|---|
| Pour qui (dénominateur commun des personas, toutes niches) | `<…>` | À REMPLIR |
| Catégorie revendiquée | `<…>` | À REMPLIR |
| Différence principale | `<…>` | À REMPLIR |
| Preuve de la différence (fait vérifiable, pas adjectif) | `<…>` | À REMPLIR |
| Anti-positionnement — ce qu'on n'est pas | `<…>` | À REMPLIR |
| Niveau de prix assumé | `<entrée de gamme / milieu / premium>` + `<justification réelle>` | À REMPLIR |

Test de solidité : remplacer le nom de la marque par celui d'un concurrent dans la phrase de positionnement. Si la phrase reste vraie, le positionnement n'existe pas encore.

## 5. Tonalité de voix — grille

Décision unique, appliquée à **tous** les stores, toutes les pages, tous les emails et toutes les annonces.

| Paramètre | Décision | Notes |
|---|---|---|
| Registre | `<familier / courant / soutenu>` | doit rester tenable sur toutes les niches visées |
| Adresse au client | `<tutoiement / vouvoiement>` | décision unique ; l'alternance page/email est un défaut, jamais un style |
| Longueur de phrase par défaut | `<courte et sèche / moyenne>` | mobile d'abord |
| Humour | `<aucun / discret / assumé>` | jamais aux dépens du client ni du produit |
| Personne employée | `<"nous" / "je" / marque à la 3ᵉ personne>` | cohérent avec la page « À propos » |
| Emoji dans la copy client | `<autorisé / interdit>` | interdit dans les pages légales dans tous les cas |
| Mots signature (5 à 10) | `<…>` | mots que la marque emploie systématiquement |
| Mots bannis | `<…>` + jargon interne, superlatifs invérifiables, « révolutionnaire », « incroyable », « n°1 » sans preuve | un mot banni trouvé en relecture = réécriture |
| Formules bannies | promesses non chiffrables, urgence artificielle, « stock limité » non vérifié | interdiction issue du gate, pas une préférence de style |
| Référence sonore | `<exemples de marques dont le ton convient, et pourquoi>` | À REMPLIR |

## 6. Promesse client

| Champ | Contenu | Ce qui la rend tenable |
|---|---|---|
| Promesse principale | `<…>` | `<contrainte fournisseur / logistique qui la garantit>` |
| Promesse de délai | `<X jours ouvrés>` — plafond absolu **30 jours**, annoncé avant achat | délai constaté auprès du fournisseur, pas délai espéré |
| Promesse de prix | prix **TTC** affiché, frais de port annoncés avant le checkout | obligation FR/EU + [[00_CERVEAU_MERE/05_SHIP GATE]] § CRO |
| Promesse de retour | rétractation **14 jours** (droit conso EU), procédure et frais annoncés | politique de retour réellement appliquée |
| Promesse de garantie | `<durée et périmètre réels>` | garantie réellement honorée, jamais décorative |
| Ce qu'on ne promet jamais | résultat individuel, effet santé, gain financier, délai plus court que le délai constaté | règles Meta/Google sur allégations santé et finance + HALAL §2 |

## 7. Ce que la marque refuse de faire

Colonnes remplies pour les refus issus du gate ; les lignes `<…>` sont les refus propres à Raji.

| Pratique refusée | Motif | Alternative licite appliquée |
|---|---|---|
| Faux avis, notes ou témoignages | mensonge ([[00_CERVEAU_MERE/04_Conformité HALAL]] §3) | garantie réelle, démonstration produit honnête, transparence sur l'absence d'avis |
| Compteur d'urgence ou de rareté non adossé à un fait | mensonge (HALAL §4) | promotion à date de fin réelle et tenue, stock réellement limité annoncé tel quel |
| Prix barré n'ayant jamais été pratiqué | mensonge + pratique commerciale trompeuse (droit conso EU) | prix barré uniquement s'il a réellement été appliqué, avec la période d'application |
| Visage d'homme visible sur une image ou une créa | interdit (HALAL §5) | produit seul, mains, plans d'objets, silhouette de dos sans visage, voix off, texte animé |
| Présence d'une femme sur une image ou une créa | interdit (HALAL §5) | mêmes alternatives ; toute banque d'images est filtrée avant usage |
| Délai annoncé au-delà de 30 jours, ou non tenu | contraire au modèle Salam (HALAL §6) | ne pas référencer le produit tant que le fournisseur ne tient pas le délai |
| Dissimulation du fonctionnement sur-commande | opacité (HALAL §6) | mention explicite en page produit, page livraison, FAQ et email de confirmation |
| Contrefaçon, « inspiré de », logo imité | interdit (HALAL §1) + illégal | sourcing sans marque tierce |
| Allégation santé ou financière non étayée | interdit par les politiques Meta/Google et par le droit conso | bénéfice d'usage descriptif et vérifiable |
| `<refus propre à Raji>` | `<…>` | `<…>` |

## 8. Ce qui NE CHANGE JAMAIS d'une niche à l'autre

Cœur de ce fichier : la colonne « conséquence opérationnelle » est ce que chaque store doit exécuter sans re-décider.

| Constante | Conséquence opérationnelle sur chaque store | Vérifiée par |
|---|---|---|
| Le gate religieux prime sur toute considération commerciale | aucune section, aucune créa, aucune promo ne passe si elle ment | [[00_CERVEAU_MERE/04_Conformité HALAL]], veto |
| Ordre d'arbitrage HALAL > Brand > CRO > SEO > Perf | un conflit se tranche par le plus haut, sans négociation | orchestrateur, § arbitrage |
| Vérité de chaque chiffre affiché | tout chiffre publié trace vers une source réelle (fournisseur, commande, analytics) | [[00_CERVEAU_MERE/05_SHIP GATE]] § HALAL |
| Absence de pression fabriquée | zéro compteur artificiel, zéro rareté non vérifiée, zéro prix barré fictif | idem |
| Règle image | zéro visage d'homme visible, aucune femme, produit fidèle | idem |
| Transparence sur-commande + délai ≤ 30 j | mêmes mentions aux mêmes endroits sur tous les stores | idem |
| Socle légal FR/EU | mentions légales, CGV, rétractation 14 j, politique de confidentialité RGPD, bannière cookies conforme, prix TTC | [[00_CERVEAU_MERE/05_SHIP GATE]] § Brand |
| Tonalité de voix (grille §5) | même registre, même adresse au client, mêmes mots bannis partout | relecture de copy |
| Valeurs §3 et refus §7 | mêmes arbitrages produit et marketing d'une niche à l'autre | revue de catalogue |
| Identité de l'éditeur §1 | mêmes coordonnées légales sur tous les stores | pages légales |
| Qualité de preuve admise | garantie, badges de paiement réels, démonstration honnête — rien d'autre | fiche produit |

> [!danger] Test d'appartenance
> Une ligne n'entre dans ce tableau que si sa violation sur **un seul** store constitue un problème sur **tous** les stores. Sinon, elle relève du brief de niche, pas de l'identité.

## 9. Ce qui change par niche (hors périmètre de ce fichier)

| Élément variable | Où il est décidé |
|---|---|
| Persona, douleurs, objections, vocabulaire exact | brief de la niche |
| Angle marketing, niveau de conscience, sophistication | brief de la niche |
| Prix, bundle, garantie chiffrée, mécanisme de promotion | brief de la niche |
| Direction artistique, palette, typographie | blueprint du store |
| Canaux d'acquisition et budget | plan de lancement de la niche |
| Nom commercial du store, domaine | fiche de la niche |

Ce fichier ne recopie aucun de ces éléments : il ne contient que le constant.

## 10. Anti-patterns

1. **Valeur décorative** — inscrite parce qu'elle sonne bien, jamais utilisée pour refuser quoi que ce soit. Correction : appliquer les 4 tests §0.c, supprimer ce qui échoue.
2. **Identité inventée pour combler un vide** — mission ou histoire de marque écrite faute de réponse de Raji. Un champ vide est un état valide ; une identité fictive est un mensonge qui se propage jusqu'à la page « À propos ».
3. **Positionnement interchangeable** — la phrase reste vraie avec le nom d'un concurrent (test §4).
4. **Voix qui dérive** — tutoiement en page produit, vouvoiement en email, humour dans les CGV. Une seule grille §5 pour tous les stores.
5. **Promesse calquée sur l'envie commerciale** — délai, garantie ou résultat annoncés sans que la logistique ou le fournisseur les garantissent. La promesse suit la réalité, jamais l'inverse.
6. **Refus repris comme « bonne pratique » optionnelle** — les refus du §7 issus du gate ne sont pas des préférences, ils ne se négocient pas au motif d'un test de conversion.
7. **Fichier gonflé de spécifique** — persona, prix ou palette recopiés ici. Ce fichier perd alors sa fonction d'ancre.
8. **Mise à jour silencieuse** — modification d'une valeur ou d'un refus sans mettre `updated` à jour, alors que les stores déjà en ligne appliquent l'ancienne version.

## 11. Definition of done

- [ ] §1 complet, incluant SIREN/SIRET, TVA et hébergeur — les mentions légales de n'importe quel store peuvent être générées à partir de ce seul tableau.
- [ ] §2 rempli, mission vraie sur au moins deux niches différentes sans retouche.
- [ ] §3 : 5 valeurs maximum, chacune passant les 4 tests §0.c, avec preuve observable renseignée.
- [ ] §4 : la phrase de positionnement échoue au test de substitution du nom d'un concurrent.
- [ ] §5 : registre, adresse au client, mots signature et mots bannis arrêtés — aucune case `<…>`.
- [ ] §6 : chaque promesse a une colonne « ce qui la rend tenable » adossée à un fait fournisseur ou logistique, délai ≤ 30 jours.
- [ ] §7 : refus du gate conservés intacts, refus propres à Raji ajoutés avec leur alternative licite.
- [ ] §8 : chaque ligne passe le test d'appartenance (violation sur un store = problème sur tous).
- [ ] Aucun champ marqué `À REMPLIR` restant, ou liste des manques explicitement assumée en tête de session.
- [ ] `updated` en frontmatter à la date de la dernière modification réelle.
