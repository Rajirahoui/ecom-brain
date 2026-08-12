---
type: log
title: Wiki log — journal chronologique
created: 2026-07-07
updated: 2026-07-07
tags: [ecom, log]
---

# Wiki log

Append-only. Format : `## [YYYY-MM-DD] <op> | <sujet> | <detail 1 ligne>` — op ∈ ingest/query/lint/save/refactor/schema-change.

## [2026-07-07] schema-change | creation du wiki | structure initiale (sources/entities/concepts/syntheses/queries), domaine = e-commerce D2C Shopify

## [2026-08-08] schema-change | pipeline video | ajout op Transcribe + couche raw/transcripts/ (transcribe.sh : sous-titres ou Whisper local) ; ingest via /ingest-video, recette dans _Ressources

## [2026-08-08] schema-change | knowledge brain couche 2 | types concept/entity/topic étendus (aliases, relations, knowledge_domain), claims = ligne dans source (pas de fichier), anti-doublon 3 passes phase 1 (lexical + jugement Claude, sans vector DB), /concept-extract décorrélé de /ingest-video ; phase 2 (LanceDB + mlx-community/multilingual-e5-large-mlx + /brain-ask) planifiée, pas codée

## [2026-08-08] schema-change | mémoire par cerveau + hygiène noyau | suite à ingestion vidéo nath.build (archi "5 cerveaux") : ajout champ brains: (tag, pas de silo physique) sur concept/entity, ligne mémoire ajoutée aux inputs copy/design/marketing (persona/offres l'avaient déjà), rituel Hygiène du noyau ajouté à l'op Lint (CLAUDE.md § Opérations)

## [2026-08-08] schema-change | restructuration 6 cerveaux | _Brains/_Ressources/_Templates dissous dans 00_CERVEAU_MERE + 5 cerveaux spécialisés ; HALAL et SHIP GATE dans la Mère ; discipline de liens contraignante (CLAUDE.md) outillée par _Scripts/graph_audit.py et delink.py ; modularité du graph -0,009 -> +0,392 ; champ brains: renommé cerveaux:

## [2026-08-08] ingest | Google Ads / Shopping (Yass Fox, 2025-01-16) | 1re source du wiki : 17 claims horodatées, dont Merchant Center exigeant des délais décomposés identiques au site (converge avec le gate HALAL) et seuils de volume de recherche asserted par un vendeur de formation ; résultats d'élèves marqués speculation, non republiables

## [2026-08-08] ingest | concept-extract:2025-01-16-guide-complet-google-ads | 12 concepts + 5 entites + 2 topics crees, 7 relations, 0 doublon (wiki vierge) ; 8 candidats ecartes par le filtre qualite ; champ cerveaux: etendu a MERE

## [2026-08-12] ingest | guide RayEcom FREE (Rayane, @kuponktur) | page Notion scrapee (Firecrawl, la SPA resiste a un fetch simple) -> raw/web/. Source creee, 18 claims dont 17 `asserted` (lead magnet d'un programme payant, aucun chiffre mesure). Cerveau META enrichi de 2 pieces : ROAS d'equilibre **pondere par bundle** (COGS et prix moyens ponderes, recalibrage a 50 ventes puis toutes les 2 semaines) dans Regles_Scaling_et_Budgets §2bis, et nouveau Funnel_Creatif_et_Natives (TOFU/MOFU/BOFU adosse a l'awareness du BRIEF + structure de native + sa ligne licite). **4 recommandations de la source REFUSEES et consignees en contradictions** : FOMO systematique en description, prix barre en static, methode video de contournement de la detection de duplication Meta (filtre 5% + flip), et le test « passer pour le post d'une vraie personne » (faux temoignage + regle image du vault). 1 zone grise signalee sans verdict : chauffage de compte et BM loues — le vault n'a pas de regle ecrite sur les CGU des regies. Sections 1, 2, 5, 6, 7, 8 du guide non ingerees : elles appartiennent aux cerveaux NICHE, CREATION et TECHNIQUE.

