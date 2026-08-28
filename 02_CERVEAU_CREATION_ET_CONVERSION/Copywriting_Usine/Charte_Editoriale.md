---
type: gabarit
title: Charte éditoriale — gabarit (une par niche)
cerveau: CREATION
updated: 2026-08-08
tags: [voix-de-marque, copywriting, gabarit, style]
---

# 🖋️ Charte éditoriale — `<niche>`

> **Mission** — figer la voix de la marque **avant** d'écrire la première ligne, pour qu'un hero, un email de confirmation et un message d'erreur sortent manifestement de la même bouche.
> **Entrées** — BRIEF NICHE : champ `vocabulaire exact`, psychographie, awareness, direction artistique, anti-références.
> **Sortie** — `Niches/<niche>/Charte éditoriale.md`, lue avant chaque session de rédaction et opposable en relecture.
> Copier ce fichier dans le dossier de la niche et remplir les chevrons. Ce qui reste entre chevrons n'est pas rempli : un champ vide bloque l'étape 5.
> Rédaction : [[02_CERVEAU_CREATION_ET_CONVERSION/copy]] · structure de fiche : [[02_CERVEAU_CREATION_ET_CONVERSION/Copywriting_Usine/Page produit (template)]] · leviers autorisés : [[02_CERVEAU_CREATION_ET_CONVERSION/Angles_Marketing/Arguments_Psychologiques]].

```yaml
niche: <nom de la niche>
store: <nom de marque / domaine>
statut_charte: en cours | figée
date: <AAAA-MM-JJ>
source_brief: Niches/<niche>/BRIEF NICHE.md
```

---

> [!important] Règles transverses Raji du 2026-08-28 — valables sur TOUTES les niches, avant tout remplissage
> 1. **Zéro tiret cadratin (—) dans la copy du store.** C'est un marqueur d'écriture IA. On coupe la phrase (point, deux-points, virgule) au lieu de tirer un cadratin. S'applique aux fiches, home, emails, FAQ, bandeaux, alt text.
> 2. **Un bullet = une ligne.** Un bullet qui wrappe sur deux lignes est trop long : on coupe le bénéfice, pas la lisibilité. L'UI/UX prime sur la complétude du bullet ; le détail vit dans les sections, pas dans la buy box.
> 3. **Les infos logistiques sont les VRAIES données fournisseur** (délai, expédition, colis), jamais des crochets ni des exemples sur une page destinée à être vue. Source citée dans le dossier niche ; constat par commande test avant mise en ligne.

## 1. Registre et niveau de langue

| Paramètre | Valeur retenue | Justification (champ du BRIEF) |
|---|---|---|
| Niveau de langue | `<familier / courant / soutenu>` | `<psychographie : ce qui le fait se sentir intelligent>` |
| Distance | `<complice / professionnelle / experte / neutre>` | `<où il traîne, codes de la communauté>` |
| Posture de la marque | `<artisan / spécialiste / passeur / vendeur direct>` | `<direction artistique, références admirées>` |
| Émotion dominante | `<rassurer / soulager / valoriser / équiper>` | `<douleur n°1, désir>` |
| Ce qu'on ne veut surtout PAS évoquer | `<ex. dropshipping bas de gamme, argumentaire agressif>` | `<anti-références du BRIEF>` |

**Phrase-témoin** — une phrase inventée pour la charte, qui incarne la voix. Toute relecture se fait par comparaison avec elle :

> `<écrire ici une phrase de 15 à 25 mots qui sonne exactement comme la marque>`

## 2. Tutoiement ou vouvoiement — décision unique

| Champ | Valeur |
|---|---|
| Décision | `<tutoiement / vouvoiement>` |
| Justification | `<âge du persona, plateformes fréquentées, ton des concurrents qu'il respecte>` |
| Date de décision | `<AAAA-MM-JJ>` |

**La décision s'applique sans exception aux zones suivantes.** Une seule dérive suffit à trahir la marque :

