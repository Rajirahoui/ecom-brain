---
type: cerveau
title: Cerveau NICHE & SOURCING — le filtre amont
cerveau: NICHE
updated: 2026-08-15
tags: [niche, sourcing, validation, go-no-go]
aliases:
  - NICHE
  - Cerveau 04
---

# 🔎 Cerveau NICHE & SOURCING — le filtre amont

> [!abstract] Mission
> Décider **ce qui entre en usine**. Ce cerveau ne construit rien : il trie. Il transforme une idée de niche ou de produit en **verdict daté et motivé**, et n'ouvre un dossier de niche que si le produit survit à tous les étages du filtre.
> **Entrée** : une idée de niche ou de produit (une phrase suffit). **Sortie** : un verdict `GO` / `GO conditionnel` / `NO-GO`, daté, motivé, archivé — et si GO, le dossier `Niches/<niche>/` ouvert avec la fiche de validation dedans.
> Position : étapes **0 (anti-doublon)** et **1 (intake niche)** du pipeline. Rien ne passe à l'étape 2 (persona) sans verdict GO signé ici.

> [!danger] Le principe qui gouverne ce cerveau
> **Un produit n'est pas « bon » dans l'absolu : il est bon POUR UN CANAL.** Un produit qui explose sur Meta peut avoir zéro volume de recherche ; un produit à fort volume Google peut être invendable en impulsion. On ne valide donc jamais « une niche » — on valide *une niche sur un canal*, avec une grille différente selon le canal.
> Chef de rattachement : [[00_CERVEAU_MERE/00_Orchestrateur]].

---

## 1. Ce que ce cerveau possède (et lui seul)

| Il possède | Détail | Où |
|---|---|---|
| **Le droit de veto d'entrée** | aucune niche n'ouvre sans son GO | §5, §7 |
| **Les deux grilles de canal** | impulsion payante vs demande existante | §4 |
| **L'économie unitaire** | la niche est-elle solvable avant d'être belle | fiche marges |
| **La réalité fournisseur** | délai RÉEL, MOQ, incidents — la donnée qui décide du délai affichable | fiche fournisseurs |
| **Le registre des niches écartées** | mémoire des NO-GO et de leur raison | §6 |

Ce qu'il ne possède pas : le persona, l'offre, le design, la copy, les ads. Ce cerveau dit **oui/non et pourquoi**, jamais *comment on vend*.

---

## 2. Inputs / Output

**Inputs (si absents, on ne démarre pas le filtre) :**

| Input | Source | Sert à |
|---|---|---|
| Idée de niche / produit | Raji, veille, teardown, analytics d'un store existant | étage 0 |
| Canal visé (ou « à déterminer ») | Raji | étage 2 — choisit la grille |
| Registre des niches | dossiers `Niches/` + frontmatter des `_index.md` | anti-doublon |
| Données fournisseur préliminaires | recherche sourcing, échantillons, devis | étages 4-5 |

**Output — fiche de validation, format fixe** (à copier dans `Niches/<niche>/Validation niche.md` si GO, dans le registre des écartées sinon) :

```yaml
niche:            <nom>
produit_test:     <produit héros pressenti>
date_verdict:     2026-08-08
canal_evalue:     meta_tiktok | google_seo | les_deux
score_meta:       <n/max> (<%>)   # vide si non évalué
score_google:     <n/max> (<%>)   # vide si non évalué
contribution_u:   <€ par unité, source du calcul>
delai_fournisseur_reel: <j constatés, source>
verdict:          GO | GO conditionnel | NO-GO
raison:           <une phrase, factuelle>
condition_levee:  <si GO conditionnel : quoi vérifier, avant quelle date>
prochaine_etape:  persona (étape 2) | ré-examen si <donnée nouvelle> | clos
```

Règle : **un verdict sans `raison` factuelle n'est pas un verdict.** « Ça me plaît » n'est pas une raison ; « contribution unitaire négative après CAC repère » en est une.

---

## 3. L'entonnoir — sept étages, un point de sortie à chaque étage

