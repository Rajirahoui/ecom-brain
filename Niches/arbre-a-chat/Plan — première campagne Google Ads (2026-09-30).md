---
type: plan
title: "Plan : première campagne Google Ads Shopping"
niche: arbre-a-chat
etape: 9 (lancement, acquisition Google payante)
created: 2026-09-30
tags: [ecom, google-ads, shopping, plan, arbre-a-chat]
---

# Première campagne Google Ads : plan d'exécution

> **Pour l'agent qui exécute :** skill requis `superpowers:executing-plans` (ou `superpowers:subagent-driven-development`). Les étapes se cochent (`- [ ]`) au fil de l'eau.

**But :** une campagne Shopping standard prête à diffuser sur sept fiches, créée en pause dans le compte Google Ads de Raji, avec une mesure prouvée et un journal ouvert, puis activée par Raji.

**Architecture :** quatre petits scripts Python dans `Niches/arbre-a-chat/build-theme/` (catalogue des sept fiches, contrôle du flux, publication de deux fiches sur le canal Google, preuve du Consent Mode v2), testés à la manière du dossier (`python3 test_x.py`, sans pytest). Tout le reste se fait dans l'interface Google Ads et Merchant Center, pilotée par le MCP Playwright branché sur le Chrome habituel de Raji. Chaque enregistrement dans Google Ads attend le OK de Raji.

**Outils :** Python 3 stdlib, `build-theme/shopify.py` (`gql`), `_Scripts/cdp_headless.py` (`Chrome`, `WS`), MCP Playwright en mode extension, Admin API Shopify.

**Spec :** [[Google Ads — Structure compte]] (validée par Raji le 30/09/2026). Les deux se lisent ensemble.

## Contraintes globales

