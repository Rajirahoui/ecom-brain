# Prix barré pendant l'offre du jour et relance panier abandonné, plan d'implémentation

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** pendant l'offre du jour, chaque fiche éligible montre le prix habituel barré et le prix avec l'offre, avec le minuteur réel ; et un checkout abandonné reçoit un rappel à 10 minutes puis un code de 10 % à 24 heures.

**Architecture:**
- **Partie A, le barré.** Le métachamp `offre.courante` porte `montant` et `seuil`. Un registre produit par produit (`barre.py`) décide qui peut être barré : jamais dans les 30 jours d'une hausse ni d'un précédent passage, et rien si l'interrupteur boutique est coupé. Le moteur d'offres marque les produits éligibles à chaque pose. Un snippet unique `ch-prix-offre.liquid` lit ce registre et rend le barré ; hors barré, il rend le prix d'aujourd'hui au caractère près. Tout est posé par substitution sur les fichiers tirés d'un thème dupliqué.
- **Partie B, la relance.** `code_relance.py` crée le code du mois (`OCTOBRE10`), non cumulable, avec une vraie date de fin. Un harnais Storefront prouve son comportement sur de vrais paniers. L'automatisation se configure dans l'admin Messaging (aucune API).

**Tech Stack:** Python 3 (`shopify.py`, `pytest`), Liquid, JS vanilla, API Storefront (`cartCreate`), Playwright MCP pour l'admin et les tests navigateur, Artifact pour les maquettes.

**Spec:** `docs/superpowers/specs/2026-10-02-offre-fiche-et-relance-panier-design.md`

Toutes les commandes se lancent depuis `Niches/arbre-a-chat/build-theme/`, sauf mention contraire.

## Global Constraints

- **Zéro tiret cadratin** dans tout fichier écrit : code, copy, vault, messages. `grep -c '—' <fichier>` rend 0 sur chaque fichier touché.
- **Gate HALAL, veto absolu.** Un barré ne s'affiche que sur un produit marqué par le registre pour l'offre en cours : sa référence est toujours le plus bas prix des 30 jours. Minuteur et barré ne lisent que la date de fin réelle et disparaissent quand elle est passée. La seule date citée dans les emails est la fin réelle du code. Aucune rareté.
- **Plancher de marge x2** après remise, sur le coût réel. Le code 10 % ne se cumule avec rien. Les produits sous x2,2222 (soit 2 / 0,9) sont exclus du code.
- **Maquettes validées par Raji avant tout push** sur un thème : version 2 (barré + ligne minuteur), validée le 02/10, `https://claude.ai/artifact/Vw3ATZoxXxcFJcJtbm2i3A`.
- **Cible des pushes : le thème dupliqué**, jamais MAIN, jusqu'au GO explicite de Raji.
- **Ne jamais régénérer une section par un générateur** (`build_*.py`). On tire le fichier du thème, on le patche par substitution, on le repousse.
- `themeDuplicate` est asynchrone : `dupliquer_theme.py` attend la fin de la copie et compare la liste des fichiers.
- Un aperçu de thème se lit avec un porte-cookies (`verif_gmc_prix.ouvreur`) et l'id servi (`theme_rendu`) doit égaler la cible, sinon on lit le thème en ligne sans le savoir.
- Si un push ne se voit pas sur le storefront, **repousser le même fichier**.
- Seuls `cart.js`, l'API Storefront et le checkout font foi pour une remise, jamais le schéma ni l'affichage.
- `test_offres.py` et `verif_offres.py` portent des modifications non commitées d'une session précédente : **ce plan ne les touche pas**. Les nouveaux tests vont dans des fichiers neufs.
- Tests : `$V/bin/python -m pytest <fichier> -q`, `$V` étant le venv du scratchpad (pytest absent du Python 3.14 de Homebrew).
- **Les offres, c'est Raji qui les relance** : aucune pose d'offre sans son ordre.

## Review Focus

1. **Page servie depuis le cache après l'échéance**, ou restée ouverte au passage de l'heure : barré, ligne minuteur et barré du bouton doivent disparaître côté navigateur, et le prix redevenir le prix produit. Test Playwright dans la tâche 6, étape 9.
2. **Formule choisie puis retour au produit seul** : `ch-formules` réécrit le bouton après `chSetBase`, le barré de l'offre ne doit ni rester sur la formule ni manquer au retour. Test Playwright dans la tâche 6, étape 9.
3. **Produit monté le 01/10, au-dessus du seuil** : aucun barré avant le 31/10. Test unitaire dans la tâche 4 et témoin négatif sur page servie dans la tâche 6, étape 8.
4. **Code 10 % avec un panier qui déclenche l'offre du jour** : Shopify ne doit pas appliquer les deux, et aucun panier ne doit descendre sous x2. Test Storefront dans la tâche 8.
5. **Email 2 envoyé à quelqu'un qui a commandé entre-temps** : chaque email doit être précédé de la condition « checkout non complété ». Contrôle de lecture du workflow dans la tâche 10, étape 6.

---

## Structure des fichiers

**Créés dans `Niches/arbre-a-chat/build-theme/` :**

| Fichier | Responsabilité |
|---|---|
| `test_metachamp_offre.py` | tests de `valeur_metachamp` et `completer_metachamp` |
| `barre.py` | registre du prix barré : éligibilité, initialisation, marquage, interrupteur |
| `test_barre.py` | tests du registre |
| `verif_barre.py` | harnais du barré sur page servie (live ou aperçu) |
| `test_verif_barre.py` | tests du harnais sur fixtures HTML |
| `poser_prix_offre.py` | patch par substitution des deux sections fiche |
| `code_relance.py` | création idempotente du code du mois |
| `test_code_relance.py` | tests du code (nom, date de fin, exclusions, payload) |
| `verif_relance_panier.py` | paniers Storefront réels avec et sans code |
| `test_verif_relance_panier.py` | tests de la lecture d'un panier Storefront |

**Créés dans le thème dupliqué :** `snippets/ch-prix-offre.liquid`, `snippets/ch-prix-offre-js.liquid`.

**Modifiés :**
- `offres.py` : extraction de `valeur_metachamp`, ajout de `completer_metachamp` et de la commande `metachamp` ; `appliquer` appelle le marquage du registre.
- `prix_marge.py` : pose `offre.libre_des` sur chaque produit monté.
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

  La tâche 6 code exactement ce qui est validé ici.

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

### Task 4 : le registre du prix barré

**Files:**
- Create: `barre.py`
- Test: `test_barre.py`
- Modify: `offres.py` (fonction `appliquer`), `prix_marge.py` (fonction `ecrire`)

