# Bloc Caractéristiques en grille, sur les six arbres à chat

> **Pour un agent exécutant :** SOUS-SKILL REQUIS : `superpowers:executing-plans`. Les étapes se cochent (`- [ ]`).

**But :** sur les six fiches arbre à chat, les deux accordéons « Dimensions annoncées par le fabricant » et « Matières & entretien » fusionnent en un seul accordéon « Caractéristiques » qui rend une grille de cartes, une carte par axe renseigné.

**Approche :** trois couches indépendantes. Les **données** sont figées dans `specs/grille-2026-09-20.json`, une valeur par axe et par fiche, chacune portant sa provenance. Le **script de pose** `specs_grille.py` lit ce fichier et écrit sept métachamps par produit. Le **rendu** `snippets/ch-specs.liquid` ne sait rien du reste : il affiche les axes non vides, dans un ordre fixe, et ne rend rien du tout si tous sont vides. Ce dernier point est ce qui protège les treize autres fiches : sans métachamp, elles gardent exactement les accordéons qu'elles ont aujourd'hui.

**Pile :** Liquid (thème Horizon), Python 3 sans dépendance externe, Admin GraphQL API 2025-07.

**Spec :** décisions prises avec Raji le 2026-09-20, après analyse du concurrent `chezneko.com/products/arbre-a-chat-xxl-beige`. Maquette validée sur la vraie page du store : `build-theme/maquette-specs/finale-184.html` et `finale-170.html`, captures `finale-184-desktop.png`, `finale-184-mobile.png`, `finale-170-desktop.png`, `finale-170-mobile.png`.

## Contraintes globales

- **Aucune valeur inventée.** Chaque valeur de la grille vient d'un endroit déjà publié par Chateliers : description du produit, métachamp `specs.dimensions`, métachamp `specs.matieres`, ou texte en dur de `sections/ch-fiche.liquid`. La provenance est écrite dans le fichier de données et vérifiée par le test.
- **Aucune carte « non communiqué ».** Un axe sans donnée n'existe pas. La grille raccourcit, elle n'avoue pas. Règle Raji du 2026-08-31, la même qui a banni « Ce que nous ne savons pas encore ».
- **Zéro chiffre de notre invention.** Pas de note de stabilité, pas de diamètre de poteau, pas de charge supportée : `Sourcing — tableau produits` établit que personne ne les publie et que la commande test a été annulée. Le concurrent affiche une note de stabilité 10/10 attribuée en interne : on ne la copie pas.
- **Zéro tiret cadratin** dans tout ce qui est écrit, code et commentaires compris.
- **Zéro police externe et zéro CDN.** Le bloc du concurrent charge Google Fonts et une webfont d'icônes dans le corps de la page. Nos icônes sont des SVG en ligne, la CSS vit dans le `<style>` de chaque section.
- **Cohérence avec le reste de la fiche.** Sur le 184, la grille annonce deux chats, comme les bénéfices et la bande de la page, et non les quatre à cinq chats annoncés par le fabricant.
- **Le push passe par `push_sections.py`**, donc par `garde_gmc.py`, qui refuse toute chaîne de `interdits.py` vers n'importe quel thème. Les deux sections passent le garde aujourd'hui, elles doivent le passer après.
- **On ne relance aucun générateur.** `build_fiche.py`, `build_assemble.py` et les autres écrasent les patchs directs. Les sections se modifient à la main dans `sections/`.
- **Thème en ligne au 2026-09-20 : `200190951807`, « Avis 2026-09-17 ».** Les fichiers de `sections/` sont vérifiés identiques au live avant toute écriture.

---

### Tâche 1 : figer les données et les poser en métachamps

Les valeurs ont été extraites à la main des fiches publiées, en jugeant ce qui est une mesure, ce qui est une annonce du fabricant et ce qui est notre conseil. Aucun tri automatique ne sait faire cette distinction, donc le résultat entre dans le dépôt plutôt que d'être recalculé.

**Fichiers :**
- Créer : `build-theme/specs/grille-2026-09-20.json`
- Créer : `build-theme/specs_grille.py`
- Créer : `build-theme/test_specs_grille.py`

**Interfaces :**
- Produit : `specs_grille.py` expose `AXES` (tuple des six clés dans l'ordre d'affichage), `charger()` qui rend le dict du fichier de données, et `mutations(pid, fiche)` qui rend la liste des métachamps à écrire.
- Consommé par la tâche 2 : les clés de métachamps `specs.dimensions_grille`, `specs.matiere`, `specs.nb_chats`, `specs.profil_chat`, `specs.entretien_grille`, `specs.montage`, `specs.grille_note`.

> Les clés `dimensions_grille` et `entretien_grille` ne s'appellent pas `dimensions` ni `entretien` pour ne pas écraser `specs.dimensions`, encore lu par les treize autres fiches.

- [ ] **Étape 1 : écrire le fichier de données**

Créer `build-theme/specs/grille-2026-09-20.json` :