- Campagne : Shopping standard, objectif Ventes, **CPC manuel**, **20 € par jour**, priorité faible, France en **Présence**, partenaires du Réseau de Recherche **décochés**, produits locaux désactivés.
- Nom : `Shopping FR · Test 1 · Muraux et Arbres`.
- Sept fiches exactement (spec § 3). Le 184 cm et les trois 256 cm n'entrent jamais. « Tout le reste » : **Exclu**.
- Enchère de départ = CPC moyen de l'outil de planification, ramenée sous le plafond de la fiche (0,85 · 0,68 · 0,57 · 0,57 · 0,84 · 0,96 · 0,60 € HT, prix du 01/10, TVA de la pub comprise).
- Une seule conversion principale : Achat de l'app (`AW-18457515678/YIlYCI_Y8_ocEJ6tneFE`).
- Enveloppe : 400 € de dépense réelle ; crédit Google offre A (400 € / 400 €) si le compte est éligible.
- **Aucun enregistrement dans Google Ads ou Merchant Center sans OK de Raji** (AskUserQuestion). La campagne se crée **en pause**. Seul Raji donne le GO d'activation.
- Seule écriture Shopify autorisée : la publication des deux ensembles muraux sur le canal Google & YouTube. Aucune modification des sept fiches.
- Gate HALAL : les images servies par Shopping (première image de chaque fiche) sont vérifiées à l'œil : aucune femme.
- Texte écrit dans le vault : zéro tiret cadratin dans la prose (les noms de fichiers existants restent tels quels).
- Commits : fichiers nommés un par un, jamais `git add -A` (d'autres sessions travaillent dans le dépôt).

## Points de vigilance

Les cinq façons dont ce plan peut mal tourner sans qu'aucun test ne le voie, et le contrôle qui les attrape :

1. **Mauvais compte Google Ads** (Raji a deux comptes Google) : avant toute écriture, l'ID de conversion affiché dans le compte doit être `AW-18457515678`. Tâche 5, étape 4.
2. **La campagne dépense avant la relecture de Raji** : date de début au lendemain à la création, statut relu « En veille » juste après l'enregistrement. Tâche 9, étapes 9 et 10.
3. **« Tout le reste » laissé enchérissable** : les articles à 9,90 € partiraient en diffusion. Arborescence relue après enregistrement, puis dépense par produit contrôlée à J1. Tâche 9, étape 10, et tâche 10, étape 8.
4. **Achat compté deux fois** (app, remontée serveur, import GA4) : une seule action principale relue après enregistrement, et une seule requête d'achat observée pendant la commande test. Tâche 6, étapes 3 et 6.
5. **Harnais de consentement vert sur une page vide** (réponse 429, bandeau absent hors UE) : le script refuse de conclure dans ces cas, et un test vérifie qu'aucune requête vue après acceptation est un échec. Tâche 4.

---

### Tâche 1 : le catalogue des sept fiches

**Fichiers :**
- Créer : `Niches/arbre-a-chat/build-theme/google_ads_catalogue.py`
- Test : `Niches/arbre-a-chat/build-theme/test_google_ads_catalogue.py`

**Interfaces :**
- Produit : `FICHES` (liste de dict aux clés `handle, groupe, produit, variante, sku, prix, cout, marge, plafond, coupe, roas_pm`), `ECARTES` (tuple de handles), `cpc_plafond(marge) -> float`, `coupe(marge) -> int`, `roas_point_mort(prix, marge) -> float`.

- [ ] **Étape 1 : écrire le test qui échoue**

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Le catalogue Google Ads dit exactement ce que publie la spec § 3.
Se lance seul : python3 test_google_ads_catalogue.py"""
import sys

from google_ads_catalogue import ECARTES, FICHES

# handle : (plafond CPC, coupe, ROAS point mort), recopie de la spec § 3
SPEC = {
    "parcours-mural-5-elements": (1.13, 226, 1.32),
    "parcours-mural-3-elements": (0.82, 165, 1.44),
    "ensemble-mural-chat-5-pieces-noir": (0.75, 149, 1.99),
    "ensemble-mural-chat-5-pieces-bois-clair": (0.75, 149, 1.99),
    "le-massif": (1.22, 243, 1.88),
    "arbre-a-chat-170-cm-multi-niveaux": (1.25, 251, 1.59),
    "arbre-a-chat-compact-2-configurations": (0.82, 165, 1.56),
}


def test_sept_fiches_quatre_muraux_trois_arbres():
    assert len(FICHES) == 7
    assert sum(f["groupe"] == "Muraux" for f in FICHES) == 4
    assert sum(f["groupe"] == "Arbres" for f in FICHES) == 3


def test_valeurs_de_la_spec():
    for f in FICHES:
        assert (f["plafond"], f["coupe"], f["roas_pm"]) == SPEC[f["handle"]], f["handle"]


def test_aucune_fiche_ecartee():
    assert not {f["handle"] for f in FICHES} & set(ECARTES)
    assert len(ECARTES) == 4


def test_marge_positive_et_sous_prix_moins_cout():
    for f in FICHES:
        assert 0 < f["marge"] < f["prix"] - f["cout"], f["handle"]


def test_identifiants_uniques():
    for cle in ("handle", "produit", "variante", "sku"):
        valeurs = [f[cle] for f in FICHES]
        assert len(set(valeurs)) == len(valeurs), cle


def main():
    echecs = 0
    for nom, fn in sorted(globals().items()):
        if nom.startswith("test_") and callable(fn):
            try:
                fn()
                print("ok   ", nom)
            except Exception as e:  # noqa: BLE001
                echecs += 1
                print("ECHEC", nom, repr(e))
    print(f"{echecs} echec(s)")
    return 1 if echecs else 0


if __name__ == "__main__":
    sys.exit(main())
```

- [ ] **Étape 2 : le lancer, constater l'échec**

Lancer : `cd "Niches/arbre-a-chat/build-theme" && python3 test_google_ads_catalogue.py`
Attendu : `ModuleNotFoundError: No module named 'google_ads_catalogue'`

- [ ] **Étape 3 : écrire le catalogue**

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Les sept fiches de la premiere campagne Google Ads : source unique des scripts.

Recopie de `Google Ads — Structure compte` § 3 (spec du 30/09/2026). Si la spec
change, ce fichier change dans le meme commit, et test_google_ads_catalogue.py
le confronte aux valeurs publiees dans la spec.
"""

# handle, groupe, produit, variante, sku, prix, cout, marge nette
_LIGNES = [
    ("parcours-mural-5-elements", "Muraux", 15867447705983, 58302478745983, "CHAT-M2-PARCOURS5", 149.00, 31.30, 112.91),
    ("parcours-mural-3-elements", "Muraux", 15867447640447, 58302478680447, "CHAT-M1-PARCOURS3", 119.00, 32.11, 82.49),
    ("ensemble-mural-chat-5-pieces-noir", "Muraux", 15913806037375, 58553762251135, "CHAT-M4-MURAL5-NOIR", 149.00, 67.69, 74.70),
    ("ensemble-mural-chat-5-pieces-bois-clair", "Muraux", 15913805152639, 58553757598079, "CHAT-M4-MURAL5-CLAIR", 149.00, 67.69, 74.70),
    ("le-massif", "Arbres", 15867385610623, 58302018912639, "CHAT-MASSIF-01", 229.00, 97.33, 121.61),
    ("arbre-a-chat-170-cm-multi-niveaux", "Arbres", 15867446821247, 58302477205887, "CHAT-A2-170", 199.00, 65.60, 125.39),
    ("arbre-a-chat-compact-2-configurations", "Arbres", 15867447017855, 58302477664639, "CHAT-A4-COMPACT", 129.00, 40.84, 82.44),
]

# Ecartes par decision (spec § 2, decision 6) : jamais dans le test 1.
ECARTES = (
    "arbre-a-chat-184-cm-7-poteaux-sisal-2-condos-hamac",
    "arbre-a-chat-sol-plafond-256-cm-brun",
    "arbre-a-chat-sol-plafond-256-cm-beige",
    "arbre-a-chat-sol-plafond-256-cm-vert",
)


def cpc_plafond(marge):
    """Le clic le plus cher qui laisse la vente a zero a 1 % de conversion."""
    return round(marge / 100, 2)


def coupe(marge):
    """Troisieme verrou de coupe : 2 x la marge nette, a l'euro."""
    return round(2 * marge)


def roas_point_mort(prix, marge):
    return round(prix / marge, 2)


FICHES = [
    {"handle": h, "groupe": g, "produit": p, "variante": v, "sku": s,
     "prix": prix, "cout": cout, "marge": m,
     "plafond": cpc_plafond(m), "coupe": coupe(m), "roas_pm": roas_point_mort(prix, m)}
    for (h, g, p, v, s, prix, cout, m) in _LIGNES
]
```

- [ ] **Étape 4 : relancer, constater le vert**

Lancer : `python3 test_google_ads_catalogue.py`
Attendu : 5 lignes `ok`, puis `0 echec(s)`.

- [ ] **Étape 5 : commit**

```bash
git add "Niches/arbre-a-chat/build-theme/google_ads_catalogue.py" "Niches/arbre-a-chat/build-theme/test_google_ads_catalogue.py"
git commit -m "feat(arbre-a-chat): catalogue des sept fiches de la campagne Google Ads"
```

---

### Tâche 2 : le contrôle du flux Google

**Fichiers :**
- Créer : `Niches/arbre-a-chat/build-theme/verif_flux_google_ads.py`
- Test : `Niches/arbre-a-chat/build-theme/test_verif_flux_google_ads.py`

**Interfaces :**
- Consomme : `FICHES` (tâche 1), `gql(query, variables)` de `shopify.py`.
- Produit : `Q_PUBLICATIONS: str`, `publication_google(noeuds: list[dict]) -> str` (id de la publication, `SystemExit` si zéro ou plusieurs), `evaluer(noeud: dict | None, attendu: dict) -> list[str]` (écarts, vide si conforme), `TEMOIN: str`.

- [ ] **Étape 1 : écrire le test qui échoue**

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""evaluer() voit chaque defaut connu, publication_google() refuse l'ambiguite.
Se lance seul : python3 test_verif_flux_google_ads.py"""
import sys

from verif_flux_google_ads import evaluer, publication_google

ATTENDU = {"variante": 58302478745983, "prix": 149.00}


def noeud(**change):
    n = {"status": "ACTIVE", "onlineStoreUrl": "https://chateliers.com/products/x",
         "publishedOnPublication": True,
         "variants": {"nodes": [{"id": "gid://shopify/ProductVariant/58302478745983",
                                 "price": "149.00", "compareAtPrice": None}]}}
    n.update(change)
    return n


def test_fiche_conforme():
    assert evaluer(noeud(), ATTENDU) == []


def test_fiche_introuvable():
    assert evaluer(None, ATTENDU) == ["fiche introuvable"]


def test_non_publiee_sur_le_canal():
    assert "non publiee sur le canal Google" in evaluer(noeud(publishedOnPublication=False), ATTENDU)


def test_brouillon():
    assert any(e.startswith("statut DRAFT") for e in evaluer(noeud(status="DRAFT"), ATTENDU))


def test_prix_different():
    n = noeud()
    n["variants"]["nodes"][0]["price"] = "139.00"
    assert any(e.startswith("prix 139.00") for e in evaluer(n, ATTENDU))


def test_prix_barre_sous_le_prix():
    """Le cas reel du cactus : le cout (39,30) saisi en prix barre."""
    n = noeud()
    n["variants"]["nodes"][0]["compareAtPrice"] = "39.30"
    assert any(e.startswith("prix barre") for e in evaluer(n, ATTENDU))


def test_mauvaise_variante():
    n = noeud()
    n["variants"]["nodes"][0]["id"] = "gid://shopify/ProductVariant/1"
    assert any(e.startswith("variante") for e in evaluer(n, ATTENDU))


def test_publication_unique():
    noeuds = [{"id": "gid://a", "name": "Online Store"}, {"id": "gid://g", "name": "Google & YouTube"}]
    assert publication_google(noeuds) == "gid://g"


def test_publication_absente_ou_ambigue():
    for noeuds in ([{"id": "a", "name": "Online Store"}],
                   [{"id": "g1", "name": "Google & YouTube"}, {"id": "g2", "name": "Google"}]):
        try:
            publication_google(noeuds)
        except SystemExit:
            continue
        raise AssertionError(f"aurait du refuser : {noeuds}")


def main():
    echecs = 0
    for nom, fn in sorted(globals().items()):
        if nom.startswith("test_") and callable(fn):
            try:
                fn()
                print("ok   ", nom)
            except Exception as e:  # noqa: BLE001
                echecs += 1
                print("ECHEC", nom, repr(e))
    print(f"{echecs} echec(s)")
    return 1 if echecs else 0


if __name__ == "__main__":
    sys.exit(main())
```

- [ ] **Étape 2 : le lancer, constater l'échec**

Lancer : `python3 test_verif_flux_google_ads.py`
Attendu : `ModuleNotFoundError: No module named 'verif_flux_google_ads'`

- [ ] **Étape 3 : écrire le contrôle**

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Les sept fiches de la campagne sont-elles pretes pour Google Shopping ?

Par fiche : ACTIVE, en ligne sur la boutique, publiee sur le canal Google,
variante unique au bon identifiant, prix egal a la spec, aucun prix barre
incoherent. Imprime l'URL de la premiere image (celle que Shopping affiche)
pour le controle a l'oeil du gate HALAL.

Controle negatif obligatoire : la meme evaluation sur une fiche ecartee et
non publiee (256 cm vert) doit sortir "non publiee sur le canal Google".
Sinon le script refuse de conclure : un controle qui ne voit pas un defaut
connu ne prouve rien sur les autres.

Usage : python3 verif_flux_google_ads.py     (lecture seule)
"""
import sys

from google_ads_catalogue import FICHES
from shopify import gql

TEMOIN = "arbre-a-chat-sol-plafond-256-cm-vert"

Q_PUBLICATIONS = "{ publications(first: 50) { nodes { id name } } }"

Q_PRODUITS = """
query($q: String!, $pub: ID!) {
  products(first: 20, query: $q) { nodes {
    id handle status onlineStoreUrl
    publishedOnPublication(publicationId: $pub)
    featuredImage { url }
    variants(first: 5) { nodes { id price compareAtPrice } }
  } }
}"""


def publication_google(noeuds):
    """L'unique publication dont le nom contient « google ». Zero ou deux : refus."""
    trouvees = [n for n in noeuds if "google" in n["name"].lower()]
    if len(trouvees) != 1:
        raise SystemExit(f"publication Google introuvable ou ambigue : {[n['name'] for n in trouvees]}")
    return trouvees[0]["id"]


def evaluer(noeud, attendu):
    """Liste des ecarts d'une fiche ; liste vide = conforme."""
    if noeud is None:
        return ["fiche introuvable"]
    ecarts = []
    if noeud["status"] != "ACTIVE":
        ecarts.append(f"statut {noeud['status']}")
    if not noeud.get("onlineStoreUrl"):
        ecarts.append("absente de la boutique en ligne")
    if not noeud.get("publishedOnPublication"):
        ecarts.append("non publiee sur le canal Google")
    variantes = noeud["variants"]["nodes"]
    if len(variantes) != 1:
        ecarts.append(f"{len(variantes)} variantes au lieu de 1")
        return ecarts
    v = variantes[0]
    if attendu.get("variante") and not v["id"].endswith(f"/{attendu['variante']}"):
        ecarts.append(f"variante {v['id']} au lieu de {attendu['variante']}")
    if attendu.get("prix") is not None and abs(float(v["price"]) - attendu["prix"]) > 0.001:
        ecarts.append(f"prix {v['price']} au lieu de {attendu['prix']:.2f}")
    if v.get("compareAtPrice") and float(v["compareAtPrice"]) <= float(v["price"]):
        ecarts.append(f"prix barre {v['compareAtPrice']} inferieur ou egal au prix")
    return ecarts


def main():
    pub = publication_google(gql(Q_PUBLICATIONS)["data"]["publications"]["nodes"])
    handles = [f["handle"] for f in FICHES] + [TEMOIN]
    r = gql(Q_PRODUITS, {"q": " OR ".join(f"handle:{h}" for h in handles), "pub": pub})
    if r.get("errors"):
        raise SystemExit(f"API : {r['errors']}")
    par_handle = {n["handle"]: n for n in r["data"]["products"]["nodes"]}

    temoin = evaluer(par_handle.get(TEMOIN), {})
    if "non publiee sur le canal Google" not in temoin:
        print(f"CONTROLE NEGATIF EN ECHEC : {TEMOIN} -> {temoin}")
        print("Le controle ne voit pas un defaut connu : aucune conclusion.")
        return 2
    print(f"controle negatif ok : {TEMOIN} -> {temoin}")

    echecs = 0
    for f in FICHES:
        n = par_handle.get(f["handle"])
        ecarts = evaluer(n, f)
        image = ((n or {}).get("featuredImage") or {}).get("url", "AUCUNE")
        print(f"{'ok   ' if not ecarts else 'ECHEC'} {f['groupe']:7} {f['handle']}  {'; '.join(ecarts)}")
        print(f"      image : {image}")
        echecs += bool(ecarts)
    print(f"{echecs} fiche(s) en echec sur {len(FICHES)}")
    return 1 if echecs else 0


if __name__ == "__main__":
    sys.exit(main())
```

- [ ] **Étape 4 : relancer les tests, constater le vert**

Lancer : `python3 test_verif_flux_google_ads.py`
Attendu : 9 lignes `ok`, puis `0 echec(s)`.

- [ ] **Étape 5 : premier passage réel, en lecture**

Lancer : `bash "../../../_Scripts/shopify_token.sh" && python3 verif_flux_google_ads.py`
Attendu aujourd'hui : `controle negatif ok`, cinq fiches `ok`, les deux ensembles muraux en `ECHEC ... non publiee sur le canal Google`, code de sortie 1. C'est l'état que la tâche 3 corrige. Si le contrôle négatif échoue ou si une autre fiche échoue, s'arrêter et le dire à Raji.

- [ ] **Étape 6 : commit**

```bash
git add "Niches/arbre-a-chat/build-theme/verif_flux_google_ads.py" "Niches/arbre-a-chat/build-theme/test_verif_flux_google_ads.py"
git commit -m "test(arbre-a-chat): controle du flux Google des sept fiches, temoin negatif inclus"
```

---

### Tâche 3 : publier les deux ensembles muraux sur le canal Google

**Fichiers :**
- Créer : `Niches/arbre-a-chat/build-theme/publier_canal_google.py`

**Interfaces :**
- Consomme : `Q_PUBLICATIONS`, `publication_google` (tâche 2), `gql`.
- Produit : les deux fiches publiées sur la publication Google & YouTube.

- [ ] **Étape 1 : écrire le script**

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Publie les deux ensembles muraux 5 pieces sur le canal Google & YouTube.

Seule ecriture Shopify du plan (spec § 7, prealable 7). Sans --appliquer, le
script dit ce qu'il ferait et n'ecrit rien. Idempotent : une fiche deja
publiee est laissee telle quelle.

Usage :
    python3 publier_canal_google.py              # a blanc
    python3 publier_canal_google.py --appliquer  # ecrit
"""
import sys

from shopify import gql
from verif_flux_google_ads import Q_PUBLICATIONS, publication_google

A_PUBLIER = ("ensemble-mural-chat-5-pieces-noir", "ensemble-mural-chat-5-pieces-bois-clair")

Q = """
query($q: String!, $pub: ID!) { products(first: 5, query: $q) { nodes {
  id handle status publishedOnPublication(publicationId: $pub) } } }"""

M = """
mutation($id: ID!, $pub: ID!) {
  publishablePublish(id: $id, input: [{publicationId: $pub}]) {
    userErrors { field message } } }"""


def main():
    appliquer = "--appliquer" in sys.argv
    pub = publication_google(gql(Q_PUBLICATIONS)["data"]["publications"]["nodes"])
    r = gql(Q, {"q": " OR ".join(f"handle:{h}" for h in A_PUBLIER), "pub": pub})
    noeuds = {n["handle"]: n for n in r["data"]["products"]["nodes"]}
    code = 0
    for h in A_PUBLIER:
        n = noeuds.get(h)
        if n is None or n["status"] != "ACTIVE":
            print(f"REFUS   {h} : introuvable ou pas ACTIVE ({n and n['status']})")
            code = 1
            continue
        if n["publishedOnPublication"]:
            print(f"deja    {h}")
            continue
        if not appliquer:
            print(f"a blanc {h} : serait publiee")
            continue
        rep = gql(M, {"id": n["id"], "pub": pub})
        erreurs = rep.get("errors") or rep["data"]["publishablePublish"]["userErrors"]
        print(f"{'ECHEC  ' if erreurs else 'publiee'} {h} {erreurs or ''}")
        code |= bool(erreurs)
    return code


if __name__ == "__main__":
    sys.exit(main())
```

- [ ] **Étape 2 : passage à blanc**

Lancer : `python3 publier_canal_google.py`
Attendu : deux lignes `a blanc ... : serait publiee`, aucune écriture.

- [ ] **Étape 3 : écriture** (couverte par la validation de la spec, décision de Raji du 30/09)

Lancer : `python3 publier_canal_google.py --appliquer`
Attendu : deux lignes `publiee`. Si l'API répond `ACCESS_DENIED` (portée `write_publications` absente), repli manuel : Raji ouvre chaque fiche dans l'admin, bloc **Publication**, **Gérer**, coche **Google & YouTube**, enregistre.

- [ ] **Étape 4 : vérifier**

Lancer : `python3 verif_flux_google_ads.py`
Attendu : `controle negatif ok`, **7 fiches `ok`**, `0 fiche(s) en echec sur 7`, code 0. Puis relancer `python3 publier_canal_google.py` : deux lignes `deja` (idempotence).

- [ ] **Étape 5 : contrôle HALAL des sept premières images**

Télécharger chaque URL `image :` imprimée à l'étape 4 dans le scratchpad (`curl -s -o <fichier> "<url>&width=800"`), l'ouvrir avec l'outil Read, et vérifier : produit visible, aucune femme, aucun texte promotionnel incrusté. Un défaut = arrêt, et la fiche sort de la campagne (le dire à Raji).

- [ ] **Étape 6 : commit**

```bash
git add "Niches/arbre-a-chat/build-theme/publier_canal_google.py"
git commit -m "feat(arbre-a-chat): les deux ensembles muraux publies sur le canal Google"
```

---

### Tâche 4 : prouver le Consent Mode v2 sur le site

**Fichiers :**
- Créer : `Niches/arbre-a-chat/build-theme/verif_consent_google.py`
- Test : `Niches/arbre-a-chat/build-theme/test_verif_consent_google.py`

**Interfaces :**
- Consomme : `Chrome` de `_Scripts/cdp_headless.py` (méthodes `cmd`, `goto`, `js`, `close`, attributs `ws`, `id`).
- Produit : `est_requete_pub(url) -> bool`, `lire_gcs(url) -> str | None`, `ad_storage(gcs) -> bool | None`, `verdict_avant(urls, cookies) -> list[str]`, `verdict_accepte(urls) -> list[str]`, `verdict_refuse(urls, cookies) -> list[str]`.

- [ ] **Étape 1 : écrire le test qui échoue**

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Lecture du signal gcs et verdicts des trois moments du consentement.
Se lance seul : python3 test_verif_consent_google.py"""
import sys

from verif_consent_google import (ad_storage, est_requete_pub, lire_gcs,
                                  verdict_accepte, verdict_avant, verdict_refuse)

PUB = "https://googleads.g.doubleclick.net/pagead/viewthroughconversion/18457515678/?gcs={}&gcd=13r3r3r3r5l1"
PUB_SANS_GCD = "https://www.google.com/pagead/1p-user-list/18457515678/?gcs={}"
PUB_SANS_GCS = "https://googleads.g.doubleclick.net/pagead/viewthroughconversion/18457515678/?x=1"
AUTRE = "https://chateliers.com/cdn/shop/files/a.jpg"


def test_lecture_gcs():
    assert lire_gcs(PUB.format("G100")) == "G100"
    assert lire_gcs(PUB_SANS_GCS) is None


def test_ad_storage():
    assert ad_storage("G100") is False
    assert ad_storage("G101") is False
    assert ad_storage("G110") is True
    assert ad_storage("G111") is True
    assert ad_storage("G1--") is None
    assert ad_storage(None) is None


def test_requete_publicitaire():
    assert est_requete_pub(PUB.format("G100"))
    assert est_requete_pub("https://www.google.com/ccm/collect?gcs=G100")
    assert not est_requete_pub(AUTRE)


def test_avant_refus_par_defaut_conforme():
    assert verdict_avant([PUB.format("G100"), AUTRE], ["_shopify_y"]) == []


def test_avant_sans_requete_google_conforme():
    """Balise retenue jusqu'au choix : strict, donc conforme."""
    assert verdict_avant([AUTRE], []) == []


def test_avant_accord_ou_absence_de_signal_echoue():
    assert verdict_avant([PUB.format("G111")], [])
    assert verdict_avant([PUB.format("G1--")], [])
    assert verdict_avant([PUB_SANS_GCS], [])


def test_avant_cookie_gcl_echoue():
    assert verdict_avant([], ["_gcl_au"])


def test_accepte_conforme():
    assert verdict_accepte([PUB.format("G111")]) == []


def test_accepte_sans_aucune_requete_echoue():
    """Point de vigilance 5 : une page vide ne doit jamais passer."""
    assert verdict_accepte([AUTRE]) == ["aucune requete Google vue apres acceptation"]


def test_accepte_sans_accord_ou_sans_gcd_echoue():
    assert verdict_accepte([PUB.format("G100")]) == ["aucune requete avec ad_storage accorde"]
    assert verdict_accepte([PUB_SANS_GCD.format("G111")]) == ["aucun parametre gcd : signaux v2 absents"]


def test_refuse():
    assert verdict_refuse([PUB.format("G100")], []) == []
    assert verdict_refuse([PUB.format("G111")], [])
    assert verdict_refuse([], ["_gcl_au"])


def main():
    echecs = 0
    for nom, fn in sorted(globals().items()):
        if nom.startswith("test_") and callable(fn):
            try:
                fn()
                print("ok   ", nom)
            except Exception as e:  # noqa: BLE001
                echecs += 1
                print("ECHEC", nom, repr(e))
    print(f"{echecs} echec(s)")
    return 1 if echecs else 0


if __name__ == "__main__":
    sys.exit(main())
```

- [ ] **Étape 2 : le lancer, constater l'échec**

Lancer : `python3 test_verif_consent_google.py`
Attendu : `ModuleNotFoundError: No module named 'verif_consent_google'`

- [ ] **Étape 3 : écrire le harnais**

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Consent Mode v2 prouve sur chateliers.com, en deux parcours et profils neufs.

Parcours ACCEPTER : avant tout choix, aucun cookie _gcl_ et chaque requete
publicitaire Google porte ad_storage refuse (gcs=G10x). Apres clic sur
Accepter puis ouverture d'une fiche, au moins une requete publicitaire porte
ad_storage accorde (gcs=G11x) et le parametre gcd (signaux v2).
Parcours REFUSER : apres clic sur Refuser puis ouverture d'une fiche, aucune
requete ne porte ad_storage accorde et aucun cookie _gcl_ n'existe.

Le script refuse de conclure si la boutique repond par sa page de
verification (429), si le bandeau ou l'un de ses deux boutons est
introuvable (visiteur hors UE, selecteurs changes), ou si aucune requete
Google n'est vue apres acceptation (balise muette, ou iframe hors processus
que ce client ne suit pas : controler alors au Tag Assistant).

Clics par hit-test et Input.dispatchMouseEvent : .click() en JS ment.

Usage : python3 verif_consent_google.py
"""
import json
import os
import sys
import tempfile
from urllib.parse import parse_qs, urlparse

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_Scripts"))
from cdp_headless import Chrome  # noqa: E402

ACCUEIL = "https://chateliers.com/"
FICHE = "https://chateliers.com/products/parcours-mural-5-elements"
BTN_ACCEPTER = "#shopify-pc__banner__btn-accept"
BTN_REFUSER = "#shopify-pc__banner__btn-decline"
HOTES_PUB = ("googleadservices.com", "doubleclick.net", "google.com/pagead",
             "google.com/ccm", "google.fr/pagead")


def est_requete_pub(url):
    return any(h in url for h in HOTES_PUB)


def lire_gcs(url):
    return parse_qs(urlparse(url).query).get("gcs", [None])[0]


def ad_storage(gcs):
    """gcs = G1 + ad_storage + analytics_storage. True, False, ou None (absent ou '-')."""
    if not gcs or len(gcs) < 4 or not gcs.startswith("G1"):
        return None
    return {"1": True, "0": False}.get(gcs[2])


def a_gcd(url):
    return "gcd" in parse_qs(urlparse(url).query)


def verdict_avant(urls, cookies):
    ecarts = [f"cookie {c} avant tout choix" for c in cookies if c.startswith("_gcl")]
    ecarts += [f"requete sans refus par defaut : {u[:120]}"
               for u in urls if est_requete_pub(u) and ad_storage(lire_gcs(u)) is not False]
    return ecarts


def verdict_accepte(urls):
    pubs = [u for u in urls if est_requete_pub(u)]
    if not pubs:
        return ["aucune requete Google vue apres acceptation"]
    accordees = [u for u in pubs if ad_storage(lire_gcs(u)) is True]
    if not accordees:
        return ["aucune requete avec ad_storage accorde"]
    if not any(a_gcd(u) for u in accordees):
        return ["aucun parametre gcd : signaux v2 absents"]
    return []


def verdict_refuse(urls, cookies):
    ecarts = [f"cookie {c} malgre le refus" for c in cookies if c.startswith("_gcl")]
    ecarts += [f"ad_storage accorde malgre le refus : {u[:120]}"
               for u in urls if est_requete_pub(u) and ad_storage(lire_gcs(u)) is True]
    return ecarts


class Navigateur(Chrome):
    """Chrome headless, profil neuf, qui garde l'URL de chaque requete vue."""

    def __init__(self, port):
        super().__init__(port=port, profile=tempfile.mkdtemp(prefix="consent-"))
        self.urls = []

    def cmd(self, method, **params):
        self.id += 1
        self.ws.send(json.dumps({"id": self.id, "method": method, "params": params}))
        while True:
            msg = json.loads(self.ws.recv())
            if msg.get("method") == "Network.requestWillBeSent":
                self.urls.append(msg["params"]["request"]["url"])
            if msg.get("id") == self.id:
                if "error" in msg:
                    raise RuntimeError(msg["error"])
                return msg.get("result", {})

    def attendre(self, secondes):
        """Laisse vivre la page en continuant de lire les evenements reseau."""
        self.js(f"new Promise(r => setTimeout(r, {int(secondes * 1000)}))")

    def cookies(self):
        return [c["name"] for c in self.cmd("Network.getAllCookies")["cookies"]]

    def cliquer(self, selecteur):
        """Hit-test puis vrai clic souris ; False si le bouton est absent, masque ou recouvert."""
        point = self.js(f"""(() => {{
            const b = document.querySelector('{selecteur}');
            if (!b) return null;
            const r = b.getBoundingClientRect();
            if (!r.width || !r.height) return null;
            const x = r.left + r.width / 2, y = r.top + r.height / 2;
            const e = document.elementFromPoint(x, y);
            return (e === b || b.contains(e)) ? [x, y] : null; }})()""")
        if not point:
            return False
        for t in ("mousePressed", "mouseReleased"):
            self.cmd("Input.dispatchMouseEvent", type=t, x=point[0], y=point[1],
                     button="left", clickCount=1)
        return True


def parcours(port, bouton):
    n = Navigateur(port)
    try:
        n.cmd("Network.enable")
        n.goto(ACCUEIL, wait=1)
        n.attendre(8)
        if "Verifying your connection" in (n.js("document.body.innerText") or ""):
            raise SystemExit("boutique en 429 (page de verification) : aucune conclusion")
        avant_urls, avant_cookies = list(n.urls), n.cookies()
        presents = n.js(f"[!!document.querySelector('{BTN_ACCEPTER}'), "
                        f"!!document.querySelector('{BTN_REFUSER}')]")
        if presents != [True, True]:
            vus = n.js("[...document.querySelectorAll('#shopify-pc__banner button')]"
                       ".map(b => b.id + ' | ' + b.textContent.trim())")
            raise SystemExit(f"bandeau ou boutons introuvables {presents} : {vus}")
        if not n.cliquer(bouton):
            raise SystemExit(f"clic impossible sur {bouton} (masque ou recouvert)")
        n.attendre(4)
        n.urls.clear()
        n.goto(FICHE, wait=1)
        n.attendre(8)
        return avant_urls, avant_cookies, list(n.urls), n.cookies()
    finally:
        n.close()


def main():
    avant_urls, avant_cookies, accepte_urls, _ = parcours(9341, BTN_ACCEPTER)
    _, _, refuse_urls, refuse_cookies = parcours(9342, BTN_REFUSER)
    resultats = {
        "avant tout choix": verdict_avant(avant_urls, avant_cookies),
        "apres Accepter": verdict_accepte(accepte_urls),
        "apres Refuser": verdict_refuse(refuse_urls, refuse_cookies),
    }
    vues = sum(est_requete_pub(u) for u in avant_urls + accepte_urls + refuse_urls)
    print(f"{vues} requete(s) publicitaire(s) Google vue(s) sur les deux parcours")
    for moment, ecarts in resultats.items():
        print(f"{'ok   ' if not ecarts else 'ECHEC'} {moment}")
        for e in ecarts:
            print("      ", e)
    return 1 if any(resultats.values()) else 0


if __name__ == "__main__":
    sys.exit(main())
```

- [ ] **Étape 4 : relancer les tests, constater le vert**

Lancer : `python3 test_verif_consent_google.py`
Attendu : 11 lignes `ok`, puis `0 echec(s)`.

- [ ] **Étape 5 : passage réel**

Lancer : `python3 verif_consent_google.py`
Attendu : trois lignes `ok`. Lecture des autres issues :
- `bandeau ou boutons introuvables` : lire les identifiants imprimés, corriger `BTN_ACCEPTER` et `BTN_REFUSER`, relancer.
- `aucune requete Google vue apres acceptation` : ne rien conclure ; contrôle manuel avec Tag Assistant (`tagassistant.google.com`) dans le Chrome de Raji à la tâche 6, et le noter au journal.
- `requete sans refus par defaut` ou `cookie _gcl_ avant tout choix` : **arrêt du plan**. La campagne ne s'active pas sur une mesure qui dépose avant consentement. Diagnostic à part avec `superpowers:systematic-debugging`.

- [ ] **Étape 6 : commit**

```bash
git add "Niches/arbre-a-chat/build-theme/verif_consent_google.py" "Niches/arbre-a-chat/build-theme/test_verif_consent_google.py"
git commit -m "test(arbre-a-chat): Consent Mode v2 prouve sur le site, parcours accepter et refuser"
```

---

### Tâche 5 : connexion au compte, audit, journal ouvert

**Fichiers :**
- Créer : `Niches/arbre-a-chat/Google Ads — Journal de pilotage.md`

**Interfaces :**
- Produit : l'onglet Google Ads connecté (MCP Playwright), le journal avec sa section « Mise en place » remplie.

- [ ] **Étape 1 : prévenir Raji, puis charger les outils**

Dire à Raji : ouvrir son Chrome habituel, connecté au compte Google qui porte Google Ads, et **cliquer sur l'icône de l'extension Playwright** dès que la demande de connexion apparaît. Puis charger les outils : `ToolSearch` avec `select:mcp__playwright__browser_navigate,mcp__playwright__browser_snapshot,mcp__playwright__browser_click,mcp__playwright__browser_type,mcp__playwright__browser_take_screenshot,mcp__playwright__browser_network_requests,mcp__playwright__browser_tabs,mcp__playwright__browser_select_option,mcp__playwright__browser_press_key,mcp__playwright__browser_wait_for,mcp__playwright__browser_fill_form`.

- [ ] **Étape 2 : connexion**

`browser_navigate` vers `https://ads.google.com/aw/overview`. Raji clique l'icône. Attendu : un `browser_snapshot` qui montre l'interface Google Ads et un identifiant client `xxx-xxx-xxxx`. Deux échecs de connexion : repli « Raji clique, je guide » (captures demandées à Raji), le reste du plan est inchangé.

- [ ] **Étape 3 : relevés en lecture**

Relever, sans rien enregistrer, et noter chaque valeur :
- identifiant client, devise, fuseau horaire (Admin, Paramètres du compte) ;
- **mode** : le menu « Outils » et la création de campagne Shopping standard doivent exister (sinon compte en mode Intelligent : arrêt, le dire à Raji) ;
- **campagnes existantes** et leur statut (une Performance Max créée par l'app est possible) ;
- **Recommandations, Application automatique** : quelles options sont actives ;
- **Facturation** : nom du profil de paiement, moyens enregistrés ;
- **Facturation, Promotions** : offre de bienvenue visible ou non, laquelle, et sa condition ;
- **Validation de l'annonceur** : statut ;
- **Outils, Comptes associés, Google Merchant Center** : `MC-1X64B1CEF2` associé et actif.

- [ ] **Étape 4 : vérifier que c'est le bon compte**

Objectifs, Conversions, Résumé, ouvrir l'action d'achat de l'app, section de configuration de la balise. Attendu : l'identifiant `AW-18457515678`. **Autre identifiant : arrêt total**, on est sur le mauvais compte, le dire à Raji avant toute écriture.

- [ ] **Étape 5 : les écritures de l'audit, chacune avec le OK de Raji**

Pour chacune : capture, résumé en une ligne, `AskUserQuestion` (Enregistrer / Ne pas enregistrer), puis enregistrement et relecture de la valeur à l'écran.
- toute campagne existante active : **mise en veille** ;
- application automatique des recommandations : **tout désactiver** ;
- crédit de bienvenue : si Promotions propose un choix d'offres, **offre A** (400 € dépensés, 400 € offerts) ; si aucune offre n'apparaît, le noter : le test s'arrêtera à 400 € et 20 jours ;
- fuseau : vérifier `(GMT+01:00) Paris` (il ne se change plus après création : s'il est faux, le noter comme risque de lecture des journées, sans autre action).

Actions de Raji, demandées dans le même message : ajouter une **carte bancaire physique** (et un prélèvement sur RIB si l'interface le propose), lancer la **validation de l'annonceur** avec l'extrait RNE et sa pièce d'identité, au nom `Raji Rahoui` (EI, SIREN 109 561 860).

- [ ] **Étape 6 : la TVA**

`AskUserQuestion` à Raji : régime de TVA de l'EI, franchise en base (293 B) confirmée ou non. Si non : arrêt, les marges et plafonds de la spec § 3 se recalculent avant la suite.

- [ ] **Étape 7 : ouvrir le journal**

Créer `Niches/arbre-a-chat/Google Ads — Journal de pilotage.md` avec ce contenu, puis remplir le tableau « Mise en place » avec les relevés des étapes 3 à 6 (une ligne par relevé, date du jour) :

```markdown
---
type: journal
title: "Google Ads : journal de pilotage"
niche: arbre-a-chat
created: 2026-09-30
updated: 2026-09-30
tags: [ecom, google-ads, pilotage, arbre-a-chat]
---

# Journal de pilotage Google Ads

Règles de décision : [[Google Ads — Structure compte]] § 5. Une ligne par décision : la date, le chiffre qui l'a déclenchée, l'issue retenue.

## Mise en place

| Date | Relevé | Valeur | Source |
|---|---|---|---|

## Pilotage

| Date | Jour | Fiche ou campagne | Chiffre déclencheur | Issue | Détail |
|---|---|---|---|---|---|
```

- [ ] **Étape 8 : commit**

```bash
git add "Niches/arbre-a-chat/Google Ads — Journal de pilotage.md"
git commit -m "docs(arbre-a-chat): journal Google Ads ouvert, audit du compte consigne"
```

---

### Tâche 6 : une seule conversion principale, prouvée par une commande test

**Fichiers :**
- Modifier : `Niches/arbre-a-chat/Google Ads — Journal de pilotage.md` (section « Mise en place »)

- [ ] **Étape 1 : relever les actions de conversion**

Objectifs, Conversions, Résumé. Pour chaque action : nom, source (app Google & YouTube, Data Manager, GA4, site), catégorie, **principale ou secondaire**, statut.

- [ ] **Étape 2 : proposer le réglage à Raji**

Cible : l'action Achat de l'app (`YIlYCI_Y8_ocEJ6tneFE`) **principale** ; `add_to_cart`, `begin_checkout`, `add_payment_info`, `view_item`, `page_view`, `search` **secondaires** ; toute autre action de catégorie Achat (import GA4, action manuelle) **secondaire**. Une remontée serveur Shopify rattachée à la même action Achat reste en place (Google la déduplique avec la balise). Capture et `AskUserQuestion`.

- [ ] **Étape 3 : enregistrer, relire**

Enregistrer sur OK de Raji. Relire la liste : **exactement une** action principale dans la catégorie Achat, et l'objectif de compte « Achat » ne contient qu'elle.

- [ ] **Étape 4 : préparer la commande test**

Dans l'onglet connecté : `browser_navigate` vers `https://chateliers.com/products/herbe-a-chat-sechee` (9,90 €). Raji accepte les cookies dans le bandeau. Ajouter au panier, aller au paiement.

- [ ] **Étape 5 : Raji paie**

Raji saisit sa carte et valide. Attendre la page de remerciement (`browser_wait_for` sur « Merci » ou « commande confirmée »).

- [ ] **Étape 6 : observer la conversion**

`browser_network_requests`, filtrer les URL contenant `YIlYCI_Y8_ocEJ6tneFE`. Attendu : **une seule** requête, avec `value=9.9` (ou le montant réel si les frais diffèrent) et `currency_code=EUR` (ou `currency=EUR`). Zéro requête : répéter le contrôle avec Tag Assistant (`tagassistant.google.com`, connecter `chateliers.com`) sur la page de remerciement. Deux requêtes : doublon, arrêt, retour à l'étape 2.

- [ ] **Étape 7 : rembourser**

Raji rembourse et annule la commande dans l'admin Shopify (Commandes, la commande test, Rembourser), sans passer de commande fournisseur dans DSERS. Relever le numéro de commande.

- [ ] **Étape 8 : consigner et commit**

Ajouter au journal : actions de conversion avant et après, la requête observée (URL tronquée, valeur, devise), le numéro de la commande test et son remboursement. Puis :

```bash
git add "Niches/arbre-a-chat/Google Ads — Journal de pilotage.md"
git commit -m "docs(arbre-a-chat): conversion Achat unique, prouvee par une commande test"
```

---

### Tâche 7 : Merchant Center, approbation des sept offres

**Fichiers :**
- Modifier : `Niches/arbre-a-chat/Google Ads — Journal de pilotage.md`

- [ ] **Étape 1 : ouvrir Merchant Center**

`browser_navigate` vers `https://merchants.google.com/`. Vérifier que le compte affiché est celui associé à Google Ads (tâche 5, étape 3).

- [ ] **Étape 2 : l'état du catalogue**

Produits, vue d'ensemble : relever le nombre d'offres **approuvées, limitées, refusées, en attente**. Attendu : 77 offres environ (75 relevées le 29/09 plus les deux ensembles). Tout refus sur les poteaux ajoutés le 27/09 : relever le motif exact, le noter, **ne rien corriger sur les sept fiches de la campagne**.

- [ ] **Étape 3 : les sept offres**

Chercher chacune par son titre. Relever son **identifiant d'offre** exact (forme `shopify_<pays>_<produit>_<variante>`) et son statut. Les reporter au journal : ce sont eux que la tâche 9 saisit.

- [ ] **Étape 4 : attendre l'approbation des deux ensembles**

Tant que l'un des deux ensembles est « en attente » : relancer cette étape toutes les 24 h, 72 h au plus. Refus : relever le motif, le dire à Raji, et la campagne part sans cette fiche (retirée des groupes de la tâche 9, décision à noter au journal).

- [ ] **Étape 5 : consigner et commit**

```bash
git add "Niches/arbre-a-chat/Google Ads — Journal de pilotage.md"
git commit -m "docs(arbre-a-chat): offres Merchant Center des sept fiches relevees"
```

---

### Tâche 8 : le CPC du marché, relevé à la source

**Fichiers :**
- Modifier : `Niches/arbre-a-chat/Google Ads — Structure compte.md` (§ 4, tableau « Relevé de l'outil de planification »)

- [ ] **Étape 1 : ouvrir l'outil**

Outils, Planification, Planificateur de mots-clés, « Découvrir de nouveaux mots-clés ». Lieu : France. Langue : français. Réseau : Google.

- [ ] **Étape 2 : le groupe Muraux**

Saisir `arbre a chat mural`, `parcours mural chat`, `etagere murale chat`, `arbre a chat mur`. Relever pour ces quatre requêtes exactes : « Enchère en haut de page (plage basse) » et « (plage haute) ». Faire la moyenne des bas et la moyenne des hauts.

- [ ] **Étape 3 : le groupe Arbres**

Même geste sur `arbre a chat`, `grand arbre a chat`, `petit arbre a chat`, `arbre a chat maine coon`, `arbre a chat solide`.

- [ ] **Étape 4 : l'enchère de départ par fiche**

Moyenne retenue du groupe = (bas moyen + haut moyen) / 2. Enchère de départ d'une fiche = `min(moyenne du groupe, plafond de la fiche)`. Si l'outil ne donne aucune valeur (compte sans historique), garder le repère de la spec : 0,45 €.

- [ ] **Étape 5 : reporter dans la spec et commit**

Remplir le tableau du § 4 (bas, haut, moyenne retenue, date du relevé) et ajouter sous lui la ligne des sept enchères de départ. Puis :

```bash
git add "Niches/arbre-a-chat/Google Ads — Structure compte.md"
git commit -m "docs(arbre-a-chat): CPC du marche releve, encheres de depart posees"
```

---

### Tâche 9 : créer la campagne, en pause

**Fichiers :**
- Modifier : `Niches/arbre-a-chat/Google Ads — Journal de pilotage.md`

**Interfaces :**
- Consomme : les sept identifiants d'offre (tâche 7), les sept enchères de départ (tâche 8), la liste de mots-clés exclus (spec § 4).

- [ ] **Étape 1 : lancer la création**

Campagnes, nouvelle campagne. Objectif **Ventes**. Objectif de conversion : **Achat** seul (retirer tout autre objectif proposé). Type : **Shopping**. Compte Merchant Center associé, pays de vente **France**. Choisir **campagne Shopping standard** et refuser la bascule Performance Max proposée.

- [ ] **Étape 2 : paramètres**

- nom `Shopping FR · Test 1 · Muraux et Arbres` ;
- enchères : **CPC manuel** ;
- budget : **20 €** par jour ;
- priorité : **Faible** ;
- réseaux : Réseau de Recherche seul, **partenaires décochés** ;
- zones : **France**, option **Présence** (« personnes se trouvant ou se trouvant régulièrement dans vos zones ciblées ») ;
- produits locaux : désactivé ;
- date de début : **le lendemain** (garde-fou), aucune date de fin, aucune plage horaire ;
- annonces à caractère politique dans l'UE : **Non**.

- [ ] **Étape 3 : le groupe d'annonces**

Type « Annonce Shopping produit », nom `Muraux et Arbres`, enchère par défaut : 0,45 € (elle sera écrasée par nœud à l'étape suivante).

- [ ] **Étape 4 : l'arborescence des produits**

Subdiviser « Tous les produits » par **ID d'article**. Ajouter les sept identifiants de la tâche 7. Poser sur chacun son enchère de départ (tâche 8). Passer **« Tout le reste » en Exclu**.

- [ ] **Étape 5 : les mots-clés exclus**

Mots-clés, Mots-clés à exclure, niveau campagne. Coller la liste de la spec § 4 (un terme par ligne, les expressions entre guillemets). Relever le nombre de termes enregistrés.

- [ ] **Étape 6 : relecture de Raji avant d'enregistrer**

Capture de chaque écran de paramètres, résumé en une ligne par réglage, `AskUserQuestion` : Enregistrer / Corriger un point. Rien ne s'enregistre avant la réponse.

- [ ] **Étape 7 : enregistrer**

Sur OK : enregistrer la campagne.

- [ ] **Étape 8 : mettre en veille immédiatement**

Statut de la campagne : **Mettre en veille**.

- [ ] **Étape 9 : relire le statut**

Recharger la liste des campagnes. Attendu : statut **En veille**, budget 20 €, stratégie CPC manuel. Autre statut : mise en veille refaite, puis relue, avant toute autre action.

- [ ] **Étape 10 : relire tout ce qui a été enregistré**

- onglet Produits de la campagne : les **sept** fiches listées, admissibles ;
- arborescence : sept nœuds avec leur enchère, **« Tout le reste » Exclu** ;
- paramètres : réseaux, zones, priorité, dates, objectif Achat seul ;
- mots-clés exclus : le nombre attendu.

Tout écart se corrige, puis se relit, avec le OK de Raji.

- [ ] **Étape 11 : consigner et commit**

Journal, « Mise en place » : identifiant de la campagne, les sept enchères posées, le nombre de mots-clés exclus, la capture de l'arborescence (chemin du fichier dans `Niches/arbre-a-chat/screenshots/`).

```bash
git add "Niches/arbre-a-chat/Google Ads — Journal de pilotage.md" "Niches/arbre-a-chat/screenshots/google-ads-arborescence-2026-09-30.png"
git commit -m "feat(arbre-a-chat): campagne Shopping test 1 creee en veille"
```

---

### Tâche 10 : activation par Raji, J0, et consignation

**Fichiers :**
- Modifier : `Niches/arbre-a-chat/Google Ads — Journal de pilotage.md`
- Modifier : `Niches/arbre-a-chat/_index.md` (champ `etape_suivante`, et `updated`)
- Modifier : `📜 Journal sessions.md`
- Modifier : `🗂️ DASHBOARD.md` (§ Prochaine action)

- [ ] **Étape 1 : la liste de départ**

Relire ensemble, en une réponse à Raji : tâches 2 à 9 vertes, statut de la **validation de l'annonceur**, statut du **crédit** (applicable ou non, et donc 20 ou 40 jours), moyens de paiement présents.

- [ ] **Étape 2 : le GO**

`AskUserQuestion` : Activer maintenant / Pas encore. Rien ne s'active sans « Activer maintenant ».

- [ ] **Étape 3 : activer**

Sur GO : date de début ramenée à aujourd'hui, statut **Activé**. Relire le statut à l'écran.

- [ ] **Étape 4 : dater J0 au journal**

Première ligne de « Pilotage » : date de J0, fin de fenêtre prévue (date où 400 € seront dépensés à 20 € par jour, soit J0 + 20 jours), prolongation jusqu'à 800 € et J0 + 40 jours si le crédit est versé, rappel « rien ne se touche avant J7 sauf +0,10 € sur une fiche sans impression à J3 ».

- [ ] **Étape 5 : l'état de la niche**

Relire `_index.md` juste avant d'écrire (d'autres sessions l'éditent). Ajouter **en tête** du champ `etape_suivante` un bloc daté : campagne Shopping test 1 active depuis J0, sept fiches, 20 € par jour, enveloppe 400 €, journal et spec cités par leur nom, prochaine lecture à J3 puis J7. Mettre `updated` à la date du jour.

- [ ] **Étape 6 : journal des sessions et tableau de bord**

Ajouter en tête de `📜 Journal sessions.md` l'entrée de la session (analyse, décisions de Raji, écarts trouvés en route dont la commande #1002 invisible à Google Ads). Mettre à jour la ligne « Prochaine action » de `🗂️ DASHBOARD.md` : lecture J3 de la campagne Google Ads.

- [ ] **Étape 7 : commit**

```bash
git add "Niches/arbre-a-chat/Google Ads — Journal de pilotage.md" "Niches/arbre-a-chat/_index.md" "📜 Journal sessions.md" "🗂️ DASHBOARD.md"
git commit -m "docs(arbre-a-chat): campagne Google Ads active, J0 date au journal"
```

- [ ] **Étape 8 : contrôle à J1**

Le lendemain, sur demande de Raji (« où en est la campagne ») : impressions et coût **par fiche**. Attendu : de la dépense uniquement sur les sept identifiants. Une dépense sur un autre article veut dire que « Tout le reste » n'est pas exclu : mise en veille immédiate, correction, relecture. Zéro impression partout : lire dans l'ordre l'état de la validation, l'état des offres, puis l'enchère (la règle des +0,10 € ne s'applique qu'à J3).

- [ ] **Étape 9 : mémoire**

Consigner dans la mémoire ce qui a servi d'outillage et qui resservira (connexion par l'extension, chemins réels de l'interface Google Ads 2026, preuve de conversion par le réseau), un fait par fichier, pointeur dans `MEMORY.md`.