**Interfaces:**
- Consumes: `offres.valeur_metachamp`, `verif_offres.offre_en_base()`, `snapshot-offres-2026-09-30.json`.
- Produces:
  - `libre(libre_des: str | None, aujourd_hui: date) -> bool` ;
  - `a_marquer(produits: list[dict], seuil: int, fin: str, aujourd_hui: date, fin_remplacee: str | None = None) -> list[tuple[str, str, str]]`, qui rend `(product_id, barre_fin, libre_des)`. Chaque produit est un dict `{"id", "handle", "prix_max", "libre_des", "barre_fin"}` ;
  - `montes(avant: dict, apres: dict) -> list[str]`, sur des dicts `{handle: {variant_id: prix}}` ;
  - `libre_apres_hausse(jour: date) -> str` ;
  - `marquer(offre: dict, fin: str, fin_remplacee: str | None = None, sec: bool = False) -> list` (ne fait rien si l'interrupteur est coupé) ;
  - `interrupteur() -> bool` ;
  - CLI `python3 barre.py etat | initialiser [--ecrire] | marquer [--ecrire] | --allumer | --couper`.

  Métachamps, tous en `single_line_text_field` pour une égalité de chaîne exacte côté Liquid :
  - produit `offre.libre_des` (AAAA-MM-JJ) ;
  - produit `offre.barre_fin` (la chaîne `fin` de l'offre, mot pour mot) ;
  - boutique `offre.barre_actif` (type `boolean`).

- [ ] **Étape 1 : écrire les tests qui échouent**

`test_barre.py` :
```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Le registre du prix barre.

Le prix barre doit etre le plus bas prix des 30 jours precedents (code de la
consommation, art. L112-1-1). Chaque test fixe une facon de le violer : barrer
un produit monte depuis moins de 30 jours, ou barrer deux fois de suite le meme
produit alors que le prix remise du premier passage est devenu la reference.
"""
import datetime as dt

from barre import a_marquer, libre, libre_apres_hausse, montes

FIN = "2026-10-03T22:14:00+02:00"
AUJ = dt.date(2026, 10, 2)


def _p(handle, prix_max, libre_des=None, barre_fin=None):
    return {"id": f"gid://shopify/Product/{handle}", "handle": handle,
            "prix_max": prix_max, "libre_des": libre_des, "barre_fin": barre_fin}


def test_sans_date_le_produit_est_libre():
    assert libre(None, AUJ) is True


def test_avant_la_date_le_produit_n_est_pas_libre():
    assert libre("2026-10-31", AUJ) is False


def test_le_jour_meme_le_produit_est_libre():
    assert libre("2026-10-31", dt.date(2026, 10, 31)) is True


def test_un_produit_libre_au_dessus_du_seuil_est_marque_pour_30_jours():
    m = a_marquer([_p("le-massif", 229)], 200, FIN, AUJ)
    assert m == [("gid://shopify/Product/le-massif", FIN, "2026-11-02")]


def test_sous_le_seuil_rien():
    assert a_marquer([_p("arbre-170", 199)], 200, FIN, AUJ) == []


def test_egal_au_seuil_marque():
    assert len(a_marquer([_p("x", 200)], 200, FIN, AUJ)) == 1


def test_un_produit_monte_il_y_a_moins_de_30_jours_n_est_pas_marque():
    assert a_marquer([_p("arbre-184", 199, libre_des="2026-10-31")], 120, FIN, AUJ) == []


def test_un_produit_barre_il_y_a_moins_de_30_jours_n_est_pas_remarque():
    deja = _p("le-massif", 229, libre_des="2026-11-01", barre_fin="2026-10-02T22:14:00+02:00")
    assert a_marquer([deja], 200, FIN, AUJ) == []


def test_la_repose_de_la_meme_offre_reporte_la_marque():
    # Relance le meme jour : l'offre remplacee avait marque ce produit. Il garde
    # son barre sur la nouvelle fin, sans consommer un second passage.
    ancienne = "2026-10-03T21:00:00+02:00"
    deja = _p("le-massif", 229, libre_des="2026-11-02", barre_fin=ancienne)
    m = a_marquer([deja], 200, FIN, AUJ, fin_remplacee=ancienne)
    assert m == [("gid://shopify/Product/le-massif", FIN, "2026-11-02")]


def test_montes_compare_variante_par_variante():
    avant = {"a": {"v1": 169.0}, "b": {"v2": 89.9, "v3": 19.9}, "c": {"v4": 229.0}}
    apres = {"a": {"v1": 199.0}, "b": {"v2": 90.9, "v3": 19.9}, "c": {"v4": 229.0}}
    assert montes(avant, apres) == ["a", "b"]


def test_une_baisse_n_est_pas_une_hausse():
    assert montes({"m": {"v": 249.0}}, {"m": {"v": 229.0}}) == []


def test_un_produit_absent_du_releve_n_est_pas_compte_monte():
    assert montes({}, {"neuf": {"v": 50.0}}) == []


def test_apres_une_hausse_le_barre_attend_30_jours():
    assert libre_apres_hausse(dt.date(2026, 10, 1)) == "2026-10-31"
```

- [ ] **Étape 2 : lancer, ils échouent**

Run: `$V/bin/python -m pytest test_barre.py -q` (`$V` = le venv du scratchpad, voir le journal)
Expected: FAIL, `ModuleNotFoundError: No module named 'barre'`.

- [ ] **Étape 3 : écrire `barre.py`**

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Le registre du prix barre, produit par produit.

Le prix barre doit etre le plus bas prix pratique pendant les 30 jours
precedents (code de la consommation, art. L112-1-1). Deux facons de le violer,
et ce registre ferme les deux :
  1. barrer un produit dont le prix a monte depuis moins de 30 jours ;
  2. barrer un produit deja barre il y a moins de 30 jours : le prix remise du
     premier passage est devenu sa reference.

Metachamps produit (texte, egalite exacte cote Liquid) :
  offre.libre_des   AAAA-MM-JJ, le barre ne peut pas commencer avant
  offre.barre_fin   la fin de l'offre pendant laquelle le produit est barre
Metachamp boutique :
  offre.barre_actif booleen, l'interrupteur. Coupe : aucun barre, aucun marquage.

Usage : python3 barre.py etat
        python3 barre.py initialiser [--ecrire]   produits montes depuis le 30/09
        python3 barre.py marquer [--ecrire]       marque pour l'offre en cours
        python3 barre.py --allumer | --couper
"""
import datetime as dt
import json
import sys

sys.path.insert(0, ".")

DELAI = 30
RELEVE = "snapshot-offres-2026-09-30.json"
LIBRE_INITIAL = "2026-10-31"  # 30 jours apres la hausse du 01/10


def libre(libre_des, aujourd_hui):
    if not libre_des:
        return True
    return dt.date.fromisoformat(libre_des) <= aujourd_hui


def libre_apres_hausse(jour):
    return (jour + dt.timedelta(days=DELAI)).isoformat()


def a_marquer(produits, seuil, fin, aujourd_hui, fin_remplacee=None):
    nouveau = (dt.datetime.fromisoformat(fin).date() + dt.timedelta(days=DELAI)).isoformat()
    out = []
    for p in produits:
        if p["prix_max"] < seuil:
            continue
        reporte = fin_remplacee is not None and p.get("barre_fin") == fin_remplacee
        if reporte or libre(p.get("libre_des"), aujourd_hui):
            out.append((p["id"], fin, nouveau))
    return out


def montes(avant, apres):
    return sorted(
        h for h, variantes in apres.items()
        if h in avant and any(prix > avant[h].get(vid, prix) for vid, prix in variantes.items())
    )


# ---- lecture et ecriture chez Shopify ----

def produits_actifs():
    from shopify import gql

    r = gql('{products(first:100,query:"status:active"){nodes{id handle '
            'priceRangeV2{maxVariantPrice{amount}} '
            'libre:metafield(namespace:"offre",key:"libre_des"){value} '
            'fin:metafield(namespace:"offre",key:"barre_fin"){value} '
            'variants(first:50){nodes{id price}}}}}')
    out = []
    for n in r["data"]["products"]["nodes"]:
        out.append({
            "id": n["id"], "handle": n["handle"],
            "prix_max": float(n["priceRangeV2"]["maxVariantPrice"]["amount"]),
            "libre_des": (n["libre"] or {}).get("value"),
            "barre_fin": (n["fin"] or {}).get("value"),
            "variantes": {v["id"]: float(v["price"]) for v in n["variants"]["nodes"]},
        })
    return out


def ecrire(champs):
    """champs : liste de (owner_id, cle, type, valeur). Par lots de 25 (limite Shopify)."""
    from shopify import gql

    for i in range(0, len(champs), 25):
        lot = [{"ownerId": o, "namespace": "offre", "key": k, "type": t, "value": v}
               for o, k, t, v in champs[i:i + 25]]
        r = gql("mutation($m:[MetafieldsSetInput!]!){metafieldsSet(metafields:$m)"
                "{userErrors{field message}}}", {"m": lot})["data"]["metafieldsSet"]
        if r["userErrors"]:
            raise SystemExit(f"metachamps refuses : {r['userErrors']}")


def interrupteur():
    from shopify import gql

    m = gql('{shop{metafield(namespace:"offre",key:"barre_actif"){value}}}')["data"]["shop"]["metafield"]
    return bool(m) and m["value"] == "true"


def basculer(etat):
    from shopify import gql

    boutique = gql("{shop{id}}")["data"]["shop"]["id"]
    ecrire([(boutique, "barre_actif", "boolean", "true" if etat else "false")])
    print(f"interrupteur du barre : {'ALLUME' if etat else 'COUPE'}")


def marquer(offre, fin, fin_remplacee=None, sec=False):
    """Marque les produits eligibles pour l'offre posee. Rien si l'interrupteur est coupe :
    un barre qui ne s'affiche pas ne doit pas consommer la fenetre de 30 jours."""
    if not interrupteur():
        print("  interrupteur coupe : aucun produit marque")
        return []
    produits = produits_actifs()
    marques = a_marquer(produits, offre["seuil"], fin, dt.date.today(), fin_remplacee)
    noms = {p["id"]: p["handle"] for p in produits}
    for pid, _, libre_des in marques:
        print(f"  barre : {noms[pid]} (libre de nouveau le {libre_des})")
    if not marques:
        print("  aucun produit eligible au barre pour cette offre")
    if sec or not marques:
        return marques
    champs = []
    for pid, barre_fin, libre_des in marques:
        champs += [(pid, "barre_fin", "single_line_text_field", barre_fin),
                   (pid, "libre_des", "single_line_text_field", libre_des)]
    ecrire(champs)
    return marques


def initialiser(sec=True):
    avant = {}
    for p in json.load(open(RELEVE))["produits"]:
        avant[p["handle"]] = {v["id"]: float(v["price"]) for v in p["variants"]["nodes"]}
    produits = produits_actifs()
    apres = {p["handle"]: p["variantes"] for p in produits}
    liste = montes(avant, apres)
    print(f"{len(liste)} produits montes depuis le releve du 30/09, barre libre le {LIBRE_INITIAL} :")
    for h in liste:
        print(f"  {h}")
    if sec:
        print("\na blanc. Relancer avec --ecrire.")
        return liste
    ids = {p["handle"]: p["id"] for p in produits}
    ecrire([(ids[h], "libre_des", "single_line_text_field", LIBRE_INITIAL) for h in liste])
    print("ecrit")
    return liste


if __name__ == "__main__":
    a = sys.argv[1:]
    if "--allumer" in a:
        basculer(True)
    elif "--couper" in a:
        basculer(False)
    elif a[:1] == ["initialiser"]:
        initialiser(sec="--ecrire" not in a)
    elif a[:1] == ["marquer"]:
        from offres import ROTATION
        from verif_offres import offre_en_base

        val = json.loads(offre_en_base()["value"])
        offre = next(o for o in ROTATION if o["cle"] == val["cle"])
        marquer(offre, val["fin"], fin_remplacee=val["fin"], sec="--ecrire" not in a)
    elif a[:1] == ["etat"]:
        print(f"interrupteur : {'allume' if interrupteur() else 'coupe'}")
        for p in produits_actifs():
            if p["libre_des"] or p["barre_fin"]:
                print(f"  {p['handle']:55} libre_des {p['libre_des']}  barre_fin {p['barre_fin']}")
    else:
        raise SystemExit(__doc__)
```

`marquer` en CLI passe `fin_remplacee=val["fin"]` : relancer `marquer` sur l'offre en cours est idempotent, les produits déjà marqués pour cette fin le restent.

- [ ] **Étape 4 : lancer, ils passent**

Run: `$V/bin/python -m pytest test_barre.py -q`
Expected: 13 passed.

- [ ] **Étape 5 : brancher le marquage dans `appliquer` et la date de hausse dans `prix_marge.py`**

Dans `offres.py`, fonction `appliquer` :
- juste après `anciennes = offres_posees()`, ajouter :
```python
    from verif_offres import offre_en_base

    meta_avant = offre_en_base()
    fin_remplacee = json.loads(meta_avant["value"]).get("fin") if meta_avant else None
```
- juste après `ecrire_metachamp(valeur)`, ajouter :
```python
    from barre import marquer

    marquer(offre, fin, fin_remplacee=fin_remplacee)
```

Dans `prix_marge.py`, fonction `ecrire`, dans la branche `else:` qui imprime la réussite, ajouter après le `print` :
```python
            from barre import libre_apres_hausse
            import datetime as dt

            gql("mutation($m:[MetafieldsSetInput!]!){metafieldsSet(metafields:$m){userErrors{message}}}",
                {"m": [{"ownerId": p["id"], "namespace": "offre", "key": "libre_des",
                        "type": "single_line_text_field",
                        "value": libre_apres_hausse(dt.date.today())}]})
```

Run: `$V/bin/python -m pytest test_barre.py test_metachamp_offre.py test_offres.py test_prix_marge.py -q`
Expected: tout passe.

- [ ] **Étape 6 : initialiser le registre, interrupteur coupé**

Run: `python3 barre.py initialiser`
Expected : 10 produits.
- l'arbre 184 cm ;
- les 3 sol-plafond (252 vert, 252 brun, 256 beige) ;
- les 2 ensembles muraux 5 pièces ;
- les 4 poteaux de rechange ;
- plus d'éventuels produits sous 120 € montés le 01/10 (griffoir vertical, planche lot de 2…). Ceux-là sont légitimes : ils montent aussi.

Puis `python3 barre.py initialiser --ecrire` et `python3 barre.py etat`.
Expected: `interrupteur : coupe` (absent vaut coupé), chaque produit monté avec `libre_des 2026-10-31`.

- [ ] **Étape 7 : commit**

```bash
grep -c '—' barre.py test_barre.py offres.py prix_marge.py
git add barre.py test_barre.py offres.py prix_marge.py
git commit -m "feat(arbre-a-chat): registre du prix barre, 30 jours apres une hausse ou un passage

Le barre doit etre le plus bas prix des 30 jours. Le registre bloque les
produits montes le 01/10 jusqu'au 31/10, et un produit deja barre pendant
30 jours. Interrupteur boutique : coupe, rien ne s'affiche ni ne se consomme.

Co-Authored-By: Claude Opus 5.5 (1M context) <noreply@anthropic.com>"
```

---

### Task 5 : le harnais du barré

**Files:**
- Create: `verif_barre.py`
- Test: `test_verif_barre.py`

**Interfaces:**
- Consumes: `verif_gmc_prix.ouvreur`, `charger`, `theme_rendu`, `BASE` ; `verif_offres.offre_en_base` ; `barre.interrupteur`.
- Produces:
  - `barres(html) -> list[dict]`, chaque dict portant `barre: str`, `actuel: str`, `fin: str`, `seuil: int` et `montant: int` ;
  - `prix_jsonld(html) -> list[str]` ;
  - `controles_barre(html, attendu: bool, prix_cents: int, montant_cents: int, fin: str | None) -> generator[(str, bool)]` ;
  - CLI `python3 verif_barre.py <handle> [--theme <id>]`.

  Contrat HTML que la tâche 6 doit respecter :
  - barré `<s class="ch-prix-barre" data-ch-seuil="20000" data-ch-montant="2000" data-ch-fin="..." data-ch-seul="22900" ...>229,00 €</s>` ;
  - immédiatement suivi de `<span class="ch-prix-actuel" ...>209,00 €</span>` ;
  - ligne minuteur `<div class="ch-prix-offre-minuteur" ...>`.

- [ ] **Étape 1 : écrire les tests qui échouent**

`test_verif_barre.py` :
```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Le harnais du prix barre, sur fixtures.

Un barre ment s'il apparait sur un produit non eligible, s'il annonce un
montant faux, s'il survit a l'echeance, ou si les donnees structurees suivent
le prix remise au lieu du prix produit que le flux Google porte.
"""
import datetime as dt

from verif_barre import barres, controles_barre, prix_jsonld


def _fin(h):
    return (dt.datetime.now().astimezone() + dt.timedelta(hours=h)).isoformat(timespec="seconds")


def _page(fin, barre="229,00 €", actuel="209,00 €", ld="229.00", avec_barre=True):
    b = (f'<s class="ch-prix-barre" data-ch-seuil="20000" data-ch-montant="2000" '
         f'data-ch-fin="{fin}" data-ch-seul="22900" style="x">{barre}</s>'
         f'<span class="ch-prix-actuel" style="y">{actuel}</span>') if avec_barre else (
         '<span style="font-size: 21px;">229,00 €</span>')
    return (f'<div data-ch-bloc="prix">{b}</div>'
            f'<script type="application/ld+json">{{"@type":"Product","offers":{{"price":"{ld}"}}}}</script>')


def test_lit_le_barre_et_le_prix_d_a_cote():
    fin = _fin(3)
    assert barres(_page(fin)) == [{"barre": "229,00 €", "actuel": "209,00 €", "fin": fin,
                                   "seuil": 20000, "montant": 2000}]


def test_lit_le_prix_des_donnees_structurees():
    assert prix_jsonld(_page(_fin(3))) == ["229.00"]


def test_produit_eligible_barre_juste():
    fin = _fin(3)
    res = dict(controles_barre(_page(fin), True, 22900, 2000, fin))
    assert all(res.values()), res


def test_montant_faux_vu():
    fin = _fin(3)
    res = dict(controles_barre(_page(fin, actuel="219,00 €"), True, 22900, 2000, fin))
    assert res["le prix a cote du barre vaut le prix moins le montant"] is False


def test_barre_qui_n_est_pas_le_prix_produit_vu():
    fin = _fin(3)
    res = dict(controles_barre(_page(fin, barre="249,00 €"), True, 22900, 2000, fin))
    assert res["le barre est le prix produit"] is False


def test_donnees_structurees_au_prix_remise_vues():
    fin = _fin(3)
    res = dict(controles_barre(_page(fin, ld="209.00"), True, 22900, 2000, fin))
    assert res["les donnees structurees gardent le prix produit"] is False


def test_produit_non_eligible_ne_doit_pas_etre_barre():
    fin = _fin(3)
    res = dict(controles_barre(_page(fin), False, 22900, 2000, fin))
    assert res["produit non eligible, aucun barre"] is False


def test_produit_non_eligible_sans_barre_vert():
    res = dict(controles_barre(_page(_fin(3), avec_barre=False), False, 22900, 2000, None))
    assert all(res.values()), res


def test_eligible_mais_barre_absent_vu():
    fin = _fin(3)
    res = dict(controles_barre(_page(fin, avec_barre=False), True, 22900, 2000, fin))
    assert res["un barre est rendu"] is False


def test_date_du_barre_differente_de_l_offre_vue():
    fin, autre = _fin(3), _fin(5)
    res = dict(controles_barre(_page(autre), True, 22900, 2000, fin))
    assert res["la date du barre est celle de l'offre"] is False
```

- [ ] **Étape 2 : lancer, ils échouent**

Run: `$V/bin/python -m pytest test_verif_barre.py -q`
Expected: FAIL, `ModuleNotFoundError: No module named 'verif_barre'`.

- [ ] **Étape 3 : écrire `verif_barre.py`**

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Harnais du prix barre sur la fiche.

Un barre ment s'il apparait sur un produit non eligible (le registre de
barre.py en decide), s'il annonce un montant faux, s'il survit a l'echeance, ou
si les donnees structurees suivent le prix remise au lieu du prix produit que
le flux Google porte : ce dernier cas ferait suspendre le produit en Shopping.

Eligible = interrupteur allume, offre en cours non echue, offre.barre_fin du
produit egale a la fin de l'offre, prix de la variante servie au moins egal au
seuil.

Usage : python3 verif_barre.py le-massif
        python3 verif_barre.py le-massif --theme 200899985791
"""
import datetime as dt
import json
import re
import sys

sys.path.insert(0, ".")

BARRE = re.compile(
    r'<s class="ch-prix-barre"([^>]*)>([^<]*)</s>\s*<span class="ch-prix-actuel"[^>]*>([^<]*)</span>'
)


def _attr(attrs, nom):
    m = re.search(rf'{nom}="([^"]*)"', attrs)
    return m.group(1) if m else None


def barres(html):
    return [{
        "barre": b.strip(), "actuel": a.strip(), "fin": _attr(attrs, "data-ch-fin"),
        "seuil": int(_attr(attrs, "data-ch-seuil") or 0),
        "montant": int(_attr(attrs, "data-ch-montant") or 0),
    } for attrs, b, a in BARRE.findall(html)]


def prix_jsonld(html):
    out = []
    for bloc in re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, re.S):
        out += re.findall(r'"price"\s*:\s*"?([0-9.]+)', bloc)
    return out


def euros(cents):
    return f"{cents / 100:.2f}".replace(".", ",") + " €"


def controles_barre(html, attendu, prix_cents, montant_cents, fin):
    rendus = barres(html)
    ld = prix_jsonld(html)
    yield "les donnees structurees gardent le prix produit", bool(ld) and all(
        abs(float(p) * 100 - prix_cents) < 1 for p in ld[:1]
    )
    if not attendu:
        yield "produit non eligible, aucun barre", not rendus
        return
    yield "un barre est rendu", len(rendus) >= 1
    yield "le barre est le prix produit", all(r["barre"] == euros(prix_cents) for r in rendus)
    yield "le prix a cote du barre vaut le prix moins le montant", all(
        r["actuel"] == euros(prix_cents - montant_cents) for r in rendus
    )
    yield "la date du barre est celle de l'offre", all(
        (r["fin"] or "")[:16] == (fin or "")[:16] for r in rendus
    )


def attendu_pour(handle, prix_cents):
    """Ce que le registre et l'offre en cours imposent pour ce produit."""
    from barre import interrupteur
    from shopify import gql
    from verif_offres import offre_en_base

    meta = offre_en_base()
    if not meta or not interrupteur():
        return False, 0, None
    val = json.loads(meta["value"])
    if val.get("montant") is None or val.get("seuil") is None:
        return False, 0, None
    fin = dt.datetime.fromisoformat(val["fin"])
    if fin <= dt.datetime.now(fin.tzinfo):
        return False, 0, None
    m = gql('query($h:String!){productByHandle(handle:$h){metafield(namespace:"offre",key:"barre_fin"){value}}}',
            {"h": handle})["data"]["productByHandle"]["metafield"]
    marque = bool(m) and m["value"] == val["fin"]
    return marque and prix_cents >= int(val["seuil"]) * 100, int(val["montant"]) * 100, val["fin"]


def main(argv):
    from verif_gmc_prix import BASE, charger, ouvreur, theme_rendu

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
    p = json.loads(charger(ouvre, f"{BASE}/products/{handle}.js"))
    dispo = [v for v in p["variants"] if v["available"]] or p["variants"]
    prix = int(dispo[0]["price"])
    attendu, montant, fin = attendu_pour(handle, prix)
    print(f"{handle} : theme {cible}, prix {euros(prix)}, barre attendu : {'oui' if attendu else 'non'}")
    ko = 0
    for nom, ok in controles_barre(html, attendu, prix, montant, fin):
        print(f"  {'OK ' if ok else 'KO '} {nom}")
        ko += 0 if ok else 1
    print("tout vert" if ko == 0 else f"{ko} controles en echec")
    return 1 if ko else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
```

- [ ] **Étape 4 : lancer, ils passent**

Run: `$V/bin/python -m pytest test_verif_barre.py -q`
Expected: 10 passed.

- [ ] **Étape 5 : témoin sur le site en ligne**

Run: `python3 verif_barre.py le-massif`
Expected: interrupteur coupé, donc « barre attendu : non », vert. Les données structurées sont lues (si `prix_jsonld` rend une liste vide, le contrôle JSON-LD est rouge : relever le vrai format du bloc dans la page et corriger la regex avant d'aller plus loin).

- [ ] **Étape 6 : commit**

```bash
grep -c '—' verif_barre.py test_verif_barre.py
git add verif_barre.py test_verif_barre.py
git commit -m "test(arbre-a-chat): harnais du prix barre, registre et donnees structurees

Co-Authored-By: Claude Opus 5.5 (1M context) <noreply@anthropic.com>"
```

---

### Task 6 : le prix barré dans le thème dupliqué

**Prérequis :** maquettes version 2 validées (barré + ligne minuteur).

**Files:**
- Create (thème) : `snippets/ch-prix-offre.liquid`, `snippets/ch-prix-offre-js.liquid`
- Create : `poser_prix_offre.py`
- Modify (tirés du thème, puis patchés) : `sections/ch-fiche-produit.liquid`, `sections/ch-fiche.liquid`

**Interfaces:**
- Consumes:
  - le registre et l'interrupteur (tâche 4) ;
  - le contrat HTML (tâche 5) ;
  - `window.chBaseCents` et `window.chSetBase` (définis par les sections) ;
  - `majBouton` de `ch-formules`, qui appelle `chSetBase` **puis** réécrit `.ch-cta-barre`.
- Produces: `window.chPrixOffre.maj()`.

- [ ] **Étape 1 : dupliquer MAIN et tirer les deux sections**

```bash
python3 dupliquer_theme.py "Prix barre 2026-10-02"
export CH_THEME=<id rendu>
python3 tirer_theme.py $CH_THEME sections/ch-fiche-produit.liquid sections/ch-fiche.liquid
cp .theme/$CH_THEME/sections__ch-fiche-produit.liquid sections/ch-fiche-produit.liquid
cp .theme/$CH_THEME/sections__ch-fiche.liquid sections/ch-fiche.liquid
```
Expected: `copie complete : <id>`, deux fichiers tirés.

- [ ] **Étape 2 : écrire `snippets/ch-prix-offre.liquid`**

```liquid
{% comment %}
  CHATELIERS - le prix de la fiche, barre pendant l'offre du jour quand c'est permis.

  Le barre doit etre le plus bas prix des 30 jours (code de la consommation,
  art. L112-1-1). Le registre de barre.py en decide produit par produit : il
  pose offre.barre_fin sur un produit eligible pour l'offre en cours. Ici on
  ne fait que lire ce registre, jamais le deviner.

  Barre si : interrupteur offre.barre_actif allume, offre en cours avec montant,
  seuil et fin, fin future, barre_fin du produit egale a cette fin, variante
  disponible et au moins egale au seuil. Sinon : le prix d'aujourd'hui, au
  caractere pres.

  Parametres :
    product, variant
    partie   'prix' (la ligne de prix) ou 'minuteur' (la ligne sous le prix)
    taille   21 (ordinateur) ou 19 (mobile), taille du prix en px
{% endcomment %}
{%- assign ch_offre = shop.metafields.offre.courante.value -%}
{%- assign ch_barre = false -%}
{%- if shop.metafields.offre.barre_actif.value == true and ch_offre != blank and ch_offre.fin != blank and ch_offre.montant != blank and ch_offre.seuil != blank -%}
  {%- assign ch_fin_ts = ch_offre.fin | date: '%s' | plus: 0 -%}
  {%- assign ch_now_ts = 'now' | date: '%s' | plus: 0 -%}
  {%- assign ch_seuil = ch_offre.seuil | times: 100 -%}
  {%- assign ch_montant = ch_offre.montant | times: 100 -%}
  {%- if ch_fin_ts > ch_now_ts and product.metafields.offre.barre_fin.value == ch_offre.fin and variant.available and variant.price >= ch_seuil -%}
    {%- assign ch_barre = true -%}
  {%- endif -%}
{%- endif -%}
{%- if partie == 'minuteur' -%}
  {%- if ch_barre -%}<div class="ch-prix-offre-minuteur">{%- render 'ch-minuteur', libelle: 'Offre du jour, fin dans', libelle_court: 'Fin dans' -%}</div>{%- endif -%}
{%- elsif ch_barre -%}
  {%- assign ch_apres = variant.price | minus: ch_montant -%}
<s class="ch-prix-barre" data-ch-seuil="{{ ch_seuil }}" data-ch-montant="{{ ch_montant }}" data-ch-fin="{{ ch_offre.fin }}" data-ch-seul="{{ variant.price }}" style="font-family: 'Young Serif', Georgia, serif; font-size: {{ taille | minus: 4 }}px; color: #8A7860; text-decoration-thickness: 1.5px;">{{ variant.price | money_without_currency }} €</s><span class="ch-prix-actuel" style="font-family: 'Young Serif', Georgia, serif; font-size: {{ taille }}px; color: #2B1F14;">{{ ch_apres | money_without_currency }} €</span>
{%- else -%}
<span style="font-family: 'Young Serif', Georgia, serif; font-size: {{ taille }}px; color: #2B1F14;">{{ variant.price | money_without_currency }} €</span>
{%- endif -%}
```

La branche `else` rend exactement le span d'aujourd'hui (`font-size: 21px` ou `19px`). Les harnais GMC (`verif_gmc_theme.py`, `prix_cta`) le lisent sans changement quand aucun barré n'est affiché.

- [ ] **Étape 3 : écrire `snippets/ch-prix-offre-js.liquid`**

```liquid
{% comment %}
  CHATELIERS - le JS du prix barre. Rendu une fois par section, APRES le script
  qui definit window.chSetBase.

  Bouton : barre de l'offre seulement quand le produit seul est selectionne
  (chBaseCents egal au prix de la variante). ch-formules appelle chSetBase PUIS
  reecrit .ch-cta-barre : on differe d'un tick, sinon la formule efface le barre
  du produit seul. Le bump herbe a chat s'ajoute au total, barre comme remise.

  Echeance : passee page ouverte ou servie depuis le cache, on retire barre,
  ligne minuteur et barre du bouton, et le prix redevient le prix produit.
{% endcomment %}
<script>
(function(){
  var b = document.querySelector('.ch-prix-barre');
  if (!b) return;
  var seul = parseInt(b.getAttribute('data-ch-seul'), 10);
  var montant = parseInt(b.getAttribute('data-ch-montant'), 10);
  var fin = Date.parse(b.getAttribute('data-ch-fin'));
  function fmt(c){ return (c / 100).toFixed(2).replace('.', ','); }
  function vivant(){ return !isNaN(fin) && fin > Date.now(); }
  function bump(){
    var x = document.querySelector('.ch-bump:checked');
    return x ? parseInt(x.getAttribute('data-cents'), 10) : 0;
  }
  function majCta(){
    if (!vivant() || (window.chBaseCents || 0) !== seul) return;
    var total = seul + bump();
    document.querySelectorAll('.ch-cta-barre').forEach(function(x){ x.textContent = fmt(total); x.hidden = false; });
    document.querySelectorAll('.ch-cta-prix').forEach(function(x){ x.textContent = fmt(total - montant) + ' €'; });
  }
  function expirer(){
    if (vivant()) return;
    document.querySelectorAll('.ch-prix-barre, .ch-prix-offre-minuteur').forEach(function(e){ e.hidden = true; });
    document.querySelectorAll('.ch-prix-actuel').forEach(function(e){ e.textContent = fmt(seul) + ' €'; });
    if ((window.chBaseCents || 0) === seul) {
      document.querySelectorAll('.ch-cta-barre').forEach(function(x){ x.hidden = true; });
      document.querySelectorAll('.ch-cta-prix').forEach(function(x){ x.textContent = fmt(seul + bump()) + ' €'; });
    }
  }
  var avant = window.chSetBase;
  window.chSetBase = function(c){
    if (avant) { avant(c); } else { window.chBaseCents = c; }
    setTimeout(majCta, 0);
  };
  document.querySelectorAll('.ch-bump').forEach(function(x){ x.addEventListener('change', function(){ setTimeout(majCta, 0); }); });
  window.chPrixOffre = { maj: function(){ majCta(); expirer(); } };
  majCta();
  setInterval(expirer, 15000);
})();
</script>
```

- [ ] **Étape 4 : écrire `poser_prix_offre.py`**

Les huit motifs ont été comptés sur MAIN le 02/10, une occurrence chacun.
```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Fait passer le prix des deux fiches par ch-prix-offre, et pose son JS.

Fiches generiques (ch-fiche-produit) et Massif (ch-fiche), ordinateur et
mobile : le span de prix devient un appel au snippet (partie prix), la ligne
minuteur se pose sous la ligne de prix (partie minuteur), et le JS se rend une
fois par section apres le script qui definit window.chSetBase.

Idempotent, et refuse d'ecrire si un motif n'est pas trouve exactement une fois.

Usage : python3 poser_prix_offre.py [--dry-run]
"""
import io
import sys

FP = "sections/ch-fiche-produit.liquid"
FM = "sections/ch-fiche.liquid"
V_FP = "variant"
V_FM = "product.selected_or_first_available_variant"
JS = "{%- render 'ch-prix-offre-js' -%}\n"


def span(var, taille):
    return (f"<span style=\"font-family: 'Young Serif', Georgia, serif; font-size: {taille}px; "
            f"color: #2B1F14;\">{{{{ {var}.price | money_without_currency }}}} €</span>")


def appel(var, partie, taille=21):
    return (f"{{%- render 'ch-prix-offre', product: product, variant: {var}, "
            f"partie: '{partie}', taille: {taille} -%}}")


REMPLACEMENTS = [
    (FP, span(V_FP, 21), appel(V_FP, "prix", 21)),
    (FP, span(V_FP, 19), appel(V_FP, "prix", 19)),
    (
        FP,
        "<span style=\"font-size: 13px; color: #8A7860; font-weight: 600;\">· Indisponible pour le moment</span>{%- endif -%}\n      </div>\n",
        "<span style=\"font-size: 13px; color: #8A7860; font-weight: 600;\">· Indisponible pour le moment</span>{%- endif -%}\n      </div>\n      "
        + appel(V_FP, "minuteur") + "\n",
    ),
    (
        FP,
        "<span style=\"font-size: 12.5px; color: #8A7860; font-weight: 600;\">· Indisponible pour le moment</span>{%- endif -%}\n    </div>\n",
        "<span style=\"font-size: 12.5px; color: #8A7860; font-weight: 600;\">· Indisponible pour le moment</span>{%- endif -%}\n    </div>\n    "
        + appel(V_FP, "minuteur") + "\n",
    ),
    (
        FP,
        "})();\n</script>\n\n{%- render 'ch-avis', product: product -%}",
        "})();\n</script>\n" + JS + "\n{%- render 'ch-avis', product: product -%}",
    ),
    (FM, span(V_FM, 21), appel(V_FM, "prix", 21)),
    (FM, span(V_FM, 19), appel(V_FM, "prix", 19)),
    (
        FM,
        "{% endif %}, livraison offerte en France</span>\n          \n        </div>\n",
        "{% endif %}, livraison offerte en France</span>\n          \n        </div>\n        "
        + appel(V_FM, "minuteur") + "\n",
    ),
    (
        FM,
        "{% endif %}, livraison offerte</span>\n        </div>\n",
        "{% endif %}, livraison offerte</span>\n        </div>\n        " + appel(V_FM, "minuteur") + "\n",
    ),
    (
        FM,
        "quand le bump etait coche.\n</script>\n\n{% schema %}",
        "quand le bump etait coche.\n</script>\n" + JS + "\n{% schema %}",
    ),
]


def poser(sec=False):
    textes, fautes = {}, []
    for chemin, motif, remplacement in REMPLACEMENTS:
        texte = textes.get(chemin) or io.open(chemin, encoding="utf-8").read()
        if remplacement in texte:
            print(f"  deja  {chemin} : {remplacement[:50]!r}")
            textes[chemin] = texte
            continue
        n = texte.count(motif)
        if n != 1:
            fautes.append((chemin, n, motif))
            continue
        textes[chemin] = texte.replace(motif, remplacement, 1)
        print(f"  pose  {chemin} : {remplacement[:50]!r}")
    if fautes:
        for chemin, n, motif in fautes:
            print(f"MOTIF trouve {n} fois (1 attendu) dans {chemin} : {motif[:90]!r}")
        raise SystemExit(f"{len(fautes)} motifs non conformes, rien n'est ecrit.")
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

Le motif « Indisponible pour le moment… </div> » de la fiche générique termine la ligne de prix : la ligne minuteur se pose donc juste sous elle.

- [ ] **Étape 5 : à blanc, pose, idempotence**

Run: `python3 poser_prix_offre.py --dry-run`, puis `python3 poser_prix_offre.py`, puis une troisième fois.
Expected: dix lignes `pose` et « a blanc : 2 fichiers seraient ecrits », puis l'écriture, puis dix lignes `deja`.

- [ ] **Étape 6 : pousser sur le thème dupliqué, snippets d'abord**

```bash
python3 pousser_sections.py --theme $CH_THEME --creer snippets/ch-prix-offre.liquid snippets/ch-prix-offre-js.liquid
python3 pousser_sections.py --theme $CH_THEME sections/ch-fiche-produit.liquid sections/ch-fiche.liquid
```
Expected: deux fois `pousses sur gid://shopify/OnlineStoreTheme/<id>`.

- [ ] **Étape 7 : interrupteur coupé, l'aperçu ne change rien**

```bash
python3 verif_barre.py le-massif --theme $CH_THEME
python3 verif_gmc_theme.py --theme $CH_THEME
```
Expected:
- `verif_barre` : « barre attendu : non », vert ;
- `verif_gmc_theme` : 100 %, comme avant le patch.

C'est la preuve que la branche `else` rend le prix d'aujourd'hui au caractère près.

- [ ] **Étape 8 : allumer, marquer, contrôler (offre en cours : 20 € dès 200 €)**

```bash
python3 barre.py --allumer
python3 barre.py marquer          # a blanc : doit lister le Massif seul
python3 barre.py marquer --ecrire
python3 verif_barre.py le-massif --theme $CH_THEME
python3 verif_barre.py arbre-a-chat-sol-plafond-256-cm-beige --theme $CH_THEME
python3 verif_barre.py arbre-a-chat-170-cm-multi-niveaux --theme $CH_THEME
```
Expected:
- Massif : barré attendu et rendu, « ~~229,00 €~~ 209,00 € », JSON-LD à 229, vert ;
- sol-plafond 256 (240 €, au-dessus du seuil mais `libre_des` au 31/10) : « barre attendu : non », vert (témoin négatif du registre) ;
- 170 cm (199 €, sous 200) : non, vert.

Le site en ligne ne change pas : MAIN n'a pas le snippet. L'interrupteur allumé n'agit que sur le thème dupliqué tant qu'il n'est pas publié. Le marquage du Massif consomme sa fenêtre de 30 jours pour cette offre : c'est voulu, il sera barré dès la publication.

Si la date de l'offre est passée à ce moment, poser l'offre suivante par `python3 offres.py appliquer --ecrire` **seulement sur ordre de Raji** (il relance lui-même les offres), et adapter les attendus.

- [ ] **Étape 9 : tests navigateur**

Playwright MCP. Ouvrir `https://chateliers.com/?preview_theme_id=<CH_THEME>`, puis `/products/le-massif`. Vérifier que `Shopify.theme.id` vaut `CH_THEME`.

Puis, par `browser_evaluate` :
```js
async () => {
  const pause = () => new Promise(r => setTimeout(r, 30));
  const cta = () => [...document.querySelectorAll('.ch-cta-barre')].map(x => (x.hidden ? '' : x.textContent) + '|' + x.nextElementSibling?.textContent);
  const out = { depart: cta() };
  const formule = document.querySelector('[data-ch-prix]:not(:checked)');
  if (formule) { formule.click(); await pause(); out.formule = cta(); }
  const seul = document.querySelector('[data-ch-prix]');
  if (seul) { seul.click(); await pause(); out.retourSeul = cta(); }
  const b = document.querySelector('.ch-prix-barre');
  b.setAttribute('data-ch-fin', new Date(Date.now() - 60000).toISOString());
  window.chPrixOffre.maj();
  out.expire = { barreCache: b.hidden, actuel: document.querySelector('.ch-prix-actuel').textContent, cta: cta() };
  return out;
}
```
Expected:
- `depart` : barré « 229,00 » et prix « 209,00 € » ;
- `formule` : l'affichage de la formule (son propre barré ou aucun), jamais « 229,00 » ;
- `retourSeul` : de nouveau 229,00 / 209,00 € ;
- `expire` : `barreCache: true`, `actuel: "229,00 €"`, bouton sans barré.

Captures à 1280 px et 390 px du Massif, comparées à la maquette version 2. Écart visible : corriger avant d'aller plus loin.

- [ ] **Étape 10 : vrai panier, le total égale le prix d'à côté**

```bash
set -a; source ~/.shopify-ecombrain.env; set +a
python3 - <<'EOF'
import sys; sys.path.insert(0, ".")
from verif_panier_storefront import storefront
q = """mutation($l:[CartLineInput!]!){cartCreate(input:{lines:$l}){cart{
  cost{subtotalAmount{amount} totalAmount{amount}}}userErrors{message}}}"""
vid = storefront('{product(handle:"le-massif"){variants(first:1){nodes{id}}}}')["data"]["product"]["variants"]["nodes"][0]["id"]
print(storefront(q, {"l": [{"merchandiseId": vid, "quantity": 1}]})["data"]["cartCreate"])
EOF
```
Expected: `totalAmount` = `209.0`, le prix affiché à côté du barré.

- [ ] **Étape 11 : commit**

```bash
grep -c '—' snippets/ch-prix-offre.liquid snippets/ch-prix-offre-js.liquid poser_prix_offre.py sections/ch-fiche-produit.liquid sections/ch-fiche.liquid
git add snippets/ch-prix-offre.liquid snippets/ch-prix-offre-js.liquid poser_prix_offre.py sections/ch-fiche-produit.liquid sections/ch-fiche.liquid
git commit -m "feat(arbre-a-chat): prix barre pendant l'offre du jour, theme duplique

Barre seulement sur un produit marque par le registre pour l'offre en cours.
Branche sans barre identique au prix d'aujourd'hui. JS differe d'un tick
apres ch-formules, et retire le barre a l'echeance.

Co-Authored-By: Claude Opus 5.5 (1M context) <noreply@anthropic.com>"
```

---

### Task 7 : le code du mois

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

### Task 8 : le code sur de vrais paniers

**Files:**
- Create: `verif_relance_panier.py`
- Test: `test_verif_relance_panier.py`

**Interfaces:**
- Consumes:
  - `verif_panier_storefront.storefront(query, variables)` ;
  - `plancher.catalogue()` ;
  - le code `OCTOBRE10` (tâche 7).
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

Consigner, pour chacun des paniers 2 et 3, quelle remise Shopify a retenue : c'est ce que le client verra au checkout. Si Shopify garde l'offre et refuse le code sur le panier 2, c'est conforme, mais l'email 2 doit le dire (« non cumulable avec les autres offres en cours »). Le transmettre à la tâche 9.

- [ ] **Étape 6 : commit**

```bash
grep -c '—' verif_relance_panier.py test_verif_relance_panier.py
git add verif_relance_panier.py test_verif_relance_panier.py
git commit -m "test(arbre-a-chat): code de relance eprouve sur trois paniers Storefront reels

Co-Authored-By: Claude Opus 5.5 (1M context) <noreply@anthropic.com>"
```

---

### Task 9 : les deux emails, validation de Raji (GATE)

**Files:**
- Create: `Niches/arbre-a-chat/Relance panier, emails (2026-10-02).md`

**Interfaces:**
- Consumes:
  - BRIEF §0 (voix) et §1 (vocabulaire) de `Niches/arbre-a-chat/BRIEF NICHE.md` ;
  - le constat de la tâche 8 sur le cumul ;
  - `OCTOBRE10` et sa date de fin.
- Produces: objet, pré-en-tête et corps des deux emails, validés par Raji, que la tâche 10 colle tels quels.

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

### Task 10 : l'automatisation Messaging

**Files:** aucun dans le dépôt. Configuration dans l'admin Shopify, par Playwright MCP.

**Interfaces:**
- Consumes: les textes validés (tâche 9), `OCTOBRE10`.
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
  - les résultats de la tâche 8.

  Poser par `AskUserQuestion` : « Activer maintenant / Ne pas activer ».

- [ ] **Étape 8 : test de bout en bout, après activation.** Sur `chateliers.com`, ajouter le nid fermé au panier, aller au checkout, saisir une adresse de test fournie par Raji, puis quitter. Relever l'heure.
  - À +10 min (ou au délai réel) : Raji confirme la réception de l'email 1.
  - À +24 h : l'email 2, puis appliquer `OCTOBRE10` dans un vrai panier.

  Si un email ne part pas ou porte une erreur : **désactiver** et rapporter.

---

### Task 11 : publication du barré, et consignation

**Files:**
- Modify: `🗂️ DASHBOARD.md`, `📜 Journal sessions.md`, `Niches/arbre-a-chat/Plan — moteur d'offres (2026-09-30).md` (décision 8), `Niches/arbre-a-chat/_index.md` si une ligne d'état change.

**Interfaces:**
- Consumes: tâches 6, 8 et 10 vertes.

- [ ] **Étape 1 : STOP, GO de Raji pour publier le barré.** Lui donner :
  - le lien d'aperçu `https://chateliers.com/?preview_theme_id=<CH_THEME>` ;
  - les captures de la tâche 6.

  Poser par `AskUserQuestion` : « Publier / Pas encore ».

- [ ] **Étape 2 : avant publication, vérifier que MAIN n'a pas bougé depuis la duplication.**

```bash
echo '{ themes(first:1, roles:[MAIN]) { nodes { id name updatedAt } } }' | python3 shopify.py -
```
Expected: MAIN est toujours `Offres 2026-09-30` (`200899985791`), avec un `updatedAt` antérieur à la duplication. Sinon, ARRÊT : une autre session a modifié le thème en ligne. Reporter les patchs sur un nouveau duplicata de MAIN (refaire la tâche 6 à partir de l'étape 1) plutôt que d'écraser son travail.

- [ ] **Étape 3 : publier, puis rejouer les harnais en ligne**

```bash
python3 publier_theme.py $CH_THEME
python3 verif_barre.py le-massif
python3 verif_barre.py arbre-a-chat-sol-plafond-256-cm-beige
python3 verif_gmc_theme.py --live
python3 verif_offres.py --api
```
Avant de lancer, lire l'usage de `publier_theme.py` (`python3 publier_theme.py` sans argument), et suivre la syntaxe qu'il imprime. Expected: harnais verts sur le thème en ligne. Le lendemain : lire les diagnostics Merchant Center (prix non concordant ?) sur le Massif, le 170 cm, le compact et le parcours 5 éléments ; au moindre signalement, `python3 barre.py --couper` et prévenir Raji.

- [ ] **Étape 4 : consigner**
  - DASHBOARD : une ligne « le 1er de chaque mois, `code_relance.py --mois <AAAA-MM> --ecrire`, puis changer code et date dans l'email 2 de Messaging ».
  - Plan offres, décisions 1 et 8 : « amendées le 02/10 : prix barré sur la fiche pendant l'offre, sous registre de 30 jours (`barre.py`), et ligne minuteur sous le prix ».
  - DASHBOARD : « le 31/10, les 10 produits montés le 01/10 deviennent éligibles au barré, sans action ».
  - Journal de session : barré publié, `OCTOBRE10` créé, automatisation activée, délai réel mesuré, remise retenue par Shopify sur les paniers 2 et 3.
  - Mémoire : le délai d'abandon réel de Messaging et le comportement code contre offre automatique, s'ils sont nouveaux. Une mémoire par fait, et l'index `MEMORY.md` mis à jour.

- [ ] **Étape 5 : commit**

```bash
grep -c '—' "🗂️ DASHBOARD.md" "📜 Journal sessions.md"
git add "🗂️ DASHBOARD.md" "📜 Journal sessions.md" "Niches/arbre-a-chat/Plan — moteur d'offres (2026-09-30).md"
git commit -m "docs(arbre-a-chat): prix barre publie, relance panier active, entretien mensuel au tableau de bord

Co-Authored-By: Claude Opus 5.5 (1M context) <noreply@anthropic.com>"
```