```json
{
  "le-massif": {
    "axes": {
      "dimensions_grille": {"valeur": "Hauteur réglable de 144 à 180 cm. Niche 53 × 30 cm. Colis de 88,5 × 47 × 29 cm, 22,2 kg", "source": "section ch-fiche.liquid, accordéon Dimensions"},
      "matiere": {"valeur": "Structure bois, poteaux gainés de sisal naturel, couchages en bouclette", "source": "section ch-fiche.liquid, accordéon Matières & entretien"},
      "profil_chat": {"valeur": "Chat qui grimpe et qui griffe, dans une pièce où l'arbre reste visible", "source": "notre conseil, appuyé sur la description"},
      "entretien_grille": {"valeur": "Brossage doux des couchages. Le sisal se remplace à l'unité", "source": "section ch-fiche.liquid et description"},
      "montage": {"valeur": "Pièces numérotées, une seule clé fournie. Sangle de fixation fournie pour le réglage à 180 cm", "source": "description du produit"}
    },
    "note": "Cotes et matières annoncées par le fabricant, relevées sur sa fiche technique. Le profil de chat est notre conseil."
  },
  "arbre-a-chat-184-cm-7-poteaux-sisal-2-condos-hamac": {
    "axes": {
      "dimensions_grille": {"valeur": "53 × 43 × 184 cm, 10 kg une fois monté", "source": "métachamp specs.dimensions"},
      "matiere": {"valeur": "Panneau de particules, revêtement peluche, poteaux sisal 100 % naturel", "source": "métachamp specs.matieres"},
      "nb_chats": {"valeur": "Deux chats, une niche fermée chacun", "source": "bénéfices et bande de la fiche"},
      "profil_chat": {"valeur": "Grimpeur, ou deux chats qui se partagent la hauteur", "source": "notre conseil, appuyé sur la bande de la fiche"},
      "entretien_grille": {"valeur": "Nettoyage localisé, les housses ne se retirent pas", "source": "métachamp specs.matieres"},
      "montage": {"valeur": "Visserie et notice fournies", "source": "métachamp fiche.offerts et description"}
    },
    "note": "Cotes et matières annoncées par le fabricant, relevées sur sa fiche technique le 28/08. Le nombre de chats et le profil sont notre conseil."
  },
  "arbre-a-chat-170-cm-multi-niveaux": {
    "axes": {
      "dimensions_grille": {"valeur": "Hauteur de 170 cm annoncés", "source": "métachamp specs.dimensions"},
      "matiere": {"valeur": "Poteaux habillés de sisal", "source": "description du produit"},
      "profil_chat": {"valeur": "Chat qui aime dominer la pièce", "source": "description du produit"},
      "entretien_grille": {"valeur": "Tapis lavable annoncé par le fabricant", "source": "métachamp specs.matieres"},
      "montage": {"valeur": "À faire soi-même, visserie fournie", "source": "description du produit"}
    },
    "note": "Le fabricant ne publie pas l'empreinte au sol ni le poids. Données relevées sur sa fiche technique le 30/08. Le profil de chat est notre conseil."
  },
  "arbre-a-chat-du-sol-au-plafond-5-niveaux": {
    "axes": {
      "dimensions_grille": {"valeur": "Hauteur réglable, la colonne se cale entre le sol et le plafond", "source": "description du produit"},
      "matiere": {"valeur": "Tronc et poteaux gainés de sisal", "source": "description du produit"},
      "profil_chat": {"valeur": "Chat d'appartement qui grimpe, quand la place manque au sol", "source": "description du produit"},
      "montage": {"valeur": "Se cale sans percer, se démonte et se règle de nouveau", "source": "description du produit"}
    },
    "note": "Le fabricant ne publie pas les cotes détaillées. Le profil de chat est notre conseil."
  },
  "arbre-a-chat-compact-2-configurations": {
    "axes": {
      "dimensions_grille": {"valeur": "71,8 cm de haut, base 38 × 27 cm. Niche 34 × 27 × 30 cm, plateau 37 × 30 cm", "source": "métachamp specs.dimensions"},
      "matiere": {"valeur": "Poteaux à gratter en sisal", "source": "description du produit"},
      "nb_chats": {"valeur": "Un chat adulte", "source": "description du produit"},
      "profil_chat": {"valeur": "Chat qui reste au sol, ou salon où un grand arbre ne passe pas", "source": "description du produit"},
      "montage": {"valeur": "Deux configurations selon la place, visserie fournie", "source": "description du produit"}
    },
    "note": "Cotes annoncées par le fabricant. Le profil de chat est notre conseil."
  },
  "arbre-a-chat-nid-ferme-entree-de-gamme": {
    "axes": {
      "matiere": {"valeur": "Feutre épais et bois", "source": "métachamp fiche.benefices et description"},
      "nb_chats": {"valeur": "Un chaton, ou un chat de petit gabarit", "source": "description du produit"},
      "profil_chat": {"valeur": "Chaton qui découvre, ou petit espace", "source": "description du produit"},
      "montage": {"valeur": "Modules qui s'empilent sur tenons de bois", "source": "métachamp fiche.benefices et fiche.offerts"}
    },
    "note": "Le fabricant ne publie pas les cotes. Le profil de chat est notre conseil."
  }
}
```

