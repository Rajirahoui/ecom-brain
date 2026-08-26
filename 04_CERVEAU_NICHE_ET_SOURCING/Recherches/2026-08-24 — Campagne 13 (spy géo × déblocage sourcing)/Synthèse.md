# Campagne 13 — spy géo × déblocage sourcing · Synthèse (2026-08-24)

> Consigne : top 3 niches, canal **Google Ads principal + SEO en capitalisation**, en bouclant avec les skills.
> Stratégie retenue : mixte (débloquer l'acquis + chasser au spy géo). Gisement : spy géo à compteur Google.
> Arbitrage tranché par Raji : arbre à chat confirmé n°1 ; profil inerte adulte en priorité, émotionnel animal
> accepté s'il est toutes-colonnes-vertes ; le gisement Pet ne se relance pas.

## 🔴 État réel du ledger après corrections — UNE seule ligne verte

| Ligne | Était | Est |
|---|---|---|
| **Arbre à chat XXL** | 100 % vert | **100 % vert, confirmé par Raji** — condition port déjà levée (prix Ali Choice livrés) |
| Pied de table métal | « 100 % vert » (c11) | **MORT G8** — voir `Kills et corrections.md` |
| Kit WC japonais | n°1 des c6-c8 | **CLOS** — roi BOKU + vérification de compatibilité avant achat |
| Futon | 90 % vert | colonne marge ×4 ouverte — exige le modèle usine + fret |
| Coffre-fort à clé | 85 % vert | colonne sourcing ignifuge ouverte — exige le modèle usine + fret |
| **Couteau japonais** | — | **La mieux notée de la c13** (33 100 · SD 15 · SERP sans aucune enseigne · le canal paie). **V3 LEVÉE le 24/08** (politiques Google Ads + GMC lues à la source : le couteau de cuisine n'est pas visé — contrainte de catalogue, exclure tanto/pliants/poche). **5 colonnes ouvertes, 1 seule mortelle : le sourcing** (précédent « catégorie bloquée, cas couteau » 17/08 ; test non concluant, soft-ban). Voir sa fiche |
| Panneau acoustique 120×60 | — | **MORT, tranché.** Raji a corrigé G1 (bande 15-25K plus jaune par position), mais la grappe mesurée en entier (41 350, ratio 1,86× sous le plancher 2×) laisse G1 jaune pour un second motif que sa correction ne couvre pas. G3 reste jaune (SD 31). Deux jaunes = mort, règle stricte. Détail : `Kills et corrections.md` |

**Il manque deux lignes**, pas une. **Débloqué le 24/08 au soir** : Raji lève la règle usine+fret
pour **futon et coffre-fort** nommément (voir `Kills et corrections.md`) — leur seule colonne ouverte
peut donc être instruite. Ce sont, avec le couteau japonais, les trois seules pistes encore vivantes
de la campagne.

## ⛔ Blocages rencontrés

1. **Crédits TrendTrack API à sec** — `api.trendtrack.io/v1` répond mais rend `insufficient_credits`
   (1 disponible / 4 requis ; reset le 15 septembre). **Correction apportée en cours de campagne :
   ce n'est PAS un blocage du vivier.** L'UI TrendTrack est gratuite avec le compte connecté, et la
   méthode d'arbitrage géographique dit d'ailleurs l'inverse de ce que j'ai fait — « TrendTrack UI,
   l'API ne sert qu'en dépannage ». J'ai inverti l'ordre en me fiant à une note d'outillage plus
   récente, et j'ai heurté le mur de crédits pour rien. **Le vivier top-scaling reste ouvert par l'UI**,
   qui donne en prime les compteurs Meta et Google par boutique sans passer par adstransparency.
2. **Espace mots-clés déjà très consommé** — ~280 têtes au ledger sur 13 campagnes. Le taux mesuré
   reste ~1 pépite / 80-120 têtes.

## Têtes screenées ce jour (7 mortes, 0 verte)

| Tête | Relevé (Ubersuggest FR, 2026-08-24) | Verdict |
|---|---|---|
| `cheminee ethanol` | 22 200 **T**, SD 14, CPC 0,79 — mais **5 400 en juin contre 74 000 en novembre** | ✖ **V7** — pic isolé, ratio 13:1 |
| `sac de frappe` | 18 100 T, SD 20, **CPC 0,30**, creux à 55 % du pic ✔ · SERP sans mur d'enseigne (Amazon 18ᵉ, Decathlon en guide seulement) | ✖ **ROI** — dragonbleu.fr **~400 annonces Google FR**, le compteur de BOKU |
| `table de massage` | 12 100 T, SD 18, CPC 1,38, courbe plate · SERP ouverte (4 spécialistes DA 18-35, enseignes basses) | ✖ **preuve Ads non établie** — sante-forme 9 annonces, earthlite US 26 |
| `aquarium` | 135 000 mais **Informational**, SD 80 | ✖ intention + G3 |
| `chaise de bureau ergonomique` | 14 800 mais **Informational**, CPC 2,15 | ✖ intention |
| `niche pour chien` | 12 100 T, SD 33 | ✖ **V1** |
| `meuble litiere chat` | 8 100 T, SD 20 | ✖ **V1** — confirme : satellite de catalogue, pas une niche |

**Deuxième passe, après-midi (vivier deviné, hors TrendTrack — browser partagé indisponible)** :

| Tête | Volume FR | Verdict |
|---|---|---|
| `support vélo mural` | 4 400 | ✖ **V1** |
| `range velo mural` | 480 | ✖ **V1** |
| `meuble disque vinyle` | 720 | ✖ **V1** |
| `abri poubelle` | 5 400 | ✖ **V1** |
| `cache compteur` | 880 | ✖ **V1** |
| `coffre de jardin` | 22 200 mais **creux déc 5 400 / pic mai-juil 40-50 000 = 9:1** | ✖ **V7** — même mur que serre de jardin/tente de toit |
| `boite a cles securisee` | 590, en déclin (720→260 sur l'année) | ✖ **V1** |

6/7 sous plancher V1, confirme le constat déjà écrit : deviner un nouveau vivier tête par tête est épuisé
à ce niveau de consommation du ledger. Le geste à plus haut rendement reste le vivier TrendTrack
top-scaling — bloqué tant que le browser partagé est occupé par une autre session.

**Changement de méthode — `domain_top_pages` (Ubersuggest) sur un spécialiste déjà validé, au lieu de
deviner des têtes.** Plutôt que d'imaginer des mots-clés, interroger le trafic organique réel d'un
concurrent niché déjà connu du corpus révèle ses lignes de produit qui marchent vraiment. Testé sur
**bymydeco.fr** (le spécialiste panneau acoustique) :

| Page bymydeco.fr | Trafic estimé/mois | Ce que ça révèle |
|---|---|---|
| `/collections/panneau-mural-salle-de-bain` | **15 676** | leur PREMIÈRE ligne par trafic — **4× le panneau acoustique** (3 988) qui a motivé toute la c13 |
| `/collections/panneaux-muraux-douche` | 3 004 | même famille, salle d'eau |
| `/collections/credence-adhesive` | 2 055 | déjà une niche connue (dossier existant) |

**⚠️ Quasi-verte signalée, PAS ouverte (consigne Raji 24/08 : signaler sans arrêter la boucle).**
`panneau mural salle de bain` (Ubersuggest FR, 24/08) : **9 900/mois**, Transactional, **SD 13** —
le meilleur indice de difficulté relevé sur toute cette campagne, terrain mou confirmé. Tête sœur
`panneau mural douche` : 6 600, SD 16. **Aucune des deux têtes ne clique 15 000 seule** → **V1**,
sans exception (courbe plate, pas d'expansion franche qui justifierait la tolérance à 10 000).
Grappe combinée réelle en dessous du plancher, et les deux têtes ne se cumulent pas — c'est une
règle du G1, pas une omission. **Ce que le trafic réel de bymydeco contredit** : 15 676 visites/mois
sur UNE page pour une tête qu'Ubersuggest chiffre à 9 900 suggère que l'outil sous-estime la vraie
demande sur ce terme (grappe de tailles/coloris/marques largement plus riche que ce qui a été
sommé). **Reste dû avant tout GO** : re-chiffrer par Google Trends direct (l'outil peut avoir sous-
compté), plancher Shopping réel, et vérifier que ce n'est pas un marché à éduquer (le panneau mural
remplace le carrelage — même risque que le WC japonais si l'acheteur doit se convaincre du concept).
**✖ Close, tranché.** SERP FR relevée (`serp_analysis`, 24/08) : Leroy Merlin n°1 avec **4 837 clics
estimés (~61 % du SERP)** — enseigne dominante, mais G4 reste correct (bymydeco DA36 en n°2, et
au moins 8 autres indépendants visibles, dont salledebain.design **DA 15**, la bande G4=3). **Ça ne
sauve rien : G1 reste un veto sec (V1), pas une note.** Courbe 13 mois plate, sans tendance haussière
franche (9 900-14 800, creux 6 600 en juin) — l'exception à 10 000 exige une courbe qui « monte
franchement », ce qui n'est pas le cas ici. Un veto ne se compense par aucun autre critère, aussi bon
soit-il. Fermé, pas de suite nécessaire.

**`domain_top_pages` sur 1001coffres.com** (spécialiste coffre-fort déjà connu, c11) fait remonter
une ligne de produit non instruite : **boîte à clés** (1043 trafic estimé sur leur fiche). Tête réelle
`boite a cles` (Ubersuggest FR, 24/08) : **22 200/mois, Transactional, SD 21, courbe la plus plate de
toute la campagne (18 100-27 100 sur 13 mois, zéro saisonnalité)**. Meilleurs chiffres bruts du jour.
**✖ ROI confirmé** (SERP `serp_analysis` + `adstransparency.google.com`, 24/08) : **france-cadenas.fr**
tient la position 1 organique avec **7 498 clics estimés — 3,7× le n°2** (Leroy Merlin, 2 036), et
compte **~200 annonces Google FR actives** (annonceur M-FACILITIES) — exactement le seuil anti-roi
de cette campagne (précédents BOKU, dragonbleu). `armoire a cles` (satellite pro) ne sauve rien :
1 300/mois, sous plancher. **Toute la famille close.**

Quota consommé : ~32 rapports Ubersuggest sur 100. Compteurs adstransparency : gratuits.

## 🔧 Améliorations de méthode dégagées aujourd'hui

**1. Le test anti-roi est gratuit et décisif — il doit passer AVANT le quota payant.**
Le compteur `adstransparency.google.com/?region=FR&domain=<domaine>` coûte zéro et tue une tête
en une requête. L'ordre actuel dépense un rapport de volume sur des niches qu'un roi occupe déjà.
Ordre proposé : SERP FR gratuite → compteur du spécialiste n°1 → **puis seulement** volume et intention.

**2. Un compteur bas est ambigu, et l'ambiguïté se lève par la preuve étrangère.**
Peu d'annonces chez le spécialiste FR veut dire *soit* place vide (opportunité), *soit* canal qui ne
paie pas (piège). Les deux se distinguent en cherchant un spécialiste **étranger** du même produit :
- fort à l'étranger + faible en FR = **place vide** → c'est le profil de l'arbre à chat
  (happyandpolly US ~200 · griffedamour FR 2)
- faible des deux côtés = **le canal ne paie pas** → c'est le profil de la table de massage
  (earthlite US 26 · sante-forme FR 9)
Cette lecture est implicite dans `Methode — Arbitrage geographique.md` § 6 ; elle mérite d'y être
écrite noir sur blanc, avec les deux profils nommés.

**3. Le plancher détail se relève sur la Shopping réelle, jamais à l'estime.**
Cause directe du faux vert du pied de table. Déjà la règle, à re-appliquer sans exception.

## ⚠️ Collision multi-session détectée (24/08, après-midi)

Cette campagne est travaillée **en parallèle par au moins deux sessions Claude Code** (`ListAgents` montre `ecom-brain-69`, `ecom-brain-db` actives en plus de celle-ci). Un conflit d'édition réel s'est produit sur `Panneau acoustique — colonne port levée.md` — l'autre session avait déjà ouvert 3 fiches AliExpress, chiffré la matière, tiré Trends 5 ans/12 mois et noté toute la grille G1-G8 pendant que cette session résolvait la même ambiguïté 2/4 pièces par une autre voie (Chromium isolé en scratchpad, profil Playwright partagé étant pris). **Les deux relevés convergent** (25-28 €/panneau sur le lot de 4, peu importe le vendeur) — aucune contradiction de fond, juste du travail dupliqué. Point de vigilance pour la suite : consigner vite et relire avant d'écrire évite la perte de travail, mais ne l'élimine pas complètement sur un fichier partagé entre sessions.

## Prochaines actions

1. ~~Instruire `panneau mural salle de bain`~~ **fermé** — V1 confirmé, voir ci-dessus.
2. **`domain_top_pages` sur d'autres spécialistes du corpus** — méthode qui a déjà produit 2 têtes
   fraîches aujourd'hui (panneau mural salle de bain, boîte à clés) contre 1/7 pour le tir à l'aveugle.
   Spécialistes du corpus pas encore interrogés : lafabriquedespieds.com, ripaton.fr (pieds de table —
   morte, mais ils vendent peut-être autre chose), griffedamour.fr (arbre à chat — gisement Pet fermé,
   sauter), dragonbleu.fr (sac de frappe — roi, mais peut révéler une AUTRE ligne non roi-ée).
3. **Reprendre le vivier par l'UI TrendTrack** dès que le browser partagé se libère (compte connecté,
   gratuit) : `shops?tab=top-scaling&market=US%3Dmain` puis `GB%3Dmain`, `minTraffic=30000-50000`,
   `minAds=50-100`, `adsTimePeriod=last7d`, `minProducts=3-100`, `minBestSellerPrice=40-400`.
4. Arbitrer le sort de **futon** et **coffre-fort** : leur colonne exige le modèle usine + fret,
   or la règle du 17/08 le réserve à l'après-gagnant-prouvé. Soit on lève la règle pour eux,
   soit ils restent en veille et le top 3 se complète autrement.
5. Ouvrir la niche **ARBRE À CHAT XXL** — elle est prête depuis la c11 et elle attend.
