# 🗂️ DASHBOARD — État actuel (Meta Ads)

> **État vivant uniquement.** Historique → [[📜 Journal Meta]]. Méthode : [[📖 PLAYBOOK Meta]].

## ▶️ PROCHAINE ACTION
**▶ 2026-11-22 — Ardoise (Tildane) : campagne Ventes testing PRÊTE EN BROUILLON.** 1 CBO 100 €/j, 8 ensembles (une créa chacun), 24 pubs, vidéos vérifiées une par une. Raji a demandé « prépare juste la CBO sans rien programmer » : il relit, choisit la date (chauffe finie le 24/11 00:00 = J7 Qamar) et publie lui-même (« Vérifier et publier »). Brief : `Campagnes/Ardoise-LED/2026-11-22 - Brief campagne Ventes testing.md`.

**⭐ 2026-11-03 — BASCULE SUR LA FORMATION QAMAR v2.** La nouvelle version (learn.qamar-ecom.com) remplace la stratégie du cerveau et **prend le dessus sur la v1, sans rien supprimer**. 34 vidéos nouvelles ou refaites transcrites (`raw/formation-qamar-ecom-v2/`), 31 identiques à la v1. [[📖 PLAYBOOK Meta]] réécrit (v1 dans `_Archives/`), checklist boutique v2, 4 pages sources + 7 nouvelles pages + 23 pages v1 enrichies. Ce qui change pour l'opérationnel : recherche produit = **4 méthodes TrendTrack** + Product Tracker (score /10) ; analyse = **0 concurrent direct sur le pays cible** idéalement ; boutique = **Horizon + sections reproduites par IA**, x3,5 / ≥ 24,99 € ; testing = **1 CBO 100 €/j, 8 ad sets × 3 variantes**, décisions au panier moyen, scaling sur place.
- **À trancher par l'utilisateur (⚖️)** : bandeau cookies (la v2 le supprime — illégal UE avec Pixel), avis importés réécrits sans mention d'origine, prix barrés jamais pratiqués, achat de BM/comptes en cas de blocage.
- **À compléter plus tard** : vidéos v2 manquantes (paramétrage boutique : paiements/marchés/pages légales ; « 2 - Prompt » et coaching 22/05 en erreur), phase Scaling verrouillée sur le compte, lives vides → [[05_CERVEAU_META_ADS/_Ressources/Recette - Transcription formation Qamar v2]].
- Les recherches produit déjà faites (rounds juillet-août ci-dessous, dossiers Q4 du 24-08) restent valables comme données ; les **nouvelles** recherches suivent la méthode v2.

**✅ 2026-07-20 — FORMATION INTÉGRALEMENT INGÉRÉE : 153/153 vidéos, 85,6 h.** Le wiki compte **79 pages** couvrant toute la chaîne (recherche produit → analyse → persona → boutique → créas et créas IA → testing → scaling → email → 4 canaux adjacents → juridique/fiscal). Le [[📖 PLAYBOOK Meta]] contient la méthode opérationnelle **Étapes 0.0 → 5**, et `_Ressources/` les 3 recettes exécutables (boutique, flows email Klaviyo, visuels Photoshop).

**✅ 2026-07-21 — Étape 0.0 (recherche produit) EXÉCUTÉE.** 116 boutiques analysées via l'API TrendTrack (méthode Passe A Trending Shops), 64 produits 100 % validés dans la bibliothèque Meta, contenu réel des ads du TOP vérifié par URL de destination. **TOP 3 choisi par l'utilisateur : 1) Traceur GPS sans abonnement GP90 (vitivie.com, 180 ads actives/130 >1 mois, 34 768 visites) · 2) Rallonge déportée pour clé à cliquet (wildbeartools.com, 310 ads sur le produit) · 3) Intercom Bluetooth moto (ridecom.ca, 150 ads).** L'antivol de volant a été écarté après vérification : 0 ad active dessus chez le présumé leader (ses pubs vendent le traceur GPS). Fichier : `Campagnes/_Recherche-produit/` + Google Sheets `docs.google.com/spreadsheets/d/1MGxY-rBDTxs9LG2hMIICn-GvKF_jS8RR`.

