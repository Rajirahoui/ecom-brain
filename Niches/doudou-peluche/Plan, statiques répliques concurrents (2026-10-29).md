---
type: plan
niche: doudou-peluche
date: 2026-10-29
---

# Six statiques répliques concurrents : plan d'exécution

> **Pour l'agent :** exécuter avec `superpowers:executing-plans`, tâche par tâche, cases `- [ ]`.

**But :** six statiques Meta Calinuage répliquées des statiques concurrentes prouvées (méthode Qamar 055/067 : visuel du concurrent + notre produit → img2img, texte posé par code), filtre HALAL. Aucune pub n'est créée : Raji valide les images puis lance.

**Architecture :** tout passe par `Niches/doudou-peluche/statiques/statiques.py` (dict `STATIQUES` → `--bases` img2img ChatGPT via `carrousel_peluches`, `--rendre` texte Fraunces par `cdp_headless`). Les références concurrentes vont dans `refs/ads-concurrents/`.

**Spec :** décisions Raji du 29/10 dans cette session : GO les 6, pas de comparaison frontale. Analyse source : `_donnees/marche/trendtrack_ads.json` (12/10) + `wiki/sources/2026-07-20-qamar-creatives-module.md`.

## Contraintes globales

- Texte jamais généré par le modèle : photo seule en img2img, texte posé par code (055 : fautes).
- Génération toujours avec une référence produit réelle du catalogue (`refs/<produit>/`).
- Gate sur chaque image : aucune femme, produit fidèle, zéro fausse urgence, zéro faux avis, zéro before/after, aucune page tierce.
- Callouts et claims : uniquement des faits des fiches (`details`, données fournisseur). Rien d'inventé.
- Offre affichée = offre réelle permanente (1 + 1 : −5 € sur le second, périmètre doudou/peluche uniquement).
- Les 3 statiques du 24/10 ne bougent pas.
- ChatGPT quota (reset 20 h) : la limite arrive déguisée en TIMEOUT ; compter les images avant de conclure à une panne.

## Points de vigilance

1. Ads Library sans login : si cookie wall bloque Playwright, réessayer en `?id=<id>` direct ; sinon capture via Chrome visible de Raji, jamais claude-in-chrome.
2. `meta-jumeau` réutilise `base-meta-double.png` (itération majeure Qamar : même image, message prix neuf) : zéro génération.
3. La native (`meta-banc`) ne passe pas par `rendre()` : la base EST la statique finale, aucun texte.
4. Un seul pilote ChatGPT à la fois (mémoire : sessions parallèles, conversation verrouillée).

---

### Tâche 1 : captures des modèles concurrents — FAITE le 29/10

**Ruling (correction Raji en cours de route) :** les modèles visuels viennent des vendeurs de peluches/doudous uniquement. Keep'Love, izybaby, Leyadoll, Maison Môme, Lapetitenuit sortent des modèles visuels ; Keep'Love ne survit que comme formule de texte à contrer. Coût si faux : des statiques calquées sur un marché qui n'est pas le nôtre.

**Ruling (outillage) :** Playwright MCP en mode extension indisponible ; Facebook sert une page blanche au headless. Captures faites en Chrome visible profil neuf (pattern `paa_google.ChromeVisible`), modals par id + recherche expression exacte `media_type=image`, créas tirées du CDN scontent.

Obtenu dans `refs/ads-concurrents/` : corolle (callouts « compagnon pour la vie »), kaloo-retarg-a/b (packshot + prix CTA), jellycat-crea-1 (héros fond bleu + avion), jellycat-crea-2 (flat-lay collection), jellycat-crea-3/4/5 (scène narrative, packshots), bekebobo-crea-0 (boîte kraft cadeau), bekebobo-1452867516438893 (modal), keeplove-contraste (angle ennemi, texte seulement). Doudou et Compagnie et ma-peluche.fr : zéro statique active au 29/10.

- [x] Captures faites et triées (déchets hors marché supprimés).
- [ ] Commit `docs(calinuage): captures statiques concurrents (ads library)`.

### Tâche 2 : six entrées dans statiques.py

