---
type: plan
niche: "Arbre à chat"
date: 2026-09-09
spec: "Niches/arbre-a-chat/Audit GSC — 2026-09-06.md"
tags: [ecom, seo, plan, arbre-a-chat]
---

# Pages légales et JSON-LD : plan d'implémentation

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal :** retirer de l'index et des yeux des clients toute variable de gabarit non remplie sur chateliers.com, sans inventer une seule donnée, et durcir le JSON-LD Product face aux avertissements Merchant listings.

**Architecture :** trois surfaces distinctes. Les corps de pages et les policies vivent dans Shopify et se réécrivent par `pageUpdate` et `shopPolicyUpdate`. Trois sections du thème portent des crochets en dur et se patchent dans `build-theme/sections/` puis se poussent par `push_sections.py`. Le snippet `ch-schema.liquid` porte à la fois la balise robots et le JSON-LD : une seule édition couvre le noindex et les deux améliorations de schéma.

**Tech Stack :** Python 3 stdlib, `build-theme/shopify.py` (Admin GraphQL, jeton 24 h renouvelé par `_Scripts/shopify_token.sh`), `push_sections.py` (themeFilesUpsert sur le thème MAIN `gid://shopify/OnlineStoreTheme/199439483263`).

**Spec :** `Niches/arbre-a-chat/Audit GSC — 2026-09-06.md` § 3 et § 4.

## Global Constraints

- Zéro donnée inventée : seules trois valeurs sont connues et se remplissent, `{EMAIL_CONTACT}` et `[EMAIL_CONTACT]` = `contact@chateliers.com`, `{NOM_SITE}` = `Chateliers`, `{URL_SITE}` = `chateliers.com`. Tout autre jeton reste en place et sa page passe en `noindex, follow`.
- `[HORAIRES_SAV]` inconnu : la ligne « Horaires » disparaît, elle ne se remplit pas.
- `[DATE_MAJ]` du guide 7 jours = date du dernier commit qui a touché `sections/ch-guide7.liquid`, format `JJ/MM/AAAA`. Pas la date du jour.
- Aucun tiret cadratin dans ce qui s'écrit (store, vault, scripts).
- Boutique vérifiée avant toute écriture : `{ shop { myshopifyDomain } }` doit rendre `vzfbgt-k0.myshopify.com`.
- Avant de pousser un fichier de thème, comparer le local au live : une autre session peut avoir écrit entre-temps.
- `hasMerchantReturnPolicy`, `shippingDetails`, `priceValidUntil`, `merchantReturnDays: 30` restent tels quels. Pas d'`AggregateOffer` : les fiches marchand exigent `Offer`.

---

### Task 1 : remplir les trois variables connues dans les pages et les policies

**Files :**
- Create : `Niches/arbre-a-chat/build-theme/remplir_variables.py`
- Create : `Niches/arbre-a-chat/build-theme/backup-pages-2026-09-09/pages.json` et `policies.json` (produits par le script)

**Interfaces :**
- Consumes : `shopify.gql(query, variables)`.
- Produces : les corps de pages et policies sans `{EMAIL_CONTACT}`, `{NOM_SITE}`, `{URL_SITE}`.

- [ ] **Step 1 : écrire le script avec un mode `--dry-run` par défaut**

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Remplit les variables de gabarit dont la valeur est connue, et seulement elles.

Usage :
    python3 remplir_variables.py            # dry-run : compte les remplacements
    python3 remplir_variables.py --ecrire   # ecrit dans Shopify, sauvegarde avant
