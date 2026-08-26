# Concurrents — crawl TrendTrack, version corrigée (2026-08-25)

> Campagne 17. Spy d'abord, conformément au protocole. Crawl du graphe `similar` de TrendTrack,
> 273 boutiques collectées sur deux niveaux depuis 28 graines.
>
> **Cette note remplace une première version fausse sur trois points.** Les corrections sont
> conservées en §4 : elles disent quoi ne plus refaire.

---

## 1. Le tri honnête : le trafic d'abord

Étalon posé par Raji : **monlitcabane.com fait 218 000 visites/mois**. Une boutique qui ne joue pas
dans cet ordre de grandeur n'est pas un concurrent de référence.

Filtre appliqué : trafic ≥ 80 000 · catalogue ≤ 450 produits · panier ≥ 140 €.
**Sur 273 boutiques crawlées, 9 passent.** Et le compteur Google France en élimine presque toutes.

| Boutique | Marchés | Trafic | Produits | Panier | 6 mois | **Google FR** | Meta | Canal réel |
|---|---|---|---|---|---|---|---|---|
| nestig.com | US/CA/GB | 572 985 | 250 | 949 $ | −19 % | **0** | 454 | Meta |
| neptune.com | GB/US/IE | 334 430 | 250 | 149 £ | −29 % | 4 | 158 | Meta |
| hitsuji-zzz.com | JP/TW/US | 290 467 | 56 | 155 ¥ | −8 % | 0 | 62 | hors marché |
| soya-paris.com | **FR**/BE | 164 560 | 19 | 149 € | +23 % | **9** | **569** | **Meta** |
| olivias.com | GB/US/VN | 149 534 | 250 | 2 039 £ | −27 % | 1 | 46 | Meta |
| maupets.com | US/CA/DE | 141 235 | 62 | 299 $ | −3 % | **0** | 743 | Meta |
| **shopdecor.com** | US/IT/MX | **124 350** | 250 | **1 670 €** | +6 % | **105** | **0** | **Google** |
| gaiadesign.com.mx | MX/US/BR | 115 591 | 250 | 654 MXN | −14 % | 0 | 18 | Meta |
| hevisleep.cz | CZ/SK/US | 85 192 | 31 | 148 CZK | +53 % | 0 | 111 | Meta |

**Une seule boutique sur neuf achète Google en France : `shopdecor.com`.** Toutes les autres vivent
sur Meta. Chercher des concurrents Google dans ce graphe revient à chercher une exception.

### La seule vraie prise : shopdecor.com

| Mesure | Valeur |
|---|---|
| Trafic | 124 350 visites/mois |
| Panier best-seller | **1 670 €** |
| Annonces Google **dans le monde** | **1 929** |
| Annonces Google **en France** | **105** |
| Annonces Meta | **0** |
| Répartition plateformes | Search **1 975** · Shopping **1 592** · Other 644 · Youtube 471 |

Search et Shopping quasi à parité, zéro Meta : c'est un pur acheteur d'intention sur un panier à
1 670 €. Le profil le plus proche de ce qu'on cherche dans tout le crawl.

⚠️ **105 annonces France, contre un seuil G9 de 200.** Il ne franchit pas la règle sur le marché
qui nous intéresse.

---

## 2. L'écart monde / France, mesuré

`shopdecor.com` : **1 929 annonces actives dans le monde, 105 en France. Facteur 18.**

C'est la deuxième fois que cet écart change une conclusion (la première : Royal Canin, 12 022 dans le
monde contre 671 en France). **Un compteur d'annonces sans pays n'est pas une donnée exploitable.**

Route pour le compte France, à réutiliser systématiquement :
`POST /api/google-ads` corps `{filters:{websiteId:[id], country:["FR"], status:"active"}}` → lire `totalCount`.

---

## 3. Outillage

L'API publique `api.trendtrack.io/v1` est **morte** : 402, 1 crédit disponible sur 8 requis.
Les routes internes de l'UI, depuis la session Playwright connectée, répondent gratuitement.

- `GET /api/shops/<domaine>/similar/preview?limit=25&sort_by=monthlyVisits` — la route qui rend
  trafic, croissance 3m/6m, `fb_ad_number`, `products_number`, `best_seller_price`, `revenue`, pays.
  **Le crawl de ce graphe sort des concurrents qu'aucune recherche par mot-clé ne donne.**
- `GET /api/google-ads/platform-counts?websiteId=<id>` — Search / Shopping / Youtube / Maps / Other.
- `POST /api/google-ads` avec `websiteId` + `country` + `status` → compteur par pays.

**Limites rencontrées ce jour :** `GET /api/websites/suggestions?keyword=monlitcabane.com` rend
**vide**, `GET /api/websites/infos/<domaine>` rend **500**, et le filtre `domain` de `/api/google-ads`
**ne mord pas** (totalCount reste à 40 M). Conséquence directe : **le website_id de monlitcabane.com
n'a pas pu être résolu, donc son compteur d'annonces France n'est pas mesuré.**

---

## 4. Les trois erreurs de la première version

**1. J'ai titré sur un chiffre d'affaires qui n'est pas crédible.**
J'avais mis `lettoden.com` en tête avec « ~1,2 M€/mois ». La boutique fait **29 923 visites/mois**,
sept fois moins que monlitcabane. À 1 199 $ de panier, ce CA supposerait plus de 1 000 commandes,
soit **3,3 % de conversion sur un objet à 1 200 €** — implausible.
`revenue` chez TrendTrack est une **estimation dérivée du prix du best-seller**, pas une mesure.
→ **Ne jamais titrer sur `revenue`. Trier sur le trafic, qui est mesuré.**

**2. J'ai listé soya-paris.com comme concurrent sans appliquer ce que le vault savait déjà.**
La campagne 14 avait écrit : *« SOYA Paris : 38 annonces Google contre 558 Meta — la marque met 14×
plus sur l'interruption que sur l'intention → dossier Meta »*. Mesure du jour : **9 Google FR contre
569 Meta**. C'est une boutique Meta, elle n'a rien à faire dans une recherche orientée intention.
→ **Séparer le canal AVANT de lister, jamais après.**

**3. Le « 1 479 annonces Google » de monlitcabane est probablement un compteur mondial.**
Vu l'écart de 18× mesuré sur shopdecor, son compteur France est vraisemblablement de l'ordre de
100-150, donc **sous le seuil G9 de 200**.
→ **La validation de `lit cabane` en campagne 16 repose sur ce chiffre. Elle est à reprendre :
tant que le compteur France n'est pas relevé, le G9 de lit cabane n'est pas franchi, il est inconnu.**

---

## Ce qui reste à faire

- [ ] **Relever le compteur Google France de monlitcabane.com** dans l'UI TrendTrack (onglet Google Ads
      de la fiche boutique) — c'est le chiffre qui décide du verdict de lit cabane
- [ ] Refaire le crawl en partant de graines **françaises et orientées Google**, pas de graines mobilier US
- [ ] Vérifier `shopdecor.com` au navigateur : quel produit à 1 670 €, quel positionnement
- [ ] Saisonnalité de toute candidate retenue — la règle qui a tué spa gonflable (30,6×) et pergola (11,4×)
