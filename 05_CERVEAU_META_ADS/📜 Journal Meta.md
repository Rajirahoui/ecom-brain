# 📜 Journal sessions — Meta Ads

> Historique daté, append-only. L'état courant vit dans [[🗂️ DASHBOARD Meta]].

## [2026-07-19] Création du cerveau
- Cerveau **Obsidian Meta** créé par Claude Code, clone du système Vinted (lui-même issu d'Etsy / pattern LLM Wiki de Karpathy).
- Méthode validée contre la vidéo « Un second cerveau Obsidian + Claude » (BenBK) : structure identique (raw/ → wiki/ → CLAUDE.md + commandes ingest/query/lint/save) + couche opérationnelle en plus (PLAYBOOK, DASHBOARD, gates).
- Créé : CLAUDE.md, 🚀 START HERE, 📖 PLAYBOOK (squelette), 🗂️ DASHBOARD, wiki vide (index + log), 4 slash commands, _Ressources (constantes + setup), _Templates (brief campagne, brief créa, analyse concurrent).
- Wiki vide : aucune source ingérée pour l'instant.

## [2026-07-19] Transcription intégrale de la formation Qamar Ecom (lancée)
- Formation Kajabi **Qamar Ecom** (propriété de l'utilisateur) : 21 modules, **153 vidéos, 85,6 h**. Aucun sous-titre à la source → transcription locale.
- Pipeline monté par Claude Code : session Chrome `playwright-meta` (login user) → extraction des 153 IDs Wistia → yt-dlp (mp4 224p) → **faster-whisper large-v3-turbo sur RTX 3060** (x20-28 temps réel) → 1 md par vidéo (frontmatter + transcription horodatée) dans `raw/formation-qamar-ecom/`, mp4 supprimé après.
- Créés : `raw/formation-qamar-ecom/00-SOMMAIRE.md` (plan complet) + `_manifest.json` (ordre canonique). Batch détaché resumable, ~4-5 h estimées.
- Qualité vérifiée sur les vidéos 001 et 003 : français fidèle.
- Prochaine étape : ingest wiki high-touch module par module après fin du batch.

## [2026-07-20] Ingest wiki intégral de la formation — TERMINÉ
- **153/153 vidéos ingérées** (85,6 h). Mode : automatique sur décision de l'utilisateur (« tu as tout retranscrit donc tout est bon »), sans validation par module.
- **Méthode** : un sous-agent lecteur par fichier (les coachings > 1 h font caler un agent qui en lit plusieurs), consigne « ne remonter que le nouveau, le plus précis ou le contradictoire », puis écriture des pages par le fil principal.
- **Résultat** : **79 pages wiki** (sources, concepts, entités) + PLAYBOOK Étapes 0.0 → 5 + 3 recettes dans `_Ressources/`.
- **☪️ GATE HALAL réaligné** sur les seules positions de la formation (vidéo 003) — le standard maison plus strict a été retiré partout sur consigne de l'utilisateur.
- **Le Sac Chat retiré** du cerveau (autre contexte).
- Corrections structurelles notables obtenues en fin de parcours (cf `wiki/log.md`) : distinction budget quotidien / dépense cumulée de cut, « faire des ventes ≠ traction », structures vidéo vs statique distinctes, le CTR comme fonction du CPM, diagnostic élargi jusqu'à l'infrastructure du pays.
- **Prochaine étape : opérationnel** — constantes compte, puis première recherche produit.
- **Fin du batch (22h52)** : 153/153 vidéos transcrites (85,6 h d'audio, ~5 h de traitement GPU au total). 4 échecs réseau (micro-coupure DNS à 22h06 sur les 4 derniers coachings d'avril 2026) → worker relancé en resume, rattrapés en 20 min. 0 mp4 résiduel. Sommaire, log.md wiki et DASHBOARD mis à jour.

## [2026-07-20 → 2026-07-21] Étape 0.0 exécutée — recherche produit méthode Qamar (Passe A TrendTrack)
- **Pipeline automatisé** : API interne TrendTrack (5 grilles de filtres Trending Shops) → pré-tri Python (exclusions ingérés/cosmétiques/brandés/>150 €) → vérification bibliothèque Meta par lots (fenêtre `window.open` same-origin depuis facebook.com : comptage « X résultats », dates de début, liens de destination) → **116 boutiques dans le fichier, 64 produits 100 % validés**.
- **Trafic** : extension SimilarWeb pilotée par message interne (`chrome.runtime.sendMessage({action:'fetchData'})` depuis panel.html) — exigence des coachs. Découverte : **TrendTrack affiche les chiffres SimilarWeb à l'identique** (34 768 pour vitivie.com des deux côtés).
- **Règle du décollage** (édictée par l'utilisateur, gravée au PLAYBOOK) : l'ancienneté réelle d'un shop = le premier mois où la courbe de trafic MONTE, pas la date de création. Cas : Vitivie créé oct. 2025 mais décollage mars 2026 (4,5 mois réels) ; RideCom décollage mai 2026 (2,5 mois).
- **Vérification du contenu réel des ads** (signalement utilisateur : « les ads de Vitivie sont quasi que sur le airtyke ») : recherche par URL produit dans la Library → antivol-pro = 0 ad active, tracker-gps = 180 actives/130 >1 mois. **L'antivol de volant était une fausse preuve** — le produit prouvé de Vitivie est le traceur GPS GP90. Wildbeartools contrôlé : 310 ads sur la rallonge ✅. RideCom : 25/25 liens de destination vers l'intercom ✅.
- **TOP 3 final (décision utilisateur)** : 1) Traceur GPS sans abonnement GP90 · 2) Rallonge déportée pour clé à cliquet · 3) Intercom Bluetooth moto.
- **Livrable** : xlsx au format exact de la forma (en-têtes ligne 3, TOP 3 en jaune, onglet Liste de testeurs) + Google Sheets dans le Drive de l'utilisateur (doc `1MGxY-…`), vérifié cellule par cellule. Envoi aux coachs (conversion Sheets natif + partage Éditeur + Discord Weekly recherche) = gestes utilisateur avant le mardi 23h59.
- Incidents notables : collages Sheets qui bavent (fix : frappe directe au clavier après Delete) ; cache de conversion Drive (fix : corbeille + nouveau nom) ; page AliExpress casse le MCP (fix : WebFetch) ; rate limit Meta sur les rafales d'onglets.
- Pas de repo git sur ce PC → pas de checkpoint, OneDrive versionne (noté conformément au CLAUDE.md).

