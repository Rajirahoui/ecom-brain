---
type: methode
title: Recette recherche produit (Assistant) : une campagne, un dossier, des candidats vérifiés
cerveau: NICHE
updated: 2026-11-23
tags: [niche, recherche, campagne, cortex, recette]
---

# 🔎 Recette recherche produit (Assistant)

> Suivie par la tâche Mac de Cortex (chantier `recherche`) qui mène une campagne de recherche produit, étapes 0-1 du `📖 PLAYBOOK`. Une campagne, un dossier daté, un vivier de 20 à 30 lignes, des mesures sourcées, un fichier `candidats.json` vérifié, un Top 5. C'est la version lisible de la consigne que Cortex génère côté serveur : si les deux divergent, la consigne fait foi pour la tâche et cette recette se corrige. Hub : [[04_CERVEAU_NICHE_ET_SOURCING/00_Cerveau NICHE]].
> Amont : une demande de Raji (canal, marché, prix plancher, consignes, références). Aval : la validation de Raji, puis l'instruction des retenus (3 heures par candidat). Aucune niche n'est ouverte ici.

## 0. Arrêts (avant d'écrire quoi que ce soit)

- Le dossier de la campagne existe déjà : on s'arrête et on le dit. Une campagne écrite n'est jamais réécrite, sauf correction explicite de Raji, datée dans `Synthèse.md`.
- Un slug de référence demandé n'existe pas dans `Niches/` : on s'arrête et on le dit.
- Règle d'arrêt de toute la tâche : ne jamais ouvrir une niche, ne jamais écrire dans `Niches/`, ne rien publier. Résultat attendu : le chemin du dossier et la ligne de verdict.

## 1. Lire avant de mesurer

| Quoi | Où | Sert à |
|---|---|---|
| Tableur | [[04_CERVEAU_NICHE_ET_SOURCING/Tableur de recherche produit]] § 5, 6, 8, 9 | saisie, anti-doublon des campagnes, colonnes de rentabilité |
| Grille Google | [[04_CERVEAU_NICHE_ET_SOURCING/Validation_Niche_Google_SEO/Criteres_Volumes_et_Intention]] | volumes, intention, vetos |
| Grille Meta | [[04_CERVEAU_NICHE_ET_SOURCING/Validation_Niche_Meta_TikTok/Criteres_Effet_Wow_et_Impulsion]] et [[04_CERVEAU_NICHE_ET_SOURCING/Validation_Niche_Meta_TikTok/Lecture_Signaux_Concurrents]] (section « Sans TrendTrack ») | grille sur 63, lecture des ads |
| Épreuve économique | [[04_CERVEAU_NICHE_ET_SOURCING/Sourcing_et_Fournisseurs/Epreuve_Economique_Amont]] | coût livré, marge, CAC max |
| Anti-doublon | `🗂️ DASHBOARD` (citation en texte, pas de lien) | niches en usine ou mortes |

Les douze niches mortes (liste au § 8 du Tableur) et les candidats écartés des campagnes précédentes ne se rouvrent pas sans donnée nouvelle.

## 2. Le dossier

`04_CERVEAU_NICHE_ET_SOURCING/Recherches/<date> - Campagne <N> (<titre court>)/`, `<N>` = plus grand numéro existant plus un (Cortex le donne dans la consigne).

```
<dossier>/
├── Plan.md             ← vivier, canal, marché, critères du moment
├── Synthèse.md         ← frontmatter type: synthese, canal, marche, campagne: <N> ; verdict en une ligne, Top 5
├── Recherche.xlsx      ← écrit par build_recherche.py
├── candidats.json      ← écrit par candidats_json.py, jamais à la main
└── _donnees/
    ├── rows.json       ← format de build_recherche.py
    └── fiches.json     ← un objet par candidat, schéma ci-dessous
```

## 3. Mesures

Vivier de 20 à 30 lignes. **Gate HALAL amont et anti-doublon avant toute mesure** : un candidat qui tombe sur un veto n'est pas mesuré. Chaque chiffre porte son outil et sa date dans `sources`. Une valeur non relevée reste `null`, jamais devinée.