## [2026-08-12] ingest | guide RayEcom — 2e passe, sections 1/2/5/6/7/8 | source completee (18 -> 46 claims), routage vers les 4 cerveaux restants. NOUVEAUX FICHIERS : 04/Lecture_Signaux_Concurrents (4 criteres de produit testable, 3 patterns de courbe d'ads, choix de marche), 03/Compte_Shopify_et_Paiements (plan, domaine, TVA, processeurs), 03/CRO_Panier_et_AB_Tests (panier, score Z, marge nette par visiteur, Clarity), 05/Retention_Email_et_SMS. ENRICHIS : 00/03_Strategie_Generale (§1bis plancher de tresorerie, §1ter duplication vs diversification), 02/offres (§3bis repertoire bundles et upsells), 04/Contacts_Agents (§A1bis seuil marketplace -> agent a 10 cmd/j). **4 CONTRADICTIONS SUPPLEMENTAIRES trouvees** (total 8) : le conseil « desactiver la taxe Shopify » est une formulation fausse et un risque fiscal (c'est un frais de service, la TVA reste due) ; le `.com` recommande « pour preserver ton anonymat » contredit l'obligation de mentions legales ; le compte a rebours de panier de 5-10 min est une fausse urgence ; l'« urgence de stock » du flow panier abandonne et le mail « comme si c'etait le fondateur ». 2 zones grises signalees sans verdict : CGU des regies publicitaires (le vault n'a de regle que sur Shopify), et reproduction de sections de sites concurrents. **Manque d'architecture revele** : aucun cerveau ne porte la retention client — logee dans META par adjacence.

## [2026-08-12] ingest | shopify.dev/docs/api/liquid | source + concept [[Liquid]] crees, 5 claims `cited`. Reference detaillee (152 filtres, 30 tags, ~137 objets) DELIBEREMENT NON ingeree : deja hors ligne dans le skill shopify-liquid-themes (4712 lignes), et page vivante qui perime a chaque release. N'est retenu que ce que la reference ne couvre pas : les 4 variantes de Liquid hors themes (notification templates, Flow, order printer, packing slip — exclusion explicite de la doc) et l'outillage officiel (Theme Check, Shopify CLI + REPL). Convergence gate : l'e-mail de confirmation est un notification template, donc la transparence dropshipping exigee par 01_Constantes_Operateur §2 vivait hors du perimetre couvert par Code_Theme_Liquid.

## [2026-08-11] refactor | discipline de liens etendue aux index | regle 6 dans CLAUDE.md : le graph d'Obsidian n'est pas oriente, donc les fichiers racine et _Systeme ne lient plus que des hubs. 61 wikilinks degrades en chemin code-inline dans 8 fichiers ; modularite +0,490 -> +0,568, intra-lobe 68% -> 81%, 0 orphelin. graph_audit.py et delink.py corriges sur 4 angles morts : dossiers en point non exclus (comptait 285 fichiers au lieu de 76), cibles .base non resolues, wikilinks entre backticks comptes comme liens, aliases ignores. Alias poses sur les 8 hubs.

## [2026-08-11] ingest | concept-extract:2025-01-16-guide-complet-google-ads (2e passe) | 5 concepts + 1 entite crees a partir des candidats ecartes en 1re passe : Validation de niche, Phase d'apprentissage, Shopping Standard vs Performance Max, Taux de conversion, Preuve inverifiable, Nabu. 1 candidat maintenu IGNORE (durabilite d'une boutique : posture d'auteur, fond deja porte par le gate HALAL) et delie dans la source. ROAS break-even resolu en alias existant de ROAS, lien source corrige en [[ROAS|ROAS break-even]]. 3 relations declarees.

## [2026-08-08] refactor | hygiene du noyau | CLAUDE.md 275 -> 190 lignes (-31% de contexte par tour) : bloc INTELLIGENCE deplace en wiki/_SCHEMA.md derriere un pointeur, table des skills et specificites Shopify degonflees (duplication), via le skill writing-for-agents