> [!info] Ordre = coût croissant
> On tue une idée avec l'étage le moins cher qui suffit à la tuer. Ne jamais commander un échantillon avant d'avoir passé les étages 0 à 4 : c'est le meilleur moyen de payer pour apprendre ce qu'un tableur disait gratuitement.
> **Ce que « sept » compte** : les étapes de décision **1 à 7**. L'étage 0 n'en est pas une, c'est une condition d'entrée — la règle anti-doublon du § 6, qu'on passe avant d'avoir le droit de commencer. Et une lettre ou un suffixe — 3a, 3b.0, 3b, 3c — dénote un **sous-étage** du même numéro : il découpe une décision, il n'en ajoute pas.

| Étage | Question tranchée | Fichier / outil | Coût typique | Sortie si échec |
|---|---|---|---|---|
| **0** | La niche est-elle déjà en usine, ou déjà écartée ? | registre `Niches/` + `🗂️ DASHBOARD` | minutes | **DOUBLON** → stop, on rouvre l'existant |
| **1** | Le produit est-il licite et démontrable dans nos règles ? | checklist `00_CERVEAU_MERE/04_Conformité HALAL.md` | minutes | **ILLICITE / INDÉMONTRABLE** → stop définitif |
| **2** | Quel canal ce produit vise-t-il ? | §4 (carrefour) | minutes | **AUCUN canal identifiable** → stop |
| **3a** | Passe-t-il la grille impulsion ? | [[04_CERVEAU_NICHE_ET_SOURCING/Validation_Niche_Meta_TikTok/Criteres_Effet_Wow_et_Impulsion\|Grille Meta / TikTok]] | 1-3 h | score < seuil → stop ou bascule 3b |
| **3b.0** | Que pratique réellement le marché ? | [[04_CERVEAU_NICHE_ET_SOURCING/Validation_Niche_Google_SEO/Criteres_Volumes_et_Intention\|Grille Google / SEO]] § 4 (protocole G8) | ~10 min | médiane sous le plancher → **stop sans notation** |
| **3b** | Passe-t-il la grille demande existante ? | [[04_CERVEAU_NICHE_ET_SOURCING/Validation_Niche_Google_SEO/Criteres_Volumes_et_Intention\|Grille Google / SEO]] — vetos en § 2, score en § 3 | 1-3 h | un des sept vetos tombé → stop · score < seuil → stop ou bascule 3a |
| **3c** | L'économie tient-elle avec des données gratuites ? | [[04_CERVEAU_NICHE_ET_SOURCING/Sourcing_et_Fournisseurs/Epreuve_Economique_Amont\|Épreuve économique amont]] | ~30 min | échec aux deux bornes **et** après leviers → stop |
| **4** | L'économie unitaire tient-elle ? | [[04_CERVEAU_NICHE_ET_SOURCING/Sourcing_et_Fournisseurs/Fiches_Calcul_Marges\|Fiches calcul marges]] | 1 h | contribution insuffisante → stop (ou re-sourcing) |
| **5** | Un fournisseur réel tient-il le délai ≤ 30 j, et la niche porte-t-elle 15 références ? | [[04_CERVEAU_NICHE_ET_SOURCING/Sourcing_et_Fournisseurs/Contacts_Agents_et_Logistique\|Contacts, agents & logistique]] | jours (échantillon) | délai réel > 30 j → stop · moins de 15 références sourçables → stop |
| **6** | Le terrain est-il prenable face aux concurrents ? | [[04_CERVEAU_NICHE_ET_SOURCING/Teardown concurrent (template)\|Teardown concurrent]] ×2-4 | 2-4 h | terrain verrouillé sans angle → stop |
| **7** | Verdict + ouverture du dossier | §7 | minutes | — |

**Étage 1 en détail** (le seul veto qui ne se négocie jamais) : produit licite · pas de contrefaçon ni marque copiée · description vraie possible (état, matière, origine connus) · **le produit peut être montré sans visage d'homme visible et sans aucune femme à l'image** · délai annonçable ≤ 30 j · transparence sur-commande possible · paiement intégral à la commande. Un seul item impossible → l'idée meurt ici, avant toute recherche de volume.

