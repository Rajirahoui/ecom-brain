# Recherche produit cross-canal — design

**Date :** 2026-08-15 · **Mode :** OPÉRATIONNEL (méthode du cerveau 04) · **Statut :** validé par Raji, prêt pour le plan d'exécution

## 1. Ce que Raji demande, et ce qui manque pour le faire

La demande : découvrir des produits à charge émotionnelle sur Meta, valider le volume intentionnel sur Google, et **trancher la rentabilité avant de s'engager** — en comparant le CPC au taux de conversion d'un débutant, en relevant les prix réellement pratiqués sur la SERP, et en croisant avec le sourcing pour savoir s'il reste du bénéfice, bundles compris.

Le vault porte déjà l'essentiel de la machinerie :

| Pièce existante | Où |
|---|---|
| Entonnoir à sept étages, ordre à coût croissant | `04_.../00_Cerveau NICHE.md` § 3 |
| `contribution unitaire > CAC réel + marge nette visée` | `04_.../Validation_Niche_Meta_TikTok/Criteres_Effet_Wow_et_Impulsion.md` § 3 |
| `CAC maximum supportable = contribution − marge nette visée` | `04_.../Sourcing_et_Fournisseurs/Fiches_Calcul_Marges.md` § 4, formule (6) |
| `CPC maximum supportable = contribution × taux de conversion` | `04_.../Validation_Niche_Google_SEO/Criteres_Volumes_et_Intention.md` § 4, G7 |
| Pré-filtre CPC `plafond 3b = panier cible × 0,6 %` | idem |
| Plancher de panier 100 €, cible 100-300 € | idem, décision du 2026-08-15 |
| Leviers bundle / montée en gamme / port intégré / palier fournisseur / upsell, avec conditions de licéité | `04_.../Criteres_Effet_Wow_et_Impulsion.md` § 3 |
| Lecture des signaux concurrents dans la bibliothèque publicitaire Meta | `04_.../Validation_Niche_Meta_TikTok/Lecture_Signaux_Concurrents.md` |

**Quatre manques réels**, et rien d'autre :

1. **Aucune méthode pour relever le prix pratiqué.** G8 exige « les prix réellement pratiqués par les concurrents → panier réalisable » et son protocole ne dit pas comment les mesurer. Le plancher de 100 € est donc aujourd'hui inapplicable au sens strict : il repose sur un jugement.
2. **La formule du CAC prévisionnel n'est écrite nulle part.** Le vault écrit le **plafond** (`CPC max = contribution × taux`) ; il n'écrit jamais la **prévision** (`CAC = CPC ÷ taux`). C'est la même algèbre lue dans l'autre sens, et c'est la seule direction dans laquelle un débutant raisonne : « ce CPC, il me coûte combien par vente ? ».
3. **Aucun verdict économique avant l'étage 4.** L'inégalité qui décide n'est calculable qu'avec une fiche de marge complète — trop tard pour trier.
4. **La découverte Meta n'existe pas comme instrument.** Le fichier qui la porte est écrit comme une validation *pour lancer sur Meta*, alors que le geste de lecture sert quel que soit le canal.

## 2. Décisions de cadrage (arbitrées par Raji le 2026-08-15)

- **Meta ne reçoit aucun budget.** C'est une **surface de recherche**, pas un canal de lancement. On découvre sur Meta, on valide sur Google, on lance sur Google.
- **Le verdict se rend à deux bornes de conversion : 0,5 % et 2 %.** Une niche qui passe à 0,5 % est solide ; une niche qui ne passe qu'à 2 % est un pari, et le mot est écrit dans la fiche.
- **Prix marché : médiane et écart interquartile**, pas moyenne tronquée. Sur 10-15 relevés la médiane ignore les aberrantes sans règle d'exclusion à définir, et l'écart interquartile dit en prime si le marché est homogène (guerre des prix probable) ou éclaté (place pour se positionner haut).
- **Coût d'achat à ce stade : prix catalogue × coefficient de passage**, marqué non arbitré, à recalibrer sur la première commande réelle.
- **L'instrument de découverte reste dans le cerveau 04**, requalifié sur place. Le déplacer en 05 enverrait chercher la méthode dans le cerveau qui ne l'exécute pas.

## 3. La chaîne de décision

```
  prix marché MÉDIAN relevé sur la SERP
− coût d'achat catalogue × coefficient de passage
− frais variables (port sortant, emballage, frais de paiement, provision retours)
= CONTRIBUTION UNITAIRE PRÉVISIONNELLE

  CAC PRÉVISIONNEL = CPC ÷ taux de conversion,  calculé à 0,5 % et à 2 %

  VERDICT :  contribution prévisionnelle  >  CAC prévisionnel + marge nette visée  ?
```