## [2026-07-24] Recherche produit ROUND 2 (après verdict coachs « preuve ok mais souvent vu »)
- Balayage TrendTrack pays par pays (15 pays), filtres exacts forma dans l'interface + 2 grilles assouplies via API interne (371 boutiques brutes).
- 9 finalistes vérifiés Ads Library : comptage actives + inactives + URL de destination des ads (règle Vitivie).
- Meilleurs ratios : stenolab.no 400/3 (aiguiseur à rouleau), safetysam.au 61/2 (TPMS caravane), bryngrill.no 400/10 (panier grill, déjà dupliqué NO→DK→SE).
- getbolthero.com US = même produit que wildbeartools (rallonge clé à cliquet du round 1) : confirmation que la niche imprime, mais « souvent vu » désormais documenté.
- Détail complet : 🗂️ DASHBOARD § 2026-07-24. Data : .playwright-mcp/tt-sweep-2026-07-24.json.

## [2026-07-24 soir] Recherche produit ROUND 3 | stenolab gardé, 3 nouvelles grilles × 15 pays (219 boutiques, 66 nouvelles) | verdict : reeest.com (couette lavable IT, 220/67) meilleur nouveau, couchcloud (54/0), lanterne solaire = produit à 2 boutiques (trykaliqo instable → myvelkoo). Détail DASHBOARD § 2026-07-24 soir.

## [2026-07-24 nuit] Méga-balayage TrendTrack | 2 570 boutiques (15 pays, toutes grilles cumulées) → 1 945 produits candidats (CSV) dont 404 en fenêtre <6 mois | livrables : Campagnes/_Recherche-produit/2026-07-24 - Catalogue 1945 produits TrendTrack.csv + note TOP 100

## [2026-07-24 nuit] ROUND 4 monoproduits (mode visible) | 14 marchés à l'écran, filtres forma joués (mono ≤1 · 6m→1an · ads 50→30 · trafic 5k) | TOP 3 nouvelles niches : sierna.co (selle vélo, 100/26, advertorial) · cocoseat.com (coussin assise, 170/180, 30/30 liens produit) · kurasko.no (chaussure Cloud hallux, 47 act, advertorial) | morts écartés : noova (0/92), tidyminds (6 act)