**✅ 2026-07-24 — Recherche produit ROUND 2** (verdict coachs sur le round 1 : « preuve ok mais souvent vu » → l'utilisateur relance une recherche). Balayage TrendTrack **pays par pays (15 pays)**, filtres exacts forma (trafic 10 k-300 k · ≥ 50 ads moy 7j · ≤ 8 produits · < 6 mois · prix 25-150) + 2 grilles assouplies via API (371 boutiques brutes). 9 finalistes après exclusions (ingérés/cosméto/halal/mass-testeurs), tous vérifiés dans l'Ads Library (actives + inactives + **URL de destination des ads**) :
| Boutique | Pays | LE produit (destination réelle des ads) | Act. | Inact. | Âge |
|---|---|---|---|---|---|
| stenolab.no | NO | Aiguiseur à rouleau (599 NOK ≈ 51 €, Ali ~11,7 €) | ~400 | **3** | 5 mois |
| bryngrill.no/.dk/.se | NO+DK+SE | Panier de grill roulant (19/28 liens) | ~400 | 10 (NO) | 2-3 mois |
| tallerlorca.com | ES | Portefeuille traceur « Cartera Lorca » (16/22) | ~220 | 200 | 4 mois |
| safetysam.au | AU | TPMS caravane monoproduit (75 AUD) | 61 | **2** | 5 mois |
| getbolthero.com | US | Rallonge déportée clé à cliquet (≈ wildbeartools R1 !) | 280 | 370 | 3 mois |
| shapepower-store.com | FR | T-shirt compression homme (funnel homepage) | 110 | 110 | 3 mois |
| cedrow.com | GB | Orthèse pied tombant `/products/cdf` (23 liens) | 120 | 220 | 5 mois |
| gentlemancap.com | US | Casquette plate été (bitly cloaké ⚠️) | 110 | 700 | 4 mois |
| boxflex.co | GB | Sac de frappe de porte | 150 | **600** ⚠️ | 3 mois |
Meilleurs ratios actives/inactives (le critère forma) : **stenolab (400/3), safetysam (61/2), bryngrill NO (400/10)**. L'utilisateur source déjà l'aiguiseur stenolab sur AliExpress (11,69 €, marge x3+ OK). Data brute : `.playwright-mcp/tt-sweep-2026-07-24.json` + `tt-keep-ranked.json`.

**✅ 2026-07-24 (soir) — Recherche produit ROUND 3** (consigne user : garder stenolab et creuser encore). 3 nouvelles grilles × 15 pays via API TrendTrack (fusée 1-3 mois · scaling violent ≥ 100 ads · Rising Star 1m) → 219 boutiques, 66 nouvelles. 4 finalistes vérifiés Ads Library (actives/inactives + destinations) :
- **reeest.com (IT)** — couette lavable « DormiPuro » 79,90 € : **220 act / 67 inact**, 29/30 liens vers LE produit, créée avril 2026. Meilleur nouveau dossier.
- **couchcloudco.com (AU)** — housse canapé 69,95 : **54 act / 0 inact**, monoproduit (72/72 liens). Relance de cycle d'un produit connu.
- **Lanterne solaire effet flamme** — produit validé par 2 boutiques simultanées : trykaliqo.com (créée 4 juin, +265 % ads/1m, mais domaine passé à 0 active / 9 inactives) et **myvelkoo.com** (16 liens actifs découverts via la recherche « kaliqo »). Le produit imprime, l'exécutant n°1 est instable — candidat PRODUIT été, pas candidat funnel.
- norrdiva.com — 34 act / 150 inact = en déclin, écarté (mais confirme la duplication DK→IT/DE du tapis d'aventure).
Exclusions halal/forma round 3 : trynakara (« magic honey » aphrodisiaque), trykronos (claims santé), natiplus (boisson ingérée), barvex (rasoir intime — créas), gethumantra/caninedrops/novida/neurolyfe (ingérés). Data : `.playwright-mcp/tt-round3-2026-07-24.json`.
**Classement cumulé : 1) stenolab.no (aiguiseur, 400/3) · 2) reeest.com (couette lavable, 220/67) · 3) bryngrill (panier grill, 400/10, NO→DK→SE) · 4) safetysam.au (TPMS, 61/2) · 5) couchcloud (54/0).**

