---
type: plan
niche: "Arbre à chat"
date: 2026-09-14
cerveau: INTENTION
statut: à exécuter
tags: [ecom, gmc, merchant-center, arbre-a-chat, conformite, plan]
---

# Plan de mise en conformité GMC

> **Pour l'exécutant :** ce plan s'exécute tâche par tâche avec `superpowers:executing-plans`. Les étapes sont des cases à cocher.

**But :** rendre chateliers.com soumissible à Google Merchant Center en supprimant les sept blocages relevés dans `Niches/arbre-a-chat/Audit GMC — 2026-09-14`.

**Approche :** un harnais de contrôle écrit **en premier**, qui échoue sur le live tel qu'il est aujourd'hui. Chaque tâche suivante fait passer un groupe de contrôles au vert. Rien n'est déclaré fait sans que le harnais soit relancé sur l'URL réelle.

**Outils :** Admin API GraphQL via `build-theme/shopify.py`, `urllib` pour le live, aucune dépendance nouvelle.

**Spec :** `Niches/arbre-a-chat/Audit GMC — 2026-09-14` + décisions de Raji du 14/09 rappelées ci dessous.

## Décisions de Raji, 14/09/2026

| Sujet | Décision |
|---|---|
| Marchés | Couper **Francophone**. France seule. Zones UE 22 € et International 29 € supprimées. |
| Délai publié | **Préparation 1 à 3 jours ouvrés + acheminement 3 à 17 jours ouvrés = 4 à 20 jours ouvrés.** Bâti sur les fenêtres fournisseur, écart assumé avec la règle du constat. |
| Origine | « Expédié de France » remplacé partout par « **Préparé à la commande** ». |
| Images à texte gravé | Gardées sur le site. **Exclues du flux** au branchement, règle à consigner. |
| Matière du Massif | Titre ramené à « **Le Massif · arbre à chat en bois** ». |
| TVA | Franchise **293 B confirmée**. Rien à changer. |
| Médiateur | « Désignation en cours » laissée telle quelle. |
| Express 10,99 € | **Supprimé** (consigne « on enlève »). |
| Réfs fournisseur publiques | **Supprimées** des trois fiches. |

## Contraintes globales

- **Identité littérale.** Une chaîne de délai, une seule, recopiée au caractère près sur `/pages/livraison`, sur `/policies/shipping-policy` et plus tard dans GMC. Une valeur différente entre deux endroits vaut une valeur absente.
- **Plafond du gate HALAL : 30 jours.** 20 jours ouvrés valent environ 28 jours calendaires. Aucune valeur ne monte au dessus.
- **Zéro tiret cadratin** dans tout ce qui s'écrit, store et vault compris. Puces d'une ligne.
- **Ne jamais régénérer le thème.** Depuis le 11/09 les générateurs effacent les patchs directs. On lit le fichier live, on remplace la chaîne, on repousse ce fichier là.
- **Sessions parallèles.** Le thème `Apercu formules 2026-09-13` a été touché aujourd'hui à 10 h 35. Avant chaque push : relire le fichier depuis le thème live et vérifier que la chaîne cherchée y est encore.
- **Thème live : `199887847807`** (`Chantiers fiche 2026-09-12`). Aucun autre thème ne se publie.
- `theme.files` plafonne à 250 : toute lecture de thème pagine, sinon l'audit rate la fin.

## Fichiers touchés

| Fichier | Responsabilité |
|---|---|
| `build-theme/verif_gmc.py` | **Créer.** Les 12 contrôles GMC sur le live. Seul juge de fin de chantier. |
| `build-theme/gmc_marches.py` | **Créer.** Coupe le marché Francophone, les 2 zones hors France et la méthode Express. |
| `build-theme/gmc_delais.py` | **Créer.** Réécrit le bloc délai sur la page et la policy, lève les 2 noindex. |
| `build-theme/gmc_theme.py` | **Créer.** Les 24 chaînes du thème live, 8 fichiers (origine sous deux formulations, délai du panier, rétractation). |
| `build-theme/gmc_fiches.py` | **Créer.** Purge les 3 réfs fournisseur et le titre du Massif. |
| `build-theme/snippets/ch-schema.liquid` | **Modifier.** Vider les deux listes de noindex. |
| `Niches/arbre-a-chat/GMC — fiche de saisie (2026-09-10)` | **Modifier.** Délais, marchés, règle d'exclusion des images. |
| `Niches/arbre-a-chat/Audit GMC — 2026-09-14` | **Modifier.** Journal de correction en fin de fichier. |
| `Niches/arbre-a-chat/_index.md` | **Modifier.** `etape_suivante` et `updated`. |

---

## Tâche 1 : le harnais de contrôle

**Fichiers :** créer `Niches/arbre-a-chat/build-theme/verif_gmc.py`

**Interfaces :**
- Consomme : `build-theme/shopify.py` (fonction `gql(query, variables)`).
- Produit : un script sans argument, sortie `OK` ou `ECHEC` par contrôle, code de sortie 1 si un seul échoue. Les tâches 2 à 5 s'arrêtent quand il rend 12 OK.

- [ ] **Étape 1 : écrire le harnais**

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Les 12 controles de conformite GMC, tels que Google les voit sur le live.

Ce harnais est ecrit AVANT les corrections : au premier lancement il doit echouer
sur 10 des 12 : seuls les deux controles de non regression (prix, metachamps) partent
au vert. Chaque tache du plan en fait passer un groupe au vert.

