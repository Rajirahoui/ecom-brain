---
name: copy-qa-voice
description: "Contrôle qualité de toute copy créative avant publication — détecter et réécrire les tics d'écriture IA (vocabulaire, inflation, parallélismes négatifs, triplets lisses, tirets cadratins, transitions balisées, questions rhétoriques, intimité fabriquée, attributions vagues), appliquer la kill list canonique, respecter la voix de la marque et l'exemption des verbatim clients, test de lecture à voix haute, version parlée vs écrite. Lint éditorial ligne à ligne [S-EVO] : les 3 checks (visuel, falsifiable, seul à pouvoir le dire), lisibilité Hemingway grade ≤ 6, règle de la pause (« take a breather »). Méthode en deux couches (lint mécanique FR/EN par script, puis jugement par un relecteur indépendant) avec format de verdict. À utiliser sur… Triggers : \"relis\", \"ça sonne IA\", \"ça fait robot\", \"QA copy\", \"voice check\", \"kill list\", \"relecture\", \"tics d'écriture\", \"ça sonne faux\", \"3 checks\", \"Hemingway\", \"grade 6\", \"trop complexe\", \"take a breather\", \"relis avec un œil frais\", \"claim vide\"."
---

# QA voix — est-ce que ça sonne comme une personne ?

La stratégie peut être juste et la copy perdre quand même : une idée solide portée par une voix qu'aucun humain n'emploie. Le lecteur ne sait pas toujours dire pourquoi une phrase sonne générée, mais il le sent, et ça coûte confiance et performance. Les tics sont un inventaire fini, et la plupart sont détectables mécaniquement.

**Périmètre** : livrables créatifs uniquement (hooks, scripts, statics, textes principaux, natives, headlines de pages, répliques dans les prompts vidéo). Jamais sur les briefs, docs de contexte, prompts ou analyses.

## Méthode : lint, puis jugement (l'ordre compte)

1. **Couche 1 — scan mécanique** : `python3 scripts/voice-lint.py <fichier> --lang fr|en|both`. Il détecte les tics de forme, ligne par ligne, avec un score de densité. Il ne se négocie pas.
2. **Couche 2 — jugement** par un relecteur **qui n'a pas écrit le texte** (sous-agent avec `references/agent-relecture-voix.md`, ou humain) : quels signaux sont réels, ce que le script ne voit pas (registre qui dérive, grammaire trop propre pour être dite, rythme uniforme, empreinte de marque absente), et la réécriture ligne par ligne. **Le relecteur réécrit des lignes, jamais la stratégie** : format de hook, beats du framework, claims et verbatim sourcés sont porteurs et restent.

Un signal se corrige en réécrivant la ligne dans le registre de la marque (profil de voix, winners), **pas** en remplaçant le mot par son synonyme (« révolutionnaire » → « innovant » échange un tic contre un autre).

`[S-EVO]` **Les deux couches ne changent pas** (lint mécanique puis jugement indépendant, ordre et format de verdict inchangés), et la kill list n'est pas touchée. L'intégration EVOLVE s'y branche ainsi : la **règle de la pause** précède la couche 1 (côté auteur) ; la **lisibilité** (grade ≤ 6) se mesure avec un outil externe avant et après réécriture ; les **3 checks** sont passés ligne par ligne en couche 2, par le relecteur. Voir la section « Lint éditorial ligne à ligne ».

## Les familles de tics