## [2026-07-24 nuit] ROUND 5 pépites early-market (trafic 2k-20k, visible) | 14 marchés | PÉPITE : nordslip.se — affûteur chaîne tronçonneuse, 79/63, triple duplication .se/.no/.fi déjà lancée, FR vierge | cutmax 60/180 faible, dream-flops trop petit, norrheim mort | exclus : vesterez+nordicretro (contrefaçon), merch/numérique/cosméto

## [2026-07-24 nuit] Analyse marché FR 1re passe (Ads Library country=FR) | aiguiseur rouleau : 0 ad = VIERGE (générique 19 ads sans shop dédié) → GO stenolab-FR | affûteur tronçonneuse : 4 ads/1 annonceur → GO nordslip-FR | selle confort : 91 ads/10 annonceurs → occupé, sierna challenger

## [2026-07-25] ROUND 6 filtres à fond (visible, électrique inclus) | vues Weekly Gems/Top Scaling/Record d'ads testées (= grosses marques, pas des preuves) ; filtre Croissance du trafic +100%/3m croisé aux critères winner = 28 shops mondiaux dont stenolab | 3 nouveaux dossiers : tryrivanta 710/24 (power bank urgence, FR quasi vierge) · pestproofco 830/60 (piège moustique, 11 advertorials, FR occupé) · getnovira 120/21 (brasero FireNest) | TOP 3 final : stenolab · rivanta · pestproof(hors FR)

## [2026-07-25] ROUND 7 Shops | filtre Niche = inactif sur l'abonnement (noté) | 2 pépites : mynexdrive 240/0 (module AFM, non duplicable FR car V8 US) et 1sthour 270/6 (Trauma Kit 59$, monoproduit, FR ouvert 30 ads dispersées) | classement final des 33 ratios consigné au DASHBOARD

## [2026-07-25] ROUND 8 nouvelles grilles (PL/IE/AT/FI/CZ/RO, prix 150-400, shops 6-12 mois >=100 ads) | INÉDITS : aeropure.com.au purificateur anti-acariens 170/0 avec 8 advertorials + marché FR VIERGE (17 ads) · ouvraauto TitanLock+Faraday 44/0 · sleepease 299$ 335 ads (claims médicaux) · wellfit tapis marche UK+DE · musspark · tiltago · quantumpadel | bryngrill.fi = 4e pays | outil : filtre Niche inactif, pagination URL KO

## [2026-07-25] ROUND 9 fenêtre 5-10 mois (consigne user) | 4 boutiques FR inédites : maisoncorval (portefeuille 59€, 510/2300, 5 listicles + 2e domaine) · monpetitcurieux (feutres enfants 29,90€, 420/2500) · brivell (ustensiles cuisine éco, 280/380) · maisonorbaal (chiffons microfibre, 73/290) = mass-testeurs mais preuves directes marché FR | aeropure.be/.fr = homonymes sans lien (marché FR libre, nom à changer) | BUG OUTIL : fenêtre navigateur étroite => TrendTrack en mode mobile => 0 résultat trompeur

## [2026-07-25] ROUND 10 méthode forma stricte (TrendTrack -> Meta, fenêtre 2-6 mois + critère ads >15j) | LYSEA chaussettes bambou IT 810 act/640 >15j ⭐ · Explorer lunchbox chauffante AU 140/16, 90 >15j ⭐ · Aussie Comfort coussin orthopédique 68/0 ⭐ · stepz semelles = faux positif (15 ads >15j seulement) | + méthode Ads Library par mots-clés (n°4 forma) découvre des shops absents de TrendTrack : neodrive-fr (accessoires auto, 290 act toutes >15j) et elios-shop (rasoir 5-en-1, 470/660)

## [2026-07-25] Livrable consolidé | Campagnes/_Recherche-produit/2026-07-25 - Candidats valides Ads Library.md : 10 dossiers du podium + 6 boutiques FR + funnels advertorial à copier + écartés motivés + rappels méthode + contraintes outil

## [2026-07-25] ROUND 11 US fenêtre 2-6 mois >=100 ads | 3 nouveaux validés : tryrhona TravelVac Pro 63,95$ (710 act/410 >15j, 3 advertorials, décliné UK/CA/AU) · geniecloth chiffon magique 29,99$ (150/8, 110 >15j, monoproduit) · waggingrights Dog Dock 135$ (150/12, 150 >15j = 100%, décliné UK) | fiche Campagnes/_Recherche-produit mise à jour