**Fichiers :** modifier `statiques/statiques.py`.

**Produit :** nouvelles clés dans `STATIQUES` + support de blocs texte additionnels dans `rendre()` (`BLOCS: dict[cle, list[html positionné]]` injecté dans `PAGE`), + clés sans titre sautées par `rendre()` et sans génération sautées par `bases()`.

**Ruling (re-mapping après Tâche 1) :** les 6 clés suivent les statiques réellement actives des vendeurs de peluches. meta-reste et meta-mains fusionnent en meta-callouts (le visuel Corolle porte déjà les deux) ; la formule anti-Keep'Love vit dans le texte principal ; meta-collection entre (modèle Jellycat), en collage par code depuis les packshots réels, jamais généré (fidélité produit). Coût si faux : une statique de moins à tester sur l'angle vêtement.

| Clé | Type Qamar | Modèle | Produit | Titre posé | Base |
|---|---|---|---|---|---|
| meta-callouts | features | corolle | ours-boucle | « Pour toute une vie. » + 3 pastilles vraies (poil bouclé très doux, 29 cm de câlins, livraison offerte) | img2img : ours net sur fond calme, place pour les pastilles |
| meta-heros | émotion | jellycat-crea-1 | singe-rouge | « Aussi doux qu'un câlin. » | img2img : peluche debout sur fond bleu ciel uni, petit avion en bois, ombre studio |
| meta-jumeau | deal | kaloo retarg + namilka 055 | (base-meta-double) | post-it « Le jumeau à −5 € » | réutilise `base-meta-double.png`, zéro génération |
| meta-collection | collage | jellycat-crea-2 | 6 packshots réels | « Un câlin pour chacun. » | collage PIL/HTML par code, fond uni maison |
| meta-coffret | cadeau | bekebobo-crea-0 | couverture-doudou + plaid-bebe | « Prêt à offrir. » | img2img : boîte kraft nouée, étiquette vierge, sur plaid |
| meta-banc | native | lapetitenuit (forme seule) | doudou-plat-lapin | aucun texte | img2img : photo style smartphone, doudou oublié sur un banc, fin de journée |

- [ ] Ajouter les entrées, le rendu post-it (bloc jaune pâle incliné, texte Fraunces) et les callouts (pastilles texte, valeurs reprises verbatim des `details` de la fiche doudou plat).
- [ ] Lancer `python3 statiques.py --rendre` à blanc sur les clés sans base : le script saute proprement, les 3 anciennes se re-rendent à l'identique (octets comparés).
- [ ] Commit `feat(calinuage): six statiques repliques, rendu post-it et callouts`.

### Tâche 3 : génération des bases

- [ ] `python3 statiques.py --bases` sur meta-reste, meta-calin, meta-coffret, meta-mains, meta-banc (5 images, 1 chat ChatGPT par produit, référence concurrent jointe en inspiration + photo produit réelle).
- [ ] Contrôle à l'œil de chaque base : aucune femme, produit fidèle au catalogue, cadre haut calme (sauf meta-banc).
- [ ] Base ratée → une seule relance avec correction ; au-delà, marquer la clé en attente et continuer.

### Tâche 4 : rendu, README, validation Raji

**Fichiers :** modifier `statiques/README.md`.

- [ ] `python3 statiques.py --rendre` : 1080 × 1350 vérifié par l'assert existant.
- [ ] README : ajouter les 6 lignes au tableau (fichier, type Qamar, modèle concurrent, titre, texte principal, destination). Textes principaux : formules relevées (question d'ouverture, « Pas X. Mais Z. », bullets réassurance finissant sur la livraison offerte) ; meta-banc : copy longue 2e personne, scène de la soirée sans le doudou, aucun faux personnage.
- [ ] Gate final sur les 6 rendus (contraintes globales), puis montrer les 6 à Raji (AskUserQuestion : GO / retouches). Aucune pub créée.
- [ ] Commit `feat(calinuage): six statiques meta repliques concurrents`.

### Fin

- [ ] Ligne au `📜 Journal sessions.md`, `etape_suivante` de `_index.md`.