1. **Vocabulaire IA** — densité, pas mot isolé. FR : découvrez, plongez, sublimez, révolutionnaire, incontournable, véritable allié, exceptionnel, savamment… EN : elevate, unlock, seamless, game-changer, delve, showcase…
2. **Inflation d'importance** — « joue un rôle clé », « change la donne », « s'impose comme », « marque un tournant ».
3. **Parallélisme négatif et triplet lisse** — « ce n'est pas seulement X, c'est Y », « non seulement… mais aussi », « pas X, pas Y, juste Z », « doux, net et lumineux » (trois éléments de même poids).
4. **Queues de participe et évitement de la copule** — « …, garantissant un confort optimal » ; « dispose de », « offre une large gamme » là où « est / a » suffit.
5. **Attribution vague** — « les experts s'accordent », « des études montrent » : à la fois tic et risque de conformité. Une affirmation porte sa source réelle ou disparaît.
6. **Registre brochure** — « savoir-faire d'exception », « au cœur de », « conçu avec soin ».
7. **Tics de mise en forme** — tirets cadratins (bannis en copy publicitaire), gras mécanique, puces là où une phrase suffit, guillemets mélangés, chute de type « conclusion ».
8. **Transitions balisées et questions rhétoriques** — « mais voici le truc », « le meilleur dans tout ça ? », « le résultat ? », « dites adieu à… dites bonjour à… », « c'est là que [produit] entre en jeu ». La question que le locuteur se pose et à laquelle il répond aussitôt est l'un des plus gros tics ; seule exception : un hook délibérément construit comme une vraie question au spectateur.
9. **Raclement de gorge et intimité fabriquée** — « dans un monde où », « à l'heure où », « soyons honnêtes », « je vais être franche » ; « que vous soyez X ou Y » (nomme tout le monde, ne touche personne). Une vraie personne ouvre sur la confession, pas sur la demande d'en faire une.
10. **Variation élégante** — « le sérum… la formule… le soin… le produit » : la répétition est la façon humaine de souligner.

## Kill list canonique (toutes marques)

