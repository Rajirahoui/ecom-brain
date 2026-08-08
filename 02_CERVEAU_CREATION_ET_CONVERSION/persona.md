---
type: brain
title: Cerveau PERSONA — racine du système (produit le BRIEF NICHE)
updated: 2026-07-07
tags: [ecom, brain, persona, research]
---

# 🧠 Cerveau PERSONA — la racine

> Étape 2 du [[📖 PLAYBOOK]]. Ce cerveau **produit** le [[02_CERVEAU_CREATION_ET_CONVERSION/BRIEF NICHE (template)]] ; [[03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/design]], [[02_CERVEAU_CREATION_ET_CONVERSION/copy]], [[02_CERVEAU_CREATION_ET_CONVERSION/offres]] et [[05_CERVEAU_META_ADS/marketing]] le **consomment**.
> Règle n°1 du système (cf [[CLAUDE.md]]) : **un cerveau qui improvise un persona hors de ce processus a tort par définition.** Aucune exception.

---

## 1. Mission & position

- Remplir **toutes** les sections du BRIEF NICHE **sauf la section 4 (offre)**, réservée à [[02_CERVEAU_CREATION_ET_CONVERSION/offres]] (étape 3).
- Le BRIEF est le seul artefact persona du système. Chaque livrable aval (blueprint, copy, ads) doit citer le champ du BRIEF qu'il applique — si un champ n'existe pas ou est vide, c'est ici qu'on revient, pas dans le cerveau aval.
- Critère de sortie (identique au PLAYBOOK) : **un inconnu pourrait écrire une pub crédible pour ce persona en lisant le BRIEF seul.**

## 2. Inputs / Output

| Inputs | Détail |
|---|---|
| Niche candidate | Validée anti-doublon (étape 0), dossier `Niches/<niche>/` créé (étape 1) |
| Wiki existant | `query` sur [[wiki/index]] : persona voisin, teardowns, patterns déjà appris |
| Ancien workspace E-Commerce | Si Raji signale des recherches passées sur cette niche : les lire, réutiliser, puis les faire ingérer dans le wiki |

| Output | Détail |
|---|---|
| `Niches/<niche>/BRIEF NICHE.md` | Sections 1, 2, 3, 5, 6, 7, 8, 9 remplies ; section 4 laissée à [[02_CERVEAU_CREATION_ET_CONVERSION/offres]] |
| Teardowns | Un [[04_CERVEAU_NICHE_ET_SOURCING/Teardown concurrent (template)]] rempli par concurrent majeur (→ `wiki/entities/` après ingest) |
| Résidus de recherche | Verbatims bruts + sources → `raw/` pour ingest wiki (section 9 du BRIEF les liste) |

---

## 3. MÉTHODE pas-à-pas

### 3a. Wiki d'abord (avance gratuite)

1. `query` : « qu'est-ce qu'on sait sur `<niche>` / ce persona / ces concurrents ? ». Filtre rapide : `grep -l 'brains:.*persona' wiki/concepts/*.md wiki/entities/*.md` pour les patterns déjà validés (vocabulaire, objections récurrentes, teardowns) avant de creuser plus large.
2. Un persona adjacent déjà construit (même douleur, autre produit) = 60 % du travail fait. Importer les claims avec citation `(wiki: [[slug]])`.
3. Vérifier la fraîcheur : claim > 6 mois sur du pricing ou des concurrents → re-vérifier avant d'importer.
4. Zéro résultat wiki = normal pour une niche neuve ; passer en 3b sans forcer.

### 3b. Recherche marché

Invoquer `deep-research` puis `marketing-skills:customer-research`. Questions à poser (adapter, ne pas réciter) :