| Zone | Appliqué | Note |
|---|---|---|
| Hero et pages d'accueil | ⬜ | |
| Fiches produit | ⬜ | |
| FAQ | ⬜ | |
| Boutons, libellés, microcopie | ⬜ | y compris les libellés de formulaire |
| Panier et tunnel de paiement | ⬜ | |
| Messages d'erreur et états vides | ⬜ | zone la plus souvent oubliée |
| Emails transactionnels | ⬜ | |
| Séquence de bienvenue et emails marketing | ⬜ | |
| Publicités et réseaux sociaux | ⬜ | rupture de registre = rebond après clic |
| Réponses SAV | ⬜ | |
| Pages légales | s. o. | registre juridique neutre, hors décision |

**Changement de décision** : autorisé une seule fois, avant la mise en ligne, et il impose une passe de réécriture complète. Après la mise en ligne, la décision est gelée.

## 3. Mots signature

Mots et expressions **du client** (verbatims du BRIEF) que la marque adopte. Trois à sept, pas davantage — au-delà, plus rien ne ressort.

| Expression | Verbatim source (BRIEF) | Où l'utiliser | Où l'éviter |
|---|---|---|---|
| `<expression exacte>` | `<« citation », origine>` | `<hero / fiche / FAQ / ads>` | `<zone où elle sonnerait fausse>` |
| `<expression exacte>` | `<« citation », origine>` | | |
| `<expression exacte>` | `<« citation », origine>` | | |

**Nom du produit tel que le client le dit** : `<terme du client>` — retenu comme dénomination principale, y compris si le terme technique du fournisseur est différent (`<terme fournisseur>`, réservé aux spécifications).

## 4. Mots bannis

| Mot / tournure | Pourquoi | Remplacement imposé |
|---|---|---|
| `<jargon interne>` | le persona ne l'emploie jamais | `<mot du client>` |
| `<terme fournisseur>` | vocabulaire de catalogue, pas de client | `<usage concret>` |
| « solution », « gamme », « expérience client » | langue de vendeur, absente des verbatims | `<le mot concret correspondant>` |
| « révolutionnaire », « incontournable », « le meilleur » | superlatif invérifiable | fait spécifique et mesurable |
| « n'hésitez pas à », « nous avons le plaisir de » | formule creuse, allonge sans informer | supprimer |
| `<terme des anti-références du BRIEF>` | déclenche « ça fait arnaque » chez ce persona | `<formulation neutre>` |

Bannis **par règle système**, indépendamment de la niche : toute formulation d'urgence non adossée à un mécanisme réel, toute mention de chiffre de vente non compté, tout terme laissant croire à un stock ou à un délai qu'on ne tient pas.

## 5. Rythme, longueur, structure

| Paramètre | Valeur retenue | Repère de départ (à ajuster selon la niche) |
|---|---|---|
| Longueur de phrase visée | `<...>` | phrases courtes, une idée par phrase |
| Longueur de phrase maximale | `<...>` | au-delà, couper — jamais deux subordonnées empilées |
| Longueur de paragraphe | `<...>` | 2 à 4 lignes sur mobile, jamais plus sur une page de vente |
| Titres de section | `<...>` | informatifs, pas d'accroche vide |
| Titre produit | `<...>` | bénéfice + mot-clé, lisible par un humain d'abord |
| Alternance de rythme | `<...>` | une phrase très courte après deux longues, pour relancer |
| Voix | `<active exclusive / active dominante>` | la voix passive dilue la responsabilité |
| Personne | `<...>` | cohérente avec la décision §2 |

## 6. Emojis

| Zone | Autorisé | Règle |
|---|---|---|
| Titres de page et hero | `<oui / non>` | `<si oui : lesquels, combien>` |
| Corps de fiche produit | `<oui / non>` | |
| Listes de bénéfices | `<oui / non>` | si oui, un seul jeu d'emojis cohérent sur tout le catalogue |
| Objets d'email | `<oui / non>` | |
| Boutons et microcopie | non | règle système : un bouton porte un verbe, pas un pictogramme |
| Messages d'erreur | non | règle système : jamais d'emoji sur un message d'erreur |
| Pages légales | non | règle système |

Décision globale : `<sobre — aucun emoji / parcimonieux — liste ci-dessus / assumé — jeu défini>`.