1. Tic rythmique « Ce n'est pas X. C'est Y. » en chute, et « Pas X. Pas Y. Juste Z. » — **bannis**. Le **recadrage du faux coupable** reste autorisé comme argument : une fois par pièce, formulé naturellement (« Le vrai problème, c'est Y » ; « Ce n'était pas X : c'était Y ») — conflit C11.
2. Tirets cadratins dans la copy publicitaire.
3. « Et c'est tout. » / « That's it. » comme chute d'emphase.
4. Vocabulaire marketing IA (sauf si un client l'a réellement dit — verbatim).
5. « Dites adieu à… / dites bonjour à… » dans la même ligne ; « ne cherchez plus ».
6. Avis, chiffres, presse, experts inventés ; formats de faux UI (avis, tweet, notes) uniquement avec des citations réelles.
+ la kill list propre à la marque (`brand-dna` §11).

## La discipline anti-faux-positifs (porteuse)

- **Un mot signalé n'est pas un verdict ; le regroupement l'est.**
- **Les verbatim clients sont exemptés — selon le registre.** À l'écrit, le verbatim part tel quel, mot signalé compris. À l'oral, l'exemption couvre le **vocabulaire** du client, pas sa cadence tapée : un avis écrit collé tel quel comme réplique parlée sonne faux ; on le **voise** (mêmes mots pour le problème, la partie du corps, la sensation ; cadence de bouche, hésitations là où la pensée tourne).
- **Le corpus de la marque prime sur l'inventaire** : si ses winners utilisent réellement un motif de la liste, le profil de voix le consigne et gagne.
- **Les humains écrivent de plus en plus comme les modèles** : d'où la logique de densité et de motif, jamais le piège sur un mot.
- **Propre mais générique = échec résiduel.** Un texte sans tic écrit sans contexte de marque ne sonne comme personne : le problème est en amont (profil de voix mince) ; la solution est plus de corpus, pas plus de nettoyage.

## Oral vs écrit (scripts)

- **Test de lecture à voix haute** à vitesse de jeu : ce qui ne se dit pas naturellement ne se lit pas naturellement.
- Phrases de longueurs variées ; respirations ; une hésitation là où la pensée tourne (pas partout).
- Un corps humain, des objets nommés, un moment précis plutôt que des abstractions.
- Les répliques d'un prompt vidéo IA obéissent aux mêmes règles (`prod-ai-video`).

## Lint éditorial ligne à ligne — 3 checks, lisibilité, pause `[S-EVO]`

`[PRINCIPE]` Le lint de tics répond à « est-ce que ça sonne comme une personne ? ». EVOLVE ajoute une seconde question : **« est-ce que cette ligne travaille ? »** Une ligne peut être parfaitement humaine et ne rien dire (« Nothing said well is still nothing »). Une ligne publiable passe **les deux** contrôles. Ces contrôles s'ajoutent à la kill list et à la discipline anti-faux-positifs ; ils ne les remplacent ni ne les assouplissent.

### Les 3 checks, ligne par ligne `[HEURISTIQUE]`

Contrôles de pattern, pas des règles absolues : 3 non = probablement mauvais ; 3 oui = probablement une copy qui scale. À passer sur les **lignes porteuses** (hook, headline, claim, lignes du hold) `[INFÉRENCE]`. Référence de méthode : `copy-structures` §6.1.

| Check | Question | Signal d'échec | Action du relecteur |
|---|---|---|---|
| **1. Visuel** | Peut-on se représenter la ligne ? | Mots abstraits (« optimize process », « value proposition », « best practice », « expérience unique ») | Réécrire la ligne avec l'objet, le geste ou la scène concrète du client |
| **2. Falsifiable** | Peut-on dire que c'est vrai ou faux ? | Opinion, superlatif (« unmatched power », « le meilleur ») | Remplacer par un fait **présent dans une source fournie** ; sinon `[À VÉRIFIER — source requise]` |
| **3. Seul à pouvoir le dire** | Un concurrent pourrait-il signer la ligne ? | Test du remplacement : le nom du plus gros concurrent colle sans que rien ne change | **Signaler en CONFLITS** (positionnement, mécanisme) : ne pas réécrire |

Limites de périmètre, alignées sur la règle existante « le relecteur réécrit des lignes, jamais la stratégie » :
- Le relecteur **ne crée jamais un fait** (`REGLES-MAISON.md`). Un check 2 qui échoue sans fait disponible est un `[À VÉRIFIER]`, pas une réécriture.
- Un check 3 qui échoue touche le mécanisme ou la position de marque : c'est une remontée en CONFLITS, pas une correction de ligne.
- Les **verbatim clients** restent exemptés de réécriture ; ils servent même de repère (ils sont souvent visuels et falsifiables).
- Ce que la copy **communique** compte plus que ce qu'elle dit : en cas de réécriture, conserver ce que la ligne fait ressentir ou comprendre, changer les mots.
- La **compression** (« write with the delete key ») est une réécriture de ligne autorisée : retirer ce qui ne travaille pas, sans perdre le sens ni un claim sourcé.

### Lisibilité : Hemingway grade ≤ 6 `[MÉTHODE]`

- Coller chaque hook, script, static, texte principal dans **Hemingway App** et viser **grade 6 ou moins**. Le client ne veut pas un rapport de recherche ; personne ne s'est jamais plaint qu'une phrase soit trop simple.
- La **mise en forme** compte autant que les mots : le même texte en bloc peut sortir à grade 13 et aéré à grade 5.
- `[EXEMPLE EVOLVE]` « metabolic gummies » sort à un niveau postgraduate ; « gummies for your tummy » à grade 3.
- Simplifier avec l'IA est possible, mais **relire ce qu'elle rend** (jamais pris tel quel : risque de claim modifié ou de langue de modèle).
- **Tolérance au cas par cas** : un terme technique obligatoire ou une ligne scientifique peut rester au-dessus (EVOLVE a accepté un grade 9 sur une ligne scientifique en le vérifiant). Toute dérogation est **notée** dans le verdict. Les verbatim clients sont exemptés.
- Complément du test à voix haute : « Est-ce que ça aiderait un vendeur en porte-à-porte à vendre ? » Une phrase qui ne se dit pas à voix haute (« expérience fitness révolutionnaire ») est à réécrire.
- Langage du client plutôt que thésaurus : on cherche le mot réel (avis, Reddit, labels du marché), on ne remplace pas un mot par un synonyme « plus intelligent ».
- `[INFÉRENCE]` Hemingway App est un outil pensé pour l'anglais, et les sources ne donnent pas d'équivalent français chiffré. En français, appliquer l'esprit (phrases courtes, mots de tous les jours, aération) et noter « mesure non applicable » plutôt qu'inventer un grade. `voice-lint.py` ne mesure pas la lisibilité à ce jour.

### Règle de la pause — « take a breather » `[MÉTHODE]`

- Côté auteur, **avant** de soumettre à la couche 1 : écrire les brouillons le matin, faire une vraie pause (déjeuner ou une nuit), relire à froid avant d'envoyer. Ne jamais livrer un premier jet. Pour un headline, y revenir le lendemain avec la question « qu'est-ce qui n'a pas besoin d'être là ? ».
- `[EXEMPLE EVOLVE]` Ce que la pause a attrapé : « eating 1,200 calories is easy » corrigé en « eating ONLY 1,200 calories is easy » (évite un contresens qui provoque la colère) ; deux chiffres incohérents entre deux claims (68 % et 56 %) harmonisés ; une variation supplémentaire née d'un verbatim relu. Côté agence, la scriptwriter écrit jeudi ou vendredi et relit le lundi avant d'expédier.
- La pause **ne remplace pas** le relecteur indépendant (qui n'a pas écrit le texte) : elle le précède. Un texte relu à froid par son auteur reste soumis aux deux couches.

### Comment les signaux EVOLVE se reportent dans le verdict

Le **format de verdict ci-dessous ne change pas**. Les signaux éditoriaux vont dans SIGNAUX avec leur famille : `[3 checks]` (ex. `L4 : [3 checks – falsifiable] « le meilleur sérum » -> À VÉRIFIER (aucun fait fourni)`), `[lisibilité]` (grade mesuré, dérogation justifiée). Les échecs du check 3 vont dans CONFLITS.

## Profil de voix (à construire une fois par marque)

1. Rassembler 10-30 winners (ads, emails, PDP) et les meilleurs verbatim.
2. Noter : longueur moyenne des phrases, tutoiement/vouvoiement, registre (familier, expert, complice…), mots et tournures récurrents, ponctuation, emojis, ce qui est **absent** (bannis par absence).
3. Écrire 5 phrases-étalons « comme la marque » et 5 « jamais comme la marque ».
4. Ranger dans `brand-dna` §11.

## Format de verdict

```
VERDICT : publiable | à reprendre
LINT : <N> signaux, densité <D> (avant) -> <N> signaux, densité <D> (après réécritures)
SIGNAUX :
- L<ligne> : [famille] « texte » -> « réécriture dans le registre de la marque » (pourquoi, en une ligne)
- L<ligne> : [famille] « texte » -> GARDER (faux positif : verbatim / corpus marque / bruit isolé)
CONFLITS : <toute correction qui toucherait stratégie, claims ou verbatim — décrire, ne pas corriger>
RÉSIDUEL : <« aucun » | ce qui sonne encore généré et pourquoi il faut travailler en amont>
```

« Publiable » = zéro signal réel restant après réécritures ET lecture à voix haute sans accroc. Ne pas adoucir un « à reprendre » parce que c'est proche.

`[S-EVO]` S'ajoutent aux conditions de « publiable » (sans en retirer aucune) : aucune ligne porteuse ne reste à 3 non aux 3 checks sans que la remontée en CONFLITS ou en `[À VÉRIFIER]` soit traitée ; la lisibilité est à grade ≤ 6 ou la dérogation est notée ; le texte a eu sa pause avant la couche 1.

## Dépendances

S'applique après : `copy-hooks-headlines`, `copy-structures`, `copy-video-script`, `copy-native-ads`, `static-design`, les pipelines statics, les skills CRO. Profil de voix : `rech-brand-dna`. `[S-EVO]` Méthode des 3 checks, faits, compression et OCPB : `copy-structures`. Checklist pré-lancement (grade 6, claims vides, script parlé, mots du client) : `perf-ad-review-checklist`. Bridges et hold du script vidéo : `copy-video-script`.

## Limites

L'inventaire de tics dérive avec les générations de modèles : mettre à jour la liste du script et cette page ensemble. La couche mécanique est indicative ; seul le jugement tranche. `[S-EVO]` Les 3 checks sont des heuristiques de pattern, pas un score : une ligne à 3 oui peut rester fausse si le fait est mal sourcé.
