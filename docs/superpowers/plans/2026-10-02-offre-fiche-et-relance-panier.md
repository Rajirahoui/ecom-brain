# Encart offre du jour et relance panier abandonné, plan d'implémentation

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** sur chaque fiche dont le prix atteint le seuil de l'offre du jour, un encart dit le prix réel au panier avec le minuteur réel ; et un checkout abandonné reçoit un rappel à 10 minutes puis un code de 10 % à 24 heures.

**Architecture:**
- **Partie A, l'encart.** Le métachamp `offre.courante` gagne `montant` et `seuil`. Un snippet unique `ch-offre-fiche.liquid` le lit et rend l'encart, sans jamais barrer le prix. Un snippet JS unique le recalcule sur `window.chBaseCents`, le prix de ce que le bouton principal ajoute. Le tout est posé par substitution sur les fichiers tirés d'un thème dupliqué.
- **Partie B, la relance.** `code_relance.py` crée le code du mois (`OCTOBRE10`), non cumulable, avec une vraie date de fin. Un harnais Storefront prouve son comportement sur de vrais paniers. L'automatisation se configure dans l'admin Messaging (aucune API).

**Tech Stack:** Python 3 (`shopify.py`, `pytest`), Liquid, JS vanilla, API Storefront (`cartCreate`), Playwright MCP pour l'admin et les tests navigateur, Artifact pour les maquettes.

**Spec:** `docs/superpowers/specs/2026-10-02-offre-fiche-et-relance-panier-design.md`

Toutes les commandes se lancent depuis `Niches/arbre-a-chat/build-theme/`, sauf mention contraire.

## Global Constraints

- **Zéro tiret cadratin** dans tout fichier écrit : code, copy, vault, messages. `grep -c '—' <fichier>` rend 0 sur chaque fichier touché.
- **Gate HALAL, veto absolu.** Le prix de la fiche n'est jamais barré par l'offre du jour. Minuteur et encart ne lisent que la date de fin réelle et disparaissent quand elle est passée. La seule date citée dans les emails est la fin réelle du code. Aucune rareté.
- **Plancher de marge x2** après remise, sur le coût réel. Le code 10 % ne se cumule avec rien. Les produits sous x2,2222 (soit 2 / 0,9) sont exclus du code.
- **Maquettes validées par Raji avant tout push** de l'encart sur un thème (tâche 3).
- **Cible des pushes : le thème dupliqué**, jamais MAIN, jusqu'au GO explicite de Raji.
- **Ne jamais régénérer une section par un générateur** (`build_*.py`). On tire le fichier du thème, on le patche par substitution, on le repousse.
- `themeDuplicate` est asynchrone : `dupliquer_theme.py` attend la fin de la copie et compare la liste des fichiers.
- Un aperçu de thème se lit avec un porte-cookies (`verif_gmc_prix.ouvreur`) et l'id servi (`theme_rendu`) doit égaler la cible, sinon on lit le thème en ligne sans le savoir.
- Si un push ne se voit pas sur le storefront, **repousser le même fichier**.
- Seuls `cart.js`, l'API Storefront et le checkout font foi pour une remise, jamais le schéma ni l'affichage.
- `test_offres.py` et `verif_offres.py` portent des modifications non commitées d'une session précédente : **ce plan ne les touche pas**. Les nouveaux tests vont dans des fichiers neufs.
- Tests : `python3 -m pytest <fichier> -q`.

## Review Focus

1. **Page servie depuis le cache après l'échéance**, ou restée ouverte au passage de l'heure : l'encart doit disparaître côté navigateur. Test Playwright dans la tâche 5, étape 9.
2. **Poteau de rechange dont la variante franchit le seuil** (19,90 € à 180 €) : l'encart apparaît, son prix suit, puis disparaît au retour. Test Playwright dans la tâche 5, étape 9.
3. **Métachamp à l'ancien format**, sans `montant` ni `seuil` (rotation relancée par un script plus ancien) : aucun encart, aucune erreur Liquid. Test de fixture dans la tâche 4.
4. **Code 10 % avec un panier qui déclenche l'offre du jour** : Shopify ne doit pas appliquer les deux, et aucun panier ne doit descendre sous x2. Test Storefront dans la tâche 7.
5. **Email 2 envoyé à quelqu'un qui a commandé entre-temps** : chaque email doit être précédé de la condition « checkout non complété ». Contrôle de lecture du workflow dans la tâche 9, étape 6.

---

## Structure des fichiers

**Créés dans `Niches/arbre-a-chat/build-theme/` :**

| Fichier | Responsabilité |
|---|---|
| `test_metachamp_offre.py` | tests de `valeur_metachamp` et `completer_metachamp` |
| `verif_encart.py` | harnais de l'encart sur page servie (live ou aperçu) |
| `test_verif_encart.py` | tests du harnais sur fixtures HTML |
| `poser_offre_fiche.py` | patch par substitution des deux sections fiche |
| `code_relance.py` | création idempotente du code du mois |
| `test_code_relance.py` | tests du code (nom, date de fin, exclusions, payload) |
| `verif_relance_panier.py` | paniers Storefront réels avec et sans code |
| `test_verif_relance_panier.py` | tests de la lecture d'un panier Storefront |

**Créés dans le thème dupliqué :** `snippets/ch-offre-fiche.liquid`, `snippets/ch-offre-fiche-js.liquid`.

**Modifiés :**
- `offres.py` : extraction de `valeur_metachamp`, ajout de `completer_metachamp` et de la commande `metachamp`.
- `sections/ch-fiche-produit.liquid` et `sections/ch-fiche.liquid` : tirés du thème dupliqué, patchés.

**Créés dans le vault :** `Niches/arbre-a-chat/Relance panier, emails (2026-10-02).md`.

---

### Task 1 : préalables, sans écriture

**Files:** aucun.

**Interfaces:**
- Produces: le constat écrit de trois faits, que les tâches suivantes supposent :
  - aucune autre session n'écrit dans les fichiers visés ;
  - qui relance la rotation chaque jour ;
  - le jeton Admin est valide.

- [ ] **Étape 1 : renouveler le jeton et vérifier la boutique**

Run:
```bash
bash "/Users/rajirahoui/Documents/Ecom Brain/_Scripts/shopify_token.sh" >/dev/null
echo '{ shop { name myshopifyDomain } }' | python3 shopify.py -
```
Expected: `"name": "Chateliers"`, `"myshopifyDomain": "vzfbgt-k0.myshopify.com"`.

- [ ] **Étape 2 : vérifier qu'aucune autre session n'écrit sur ces fichiers**

Lancer l'outil `ListAgents`. Puis :
```bash
git -C "/Users/rajirahoui/Documents/Ecom Brain" status --short -- Niches/arbre-a-chat/build-theme/
```
Expected: seuls `test_offres.py` et `verif_offres.py` sont modifiés. Si `offres.py` ou une section apparaît modifiée, ou si une autre session Claude tourne sur ce store : **ARRÊT**, prévenir Raji avant d'aller plus loin.

- [ ] **Étape 3 : établir qui relance la rotation**

Run:
```bash
crontab -l 2>/dev/null | grep -i offre
ls ~/Library/LaunchAgents/ | grep -i -E "offre|chateliers"
python3 verif_offres.py --api
```
Lancer aussi `CronList` et `RemoteTrigger` en liste.

Expected: soit un planificateur trouvé, soit aucun. **S'il n'y en a aucun**, l'offre posée le 01/10 meurt le 02/10 à 22 h 14 et rien ne la remplace : l'encart ne s'affichera jamais. Le dire à Raji en une ligne, sans corriger dans ce plan (hors périmètre), et continuer.

---

### Task 2 : `montant` et `seuil` dans le métachamp

**Files:**
- Modify: `offres.py` (fonction `appliquer`, corps de `valeur`, et le bloc `__main__`)
- Test: `test_metachamp_offre.py`

**Interfaces:**
- Produces:
  - `valeur_metachamp(offre: dict, fin: str) -> dict` : les clés `cle, titre, bandeau, bandeau_court, badge, cible, montant, seuil, fin`.
  - `completer_metachamp(existant: dict) -> dict | None` : retrouve l'offre par `cle` dans `ROTATION` et rend `valeur_metachamp(offre, existant["fin"])`, ou `None` si la clé est inconnue.
  - CLI `python3 offres.py metachamp [--ecrire]`.

- [ ] **Étape 1 : écrire les tests qui échouent**

`test_metachamp_offre.py` :
```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Le metachamp offre.courante porte le montant et le seuil.

Sans eux, l'encart de la fiche ne peut pas calculer le prix au panier : il
devrait les deviner dans le texte, et un texte qui change ferait mentir le prix.
"""
from offres import ROTATION, completer_metachamp, valeur_metachamp

FIN = "2026-10-02T22:14:00+02:00"


def test_le_metachamp_porte_montant_et_seuil():
    v = valeur_metachamp(ROTATION[0], FIN)
    assert v["montant"] == ROTATION[0]["montant"]
    assert v["seuil"] == ROTATION[0]["seuil"]


def test_le_metachamp_garde_les_champs_que_le_theme_lit_deja():
    v = valeur_metachamp(ROTATION[0], FIN)
    for cle in ("cle", "titre", "bandeau", "bandeau_court", "badge", "cible", "fin"):
        assert v[cle], cle
    assert v["fin"] == FIN
    assert v["badge"] == f"{ROTATION[0]['montant']} € DE REMISE"


def test_completer_retrouve_l_offre_par_sa_cle_et_garde_la_fin():
    ancien = {"cle": "vingt-des-deux-cents", "titre": "x", "fin": FIN}
    v = completer_metachamp(ancien)
    assert v["montant"] == 20 and v["seuil"] == 200
    assert v["fin"] == FIN


def test_completer_refuse_une_cle_inconnue():
    assert completer_metachamp({"cle": "inconnue", "fin": FIN}) is None


def test_completer_refuse_un_metachamp_sans_fin():
    assert completer_metachamp({"cle": ROTATION[0]["cle"]}) is None
```