## [2026-07-26] Livrables coachs | 5 fichiers CSV TOP 3 générés dans Campagnes/_Recherche-produit (15 produits retenus sur 35 boutiques vérifiées) : n1 stenolab+aeropure+dogdock · n2 rhona+1sthour+lunchbox · n3 lysea+coussin ortho+chiffon · n4 bryngrill+TPMS+affûteur · n5 brasero+housse canapé+couette | format : 1 seule URL (marché principal) + autres marchés en notes | écartés motivés : ratios x10, marchés FR pris, non duplicables, gate halal

## [2026-07-26] Sheets coachs TOP 3 n1 créé au format exact du 1er fichier (colonnes : Nom produit | commentaire coach | Url | Bibli publicitaire | Active Ads | Inactive Ads | Ads active +1 mois | Similar Web | Note | TOP 3) → docs.google.com/spreadsheets/d/1-B7cVh5hNf2qV7RbO_B6URI38xIUQw0oTU9PtMyoGB4 | DONNÉES SIMILARWEB AJOUTÉES via extension : stenolab 306→4938→24307 (décollage MAI = preuve réelle 2 mois !) · waggingrights 0→4568→11363 (décollage mai, 2,5 mois) · aeropure 3170/4066/4026 = TRAFIC PLAT sur 11 mois = réserve signalée au coach | ads >1 mois mesurées : stenolab 360, waggingrights 130, aeropure 42

## [2026-07-26] ⭐ VRAI TEMPLATE COACHS TROUVÉ | Le modèle officiel est 'Recherche produit - QAMAR ECOM V2' (docs.google.com/spreadsheets/d/1lBQrWVAhfw2tp1dIb17t3FOt2Bf8qFWpAzAF5Zp_MNw) : Fichier > Créer une copie. Structure = ligne 2 en-têtes (Nom du produit | Url du site | Bibli publicitaire | Active Ads | Inactive Ads | Ads active +1 mois | Date creation du prod | Trafic/mois | Note) + section MON TOP 3 PRODUITS (#1/#2/#3) + sections 'Méthode de recherche 1/2/3' + onglets 'Liste de testeurs' et 'Analyse'. | LIVRÉ : copie remplie = docs.google.com/spreadsheets/d/1e2Qol7U2gap_7-pvESS3YV7coMeo1kcmCMTXwz8n-UU (TOP 3 stenolab/dogdock/aeropure + 10 produits méthode 1 + 2 produits méthode 2 Ads Library) | ATTENTION : insérer des lignes écrase les libellés de sections, les remettre après.

## [2026-07-26] 5 GOOGLE SHEETS COACHS LIVRÉS (template QAMAR ECOM V2, 1 TOP 3 différent par fichier, 15 produits au total)
- n1 https://docs.google.com/spreadsheets/d/1e2Qol7U2gap_7-pvESS3YV7coMeo1kcmCMTXwz8n-UU — affûteur rouleau / Dog Dock / purificateur air (+ 10 produits méthode 1 + 2 méthode 2)
- n2 https://docs.google.com/spreadsheets/d/1unvKDBMHeNNo5aPjqbUJUkg6XSnQyBs8DgtdV-l9S0k — kit compression Rhona / Trauma Kit / lunchbox chauffante
- n3 https://docs.google.com/spreadsheets/d/1E57gi0AnUKRa6Y0R00JhrO2AWSaUll2nFBuORGtx8zk — chaussettes bambou Lysea / coussin orthopédique / chiffon magique
- n4 https://docs.google.com/spreadsheets/d/1cLrCIjGHFDMlCU3052R7Ib-FgZbjzhu-Yy2j-2lf3hU — panier de grill / TPMS caravane / affûteur tronçonneuse
- n5 https://docs.google.com/spreadsheets/d/1y04M0iwFHdQoGtypTlS2C2U-XdC-zpHbCr6fyNSjGM0 — brasero FireNest / housse canapé / couette lavable
Courbes SimilarWeb ajoutées partout (règle du décollage) : rhona 749/6195/14436 · 1sthour 9045/26490/45390 · explorer 0/1151/5419 · lysea 0/2414/3521 · aussiecomfort 0/11114/3799 (PIC PUIS RECUL signalé) · geniecloth 0/953/4199 · bryngrill 0/86/17112 (décollage juin, 1 mois) · safetysam 1938/2368/12068 · nordslip 1941/4058/7063 · novira 1896/14650/12349 · couchcloud 0/0/911 · reeest 0/318/909