"""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql

VALEURS = {
    "{EMAIL_CONTACT}": "contact@chateliers.com",
    "{NOM_SITE}": "Chateliers",
    "{URL_SITE}": "chateliers.com",
}
SAUVEGARDE = Path(__file__).parent / "backup-pages-2026-09-09"

Q_PAGES = "{ pages(first:50) { nodes { id handle body } } }"
Q_POLICIES = "{ shop { shopPolicies { id type body } } }"
M_PAGE = """mutation($id: ID!, $page: PageUpdateInput!) {
  pageUpdate(id: $id, page: $page) { page { handle } userErrors { field message } } }"""
M_POLICY = """mutation($p: ShopPolicyInput!) {
  shopPolicyUpdate(shopPolicy: $p) { shopPolicy { type } userErrors { field message } } }"""


def remplacer(texte):
    n = 0
    for jeton, valeur in VALEURS.items():
        n += texte.count(jeton)
        texte = texte.replace(jeton, valeur)
    return texte, n


def main():
    ecrire = "--ecrire" in sys.argv
    shop = gql("{ shop { myshopifyDomain } }")["data"]["shop"]["myshopifyDomain"]
    assert shop == "vzfbgt-k0.myshopify.com", shop
    pages = gql(Q_PAGES)["data"]["pages"]["nodes"]
    policies = gql(Q_POLICIES)["data"]["shop"]["shopPolicies"]
    if ecrire:
        SAUVEGARDE.mkdir(exist_ok=True)
        (SAUVEGARDE / "pages.json").write_text(json.dumps(pages, ensure_ascii=False, indent=1))
        (SAUVEGARDE / "policies.json").write_text(json.dumps(policies, ensure_ascii=False, indent=1))
    total = 0
    for p in pages:
        corps, n = remplacer(p["body"] or "")
        if not n:
            continue
        total += n
        print(f"  page   {p['handle']:<24} {n} remplacement(s)")
        if ecrire:
            r = gql(M_PAGE, {"id": p["id"], "page": {"body": corps}})
            err = r["data"]["pageUpdate"]["userErrors"]
            assert not err, err
    for pol in policies:
        corps, n = remplacer(pol["body"] or "")
        if not n:
            continue
        total += n
        print(f"  policy {pol['type']:<24} {n} remplacement(s)")
        if ecrire:
            r = gql(M_POLICY, {"p": {"type": pol["type"], "body": corps}})
            err = r["data"]["shopPolicyUpdate"]["userErrors"]
            assert not err, err
    print(f"{total} remplacements {'ecrits' if ecrire else 'a ecrire (dry-run)'}")


if __name__ == "__main__":
    main()
```

- [ ] **Step 2 : dry-run**

Run : `python3 remplir_variables.py`
Attendu : une ligne par page et policy touchée (contact, cgv, cgu, mentions-legales, confidentialite, livraison, retours, et les cinq policies), total > 0, aucune écriture.

- [ ] **Step 3 : écrire**

Run : `python3 remplir_variables.py --ecrire`
Attendu : mêmes lignes, `… remplacements ecrits`, aucun `userErrors`.

- [ ] **Step 4 : vérifier par relecture API**

Run : `python3 remplir_variables.py`
Attendu : `0 remplacements a ecrire (dry-run)`.

- [ ] **Step 5 : commit**

```bash
git add "Niches/arbre-a-chat/build-theme/remplir_variables.py" "Niches/arbre-a-chat/build-theme/backup-pages-2026-09-09"
git commit -m "feat(arbre-a-chat): les trois variables connues des pages legales sont remplies, le reste attend l'entite"
```

---

### Task 2 : sections du thème (email de contact, ligne horaires, date du guide)

**Files :**
- Modify : `Niches/arbre-a-chat/build-theme/sections/ch-aide.liquid` (lignes 35, 48, 49, 64, 176, 188, 189, 202)
- Modify : `Niches/arbre-a-chat/build-theme/sections/ch-guide7.liquid` (lignes 12, 120)

- [ ] **Step 1 : comparer local et live pour les deux fichiers**

```bash
python3 - <<'EOF'
import sys; sys.path.insert(0,'.')
from shopify import gql
T="gid://shopify/OnlineStoreTheme/199439483263"
for f in ("sections/ch-aide.liquid","sections/ch-guide7.liquid","snippets/ch-schema.liquid"):
    r=gql('query($id:ID!,$f:[String!]){ theme(id:$id){ files(filenames:$f){ nodes{ filename body{ ... on OnlineStoreThemeFileBodyText{ content } } } } } }',{"id":T,"f":[f]})
    live=r["data"]["theme"]["files"]["nodes"][0]["body"]["content"]
    print(f, "IDENTIQUE" if live==open(f,encoding="utf-8").read() else "DIFFERENT")
EOF
```
Attendu : `IDENTIQUE` trois fois. Si `DIFFERENT`, rapatrier le live dans le fichier local avant de patcher.

- [ ] **Step 2 : patcher ch-aide.liquid**

Remplacements exacts, par `sed` ou édition :
- `{EMAIL_CONTACT}` → `contact@chateliers.com` (quatre occurrences, champs de formulaire).
- `[EMAIL_CONTACT]` → `contact@chateliers.com` (deux occurrences, ligne « Adresse »).
- Supprimer entièrement les deux `<div …><span …>Horaires</span><span …>[HORAIRES_SAV]</span></div>` (lignes 49 et 189).

- [ ] **Step 3 : patcher ch-guide7.liquid**

```bash
D=$(git log -1 --date=format:%d/%m/%Y --format=%ad -- sections/ch-guide7.liquid)
sed -i '' "s#\[DATE_MAJ\]#$D#g" sections/ch-guide7.liquid
```

- [ ] **Step 4 : contrôle local**

Run : `grep -nE "\[(EMAIL_CONTACT|HORAIRES_SAV|DATE_MAJ)\]|\{EMAIL_CONTACT\}" sections/ch-aide.liquid sections/ch-guide7.liquid`
Attendu : aucune sortie.

---

### Task 3 : ch-schema.liquid, noindex des pages incomplètes et JSON-LD

**Files :**
- Modify : `Niches/arbre-a-chat/build-theme/snippets/ch-schema.liquid` (bloc robots l. 27-45, image Product l. 96-98, ItemList collection l. 158-181)
- Modify : `Niches/arbre-a-chat/build-theme/verif_schema.py`

- [ ] **Step 1 : étendre verif_schema.py (échoue d'abord)**

Ajouter à `ATTENDU` :
```python
    ("incompletes contains page.handle", "les pages legales encore en variables doivent etre noindex"),
    ("pol_incompletes contains fin_chemin", "les policies encore en variables doivent etre noindex"),
    ("for img in product.images limit: 4", "le Product doit pousser plusieurs images"),
    ('"url": {{ p.url | prepend: shop.url | json }}\n      }', "les items de collection doivent etre des URL seules"),
```
Ajouter à `INTERDIT` :
```python
    ('"name": {{ p.title | json }}', "Product imbrique dans l'ItemList : Google l'evalue en fiche marchand incomplete"),
```

- [ ] **Step 2 : lancer, constater l'échec**

Run : `python3 verif_schema.py`
Attendu : 5 checks `RATE`.

- [ ] **Step 3 : bloc robots**

Remplacer les lignes 27 à 45 par :
```liquid
{%- assign incompletes = 'contact,cgv,cgu,mentions-legales,livraison,retours' | split: ',' -%}
{%- assign pol_incompletes = 'shipping-policy,refund-policy,terms-of-service,legal-notice,contact-information' | split: ',' -%}
{%- assign fin_chemin = request.path | split: '/' | last -%}
{%- if request.page_type == 'collection' and collection.handle == 'frontpage' -%}
<meta name="robots" content="noindex, follow">
{%- elsif blog.handle == 'actualites' -%}
{%- comment -%}
  `blogs/actualites` est le blog par defaut de Shopify : vide, sans article et
  hors navigation. Il n'a rien a faire dans l'index tant qu'il ne publie rien.
{%- endcomment -%}
<meta name="robots" content="noindex, follow">
{%- elsif page.handle == 'informations-legales' -%}
{%- comment -%}
  Hub legal redondant : le footer lie deja les sept pages legales une a une.
  Orpheline, sans meta description, H1 errone (audit du 2026-09-03). Sortie de
  l'index sans couper la transmission de ses liens.
{%- endcomment -%}
<meta name="robots" content="noindex, follow">
{%- elsif request.page_type == 'page' and incompletes contains page.handle -%}
{%- comment -%}
  Pages legales encore en variables de gabarit (entite juridique et delais
  non renseignes, audit GSC du 2026-09-06). Hors index tant qu'elles ne sont
  pas completes ; a retirer de la liste page par page, jamais en bloc.
{%- endcomment -%}
<meta name="robots" content="noindex, follow">
{%- elsif request.page_type == 'policy' and pol_incompletes contains fin_chemin -%}
<meta name="robots" content="noindex, follow">
{%- else -%}
<meta name="robots" content="index, follow">
{%- endif -%}
```

- [ ] **Step 4 : images du Product**

Remplacer :
```liquid
  {%- if product.featured_image %}
  "image": [{{ product.featured_image | image_url: width: 1200 | prepend: 'https:' | json }}],
  {%- endif %}
```
par :
```liquid
  {%- if product.images.size > 0 %}
  "image": [
    {%- for img in product.images limit: 4 -%}
    {{ img | image_url: width: 1200 | prepend: 'https:' | json }}{%- unless forloop.last -%},{%- endunless -%}
    {%- endfor -%}
  ],
  {%- endif %}
```

- [ ] **Step 5 : items de collection en URL seule**

Remplacer la boucle `itemListElement` par :
```liquid
      {%- for p in collection.products limit: 24 -%}
      {
        "@type": "ListItem",
        "position": {{ forloop.index }},
        "url": {{ p.url | prepend: shop.url | json }}
      }{%- unless forloop.last -%},{%- endunless -%}
      {%- endfor -%}
```
et supprimer les deux `assign pv` / `assign pprix` devenus inutiles.

- [ ] **Step 6 : vérif locale**

Run : `python3 verif_schema.py`
Attendu : `11/11 checks passes`.

---

### Task 4 : pousser sur le thème MAIN et vérifier en live

**Files :**
- Create : `Niches/arbre-a-chat/build-theme/verif_pages_legales.py`

- [ ] **Step 1 : écrire le vérificateur live (échoue avant le push)**

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Controle live : aucune variable de gabarit sur une page indexable, noindex sur les incompletes,
JSON-LD Product a plusieurs images, ItemList de collection en URL seule."""
import html, json, re, sys, urllib.request