**Étage 3b, précision** : la grille Google porte **sept** vetos et non cinq — V6 (charge émotionnelle non établie) et V7 (niche saisonnière sur ce canal) se posent avec V1-V5, avant toute notation. Et le panier passe **avant** le score : un panier réalisable sous le plancher arrête la niche ici, sans fiche de marge et sans note. Ce que 3b.0 change : ce panier ne s'estime plus, il se **mesure** — un relevé de prix concurrents, daté et portant sa requête, dont la médiane est le nombre qu'on oppose au plancher. Tant que le relevé n'existait pas, le plancher s'opposait à une impression ; il s'oppose maintenant à un nombre que n'importe qui peut rejouer. Seuils, tests de relevé et protocole : `04_CERVEAU_NICHE_ET_SOURCING/Validation_Niche_Google_SEO/Criteres_Volumes_et_Intention.md` § 2 (les sept vetos), § 3 (G8, panier) et § 4 (la méthode de relevé). Le hub oriente, il ne redonne aucun chiffre.

**Étage 3c, précision** : 3c tranche sur des **estimations gratuites** — un prix catalogue affiché, un CPC d'outil, des prix concurrents relevés — et jamais sur un devis. Il **ne remplace ni l'étage 4 ni le veto V5** : le refus économique définitif se prononce plus bas, sur des nombres qu'un fournisseur a engagés. D'où la règle qui gouverne ses sorties : **une donnée approximative n'a pas le droit de tuer seule.** Un échec à une seule borne de conversion n'arrête rien, il ouvre l'étape des leviers ; le stop exige l'échec **aux deux bornes** *et* l'échec après leviers. Bornes, coefficient, verdicts et bloc de fiche : `04_CERVEAU_NICHE_ET_SOURCING/Sourcing_et_Fournisseurs/Epreuve_Economique_Amont.md` § 2 à § 5. Le hub oriente, il ne redonne aucun chiffre.

**Étage 5, précision** : le fournisseur ne répond plus d'une seule chose. Au délai s'ajoute la **profondeur du catalogue**, parce que le modèle du vault est une niche = une marque = un store : une boutique à trois références n'est pas un store, c'est une page produit avec un menu. Google Ads peut ne pousser qu'un produit héros — le catalogue derrière doit exister quand même, sans quoi il n'y a ni menu tenable, ni maillage interne, ni seconde vente. Le seuil est de **15 références sourçables**, et les variantes comptent — assouplissement délibéré, dont le détail appartient à la méthode. Ce qui compte, ce qui ne compte pas, et ce que le relevé doit porter : `04_CERVEAU_NICHE_ET_SOURCING/Sourcing_et_Fournisseurs/Contacts_Agents_et_Logistique.md` § A2 bis. Le hub oriente, il ne redonne aucun chiffre — le 15 est ici parce qu'il est la condition elle-même, pas un seuil de méthode.

**Étage 6, précision** : un terrain « verrouillé » n'est pas un terrain occupé. Des concurrents présents = un marché qui achète. Verrouillé = *aucun angle libre* : ils sont crédibles, transparents, bien produits, et le teardown ne remonte aucune faiblesse exploitable. C'est rare — et c'est un vrai NO-GO quand ça arrive.

---

## 4. Le carrefour — quel canal, donc quelle grille

> [!warning] L'erreur la plus chère du système
> Lancer sur Meta un produit qui ne marche que sur Google (on paie pour créer une demande qui existait déjà ailleurs, à un coût absurde), ou lancer en SEO un produit d'impulsion pur (on attend six mois un trafic qui ne viendra jamais, personne ne cherche ce produit).