- [ ] **Étape 2 : écrire le test, qui doit échouer**

Créer `build-theme/test_specs_grille.py` :

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""La table de la grille Caracteristiques. Se lance seul ou sous pytest.

Ce qui doit tenir ici : aucune valeur sans provenance (c'est la seule barriere
contre une valeur inventee), aucun axe hors de la liste fermee, et aucune
chaine que le site a retiree.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from interdits import interdits_pour_push  # noqa: E402
from specs_grille import AXES, charger  # noqa: E402

GRILLE = charger()
ATTENDUES = {
    "le-massif": 5,
    "arbre-a-chat-184-cm-7-poteaux-sisal-2-condos-hamac": 6,
    "arbre-a-chat-170-cm-multi-niveaux": 5,
    "arbre-a-chat-du-sol-au-plafond-5-niveaux": 4,
    "arbre-a-chat-compact-2-configurations": 5,
    "arbre-a-chat-nid-ferme-entree-de-gamme": 4,
}


def test_les_six_fiches_sont_la_et_portent_le_nombre_d_axes_attendu():
    assert set(GRILLE) == set(ATTENDUES)
    for handle, n in ATTENDUES.items():
        assert len(GRILLE[handle]["axes"]) == n, handle


def test_aucun_axe_hors_de_la_liste_fermee():
    for handle, fiche in GRILLE.items():
        for cle in fiche["axes"]:
            assert cle in AXES, f"{handle} : axe inconnu {cle}"


def test_chaque_valeur_porte_une_valeur_et_une_provenance():
    """Sans provenance ecrite, rien ne distingue un releve d'une invention."""
    for handle, fiche in GRILLE.items():
        for cle, champ in fiche["axes"].items():
            assert champ["valeur"].strip(), f"{handle}.{cle} : valeur vide"
            assert champ["source"].strip(), f"{handle}.{cle} : source vide"


def test_chaque_fiche_renseignee_porte_sa_ligne_de_source():
    for handle, fiche in GRILLE.items():
        assert fiche["note"].strip(), f"{handle} : note de source vide"


def test_aucun_tiret_cadratin():
    for handle, fiche in GRILLE.items():
        textes = [c["valeur"] for c in fiche["axes"].values()] + [fiche["note"]]
        for t in textes:
            assert "\u2014" not in t, f"{handle} : tiret cadratin dans {t!r}"


def test_aucune_chaine_retiree_du_site():
    marqueurs = interdits_pour_push()
    for handle, fiche in GRILLE.items():
        textes = [c["valeur"] for c in fiche["axes"].values()] + [fiche["note"]]
        for t in textes:
            fautifs = [m for m in marqueurs if m in t]
            assert not fautifs, f"{handle} : {fautifs}"


def test_le_184_annonce_deux_chats_et_pas_le_chiffre_du_fabricant():
    """Coherence de page : les benefices et la bande du 184 disent deux chats.

    Le fabricant en annonce quatre a cinq. Servir les deux chiffres sur la meme
    page est exactement la contradiction traquee par l'audit du 15/09.
    """
    v = GRILLE["arbre-a-chat-184-cm-7-poteaux-sisal-2-condos-hamac"]["axes"]["nb_chats"]["valeur"]
    assert "eux chats" in v
    assert "4" not in v and "cinq" not in v


def test_aucune_valeur_ne_porte_de_note_chiffree_ni_de_diametre():
    """Ni note de stabilite, ni diametre de poteau, ni charge : non mesures."""
    for handle, fiche in GRILLE.items():
        for cle, champ in fiche["axes"].items():
            bas = champ["valeur"].lower()
            for mot in ("/10", "stabilité", "diamètre des poteaux", "supporte"):
                assert mot not in bas, f"{handle}.{cle} : {mot}"


if __name__ == "__main__":
    import pytest
    sys.exit(pytest.main([__file__, "-v"]))