Cas de Raji, vérifié : `0,30 € ÷ 1 % = 30 €` de CAC. Sur un produit vendu 30 €, la contribution ne peut structurellement pas atteindre 30 € — échec aux deux bornes, passage aux leviers.

**Trois issues, et une seule tue. Les leviers ne sont pas une issue — c'est l'étape obligatoire qui précède la seule issue mortelle :**

| | Condition | Suite |
|---|---|---|
| **GO économique** *(issue)* | l'inégalité tient à **0,5 %** | continue à l'étage 4 |
| **Pari** *(issue)* | l'inégalité tient à 2 % mais pas à 0,5 % | continue, le mot « pari » est écrit dans la fiche de validation |
| *Leviers* *(étape, pas issue)* | échec aux deux bornes | tester bundle, montée en gamme, port intégré, palier fournisseur, upsell — le calcul se rejoue sur le panier obtenu, et peut rendre GO ou Pari |
| **Stop** *(issue)* | échec aux deux bornes **et** aucun levier ne suffit | ligne au registre des écartées, avec le calcul qui l'a tuée |

Une donnée approximative n'a pas le droit de tuer seule : c'est pourquoi l'échec simple ne suffit pas, il faut l'échec après leviers.

## 4. Où ça s'insère dans l'entonnoir

L'ordre est corrigé : le relevé de prix est **le geste le moins cher de tout l'étage 3b**, et il conditionne le plancher de panier. Il passe donc en tête, pas après.

| Étage | Question | Coût | Sortie si échec |
|---|---|---|---|
| **3b.0** *(nouveau)* | Que pratique réellement le marché ? | ~10 min | médiane sous le plancher de 100 € → **stop sans notation** |
| **3b** *(inchangé)* | Sept vetos, puis les huit critères | 1-3 h | veto tombé ou score < seuil |
| **3c** *(nouveau)* | L'économie tient-elle avec des données gratuites ? | ~30 min | échec aux deux bornes **et** après leviers → stop |
| **4** *(inchangé)* | L'économie unitaire tient-elle pour de vrai ? | 1 h | contribution insuffisante → stop ou re-sourcing |

**3c ne remplace pas l'étage 4 et ne remplace pas V5.** L'étage 3c élimine tôt et gratuitement sur des estimations ; l'étage 4 tranche tard, sur devis, et **V5 reste le seul verdict économique**. C'est la même construction que le plancher de panier face à V5, déjà écrite et validée.

## 5. L'incohérence de taux de conversion, tranchée

Le pré-filtre CPC existant repose sur **1,5 %** de conversion (`0,6 % = 40 % × 1,5 %`). Les bornes retenues sont **0,5 % et 2 %**. Les deux coexistent, et la spec écrit pourquoi :

- Le **pré-filtre** trie des centaines de requêtes et doit rendre **un seul nombre** : il garde 1,5 %.
- L'**épreuve 3c** rend un verdict sur **une** niche : elle calcule aux deux bornes.

Les trois valeurs (40 %, 1,5 %, et les bornes 0,5-2 %) sont des **valeurs de passage**, marquées comme telles, et **recalibrées ensemble** dès qu'une niche aura tourné. Le fichier doit le dire, sinon deux hypothèses différentes dans le même cerveau passent pour une contradiction.

## 6. Méthode de relevé du prix marché (3b.0)

- **Source** : la première page de résultats Google sur la requête transactionnelle principale de la niche, plus l'onglet Shopping. Marketplaces incluses dans le relevé — elles pratiquent un prix réel — mais **notées comme telles**, parce que la grille les lit à part (C4, cerveau 01).
- **Échantillon** : 10 à 15 offres du même type de produit. Moins de 10 → le relevé n'est pas concluant et se dit tel quel, il ne se complète pas au jugé.
- **Sortie** : médiane, 1er et 3e quartile, date, requête exacte utilisée. Sans la requête, le relevé n'est pas rejouable — donc il est à refaire.
- **Lecture de l'écart interquartile** : resserré → marché homogène, se positionner au-dessus est un pari sur la marque seule ; large → marché éclaté, une position haute est tenable et le panier 100-300 € est atteignable.
- **Ce qu'on refuse** : mélanger des produits de gammes différentes dans un même relevé · retenir le prix qu'on aimerait afficher plutôt que celui qui est pratiqué · conclure sur moins de 10 offres.

## 7. Meta requalifié en instrument de découverte