UA = {"User-Agent": "Mozilla/5.0 (compatible; Googlebot/2.1; +http://www.google.com/bot.html)"}
BASE = "https://chateliers.com"
NOINDEX = ["/pages/contact", "/pages/cgv", "/pages/cgu", "/pages/mentions-legales", "/pages/livraison",
           "/pages/retours", "/policies/shipping-policy", "/policies/refund-policy",
           "/policies/terms-of-service", "/policies/legal-notice"]
INDEX_PROPRES = ["/pages/confidentialite", "/pages/questions-frequentes", "/pages/guide-7-premiers-jours",
                 "/policies/privacy-policy", "/pages/suivi-de-commande", "/pages/notre-histoire"]
JETON = re.compile(r"\{[A-Z][A-Z0-9_]{2,}\}|\[[A-ZÀ-Ü][A-ZÀ-Ü _]{3,}\]")


def page(path):
    h = urllib.request.urlopen(urllib.request.Request(BASE + path, headers=UA), timeout=40).read().decode("utf-8", "replace")
    robots = re.search(r'<meta name="robots" content="([^"]+)"', h)
    texte = re.sub(r"<script.*?</script>|<style.*?</style>", "", h, flags=re.S)
    texte = html.unescape(re.sub(r"<[^>]+>", " ", texte))
    return h, (robots.group(1) if robots else None), sorted(set(JETON.findall(texte)))