```

- [ ] **Étape 3 : lancer le test, vérifier qu'il échoue**

```bash
cd "Niches/arbre-a-chat/build-theme" && python3 -m pytest test_specs_grille.py -q
```

Attendu : `ModuleNotFoundError: No module named 'specs_grille'`.

- [ ] **Étape 4 : écrire le script de pose**

Créer `build-theme/specs_grille.py` :

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Pose les metachamps de la grille Caracteristiques sur les six arbres.

La table vient de specs/grille-2026-09-20.json, jamais du code : une valeur de
fiche produit se relit, se date et se discute, un litteral perdu dans un script
ne se relit pas.

Sourcer ~/.shopify-ecombrain.env avant.
Usage : python3 specs_grille.py --dry-run
        python3 specs_grille.py
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402

RACINE = Path(__file__).parent
DONNEES = RACINE / "specs" / "grille-2026-09-20.json"

# Ordre d'affichage. Le snippet le rejoue tel quel.
AXES = ("dimensions_grille", "matiere", "nb_chats", "profil_chat", "entretien_grille", "montage")
CLE_NOTE = "grille_note"

DEFINITIONS = [
    (AXES[0], "Grille : dimensions"),
    (AXES[1], "Grille : matiere"),
    (AXES[2], "Grille : nombre de chats"),
    (AXES[3], "Grille : pour quel chat"),
    (AXES[4], "Grille : entretien"),
    (AXES[5], "Grille : montage"),
    (CLE_NOTE, "Grille : ligne de source"),
]

Q_DEFS = """
mutation($d: MetafieldDefinitionInput!) {
  metafieldDefinitionCreate(definition: $d) {
    createdDefinition { id key }
    userErrors { code message }
  }
}"""

Q_PRODUIT = """
query($h: String!) {
  products(first: 1, query: $h) { nodes { id handle } }
}"""

Q_SET = """
mutation($m: [MetafieldsSetInput!]!) {
  metafieldsSet(metafields: $m) {
    metafields { key }
    userErrors { field message }
  }
}"""


def charger():
    return json.loads(DONNEES.read_text(encoding="utf-8"))


def definir():
    """Cree les sept definitions. Une definition deja la rend TAKEN, on passe."""
    for cle, nom in DEFINITIONS:
        d = {"name": nom, "namespace": "specs", "key": cle,
             "type": "single_line_text_field", "ownerType": "PRODUCT"}
        r = gql(Q_DEFS, {"d": d})
        err = r["data"]["metafieldDefinitionCreate"]["userErrors"]
        etat = "deja la" if any(e["code"] == "TAKEN" for e in err) else ("cree" if not err else err)
        print(f"  definition specs.{cle} : {etat}")


def id_produit(handle):
    r = gql(Q_PRODUIT, {"h": f"handle:{handle}"})
    n = r["data"]["products"]["nodes"]
    if not n:
        raise SystemExit(f"produit introuvable : {handle}")
    return n[0]["id"]


def mutations(pid, fiche):
    """Les metachamps a ecrire pour une fiche. Un axe absent est ecrit vide,
    pour qu'une repasse efface ce qu'une passe precedente avait pose."""
    m = []
    for cle in AXES:
        champ = fiche["axes"].get(cle)
        m.append({"ownerId": pid, "namespace": "specs", "key": cle,
                  "type": "single_line_text_field",
                  "value": champ["valeur"] if champ else ""})
    m.append({"ownerId": pid, "namespace": "specs", "key": CLE_NOTE,
              "type": "single_line_text_field", "value": fiche["note"]})
    return m


def main():
    sec = "--dry-run" in sys.argv
    grille = charger()
    if not sec:
        definir()
    for handle, fiche in grille.items():
        n = len(fiche["axes"])
        if sec:
            print(f"{handle} : {n} axes")
            for cle in AXES:
                champ = fiche["axes"].get(cle)
                if champ:
                    print(f"    {cle:20} {champ['valeur']}")
            print(f"    {CLE_NOTE:20} {fiche['note']}")
            continue
        pid = id_produit(handle)
        r = gql(Q_SET, {"m": mutations(pid, fiche)})
        err = r["data"]["metafieldsSet"]["userErrors"]
        if err:
            raise SystemExit(f"{handle} : {err}")
        print(f"{handle} : {n} axes ecrits")


if __name__ == "__main__":
    main()
```

- [ ] **Étape 5 : lancer le test, vérifier qu'il passe**

```bash
cd "Niches/arbre-a-chat/build-theme" && python3 -m pytest test_specs_grille.py -q
```

Attendu : 8 tests passés.

- [ ] **Étape 6 : poser les métachamps pour de vrai**

```bash
cd "Niches/arbre-a-chat/build-theme" && bash ../../../_Scripts/shopify_token.sh && python3 specs_grille.py --dry-run && python3 specs_grille.py
```

Attendu : sept définitions créées, puis six lignes `… axes ecrits`.

- [ ] **Étape 7 : commit**

```bash
git add "Niches/arbre-a-chat/build-theme/specs/grille-2026-09-20.json" \
        "Niches/arbre-a-chat/build-theme/specs_grille.py" \
        "Niches/arbre-a-chat/build-theme/test_specs_grille.py"
git commit -m "data(arbre-a-chat): la table de la grille Caracteristiques, six fiches, provenance par valeur"
```

---

### Tâche 2 : le snippet de rendu et le câblage des quatre emplacements

**Fichiers :**
- Créer : `build-theme/snippets/ch-specs.liquid`
- Modifier : `build-theme/sections/ch-fiche-produit.liquid` (bloc desktop ligne 175, bloc mobile ligne 305, plus le `<style>` de la section)
- Modifier : `build-theme/sections/ch-fiche.liquid` (bloc desktop ligne 156, bloc mobile ligne 496, plus le `<style>` de la section)