**✅ 2026-07-24 (nuit) — ROUND 4 monoproduits, mode visible.** Tour des 14 marchés à l'écran (filtres cliqués un par un), monoproduit strict puis élargi (forma : date 6m→1an, ads 50→30, trafic 5k) ; 7 nouveaux candidats US identifiés, produits vérifiés via products.json, 5 contrôlés Ads Library. **TOP 3 NOUVELLES niches (hors déjà trouvées)** : 1) **sierna.co** — selle de vélo confort 43,95 $, mono, 100 act/26 inact, funnel advertorial (15 liens article + 12 produit) ; 2) **cocoseat.com** — coussin d'assise Coco Comfort Seat 44 $, mono, 170 act/180 inact, 30/30 liens sur LE produit ; 3) **kurasko.no** — chaussures mains-libres hallux « Cloud » 799 NOK, mono, 47 act, funnel advertorial. Écartés après vérif : shoptidyminds (6 actives réelles), boutique-noova (0 act/92 inact = mort), evotrex (précommande), frenchie/bestpart/gutcultured/newbeing/lirabella/cavoria/bynoria (ingérés/cosméto).

**✅ 2026-07-24 (nuit, suite) — ROUND 5 « pépites early-market »** (consigne user : trafic min 2k). Filtres visibles : trafic 2 000-20 000 · ≥ 50 ads Moy 7j · ≤ 8 produits · < 6 mois · prix 25-150, tour des 14 marchés à l'écran. **Pépite n°1 : nordslip.se — affûteur de chaîne de tronçonneuse NordSlip (429 SEK ≈ 37 €), 79 act/63 inact, et destinations = TRIPLE duplication déjà lancée .se/.no/.fi (17+9+4 liens, tous sur LE produit)** — pattern bryngrill, FR/DE/marchés latins vierges. Autres : cutmaxpro.com (coupe-bordure sans fil SE, 60/180, ratio faible), dream-flops.dk (claquettes mono, 20/19 réelles — trop petit), norrheimkitchen.com (0/44 = mort). Écartés gate halal/forma : vesterez + nordicretro (contrefaçon licences), bijsticks (merch), carrace/bestever/xtramaker (numérique/précommande), le reste = cosméto/ingérés. Round 4 mono (rappel) : sierna (selle vélo 100/26), cocoseat (coussin 170/180), kurasko (47 act).

**✅ 2026-07-24 (nuit, fin) — Analyse marché FR (Étape 0.1, 1ʳᵉ passe Ads Library pays=FR)** :
- **« aiguiseur rouleau » : 0 ad active en France** — le format stenolab est vierge. « aiguiseur couteau » générique : 19 ads / 9 annonceurs, AUCUN shop dédié (hoolyy + copensunny = mass-testeurs généralistes vérifiés via products.json ; HORL = premium 200-400 €, pas comparable). **→ GO stenolab-FR.**
- **« affûteur chaîne tronçonneuse » : 4 ads / 1 seul annonceur** (zaneor.com = packs têtes de meulage, adjacent). **→ GO nordslip-FR.**
- « selle vélo confort » : **91 ads / ~10 annonceurs** dont dédiés (ozalo.fr 14 liens, ellipsebikes 9…) → marché FR déjà occupé, sierna rétrogradé en challenger.
Reste pour compléter la 0.1 : AdSpy historique (produit « cramé » ? cycles), VPN Google FR (SEO/Shopping), time-to-market des concurrents, persona (Étape 0.2), funnel advertorial stenolab à calquer (artikkel.stenolab.no). Puis Constantes compte + GATE BUDGET.