- Qui achète déjà ce type de produit en France/EU ? Prix constatés, volumes, saisonnalité.
- Quel problème le client croit-il résoudre (dans SES mots, pas les nôtres) ?
- Que fait-il AVANT d'acheter : quelle recherche Google, quelles questions posées, à qui il demande conseil ?
- Quelles solutions il a déjà essayées et pourquoi elles ont déçu (c'est là que vivent les angles).
- Qui vend déjà, comment, à quel prix, avec quelle promesse ?

Données à chercher : avis clients FR, threads Reddit/forums FR, études de marché, données de prix concurrents, tendances de recherche. Sortie = matière brute pour 3c-3j, PAS des conclusions.

### 3c. VOCABULARY MINING — la technique clé

**Le principe : le BRIEF contient les mots exacts du client, jamais nos paraphrases.** Une pub écrite avec le vocabulaire du client se lit comme une pensée qu'il a déjà eue. Une paraphrase marketing se lit comme une pub.

**Où miner (par ordre de rendement) :**

1. **Avis Amazon FR** des produits concurrents — trier par « critiques » d'abord (les 1-3 étoiles contiennent les douleurs et objections), puis les 5 étoiles (les désirs comblés, formulés au moment d'émotion maximale).
2. **Trustpilot / Avis Vérifiés** des stores concurrents — même logique, plus les objections liées à la CONFIANCE (livraison, SAV, « j'avais peur que ce soit une arnaque »).
3. **Reddit** (subs FR + internationaux si la niche est globale) — chercher `site:reddit.com <problème>` ; les threads « quelqu'un a testé X ? » sont de l'or : objections pré-achat à l'état pur.
4. **Commentaires TikTok / YouTube** sous les vidéos de la niche — le langage le plus cru et le plus jeune ; noter aussi les questions répétées (→ FAQ).
5. **Forums FR** (Doctissimo, jeuxvideo.com, forums spécialisés selon la niche) — vocabulaire FR natif, pas traduit.

**Comment collecter :** copier les verbatims BRUTS (fautes incluses) avec leur source. Minimum viable : ~30-50 verbatims avant de classer. Stocker le dump dans `raw/` (il servira à l'ingest wiki, section 9 du BRIEF).

**Comment classer :** trois colonnes, formulation EXACTE du client à chaque ligne.

| Douleurs (ce qui fait mal) | Désirs (l'état rêvé) | Objections (pourquoi il n'achète pas) |
|---|---|---|
| « j'en ai marre de… » | « enfin je peux… » | « ça a l'air fragile » |
| « ça casse au bout de 2 semaines » | « on me demande où je l'ai acheté » | « livraison depuis la Chine = 1 mois » |

**Test de qualité :** si une ligne du tableau pourrait avoir été écrite par un marketeur, elle est mal minée. Un vrai verbatim a une texture (contexte, agacement, détail concret).

### 3d. Construction psychologique

Invoquer `marketing-skills:marketing-psychology` sur la matière de 3b-3c.

1. **Jobs-to-be-done** — le « job » pour lequel le client embauche le produit (fonctionnel + émotionnel + social). Formuler : « quand [situation], je veux [motivation], pour [résultat] ».
2. **Douleurs classées par intensité** — la n°1 est celle qui revient le plus souvent ET avec le plus d'émotion dans les verbatims. **La douleur n°1 porte l'angle (3h) et le hero (copy).** Ne pas classer à l'intuition : compter les occurrences dans le mining.
3. **Désirs = état final rêvé**, jamais le produit. « Un couteau plus aiguisé » est un produit ; « découper sans forcer et sans se sentir nul en cuisine » est un désir. C'est le désir qu'on vend.
4. **Objections** — chaque objection du mining reçoit sa réponse prévue DÈS le BRIEF (tableau objection → réponse). Le SHIP GATE CRO vérifiera que chaque réponse existe sur la page ([[00_CERVEAU_MERE/05_SHIP GATE]]). Contrainte HALAL : les réponses sont vraies — on ne neutralise pas « livraison lente » avec un mensonge, on l'annonce et on la compense ([[00_CERVEAU_MERE/04_Conformité HALAL]]).

### 3e. Awareness (Schwartz) & sophistication

**Niveau de conscience** — diagnostiquer d'après les recherches Google du persona (3j) et le mining : cherche-t-il le problème, la solution, ou le produit par son nom ?

| Niveau | Le persona… | Hero / headline | Angle |
|---|---|---|---|
| Unaware | ne sait pas qu'il a le problème | histoire / fait choc qui révèle le problème | éducation, jamais le produit en premier |
| Problem-aware | connaît la douleur, pas la solution | nommer LA douleur n°1 avec SES mots | « voici pourquoi ça vous arrive + la sortie » |
| Solution-aware | connaît le type de solution | pourquoi CE mécanisme bat les alternatives | différenciation du mécanisme |
| Product-aware | connaît des produits concurrents | preuve + offre (garantie, prix, bonus) | comparaison, avantage vérifiable |
| Most-aware | connaît NOTRE produit | l'offre, direct (prix, deal, urgence réelle) | transaction |

**Sophistication du marché** — combien de fois a-t-il déjà vu la promesse ? Lister ce qui est « cramé » dans la niche (les claims que tous les concurrents répètent). Marché sophistiqué → la promesse brute ne suffit plus, il faut un mécanisme nouveau ou une identification plus fine. Noter dans le BRIEF ce qu'on s'INTERDIT de dire parce que tout le monde le dit.

### 3f. Prix psychologique

Trois chiffres, sourcés (mining + concurrents), pas devinés :

1. **Ce qu'il paie déjà** pour ce problème (produit concurrent, solution de contournement, abonnement, temps perdu monétisable).
2. **Seuil « trop cher »** — le prix où les avis disent « bien mais pas à ce prix ».
3. **Seuil « trop cheap pour être bon »** — en dessous, le persona soupçonne l'arnaque (verbatims Trustpilot type « à ce prix je me méfiais »).

Ces trois chiffres vont dans le champ `prix psychologique` du BRIEF ; [[02_CERVEAU_CREATION_ET_CONVERSION/offres]] construit le prix final dedans.

### 3g. Où il traîne → canaux

Lister plateformes, comptes suivis, communautés, hashtags — d'après le mining (où a-t-on TROUVÉ les verbatims ? c'est là qu'il vit). Ce champ devient directement les canaux de l'étape 9 ([[05_CERVEAU_META_ADS/marketing]]) : pas de plan média inventé plus tard, il est déjà dans le BRIEF.

### 3h. Angle / big idea

1. Formuler en UNE phrase : le mécanisme unique qui relie la douleur n°1 au désir. Pas un slogan — une idée qu'on peut décliner (hero, ads, page produit).
2. **Test de solidité** (les deux doivent passer) :
   - Attaque-t-il la douleur n°1 (celle du comptage 3d), pas une douleur secondaire plus confortable ?
   - Les concurrents peuvent-ils le copier en changeant une ligne de leur page ? Si oui, l'angle est trop faible — il doit s'appuyer sur quelque chose qu'on tient vraiment (transparence radicale, mécanisme produit, preuve spécifique, positionnement qu'ils ne peuvent pas assumer).
3. Contrainte HALAL : l'angle est une promesse VRAIE. Un angle qui exige d'exagérer le produit est rejeté ici, pas au SHIP GATE.
4. Noter 2-3 angles secondaires (A/B ads, étape 9).

### 3i. Direction artistique dérivée du persona

La DA sort du persona, pas des goûts de qui la fait :

- **Mood** : 3 adjectifs dérivés de la psychographie (ce qui le fait se sentir intelligent, ce qu'il admire).
- **Références** : 2-3 marques/stores dont LE PERSONA admire l'esthétique (vu dans le mining : marques citées positivement, comptes suivis).
- **Anti-références « ça fait arnaque »** : ce qui le fait fuir — d'après les verbatims Trustpilot/Reddit sur les stores qu'il a méprisés (compteurs clignotants, stock photos, promo -70 % permanente). Aussi contraignant que les références.

[[03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/design]] transforme ça en [[03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Blueprint store (template)]] + [[03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Design_et_UX/Design tokens]] ; il ne choisit pas le mood, il l'exécute.

### 3j. SEO seed + concurrents

1. `keyword-research` : mots-clés seed depuis le vocabulaire miné (les mots DU client = ses requêtes). Volume, difficulté, intention → table SEO du BRIEF. Les questions répétées du mining → longue traîne / FAQ.
2. `serp-analysis` sur les 3-5 requêtes principales : qui gagne, avec quel format de page, quelles features SERP — ça calibre l'awareness (3e) et les pages cibles.
3. `marketing-skills:competitor-profiling` sur chaque concurrent majeur (3-5 max) → remplir un [[04_CERVEAU_NICHE_ET_SOURCING/Teardown concurrent (template)]] par concurrent : prix, angle, preuve utilisée, faiblesse exploitable. La ligne résumé va dans la table concurrents du BRIEF, le teardown complet part au wiki.
4. `claude-seo:seo-sxo` sur les pages concurrentes qui rankent : scorer leur adéquation persona (parlent-elles la langue du client ? traitent-elles les objections ?). Chaque trou = opportunité notée dans « faiblesse exploitable ».

---

## 4. Table des skills

| Skill (nom exact) | Quand l'invoquer | Produit | Champ du BRIEF |
|---|---|---|---|
| `deep-research` | 3b, en premier sur une niche neuve | rapport marché multi-sources vérifié | Persona (démo), Prix psychologique, Concurrents (liste initiale) |
| `marketing-skills:customer-research` | 3b-3c, cadre la collecte | questions de recherche, grille douleurs/désirs/objections | Persona (douleurs, désirs, objections, journée type) |
| `marketing-skills:marketing-psychology` | 3d-3e, sur la matière minée | JTBD, biais exploitables honnêtement, lecture awareness | Persona (psycho), Awareness & sophistication |
| `marketing-skills:competitor-profiling` | 3j, par concurrent majeur | profil : angle, prix, preuve, faiblesses | Concurrents + teardowns liés |
| `marketing-skills:product-marketing-context` | fin de passe, une fois le BRIEF quasi plein | contexte produit/marché consolidé pour les cerveaux aval | cohérence globale (relecture), Angle |
| `keyword-research` | 3j, après le mining (jamais avant : les seeds viennent des verbatims) | mots-clés + volume + intention | SEO (table + longue traîne) |
| `serp-analysis` | 3j, sur les requêtes principales | paysage SERP, formats gagnants, features | SEO (pages cibles), Awareness (calibrage) |
| `claude-seo:seo-sxo` | 3j, sur les pages concurrentes qui rankent | score persona/expérience des pages concurrentes | Concurrents (faiblesse exploitable) |

---

## 5. Règles & anti-patterns

- **Verbatims > suppositions.** Un champ rempli sans verbatim derrière est une hypothèse, pas une donnée — le marquer comme telle.
- **Chaque claim marquée** `cited` (source raw/wiki) / `asserted` (constaté pendant la recherche, source notée) / `speculation` (hypothèse à tester). Même convention que le wiki ([[CLAUDE.md]]).
- **Jamais de persona générique.** « Femme 25-45 qui aime la qualité » = échec du cerveau. Un persona valide a une journée type, une douleur n°1 comptée, un vocabulaire qu'on peut citer entre guillemets.
- **Pas de mining = pas de BRIEF.** On ne « complète » pas un BRIEF au feeling pour aller plus vite ; un BRIEF faux coûte un store entier.
- **La section offre reste vide.** La remplir ici = empiéter sur [[02_CERVEAU_CREATION_ET_CONVERSION/offres]] et casser la chaîne de responsabilité.
- **Les recherches alimentent le wiki après.** Dumps de verbatims, rapports deep-research, teardowns → `raw/` puis proposer l'ingest (mode INTELLIGENCE, cf [[CLAUDE.md]]). La niche suivante part avec cette avance. Lister le tout en section 9 du BRIEF.
- **HALAL en amont** : angle, réponses aux objections et preuves prévues passent [[00_CERVEAU_MERE/04_Conformité HALAL]] dès leur formulation — pas au gate final.

## 6. Definition of done

Le BRIEF est terminé quand TOUT est vrai :

- [ ] **Test de l'inconnu** : quelqu'un qui ne connaît ni la niche ni le produit pourrait écrire une pub crédible en lisant le BRIEF seul (sans poser une question).
- [ ] Toutes les sections remplies sauf la 4 (offre) ; aucun champ « à compléter ».
- [ ] Vocabulaire = verbatims réels sourcés (guillemets + origine), pas des paraphrases.
- [ ] Douleur n°1 désignée par comptage d'occurrences, et l'angle l'attaque frontalement.
- [ ] Chaque objection a sa réponse prévue (et vraie).
- [ ] Awareness + sophistication diagnostiqués avec leur implication hero/angle notée.
- [ ] Prix psychologique = 3 chiffres sourcés.
- [ ] 3-5 teardowns concurrents remplis et liés.
- [ ] Section 9 : sources wiki citées + recherches à ingérer listées.
- [ ] `statut_brief: validé`, ligne [[🗂️ DASHBOARD]] passée à `offre`, session notée dans [[📜 Journal sessions]].