**Interfaces :**
- Consomme : les sept métachamps de la tâche 1.
- Produit : un `<div class="ch-specs">` contenant `.ch-specs-grid` et `.ch-specs-note`. Rend une chaîne vide si les six axes sont vides. Les classes CSS sont consommées par le harnais de la tâche 3.

- [ ] **Étape 1 : écrire le snippet**

Créer `build-theme/snippets/ch-specs.liquid`. Il n'émet aucune CSS : elle vit dans le `<style>` de chaque section, sinon elle serait servie deux fois par page, les blocs desktop et mobile étant tous deux dans le DOM.

```liquid
{%- comment -%}
  Grille Caracteristiques. Un axe vide ne produit pas de carte : la grille
  raccourcit, elle n'ecrit jamais « non communique ». Regle Raji du 31/08.
  Appel : {%- render 'ch-specs', product: product -%} dans un capture, pour que
  l'appelant sache s'il y a quelque chose a envelopper dans un accordeon.
{%- endcomment -%}
{%- assign s = product.metafields.specs -%}
{%- assign n = 0 -%}
{%- if s.dimensions_grille != blank %}{% assign n = n | plus: 1 %}{% endif -%}
{%- if s.matiere != blank %}{% assign n = n | plus: 1 %}{% endif -%}
{%- if s.nb_chats != blank %}{% assign n = n | plus: 1 %}{% endif -%}
{%- if s.profil_chat != blank %}{% assign n = n | plus: 1 %}{% endif -%}
{%- if s.entretien_grille != blank %}{% assign n = n | plus: 1 %}{% endif -%}
{%- if s.montage != blank %}{% assign n = n | plus: 1 %}{% endif -%}
{%- if n > 0 -%}
{%- assign impair = n | modulo: 2 -%}
{%- assign rang = 0 -%}
<div class="ch-specs"><div class="ch-specs-grid">
{%- for axe in (1..6) -%}
  {%- case axe -%}
    {%- when 1 -%}{%- assign v = s.dimensions_grille -%}{%- assign lab = 'Dimensions' -%}{%- assign ic = 'regle' -%}
    {%- when 2 -%}{%- assign v = s.matiere -%}{%- assign lab = 'Matière' -%}{%- assign ic = 'matiere' -%}
    {%- when 3 -%}{%- assign v = s.nb_chats -%}{%- assign lab = 'Nombre de chats' -%}{%- assign ic = 'chats' -%}
    {%- when 4 -%}{%- assign v = s.profil_chat -%}{%- assign lab = 'Pour quel chat' -%}{%- assign ic = 'profil' -%}
    {%- when 5 -%}{%- assign v = s.entretien_grille -%}{%- assign lab = 'Entretien' -%}{%- assign ic = 'entretien' -%}
    {%- when 6 -%}{%- assign v = s.montage -%}{%- assign lab = 'Montage' -%}{%- assign ic = 'montage' -%}
  {%- endcase -%}
  {%- if v != blank -%}
    {%- assign rang = rang | plus: 1 -%}
    {%- assign pleine = '' -%}
    {%- if impair == 1 and rang == n %}{% assign pleine = ' ch-spec--full' %}{% endif -%}
    <div class="ch-spec{{ pleine }}"><span class="ch-spec-lab">
      {%- case ic -%}
        {%- when 'regle' -%}<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M2 8h20v8H2z"></path><path d="M6 8v3M10 8v3M14 8v3M18 8v3"></path></svg>
        {%- when 'matiere' -%}<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"><path d="M4 6h16M4 12h16M4 18h16"></path></svg>
        {%- when 'chats' -%}<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"><circle cx="8" cy="8" r="2.2"></circle><circle cx="16" cy="8" r="2.2"></circle><circle cx="5.5" cy="13.5" r="1.8"></circle><circle cx="18.5" cy="13.5" r="1.8"></circle><path d="M12 12.5c-2.6 0-4.5 2-4.5 4.2 0 1.6 1.3 2.3 2.6 1.9 1.3-.4 2.5-.4 3.8 0 1.3.4 2.6-.3 2.6-1.9 0-2.2-1.9-4.2-4.5-4.2z"></path></svg>
        {%- when 'profil' -%}<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M12 20s-7-4.3-7-9.2A4.1 4.1 0 0 1 12 8a4.1 4.1 0 0 1 7 2.8C19 15.7 12 20 12 20z"></path></svg>
        {%- when 'entretien' -%}<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M14.5 4.5a4 4 0 0 0-5.3 5.3L4 15v5h5l5.2-5.2a4 4 0 0 0 5.3-5.3l-2.8 2.8-2.2-2.2z"></path></svg>
        {%- when 'montage' -%}<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3l8 4.6v8.8L12 21l-8-4.6V7.6z"></path><circle cx="12" cy="12" r="2.6"></circle></svg>
      {%- endcase -%}
      {{ lab }}</span><span class="ch-spec-val">{{ v }}</span></div>
  {%- endif -%}
{%- endfor -%}
</div>
{%- if s.grille_note != blank -%}<p class="ch-specs-note">{{ s.grille_note }}</p>{%- endif -%}
</div>
{%- endif -%}
```