**🏆 2026-07-25 — ROUND 6 « filtres à fond » (mode visible, électrique inclus).** Filtres jamais joués testés à l'écran : vues **Weekly Gems / Top Scaling / Record d'ads / Record de trafic** (→ surtout des grosses marques = pas des preuves), **Croiss. des Ads** (hausse ≥100 %/1m → trop restrictif combiné), et surtout **Croissance du trafic ≥ +100 % sur 3 mois** croisé aux critères winner (2k-300k · ≤8 prods · 25-150 · <6 mois · ≥50 ads moy 7j) → **28 boutiques mondiales dont stenolab** (auto-confirmation du n°1). 3 nouveaux dossiers majeurs vérifiés Ads Library :
| Boutique | Produit réel | Act./Inact. | Ratio | Marché FR |
|---|---|---|---|---|
| **tryrivanta.com** (US, 4 mois) | **Emergency Power Bank 49,99 $** + Survival Seed Vault 39,99 | **710 / 24** | **29:1** | **15 ads, 0 dropshipper dédié → quasi vierge** |
| **pestproofco.com** (CA, 2 mois) | **BiteShield Mosquito Trap 51 CAD**, funnel **11 advertorials** | **830 / 60** | 14:1 | occupé (~15 annonceurs : osmotia, cosiora, mybleen, qista) |
| **getnovira.com** (4 mois) | **Novira FireNest™ 46 $** (58/60 liens) + windshield 23 | 120 / 21 | 5,7:1 | brasero = 60 ads mais acteurs locaux/Amazon, pas de dropshipping |
Autres vérifiés : bloomacare 380/320 (engrais plantes), sunfitshop 150/480 (déclin, déjà présent en .fr), dream-flops 20/19, memo-mind/rivanta/cinest/truescreen/basisoral écartés (mobilier 4 k$, tests médicaux, dentaire).
⚠️ Note halal sur Rivanta : les advertorials `go.tryrivanta.com/predictions` et `/4signsscams` jouent sur la peur/prédictions — angle à réécrire en claims vrais et vérifiables avant tout lancement.

**🔥 2026-07-25 — ROUND 7 (Shops, suite).** Filtre **Niche** testé : inactif sur l'abonnement actuel (aucun effet sur les résultats — à retenir). Balayage poursuivi sur la grille winner mondiale → 2 pépites majeures découvertes et vérifiées :
| Boutique | Produit réel | Act./Inact. | Ratio | Marché FR |
|---|---|---|---|---|
| **mynexdrive.com** (US, 4 mois) | **NexDrive™ AFM/DFM Disabler 89,95 $** (module OBD) — 38 liens page dédiée + 21 produit | **240 / 0** | **∞ (aucune ad coupée)** | ⛔ non duplicable : spécifique aux V8 américains (GM) |
| **1sthour.com** (US, 3 mois) | **Trauma Kit 59 $** — MONOPRODUIT, funnel order-page (54 liens) | **270 / 6** | **45:1** | ✅ ouvert (30 ads dispersées : Amazon, novacare, neobulle — aucun leader dropshipping) |
**CLASSEMENT FINAL DES RATIOS (33 boutiques vérifiées Ads Library sur 7 rounds)** : stenolab 400/3 (133:1) · nexdrive 240/0 (∞) · 1sthour 270/6 (45:1) · bryngrill 400/10 (40:1) · safetysam 61/2 (30:1) · rivanta 710/24 (29:1) · pestproof 830/60 (14:1) · novira 120/21 (5,7:1) · sierna 100/26 · reeest 220/67 · cocoseat 170/180 · tallerlorca 220/200 · bloomacare 380/320 · cedrow 120/220 · sunfit 150/480 · boxflex 150/600 · gentlemancap 110/700.