- **Google** : Ubersuggest (volume FR sans accent puis accentué, CPC, difficulté, intention, série 12 points), SERP, Google Trends (espacé), AliExpress (coût livré ; un contrôle banal avant de tuer une niche à 0 résultat), plancher de détail FR (Amazon FR, IKEA, Lidl). Plafond : 60 rapports Ubersuggest par campagne, le reste est « à relever ».
- **Meta** : Ad Library Meta (annonceurs actifs par produit, ads actives, ads de plus d'un mois, pays) et best-sellers Shopify des boutiques trouvées, AliExpress, plancher de détail FR. Pas de TrendTrack depuis le 2026-11-14 : méthode et limites dans [[04_CERVEAU_NICHE_ET_SOURCING/Validation_Niche_Meta_TikTok/Lecture_Signaux_Concurrents]]. Si l'Ad Library ne se lit pas (blocage, captcha), l'écrire en clair dans `Synthèse.md`, laisser les mesures à `null`, ne rien estimer.
- **Double** : les deux blocs, deux grilles, deux verdicts.
- **Références** : chaque niche de référence demandée est notée sur la ou les grilles du canal, `reference: true`. On re-mesure seulement le mot-clé principal (un rapport Ubersuggest par référence, compté dans le plafond) ; le reste (coût livré, plancher, concurrents, délai) est repris du vault avec sa date d'origine dans `sources`.

## 4. Les fichiers d'entrée

**`_donnees/rows.json`** : le format de `_Scripts/build_recherche.py` (champ `lignes`, colonnes A à Q, plus `cpc_ubersuggest` et `frais_variables_ht`).

**`_donnees/fiches.json`** : le schéma complet est dans l'en-tête de `_Scripts/candidats_json.py`, qui fait autorité.

```json
{"schema": 1,
 "campagne": {"titre": "", "canal": "google|meta|double", "marche": "", "date": "AAAA-MM-JJ"},
 "fiches": [{"id": "facultatif, sinon slug du nom", "nom": "= colonne A de la ligne de rows.json",
             "canal": "facultatif, sinon celui de la campagne", "reference": false, "pays": "FR",
             "verdict": "retenu | reserve | ecarte | a_mesurer", "rang": "seulement pour retenu",
             "raison": "obligatoire pour ecarte",
             "mesures": {"clés non calculées seulement": null},
             "sources": {"<mesure>": {"outil": "", "date": "AAAA-MM-JJ"}},
             "vetos": [{"code": "V1", "libelle": "", "etat": "leve | en_attente | tombe"}],
             "grille": {"echelle": 63, "total": 0, "criteres": [{"code": "C1", "libelle": "", "note": 0, "sur": 0}]},
             "concurrents": [{"domaine": "", "pays": "", "ads_actives": 0, "ads_plus_un_mois": 0, "ads_inactives": 0, "visites": 0}],
             "delai_fournisseur": ""}]}
```

Règles qui font échouer `verifier` :

- Toute mesure non nulle exige une entrée `sources` (outil, date). Seules les mesures calculées en sont dispensées : `coefficient`, `pv_ht`, `contribution`, `cac_max`, `roas_point_mort`, `cac_prevu_0_5`, `cac_prevu_2`, `conversion_mini`, `rentabilite`. Ne pas les écrire dans la fiche : le script les calcule par la méthode du Tableur § 9 et écrase toute valeur fournie.
- `approximatif` est réservé aux campagnes converties ou au canal déduit : jamais dans une campagne nouvelle.
- Une fiche s'apparie à sa ligne par `nom` (espaces réduits, accents normalisés) : le nom doit être identique dans `rows.json` et `fiches.json`.
- Échelle de grille : 63 pour Meta, 10 pour Google. Un score ne se compare qu'à la même échelle. Une référence n'entre jamais dans les totaux.
- `intention` et `courbe_4_semaines` sont du texte, le reste des nombres.

## 5. Fin de tâche (toujours depuis la racine du vault)

1. `python3 _Scripts/build_recherche.py <dossier>/_donnees/rows.json <dossier>/Recherche.xlsx` : classeur intact.
2. `python3 _Scripts/candidats_json.py construire <dossier>` : fusionne `rows.json` et `fiches.json`. Il refuse d'écraser un `candidats.json` existant sans `--corriger`.
3. `python3 _Scripts/candidats_json.py verifier <dossier>` : corriger jusqu'à zéro faute. Une faute = la corriger dans `fiches.json` ou `rows.json`, puis relancer `construire --corriger` ; jamais la contourner ni éditer `candidats.json`. Une faute qu'on ne sait pas corriger : s'arrêter et dire pourquoi, sans prétendre à un fichier valide.
4. `Synthèse.md` : verdict en une ligne, tableau des retenus avec la ligne « Rentabilité » (Tableur § 7), Top 5 argumenté, aussi dans l'onglet « Top 5 à lancer ». Sources non lues ou bloquées : dites en clair.
5. S'arrêter. L'instruction des retenus attend le GO de Raji.

## 6. Correction et instruction

- **Correction** : même campagne, version suivante. Relire `Synthèse.md` et `candidats.json`, appliquer la correction demandée, réécrire `Recherche.xlsx` et `candidats.json` du même dossier, dater la correction dans `Synthèse.md`.
- **Instruction** (après Valider) : pour chaque candidat `retenu`, instruire selon la fiche de validation du canal (teardown des concurrents, sourcing, délai réel, plan de tournage si Meta), compléter dans `candidats.json` les vetos, la grille entière, les concurrents et le délai, et la `Synthèse.md`. Un verdict par candidat. Toujours sans ouvrir de niche.