| Signal observé | Canal indiqué | Grille à dérouler |
|---|---|---|
| Le produit se comprend en le voyant, sans texte | impulsion | [[04_CERVEAU_NICHE_ET_SOURCING/Validation_Niche_Meta_TikTok/Criteres_Effet_Wow_et_Impulsion\|Meta / TikTok]] |
| Personne ne connaît la catégorie (donc personne ne la cherche) | impulsion | Meta / TikTok |
| Des gens tapent déjà le nom du produit ou du problème dans Google | demande existante | [[04_CERVEAU_NICHE_ET_SOURCING/Validation_Niche_Google_SEO/Criteres_Volumes_et_Intention\|Google / SEO]] |
| Achat réfléchi, comparé, panier élevé, cycle long | demande existante | Google / SEO |
| Les deux signaux présents | les deux | dérouler les **deux** grilles, arbitrer via le tableau comparatif de la grille Google |
| Aucun des deux | — | NO-GO à l'étage 2 |

Un produit peut être **rerouté** : score faible en impulsion mais volume de recherche réel → basculer sur la grille Google plutôt que jeter. L'inverse aussi. Le reroutage est une décision à noter dans la fiche de validation, pas un rattrapage silencieux.

---

## 5. Fichiers du cerveau

| Fichier | Type | Ce qu'il tranche |
|---|---|---|
| [[04_CERVEAU_NICHE_ET_SOURCING/Validation_Niche_Meta_TikTok/Criteres_Effet_Wow_et_Impulsion\|Critères effet wow & impulsion]] | méthode | grille de validation canal payant social — démonstrabilité, surprise, faisabilité créative sous contrainte HALAL, marge/CAC |
| [[04_CERVEAU_NICHE_ET_SOURCING/Validation_Niche_Google_SEO/Criteres_Volumes_et_Intention\|Critères volumes & intention]] | méthode | grille de validation demande existante — volume FR, intention, difficulté, SERP, silo · **+ tableau comparatif des deux grilles** |
| [[04_CERVEAU_NICHE_ET_SOURCING/Validation_Niche_Meta_TikTok/Lecture_Signaux_Concurrents\|Lecture des signaux concurrents]] | méthode | valider par la dépense des autres : 4 critères de produit testable (marge ×4,5, demande 3 mois, time-to-market, contenu disponible), 3 patterns de courbe d'ads, choix du marché |
| [[04_CERVEAU_NICHE_ET_SOURCING/Methode — Chasse sites de niche Google Shopping\|Chasse sites de niche Google Shopping]] | méthode | trouver, en appels API, les sites de niche dont une même annonce Shopping tourne en France depuis 90 jours avec des affichages (règle de Raji, skill `chasse-sites-niche`) |
| [[04_CERVEAU_NICHE_ET_SOURCING/Sourcing_et_Fournisseurs/Fiches_Calcul_Marges\|Fiches calcul marges]] | méthode | modèle de marge FR/EU complet, contribution unitaire, CAC max, ROAS de point mort |
| [[04_CERVEAU_NICHE_ET_SOURCING/Sourcing_et_Fournisseurs/Contacts_Agents_et_Logistique\|Contacts, agents & logistique]] | gabarit | fiches fournisseur/agent, délais RÉELS constatés, échantillons, incidents |
| [[04_CERVEAU_NICHE_ET_SOURCING/Teardown concurrent (template)\|Teardown concurrent]] | gabarit | analyse d'un concurrent — alimente l'étage 6 et, plus tard, le BRIEF NICHE |
| [[04_CERVEAU_NICHE_ET_SOURCING/Niche — index (template)\|Niche — index]] | gabarit | **record card** d'une niche, copiée en `Niches/<niche>/_index.md` à l'ouverture. Son frontmatter (`statut`, `etape_suivante`, `updated`) est la source d'état lue par la Base — le DASHBOARD ne fait que l'afficher |

Aval : le verdict GO part vers l'étape 2 du pipeline (persona), qui produit le BRIEF NICHE. Les teardowns remplis à l'étage 6 y sont réutilisés tels quels — on ne les refait pas.

---

## 6. Règle ANTI-DOUBLON (étage 0, non négociable)