def main():
    rate = 0
    for p in NOINDEX:
        _, robots, _ = page(p)
        ok = robots == "noindex, follow"
        rate += not ok
        print(f"  {'ok  ' if ok else 'RATE'} {p:<32} robots={robots}")
    for p in INDEX_PROPRES:
        _, robots, jetons = page(p)
        ok = robots == "index, follow" and not jetons
        rate += not ok
        print(f"  {'ok  ' if ok else 'RATE'} {p:<32} robots={robots} jetons={jetons}")
    h, _, _ = page("/products/le-massif")
    prod = [json.loads(b) for b in re.findall(r'<script type="application/ld\+json">(.*?)</script>', h, re.S)]
    prod = [b for b in prod if b.get("@type") == "Product"][0]
    ok = isinstance(prod["image"], list) and len(prod["image"]) >= 2
    rate += not ok
    print(f"  {'ok  ' if ok else 'RATE'} le-massif : {len(prod['image'])} images dans le JSON-LD")
    h, _, _ = page("/collections/griffoirs")
    coll = [json.loads(b) for b in re.findall(r'<script type="application/ld\+json">(.*?)</script>', h, re.S)]
    items = [b for b in coll if b.get("@type") == "CollectionPage"][0]["mainEntity"]["itemListElement"]
    ok = all("url" in i and "item" not in i for i in items)
    rate += not ok
    print(f"  {'ok  ' if ok else 'RATE'} griffoirs : {len(items)} items, URL seule = {ok}")
    print(f"{'ECHEC' if rate else 'OK'} : {rate} controle(s) en echec")
    return 1 if rate else 0