## 7. Ponctuation et typographie française

| Point | Règle retenue | Détail |
|---|---|---|
| Guillemets | `<« » français / " " droits>` | les guillemets français prennent une espace insécable intérieure |
| Espaces insécables | `<appliqué / non>` | avant `? ! : ;` et à l'intérieur des guillemets français |
| Point d'exclamation | `<jamais / rare / libre>` | repère : au maximum un par page, sinon la marque crie |
| Points de suspension | `<autorisés / bannis>` | souvent un signe d'imprécision — à éviter en argumentaire |
| Tirets | `<tiret cadratin / parenthèses / virgules>` | choisir une seule incise et s'y tenir |
| Majuscules | `<...>` | jamais de mot entièrement en capitales dans le corps de texte |
| Titres | `<capitale initiale seule / capitalisation par mot>` | une seule convention sur tout le store |
| Listes à puces | `<avec / sans point final>` | convention unique, appliquée partout |
| Abréviations | `<...>` | écrire en toutes lettres par défaut |

## 8. Chiffres, unités, prix, dates

| Élément | Format retenu | Règle système |
|---|---|---|
| Prix | `<ex. 34,90 €>` | virgule décimale, espace insécable avant `€`, **TTC** obligatoire (marché FR/EU) |
| Prix barré | `<affiché / jamais>` | uniquement s'il a **réellement** été pratiqué — référence légale : plus bas prix des 30 derniers jours |
| Frais de livraison | `<...>` | annoncés avant le tunnel de paiement, jamais découverts au dernier écran |
| Unités de mesure | `<cm / mm / g / kg>` | unité collée à la valeur avec une espace insécable, jamais arrondie vers le haut |
| Dimensions | `<L × l × H>` | ordre unique sur tout le catalogue, valeurs mesurées |
| Délais de livraison | `<ex. 5 à 12 jours ouvrés>` | délai **réel**, ≤ 30 jours, identique en fiche, en FAQ et en email |
| Dates | `<ex. 12 septembre 2026>` | dates absolues, jamais « bientôt », « prochainement », « dans quelques jours » |
| Quantités et volumes de vente | `<affiché / jamais>` | uniquement des chiffres réellement comptés, avec leur date de comptage |
| Estimations | `<...>` | signalées comme estimations, avec la méthode de calcul — un ordre de grandeur n'est jamais présenté comme un fait |
| Pourcentages de remise | `<...>` | calculés sur un prix de référence réel |

## 9. Formules de CTA autorisées

Un bouton porte un **verbe** et un **bénéfice**, jamais une action système.

| Emplacement | Formule retenue | Formules interdites |
|---|---|---|
| Bouton principal fiche produit | `<...>` | « Soumettre », « Valider », « Cliquez ici », « Acheter maintenant » sans objet |
| Bouton hero | `<...>` | « En savoir plus » seul, sans destination explicite |
| Ajout au panier | `<...>` | |
| Passage au paiement | `<...>` | |
| Inscription email | `<...>` | « Je m'abonne à la newsletter » — dire ce qu'on reçoit |
| Lien secondaire (guide, tailles, livraison) | `<...>` | |
| Retour boutique depuis une page vide ou 404 | `<...>` | |

Règles système sur les CTA :

- Un objectif par page. Sur une fiche produit, un seul bouton principal, répété si la page est longue — jamais deux appels concurrents.
- Aucun CTA ne contient d'urgence non adossée à un mécanisme réel (« vite », « dernières heures » si la date de fin n'existe pas).
- Aucune case pré-cochée, aucun ajout automatique au panier : ce sont des consentements fabriqués.

## 10. Ton des messages d'erreur et des états vides

Un message d'erreur est un moment de friction : il dit **ce qui s'est passé** et **quoi faire**, dans la voix de la marque, sans accuser le client.

