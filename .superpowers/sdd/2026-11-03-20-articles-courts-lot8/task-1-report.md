# Task 1 report

Implemented `verif-t1.py` (test + `etat_collection` + `produits_en_ligne` + cibles.json writer). Fail-closed: any GraphQL `errors`/missing `data` raises RuntimeError.
Path used: `.superpowers/sdd/2026-11-03-20-articles-courts-lot8/` (brief path stale). `etat_collection(handle, store="chateliers")` takes a store arg.

## TDD
RED: test-only file run -> `NameError: name 'etat_collection' is not defined` (expected, function absent).
Mid-way: first implementation raised "Field 'products' doesn't accept argument 'query'" (fail-closed worked, not read as VIDE); switched to `products(first:250)` + client-side ACTIVE filter.
GREEN: `python3 .superpowers/sdd/2026-11-03-20-articles-courts-lot8/verif-t1.py` -> prints 12 states, `PASS`. The ABSENTE assertion is a real network call on both stores.

## Files
verif-t1.py, cibles.json, task-1-report.md (all under the sdd dir)

## States (11 real handles + 1 deliberate absent)
chateliers arbres-a-chat ACTIVE (17 en ligne) | griffoirs ACTIVE (6) | arbres-muraux ACTIVE (6) | accessoires ACTIVE (2) | pieces-de-rechange ACTIVE (4)
calinuage doudou ACTIVE (27) | doudou-plat ACTIVE (27) | doudou-ours **VIDE** | peluche-lapin ACTIVE (3) | cadeau-naissance ACTIVE (34) | coffret-naissance ACTIVE (1: trio-naissance-peluche-doudou-plat-lange) | doudou-personnalise ACTIVE (16)
collection-qui-nexiste-pas-du-tout: ABSENTE (both stores)
Every ACTIVE collection has products with onlineStoreUrl.

## Concern
`doudou-ours` is VIDE. Maille by Calinuage spec § 4 article 5 `sieste-bebe-9-mois` (line 49). Closest non-empty probed alternative: `doudou` (or `doudou-plat`, same 27 products). Not substituted; controller rules. cibles.json omits doudou-ours.

## Self-review
All 12 probed. No mock. Existing gate untouched. cibles.json only lists collections in ACTIVE state.