- [ ] **Étape 2 : ajouter la CSS dans les deux sections**

Dans `sections/ch-fiche-produit.liquid` et dans `sections/ch-fiche.liquid`, à la fin du `<style>` existant (celui qui porte déjà `.ch-det summary`), coller le même bloc :

```css
.ch-specs{padding-top:14px}
.ch-specs-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px}
.ch-spec{background:#FDFBF7;border:1px solid #EDE3D3;border-radius:11px;padding:12px 13px}
.ch-spec--full{grid-column:1/-1}
.ch-spec-lab{display:flex;align-items:center;gap:7px;font-size:10.5px;letter-spacing:.07em;text-transform:uppercase;color:#8A7860;font-weight:600;margin-bottom:5px}
.ch-spec-lab svg{width:15px;height:15px;flex-shrink:0;color:#A08A6C}
.ch-spec-val{font-size:14.5px;line-height:1.4;color:#2B1F14;display:block}
.ch-specs-note{font-size:11.5px;color:#8A7860;font-style:italic;margin:12px 0 0;line-height:1.45}
@media(max-width:749px){
  .ch-specs-grid{display:block}
  .ch-spec{background:none;border:none;border-radius:0;padding:11px 0;border-bottom:1px solid #F0E7D9;display:grid;grid-template-columns:20px 1fr;column-gap:9px;row-gap:2px}
  .ch-spec:last-child{border-bottom:none}
  .ch-spec-lab{grid-column:1/-1;display:grid;grid-template-columns:20px 1fr;column-gap:9px;align-items:center;text-transform:none;letter-spacing:0;font-size:13px;font-weight:400;margin-bottom:0}
  .ch-spec-val{grid-column:1/-1;margin-left:29px;font-weight:500}
}
```

- [ ] **Étape 3 : câbler les quatre emplacements**

Le geste est le même aux quatre endroits : envelopper les deux accordéons existants dans un `if`, et poser le nouvel accordéon dans la branche qui a des données. Les treize autres fiches tombent dans le `else` et ne changent pas d'un octet.

Dans `sections/ch-fiche-produit.liquid`, bloc desktop, remplacer les deux `<details>` « Dimensions annoncées par le fabricant » et « Matières &amp; entretien » par :

```liquid
{%- capture specs_html -%}{%- render 'ch-specs', product: product -%}{%- endcapture -%}
{%- if specs_html != blank -%}
<details class="ch-det" style="border-bottom: 1px solid #E2D7C3; padding: 18px 4px; display: block;"><summary><div style="display: flex; justify-content: space-between; align-items: center; gap: 14px;"><span style="font-size: 15px; font-weight: 700;">Caractéristiques</span><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#2B1F14" stroke-width="2" stroke-linecap="round" style="flex-shrink: 0;"><path d="M6 9l6 6 6-6"></path></svg></div></summary>{{ specs_html }}</details>
{%- else -%}
{{ les deux <details> d'origine, deplaces ici tels quels, aucun octet modifie }}
{%- endif -%}
```

Dans le bloc mobile de la même section, idem, avec `padding: 18px 2px`, `font-size: 16px` et un chevron de 20 px, pour coller au reste des accordéons mobiles.

Dans `sections/ch-fiche.liquid`, mêmes deux gestes, sur les accordéons intitulés « Dimensions » et « Matières &amp; entretien ». Attention : le `Dimensions` du Massif porte aujourd'hui l'attribut `open`, sur desktop comme sur mobile. Le nouvel accordéon ne le porte pas, conformément au choix de Raji du 20/09.

- [ ] **Étape 4 : contrôler la syntaxe Liquid avant de pousser**

```bash
cd "Niches/arbre-a-chat/build-theme" && python3 - <<'PY'
from pathlib import Path
for f in ("sections/ch-fiche-produit.liquid", "sections/ch-fiche.liquid", "snippets/ch-specs.liquid"):
    c = Path(f).read_text(encoding="utf-8")
    ouv, fer = c.count("{%- if"), c.count("{%- endif") + c.count("{% endif %}")
    print(f, "| if:", c.count("{% if") + ouv, "| endif:", fer, "| capture:", c.count("capture specs_html"))
PY
```

Attendu : autant de `endif` que de `if`, et deux `capture specs_html` par section.

- [ ] **Étape 5 : commit**

```bash
git add "Niches/arbre-a-chat/build-theme/snippets/ch-specs.liquid" \
        "Niches/arbre-a-chat/build-theme/sections/ch-fiche-produit.liquid" \
        "Niches/arbre-a-chat/build-theme/sections/ch-fiche.liquid"
git commit -m "feat(arbre-a-chat): accordeon Caracteristiques en grille, repli sur les accordeons d'origine sans metachamp"
```

---

### Tâche 3 : le harnais, puis le push