**⭐ 2026-07-25 — ROUND 8 : nouvelles grilles, produits INÉDITS.** Grilles jamais utilisées : pays de l'Est/nordiques neufs (PL/IE/AT/FI/CZ/RO), **tranche prix 150-400 €**, et **boutiques 6-12 mois avec ≥ 100 ads** (les scaleurs confirmés). Découvertes vérifiées :
| Boutique | Produit INÉDIT | Act./Inact. | Marché FR |
|---|---|---|---|
| **aeropure.com.au** (AU/NZ, 11 mois) | **Purificateur d'air anti-acariens/allergènes 120 AUD (~70 €)** — funnel **8 advertorials** (acariens, allergies, animaux, particules) | **170 / 0** | ✅ **VIERGE : 17 ads, aucun concurrent réel** (veloruna=masque vélo, r-pur=masque, felinutra=chat) |
| **ouvraauto.store** (AU, 11 mois) | **TitanLock™ antivol volant 69 $ + pochette Faraday 15 $** (anti-vol par relais de clé) | **44 / 0** | 🟡 leader FR existe (vilya.fr, 14 liens sur 27 ads) |
| trysleepease.co (US, 3 mois) | SleepEase Pro anti-ronflement 299 $ | 335 ads | ⚠️ claims médicaux (apnée) = risque Meta + halal |
| wellfittreadmill.com (UK+DE) | Tapis de marche pliant 159-699 $ | — | duplication UK→DE observée |
| musspark.com / tiltago.com | Musspark S1 Mini 179 $ · TiltaGo Motion Gaming Board 62 $ | mono | à qualifier |
| quantumpadel.co.uk (GB) | Balles de padel 20 £ (90 liens) | 130 / 290 | consommable, ratio moyen |
**+ bryngrill.fi découvert : le panier de grill est désormais sur 4 pays (NO/DK/SE/FI)** — duplication cross-market confirmée.
Note outil : le filtre **Niche** de TrendTrack est inactif sur l'abonnement, et la **pagination par URL ne fonctionne pas** (page=2/3/4 renvoient la page 1) — passer par le bouton de pagination.