if __name__ == "__main__":
    sys.exit(main())
```

- [ ] **Step 2 : lancer avant le push**

Run : `python3 verif_pages_legales.py`
Attendu : `ECHEC` (robots encore `index, follow`, une seule image, items imbriqués).

- [ ] **Step 3 : pousser les trois fichiers sur le thème MAIN**

Run : `python3 push_sections.py sections/ch-aide.liquid sections/ch-guide7.liquid snippets/ch-schema.liquid`
Attendu : `theme : Apercu copy nette 2026-09-02  gid://shopify/OnlineStoreTheme/199439483263`, trois `upsertedThemeFiles`, zéro `userErrors`.

- [ ] **Step 4 : vérifier en live**

Run : `python3 verif_pages_legales.py`
Attendu : `OK : 0 controle(s) en echec`. Si Shopify sert une page en cache, attendre 60 s et relancer une fois.

- [ ] **Step 5 : commit**

```bash
git add "Niches/arbre-a-chat/build-theme/sections/ch-aide.liquid" "Niches/arbre-a-chat/build-theme/sections/ch-guide7.liquid" "Niches/arbre-a-chat/build-theme/snippets/ch-schema.liquid" "Niches/arbre-a-chat/build-theme/verif_schema.py" "Niches/arbre-a-chat/build-theme/verif_pages_legales.py"
git commit -m "seo(arbre-a-chat): pages legales incompletes hors index, JSON-LD a quatre images et collections en URL seule"
```

---

### Task 5 : trace dans le vault

**Files :**
- Modify : `Niches/arbre-a-chat/Audit GSC — 2026-09-06.md` (ajouter § 6 « Fait le 09/09 »)
- Modify : `Niches/arbre-a-chat/_index.md` (`etape_suivante`, `updated`)
- Modify : `Niches/arbre-a-chat/Build — reste manuel.md` § « Variables à remplir » (les trois remplies, la liste noindex à lever page par page)

- [ ] **Step 1 : écrire les trois mises à jour, puis commit**

```bash
git add "Niches/arbre-a-chat/Audit GSC — 2026-09-06.md" "Niches/arbre-a-chat/_index.md" "Niches/arbre-a-chat/Build — reste manuel.md" "Niches/arbre-a-chat/Plan — pages légales et JSON-LD (2026-09-09).md"
git commit -m "docs(arbre-a-chat): audit GSC, plan et record card a jour"
```

---

### Task 6 : Search Console, dès que l'accès est ouvert

**Files :**
- Create : `_Scripts/gsc_inspect.py`

- [ ] **Step 1 : tester l'accès**

```bash
TOKEN=$(gcloud auth application-default print-access-token)
curl -s -H "Authorization: Bearer $TOKEN" -H "x-goog-user-project: rajiseo" https://www.googleapis.com/webmasters/v3/sites
```
Attendu : `sc-domain:chateliers.com` dans la liste. Sinon, s'arrêter là et dire à Raji ce qu'il reste à cliquer.

- [ ] **Step 2 : inspecter les 30 fiches et les pages clés**

Script `_Scripts/gsc_inspect.py` : lit les URL depuis le sitemap, appelle `urlInspection/index:inspect` (POST, `{"inspectionUrl", "siteUrl": "sc-domain:chateliers.com", "languageCode": "fr"}`), écrit `Niches/arbre-a-chat/gsc-inspection-2026-09-09.json`, imprime par URL : verdict, coverageState, et chaque `richResultsResult.detectedItems[].items[].issues[]` avec `severity` et `issueMessage`.

- [ ] **Step 3 : compléter l'audit**

Ajouter au § 6 de l'audit le libellé exact des avertissements et lesquels subsistent après le push.