`04_.../Validation_Niche_Meta_TikTok/Lecture_Signaux_Concurrents.md` cesse d'être une étape de validation d'un lancement Meta pour devenir un **instrument**, utilisable quel que soit le canal. Deux branchements ajoutés :

- **En amont de l'étage 0** : il produit des candidats. La bibliothèque publicitaire et les patterns de courbe repèrent les produits à charge émotionnelle avant qu'aucune niche ne soit ouverte.
- **Vers le veto V6** : il fournit la **trace de parole** exigée par V6 (dix messages d'acheteurs racontant ce que le produit change dans une vie). La bibliothèque publicitaire est l'endroit où ces mots se lisent.

Le fichier garde son usage de validation pour un lancement Meta le jour où il y en aura un. Aucun fichier créé, aucun déplacé.

## 8. Ce que ça touche

| Fichier | Action |
|---|---|
| `04_.../Sourcing_et_Fournisseurs/Epreuve_Economique_Amont.md` | **créé** — formule du CAC prévisionnel, les deux bornes, les trois issues, renvoi aux leviers |
| `04_.../00_Cerveau NICHE.md` | l'entonnoir § 3 gagne 3b.0 et 3c |
| `04_.../Validation_Niche_Google_SEO/Criteres_Volumes_et_Intention.md` | G8 gagne la méthode de relevé ; G7 pointe la formule du CAC prévisionnel ; § 5 dit la coexistence 1,5 % / bornes |
| `04_.../Validation_Niche_Meta_TikTok/Lecture_Signaux_Concurrents.md` | requalifié en instrument, branché sur l'étage 0 et sur V6 |
| `04_.../Sourcing_et_Fournisseurs/Fiches_Calcul_Marges.md` | pointeur vers la version rapide, aucune formule recopiée |
| `01_.../Google_Ads_Search_PMax/Pilotage_Encheres_et_Coupe.md` | pointe la formule en chemin inline, ne la redonne pas |

## 9. Dépendance bloquante

Le verdict de 3c exige la **marge nette visée par unité** — le nombre en dessous duquel une vente ne vaut pas la peine d'être faite. Raji ne l'a pas encore fourni.

**Attention à ne pas confondre deux nombres distincts.** Les quatre chiffres attendus dans `00_CERVEAU_MERE/03_Strategie_Generale` incluent une « marge brute minimale ». Ce n'est **pas** la marge nette visée : la brute se lit avant port sortant, emballage, frais de paiement et provision retours, la nette après. Elles ne sont ni égales ni dérivables l'une de l'autre sans les postes intermédiaires. Le plan doit poser la question à Raji explicitement plutôt que de traiter l'un pour l'autre.

Sans ce nombre, l'épreuve calcule la contribution prévisionnelle et le CAC aux deux bornes, puis **s'arrête sur « en attente du seuil »** — elle ne rend pas de verdict. Le fichier doit écrire cette entrée comme obligatoire et ce comportement d'attente, et **ne jamais supposer une valeur**.

## 10. Vérification

| Critère | Cible |
|---|---|
| Violations de discipline de liens | **0** — le fichier créé appartient au lobe 04, il ne lie que son lobe et son hub |
| Décisions datées sans date ni chemin source | **0** (`check_frontiere.py` en code 0) |
| Formule recopiée depuis `Fiches_Calcul_Marges` | **0** — la version rapide pointe, elle ne duplique pas |
| Valeurs non arbitrées non marquées | **0** — coefficient de passage, bornes 0,5-2 %, 1,5 % et 40 % portent tous leur marquage |
| Mentions du nombre d'étages de l'entonnoir | cohérentes après l'ajout de 3b.0 et 3c |

## 11. Hors périmètre

- Le lancement effectif sur Meta et la grille impulsion : inchangés, ils gardent leur usage.
- Les cerveaux 02 (offres) et 05 (META) : les leviers de bundle restent où ils sont écrits.
- La recalibration des valeurs de passage : elle attend une niche réelle, par construction.
- L'ingest des modules 09 et 13.

## 12. Risques

- **Le risque principal est de rendre un verdict économique sur des estimations et de le prendre pour un fait.** Mitigation : 3c ne tue jamais seul (il faut l'échec aux deux bornes **et** l'échec des leviers), V5 reste le seul verdict économique, et chaque nombre approximatif porte son marquage.
- **Second risque : la duplication des formules.** `Fiches_Calcul_Marges` porte les neuf formules canoniques ; la version rapide en réutilise trois. Elle doit pointer, jamais recopier — sinon les deux divergeront au premier raffinement.
- Réversible par `git revert` : un fichier créé, cinq modifiés, aucun contenu supprimé.