**🇫🇷 2026-07-25 — ROUND 9 : fenêtre 5-10 mois (consigne user).** Grille `minDate=2025-09-25 / maxDate=2026-02-25` + 2k-300k · ≤8 prods · 25-150 · ≥50 ads moy 7j. 4 boutiques **FRANÇAISES** inédites vérifiées :
| Boutique FR | Produit | Act./Inact. | Lecture |
|---|---|---|---|
| **maisoncorval.com** (9 mois) | **Corval Wallet 2.0 — portefeuille 59-79 €** + tracker, ceinture | **510 / 2300** | mass-testeur mais **5 listicles/advertorials** (`corval-wallet-listicle1/3/5`) + 2e domaine `portefeuille-corval.com` = duplication |
| **monpetitcurieux.fr** (6 mois) | **Feutres acryliques / pailletés enfants 29,90 €** (48/57 liens) | **420 / 2500** | niche parents-enfants, gros testeur de créas |
| **brivell.com** (9 mois) | Ustensiles cuisine éco (cire d'abeille, spatule) 12,90-29,90 € | 280 / 380 | 89 liens vers la home = funnel boutique |
| **maisonorbaal.com** (8 mois) | Magic-Chiffons microfibre 24,99 € + balai 360° | 73 / 290 | 41/41 liens sur les chiffons |
⚠️ Ces 4 ont des ratios actives/inactives faibles (1:4 à 1:6) = profil **mass-testeur de créas** (la forma tolère 1 active / 4-5 inactives). Intérêt réel : ce sont des **preuves directes sur le marché français** et leurs listicles sont copiables.
🔎 Vérification annexe : `aeropure.be` = société B2B belge (dentaire/industrie) et `aeropure.fr` = nettoyage à Châlons — **aucun lien avec l'australien, le marché FR reste libre**, mais le nom « AeroPure » est indisponible en .fr/.be → prévoir une autre marque.
🛠️ Contrainte outil découverte : **si la fenêtre du navigateur est trop étroite, TrendTrack bascule en mode mobile et renvoie 0 résultat** (message « Fonctionnalité Desktop ») → toujours vérifier la largeur (≥ 1400 px) avant de conclure qu'un marché est vide.

**✅ 2026-07-25 — ROUND 10 : méthode forma stricte TrendTrack → Meta, fenêtre 2-6 mois** (`minDate=2026-01-25 / maxDate=2026-05-25`), avec en plus le **critère d'ancienneté des ads (> 15 j)** mesuré via `start_date[max]` :
| Boutique | Produit (destination des ads) | Actives | Inactives | dont > 15 j |
|---|---|---|---|---|
| **provalysea.com** (LYSEA, IT, 5 mois) | **Chaussettes fibre de bambou** 24,90-44,90 € (63 + 50 liens) + advertorial senior `a-58-anni-ogni-mattina` | **810** | 610 | **640** ⭐ |
| **exploreressentialsofficial.com** (AU, 4 mois) | **Lunchbox chauffante portable 198 AUD** (46 + 10 liens) | **140** | **16** | **90** ⭐ |
| **aussiecomfortclinic.com** (AU, 4 mois) | **Coussin orthopédique 69,99 AUD** (23 + 15 liens) + semelles + collection nid d'abeille | **68** | **0** | 38 ⭐ |
| zentrum-fussgesundheit.com → wearstepz.com (DE, 5 mois) | Semelles fasciite plantaire (55 liens) | 79 | 320 | **15 seulement** → faux positif, veille hebdo |
**Découverte méthodologique** : la recherche **directe dans la bibliothèque Meta par mots-clés d'accroche** (méthode forma n°4, jamais utilisée jusqu'ici) fait remonter des boutiques **absentes de TrendTrack**. Testé sur « fini les » et « en 30 secondes » (FR) → **neodrive-fr.com** (accessoires auto : aspirateur voiture sans fil 69,90 €, pare-soleil, gonfleur ; **290 actives / 1300 inact., les 290 ont > 15 j**) et **elios-shop.com** (rasoir 5-en-1 39,90 € ; **470 / 660, dont 320 > 15 j**, 45 liens sur LE produit). TrendTrack n'indexe qu'une partie des boutiques Shopify → **toujours croiser les deux sources**.

**🏁 2026-07-29 — VERDICT COACHS : ✅ GO sur le KIT DE COMPRESSION DE VOYAGE (TravelVac Pro, tryrhona.com).** L'aiguiseur à rouleau (stenolab) est recalé « déjà beaucoup vu » — même motif que la rallonge à cliquet du round 1. **Produit retenu : pompe à vide + sacs de compression bagages** — preuve : tryrhona.com 🇺🇸 4 mois, 63,95 $, **710 actives / 590 inactives dont 410 > 15 j**, funnel 3 advertorials, décliné UK/CA/AU, décollage SimilarWeb 749 → 6 195 → 14 436 (≈ 2,5 mois réels). Consigne coach : **lancer l'analyse concurrentielle et de marché (module 2 / Étape 0.1)**.