1. **Avant toute recherche**, lister les niches existantes (dossiers `Niches/` + statut dans le frontmatter des `_index.md`, rendu par `Niches/Niches.base`).
2. Une niche **déjà active** → on ne rouvre pas un second dossier : on reprend le dossier existant à son étape.
3. Une niche **écartée garde sa ligne et sa raison**. On ne supprime jamais une ligne de NO-GO : le registre des écartées est la mémoire du filtre, il évite de repayer trois fois la même recherche.
4. On n'y retourne **que sur donnée nouvelle**, et la donnée nouvelle doit être écrite :

| Raison du NO-GO initial | Donnée nouvelle qui autorise un ré-examen |
|---|---|
| Marge insuffisante | nouveau fournisseur / nouveau palier de prix / nouveau mode d'expédition chiffré |
| Délai fournisseur > 30 j | délai réel constaté ≤ 30 j sur un envoi test documenté |
| Pas de volume de recherche | relevé de volume FR daté montrant une demande apparue |
| SERP verrouillée | disparition/recul d'un acteur, ou nouvelle grappe sémantique libre |
| Démonstration impossible sans visage/femme à l'image | plan de tournage alternatif validé (mains, objet, dos, voix off) |
| Produit réglementé / allégations impossibles | évolution réglementaire ou certification obtenue, sourcée |
| Charge émotionnelle non établie (**V6**) | les traces manquantes relevées et datées — au moins deux des trois du test, jamais une note compensatoire ailleurs |
| Saisonnalité sur le canal Google (**V7**) | **on n'attend pas la fenêtre** : le veto est un veto de canal, ses seules issues sont la grille impulsion ou un marché géographique où la même niche est annuelle, relevé Google Trends de ce pays à l'appui ([[04_CERVEAU_NICHE_ET_SOURCING/Validation_Niche_Google_SEO/Criteres_Volumes_et_Intention\|grille Google / SEO]] § 2) |

« J'y ai repensé et j'y crois » n'est pas une donnée nouvelle.

---

## 7. Verdict & ouverture du dossier