Usage : python3 verif_gmc.py
Sortie : une ligne par controle, code 1 si un seul echoue.
"""
import json
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402

BASE = "https://chateliers.com"
UA = {"User-Agent": "Mozilla/5.0 (compatible; Googlebot/2.1; +http://www.google.com/bot.html)"}

# La chaine de delai, une seule fois dans le code, comme sur le site.
DELAI_PREPARATION = "1 à 3 jours ouvrés"
DELAI_ACHEMINEMENT = "3 à 17 jours ouvrés"
DELAI_TOTAL = "4 à 20 jours ouvrés"

PAGES_DELAI = ["/pages/livraison", "/policies/shipping-policy"]
INTERDITS_GLOBAUX = [
    "xpédié de France", "xpédiée de France", "xpédiés de France",
    "xpédié depuis la France", "xpédiée depuis la France",
    "Rétractation 14 jours", "bois massif",
]
INTERDITS_FICHES = ["PAWZ", "AliExpress", "AMT0279", "B0CQXKC4FD"]

resultats = []


def dit(ok, libelle, detail=""):
    resultats.append(ok)
    print(f"  {'OK   ' if ok else 'ECHEC'} {libelle}{(' : ' + detail) if detail else ''}")


_cache = {}


def lire(chemin):
    """Une seule requete par URL sur toute la passe.

    Le harnais touche 24 URL et deux controles en relisent 20 : sans ce cache on
    recharge la meme page deux fois et le storefront finit par throttler. Un 429
    ne se voit pas au code HTTP, il se sert comme une page de 9 Ko : on le detecte
    a la taille, et on preferera echouer bruyamment qu'affirmer un faux vert.
    """
    if chemin in _cache:
        return _cache[chemin]
    req = urllib.request.Request(BASE + chemin, headers=UA)
    with urllib.request.urlopen(req, timeout=60) as r:
        corps = r.read().decode("utf-8", "replace")
    if len(corps) < 40000:
        raise RuntimeError(f"{chemin} rend {len(corps)} octets, storefront probablement throttle")
    _cache[chemin] = corps
    return corps


def handles_actifs():
    q = """{ products(first:50){ nodes{ handle status onlineStoreUrl title descriptionHtml
            variants(first:20){ nodes{ price } }
            metafields(first:25){ nodes{ namespace key } } } } }"""
    return gql(q)["data"]["products"]["nodes"]


def tarifs(pays, cp):
    """Tarifs reels du checkout, panier rempli avec la premiere variante ACTIVE.

    Un panier vide ne renvoie aucun tarif : sans article, les trois pays se
    ressembleraient et le controle passerait au vert sans rien prouver.
    """
    q = """{ products(first:1, query:"status:active"){ nodes{ variants(first:1){ nodes{ id } } } } }"""
    vid = gql(q)["data"]["products"]["nodes"][0]["variants"]["nodes"][0]["id"].split("/")[-1]
    op = urllib.request.build_opener(urllib.request.HTTPCookieProcessor())
    corps = json.dumps({"items": [{"id": int(vid), "quantity": 1}]}).encode()
    req = urllib.request.Request(BASE + "/cart/add.js", data=corps,
                                 headers={**UA, "Content-Type": "application/json"})
    op.open(req, timeout=60)
    qs = urllib.parse.urlencode({"shipping_address[country]": pays, "shipping_address[zip]": cp})
    with op.open(urllib.request.Request(BASE + "/cart/shipping_rates.json?" + qs, headers=UA), timeout=60) as r:
        return json.load(r)["shipping_rates"]


print("Controles GMC sur le live")

# 1 et 2 : les pays vendus sont ceux annonces
try:
    dit(tarifs("BE", "1000") == [], "1. Belgique ne recoit aucun tarif")
except urllib.error.HTTPError:
    dit(True, "1. Belgique ne recoit aucun tarif", "checkout refuse le pays")
try:
    dit(tarifs("CH", "1200") == [], "2. Suisse ne recoit aucun tarif")
except urllib.error.HTTPError:
    dit(True, "2. Suisse ne recoit aucun tarif", "checkout refuse le pays")

# 3 : une seule methode France, offerte, sans date promise
fr = tarifs("FR", "59120")
noms = sorted(r["name"] for r in fr)
dit(noms == ["Livraison offerte"] and fr[0]["price"] == "0.00",
    "3. France : une seule methode, offerte", str(noms))
dit(all(not r["delivery_days"] for r in fr),
    "4. Aucune date de livraison promise au checkout",
    str([(r["name"], r["delivery_days"]) for r in fr]))

# 5 : le delai decompose, au mot pres, sur les deux URL
corps_delai = {c: lire(c) for c in PAGES_DELAI}
manque = [c for c in PAGES_DELAI
          if not all(v in corps_delai[c] for v in (DELAI_PREPARATION, DELAI_ACHEMINEMENT, DELAI_TOTAL))]
dit(not manque, "5. Delai decompose present sur page et policy", str(manque))

# 6 : plus de noindex sur les deux pages que GMC crawle
rx = re.compile(r'name="robots"[^>]*noindex')
encore = [c for c in PAGES_DELAI if rx.search(corps_delai[c])]
dit(not encore, "6. Ni la page Livraison ni la policy ne sont en noindex", str(encore))

# 7 : plus aucune trace d'Express
avec_express = [c for c in PAGES_DELAI if "Express" in corps_delai[c]]
dit(not avec_express, "7. Plus de mention Express", str(avec_express))

# 8 et 9 : les chaines interdites, sur les pages et sur les fiches
produits = handles_actifs()
actifs = [p for p in produits if p["status"] == "ACTIVE" and p["onlineStoreUrl"]]
pages = ["/", "/pages/livraison", "/pages/questions-frequentes", "/pages/retours"]
fautes = []
for chemin in pages + [f"/products/{p['handle']}" for p in actifs]:
    c = lire(chemin)
    for mot in INTERDITS_GLOBAUX:
        if mot in c:
            fautes.append((chemin, mot))
dit(not fautes, "8. Aucune chaine interdite sur le live", str(fautes[:6]))

refs = []
for p in actifs:
    for mot in INTERDITS_FICHES:
        if mot.lower() in p["descriptionHtml"].lower() or mot.lower() in p["title"].lower():
            refs.append((p["handle"], mot))
dit(not refs, "9. Aucune reference fournisseur dans les fiches", str(refs))

# 10 : le titre du Massif
massif = [p for p in produits if p["handle"] == "le-massif"][0]
dit(massif["title"] == "Le Massif · arbre à chat en bois", "10. Titre du Massif", massif["title"])

# 11 : non regression, prix JSON-LD egal au prix admin
ecarts = []
for p in actifs:
    c = lire(f"/products/{p['handle']}")
    bloc = re.findall(r'type="application/ld\\+json"[^>]*>(.*?)</script>', c, re.S)
    prix_page = None
    for b in bloc:
        try:
            d = json.loads(b)
        except Exception:
            continue
        for d2 in (d if isinstance(d, list) else [d]):
            if d2.get("@type") == "Product":
                o = d2.get("offers")
                o = o[0] if isinstance(o, list) else o
                prix_page = float(o.get("price") or o.get("lowPrice"))
    prix_admin = min(float(v["price"]) for v in p["variants"]["nodes"])
    if prix_page is None or abs(prix_page - prix_admin) > 0.005:
        ecarts.append((p["handle"], prix_admin, prix_page))
dit(not ecarts, "11. Prix JSON-LD egal au prix admin", str(ecarts))

# 12 : non regression, les trois metachamps GMC sur tous les produits
attendus = {"custom_product", "condition", "google_product_category"}
sans = [p["handle"] for p in produits
        if not attendus <= {m["key"] for m in p["metafields"]["nodes"]
                            if m["namespace"] == "mm-google-shopping"}]
dit(not sans, "12. Metachamps GMC sur tous les produits", str(sans))

print(f"\n{sum(resultats)}/{len(resultats)} controles au vert")
sys.exit(0 if all(resultats) else 1)
```

- [ ] **Étape 2 : lancer le harnais et constater l'échec attendu**

```bash
cd "/Users/rajirahoui/Documents/Ecom Brain/Niches/arbre-a-chat/build-theme" && python3 verif_gmc.py
```

Attendu : **2 OK sur 12**. Seuls 11 (prix alignés) et 12 (métachamps) sont déjà verts, ce sont les contrôles de non régression. Les dix autres échouent, et c'est ce qui prouve que le harnais mesure vraiment quelque chose. Si un contrôle attendu en échec passe au vert, une autre session a déjà touché au store : relire l'audit avant de continuer.

- [ ] **Étape 3 : commit**

```bash
cd "/Users/rajirahoui/Documents/Ecom Brain" && git add "Niches/arbre-a-chat/build-theme/verif_gmc.py" "Niches/arbre-a-chat/Plan — conformité GMC (2026-09-14).md" && git commit -m "test(arbre-a-chat): harnais des 12 controles GMC, rouge sur le live"
```

---

## Tâche 2 : couper les marchés et la méthode Express

**Fichiers :** créer `Niches/arbre-a-chat/build-theme/gmc_marches.py`

**Interfaces :**
- Consomme : `shopify.gql`.
- Produit : contrôles 1, 2, 3 et 4 du harnais au vert.

- [ ] **Étape 1 : écrire le script**

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Ramene le store a un seul marche vendable : la France.

Trois gestes, dans cet ordre :
  1. supprimer le marche « Francophone » (FR, BE, LU, CH) ;
  2. supprimer les zones « UE (Union Européenne) » et « International » du profil ;
  3. supprimer la methode « Express » a 10,99 EUR de la zone France.

Sans ca le site promet « Livraison offerte » a un Belge que le checkout facture 22 EUR.

Usage :
    python3 gmc_marches.py            # dry-run, liste ce qui sera supprime
    python3 gmc_marches.py --ecrire   # applique
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402

ECRIRE = "--ecrire" in sys.argv
MARCHE_A_COUPER = "Francophone"
ZONES_A_COUPER = {"UE (Union Européenne)", "International"}
METHODE_A_COUPER = "Express"

ETAT = """{
  markets(first:10){ nodes{ id name } }
  deliveryProfiles(first:5){ nodes{ id name profileLocationGroups{
    locationGroupZones(first:10){ nodes{
      zone{ id name }
      methodDefinitions(first:10){ nodes{ id name } } } } } } }
}"""


def etat():
    return gql(ETAT)["data"]


def main():
    d = etat()
    marches = [m for m in d["markets"]["nodes"] if m["name"] == MARCHE_A_COUPER]
    profil = d["deliveryProfiles"]["nodes"][0]
    zones, methodes = [], []
    for groupe in profil["profileLocationGroups"]:
        for z in groupe["locationGroupZones"]["nodes"]:
            if z["zone"]["name"] in ZONES_A_COUPER:
                zones.append(z["zone"])
            else:
                for m in z["methodDefinitions"]["nodes"]:
                    if m["name"] == METHODE_A_COUPER:
                        methodes.append(m)

    print(f"marche a supprimer   : {[m['name'] for m in marches]}")
    print(f"zones a supprimer    : {[z['name'] for z in zones]}")
    print(f"methodes a supprimer : {[m['name'] for m in methodes]}")
    if not ECRIRE:
        print("\ndry-run, rien ecrit. Relancer avec --ecrire.")
        return

    for m in marches:
        r = gql("mutation($id:ID!){ marketDelete(id:$id){ deletedId userErrors{field message} } }",
                {"id": m["id"]})
        erreurs = r["data"]["marketDelete"]["userErrors"]
        print(f"marketDelete {m['name']} : {'OK' if not erreurs else erreurs}")

    entree = {}
    if zones:
        entree["zonesToDelete"] = [z["id"] for z in zones]
    if methodes:
        entree["methodDefinitionsToDelete"] = [m["id"] for m in methodes]
    if entree:
        r = gql("""mutation($id:ID!,$p:DeliveryProfileInput!){
                     deliveryProfileUpdate(id:$id, profile:$p){
                       profile{ id } userErrors{ field message } } }""",
                {"id": profil["id"], "p": entree})
        erreurs = r["data"]["deliveryProfileUpdate"]["userErrors"]
        print(f"deliveryProfileUpdate : {'OK' if not erreurs else erreurs}")


main()
```

- [ ] **Étape 2 : dry-run**

```bash
cd "/Users/rajirahoui/Documents/Ecom Brain/Niches/arbre-a-chat/build-theme" && python3 gmc_marches.py
```

Attendu, mot pour mot : `marche a supprimer : ['Francophone']`, `zones a supprimer : ['International', 'UE (Union Européenne)']` (l'ordre peut varier), `methodes a supprimer : ['Express']`. Si une liste est vide, ne pas écrire : l'état du store a changé depuis l'audit.

- [ ] **Étape 3 : appliquer**

```bash
cd "/Users/rajirahoui/Documents/Ecom Brain/Niches/arbre-a-chat/build-theme" && python3 gmc_marches.py --ecrire
```

Attendu : trois lignes `OK`.

- [ ] **Étape 4 : vérifier au vrai checkout**

```bash
cd "/Users/rajirahoui/Documents/Ecom Brain/Niches/arbre-a-chat/build-theme" && python3 verif_gmc.py 2>&1 | head -8
```

Attendu : contrôles 1, 2, 3 et 4 au vert. Le 4 est le plus important : il prouve que le checkout ne promet plus de date, puisque la seule méthode restante n'en porte aucune.

- [ ] **Étape 5 : commit**

```bash
cd "/Users/rajirahoui/Documents/Ecom Brain" && git add "Niches/arbre-a-chat/build-theme/gmc_marches.py" && git commit -m "fix(arbre-a-chat): un seul marche vendable, la France, et plus d Express"
```

---

## Tâche 3 : le délai décomposé sur la page et la policy

**Fichiers :**
- Créer : `Niches/arbre-a-chat/build-theme/gmc_delais.py`
- Modifier : `Niches/arbre-a-chat/build-theme/snippets/ch-schema.liquid` lignes 27 et 28

**Interfaces :**
- Consomme : `shopify.gql`.
- Produit : contrôles 5, 6 et 7 du harnais au vert. La chaîne `4 à 20 jours ouvrés` devient la valeur de référence que la fiche de saisie GMC recopie en tâche 6.

- [ ] **Étape 1 : écrire le script**

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Ecrit le delai decompose sur /pages/livraison et sur la policy d'expedition.

Une seule chaine, recopiee au caractere pres aux deux endroits : c'est la regle
d'identite litterale du cerveau 01 (Merchant_Center_et_Flux_Produit paragraphe 3).
La decomposition vient des fenetres fournisseur relevees dans `Sourcing - tableau
produits`, elargie pour couvrir les lignes chinoises jamais ouvertes. Arbitrage de
Raji du 14/09 : ecart assume avec la regle du delai constate, plafond 30 j tenu.

Usage :
    python3 gmc_delais.py            # dry-run
    python3 gmc_delais.py --ecrire   # applique
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402

ECRIRE = "--ecrire" in sys.argv
SAUVEGARDE = Path(__file__).parent / "backup-pages-2026-09-14"

ANCIEN_DELAI = (
    "<p>Toutes les commandes sont préparées et expédiées dès que possible, et livrées "
    "<strong>sous 30 jours au plus</strong> à compter de votre paiement.</p>\n"
    "<p>Chateliers livre dans les pays suivants : France métropolitaine.</p>\n"
    "<p>Délai maximum de livraison : <strong>30 jours</strong> à compter du paiement.<br>"
    "Le délai réel de votre commande vous est confirmé par e-mail au moment de l'expédition, "
    "avec son numéro de suivi.</p>"
)

NOUVEAU_DELAI = (
    "<p>Chateliers livre dans les pays suivants : France métropolitaine.</p>\n"
    "<p>Votre commande passe par deux temps, et les deux sont comptés :</p>\n"
    "<p><strong>Préparation</strong> : 1 à 3 jours ouvrés.<br>"
    "<strong>Acheminement</strong> : 3 à 17 jours ouvrés.<br>"
    "<strong>Total</strong> : 4 à 20 jours ouvrés à compter de votre paiement.</p>\n"
    "<p>Le délai réel de votre commande vous est confirmé par e-mail au moment de l'expédition, "
    "avec son numéro de suivi.</p>"
)

ANCIEN_FRAIS = (
    "<p>La livraison standard est offerte en France métropolitaine, quel que soit le montant "
    "de la commande. Une option « Express » à 10,99 € TTC figure à l'étape de paiement.</p>"
)

NOUVEAU_FRAIS = (
    "<p>La livraison est offerte en France métropolitaine, quel que soit le montant de la "
    "commande. Aucune autre option de livraison n'est proposée.</p>"
)

REMPLACEMENTS = [(ANCIEN_DELAI, NOUVEAU_DELAI), (ANCIEN_FRAIS, NOUVEAU_FRAIS)]


def corriger(corps, ou):
    for ancien, nouveau in REMPLACEMENTS:
        if ancien not in corps:
            print(f"  ⚠ {ou} : fragment introuvable, rien change sur ce bloc")
            print(f"    debut cherche : {ancien[:70]}")
            continue
        corps = corps.replace(ancien, nouveau)
        print(f"  OK {ou} : bloc remplace")
    return corps


def main():
    SAUVEGARDE.mkdir(exist_ok=True)

    page = gql("""{ pages(first:30){ nodes{ id handle body } } }""")["data"]["pages"]["nodes"]
    livraison = [p for p in page if p["handle"] == "livraison"][0]
    (SAUVEGARDE / "pages_livraison.html").write_text(livraison["body"], encoding="utf-8")
    neuf_page = corriger(livraison["body"], "/pages/livraison")

    pol = gql("{ shop{ shopPolicies{ type body } } }")["data"]["shop"]["shopPolicies"]
    ship = [p for p in pol if p["type"] == "SHIPPING_POLICY"][0]
    (SAUVEGARDE / "policy_shipping.html").write_text(ship["body"], encoding="utf-8")
    neuf_pol = corriger(ship["body"], "/policies/shipping-policy")

    if not ECRIRE:
        print("\ndry-run, rien ecrit. Relancer avec --ecrire.")
        return

    r = gql("""mutation($id:ID!,$p:PageUpdateInput!){
                 pageUpdate(id:$id, page:$p){ page{ id } userErrors{ field message } } }""",
            {"id": livraison["id"], "p": {"body": neuf_page}})
    print("pageUpdate :", r["data"]["pageUpdate"]["userErrors"] or "OK")

    r = gql("""mutation($p:ShopPolicyInput!){
                 shopPolicyUpdate(shopPolicy:$p){ shopPolicy{ type } userErrors{ field message } } }""",
            {"p": {"type": "SHIPPING_POLICY", "body": neuf_pol}})
    print("shopPolicyUpdate :", r["data"]["shopPolicyUpdate"]["userErrors"] or "OK")


main()
```

- [ ] **Étape 2 : dry-run**

```bash
cd "/Users/rajirahoui/Documents/Ecom Brain/Niches/arbre-a-chat/build-theme" && python3 gmc_delais.py
```

Attendu : quatre lignes `OK`, deux par cible. Un `⚠ fragment introuvable` veut dire qu'une autre session a réécrit la page : relire le corps avant de forcer quoi que ce soit.

- [ ] **Étape 3 : appliquer**

```bash
cd "/Users/rajirahoui/Documents/Ecom Brain/Niches/arbre-a-chat/build-theme" && python3 gmc_delais.py --ecrire
```

- [ ] **Étape 4 : lever les deux noindex**

Lire d'abord le fichier depuis le thème live, pas depuis la copie locale :

```bash
cd "/Users/rajirahoui/Documents/Ecom Brain/Niches/arbre-a-chat/build-theme" && python3 - <<'PY'
import sys; sys.path.insert(0,".")
from shopify import gql
q = """query($id:ID!){ theme(id:$id){ files(first:1, filenames:["snippets/ch-schema.liquid"]){
        nodes{ filename body{ ... on OnlineStoreThemeFileBodyText { content } } } } } }"""
c = gql(q, {"id":"gid://shopify/OnlineStoreTheme/199887847807"})["data"]["theme"]["files"]["nodes"][0]["body"]["content"]
avant = c
c = c.replace("{%- assign incompletes = 'livraison' | split: ',' -%}",
              "{%- assign incompletes = '' | split: ',' -%}")
c = c.replace("{%- assign pol_incompletes = 'shipping-policy' | split: ',' -%}",
              "{%- assign pol_incompletes = '' | split: ',' -%}")
assert c != avant, "les deux lignes de noindex ne sont plus a l identique, relire le fichier"
m = """mutation($id:ID!,$f:[OnlineStoreThemeFilesUpsertFileInput!]!){
         themeFilesUpsert(themeId:$id, files:$f){ userErrors{ filename message } } }"""
r = gql(m, {"id":"gid://shopify/OnlineStoreTheme/199887847807",
            "f":[{"filename":"snippets/ch-schema.liquid","body":{"type":"TEXT","value":c}}]})
print(r["data"]["themeFilesUpsert"]["userErrors"] or "OK")
PY
```

Reporter la même modification dans la copie locale `snippets/ch-schema.liquid` pour que les deux ne divergent pas.

- [ ] **Étape 5 : vérifier**

```bash
cd "/Users/rajirahoui/Documents/Ecom Brain/Niches/arbre-a-chat/build-theme" && python3 verif_gmc.py 2>&1 | head -10
```

Attendu : contrôles 5, 6 et 7 au vert, en plus des 4 premiers.

- [ ] **Étape 6 : commit**

```bash
cd "/Users/rajirahoui/Documents/Ecom Brain" && git add "Niches/arbre-a-chat/build-theme/gmc_delais.py" "Niches/arbre-a-chat/build-theme/snippets/ch-schema.liquid" && git commit -m "feat(arbre-a-chat): delai decompose 1-3 + 3-17 = 4-20 j ouvres, noindex leve"
```

---

## Tâche 4 : les 24 chaînes du thème

**Fichiers :** créer `Niches/arbre-a-chat/build-theme/gmc_theme.py`

L'origine s'annonce sous **deux formulations** dans le thème, et il faut les deux : « Expédié **de** France » (11 fois, 5 fichiers) et « expédié **depuis** la France » (11 fois, 3 fichiers, dont la fiche générique `ch-fiche-produit.liquid` que la première liste ne contenait pas). S'ajoutent la promesse de délai du panier et les 2 rétractations du pied de page.

| Fichier du thème live | Occurrences | Détail |
|---|---|---|
| `sections/ch-accueil.liquid` | 6 | « Expédié de France » |
| `sections/ch-fiche.liquid` | 6 | 1 « de France », 1 « depuis la France », 4 « puis expédié depuis la France » |
| `sections/ch-fiche-produit.liquid` | 4 | 2 « depuis la France », 2 « puis expédié depuis la France » |
| `sections/ch-header.liquid` | 2 | « Expédié de France » |
| `sections/ch-footer.liquid` | 2 | « Rétractation 14 jours » |
| `sections/ch-aide.liquid` | 2 | « puis expédié depuis la France » |
| `sections/ch-panier.liquid` | 1 | « Expédié de France, livré en 2 à 9 jours* » |
| `snippets/ch-mega-panneau.liquid` | 1 | « Livraison offerte, expédié de France » |

> La phrase de la FAQ et des fiches, « le délai détaillé, préparation puis acheminement, est publié sur la page Livraison », devient **vraie** après la tâche 3. Elle se garde telle quelle : c'est la tâche 3 qui la répare, pas celle ci.

**Interfaces :**
- Consomme : `shopify.gql`, thème `199887847807`.
- Produit : contrôle 8 du harnais au vert.

- [ ] **Étape 1 : écrire le script**

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Remplace dans le theme live les chaines que GMC lit comme des promesses fausses.

Trois familles :
  1. « Expedie de France » : vrai sur une seule reference sur vingt (tag entrepot-france),
     l'arbitrage du 30/08 accepte la Chine a 25 j pour le reste. Remplace par
     « Prepare a la commande », qui est vrai partout et deja le mot de la page Livraison.
  2. « livre en 2 a 9 jours* » dans le panier : la fenetre d'UN produit servie a tous.
  3. « Retractation 14 jours » du pied de page : tout le reste du site dit 30 jours.

On lit le fichier depuis le theme live, jamais depuis la copie locale : depuis le 11/09
les generateurs effacent les patchs directs.

Usage :
    python3 gmc_theme.py            # dry-run
    python3 gmc_theme.py --ecrire   # applique
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402

ECRIRE = "--ecrire" in sys.argv
THEME = "gid://shopify/OnlineStoreTheme/199887847807"
SAUVEGARDE = Path(__file__).parent / "backup-theme-2026-09-14"

# Ordre significatif : les chaines longues d'abord, sinon la courte les mange.
REMPLACEMENTS = [
    ("Expédié de France, livré en 2 à 9 jours*", "Préparé à la commande, livré en 4 à 20 jours ouvrés"),
    ("Expédié de France, satisfait ou remboursé 30 jours", "Préparé à la commande, satisfait ou remboursé 30 jours"),
    ("Préparé à la commande, puis expédié depuis la France.", "Préparé à la commande."),
    ("Expédié depuis la France, préparé à la commande", "Préparé à la commande"),
    ("Livraison offerte, expédié de France", "Livraison offerte, préparé à la commande"),
    ("Expédié de France, à la commande", "Préparé à la commande"),
    ("Expédié de France", "Préparé à la commande"),
    ("Rétractation 14 jours", "Rétractation 30 jours"),
]

FICHIERS = [
    "sections/ch-accueil.liquid",
    "sections/ch-header.liquid",
    "sections/ch-fiche.liquid",
    "sections/ch-fiche-produit.liquid",
    "sections/ch-aide.liquid",
    "sections/ch-panier.liquid",
    "sections/ch-footer.liquid",
    "snippets/ch-mega-panneau.liquid",
]

LIRE = """query($id:ID!,$f:[String!]){ theme(id:$id){ files(first:20, filenames:$f){
            nodes{ filename body{ ... on OnlineStoreThemeFileBodyText { content } } } } } }"""

ECRIRE_Q = """mutation($id:ID!,$f:[OnlineStoreThemeFilesUpsertFileInput!]!){
                themeFilesUpsert(themeId:$id, files:$f){ userErrors{ filename message } } }"""


def main():
    SAUVEGARDE.mkdir(exist_ok=True)
    noeuds = gql(LIRE, {"id": THEME, "f": FICHIERS})["data"]["theme"]["files"]["nodes"]
    assert len(noeuds) == len(FICHIERS), f"{len(noeuds)} fichiers lus sur {len(FICHIERS)}"

    a_pousser = []
    total = 0
    for n in noeuds:
        avant = n["body"]["content"]
        (SAUVEGARDE / n["filename"].replace("/", "__")).write_text(avant, encoding="utf-8")
        apres = avant
        compte = 0
        for ancien, nouveau in REMPLACEMENTS:
            compte += apres.count(ancien)
            apres = apres.replace(ancien, nouveau)
        # Un garde-fou de volume : un remplacement ne doit jamais perdre de lignes.
        assert apres.count("\n") == avant.count("\n"), f"{n['filename']} a perdu des lignes"
        print(f"  {compte:>2} remplacement(s) dans {n['filename']}")
        total += compte
        if apres != avant:
            a_pousser.append({"filename": n["filename"], "body": {"type": "TEXT", "value": apres}})

    print(f"total : {total} chaines, {len(a_pousser)} fichiers a pousser")
    if not ECRIRE:
        print("\ndry-run, rien ecrit. Relancer avec --ecrire.")
        return

    r = gql(ECRIRE_Q, {"id": THEME, "f": a_pousser})
    print("themeFilesUpsert :", r["data"]["themeFilesUpsert"]["userErrors"] or "OK")


main()
```

- [ ] **Étape 2 : dry-run**

```bash
cd "/Users/rajirahoui/Documents/Ecom Brain/Niches/arbre-a-chat/build-theme" && python3 gmc_theme.py
```

Attendu, dans l'ordre du tableau ci dessus : `6` accueil, `2` header, `6` fiche, `4` fiche-produit, `2` aide, `1` panier, `2` footer, `1` mega-panneau, soit **`total : 24 chaines, 8 fichiers a pousser`**. Un compte différent veut dire qu'une autre session a poussé entre temps : relire avant d'écrire, ne jamais forcer.

- [ ] **Étape 3 : appliquer**

```bash
cd "/Users/rajirahoui/Documents/Ecom Brain/Niches/arbre-a-chat/build-theme" && python3 gmc_theme.py --ecrire
```

- [ ] **Étape 4 : vérifier sur le live**

```bash
cd "/Users/rajirahoui/Documents/Ecom Brain/Niches/arbre-a-chat/build-theme" && python3 verif_gmc.py 2>&1 | sed -n '8,10p'
```

Attendu : contrôle 8 au vert. Le contrôle 8 balaie l'accueil, la FAQ, la page Retours et les 20 fiches : il tombe encore si « bois massif » subsiste, ce que la tâche 5 règle.

- [ ] **Étape 5 : commit**

```bash
cd "/Users/rajirahoui/Documents/Ecom Brain" && git add "Niches/arbre-a-chat/build-theme/gmc_theme.py" "Niches/arbre-a-chat/build-theme/backup-theme-2026-09-14" && git commit -m "fix(arbre-a-chat): l origine et le delai du theme disent enfin le vrai"
```

---

## Tâche 5 : purger les fiches produit

**Fichiers :** créer `Niches/arbre-a-chat/build-theme/gmc_fiches.py`

**Interfaces :**
- Consomme : `shopify.gql`.
- Produit : contrôles 8, 9 et 10 du harnais au vert. Le JSON-LD reprend le titre du produit, donc le balisage suit sans geste supplémentaire.

- [ ] **Étape 1 : écrire le script**

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Retire des fiches publiques le dossier de sourcing et l'allegation de matiere.

Trois fiches citent leur fournisseur en clair, ce qui contredit la marque du flux
(Chateliers) et expose le sourcing :
  - arbre 184 cm : « fiche fabricant PAWZ Road, jumeau Amazon FR B0CQXKC4FD »
  - arbre 170 cm : « fiche fournisseur AliExpress 1005008998367322 »
  - Le Massif    : « fiche technique du fournisseur, ref. AMT0279BG »

Et le titre du Massif annonce « bois massif » alors que la matiere n'a jamais ete
relevee : le jumeau de la meme famille est en panneau de particules.
La note de provenance reste, seul l'identifiant part : l'honnetete passe par
l'asterisque, pas par un aveu d'ignorance ni par un numero de reference.

Usage :
    python3 gmc_fiches.py            # dry-run
    python3 gmc_fiches.py --ecrire   # applique
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402

ECRIRE = "--ecrire" in sys.argv
SAUVEGARDE = Path(__file__).parent / "backup-fiches-2026-09-14"

DESCRIPTIONS = {
    "arbre-a-chat-184-cm-7-poteaux-sisal-2-condos-hamac": [
        ("Données : fiche fabricant PAWZ Road, jumeau Amazon FR B0CQXKC4FD, relevée le 28/08.",
         "Données relevées sur la fiche technique du fournisseur le 28/08."),
    ],
    "arbre-a-chat-170-cm-multi-niveaux": [
        ("Données : fiche fournisseur AliExpress 1005008998367322, relevée le 30/08.",
         "Données relevées sur la fiche technique du fournisseur le 30/08."),
    ],
    "le-massif": [
        ("Donnée relevée sur la fiche technique du fournisseur, réf. AMT0279BG.",
         "Donnée relevée sur la fiche technique du fournisseur."),
    ],
}

TITRES = {
    "le-massif": ("Le Massif · arbre à chat en bois massif", "Le Massif · arbre à chat en bois"),
}


def main():
    SAUVEGARDE.mkdir(exist_ok=True)
    d = gql("{ products(first:50){ nodes{ id handle title descriptionHtml } } }")
    produits = {p["handle"]: p for p in d["data"]["products"]["nodes"]}
    (SAUVEGARDE / "produits.json").write_text(
        json.dumps(d["data"]["products"]["nodes"], ensure_ascii=False, indent=1), encoding="utf-8")

    a_pousser = []
    for handle, paires in DESCRIPTIONS.items():
        p = produits[handle]
        corps = p["descriptionHtml"]
        for ancien, nouveau in paires:
            if ancien not in corps:
                print(f"  ⚠ {handle} : fragment introuvable, rien change")
                print(f"    cherche : {ancien[:60]}")
                continue
            corps = corps.replace(ancien, nouveau)
            print(f"  OK {handle} : reference fournisseur retiree")
        entree = {"id": p["id"], "descriptionHtml": corps}
        if handle in TITRES:
            ancien, nouveau = TITRES[handle]
            if p["title"] != ancien:
                print(f"  ⚠ {handle} : titre inattendu « {p['title']} », titre non change")
            else:
                entree["title"] = nouveau
                print(f"  OK {handle} : titre « {nouveau} »")
        a_pousser.append(entree)

    if not ECRIRE:
        print("\ndry-run, rien ecrit. Relancer avec --ecrire.")
        return

    for entree in a_pousser:
        r = gql("""mutation($p:ProductUpdateInput!){
                     productUpdate(product:$p){ product{ handle title } userErrors{ field message } } }""",
                {"p": entree})
        erreurs = r["data"]["productUpdate"]["userErrors"]
        print("productUpdate :", erreurs or r["data"]["productUpdate"]["product"]["handle"])


main()
```

- [ ] **Étape 2 : dry-run**

```bash
cd "/Users/rajirahoui/Documents/Ecom Brain/Niches/arbre-a-chat/build-theme" && python3 gmc_fiches.py
```

Attendu : quatre lignes `OK`, aucun `⚠`.

- [ ] **Étape 3 : appliquer**

```bash
cd "/Users/rajirahoui/Documents/Ecom Brain/Niches/arbre-a-chat/build-theme" && python3 gmc_fiches.py --ecrire
```

- [ ] **Étape 4 : chercher « bois massif » ailleurs que sur la fiche**

Le contrôle 8 ne balaie que quatre pages plus les fiches. Le mot peut vivre dans une collection, un article ou le méga-menu :

```bash
cd "/Users/rajirahoui/Documents/Ecom Brain/Niches/arbre-a-chat/build-theme" && python3 - <<'PY'
import sys; sys.path.insert(0,".")
from shopify import gql
q = """query($id:ID!,$c:String){ theme(id:$id){ files(first:250, after:$c){
        pageInfo{hasNextPage endCursor}
        nodes{ filename body{ ... on OnlineStoreThemeFileBodyText { content } } } } } }"""
c=None; trouve=[]
while True:
    d = gql(q, {"id":"gid://shopify/OnlineStoreTheme/199887847807","c":c})["data"]["theme"]["files"]
    for n in d["nodes"]:
        t=(n["body"] or {}).get("content","")
        if "bois massif" in t: trouve.append((n["filename"], t.count("bois massif")))
    if not d["pageInfo"]["hasNextPage"]: break
    c=d["pageInfo"]["endCursor"]
print(trouve or "aucune occurrence dans le theme")
PY
```

Le parcours mural **est** en pin massif et c'est sourcé : une occurrence sur ce produit là est légitime et se garde. Toute occurrence qui parle du Massif se retire.

- [ ] **Étape 5 : vérifier**

```bash
cd "/Users/rajirahoui/Documents/Ecom Brain/Niches/arbre-a-chat/build-theme" && python3 verif_gmc.py
```

Attendu : **12 sur 12 au vert**.

- [ ] **Étape 6 : commit**

```bash
cd "/Users/rajirahoui/Documents/Ecom Brain" && git add "Niches/arbre-a-chat/build-theme/gmc_fiches.py" "Niches/arbre-a-chat/build-theme/backup-fiches-2026-09-14" && git commit -m "fix(arbre-a-chat): plus de ref fournisseur sur les fiches, plus de bois massif non releve"
```

---

## Tâche 6 : mettre le vault à jour

**Fichiers :**
- Modifier : `Niches/arbre-a-chat/GMC — fiche de saisie (2026-09-10)`
- Modifier : `Niches/arbre-a-chat/Audit GMC — 2026-09-14`
- Modifier : `Niches/arbre-a-chat/_index.md`

- [ ] **Étape 1 : corriger la fiche de saisie GMC**

Quatre blocs à reprendre, avec les valeurs devenues vraies :

| § de la fiche | Ce qui change |
|---|---|
| § 3 Livraison | Pays : `France` seul, les zones UE et International n'existent plus. Service 2 « Express » : **ligne supprimée**. Délai de préparation : `1 à 3 jours ouvrés`. Délai d'acheminement : `3 à 17 jours ouvrés`. Le bloc `⛔ NE PAS SAISIR` disparaît. |
| Encadré « les trois délais » | Remplacer par la décision du 14/09 : délai bâti sur les fenêtres fournisseur, écart assumé avec la règle du constat, à remplacer par un délai constaté dès la première commande réelle. |
| § 5 Flux produit | Ajouter la règle : **les images dont le nom porte `-cotes`, `-hauteur`, `-synthese` ou `-poids` ne partent pas au flux** (texte gravé, produit sous 75 % du cadre). 20 fichiers concernés sur 161. |
| § 7 Gestes de Raji | Retirer les lignes Express et zones UE (faites). Garder : e-mail expéditeur, téléphone, nom légal de facturation. Retirer la ligne TVA : franchise 293 B confirmée le 14/09. |

- [ ] **Étape 2 : ajouter le journal de correction à l'audit**

En fin de `Audit GMC — 2026-09-14`, une section `## 7. Corrections appliquées le 14/09` : un tableau `blocage → geste → contrôle qui le prouve`, et la liste de ce qui reste ouvert (e-mail expéditeur, téléphone, nom légal, poids des 19 fiches, médiateur, tags obsolètes du parcours 3 éléments, mapping DSERS jamais terminé).

- [ ] **Étape 3 : mettre à jour la record card**

Dans `Niches/arbre-a-chat/_index.md` : `updated: 2026-09-14`, et `etape_suivante` commençant par `CONFORMITE GMC FAITE le 14/09` suivi de ce qui reste à la main de Raji. `statut` reste `seo` : le compte GMC n'est pas créé.

- [ ] **Étape 4 : contrôle final complet**

```bash
cd "/Users/rajirahoui/Documents/Ecom Brain/Niches/arbre-a-chat/build-theme" && python3 verif_gmc.py && python3 verif_pages_legales.py
```

Attendu : 12 sur 12 sur le premier, et aucune régression sur le second. Attention : `verif_pages_legales.py` attend `/pages/livraison` et `/policies/shipping-policy` **en noindex**. La tâche 3 les a sortis de cet état, donc ce harnais là doit être corrigé dans le même geste, sinon il rend un faux échec.

- [ ] **Étape 5 : commit**

```bash
cd "/Users/rajirahoui/Documents/Ecom Brain" && git add "Niches/arbre-a-chat" && git commit -m "docs(arbre-a-chat): fiche de saisie GMC et audit a jour apres la passe du 14/09"
```

---

## Ce que ce plan ne fait pas

- **Il ne crée pas le compte GMC.** La séquence du cerveau 01 impose 14 jours d'incubation SEO après des pages complètes. Le compte se crée à partir du 28/09 au plus tôt.
- **Il ne branche pas le flux.** Aucune app de flux n'est installée, et le choix natif contre tiers n'est pas tranché.
- **Il ne remplace pas le délai constaté.** Le délai publié reste une valeur fournisseur. À la première commande réelle reçue, relever les deux dates et réécrire la chaîne par `gmc_delais.py`.
- **Il ne touche pas aux gestes qui n'ont pas d'API** : e-mail expéditeur des notifications, téléphone de la boutique, nom légal de facturation. Ils restent à Raji, et GMC les contrôle.