**✅ 2026-07-29 — Étape 0.1 EXÉCUTÉE (analyse concurrentielle & marché).** Livrable complet : [[05_CERVEAU_META_ADS/Campagnes/Kit-compression-voyage/2026-07-29 - Analyse concurrentielle et marché (Étape 0.1)]]. L'essentiel :
- **Rhona accélère encore** : 830 act / 610 inact (+120 actives en 3 j), offre 63,95 $ barré 127,95, pompe 34,95 $ en upsell, funnel 2 advertorials (listicle « physique 5 000 Pa » + review « Nobody told me ») — structure copiable, mais auteures fictives/faux -50 % à NE PAS copier (☪️).
- **Marché FR OUVERT** : 1 seul concurrent direct validé, **aerpack.com** (monoproduit identique 59,90 €, 20 act/19 inact, ads depuis le 26 mars, **0 trafic SimilarWeb** = jamais décollé). sac-cabine.com = géant adjacent (sac à dos cabine, 920/40 000, 22 K visites) sur la MÊME douleur « 70 €/vol » = la demande FR est prouvée. Casa Corner = compression maison. Le reste = mass-testeurs.
- **SEO FR** : que du retail généraliste (Decathlon/Amazon/Compactor/Nordace), aucun annonceur FB ne ranke → pas de marque installée sur le kit pompe+sacs.
- **US = saturé** (2 200 ads, 7+ boutiques dédiées : nobl, twopackbag, aerless, overpack, jennibag…) → viser FR. DE(59)/ES(28, dont airback.es)/IT(36) peu occupés = scaling horizontal plus tard.
- Angle n°1 FR : **frais bagages low-cost** (Ryanair/EasyJet) ; timing été favorable.

**✅ 2026-07-29 (soir) — CRÉA GAGNANTE IDENTIFIÉE + PLAN 2+2 PRÊT.** Sourcing déjà validé par l'utilisateur ✅. Marché de lancement tranché : **FRANCE (+BE/CH)** (règle forma débutant : pas US, pas DE). La créa gagnante de Rhona = **« Flight attendant rating » 1:53 du 25 avril** (plus vieille active, n°1 impressions, ~8-10 duplications, cut 0:59 dérivé) ; n°2 = « Baggage handler debunk » 2:30 (« 9 publicités utilisent ce contenu »). **Vidéos téléchargées + scripts transcrits (faster-whisper GPU) + frames extraites** → décomposition complète et plan de testing dans [[05_CERVEAU_META_ADS/Campagnes/Kit-compression-voyage/2026-07-29 - Créa gagnante Rhona + plan 2+2]]. ⚠️ Gate halal : l'actrice de la gagnante = femme sans hijab + faux expert → script conservé, forme à adapter (sans-visage voix off OU homme — décision utilisateur), claims techniques à vérifier sur notre produit.

**⚠️ 2026-07-29 (nuit) — GATE HALAL SUPPRIMÉ DÉFINITIVEMENT** (décision utilisateur explicite, confirmée). Plus aucun filtre religieux sur ce cerveau : la copie de A peut être à l'identique (actrice), la vidéo C est copiable, musique OK. Restent : politiques Meta + GATE BUDGET. CLAUDE.md + mémoire + doc créa mis à jour.

**▶️ PROCHAINE ACTION RÉELLE :**
1. **Décision utilisateur (production créas)** : qui joue l'hôtesse de la copie de A — créatrice UGC à recruter, génération IA, ou tournage perso (mains + voix off restent possibles aussi) ?
2. **Commande test AliExpress** (💸 GATE BUDGET : OK avec montant) → à réception : filmer les rushs en suivant le shot-list frame par frame + vérifier les claims (5 000 Pa, 90 sacs/charge…).
3. Mini-persona 1 h (avis Amazon + pubs Rhona) pour les verbatims de paraphrase FR.
4. Boutique testing : **calquer la fiche produit Rhona de près** — 🔀 découverte 30-07 : la page « Rhona » (996432166885848) envoie 25/25 pubs (dont la vidéo A 1:53 depuis 3 mois, id 1339657304876644) **direct fiche produit** → le testing copie CE funnel, sans advertorial ; l'advertorial « 7 Reasons » passe en vague 2 (scaling façon page persona The Travel Guru). ([[05_CERVEAU_META_ADS/_Ressources/Checklist - Création boutique testing]])
5. [[05_CERVEAU_META_ADS/_Ressources/Constantes compte]] + chauffe du Business Manager ([[compte-pub-restreint]]).
6. 💸 GATE BUDGET : budget test forma ~200 € FR — aucune dépense sans OK explicite.