Un harnais qui lit le thème ne prouve rien : le 15/09 a montré qu'un contrôle peut être vert sur du vide. Celui-ci lit les **pages servies**, et il vérifie autant ce qui doit apparaître que ce qui ne doit pas bouger.

**Fichiers :**
- Créer : `build-theme/verif_specs.py`

**Interfaces :**
- Consomme : `specs_grille.charger()` pour connaître les valeurs attendues, `interdits.interdits_pour_push()` pour les chaînes bannies.

- [ ] **Étape 1 : écrire le harnais**

Créer `build-theme/verif_specs.py` :

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Controle de la grille Caracteristiques, sur les pages reellement servies.

Sept controles, un par facon de se tromper sans le voir :

  1. les six arbres servent un bloc .ch-specs, et un seul par rendu visible.
  2. chaque valeur du fichier de donnees se retrouve MOT POUR MOT dans la page.
     Une valeur reecrite en Liquid ou tronquee par une entite HTML sort ici.
  3. le nombre de cartes servies egale le nombre d'axes renseignes. Une carte
     de moins passerait inapercue, la grille etant deja de longueur variable.
  4. aucune page ne sert « non communique », « non renseigne » ni « a venir ».
  5. les treize autres fiches servent TOUJOURS leurs accordeons d'origine et
     AUCUN bloc .ch-specs. C'est le controle du repli, celui qui dit qu'on n'a
     rien casse ailleurs.
  6. aucune page ne charge de police ou d'icone externe depuis le bloc :
     ni fonts.googleapis, ni tabler-icons, ni jsdelivr.
  7. les deux anciens intitules d'accordeon ont disparu des six arbres, sinon
     la fiche porte deux fois la meme donnee.