## [2026-07-29] Verdict coachs → GO kit compression voyage (TravelVac Pro)
- Verdict sur les 5 Sheets TOP 3 : l'aiguiseur à rouleau (stenolab) recalé « déjà beaucoup vu » (même motif que la rallonge round 1). **Produit validé : kit compression de voyage / pompe à vide bagages** (preuve tryrhona.com, 710/590 dont 410 > 15 j, 3 advertorials, UK/CA/AU, décollage mai).
- Consigne coach : lancer l'**analyse concurrentielle et de marché (module 2 / Étape 0.1)** sur ce produit.
- DASHBOARD mis à jour (verdict + plan 0.1). Session en cours : Ads Library multilingue + marché FR + Google FR + funnel Rhona.

## [2026-07-29] Étape 0.1 exécutée — analyse concurrentielle & marché du kit compression voyage
- Ads Library (mode visible, contournement d'un bug d'extension qui injectait un 2e body et cassait les snapshots Playwright — purge shadow-DOM + MutationObserver).
- Rhona re-mesuré : 830/610 (+120 actives en 3 j), offre 63,95$ (-50 % affiché), pompe 34,95$ upsell, « travelvac » monde = 0 copycat. Funnel : 2 advertorials actifs décortiqués (listicle physique 5 000 Pa · review « Nobody told me »), le 3e en 404.
- Marché FR : 4 requêtes balayées → **1 seul concurrent direct : aerpack.com** (monoproduit 59,90 €, 20/19, ads depuis mars, 0 trafic) ; sac-cabine.com = géant adjacent sac à dos cabine (920/40 000, 22 K visites, possède un sac compression 74,97 € en accessoire) ; casacorner = compression maison (55/1700) ; sacadow 1 ad ; le reste mass-testeurs.
- Google FR : SEO 1ʳᵉ page = retail généraliste uniquement ; Shopping dispersé ; site:myshopify RAS.
- Marchés voisins : US saturé (2 200 ads, 7+ dédiés), DE 59 / ES 28 (airback.es) / IT 36.
- Verdict : **GO FR** (demande prouvée, concurrence directe quasi nulle), angle n°1 frais bagages low-cost. Livrable : Campagnes/Kit-compression-voyage/2026-07-29 - Analyse concurrentielle et marché (Étape 0.1).md. Reste : sourcing AliExpress, persona 0.2, AdSpy si accès, constantes compte.

