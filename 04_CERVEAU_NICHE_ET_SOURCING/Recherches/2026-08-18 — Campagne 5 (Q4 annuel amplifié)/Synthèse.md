# Campagne 5 — Q4 annuel amplifié · Synthèse

> Ouverte le 2026-08-18 en parallèle de la campagne 4 (qui reste à finir : 16 lignes sur 30).
> Profil admis, acté avec Raji le 2026-08-17 : **base vendable toute l'année + amplification nov-déc prouvée sur 5 ans** (Google Trends). Les purs saisonniers (calendrier de l'avent, projecteur galaxie) sont hors périmètre par décision, même s'ils ont « marché » les Q4 précédents.
> Condition d'arrêt de la boucle : **5 candidates note ≥ 8 instruites à 100 %**, tous viviers confondus. Fast-track refusé : Raji tranche sur lot complet.

## Méthode de preuve Q4 (nouvelle, réutilisable)

Harvest Google Trends 5 ans FR par interception du XHR `multiline` (Chromium isolé, venv scratchpad — le profil Playwright partagé était tenu par une autre session). Par mot-clé : médiane 5 ans vs 12 mois (tendance), creux 12 mois lissé 4 semaines (les zéros isolés de Trends sont des artefacts d'échantillonnage, pas du désintérêt), et **amplification Q4 = moyenne nov-déc ÷ moyenne du reste, calculée PAR ANNÉE 2021-2025** — la récurrence sur 5 ans est la preuve que « ça a fonctionné à ces périodes les années précédentes », pas un pic isolé.

Volumes/intention : MCP Ubersuggest désormais autorisé (locId France = 2250) — croisé avec Trends. SERP réelle : bloquée le 18/08 (soft-ban IP Google après le harvest — se décante en quelques heures, à repasser).

## Verdict — 18 niches balayées

> [!danger] Révision du 2026-08-18, soir — veto Raji sur pièce (capture Trends 5 ans)
> **Puzzle photo, mug photo et puzzle 3d sont tombés** : plateau 10-20 hors pic, pic isolé chaque décembre = profil V7 en veto sec, « beaucoup trop saisonnier, et quand la courbe n'est pas en pique, elle est beaucoup, beaucoup trop basse ». Ma note de 8 reposait sur une faute d'application : l'assouplissement « expansion » se lit sur la forme du plateau Trends, pas sur le YoY Ubersuggest. Précédent codifié dans `Validation_Niche_Google_SEO/Criteres_Volumes_et_Intention.md` § V7. **Il ne reste qu'une survivante avec réserve renforcée : peinture par numéros** (le plateau le plus haut du balayage, ~35-40, Q4 doux ×1,8 sans pique isolée — sous le plancher 50 strict, Raji tranchera sur pièce). La table ci-dessous est conservée comme trace de l'instruction, les statuts font foi dans le classeur.
>
> **Conséquence sur l'axe Q4 entier** : la barre réelle est « niche annuelle solide d'abord, le pic Q4 en bonus » — les formes classiques du cadeau de Noël (personnalisé, jouets, coffrets) ont presque toutes un plateau écrasé. La suite de la campagne 5 cherche des plateaux ≥ 50 avec amplification douce (×1,3-1,8), pas des pics.

**4 candidates instruites** (lignes 5-8 — statuts révisés : 3 rejetées au veto, 1 réserve renforcée) :

| Niche | Note | Le fait décisif |
|---|---|---|
| **Puzzle photo personnalisé** (héros) | **8** | 33 100/mois Transactional, déc 90 500 (×4), amplification récurrente 5 ans, fournisseur 2,69-6,11 € à 10 000+ ventes, délai 13-17 j, et le pack est tenu par des nichés Shopify (Les Jeux Montessori, ad active 306 j) — pas par Photobox/CEWE |
| Mug photo personnalisé (satellite) | 6 | Déc 90 500 mais 8,47 € de port/unité + panier bas → uniquement en upsell du puzzle |
| Puzzle 3d bois adulte | 6,5 | Q4 ×3,1-3,8 stable, médiane plate, délai 5-10 j — mais **Robotime = usine qui vend en direct**, l'angle n'existe que sur les génériques |
| Peinture par numéros | 7 | Tout est bon (Q4 en croissance continue ×1,35→×1,82, la seule du balayage) SAUF champ Ubersuggest « Informational » — la SERP tranchera (FigureArt fait 219 k visites/mois dessus) |

**14 rejets documentés** (lignes 9-22), tous avec la donnée qui tue : volume sous plancher (busy board 6 600, jouet montessori 2 400, collier prénom 6 600, couverture perso 3 600, figurine 3 600, peluche géante 1 600, jeu d'échecs 3 600), pur saisonnier (projecteur galaxie ×8, carte parlante ×31 puis retombée, coffret cadeau homme base nulle), tendance morte (broderie diamant, lampe lune), bi-saisonnier février (rose éternelle).

**Une ligne de veille** : kit crochet — 5 400/mois donc mort au volume, mais seule série du balayage en vraie expansion (médiane 23→34, pic déc 2025). À rouvrir si le volume franchit 15 000.

## La lecture d'ensemble

Le vivier Q4 qui tient n'est pas « des produits de Noël » : c'est **le segment cadeau personnalisé/créatif à base annuelle** — un seul store « cadeau photo » porte le héros (puzzle) + les satellites (mug, plaid — celui-ci sous plancher seul mais vivant en catalogue). Le mot d'ombrelle « cadeau personnalisé » (33 100/mois, nov-déc 90 500, Transactional) est le mot de catégorie du store, pas une niche.

## Reprise — dans l'ordre

1. **SERP FR** (IP débloquée ?) : `puzzle personnalisé` (confirmer pack), `peinture par numéro` (trancher la réserve intention — règle : pack Shopping + boutiques = on garde, guides = on jette).
2. **Plancher détail FR** puzzle photo : Photobox/CEWE à la main ou via autre chemin (leurs pages rendent vide au scrape).
3. **Mug : délai réel** — avis « lente » ; commande test avant tout engagement Q4.
4. **Campagne 4 : 16 lignes restantes** du vivier top-scaling FR (candidates déjà repérées : pyjama zip bébé/Zipster 617 prod 133 ads, bijoux message famille/farmhousepeace 234 k visites 275 ads — attention doublon partiel « collier prénom » rejeté ici : le modèle message-card est un ANGLE, pas le mot-clé).
5. Fenêtre réelle : un store Q4 doit être live ~fin octobre. Décision de Raji sur lot complet d'abord.

## Traces

Scratchpad session : `trends_*.json` (séries brutes), `ali_*.png` (captures fournisseurs), `serp_*.png` (captchas datés), `pool_c4_topscaling.json` / `pool_q4_gifts.json` (viviers TrendTrack, 50 + 40 boutiques). Crédits TrendTrack consommés : ~750 sur 10 000 (reste ~9 250 au 18/08).