Sourcer ~/.shopify-ecombrain.env avant.
Usage : python3 verif_specs.py
"""
import re
import sys
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from specs_grille import charger  # noqa: E402

BOUTIQUE = "https://chateliers.com"
AUTRES = [
    "griffoir-vertical-42-cm-base-stable", "griffoir-mural-sisal-forme-feuille",
    "griffoir-mural-sisal-forme-souris", "planche-murale-sisal-lot-de-2",
    "parcours-mural-3-elements", "parcours-mural-5-elements", "hamac-mural",
    "herbe-a-chat-sechee", "jouet-a-macher-a-lherbe-a-chat",
    "poteau-sisal-de-rechange", "poteau-sisal-de-rechange-vert",
    "poteau-sisal-de-rechange-brun", "poteau-jute-de-rechange",
]
EXTERNES = ("fonts.googleapis", "tabler-icons", "cdn.jsdelivr.net")
AVEUX = ("non communiqué", "non renseigné", "à venir", "non mesuré")


def page(handle):
    req = urllib.request.Request(
        f"{BOUTIQUE}/products/{handle}",
        headers={"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)"})
    with urllib.request.urlopen(req, timeout=40) as r:
        if r.status != 200:
            raise SystemExit(f"{handle} : HTTP {r.status}")
        h = r.read().decode("utf-8", "replace")
    if len(h) < 50000 or "Verifying your connection" in h:
        raise SystemExit(f"{handle} : page de {len(h)} octets, storefront en throttle, relancer plus tard")
    return h


def sans_entites(t):
    return (t.replace("&times;", "×").replace("&amp;", "&")
             .replace("&#39;", "'").replace("&rsquo;", "'").replace("&nbsp;", " "))


def main():
    grille = charger()
    echecs = []
    for handle, fiche in grille.items():
        h = sans_entites(page(handle))
        blocs = h.count('class="ch-specs"')
        if blocs == 0:
            echecs.append(f"{handle} : aucun bloc ch-specs")
            continue
        cartes = len(re.findall(r'class="ch-spec(?: ch-spec--full)?"', h))
        attendu = len(fiche["axes"]) * blocs
        if cartes != attendu:
            echecs.append(f"{handle} : {cartes} cartes servies, {attendu} attendues")
        for cle, champ in fiche["axes"].items():
            if sans_entites(champ["valeur"]) not in h:
                echecs.append(f"{handle}.{cle} : valeur absente de la page")
        if sans_entites(fiche["note"]) not in h:
            echecs.append(f"{handle} : ligne de source absente")
        for mot in AVEUX:
            if mot in h.lower():
                echecs.append(f"{handle} : aveu d'ignorance servi ({mot})")
        for e in EXTERNES:
            if e in h:
                echecs.append(f"{handle} : ressource externe {e}")
        for titre in ("Dimensions annoncées par le fabricant", "Matières &amp; entretien", "Matières & entretien"):
            if titre in h:
                echecs.append(f"{handle} : ancien accordeon « {titre} » encore servi")
        print(f"  {handle} : {blocs} bloc(s), {cartes} cartes")
    for handle in AUTRES:
        h = page(handle)
        if 'class="ch-specs"' in h:
            echecs.append(f"{handle} : bloc ch-specs servi alors que la fiche n'a pas de donnees")
        if "Dimensions annonc" not in h and "Mati" not in h:
            echecs.append(f"{handle} : accordeons d'origine disparus")
        print(f"  {handle} : repli OK")
    if echecs:
        print("\nECHECS :")
        for e in echecs:
            print("  -", e)
        raise SystemExit(1)
    print("\n19 fiches, tout est conforme.")


if __name__ == "__main__":
    main()
```

- [ ] **Étape 2 : pousser vers un thème d'aperçu, pas vers le live**

```bash
cd "Niches/arbre-a-chat/build-theme" && bash ../../../_Scripts/shopify_token.sh
python3 - <<'PY'
from shopify import gql
r = gql("""mutation($id: ID!, $n: String!) { themeDuplicate(id: $id, name: $n) { job { id done } userErrors { message } } }""",
        {"id": "gid://shopify/OnlineStoreTheme/200190951807", "n": "Apercu caracteristiques 2026-09-20"})
print(r)
PY
```

`themeDuplicate` est asynchrone : attendre que le job soit `done` avant de pousser, sinon la copie écrase les fichiers poussés.

- [ ] **Étape 3 : pousser les trois fichiers vers l'aperçu**

```bash
cd "Niches/arbre-a-chat/build-theme" && python3 push_sections.py --theme=<ID_APERCU> \
  snippets/ch-specs.liquid sections/ch-fiche-produit.liquid sections/ch-fiche.liquid
```

Attendu : trois `upsertedThemeFiles`, zéro `userErrors`, et aucun refus de `garde_gmc.py`.

- [ ] **Étape 4 : contrôler à l'oeil sur l'aperçu, desktop et mobile**

```bash
cd "Niches/arbre-a-chat/build-theme" && python3 - <<'PY'
import sys, time
sys.path.insert(0, "../../../_Scripts")
from cdp_headless import Chrome
c = Chrome(port=9421, profile="/tmp/cdp-specs-apercu")
try:
    for handle in ("le-massif", "arbre-a-chat-184-cm-7-poteaux-sisal-2-condos-hamac", "arbre-a-chat-nid-ferme-entree-de-gamme"):
        for w, h, mob, nom in ((1440, 900, False, "desktop"), (390, 844, True, "mobile")):
            c.emulate(w, h, dpr=2 if not mob else 3, mobile=mob)
            c.goto(f"https://chateliers.com/products/{handle}?preview_theme_id=<ID_APERCU>", wait=6)
            print(handle, nom, c.js("document.querySelectorAll('.ch-spec').length + ' cartes'"))
            c.js("const d=[...document.querySelectorAll('details')].find(x=>x.textContent.includes('Caractéristiques')); if(d){d.open=true; d.scrollIntoView({block:'center'})}; 1")
            time.sleep(1.2)
            c.shot(f"maquette-specs/live-{handle[:14]}-{nom}.png")
finally:
    c.close()
PY
```

Une seule navigation par fiche et par viewport : le storefront étrangle les rechargements en rafale et sert une page de 8 Ko sans erreur.

- [ ] **Étape 5 : publier sur le thème en ligne, une fois l'aperçu validé par Raji**

```bash
cd "Niches/arbre-a-chat/build-theme" && grep -c "ch-specs" sections/ch-fiche-produit.liquid sections/ch-fiche.liquid
python3 push_sections.py snippets/ch-specs.liquid sections/ch-fiche-produit.liquid sections/ch-fiche.liquid
```

Le `grep` avant le push n'est pas décoratif : une session parallèle peut avoir réécrit les sections entre l'aperçu et la publication.

- [ ] **Étape 6 : lancer le harnais sur le live**

```bash
cd "Niches/arbre-a-chat/build-theme" && python3 verif_specs.py
```

Attendu : `19 fiches, tout est conforme.` Si une valeur ressort absente, il s'agit presque toujours d'une entité HTML non couverte par `sans_entites`, pas d'une donnée manquante : vérifier avant de toucher au contenu. Un push peut aussi rester invisible pendant quelques minutes, repousser le même fichier débloque.

- [ ] **Étape 7 : commit**

```bash
git add "Niches/arbre-a-chat/build-theme/verif_specs.py" "Niches/arbre-a-chat/build-theme/maquette-specs/"
git commit -m "test(arbre-a-chat): harnais de la grille Caracteristiques, sept controles sur pages servies"
```

---

## Ce que ce plan ne fait pas

- **Les treize autres fiches.** Elles gardent leurs accordéons. Les étendre revient à remplir sept métachamps de plus, sans toucher au code.
- **Le diamètre des poteaux, la charge supportée, une note de stabilité.** Non mesurés, donc non publiés. Il faudra une commande test et un mètre.
- **La frise de livraison datée du concurrent.** Payments est inactif, aucune expédition n'a été mesurée, les trois délais sont en jeton.
- **Le pavé « Préparé à la commande » que Raji veut retirer.** Sujet séparé, ouvert le 20/09.
- **`aggregateRating` et `FAQPage`**, les deux trous SEO relevés en face comme chez nous. `interdits.py` bannit `aggregateRating` tant qu'aucun client n'a écrit.