| Situation | Message retenu | À proscrire |
|---|---|---|
| Champ obligatoire manquant | `<...>` | « Champ requis », « Erreur 422 » |
| Adresse email mal formée | `<...>` | « Format invalide » |
| Code promo refusé | `<...>` | message qui ne dit pas pourquoi |
| Paiement refusé | `<...>` | tout message laissant croire à une faute du client |
| Produit indisponible | `<...>` | fausse promesse de retour en stock non datée |
| Panier vide | `<...>` | page nue sans lien de retour |
| Recherche sans résultat | `<...>` | « 0 résultat » seul |
| Page 404 | `<...>` | page technique par défaut du thème |
| Formulaire envoyé | `<...>` | « Merci ! » seul, sans dire ce qui se passe ensuite |

## 11. Emails transactionnels

Même voix, zéro surprise, aucune mention promotionnelle qui contredirait l'information de service.

| Email | Objet | Ton | Mentions obligatoires |
|---|---|---|---|
| Confirmation de commande | `<...>` | `<...>` | récapitulatif, montant TTC, **délai réel annoncé**, transparence sur la préparation ou la commande auprès du fournisseur |
| Expédition | `<...>` | `<...>` | transporteur, numéro de suivi, délai restant réel |
| Livraison | `<...>` | `<...>` | rappel du droit de rétractation 14 jours et de la procédure de retour |
| Retard | `<...>` | `<...>` | nouvelle date honnête, motif, option d'annulation — un retard s'annonce avant que le client le constate |
| Retour ou remboursement | `<...>` | `<...>` | étapes, délai de remboursement, qui prend en charge le retour |
| Abandon de panier | `<...>` | `<...>` | rappel factuel, aucune urgence inventée, désinscription en un clic |
| Bienvenue (message 1) | `<...>` | `<...>` | ce que la personne va recevoir, à quelle fréquence, désinscription en un clic |

## 12. Ce qui ne s'écrit jamais — règles système, non négociables

Cette section n'est pas à remplir : elle s'applique à toutes les niches.

| Interdit | Alternative licite |
|---|---|
| Avis, témoignage, note ou chiffre de vente inventé | transparence sur le lancement + garantie forte |
| Compte à rebours qui se réinitialise, « offre limitée » sans date de fin | date de fin réelle écrite, ou aucune urgence |
| « Plus que N en stock » non branché sur l'inventaire réel | affichage lu sur l'inventaire, ou rien |
| Prix barré jamais pratiqué | prix de lancement annoncé, avec la date à laquelle il montera |
| Délai annoncé plus court que le délai réel, ou supérieur à 30 jours | délai réel, identique partout |
| Dissimulation de la préparation sur commande ou de l'approvisionnement | explication en clair en FAQ et en confirmation de commande |
| Allégation de santé ou de gain financier non démontrée | bénéfice concret et vérifiable |
| Rétractation 14 jours présentée comme une faveur commerciale | mention factuelle : c'est un droit |
| Image comportant un visage d'homme visible ou une présence féminine | produit seul, mains, plans d'objets, silhouette de dos sans visage, texte animé, voix off |

---

## 13. MÉTHODE — dériver la charte depuis le champ `vocabulaire` du BRIEF

1. **Extraire les verbatims bruts** du BRIEF §1, avec leur origine. Ne rien reformuler à ce stade : la texture (fautes, familiarité, agacement) est l'information.
2. **Compter.** Les expressions qui reviennent chez plusieurs clients différents deviennent candidates aux mots signature (§3). Une expression vue une seule fois est un accident de style, pas la langue de la niche.
3. **Séparer trois registres** dans les verbatims : ce qu'il dit du *problème*, ce qu'il dit du *produit*, ce qu'il dit des *vendeurs*. Le troisième registre alimente directement les mots bannis (§4) : ce qui le fait fuir chez les concurrents.
4. **Trancher le tu/vous par observation, pas par goût** : comment les communautés où il traîne s'adressent-elles à lui ? Comment les marques qu'il admire (références du BRIEF §7) lui parlent-elles ? Noter la décision et la date (§2), puis ne plus y revenir.
5. **Fixer le nom du produit** tel que le client le dit. Si le fournisseur emploie un autre terme, celui-ci est cantonné aux spécifications techniques.
6. **Écrire la phrase-témoin** (§1) en n'utilisant que des mots présents dans les verbatims. Si elle contient un mot que le client n'emploie jamais, elle est fausse — recommencer.
7. **Relire les anti-références** du BRIEF §7 et convertir chacune en une ligne de mots bannis. Ce que le persona méprise chez les autres est ce qui coule un store neuf.
8. **Figer** : passer `statut_charte: figée`. À partir de là, toute rédaction s'y conforme et toute relecture s'y oppose.