- [ ] **Étape 2 : lancer les tests, ils échouent**

Run: `python3 -m pytest test_metachamp_offre.py -q`
Expected: FAIL, `ImportError: cannot import name 'completer_metachamp'`.

- [ ] **Étape 3 : écrire le code dans `offres.py`**

Ajouter, juste au-dessus de `def appliquer(` :
```python
def valeur_metachamp(offre, fin):
    """Ce que le theme lit dans offre.courante.

    Montant et seuil y sont en nombres : l'encart de la fiche calcule le prix
    au panier avec eux. Les deviner dans le texte ferait mentir le prix le jour
    ou le texte change.
    """
    return {
        "cle": offre["cle"],
        "titre": offre["titre"],
        "bandeau": offre["bandeau"],
        "bandeau_court": offre["bandeau_court"],
        "badge": f"{offre['montant']} € DE REMISE",
        "cible": offre["cible"],
        "montant": offre["montant"],
        "seuil": offre["seuil"],
        "fin": fin,
    }


def completer_metachamp(existant):
    """Le metachamp en place, complete de montant et seuil, meme date de fin.

    Sert a mettre a niveau l'offre deja posee sans toucher a sa remise : la
    date de fin reste celle que la remise porte. Cle inconnue ou fin absente :
    None, on n'invente rien.
    """
    if not existant.get("fin"):
        return None
    for offre in ROTATION:
        if offre["cle"] == existant.get("cle"):
            return valeur_metachamp(offre, existant["fin"])
    return None


def ecrire_metachamp(valeur):
    """Ecrit offre.courante sur la boutique."""
    from shopify import gql

    boutique = gql("{shop{id}}")["data"]["shop"]["id"]
    m = gql(
        "mutation($m:[MetafieldsSetInput!]!){metafieldsSet(metafields:$m)"
        "{userErrors{field message}}}",
        {"m": [{"ownerId": boutique, "namespace": "offre", "key": "courante",
                "type": "json", "value": json.dumps(valeur, ensure_ascii=False)}]},
    )["data"]["metafieldsSet"]
    if m["userErrors"]:
        raise SystemExit(f"metachamp refuse : {m['userErrors']}")
    print("  metachamp offre.courante ecrit")
```

Dans `appliquer`, remplacer le bloc `valeur = json.dumps({...}, ensure_ascii=False)` par :
```python
    valeur = valeur_metachamp(offre, fin)
```
Puis remplacer tout le bloc final, de `boutique = gql("{shop{id}}")` jusqu'à `print("  metachamp offre.courante ecrit")`, par :
```python
    ecrire_metachamp(valeur)
```

Dans le bloc `__main__`, ajouter avant le `else:` final :
```python
    elif sys.argv[1:2] == ["metachamp"]:
        from verif_offres import offre_en_base

        meta = offre_en_base()
        if meta is None:
            raise SystemExit("aucun metachamp offre.courante en place, rien a completer")
        nouveau = completer_metachamp(json.loads(meta["value"]))
        if nouveau is None:
            raise SystemExit(f"cle inconnue ou fin absente : {meta['value']}")
        print(json.dumps(nouveau, ensure_ascii=False, indent=1))
        if "--ecrire" in sys.argv:
            ecrire_metachamp(nouveau)
        else:
            print("a blanc. Relancer avec --ecrire.")
```

- [ ] **Étape 4 : lancer les tests, ils passent, et l'ancienne suite aussi**

Run: `python3 -m pytest test_metachamp_offre.py test_offres.py -q`
Expected: tout passe. `test_offres.py` contient du travail non commité d'une autre session : s'il échoue sur un test qui ne touche pas `appliquer`, noter l'échec tel quel et ne pas le corriger.

- [ ] **Étape 5 : mettre à niveau le métachamp en place**