| Verdict | Condition | Ce qu'on fait dans la minute |
|---|---|---|
| **GO** | tous les vetos passés + score canal ≥ seuil + contribution unitaire positive après CAC repère + fournisseur avec délai réel ≤ 30 j | créer `Niches/<niche>/` + `_index.md` (frontmatter : statut `intake fait`, étape suivante `persona`) + y déposer la fiche de validation |
| **GO conditionnel** | tout passe sauf **une** donnée non encore mesurée (ex. délai réel en attente d'échantillon) | ouvrir le dossier en statut `bloqué`, écrire la condition et sa date limite ; aucune dépense d'acquisition avant levée |
| **NO-GO** | un veto tombé, ou score < seuil, ou économie négative | ligne au registre des écartées : niche, date, raison factuelle, donnée qui autoriserait le ré-examen |

Le verdict est **daté**. Un verdict de plus de 6 mois sur une niche non lancée se re-vérifie (les prix fournisseurs, les SERP et les coûts média bougent) — sans repartir de zéro : on rejoue les étages 3 à 5, pas les étages 0 à 2.

---

## 8. Skills

| Skill / MCP (nom exact) | Étage | Ce qu'on en attend | Ce qu'il ne fait PAS |
|---|---|---|---|
| `deep-research` | 2, 6 | comprendre une niche inconnue : acteurs, usages, réglementation, vocabulaire | il ne décide pas le GO ; il documente |
| `firecrawl` | 3a, 6 | relever des pages concurrentes, des fiches produit, des catalogues, des prix (avec date de relevé) | il ne juge pas la qualité d'une offre |
| `marketing-skills:competitor-profiling` | 6 | profil structuré d'un concurrent → alimente le teardown | il ne remplit pas le BRIEF (c'est l'étape 2) |
| `keyword-research` | 3b | grappes de mots-clés FR, volumes, intentions, profondeur du champ sémantique | il ne mesure pas la difficulté réelle de la SERP |
| `serp-analysis` | 3b | composition de la SERP : marketplaces, marques, formats, place restante pour un site neuf | il ne prédit pas le classement |
| MCP `ubersuggest` | 3b | `keyword_overview`, `keyword_suggestions`, `google_suggestions`, `serp_analysis`, `estimate_serp_clicks`, `traffic_value`, `competitors`, `domain_overview` | données d'outil = **estimations**, à traiter comme tel dans la fiche |

> [!warning] Statut des chiffres d'outil
> Volumes, CPC, difficulté, trafic estimé : ce sont des **estimations d'outil**, pas des faits. Dans la fiche de validation, chaque chiffre porte sa source et sa date (`kw "X" : ~N/mois, ubersuggest, 2026-08-08`). On ne recopie jamais une estimation comme une vérité dans un contenu public de la boutique.

---

## 9. Anti-patterns

1. **Valider « une niche » sans canal.** Sans canal, il n'y a pas de grille, donc pas de critère, donc pas de décision — juste une opinion.
2. **Commander un échantillon avant l'étage 4.** On paie pour découvrir ce qu'un tableur disait gratuitement.
3. **Sauter l'étage 0.** Deux dossiers pour la même niche = deux états divergents et un DASHBOARD faux.
4. **Rouvrir un NO-GO sans donnée nouvelle écrite.** L'entêtement n'est pas de l'information.
5. **Retenir un produit indémontrable dans nos règles d'image** en se disant qu'on « trouvera bien une solution à la créa ». Le plan de tournage licite se décide ici, pas la veille du lancement.
6. **Prendre un délai fournisseur annoncé pour un délai réel.** Le délai affiché en boutique se calcule sur le constaté, jamais sur la promesse commerciale du fournisseur.
7. **Faire le travail des cerveaux aval.** Écrire du positionnement, des angles ou de la copy à l'intake = travail jeté si le verdict tombe NO-GO à l'étage 5.
8. **Confondre concurrence et verrouillage.** Un marché vide est le plus souvent un marché sans acheteurs.

---

## 10. Definition of done

- [ ] Étage 0 fait : aucune niche existante ni écartée ne correspond (vérification tracée).
- [ ] Étage 1 fait : les sept conditions HALAL amont sont réalisables, la démonstration visuelle licite est possible.
- [ ] Canal tranché (§4), grille correspondante déroulée **en entier**, score noté avec le détail par critère.
- [ ] Contribution unitaire calculée avec la fiche marges — chiffres sourcés, pas estimés de tête.
- [ ] Délai fournisseur **réel** documenté (source + date), ≤ 30 j, ou verdict conditionnel avec date limite.
- [ ] 2 à 4 teardowns concurrents remplis, avec au moins une faiblesse exploitable identifiée.
- [ ] Fiche de validation complète (bloc YAML §2), datée, avec `raison` factuelle.
- [ ] Si GO : `Niches/<niche>/_index.md` créé, statut et étape suivante renseignés dans le frontmatter — jamais dans une table recopiée.
- [ ] Si NO-GO : ligne au registre des écartées avec la donnée qui autoriserait un ré-examen.

## Passage de relais

Le pipeline est un **cycle** : la boucle de feedback referme le wiki sur la niche suivante. Ce cerveau n'est ni le premier ni le dernier.

| | Cerveau | Ce qui transite |
|---|---|---|
| **← recoit de** | [[wiki/index|Wiki]] | intelligence cumulative : niches deja testees, patterns, fournisseurs, teardowns (etape 10 du cycle precedent) |
| **→ transmet a** | [[02_CERVEAU_CREATION_ET_CONVERSION/00_Cerveau CREATION|Cerveau CREATION]] | niche validee par canal, produit source, marges et delais **constates** (etapes 0-1) |

Un relais ne se court-circuite pas : si l'entree manque, la demande remonte au cerveau amont via [[00_CERVEAU_MERE/00_Orchestrateur]], elle ne se comble pas au jugé.