## 14. MÉTHODE — le test de relecture à voix haute

Test final avant de déclarer un texte terminé. Il attrape ce qu'aucune relecture silencieuse ne voit.

| Étape | Ce qu'on écoute | Correction si… |
|---|---|---|
| 1. Lire le texte à voix haute, à vitesse normale | le souffle | on manque d'air avant la fin d'une phrase → couper |
| 2. Repérer les hésitations | la fluidité | on trébuche deux fois au même endroit → la construction est fautive, pas la diction |
| 3. Écouter le registre | la cohérence | une phrase sonne comme une brochure d'entreprise au milieu du reste → réécrire avec les mots signature |
| 4. Comparer à la phrase-témoin (§1) | l'identité | le passage ne pourrait pas cohabiter avec la phrase-témoin → il n'est pas dans la voix |
| 5. Test du bar | la crédibilité | on n'oserait pas dire cette phrase à quelqu'un en face → elle est trop vendeuse, trop creuse, ou fausse |
| 6. Test du client sceptique | la vérité | une affirmation appelle « prouve-le » et rien ne suit → attacher la preuve ou supprimer |
| 7. Relire les seuls boutons et messages d'erreur, à la suite | l'unité | un « tu » traîne au milieu des « vous » (ou l'inverse) → passe complète sur la microcopie |

Ce test vient **après** la passe anti-marqueurs d'écriture automatique et la passe de resserrage, jamais avant : il valide, il ne réécrit pas.

## 15. Anti-patterns

1. **Écrire avant de figer la charte** — la voix se décide alors page par page, et le store parle de six façons différentes.
2. **Charte générique** — « ton chaleureux et professionnel » ne décide rien et ne peut trancher aucune relecture. Une charte utile interdit des mots précis.
3. **Mots signature inventés par le rédacteur** — s'ils ne viennent pas des verbatims, ils viennent du jargon interne.
4. **Décision tu/vous appliquée aux pages mais pas à la microcopie** — les boutons, erreurs et emails sont la zone où la voix se casse en premier.
5. **Emojis décidés au fil de l'eau** — trois jeux d'emojis différents sur trois pages signalent l'assemblage, pas la marque.
6. **Formats de chiffres flottants** — `34,90€`, `34.90 EUR` et `34,90 €` sur le même store : détail minuscule, effet « site bricolé » immédiat.
7. **Charte modifiée après la mise en ligne sans passe de réécriture** — le store devient un mélange de deux voix, ce qui est pire que la moins bonne des deux.

## 16. Definition of done

- [ ] Tous les chevrons remplis : aucun `< >` ne subsiste dans le fichier de la niche.
- [ ] Décision tu/vous prise, datée, justifiée par le BRIEF, et cochée sur les onze zones du §2.
- [ ] Trois à sept mots signature, chacun adossé à un verbatim sourcé.
- [ ] Mots bannis renseignés, dont au moins une ligne issue des anti-références du BRIEF §7.
- [ ] Phrase-témoin écrite avec les seuls mots du client.
- [ ] Conventions de ponctuation, d'emojis, de chiffres, de prix et de dates fixées et applicables sans interprétation.
- [ ] Formules de CTA listées par emplacement, aucune formule système (« Soumettre », « Valider ») retenue.
- [ ] Messages d'erreur, états vides et emails transactionnels rédigés dans la voix, avec leurs mentions obligatoires (délai réel, rétractation 14 jours, désinscription).
- [ ] Section 12 lue et comprise comme non négociable.
- [ ] Test de relecture à voix haute (§14) passé sur un échantillon : un hero, une fiche produit, trois messages de microcopie.
- [ ] `statut_charte: figée` et fichier enregistré dans `Niches/<niche>/Charte éditoriale.md`.