Run: `python3 offres.py metachamp` puis, si la sortie porte `montant` et `seuil` et la même `fin` qu'avant, `python3 offres.py metachamp --ecrire`.
Expected: `metachamp offre.courante ecrit`. Puis `python3 verif_offres.py --api` reste vert (la date n'a pas bougé).

Si l'offre est déjà expirée à ce moment, ne rien écrire : la prochaine pose par `appliquer` portera les deux champs.

- [ ] **Étape 6 : commit**

```bash
grep -c '—' offres.py test_metachamp_offre.py
git add offres.py test_metachamp_offre.py
git commit -m "feat(arbre-a-chat): le metachamp de l'offre porte montant et seuil

L'encart de la fiche calcule le prix au panier avec eux. Commande metachamp
pour mettre a niveau l'offre en place sans toucher a sa remise.

Co-Authored-By: Claude Opus 5.5 (1M context) <noreply@anthropic.com>"
```

---

### Task 3 : maquettes de l'encart, validation de Raji (GATE)

**Files:**
- Create: `Niches/arbre-a-chat/maquette-offre-fiche/index.html` (source de l'artifact)

**Interfaces:**
- Produces:
  - l'URL de l'artifact validé ;
  - le choix de Raji entre les variantes de couleur ;
  - le libellé exact retenu.

  La tâche 5 code exactement ce qui est validé ici.

- [ ] **Étape 1 : charger le skill `artifact-design`**, puis relever les vrais tokens du store dans `sections/ch-fiche-produit.liquid` :
  - fond `#FDFBF7` ;
  - encre `#2B1F14` ;
  - texte secondaire `#5C4B3A` et `#8A7860` ;
  - terracotta `#B4532A` ;
  - vert « Disponible » `#2B7A3F` ;
  - polices `Young Serif` pour le prix, Inter ou la police du thème pour le texte.

- [ ] **Étape 2 : écrire la page de maquettes.** Une seule page HTML, six cadres côte à côte (desktop 520 px de colonne, mobile 390 px). Chaque cadre reproduit le haut de la fiche : titre, chapô court, ligne de prix, puis l'encart, puis le bouton « Ajouter au panier · 199,00 € ».
  1. Arbre 184 cm à 199 €, jour 1 : encart **variante A**, chiffre terracotta `#B4532A`, fond `#F6EEE4`, filet gauche terracotta.
  2. Même fiche, **variante B** : chiffre en encre `#2B1F14`, fond `#F3EFE7`, sans filet.
  3. Massif à 229 €, jour 2 : « Avec l'offre du jour : 209,00 € », « 20 € de remise dès 200 € d'achat… ».
  4. Poteau, variante 19,90 € : **aucun encart** (témoin).
  5. Poteau, variante 180 € : encart, « 170,00 € ».
  6. Mobile 390 px de la variante A, encart sous le prix, minuteur au format court.

  Texte de l'encart, mot pour mot :
  - ligne 1 : `Avec l'offre du jour : 189,00 €`
  - ligne 2 : `10 € de remise dès 120 € d'achat, appliquée automatiquement au panier`
  - ligne 3 : le minuteur, en pastilles comme `ch-minuteur`, libellé `Fin dans`, décompte animé en JS sur une date fictive à +5 h.

  Le prix produit au-dessus reste `199,00 €` en noir, **jamais barré**.

- [ ] **Étape 3 : vérifier la page.** `grep -c '—'` rend 0. Ouvrir la page en local (Playwright MCP, `browser_navigate` sur `file://`). Faire une capture à 1280 px et une à 390 px, sans débordement horizontal.

- [ ] **Étape 4 : publier l'artifact** (outil `Artifact`, `icon: "price"`). Description : « Maquettes de l'encart offre du jour sur la fiche Chateliers. »

- [ ] **Étape 5 : STOP, validation de Raji.** Lui envoyer le lien et poser par `AskUserQuestion` :
  - variante A ou B ;
  - libellé conservé ou à modifier ;
  - encart sur une formule choisie (il suit le prix de la formule) ou seulement sur le produit seul.

  **Aucune tâche suivante de la partie A ne démarre sans cette réponse.** Si Raji demande une modification, corriger la page, republier au même chemin, et reposer la question.

- [ ] **Étape 6 : commit**

```bash
git add Niches/arbre-a-chat/maquette-offre-fiche/index.html
git commit -m "design(arbre-a-chat): maquettes de l'encart offre du jour, validees par Raji

Co-Authored-By: Claude Opus 5.5 (1M context) <noreply@anthropic.com>"
```

---

### Task 4 : le harnais de l'encart

**Files:**
- Create: `verif_encart.py`
- Test: `test_verif_encart.py`

**Interfaces:**
- Consumes: `verif_gmc_prix.ouvreur()`, `charger(ouvre, url)`, `theme_rendu(html)`, `BASE` ; `verif_offres.offre_en_base()`.
- Produces:
  - `encarts(html) -> list[dict]`, chaque dict portant `cache: bool`, `seuil: int`, `montant: int`, `fin: str` et `prix: str` (centimes et texte tels que rendus) ;
  - `controles_encart(html, meta, prix_cents) -> generator[(str, bool)]` ;
  - CLI `python3 verif_encart.py <handle> [--theme <id>]`.

  Contrat HTML que la tâche 5 doit respecter :
  - racine `<div class="ch-offre-fiche" data-ch-seuil="12000" data-ch-montant="1000" data-ch-fin="..." [hidden]>` ;
  - prix dans `<strong class="ch-offre-prix">189,00 €</strong>` ;
  - fermeture balisée `<!-- /ch-offre-fiche -->`.

- [ ] **Étape 1 : écrire les tests qui échouent**

`test_verif_encart.py` :
```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Le harnais de l'encart offre du jour, sur fixtures.

L'encart dit un prix au panier. S'il se montre sous le seuil, apres l'echeance,
ou avec un montant faux, il ment : chaque test ci-dessous fixe un de ces cas.
"""
import datetime as dt
import json

from verif_encart import controles_encart, encarts


def _fin(heures):
    return (dt.datetime.now().astimezone() + dt.timedelta(hours=heures)).isoformat(timespec="seconds")


def _meta(fin, montant=10, seuil=120):
    v = {"cle": "dix-des-cent-vingt", "fin": fin, "bandeau": "10 € DE REMISE DÈS 120 € D'ACHAT"}
    if montant is not None:
        v["montant"] = montant
    if seuil is not None:
        v["seuil"] = seuil
    return {"type": "json", "value": json.dumps(v, ensure_ascii=False)}


def _encart(fin, prix="189,00 €", cache=False):
    h = " hidden" if cache else ""
    return (
        f'<div class="ch-offre-fiche" data-ch-seuil="12000" data-ch-montant="1000" '
        f'data-ch-fin="{fin}"{h}><div>Avec l\'offre du jour : '
        f'<strong class="ch-offre-prix">{prix}</strong></div></div><!-- /ch-offre-fiche -->'
    )


def test_lit_un_encart_visible_et_ses_donnees():
    fin = _fin(3)
    e = encarts("<p>x</p>" + _encart(fin))
    assert e == [{"cache": False, "seuil": 12000, "montant": 1000, "fin": fin, "prix": "189,00 €"}]


def test_lit_un_encart_cache():
    assert encarts(_encart(_fin(3), cache=True))[0]["cache"] is True


def test_prix_au_dessus_du_seuil_encart_visible_et_juste():
    fin = _fin(3)
    res = dict(controles_encart(_encart(fin) * 2, _meta(fin), 19900))
    assert all(res.values()), res


def test_un_montant_faux_est_vu():
    fin = _fin(3)
    res = dict(controles_encart(_encart(fin, prix="179,00 €"), _meta(fin), 19900))
    assert res["le prix de chaque encart visible vaut le prix moins le montant"] is False


def test_sous_le_seuil_un_encart_visible_est_une_faute():
    fin = _fin(3)
    res = dict(controles_encart(_encart(fin, prix="89,00 €"), _meta(fin), 9900))
    assert res["sous le seuil, aucun encart visible"] is False


def test_sous_le_seuil_un_encart_cache_est_permis():
    fin = _fin(3)
    res = dict(controles_encart(_encart(fin, cache=True), _meta(fin), 9900))
    assert res["sous le seuil, aucun encart visible"] is True


def test_prix_egal_au_seuil_l_encart_se_montre():
    fin = _fin(3)
    res = dict(controles_encart(_encart(fin, prix="110,00 €"), _meta(fin), 12000))
    assert res["au moins un encart visible"] is True


def test_echeance_passee_aucun_encart_meme_cache():
    fin = _fin(-1)
    res = dict(controles_encart(_encart(fin, cache=True), _meta(fin), 19900))
    assert res["echeance passee, aucun encart rendu"] is False


def test_metachamp_ancien_format_aucun_encart():
    # Review Focus 3 : rotation relancee par un script sans montant ni seuil.
    fin = _fin(3)
    res = dict(controles_encart(_encart(fin), _meta(fin, montant=None, seuil=None), 19900))
    assert res["metachamp sans montant ou seuil, aucun encart rendu"] is False
    res = dict(controles_encart("<p>rien</p>", _meta(fin, montant=None, seuil=None), 19900))
    assert res["metachamp sans montant ou seuil, aucun encart rendu"] is True


def test_metachamp_absent_aucun_encart():
    res = dict(controles_encart("<p>rien</p>", None, 19900))
    assert res == {"metachamp absent, aucun encart rendu": True}


def test_la_date_de_l_encart_est_celle_du_metachamp():
    fin, autre = _fin(3), _fin(5)
    res = dict(controles_encart(_encart(autre), _meta(fin), 19900))
    assert res["la date de chaque encart est celle du metachamp"] is False
```

- [ ] **Étape 2 : lancer, ils échouent**

Run: `python3 -m pytest test_verif_encart.py -q`
Expected: FAIL, `ModuleNotFoundError: No module named 'verif_encart'`.

- [ ] **Étape 3 : écrire `verif_encart.py`**

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Harnais de l'encart offre du jour sur la fiche.

L'encart dit le prix au panier quand le produit seul atteint le seuil. Il ment
s'il se montre sous le seuil, apres l'echeance, avec un montant faux, ou si le
metachamp ne porte pas de quoi le calculer.

Apercu : le porte-cookies pose le cookie sur la racine avec ?preview_theme_id=,
puis la fiche est lue avec le meme porte-cookies et doit declarer cet id dans
Shopify.theme, sinon on lit le theme en ligne sans le savoir.

Usage : python3 verif_encart.py arbre-a-chat-184-cm-7-poteaux-sisal-2-condos-hamac
        python3 verif_encart.py <handle> --theme 200899985791
"""
import datetime as dt
import json
import re
import sys

sys.path.insert(0, ".")

RACINE_ENCART = re.compile(
    r'<div class="ch-offre-fiche"([^>]*)>(.*?)<!-- /ch-offre-fiche -->', re.S
)


def _attr(attrs, nom):
    m = re.search(rf'{nom}="([^"]*)"', attrs)
    return m.group(1) if m else None


def encarts(html):
    out = []
    for m in RACINE_ENCART.finditer(html):
        attrs, corps = m.group(1), m.group(2)
        prix = re.search(r'class="ch-offre-prix"[^>]*>([^<]*)<', corps)
        out.append({
            "cache": bool(re.search(r"\bhidden\b", attrs)),
            "seuil": int(_attr(attrs, "data-ch-seuil") or 0),
            "montant": int(_attr(attrs, "data-ch-montant") or 0),
            "fin": _attr(attrs, "data-ch-fin"),
            "prix": prix.group(1).strip() if prix else None,
        })
    return out


def euros(cents):
    return f"{cents / 100:.2f}".replace(".", ",") + " €"


def controles_encart(html, meta, prix_cents):
    rendus = encarts(html)
    visibles = [e for e in rendus if not e["cache"]]
    if meta is None:
        yield "metachamp absent, aucun encart rendu", not rendus
        return
    val = json.loads(meta["value"])
    if val.get("montant") is None or val.get("seuil") is None:
        yield "metachamp sans montant ou seuil, aucun encart rendu", not rendus
        return
    fin = dt.datetime.fromisoformat(val["fin"])
    if fin <= dt.datetime.now(fin.tzinfo):
        yield "echeance passee, aucun encart rendu", not rendus
        return
    seuil, montant = int(val["seuil"]) * 100, int(val["montant"]) * 100
    yield "la date de chaque encart est celle du metachamp", all(
        (e["fin"] or "")[:16] == val["fin"][:16] for e in rendus
    )
    yield "seuil et montant de chaque encart sont ceux du metachamp", all(
        e["seuil"] == seuil and e["montant"] == montant for e in rendus
    )
    if prix_cents >= seuil:
        yield "au moins un encart visible", len(visibles) >= 1
        yield "le prix de chaque encart visible vaut le prix moins le montant", all(
            e["prix"] == euros(prix_cents - montant) for e in visibles
        )
    else:
        yield "sous le seuil, aucun encart visible", not visibles


def prix_premiere_variante_dispo(ouvre, base, handle):
    from verif_gmc_prix import charger

    p = json.loads(charger(ouvre, f"{base}/products/{handle}.js"))
    dispo = [v for v in p["variants"] if v["available"]] or p["variants"]
    return int(dispo[0]["price"])


def main(argv):
    from verif_gmc_prix import BASE, charger, ouvreur, theme_rendu
    from verif_offres import offre_en_base

    if not argv:
        print(__doc__)
        return 2
    handle = argv[0]
    ouvre = ouvreur()
    if "--theme" in argv:
        cible = argv[argv.index("--theme") + 1]
        charger(ouvre, f"{BASE}/?preview_theme_id={cible}")
    else:
        from shopify import gql

        cible = gql("{themes(first:1,roles:[MAIN]){nodes{id}}}")["data"]["themes"]["nodes"][0]["id"].rsplit("/", 1)[-1]
    html = charger(ouvre, f"{BASE}/products/{handle}")
    if len(html) < 20000:
        print(f"ARRET : {len(html)} octets, page de verification ou throttle, rien a conclure")
        return 1
    if theme_rendu(html) != cible:
        print(f"ARRET : la page rend le theme {theme_rendu(html)}, pas {cible}")
        return 1
    prix = prix_premiere_variante_dispo(ouvre, BASE, handle)
    print(f"{handle} : theme {cible}, prix {euros(prix)}")
    ko = 0
    for nom, ok in controles_encart(html, offre_en_base(), prix):
        print(f"  {'OK ' if ok else 'KO '} {nom}")
        ko += 0 if ok else 1
    print("tout vert" if ko == 0 else f"{ko} controles en echec")
    return 1 if ko else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
```

- [ ] **Étape 4 : lancer les tests, ils passent**

Run: `python3 -m pytest test_verif_encart.py -q`
Expected: 11 passed.

- [ ] **Étape 5 : témoin sur le site en ligne, avant toute pose**

Run: `python3 verif_encart.py arbre-a-chat-184-cm-7-poteaux-sisal-2-condos-hamac`
Expected, si l'offre est en cours : KO sur « au moins un encart visible ». C'est le témoin négatif : le harnais voit bien qu'il n'y a pas encore d'encart. S'il rend vert, le harnais ne contrôle rien, ARRÊT.

- [ ] **Étape 6 : commit**

```bash
grep -c '—' verif_encart.py test_verif_encart.py
git add verif_encart.py test_verif_encart.py
git commit -m "test(arbre-a-chat): harnais de l'encart offre du jour sur la fiche

Co-Authored-By: Claude Opus 5.5 (1M context) <noreply@anthropic.com>"
```

---

### Task 5 : l'encart dans le thème dupliqué

**Prérequis :** tâche 3 validée par Raji. Les couleurs ci-dessous sont celles de la variante A. Si Raji a choisi B, remplacer `#F6EEE4` par `#F3EFE7`, retirer `border-left`, et passer la couleur de `.ch-offre-prix` à `#2B1F14`. Si Raji veut l'encart sur le produit seul uniquement, appliquer la variante de JS donnée à l'étape 4.

**Files:**
- Create (thème): `snippets/ch-offre-fiche.liquid`, `snippets/ch-offre-fiche-js.liquid`
- Create: `poser_offre_fiche.py`
- Modify (tirés du thème, puis patchés): `sections/ch-fiche-produit.liquid`, `sections/ch-fiche.liquid`

**Interfaces:**
- Consumes: le métachamp à `montant` et `seuil` (tâche 2), le contrat HTML de la tâche 4, `window.chBaseCents` et `window.chSetBase` définis par les deux sections.
- Produces: `window.chOffreFiche.maj()`, appelée par le test navigateur.

- [ ] **Étape 1 : dupliquer MAIN**

Run: `python3 dupliquer_theme.py "Offre fiche 2026-10-02"`
Expected: `copie complete : <id>`. Puis `export CH_THEME=<id>`.

- [ ] **Étape 2 : tirer les deux sections dans le dossier local**

```bash
python3 tirer_theme.py $CH_THEME sections/ch-fiche-produit.liquid sections/ch-fiche.liquid
cp .theme/$CH_THEME/sections__ch-fiche-produit.liquid sections/ch-fiche-produit.liquid
cp .theme/$CH_THEME/sections__ch-fiche.liquid sections/ch-fiche.liquid
git diff --stat -- sections/
```
Expected: le diff montre l'écart entre l'ancien local et le thème réel. On travaille désormais sur la version réelle.

- [ ] **Étape 3 : écrire `snippets/ch-offre-fiche.liquid`**

```liquid
{% comment %}
  CHATELIERS - l'encart offre du jour sur la fiche.

  Il dit le prix au panier quand ce que le bouton ajoute atteint le seuil de
  l'offre en cours. Il ne barre JAMAIS le prix : l'offre revient tous les trois
  jours, et un barre a chaque passage ferait du prix remise la reference des
  30 jours (code de la consommation, art. L112-1-1).

  Rendu serveur seulement si : offre presente avec montant, seuil et fin, fin
  future, produit dans la cible, produit disponible, et au moins une variante
  au-dessus du seuil. Il sort cache (hidden) quand la variante choisie est sous
  le seuil, pour que le JS puisse le montrer si le client choisit une variante
  plus chere. Pas de display en style sur la racine : un display en ligne
  l'emporterait sur hidden.

  Parametres : product, variant
{% endcomment %}
{%- assign ch_offre = shop.metafields.offre.courante.value -%}
{%- assign ch_fin = ch_offre.fin -%}
{%- assign ch_fin_ts = ch_fin | date: '%s' | plus: 0 -%}
{%- assign ch_now_ts = 'now' | date: '%s' | plus: 0 -%}
{%- if ch_offre != blank and ch_fin != blank and ch_offre.montant != blank and ch_offre.seuil != blank and ch_fin_ts > ch_now_ts and product.available -%}
  {%- assign ch_seuil = ch_offre.seuil | times: 100 -%}
  {%- assign ch_montant = ch_offre.montant | times: 100 -%}
  {%- assign ch_vise = false -%}
  {%- if ch_offre.cible == 'tout' -%}
    {%- assign ch_vise = true -%}
  {%- else -%}
    {%- for ch_c in product.collections -%}
      {%- if ch_c.handle == ch_offre.cible -%}{%- assign ch_vise = true -%}{%- endif -%}
    {%- endfor -%}
  {%- endif -%}
  {%- if ch_vise and product.price_max >= ch_seuil -%}
    {%- assign ch_apres = variant.price | minus: ch_montant -%}
<div class="ch-offre-fiche" data-ch-seuil="{{ ch_seuil }}" data-ch-montant="{{ ch_montant }}" data-ch-fin="{{ ch_fin }}"{% if variant.price < ch_seuil %} hidden{% endif %}>
  <div style="display: flex; flex-direction: column; gap: 6px; background: #F6EEE4; border-left: 3px solid #B4532A; border-radius: 10px; padding: 12px 14px; margin-top: 4px;">
    <div style="font-size: 15px; color: #2B1F14;">Avec l'offre du jour : <strong class="ch-offre-prix" style="font-family: 'Young Serif', Georgia, serif; font-weight: 400; font-size: 19px; color: #B4532A;">{{ ch_apres | money_without_currency }} €</strong></div>
    <div style="font-size: 13px; line-height: 1.45; color: #5C4B3A;">{{ ch_offre.montant }} € de remise dès {{ ch_offre.seuil }} € d'achat, appliquée automatiquement au panier</div>
    {%- render 'ch-minuteur', libelle: 'Fin dans', libelle_court: 'Fin dans' -%}
  </div>
</div><!-- /ch-offre-fiche -->
  {%- endif -%}
{%- endif -%}
```

- [ ] **Étape 4 : écrire `snippets/ch-offre-fiche-js.liquid`**

Rendu **une seule fois** par section, après le `<script>` qui définit `window.chSetBase`.
```liquid
{% comment %}
  CHATELIERS - le JS de l'encart offre du jour. Rendu une fois par section,
  APRES le script qui definit window.chSetBase.

  Le prix suit window.chBaseCents, c'est-a-dire ce que le bouton principal
  ajoute : le produit seul, ou la formule choisie. Le bump herbe a chat n'y
  entre pas. L'encart se cache aussi quand l'echeance passe, page ouverte ou
  servie depuis le cache : la garde Liquid ne joue qu'au rendu.
{% endcomment %}
<script>
(function(){
  var encarts = document.querySelectorAll('.ch-offre-fiche');
  if (!encarts.length) return;
  function fmt(c){ return (c / 100).toFixed(2).replace('.', ',') + ' €'; }
  function maj(){
    var base = window.chBaseCents || 0;
    encarts.forEach(function(e){
      var seuil = parseInt(e.getAttribute('data-ch-seuil'), 10);
      var montant = parseInt(e.getAttribute('data-ch-montant'), 10);
      var fin = Date.parse(e.getAttribute('data-ch-fin'));
      var vivant = !isNaN(fin) && fin > Date.now() && base >= seuil;
      e.hidden = !vivant;
      if (vivant) { e.querySelector('.ch-offre-prix').textContent = fmt(base - montant); }
    });
  }
  var avant = window.chSetBase;
  window.chSetBase = function(c){ if (avant) { avant(c); } else { window.chBaseCents = c; } maj(); };
  window.chOffreFiche = { maj: maj };
  maj();
  setInterval(maj, 15000);
})();
</script>
```

Variante « produit seul uniquement » (seulement si Raji l'a choisie à la tâche 3) :
- ajouter `data-ch-seul="{{ variant.price }}"` sur la racine de l'encart dans `ch-offre-fiche.liquid` ;
- dans `maj()`, remplacer `base >= seuil` par `base >= seuil && base === parseInt(e.getAttribute('data-ch-seul'), 10)`.

- [ ] **Étape 5 : écrire `poser_offre_fiche.py`**

Avant d'écrire, ouvrir les deux sections locales et vérifier que chaque motif ci-dessous y figure **mot pour mot** (`grep -c`). Les motifs ont été relevés sur MAIN le 02/10. S'ils ont bougé, reprendre le motif exact du fichier tiré.

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Pose l'encart offre du jour sous le prix des deux fiches, et son JS.

Fiches generiques (ch-fiche-produit) et Massif (ch-fiche), desktop et mobile.
Le JS est rendu une fois par section, juste apres le script qui definit
window.chSetBase, qu'il enveloppe.

Idempotent, et refuse d'ecrire si un motif attendu a change.

Usage : python3 poser_offre_fiche.py [--dry-run]
"""
import io
import sys

FP = "sections/ch-fiche-produit.liquid"
FM = "sections/ch-fiche.liquid"
APPEL = "{%- render 'ch-offre-fiche', product: product, variant: variant -%}\n"
APPEL_M = ("{%- render 'ch-offre-fiche', product: product, "
           "variant: product.selected_or_first_available_variant -%}\n")
JS = "{%- render 'ch-offre-fiche-js' -%}\n"

# (fichier, motif, remplacement, occurrences attendues du motif)
REMPLACEMENTS = [
    (
        FP,
        "<span style=\"font-size: 13px; color: #2B7A3F; font-weight: 600;\">· Disponible, livraison offerte en France</span>"
        "{%- else -%}<span style=\"font-size: 13px; color: #8A7860; font-weight: 600;\">· Indisponible pour le moment</span>{%- endif -%}\n"
        "      </div>\n",
        "<span style=\"font-size: 13px; color: #2B7A3F; font-weight: 600;\">· Disponible, livraison offerte en France</span>"
        "{%- else -%}<span style=\"font-size: 13px; color: #8A7860; font-weight: 600;\">· Indisponible pour le moment</span>{%- endif -%}\n"
        "      </div>\n      " + APPEL,
        1,
    ),
    (
        FP,
        "<span style=\"font-size: 12.5px; color: #2B7A3F; font-weight: 600;\">· Disponible, livraison offerte</span>"
        "{%- else -%}<span style=\"font-size: 12.5px; color: #8A7860; font-weight: 600;\">· Indisponible pour le moment</span>{%- endif -%}\n"
        "    </div>\n",
        "<span style=\"font-size: 12.5px; color: #2B7A3F; font-weight: 600;\">· Disponible, livraison offerte</span>"
        "{%- else -%}<span style=\"font-size: 12.5px; color: #8A7860; font-weight: 600;\">· Indisponible pour le moment</span>{%- endif -%}\n"
        "    </div>\n    " + APPEL,
        1,
    ),
    (
        FP,
        "})();\n</script>\n\n{%- render 'ch-avis', product: product -%}",
        "})();\n</script>\n" + JS + "\n{%- render 'ch-avis', product: product -%}",
        1,
    ),
]

# ch-fiche (Massif) : la ligne de prix desktop et mobile se ferme sur la mention
# de livraison. Le script qui definit window.chSetBase se termine sur le
# commentaire du bump, juste avant le schema. Motifs releves sur MAIN le 02/10,
# chacun present une seule fois.
REMPLACEMENTS_MASSIF = [
    (
        FM,
        "{% endif %}, livraison offerte en France</span>\n          \n        </div>\n",
        "{% endif %}, livraison offerte en France</span>\n          \n        </div>\n        " + APPEL_M,
        1,
    ),
    (
        FM,
        "{% endif %}, livraison offerte</span>\n        </div>\n",
        "{% endif %}, livraison offerte</span>\n        </div>\n        " + APPEL_M,
        1,
    ),
    (
        FM,
        "quand le bump etait coche.\n</script>\n\n{% schema %}",
        "quand le bump etait coche.\n</script>\n" + JS + "\n{% schema %}",
        1,
    ),
]


def poser(sec=False):
    textes, absents = {}, []
    for chemin, motif, remplacement, attendu in REMPLACEMENTS + REMPLACEMENTS_MASSIF:
        texte = textes.get(chemin) or io.open(chemin, encoding="utf-8").read()
        if remplacement in texte:
            print(f"  deja  {chemin}")
            textes[chemin] = texte
            continue
        n = texte.count(motif)
        if n != attendu:
            absents.append((chemin, n, motif))
            continue
        textes[chemin] = texte.replace(motif, remplacement, 1)
        print(f"  pose  {chemin}")
    if absents:
        for chemin, n, motif in absents:
            print(f"MOTIF trouve {n} fois (1 attendu) dans {chemin} : {motif[:90]!r}")
        raise SystemExit(f"{len(absents)} motifs non conformes, rien n'est ecrit.")
    if sec:
        print(f"a blanc : {len(textes)} fichiers seraient ecrits")
        return textes
    for chemin, texte in textes.items():
        io.open(chemin, "w", encoding="utf-8").write(texte)
        print(f"ecrit {chemin}")
    return textes


if __name__ == "__main__":
    poser(sec="--dry-run" in sys.argv)
```

Les six motifs ont été comptés sur les fichiers de MAIN le 02/10 : une occurrence chacun. Si le thème a bougé depuis, le script refuse d'écrire et nomme le motif fautif. Il faut alors reprendre le texte exact dans le fichier tiré, jamais forcer.

- [ ] **Étape 6 : à blanc, puis pose**

Run: `python3 poser_offre_fiche.py --dry-run`
Expected: `pose` sur chaque entrée, puis « a blanc : 2 fichiers seraient ecrits ». Ensuite `python3 poser_offre_fiche.py`, et le relancer : chaque ligne doit dire `deja` (idempotence).

- [ ] **Étape 7 : pousser sur le thème dupliqué**

Les deux snippets des étapes 3 et 4 sont écrits dans `build-theme/snippets/` (le dossier existe déjà).
```bash
python3 pousser_sections.py --theme $CH_THEME --creer snippets/ch-offre-fiche.liquid snippets/ch-offre-fiche-js.liquid
python3 pousser_sections.py --theme $CH_THEME sections/ch-fiche-produit.liquid sections/ch-fiche.liquid
```
Expected: `pousses sur gid://shopify/OnlineStoreTheme/<id>` deux fois. Les snippets passent avant les sections, sinon les sections appellent un snippet absent.

- [ ] **Étape 8 : harnais sur l'aperçu, trois fiches et un témoin**

```bash
python3 verif_encart.py arbre-a-chat-184-cm-7-poteaux-sisal-2-condos-hamac --theme $CH_THEME
python3 verif_encart.py le-massif --theme $CH_THEME
python3 verif_encart.py arbre-a-chat-nid-ferme-entree-de-gamme --theme $CH_THEME
python3 verif_offres.py --api
```
Expected, jour 1 (10 € dès 120 €) :
- arbre 184 cm et Massif : tout vert, encart visible ;
- nid fermé à 99 € : vert sur « sous le seuil, aucun encart visible » (témoin négatif) ;
- `--api` : vert.

Un autre jour, adapter les attentes à l'offre en cours (jour 2 : seuls Massif et sol-plafond 256 au-dessus ; jour 3 : aucun). Si la page ne change pas, repousser le même fichier une fois.

- [ ] **Étape 9 : tests navigateur, Review Focus 1 et 2**

Avec Playwright MCP, profil neuf. D'abord `browser_navigate` sur `https://chateliers.com/?preview_theme_id=<CH_THEME>`, puis sur la fiche `poteau-sisal-de-rechange`. Lire `Shopify.theme.id` par `browser_evaluate` : il doit égaler `CH_THEME`.

Puis, par `browser_evaluate` :
```js
() => {
  const e = document.querySelector('.ch-offre-fiche');
  if (!e) return 'aucun encart rendu';
  const seuil = +e.dataset.chSeuil, montant = +e.dataset.chMontant;
  const out = {};
  window.chSetBase(1990);   out.court = e.hidden;
  window.chSetBase(18000);  out.long = e.hidden;
  out.prixLong = e.querySelector('.ch-offre-prix').textContent;
  window.chSetBase(1990);   out.retour = e.hidden;
  window.chSetBase(18000);
  e.setAttribute('data-ch-fin', new Date(Date.now() - 60000).toISOString());
  window.chOffreFiche.maj(); out.expire = e.hidden;
  return {seuil, montant, ...out};
}
```
Expected, jour 1 : `court: true`, `long: false`, `prixLong: "170,00 €"`, `retour: true`, `expire: true`.

Captures à 1280 px et 390 px de l'arbre 184 cm, comparées à la maquette validée. Écart visible : corriger avant d'aller plus loin.

- [ ] **Étape 10 : vrai panier, le total égale l'encart**

Run, en reprenant `storefront()` de `verif_panier_storefront.py` (jeton `SHOPIFY_STOREFRONT_TOKEN`) :
```bash
set -a; source ~/.shopify-ecombrain.env; set +a
python3 - <<'EOF'
import sys; sys.path.insert(0, ".")
from verif_panier_storefront import storefront
q = """mutation($l:[CartLineInput!]!){cartCreate(input:{lines:$l}){cart{
  cost{subtotalAmount{amount} totalAmount{amount}}
  discountAllocations{discountedAmount{amount}}}userErrors{message}}}"""
p = storefront('{product(handle:"arbre-a-chat-184-cm-7-poteaux-sisal-2-condos-hamac"){variants(first:1){nodes{id}}}}')
vid = p["data"]["product"]["variants"]["nodes"][0]["id"]
r = storefront(q, {"l": [{"merchandiseId": vid, "quantity": 1}]})
print(r["data"]["cartCreate"])
EOF
```
Expected: `totalAmount` = `189.0` (jour 1), le même montant que l'encart.

- [ ] **Étape 11 : commit**

```bash
grep -c '—' snippets/ch-offre-fiche.liquid snippets/ch-offre-fiche-js.liquid poser_offre_fiche.py sections/ch-fiche-produit.liquid sections/ch-fiche.liquid
git add snippets/ch-offre-fiche.liquid snippets/ch-offre-fiche-js.liquid poser_offre_fiche.py sections/ch-fiche-produit.liquid sections/ch-fiche.liquid
git commit -m "feat(arbre-a-chat): encart offre du jour sous le prix des fiches, theme duplique

Prix au panier, jamais barre : l'offre revient tous les trois jours. Le JS
suit chBaseCents et retire l'encart a l'echeance.

Co-Authored-By: Claude Opus 5.5 (1M context) <noreply@anthropic.com>"
```

---

### Task 6 : le code du mois

**Files:**
- Create: `code_relance.py`
- Test: `test_code_relance.py`

**Interfaces:**
- Consumes: `plancher.catalogue()` qui rend `{handle: {"prix", "cout", "plafond"}}`.
- Produces:
  - `nom_code(annee, mois) -> str` ;
  - `titre(annee, mois) -> str` ;
  - `fin_code(annee, mois) -> str` (ISO avec décalage de Paris) ;
  - `exclus(cat) -> list[str]` ;
  - `payload(annee, mois, debut, eligibles=None) -> dict` ;
  - CLI `python3 code_relance.py --mois AAAA-MM [--ecrire]`.

- [ ] **Étape 1 : vérifier le schéma de `DiscountCodeBasicInput`**

```bash
echo '{ __type(name:"DiscountCodeBasicInput"){ inputFields{ name } } }' | python3 shopify.py - | grep '"name"'
```
Expected: la liste contient `context` (API récente) ou `customerSelection` (ancienne). Le code ci-dessous utilise `context`. Si seul `customerSelection` existe, remplacer `"context": {"all": "ALL"}` par `"customerSelection": {"all": True}` à l'étape 3, et adapter le test `test_le_code_vaut_pour_tous_les_clients`.

- [ ] **Étape 2 : écrire les tests qui échouent**

`test_code_relance.py` :
```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Le code de relance du mois : 10 %, une fois par client, non cumulable.

La date de fin est vraie et l'email la cite : une heure fausse au changement
d'heure serait une echeance mensongere.
"""
from code_relance import exclus, fin_code, nom_code, payload, titre


def test_le_nom_porte_le_mois_en_clair():
    assert nom_code(2026, 10) == "OCTOBRE10"


def test_le_nom_n_a_pas_d_accent():
    assert nom_code(2027, 2) == "FEVRIER10"
    assert nom_code(2027, 8) == "AOUT10"
    assert nom_code(2026, 12) == "DECEMBRE10"


def test_le_titre_admin_est_date():
    assert titre(2026, 10) == "CH-RELANCE-2026-10"


def test_la_fin_est_le_7_du_mois_suivant_en_heure_d_hiver():
    assert fin_code(2026, 10) == "2026-11-07T23:59:00+01:00"


def test_la_fin_est_le_7_du_mois_suivant_en_heure_d_ete():
    assert fin_code(2026, 3) == "2026-04-07T23:59:00+02:00"


def test_decembre_passe_a_janvier_suivant():
    assert fin_code(2026, 12) == "2027-01-07T23:59:00+01:00"


CAT = {
    "large": {"prix": 225.0, "cout": 100.0},    # x2,25 : garde
    "juste": {"prix": 222.3, "cout": 100.0},    # x2,223 : garde, 10 % laisse x2,0007
    "court": {"prix": 222.0, "cout": 100.0},    # x2,22 : 10 % ferait x1,998
    "sans-cout": {"prix": 50.0, "cout": None},  # cout non releve : hors perimetre
}


def test_exclut_ce_qui_passerait_sous_le_plancher_et_ce_qui_n_a_pas_de_cout():
    assert exclus(CAT) == ["court", "sans-cout"]


def test_le_code_est_de_10_pour_cent_une_fois_par_client():
    p = payload(2026, 10, "2026-10-02T20:00:00+02:00")
    assert p["code"] == "OCTOBRE10"
    assert p["customerGets"]["value"] == {"percentage": 0.1}
    assert p["appliesOncePerCustomer"] is True
    assert p["endsAt"] == "2026-11-07T23:59:00+01:00"


def test_le_code_ne_se_cumule_ni_avec_l_offre_ni_avec_les_familles():
    c = payload(2026, 10, "2026-10-02T20:00:00+02:00")["combinesWith"]
    assert c["orderDiscounts"] is False
    assert c["productDiscounts"] is False


def test_le_code_vaut_pour_tous_les_clients():
    assert payload(2026, 10, "x")["context"] == {"all": "ALL"}


def test_sans_exclus_le_code_vaut_sur_tout():
    assert payload(2026, 10, "x")["customerGets"]["items"] == {"all": True}


def test_avec_exclus_le_code_ne_vise_que_les_eligibles():
    p = payload(2026, 10, "x", eligibles=["gid://shopify/Product/1"])
    assert p["customerGets"]["items"] == {"products": {"productsToAdd": ["gid://shopify/Product/1"]}}
```

- [ ] **Étape 3 : lancer, ils échouent**

Run: `python3 -m pytest test_code_relance.py -q`
Expected: FAIL, `ModuleNotFoundError: No module named 'code_relance'`.

- [ ] **Étape 4 : écrire `code_relance.py`**

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Le code de relance panier abandonne du mois : 10 %, une fois par client.

Un code commun par mois, avec une vraie date de fin : le 7 du mois suivant a
23 h 59, heure de Paris. La semaine de chevauchement garantit qu'un email parti
le dernier jour du mois ne porte jamais un code deja mort. L'email 2 cite cette
date : elle doit etre exacte au changement d'heure pres.

Non cumulable : avec l'offre du jour (10 EUR des 120 EUR), un panier de 120 EUR
tomberait a x1,86, sous le plancher x2. Les produits que 10 % suffiraient a
faire passer sous x2 sont exclus, ainsi que ceux dont le cout n'est pas releve.

Usage : python3 code_relance.py --mois 2026-10            a blanc
        python3 code_relance.py --mois 2026-10 --ecrire   cree le code
"""
import datetime as dt
import sys
from zoneinfo import ZoneInfo

sys.path.insert(0, ".")

PLANCHER = 2.0
REMISE = 0.10
PARIS = ZoneInfo("Europe/Paris")
MOIS = ["JANVIER", "FEVRIER", "MARS", "AVRIL", "MAI", "JUIN", "JUILLET",
        "AOUT", "SEPTEMBRE", "OCTOBRE", "NOVEMBRE", "DECEMBRE"]


def nom_code(annee, mois):
    return f"{MOIS[mois - 1]}10"


def titre(annee, mois):
    return f"CH-RELANCE-{annee}-{mois:02d}"


def fin_code(annee, mois):
    """Le 7 du mois suivant a 23 h 59, avec le decalage de Paris a cette date."""
    a, m = (annee + 1, 1) if mois == 12 else (annee, mois + 1)
    return dt.datetime(a, m, 7, 23, 59, 0, tzinfo=PARIS).isoformat()


def exclus(cat):
    """Les handles que 10 % ferait passer sous x2, ou sans cout releve."""
    minimum = PLANCHER / (1 - REMISE)
    return sorted(
        h for h, d in cat.items()
        if not d.get("cout") or d["prix"] / d["cout"] < minimum
    )


def payload(annee, mois, debut, eligibles=None):
    items = {"all": True} if eligibles is None else {"products": {"productsToAdd": eligibles}}
    return {
        "title": titre(annee, mois),
        "code": nom_code(annee, mois),
        "startsAt": debut,
        "endsAt": fin_code(annee, mois),
        "context": {"all": "ALL"},
        "customerGets": {"value": {"percentage": REMISE}, "items": items},
        "appliesOncePerCustomer": True,
        "combinesWith": {"orderDiscounts": False, "productDiscounts": False, "shippingDiscounts": True},
    }


def existant(code):
    from shopify import gql

    r = gql("query($c:String!){codeDiscountNodeByCode(code:$c){id codeDiscount{"
            "... on DiscountCodeBasic{title status endsAt}}}}", {"c": code})
    return (r.get("data") or {}).get("codeDiscountNodeByCode")


def ids_actifs():
    from shopify import gql

    r = gql('{products(first:100,query:"status:active"){nodes{id handle}}}')
    return {n["handle"]: n["id"] for n in r["data"]["products"]["nodes"]}


def creer(annee, mois, sec=True):
    from plancher import catalogue
    from shopify import gql

    code = nom_code(annee, mois)
    deja = existant(code)
    if deja:
        print(f"{code} existe deja : {deja['codeDiscount']}")
        return deja
    cat = catalogue()
    hors = exclus(cat)
    eligibles = None
    if hors:
        ids = ids_actifs()
        eligibles = [ids[h] for h in cat if h not in hors and h in ids]
    p = payload(annee, mois, dt.datetime.now(PARIS).isoformat(timespec="seconds"), eligibles)
    print(f"code      : {code}")
    print(f"fin       : {p['endsAt']}")
    print(f"exclus    : {hors or 'aucun'}")
    if sec:
        print("\na blanc. Relancer avec --ecrire pour creer le code.")
        return p
    r = gql(
        "mutation($d:DiscountCodeBasicInput!){discountCodeBasicCreate(basicCodeDiscount:$d)"
        "{codeDiscountNode{id}userErrors{field message}}}",
        {"d": p},
    )
    noeud = (r.get("data") or {}).get("discountCodeBasicCreate") or {}
    if r.get("errors") or noeud.get("userErrors"):
        raise SystemExit(f"creation refusee : {r.get('errors') or noeud.get('userErrors')}")
    print(f"cree {code} : {noeud['codeDiscountNode']['id']}")
    return p


if __name__ == "__main__":
    if "--mois" not in sys.argv:
        raise SystemExit(__doc__)
    a, m = (int(x) for x in sys.argv[sys.argv.index("--mois") + 1].split("-"))
    creer(a, m, sec="--ecrire" not in sys.argv)
```

- [ ] **Étape 5 : lancer les tests, ils passent**

Run: `python3 -m pytest test_code_relance.py -q`
Expected: 12 passed.

- [ ] **Étape 6 : à blanc sur la boutique**

Run: `python3 code_relance.py --mois 2026-10`
Expected : `OCTOBRE10`, fin `2026-11-07T23:59:00+01:00`, et la liste des exclus. **Si des produits sont exclus, les donner à Raji** avec leur multiplicateur (`python3 plancher.py`) avant de créer. Un exclu signifie que le code ne marchera pas sur ce produit.

- [ ] **Étape 7 : créer le code, puis relancer (idempotence)**

Run: `python3 code_relance.py --mois 2026-10 --ecrire`, puis la même commande une seconde fois.
Expected: `cree OCTOBRE10 : gid://...`, puis `OCTOBRE10 existe deja`.

- [ ] **Étape 8 : commit**

```bash
grep -c '—' code_relance.py test_code_relance.py
git add code_relance.py test_code_relance.py
git commit -m "feat(arbre-a-chat): code de relance du mois, OCTOBRE10 cree

10 %, une fois par client, non cumulable (plancher x2), fin reelle le 7 du
mois suivant a 23 h 59 heure de Paris.

Co-Authored-By: Claude Opus 5.5 (1M context) <noreply@anthropic.com>"
```

---

### Task 7 : le code sur de vrais paniers

**Files:**
- Create: `verif_relance_panier.py`
- Test: `test_verif_relance_panier.py`

**Interfaces:**
- Consumes:
  - `verif_panier_storefront.storefront(query, variables)` ;
  - `plancher.catalogue()` ;
  - le code `OCTOBRE10` (tâche 6).
- Produces: `lire_panier(cart: dict) -> dict` qui rend `sous_total`, `total`, `code_applique: bool` et `remises: list[str]`, plus la CLI `python3 verif_relance_panier.py OCTOBRE10`.

- [ ] **Étape 1 : écrire les tests qui échouent**

`test_verif_relance_panier.py` :
```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""La lecture d'un panier Storefront : qui a gagne, le code ou l'offre."""
from verif_relance_panier import lire_panier

PANIER_CODE = {
    "cost": {"subtotalAmount": {"amount": "199.0"}, "totalAmount": {"amount": "179.1"}},
    "discountCodes": [{"code": "OCTOBRE10", "applicable": True}],
    "discountAllocations": [{"discountedAmount": {"amount": "19.9"}, "code": "OCTOBRE10"}],
}
PANIER_OFFRE = {
    "cost": {"subtotalAmount": {"amount": "199.0"}, "totalAmount": {"amount": "189.0"}},
    "discountCodes": [{"code": "OCTOBRE10", "applicable": False}],
    "discountAllocations": [{"discountedAmount": {"amount": "10.0"}, "title": "CH-OFFRE-dix-des-cent-vingt"}],
}


def test_le_code_applique_se_lit():
    p = lire_panier(PANIER_CODE)
    assert p == {"sous_total": 199.0, "total": 179.1, "code_applique": True, "remises": ["OCTOBRE10"]}


def test_le_code_refuse_se_lit_et_l_offre_reste():
    p = lire_panier(PANIER_OFFRE)
    assert p["code_applique"] is False
    assert p["remises"] == ["CH-OFFRE-dix-des-cent-vingt"]
    assert p["total"] == 189.0
```

- [ ] **Étape 2 : lancer, ils échouent**

Run: `python3 -m pytest test_verif_relance_panier.py -q`
Expected: FAIL, `ModuleNotFoundError`.

- [ ] **Étape 3 : écrire `verif_relance_panier.py`**

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Le code de relance sur de vrais paniers Storefront.

Seul le moteur de prix de Shopify fait foi : le schema dit ce qui est declare,
pas ce qui est applique. Trois paniers, chacun lu tel que Shopify le calcule :
  1. le produit seul sous le seuil de l'offre : le code doit s'appliquer ;
  2. un panier qui declenche l'offre du jour : une seule remise doit gagner ;
  3. un arbre et le griffoir vertical que CH-REMISE-ARBRES remise de 50 % : idem.
Dans chaque cas, la marge du panier reste au-dessus de x2.

Usage : set -a; source ~/.shopify-ecombrain.env; set +a
        python3 verif_relance_panier.py OCTOBRE10
"""
import sys

sys.path.insert(0, ".")

PLANCHER = 2.0

PANIERS = {
    "produit seul sous le seuil": [("arbre-a-chat-nid-ferme-entree-de-gamme", 1)],
    # Le Massif (229 EUR) passe les seuils des jours 1 et 2. Le jour 3 (300 EUR)
    # aucun panier d'un article ne declenche : lancer ce harnais un jour 1 ou 2.
    "panier qui declenche l'offre du jour": [("le-massif", 1)],
    # CH-REMISE-ARBRES : un arbre de sa liste achete, le griffoir vertical a -50 %.
    "arbre et griffoir de la remise de famille": [
        ("arbre-a-chat-170-cm-multi-niveaux", 1),
        ("griffoir-vertical-42-cm-base-stable", 1),
    ],
}

CREER = """mutation($l:[CartLineInput!]!,$c:[String!]){cartCreate(input:{lines:$l,discountCodes:$c}){cart{
  cost{subtotalAmount{amount} totalAmount{amount}}
  discountCodes{code applicable}
  discountAllocations{discountedAmount{amount}
    ... on CartCodeDiscountAllocation{code}
    ... on CartAutomaticDiscountAllocation{title}}
  lines(first:10){nodes{discountAllocations{discountedAmount{amount}
    ... on CartCodeDiscountAllocation{code}
    ... on CartAutomaticDiscountAllocation{title}}}}
}userErrors{message}}}"""


def lire_panier(cart):
    allocs = list(cart.get("discountAllocations") or [])
    for ligne in ((cart.get("lines") or {}).get("nodes") or []):
        allocs += ligne.get("discountAllocations") or []
    remises = []
    for a in allocs:
        nom = a.get("code") or a.get("title")
        if nom and nom not in remises:
            remises.append(nom)
    return {
        "sous_total": float(cart["cost"]["subtotalAmount"]["amount"]),
        "total": float(cart["cost"]["totalAmount"]["amount"]),
        "code_applique": any(c.get("applicable") for c in cart.get("discountCodes") or []),
        "remises": remises,
    }


def variante(handle):
    from verif_panier_storefront import storefront

    r = storefront('query($h:String!){product(handle:$h){variants(first:1){nodes{id}}}}', {"h": handle})
    return r["data"]["product"]["variants"]["nodes"][0]["id"]


def main(code):
    from plancher import catalogue
    from verif_panier_storefront import storefront

    cat = catalogue()
    ko = 0
    for nom, lignes in PANIERS.items():
        l = [{"merchandiseId": variante(h), "quantity": q} for h, q in lignes]
        r = storefront(CREER, {"l": l, "c": [code]})["data"]["cartCreate"]
        if r["userErrors"]:
            print(f"KO  {nom} : {r['userErrors']}")
            ko += 1
            continue
        p = lire_panier(r["cart"])
        cout = sum(cat[h]["cout"] * q for h, q in lignes if cat.get(h, {}).get("cout"))
        x = p["total"] / cout if cout else None
        une_seule = len(p["remises"]) <= 1 or not p["code_applique"]
        ok = (x is None or x >= PLANCHER) and une_seule
        marge = f"x{x:.2f}" if x else "x?"
        etat = "applique" if p["code_applique"] else "refuse"
        print(f"{'OK ' if ok else 'KO '} {nom} : sous-total {p['sous_total']}, total {p['total']}, "
              f"code {etat}, remises {p['remises']}, marge {marge}")
        ko += 0 if ok else 1
    print("tout vert" if ko == 0 else f"{ko} paniers en echec")
    return 1 if ko else 0


if __name__ == "__main__":
    if len(sys.argv) < 2:
        raise SystemExit(__doc__)
    raise SystemExit(main(sys.argv[1]))
```

- [ ] **Étape 4 : lancer les tests, ils passent**

Run: `python3 -m pytest test_verif_relance_panier.py -q`
Expected: 2 passed.

- [ ] **Étape 5 : les trois paniers réels (Review Focus 4)**

Run:
```bash
set -a; source ~/.shopify-ecombrain.env; set +a
python3 verif_relance_panier.py OCTOBRE10
```
Expected :
- panier 1 : code appliqué, total = 99 × 0,9 = 89,10 ;
- paniers 2 et 3 : jamais le code **et** une autre remise ensemble ;
- marge ≥ x2 partout.

Consigner, pour chacun des paniers 2 et 3, quelle remise Shopify a retenue : c'est ce que le client verra au checkout. Si Shopify garde l'offre et refuse le code sur le panier 2, c'est conforme, mais l'email 2 doit le dire (« non cumulable avec les autres offres en cours »). Le transmettre à la tâche 8.

- [ ] **Étape 6 : commit**

```bash
grep -c '—' verif_relance_panier.py test_verif_relance_panier.py
git add verif_relance_panier.py test_verif_relance_panier.py
git commit -m "test(arbre-a-chat): code de relance eprouve sur trois paniers Storefront reels

Co-Authored-By: Claude Opus 5.5 (1M context) <noreply@anthropic.com>"
```

---

### Task 8 : les deux emails, validation de Raji (GATE)

**Files:**
- Create: `Niches/arbre-a-chat/Relance panier, emails (2026-10-02).md`

**Interfaces:**
- Consumes:
  - BRIEF §0 (voix) et §1 (vocabulaire) de `Niches/arbre-a-chat/BRIEF NICHE.md` ;
  - le constat de la tâche 7 sur le cumul ;
  - `OCTOBRE10` et sa date de fin.
- Produces: objet, pré-en-tête et corps des deux emails, validés par Raji, que la tâche 9 colle tels quels.

- [ ] **Étape 1 : lire le BRIEF §0 et §1**, puis invoquer `marketing-skills:copywriting` avec ce contexte : relance panier abandonné, deux emails, marque Chateliers, persona du BRIEF, contraintes HALAL (aucune rareté, aucune urgence sauf la date de fin réelle du code), zéro tiret cadratin.

- [ ] **Étape 2 : rédiger le fichier** avec ce gabarit, en remplaçant chaque champ par le texte final (aucun champ ne reste vide) :

```markdown
---
type: copy
niche: arbre-a-chat
created: 2026-10-02
statut: a-valider
---

# Relance panier abandonné, les deux emails

## Email 1, envoyé 10 minutes après l'abandon (sans code)

- Objet : <texte final, 45 caractères au plus>
- Pré-en-tête : <texte final, 90 caractères au plus>
- Corps : <texte final : rappel du panier (le bloc articles de Messaging s'insère ici), réassurance vraie du site (livraison offerte en France métropolitaine, retours sous 30 jours transport offert), bouton « Reprendre ma commande »>
- Signature : L'équipe Chateliers

## Email 2, envoyé 24 heures après l'abandon (code 10 %)

- Objet : <texte final>
- Pré-en-tête : <texte final>
- Corps : <texte final : le code OCTOBRE10, 10 % sur la commande, une utilisation, valable jusqu'au 7 novembre 2026 à 23 h 59, non cumulable avec les autres offres en cours ; bouton « Utiliser mon code »>
- Signature : L'équipe Chateliers

## Entretien mensuel

Le 1er de chaque mois : `python3 code_relance.py --mois <AAAA-MM> --ecrire`, puis remplacer dans l'email 2 le code et la date (admin Messaging, aucune API).
```

- [ ] **Étape 3 : passer le texte au `humanizer:humanizer`**, puis vérifier :
  - `grep -c '—'` rend 0 sur le contenu ;
  - aucune occurrence de « derniers », « vite », « plus que », « stock », « dernière chance ».

- [ ] **Étape 4 : STOP, validation de Raji.** Lui montrer les deux emails dans le message, en texte. Poser par `AskUserQuestion` : « Valider tels quels / Modifier l'email 1 / Modifier l'email 2 ». Corriger jusqu'à validation, puis passer `statut: valide`.

- [ ] **Étape 5 : commit**

```bash
git add "Niches/arbre-a-chat/Relance panier, emails (2026-10-02).md"
git commit -m "copy(arbre-a-chat): les deux emails de relance panier, valides par Raji

Co-Authored-By: Claude Opus 5.5 (1M context) <noreply@anthropic.com>"
```

---

### Task 9 : l'automatisation Messaging

**Files:** aucun dans le dépôt. Configuration dans l'admin Shopify, par Playwright MCP.

**Interfaces:**
- Consumes: les textes validés (tâche 8), `OCTOBRE10`.
- Produces:
  - une automatisation « panier abandonné » à deux emails, champ « À » sur Tous les clients ;
  - le délai d'abandon réel mesuré ;
  - le constat d'un test de bout en bout.

Lire avant de commencer les mémoires :
- `piloter-une-app-embarquee-shopify` (iframe cross-origin, modals dans une seconde iframe) ;
- `admin-shopify-barre-enregistrer-invisible` (la barre « Enregistrer » échappe aux sélecteurs) ;
- `navigateur-playwright-jamais-claude-in-chrome`.

- [ ] **Étape 1 : ouvrir l'admin.** Playwright MCP sur `https://admin.shopify.com/store/vzfbgt-k0/marketing/automations`. Si l'admin demande une connexion, ARRÊT : demander à Raji de se connecter dans la fenêtre Playwright.

- [ ] **Étape 2 : créer depuis le modèle.** Créer l'automatisation depuis le modèle « Panier abandonné » ou « Checkout abandonné ». Ne pas l'activer.

- [ ] **Étape 3 : modifier le workflow dans Flow.**
  - Première attente : 10 minutes. Si Flow refuse une valeur aussi basse, relever le minimum accepté et le noter.
  - Email 1 : textes validés.
  - Ajouter une attente de 24 heures, une condition « checkout non complété », puis l'email 2 avec ses textes validés.

- [ ] **Étape 4 : régler les deux emails sur Tous les clients.** Dans chaque email, champ « À » : **Tous les clients**. Expéditeur : `contact@chateliers.com`.

- [ ] **Étape 5 : enregistrer, puis relire.** Enregistrer, et vérifier par capture que la barre a bien disparu. Puis recharger la page et relire chaque réglage : on ne se fie pas au clic.

- [ ] **Étape 6 : contrôle de lecture (Review Focus 5).** Sur le workflow rechargé, relever l'ordre des étapes. Expected :
  1. déclencheur ;
  2. attente de 10 min ;
  3. condition « non complété » ;
  4. email 1 ;
  5. attente de 24 h ;
  6. condition « non complété » ;
  7. email 2.

  S'il manque une condition devant un email, la poser. Capture jointe au rapport.

- [ ] **Étape 7 : STOP, GO de Raji pour activer.** Lui donner :
  - la capture du workflow ;
  - le délai réel ;
  - les résultats de la tâche 7.

  Poser par `AskUserQuestion` : « Activer maintenant / Ne pas activer ».

- [ ] **Étape 8 : test de bout en bout, après activation.** Sur `chateliers.com`, ajouter le nid fermé au panier, aller au checkout, saisir une adresse de test fournie par Raji, puis quitter. Relever l'heure.
  - À +10 min (ou au délai réel) : Raji confirme la réception de l'email 1.
  - À +24 h : l'email 2, puis appliquer `OCTOBRE10` dans un vrai panier.

  Si un email ne part pas ou porte une erreur : **désactiver** et rapporter.

---

### Task 10 : publication de l'encart, et consignation

**Files:**
- Modify: `🗂️ DASHBOARD.md`, `📜 Journal sessions.md`, `Niches/arbre-a-chat/Plan — moteur d'offres (2026-09-30).md` (décision 8), `Niches/arbre-a-chat/_index.md` si une ligne d'état change.

**Interfaces:**
- Consumes: tâches 5, 7 et 9 vertes.

- [ ] **Étape 1 : STOP, GO de Raji pour publier l'encart.** Lui donner :
  - le lien d'aperçu `https://chateliers.com/?preview_theme_id=<CH_THEME>` ;
  - les captures de la tâche 5.

  Poser par `AskUserQuestion` : « Publier / Pas encore ».

- [ ] **Étape 2 : avant publication, vérifier que MAIN n'a pas bougé depuis la duplication.**

```bash
echo '{ themes(first:1, roles:[MAIN]) { nodes { id name updatedAt } } }' | python3 shopify.py -
```
Expected: MAIN est toujours `Offres 2026-09-30` (`200899985791`), avec un `updatedAt` antérieur à la duplication. Sinon, ARRÊT : une autre session a modifié le thème en ligne. Reporter les patchs sur un nouveau duplicata de MAIN (refaire la tâche 5 à partir de l'étape 1) plutôt que d'écraser son travail.

- [ ] **Étape 3 : publier, puis rejouer les harnais en ligne**

```bash
python3 publier_theme.py $CH_THEME
python3 verif_encart.py arbre-a-chat-184-cm-7-poteaux-sisal-2-condos-hamac
python3 verif_encart.py arbre-a-chat-nid-ferme-entree-de-gamme
python3 verif_offres.py --api
```
Avant de lancer, lire l'usage de `publier_theme.py` (`python3 publier_theme.py` sans argument), et suivre la syntaxe qu'il imprime. Expected: harnais verts sur le thème en ligne.

- [ ] **Étape 4 : consigner**
  - DASHBOARD : une ligne « le 1er de chaque mois, `code_relance.py --mois <AAAA-MM> --ecrire`, puis changer code et date dans l'email 2 de Messaging ».
  - Plan offres, décision 8 : « amendée le 02/10 : minuteur aussi dans l'encart de la fiche, sous le prix ».
  - Journal de session : encart publié, `OCTOBRE10` créé, automatisation activée, délai réel mesuré, remise retenue par Shopify sur les paniers 2 et 3.
  - Mémoire : le délai d'abandon réel de Messaging et le comportement code contre offre automatique, s'ils sont nouveaux. Une mémoire par fait, et l'index `MEMORY.md` mis à jour.

- [ ] **Étape 5 : commit**

```bash
grep -c '—' "🗂️ DASHBOARD.md" "📜 Journal sessions.md"
git add "🗂️ DASHBOARD.md" "📜 Journal sessions.md" "Niches/arbre-a-chat/Plan — moteur d'offres (2026-09-30).md"
git commit -m "docs(arbre-a-chat): encart offre publie, relance panier active, entretien mensuel au tableau de bord

Co-Authored-By: Claude Opus 5.5 (1M context) <noreply@anthropic.com>"
```
