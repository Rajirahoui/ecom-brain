# Vérification des 5 sources (2026-12-15)

Demande de Raji : vérifier que les 5 sources sont valides selon la méthode de la prof, que chaque chiffre noté est bien dans la source, mot pour mot, sans modification par l'IA, et vérifier les auteurs.

Méthode de la prof appliquée (séances 7-8, slides « Étape 5 : évaluer les sources ») :
- les 7 critères (Université Laval + pertinence) ;
- le test rapide (Université d'Artois) ;
- la méthode SIFT (Mike Caulfield) : s'arrêter, enquêter sur la source, trouver d'autres sources, remonter à l'origine.

Comment j'ai vérifié : chaque source rouverte dans le Chrome de Raji ou relue dans le fichier officiel téléchargé, puis recherche automatique de chaque phrase recopiée dans le texte de la source. Résultat : **toutes les phrases et tous les chiffres notés sont retrouvés à l'identique.** Les seules différences sont des apostrophes (' et ’) et des coupures de ligne dans les PDF.

## 1. Euromonitor International, *Cat Food in Belgium* (Passport)
- Rouvert par le lien permanent le 15-12 : 16 éléments sur 16 retrouvés mot pour mot (612 M€, +6 %, 97 M€, marques, entreprises, 780 M€, volumes 102 345 t, 58 051 t, 41 023 t, 3 271 t, 112 498 t en 2031, « inflation moderating at approximately 2% », avertissement sur l'IA, dates de clôture 20 et 27 avril 2026, « Country Report | Jun 2026 »). Date de mise en ligne : 15 juin 2026 (liste de résultats Passport).
- Auteur : Euromonitor International, organisation. **Aucun analyste nommé** dans le rapport.
- Qui est Euromonitor (page « About us ») : entreprise privée indépendante d'études de marché, plus de 50 ans, 16 bureaux, analystes dans plus de 100 pays.
- Méthode (page « Research methodology ») : décrite **en termes généraux** (sources multiples, analystes locaux, entretiens avec la profession, IA). Pas de méthode détaillée dans le rapport lui-même. Les graphiques portent « Source: Euromonitor International ».
- Points faibles à écrire : texte rédigé avec l'aide de l'IA puis relu ; chiffres 2026 = estimations et prévisions ; contexte d'inflation (2 %) écrit en avril 2026, alors que Statbel donne 5,09 % en novembre 2026 ; marques et entreprises leaders datent de 2025.

## 2. Statbel, enquête sur le budget des ménages 2024
- Page relue le 15-12 : « 17 septembre 2025 », titre, « auprès de près de 5.500 ménages belges en 2024 », ligne Chat 28 % / 25 % / 35 % / 21 %, ligne Chien 21 % / 20 % / 28 % / 8 %, « tous les deux ans » : tous retrouvés.
- Fichier Excel officiel relu colonne par colonne : « Nourriture et médicaments pour chats » (09342C) = 98,04 € de « Dépenses moyennes pour la totalité des ménages (par an en euros) » ; 855 ménages de l'échantillon ; 5 696 ménages au total ; 5 160 486 ménages dans la population.
- Qui est Statbel (page « À propos ») : « l'office belge de statistique », c'est-à-dire la Direction générale Statistique du SPF Économie. Il suit le Code de bonnes pratiques de la statistique européenne. L'enquête est l'enquête européenne HBS (Eurostat).
- **Corrections et incohérences trouvées :**
  - La page dit « près de 5.500 ménages », le fichier en compte 5 696. Les deux viennent de Statbel.
  - L'onglet « Metadata » du fichier dit que l'enquête est faite « chaque année », la page dit « tous les deux ans » (depuis 2012).
  - Le taux de réponse publié (9 %) concerne 2016 et 2018. **Aucun taux de réponse n'est donné pour 2024.** Ne pas écrire « 9 % en 2024 ».
  - « Nourriture ET médicaments » sont dans la même ligne : la dépense n'est pas celle de la nourriture seule.
- Le calcul 98,04 € × 5 160 486 ménages ≈ 506 M€ est **mon calcul**, pas un chiffre de Statbel.

## 3. Eurostat, IPCH ECOICOP ver.2, Belgique, produits pour animaux (source 3 depuis le 16-12)
- Base Eurostat consultée le 16-12-2026 : série `prc_hicp_minr` (DOI 10.2908/prc_hicp_minr), mise à jour du 01-12-2026 11:00, filtrée sur BE et CP09322. Valeurs de l'écran (annexe 3a) identiques à l'API : 98,27 (mars) ; 97,12 (juin) ; 99,80 (juillet) ; 96,76 (septembre) ; 99,23 (octobre 2026) ; novembre « : » (pas disponible).
- Métadonnées ESMS (annexe 3b) : « Compiling agency: European Commission (including Eurostat) » ; « National HICPs are produced by National Statistical Institutes (NSIs) » ; pondérations publiées chaque année avec les données de janvier ; mesure officielle de l'inflation de la zone euro. Base légale : règlement (UE) 2016/792.
- Ce que couvre CP09322 (Insee, COICOP 2018, sous-classe 09.3.2.2) : aliments pour animaux de compagnie, produits vétérinaires et de toilettage, colliers, laisses, chenils, cages à oiseaux, aquariums, litières pour chats. Donc plus large que la nourriture pour chats : pertinence « moyen ».
- Contrôle avec Statbel (open data « Indice par groupe de produits », `CPI All groups.xlsx`, code 09.3.2.2) : juin 2026 97,41 ; octobre 99,69 ; janvier 101,56 contre 98,47 chez Eurostat. Recoupement partiel : exactitude « moyen ».
- Cote 8/10 (deux réserves « Bon, mais partiel » : exactitude, pertinence).

## 3 bis. FEDIAF, *Annual Report 2026* (écartée le 16-12, cote 6/10)
- PDF officiel relu : 3 128 000 chats en Belgique (p. 28) ; ménages avec au moins un chien 28 % et au moins un chat 33 % (p. 35) ; 15 associations nationales, BEPEFA pour la Belgique ; Soulor Consulting ; données de 2024 publiées en 2026 : tous retrouvés. Page web relue : 140 millions de ménages, 49 %, 306 millions d'animaux, 29,4 milliards d'euros, 8,6 millions de tonnes, « published in June 2026 ». Le PDF (p. 1, avant-propos de Rosa Carbonell, présidente de la FEDIAF) dit 9,1 millions de tonnes et 29,3 milliards d'euros.
- Couleurs du graphique p. 35 : pas de légende sur la page. Vérifié sur les autres pages du rapport : la population de chiens est en rouge (p. 27), celle des chats en orange (p. 28). Donc 33 % = chat. À signaler comme défaut de présentation.
- **Qui est la FEDIAF (page « Our members »)** : la fédération des associations nationales de fabricants (BEPEFA pour la Belgique), mais aussi des entreprises en direct : **Nestlé Purina PetCare, Hill's Pet Nutrition, Mars Pet Care**, WellPet, Affinity Petcare. Mars et Nestlé Purina sont les deux premières entreprises du marché belge selon Euromonitor (Royal Canin appartient à Mars). **Intérêt commercial fort : à écrire au critère « objectivité ».**
- La phrase « la Commission européenne cite nos chiffres » est écrite par la FEDIAF elle-même : non vérifiée ailleurs, ne pas la reprendre comme un fait.
- PDF créé le 28 mai 2026, mis en ligne en juin 2026.

## 4. SPF Santé publique, FAQ sur le règlement (CE) n° 767/2009
- PDF officiel relu : titre complet « … (avril 2026) », 16 pages, numéro de téléphone gratuit (1.11), langues par région (1.12), allégations prouvées et étiquette « trompeuse » sinon (1.13) : tous retrouvés.
- Auteur : le document ne nomme pas d'auteur. On cite donc l'organisation : SPF Santé publique, Sécurité de la Chaîne alimentaire et Environnement. Les propriétés du fichier donnent « Dumont de Chassart Quentin » : c'est le créateur du fichier Word, pas une signature. Ne pas le citer comme auteur.
- Rôle du SPF (page « Réglementation des aliments pour animaux ») : la DG Animaux, Végétaux et Alimentation fixe les normes et les règles d'étiquetage ; l'AFSCA contrôle.
- Dates qui ne concordent pas : page « mise à jour le 06/03/2026 », PDF intitulé « avril 2026 », fichier créé le 11 juin 2026. Pour l'APA : (2026).

## 5. Menniti et al. (2026), *Veterinary Record*
- Texte complet relu sur PubMed Central : 13 magasins, 1 002 produits relevés, 84 exclus, 918 analysés, 35 fabricants, 50 marques, 622 humides (68 %), 296 secs (32 %), 599 en grammes (65 %), 319 en emballage (35 %), 129 pour chats castrés, stérilisés ou d'intérieur (14 %), aucun financement : tous retrouvés mot pour mot. Faute « 296 (322%) » bien présente dans le tableau 2.
- Référence : Vet Rec. 2026 May 31;199(2):e87–e97, DOI 10.1002/vetr.70802, PMCID PMC13377937.
- Relecture par des pairs : reçu le 28-07-2025, révisé le 25-03-2026, accepté le 01-04-2026.
- Revue : *Veterinary Record*, revue officielle de la British Veterinary Association, publiée par Wiley.
- Autrice principale de correspondance : **Myriam Hesta, professeure ordinaire (« Full professor ») à la Faculté de médecine vétérinaire de l'Université de Gand**, nutrition vétérinaire (UGent Research Explorer, ORCID 0000-0001-9423-9765).
- Liens d'intérêt déclarés : chaire Royal Canin (A. Verbrugghe), bourse Royal Canin Canada (F. Poblanno), honoraires de fabricants (A. Verbrugghe, M. Hesta), résidence sponsorisée par Dechra (M. F. Menniti). F. Poblanno travaille aujourd'hui chez Hill's.

## Bilan
Les 5 sources existent, sont lues en entier et disent exactement ce qui est noté. Aucune n'est parfaite, et chaque défaut ci-dessus deviendra la « limite » ou une appréciation « pas bon » dans son tableau, comme le demande la consigne.