## [2026-07-29 soir] Créa gagnante Rhona identifiée + plan 2+2
- Inventaire de 40 ads actives (tri impressions) : texte principal identique partout → la différenciation est vidéo. Gagnante = « Flight attendant rating » 1:53 du 25 avril (3 mois de diffusion, n°1 impressions, ~8-10 duplications, cut 0:59 dérivé) ; n°2 = « Baggage handler debunk » 2:30 (9 duplications, record du compte).
- 3 vidéos téléchargées depuis le CDN (URLs extraites des <video> de la Library), transcrites en local (faster-whisper large-v3-turbo GPU — fix : DLL cublas/cudnn de site-packages\nvidia à injecter via os.add_dll_directory) + frames extraites (PyAV, pas besoin de ffmpeg externe). Le tout dans Campagnes/Kit-compression-voyage/creas-rhona/.
- Scripts décomposés (hook/body/CTA + shot-list) et plan de lancement « 2 copies 100 % + 2 itérations de hook » : Campagnes/Kit-compression-voyage/2026-07-29 - Créa gagnante Rhona + plan 2+2.md.
- ☪️ Constats : actrice femme sans hijab (interdit de répliquer tel quel), faux experts (hôtesse/bagagiste joués), cut 0:59 = « apology sale » mensonger + fausse rareté → écarté. Script conservé, forme à adapter (sans-visage OU homme — à trancher par l'utilisateur), claims techniques à vérifier sur notre produit sourcé.

## [2026-11-03] Formation Qamar Ecom v2 — scraping, transcription, bascule de la stratégie
- **Demande utilisateur** : la nouvelle version de la formation doit remplacer la stratégie du cerveau et prendre le dessus sur l'ancienne, sans tuer la data.
- **Relevé** de learn.qamar-ecom.com (nouvelle plateforme, session `playwright-meta`) : phase 1 « 6 piliers du testing » = 65 vidéos ; phase 2 Scaling verrouillée sur le compte ; 2 vidéos en erreur sur la plateforme ; vidéos encore manquantes (dixit l'utilisateur, à compléter plus tard).
- **Différentiel** titre + durée (±3 s) : 31 vidéos identiques à la v1 (non retranscrites), **34 nouvelles ou refaites transcrites** (faster-whisper large-v3-turbo GPU, ~8,6 h d'audio) dans `raw/formation-qamar-ecom-v2/` + sommaire + manifeste. Piège rencontré : les liens Mux expirent en ~15 min → relevé par lots de 10 et téléchargement immédiat, transcription ensuite. Méthode refusée par le classifieur de sécurité : appel direct de l'API de la plateforme avec la clé de session (non contourné).
- **Ingest** : 7 lecteurs en parallèle → 4 pages sources v2, 7 nouvelles pages (proof-market, angle-switch, seasonal-launch, produit-cash-flow-vs-brand, concurrence-par-marche, carte-des-marches-ecom, product-tracker), 23 pages v1 enrichies d'un encadré « v2 fait foi ».
- **Bascule** : PLAYBOOK réécrit en v2 (v1 archivé `_Archives/`), checklist boutique v2 (v1 archivée), CLAUDE.md (hiérarchie v2 > v1), START HERE (et retrait des mentions résiduelles du gate halal supprimé le 2026-07-29), DASHBOARD, recette + scripts `_Scripts/qamar-v2/`.
- **Alertes ⚖️ laissées à l'utilisateur** : suppression du bandeau cookies, avis réécrits sans origine, prix barrés fictifs, achat de BM/comptes, copie des visuels/textes concurrents, faux témoignages en native ads.

## [2026-11-12] Jouet interactif chien (Tildane) — sélection des 8 pubs du testing
- **Demande de Raji** : sélectionner les pubs du concurrent à mettre en testing, uniquement celles qui renvoient à la fiche du produit seul, pas au pack.
- **Constat** : la page Meta de Benny & Bailey (703242512866176, ex-TinyFetch) n'a plus aucune pub active ce soir. Les 142 actives du 09-11 (US, CA, AU, NZ) ont disparu de la Bibliothèque ; site toujours en ligne. À revérifier le 13-11.
- **Sélection** : 3 pubs Benny & Bailey validées (> 1 mois) + 3 pubs TinyFetch validées (même page, même produit, 34 à 56 jours) + 2 pubs Benny & Bailey récentes. Écartées : 2 pubs pack, 1 page spéciale race. Détail, liens et alertes ⚖️ : `Campagnes/Jouet-interactif-chien/2026-11-12 - Sélection des 8 pubs du testing.md`. Vidéos TinyFetch dans `raw/concurrents/tinyfetch-pubs-2026-11-12/`.

## [2026-11-14] Ardoise lumineuse LED (Tildane) — sélection des 8 vidéos du testing
- **Relevé Bibliothèque Meta** de la page Lekverk (1427476283774522) : 79 pubs actives, 76 visuels différents, 60 de plus d'un mois (première pub le 01-10), toutes vers la fiche de l'ardoise. **0 pub inactive** : Lekverk ne coupe rien, donc le tri par impressions fait la preuve, pas l'âge seul.
- **8 vidéos retenues** (les 8 premières vidéos par impressions, de plus d'un mois). Écartées : 1 pub lancée le 12-11 (en test) et 2 pubs dynamiques (combinaison gagnante impossible à connaître). Détail : `Campagnes/Ardoise-LED/2026-11-14 - Pubs Lekverk (Bibliothèque Meta).md`.
- **Créa B001 produite** (14-11) : copie de la pub n°1 de Lekverk, refaite avec Grok 1.5, sans son, voix off française calée plan par plan à générer ensuite. Fichiers dans `Niches/jouet-interactif-chien/videos/B001-ardoise/`.

## [2026-11-20] Pack de Malocom installé (Nadia, sites de montage, Launcher Meta)
- **Demande de Raji** : ranger dans le cerveau Meta le pack donné par Malocom.
- **Nadia** (email et rétention Klaviyo) : agent `.claude/agents/nadia.md` + 10 skills dans `.claude/skills/` (`copy-qa-voice` déjà présente, même version). Méthode Meta gardée telle quelle ; seuls changés : 2 chemins (fiche produit, livraisons) et 3 défauts du pack (code orphelin, section en double, restes de la boutique de l'auteur). Mode d'emploi : `Equipe_Ads/guides/09-NADIA-EMAIL-KLAVIYO.md`. Klaviyo pas encore connecté à Claude : Nadia livre en fichiers en attendant.
- **Correction de Raji** : les règles mail de l'époque Google Ads (recette Olyvor : zéro urgence, aucun délai dans les mails) ne s'appliquent pas à un store Meta. Recette Olyvor marquée « stores Google » dans le hub et dans l'Orchestrateur ; nouvelle route `nadia`.
- **Sites de montage** : `Equipe_Ads/guides/10-SITES-MONTAGE-ET-DESIGN.md` (12 sites, pour ziad et yassine).
- **Launcher Meta Ads** : prompt rangé mot pour mot dans `_Ressources/Recette - Launcher Meta Ads.md`, pas construit. Préalable : étape 0 chez Meta, faite par Raji.

## [2026-11-22] Ardoise lumineuse LED (Tildane) — campagne Ventes testing montée en brouillon
- **Demande de Raji** : mettre la pub en place avec la méthode Qamar (vidéo 060), puis « prépare juste la CBO sans rien programmer ». Les 24 vidéos validées sur la page de revue (`Niches/jouet-interactif-chien/videos/_revue-campagne/`).
- **Construit** (Gestionnaire de publicités, Chrome Tildane « Profile 47 » via `playwright-chrome`) : campagne `CBO – Testing – Ardoise lumineuse` (120252135592370737), Ventes, budget de campagne 100 €/j ; 8 ensembles `B001` à `B008` (Maximiser les conversions, pixel Tildane, Achat, attribution standard, France seule, aucun intérêt, annonceur Tildane, début pré-rempli 23/11 00:00) ; 3 pubs par ensemble `n.1 – Complète`, `n.2` et `n.3` = les 2 hooks gardés. Méthode 060 suivie : B001 fait à la main, puis dupliqué 7 fois et chaque copie modifiée.
- **Pubs** : page Tildane sans Instagram, vidéo unique au format Original, bouton Acheter vers `tildane.com/products/ardoise-lumineuse-led`, texte réécrit du T02 Lekverk (identique sur les 24), titre « Une raison lumineuse de poser l'écran », description « Livraison gratuite et suivie ». Toutes les améliorations IA coupées (texte, CTA, retouches vidéo, effets vidéo, commentaires pertinents, détails de composition, carrousel, destinations personnalisées, génération IA). Reste listé « Informations de l'App Store », sans effet (pas d'application).
- **Contrôle** : le fichier vidéo de chacune des 24 pubs relu dans Meta (nom du fichier = bonne créa et bon hook). Liste : 24 pubs, 0 active, « Vérifier et publier (33) ». **Rien publié.**
- **Leçons techniques** : import vidéo = capter le champ fichier (`HTMLInputElement.prototype.click`), servir le fichier local par `page.route` sur une URL du même domaine, `fetch` natif d'un iframe vide, puis `input.files` + événements `input` ET `change` (le `change` seul ne déclenche rien). Escape dans l'éditeur ouvre « Publier les éléments en brouillon ? » : toujours cliquer Fermer. Meta ne charge le compte que si la fenêtre Chrome est au premier plan. La section vidéo d'une pub ne s'affiche qu'au défilement. Scripts : `Campagnes/Ardoise-LED/_outils-campagne/`.
- **Vérification complète (22/11, ~12h20), lecture seule dans Meta** : campagne Ventes, budget de campagne 100 €/j, Brouillon. 8 ensembles identiques (Brouillon, interrupteur activé, conversions, pixel Tildane, Achat, attribution standard, 23/11 00:00, France, aucune langue, aucune limite, annonceur Tildane, placements Advantage+). 24 pubs : bonne vidéo relue sur chacune, texte identique (719 caractères), titre, description, Acheter, URL, page Tildane, destinations automatiques désactivées, aucune amélioration IA (reste « Informations de l'App Store », sans effet).
- **Case « Publicités multi-annonceurs » décochée sur les 24 pubs** à la demande de Raji (cochée par défaut par Meta, visible seulement quand on ouvre plusieurs pubs à la fois, partie Format ; la pub pouvait être recadrée dans une rangée de pubs d'autres marques, contraire au format Original de Qamar). Vérifié pub par pub : décochée partout.
- Créa 8 : les 3 vidéos (complète, hook 1, hook 2) ont les mêmes images, seuls la phrase dite et le sous-titre des premières secondes changent ; fichiers différents (vérifié).
- **Dates (22/11, ~12h40, demande de Raji)** : les 8 ensembles de la campagne Ventes passés au **24/11/2026 00:00** (brouillon, vérifié ensemble par ensemble). Chauffe « Warmup page Tildane », ensemble « International » : fin avancée du 24/11 00:00 au **23/11/2026 23:00**, **publiée seule** via « Vérifier et publier » (sélection : 0 campagne, 1 ensemble sur 9, 0 pub sur 24) ; vérifiée après rechargement. Ventes toujours en brouillon (« Vérifier et publier (33) »).
- **Publication bloquée (22/11, ~19h)** : Raji a dit « publie ». « Vérifier et publier » refuse les 24 pubs : Meta exige pour le fil Instagram une vidéo entre 4:5 et 1,91:1 ; nos vidéos sont en 9:16 au format Original, améliorations coupées. **Rien publié.** Raji refuse de retirer le fil (« une opportunité en moins »). Piste retenue : une version 4:5 de chaque vidéo, posée **uniquement** sur le groupe de placements « Fils, In-stream » ; Stories/Reels gardent le 9:16 d'origine, aucune IA.
- **Incident 1.1** : la pub 1.1 a été basculée par erreur en Carrousel pendant un essai (vidéo, titre, description et bouton perdus, options IA réactivées). Remise en état puis relue : format image/vidéo unique, `B001-1-complete.mp4`, même texte (empreinte inchangée), titre, description, Acheter, URL, destinations optimisées et toutes améliorations coupées, multi-annonceurs décoché.
- **Preuve sur la 1.1 (22/11, ~20h30)** : `_fils-4x5/B001-1-complete-4x5.mp4` (recadrage 720×900 à y=190, son copié) importé et posé via « Modifier le groupe » > « Changer » sur « Fils, In-stream » (10 placements) seulement. Relu groupe par groupe : Fils = 4x5 (720 × 900) ; Stories/Reels et Colonne de droite = `B001-1-complete.mp4` (720 × 1280). Le changement réactive « Contenu multimédia flexible » : coupé. « Vérifier et publier » : la 1.1 n'a plus d'erreur, 23 sur 24 en erreur. Panneau fermé par Annuler. Capture : `Campagnes/Ardoise-LED/apercu-5-groupes-1-1.jpg`. Les 23 autres attendent le GO de Raji.
- **Version 4:5 sur les 24 pubs (22/11, ~22h, GO de Raji)** : 23 recadrages faits (`Niches/jouet-interactif-chien/videos/_fils-4x5/`, 720×900, son et durée identiques), contrôlés sur planches (zone coupée grisée). Recadrage à y=190 partout **sauf B002 à y=60** (à 190, l'étiquette « BLACK FRIDAY / JUSQU'À -39% » était coupée). Les 23 fichiers importés dans la bibliothèque, puis posés pub par pub sur le seul groupe « Fils, In-stream » (script `_outils-campagne/fils-4x5.js`). « Contenu multimédia flexible » recoupé sur chaque pub. Relu pub par pub : Fils = 4:5, Stories/Reels et colonne de droite = 9:16 d'origine, réglages par défaut = seulement « Informations de l'App Store ». « Vérifier et publier » : **0 erreur sur 24**, fermé par Annuler. **Rien publié.**
- Raji demande si Marketplace vaut la peine : on garde les placements Advantage+ (Qamar 075 [05:25] : « on laisse Advantage Plus [...] sur un testing, vous le laissez comme ça »).
- Leçons : les libellés Meta ont des espaces insécables (« 10 placements », « App Store ») : normaliser avant de comparer. « Modifier le groupe » est un texte caché de 1 px dans un bouton crayon : cliquer le bouton (`getByRole('button')`). Si un clic reste bloqué sur « stable », la fenêtre Chrome est passée derrière : la remettre devant (`premier-plan.ps1 -Marker "Gestionnaire de publicités - Gérer les publicités"`).

