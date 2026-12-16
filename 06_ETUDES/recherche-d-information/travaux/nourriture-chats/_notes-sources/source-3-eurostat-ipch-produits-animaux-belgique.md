# Source 3 — Eurostat, IPCH ECOICOP ver.2, produits pour animaux de compagnie, Belgique

Consultée le 2026-12-16. Remplace la FEDIAF (cote 6/10), à la demande de Raji : « je veux des 8 minimum ».

- Jeu de données : *Indice des prix à la consommation harmonisé (IPCH) - ECOICOP ver.2 - indices et taux de variation, données mensuelles*, code `prc_hicp_minr`, DOI https://doi.org/10.2908/prc_hicp_minr. Dernière mise à jour : 01-12-2026 11:00.
- Filtre : géo BE ; coicop18 CP09322 « Produits pour animaux de compagnie et autres animaux domestiques (ND) » ; unités I25 (indice 2025 = 100) et RCH_A (taux annuel).
- Vue personnalisée ouverte dans le Chrome de Raji : https://ec.europa.eu/eurostat/databrowser/view/prc_hicp_minr__custom_24814644/default/table
- API (mêmes valeurs) : `https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/prc_hicp_minr?format=JSON&lang=EN&geo=BE&coicop18=CP09322&unit=I25&sinceTimePeriod=2025-11`

| Mois | Indice 2025 = 100 |
|---|---|
| 2025-11 | 100,36 |
| 2026-01 | 98,47 |
| 2026-06 | 97,12 |
| 2026-09 | 96,76 |
| 2026-10 | 99,23 |
| 2026-11 | pas disponible |

Taux annuel : +3,2 % (2025-11), −1,8 % (2026-06), −0,5 % (2026-10).

## Auteur et méthode
- Métadonnées ESMS `prc_hicp` : compilé par la Commission européenne (Eurostat) ; indices nationaux produits par les instituts nationaux (Statbel pour la Belgique) ; règles harmonisées (règlement (UE) 2016/792) ; ECOICOP ver.2 depuis les données de janvier 2026 ; pondérations publiées chaque janvier.
- Page : https://ec.europa.eu/eurostat/cache/metadata/fr/prc_hicp_esms.htm (en anglais malgré le « fr »).

## Limite
La sous-classe 09.3.2.2 couvre aussi produits vétérinaires et de toilettage, colliers, laisses, chenils, cages, aquariums, litières (Insee, COICOP 2018 : https://www.insee.fr/fr/metadonnees/coicop2018/sousClasse/09.3.2.2). C'est un indice, pas un prix en euros.

## Contrôle
Statbel, open data « Indice par groupe de produits » (`CPI All groups.xlsx`, code 09.3.2.2, base 2025) : 2026-01 101,56 ; 2026-06 97,41 ; 2026-10 99,69 ; 2026-11 99,20. Proche certains mois, éloigné d'autres (janvier). Deux indices différents (IPC national contre IPCH).

Captures : `annexes/annexe-3a-eurostat-ipch-produits-animaux-belgique.png`, `annexes/annexe-3b-eurostat-metadonnees-ipch.png`.