<details><summary>Historique de l'ingest (déplié)</summary>

**📚 2026-07-20 — Ingest wiki de la formation : modules cœur TERMINÉS.** Ingérés : Intro, Mindset, 1 Recherche produit, 2 Analyse concurrentielle, 3 Persona, 4 Boutique, 5.1/5.2 Créatives, **6 Testing (leçons)**, **Scaling**. Le PLAYBOOK contient désormais la méthode complète Étapes 0.0 → 5. **⚠️ RESTE À FAIRE : (1) lire les 6 coachings Testing `084-089` (lecteurs coupés par la limite de session, reprise possible après reset) ; (2) petits modules (Email marketing, Google Ads, Pinterest, TikTok, SEO, Photoshop, Fiscalité) ; (3) 9 coachings groupés + 12 rediffusions live.**

**📼 2026-07-19 — Formation Qamar Ecom : transcription TERMINÉE ✅** : **153/153 vidéos / 85,6 h** transcrites dans `raw/formation-qamar-ecom/` (sommaire : [[05_CERVEAU_META_ADS/raw/formation-qamar-ecom/00-SOMMAIRE|00-SOMMAIRE]]). Pipeline local yt-dlp + faster-whisper GPU, ~5 h de traitement (recette réutilisable : mémoire `formation-qamar-transcription` — à relancer si le formateur ajoute des vidéos). **Étape suivante : ingest wiki high-touch module par module (validation takeaways par l'utilisateur) — commencer par les modules cœur Meta Ads (6 : Testing Meta Ads, puis Créatives 5.1/5.2, puis Scaling).**

**🆕 2026-07-19 — Cerveau créé** (clone du système Vinted, conforme au pattern LLM Wiki de Karpathy — vérifié contre la vidéo BenBK). À faire pour démarrer :
1. Renseigner [[05_CERVEAU_META_ADS/_Ressources/Constantes compte]] (Business Manager, compte pub, page, pixel, budget test par défaut).
2. Choisir le 1er produit à tester **via la méthode de recherche produit** ([[📖 PLAYBOOK Meta]] Étape 0.0 : preuve d'un concurrent parti de zéro < 6 mois, marge x3-x4, 30-50 ads actives) + brief [[05_CERVEAU_META_ADS/_Templates/Template - Brief Campagne]]. _(Aucun produit présélectionné — Le Sac Chat relève d'un autre contexte, retiré le 2026-07-20.)_
3. Vérifier le tracking (pixel + CAPI) avant toute dépense — [[📖 PLAYBOOK Meta]] Étape 1.
4. (Optionnel) Installer Obsidian Web Clipper et le pointer vers `raw/` pour capturer articles/ressources → `/ingest`.

</details>

## Campagnes
| # | Produit | Campagne (ID) | Structure | Budget/j | Statut | Résultats clés |
|---|---|---|---|---|---|---|
| 1 | Ardoise lumineuse LED (Tildane) | `CBO – Testing – Ardoise lumineuse` (120252135592370737), compte 979626014755647 | CBO Ventes, 8 ensembles B001-B008 (France, Achat, broad), 3 pubs vidéo par ensemble = 24 | 100 € | **BROUILLON, rien publié** (22/11). Début 24/11 00:00 sur les 8 ensembles (chauffe coupée le 23/11 23:00). Version 4:5 posée sur le seul groupe « Fils » des 24 pubs (Stories/Reels en 9:16) : « Vérifier et publier » = 0 erreur sur 24 (22/11 ~22h). **PUBLIÉE le 22/11 ~22h45**, démarre le 24/11 00:00 ; pubs en cours d'examen (à vérifier le 23/11, B001 compris) | — |

## Comptes & accès
_(à renseigner — cf [[05_CERVEAU_META_ADS/_Ressources/Constantes compte]])_
