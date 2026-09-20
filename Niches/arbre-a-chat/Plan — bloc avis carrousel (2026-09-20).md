# Bloc avis en carrousel, six cartes homogènes

> **Pour un agent exécutant :** SOUS-SKILL REQUIS : `superpowers:executing-plans`. Les étapes se cochent (`- [ ]`).

**But :** le bloc avis de chaque fiche passe de trois cartes empilées à un carrousel de six, chaque carte portant sa photo en haut dans un cadre identique, et aucune ne portant une phrase qui freine l'achat.

**Approche :** trois couches indépendantes. Les **données** (quels avis, quelle photo sur quelle carte) sont figées dans un fichier de sélection versionné, produit et vérifié hors ligne. Le **script de pose** `avis_metachamps.py` lit cette sélection et écrit les métachamps. Le **rendu** `snippets/ch-avis.liquid` ne sait rien de tout ça : il affiche ce que le métachamp porte, une à six cartes, sans JavaScript sur mobile.

**Pile :** Liquid (thème Horizon), Python 3 sans dépendance externe, Admin GraphQL API 2025-07.

**Spec :** décisions prises avec Raji le 2026-09-20, maquette validée sur https://claude.ai/artifact/BfXoz3jW2hLZ8LTyAZJmR5 (artboards « Le Massif, 6 cartes », « Compact, vignettes étirées », « Herbe à chat, sans photo », « Avant / après », « Desktop »).

## Contraintes globales

- **Aucun texte d'avis n'est retouché.** Un avis qui freine se remplace, jamais ne se tronque. Le texte est recopié depuis `avis/releve-2026-09-20.json` par le code, jamais par un humain ni un agent : une recopie perd les espaces insécables sans que rien ne le signale (constaté le 20/09 sur le 184 cm).
- **Zéro tiret cadratin** dans tout ce qui est écrit, code et commentaires compris.
- **Gate HALAL** : zéro chiffre ou avis inventé, zéro fausse urgence, aucune femme et aucun visage d'homme sur les images.
- **Cadre photo : 3/4 portrait**, `object-fit: cover`, photo en haut de carte.
- **Seuil de netteté : 560 px utiles**, où utile vaut `min(largeur, hauteur x 3/4)`. En dessous, la vignette est étirée. Raji l'a accepté explicitement pour le compact, le nid fermé, les poteaux et le hamac.
- **Texte pincé à 4 lignes** (`-webkit-line-clamp: 4`), pour que toutes les cartes d'une fiche aient la même hauteur.
- **Le push ne doit pas réintroduire** les chaînes bannies de `interdits.py`. `garde_gmc.py` refuse tout fichier fautif, vers n'importe quel thème.
- **Nombre de cartes par fiche**, tel que la réserve le permet : 6 sur le Massif, le 184, le 170, le sol-plafond, le compact, l'herbe et le jouet ; 5 sur les quatre poteaux ; 2 sur le nid fermé ; 1 sur le hamac mural.

---

### Tâche 1 : figer la sélection dans le dépôt

La sélection vit aujourd'hui dans un scratchpad de session. Elle doit entrer dans le dépôt, sinon elle meurt avec la session et plus personne ne peut rejouer la pose.

**Fichiers :**
- Créer : `build-theme/avis/selection-2026-09-20.json`
- Créer : `build-theme/test_avis_selection.py`

- [ ] **Étape 1 : écrire le test qui tient la sélection**

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""La selection d'avis affiches. Se lance seul ou sous pytest."""
import json
import sys
from pathlib import Path

RACINE = Path(__file__).parent
SELECTION = json.loads((RACINE / "avis" / "selection-2026-09-20.json").read_text())
RELEVE = json.loads((RACINE / "avis" / "releve-2026-09-20.json").read_text())


def test_chaque_texte_est_identique_au_releve_caractere_pour_caractere():
    """Le seul controle qui compte : une citation amputee est une fausse citation."""
    for handle, cartes in SELECTION.items():
        pool = RELEVE["produits"][handle]["avis"]
        for c in cartes:
            assert c["texte"] == pool[c["index"]]["texte"], f"{handle}[{c['index']}]"


def test_aucune_fiche_ne_depasse_six_cartes():
    for handle, cartes in SELECTION.items():
        assert 1 <= len(cartes) <= 6, f"{handle} : {len(cartes)} cartes"


def test_aucun_avis_ne_revient_deux_fois_sur_une_fiche():
    for handle, cartes in SELECTION.items():
        index = [c["index"] for c in cartes]
        assert len(index) == len(set(index)), handle


def test_toutes_les_fiches_du_releve_sont_couvertes():
    assert set(SELECTION) == set(RELEVE["produits"])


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

- [ ] **Étape 2 : lancer le test, il doit échouer**

Lancer : `python3 test_avis_selection.py`
Attendu : ECHEC, `FileNotFoundError` sur `avis/selection-2026-09-20.json`.

- [ ] **Étape 3 : copier la sélection du scratchpad vers le dépôt**

```bash
cp "/private/tmp/claude-501/-Users-rajirahoui-Documents-Ecom-Brain/ba22d8fa-7f9f-4dce-ac5b-1ce454a0a009/scratchpad/selection.json" \
   "avis/selection-2026-09-20.json"
```

- [ ] **Étape 4 : lancer le test, il doit passer**

Lancer : `python3 test_avis_selection.py`
Attendu : 0 echec(s), quatre tests ok.

- [ ] **Étape 5 : commit**

```bash
git add "Niches/arbre-a-chat/build-theme/avis/selection-2026-09-20.json" \
        "Niches/arbre-a-chat/build-theme/test_avis_selection.py"
git commit -m "data(arbre-a-chat): six avis retenus par fiche, sans reserve, verbatim du releve du 20/09"
```

---

### Tâche 2 : l'appariement d'une photo à chaque carte

**Fichiers :**
- Modifier : `build-theme/avis_metachamps.py`
- Créer : `build-theme/test_avis_appariement.py`

**Interfaces :**
- Produit : `apparier(retenues, avis) -> list[str]`, où `retenues` est le dict `{nom_de_fichier: url}` de `avis/photos/urls.json` pour une fiche, et `avis` la liste des cartes de la sélection (chacune portant sa clé `photos`, les urls source de son auteur). Rend une url par carte, chaîne vide quand il n'y a plus de photo.

- [ ] **Étape 1 : écrire le test qui tient l'appariement**

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""L'appariement d'une photo a chaque carte d'avis.

La regle qui compte est la premiere : un avis qui dit « mon chat sur la photo »
doit recevoir SA photo, sinon la page ment. Constate le 20/09 sur le hamac
mural, dont les trois photos retenues appartiennent toutes a l'unique avis
affichable.
"""
import hashlib
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from avis_metachamps import apparier  # noqa: E402


def nom(url):
    return hashlib.sha1(url.encode()).hexdigest()[:10] + ".jpg"


def test_un_avis_recoit_sa_propre_photo_quand_elle_est_retenue():
    sienne = "https://source/a.jpg"
    retenues = {nom(sienne): "https://cdn/ch-avis-a-750.jpg"}
    sortie = apparier(retenues, [{"photos": [sienne]}])
    assert sortie == ["https://cdn/ch-avis-a-750.jpg"]


def test_un_avis_sans_photo_a_lui_recoit_la_plus_nette_restante():
    retenues = {"x.jpg": "https://cdn/ch-avis-x-384.jpg",
                "y.jpg": "https://cdn/ch-avis-y-750.jpg"}
    sortie = apparier(retenues, [{"photos": []}])
    assert sortie == ["https://cdn/ch-avis-y-750.jpg"]


def test_la_photo_d_un_auteur_n_est_pas_donnee_a_quelqu_un_d_autre():
    """L'avis sans photo passe en premier : il ne doit pas prendre celle du second."""
    sienne = "https://source/b.jpg"
    retenues = {nom(sienne): "https://cdn/ch-avis-b-750.jpg",
                "z.jpg": "https://cdn/ch-avis-z-562.jpg"}
    sortie = apparier(retenues, [{"photos": []}, {"photos": [sienne]}])
    assert sortie == ["https://cdn/ch-avis-z-562.jpg", "https://cdn/ch-avis-b-750.jpg"]


def test_une_photo_ne_sert_jamais_deux_fois():
    retenues = {"x.jpg": "https://cdn/ch-avis-x-750.jpg"}
    sortie = apparier(retenues, [{"photos": []}, {"photos": []}])
    assert sortie == ["https://cdn/ch-avis-x-750.jpg", ""]


def test_sans_aucune_photo_les_cartes_restent_du_texte():
    assert apparier({}, [{"photos": []}, {"photos": []}]) == ["", ""]


def main():
    echecs = 0
    for nom_test, fn in sorted(globals().items()):
        if nom_test.startswith("test_") and callable(fn):
            try:
                fn()
                print("ok   ", nom_test)
            except Exception as e:  # noqa: BLE001
                echecs += 1
                print("ECHEC", nom_test, repr(e))
    print(f"{echecs} echec(s)")
    return 1 if echecs else 0


if __name__ == "__main__":
    sys.exit(main())
```

- [ ] **Étape 2 : lancer le test, il doit échouer**

Lancer : `python3 test_avis_appariement.py`
Attendu : ECHEC, `ImportError: cannot import name 'apparier'`.

**Note :** `avis_metachamps.py` se termine par `sys.exit(main())`, donc l'importer l'exécute. Avant toute autre chose, remplacer cette ligne par `if __name__ == "__main__":` + `sys.exit(main())`. Le même piège a fait tourner une collecte non désirée le 20/09.

- [ ] **Étape 3 : écrire `apparier` dans `avis_metachamps.py`**

```python
def definition_utile(url):
    """Largeur servie une fois la photo posee dans le cadre 3/4 de la carte.
    Le nom du fichier televerse la porte : ch-avis-<handle>-<cle>-<largeur>.jpg."""
    m = re.search(r"-(\d+)\.jpg", url)
    return int(m.group(1)) if m else 0


def apparier(retenues, avis):
    """Une photo par carte. Regle 1 : celle de SON auteur, quand l'une des
    siennes a ete retenue a la revue a l'oeil. Un avis qui dit « mon chat sur
    la photo » devient alors vrai, au lieu de coiffer la photo d'un inconnu.
    Regle 2 : les cartes restantes prennent la plus nette encore libre.

    Les deux passes sont separees, et dans cet ordre : une seule passe donnerait
    la photo d'un auteur a la carte qui le precede.
    """
    libres = sorted(retenues.values(), key=definition_utile, reverse=True)
    sortie = []
    for a in avis:
        sienne = ""
        for u in a.get("photos", []):
            cle = hashlib.sha1(u.encode()).hexdigest()[:10] + ".jpg"
            if cle in retenues and retenues[cle] in libres:
                sienne = retenues[cle]
                libres.remove(sienne)
                break
        sortie.append(sienne)
    return [s or (libres.pop(0) if libres else "") for s in sortie]
```

Ajouter en tête du fichier : `import hashlib` et `import re`.

- [ ] **Étape 4 : lancer le test, il doit passer**

Lancer : `python3 test_avis_appariement.py`
Attendu : 0 echec(s), cinq tests ok.

- [ ] **Étape 5 : commit**

```bash
git add "Niches/arbre-a-chat/build-theme/avis_metachamps.py" \
        "Niches/arbre-a-chat/build-theme/test_avis_appariement.py"
git commit -m "feat(arbre-a-chat): chaque carte d'avis recoit la photo de son propre auteur quand elle existe"
```

---

### Tâche 3 : poser six avis par fiche

**Fichiers :**
- Modifier : `build-theme/avis_metachamps.py`

**Interfaces :**
- Consomme : `apparier` de la tâche 2, `avis/selection-2026-09-20.json` de la tâche 1.
- Produit : le métachamp `fiche.avis` porte désormais jusqu'à six entrées, chacune avec `texte`, `pays`, `date`, `etoiles`, `traduit`, `photo`.

- [ ] **Étape 1 : remplacer le choix des avis par la lecture de la sélection**

`MAX_AVIS` passe de 3 à 6. Le bloc qui classe et décale les avis (tri par étoiles, plancher de longueur, rotation entre fiches sœurs) disparaît : la sélection du 20/09 a été faite avis par avis, avec contrôle du sens de chaque phrase, ce qu'un tri ne sait pas faire. `ECARTES` et `a_ecarter()` disparaissent aussi, pour la même raison, et parce que laisser deux mécanismes de filtrage en place ferait diverger le fichier de sélection et ce qui est posé.

```python
MAX_AVIS = 6
SELECTION = AVIS / "selection-2026-09-20.json"
```

Dans `main()`, à la place du classement :

```python
    selection = json.loads(SELECTION.read_text())
    ...
    for handle, p in releve["produits"].items():
        n = produits.get(handle)
        if not n:
            absents.append(handle)
            continue
        retenues = urls.get(handle, {})
        cartes = selection.get(handle, [])[:MAX_AVIS]
        # Le texte vient du RELEVE, jamais de la selection : c'est le releve qui
        # fait foi, et une recopie perd les espaces insecables en silence.
        pool = p["avis"]
        photos = apparier(retenues, [pool[c["index"]] for c in cartes])
        choisis = []
        for c, photo in zip(cartes, photos):
            a = pool[c["index"]]
            choisis.append({"texte": a["texte"], "pays": a["pays"], "date": a["date"],
                            "etoiles": a["etoiles"], "traduit": a["traduit"], "photo": photo})
```

- [ ] **Étape 2 : essai à blanc**

Lancer : `python3 avis_metachamps.py`
Attendu : treize lignes, `6 avis` sur le Massif, le 184, le 170, le sol-plafond, le compact, l'herbe et le jouet ; `5 avis` sur les quatre poteaux ; `2 avis` sur le nid fermé ; `1 avis` sur le hamac. Aucune ligne `ecarte`. Se termine par `Essai a blanc.`

- [ ] **Étape 3 : écrire les métachamps**

Lancer : `python3 avis_metachamps.py --ecrire`
Attendu : `Ecrit.` puis `Relecture : conforme`.

- [ ] **Étape 4 : commit**

```bash
git add "Niches/arbre-a-chat/build-theme/avis_metachamps.py"
git commit -m "feat(arbre-a-chat): six avis par fiche, lus dans la selection figee au lieu d'un tri"
```

---

### Tâche 4 : le rendu en carrousel

**Fichiers :**
- Modifier : `build-theme/snippets/ch-avis.liquid`

La tête du bloc (note, ventilation, compteur) ne bouge pas : elle est déjà juste, et c'est elle qui porte l'honnêteté du bloc. Seule la grille de cartes devient un rail.

- [ ] **Étape 1 : sauvegarder le fichier en ligne avant d'y toucher**

```bash
mkdir -p backup-avis-2026-09-20
python3 - <<'PY'
import sys, pathlib; sys.path.insert(0, '.')
from shopify import gql
Q = """query($id:ID!,$f:[String!]){ theme(id:$id){ files(first:10, filenames:$f){nodes{
 filename body{ ... on OnlineStoreThemeFileBodyText { content } } }}}}"""
d = gql(Q, {"id": "gid://shopify/OnlineStoreTheme/200190951807", "f": ["snippets/ch-avis.liquid"]})
for f in d["data"]["theme"]["files"]["nodes"]:
    pathlib.Path("backup-avis-2026-09-20", pathlib.Path(f["filename"]).name).write_text(f["body"]["content"])
    print("sauve :", f["filename"])
PY
```

Attendu : `sauve : snippets/ch-avis.liquid`.

- [ ] **Étape 2 : remplacer la grille de cartes par le rail**

Le bloc `<div class="ch-avis-cartes" ...>` et sa boucle deviennent :

```liquid
    <div class="ch-avis-rail" style="display: flex; gap: 12px; overflow-x: auto; scroll-snap-type: x mandatory; padding: 2px 16px; margin: 0 -16px;">
      {%- for a in ch_a.avis -%}
      <div class="ch-avis-carte" style="flex-shrink: 0; width: 280px; scroll-snap-align: start; border: 1px solid #E2D7C3; border-radius: 14px; background: #FDFBF7; overflow: hidden; display: flex; flex-direction: column;">
        {%- if a.photo != blank -%}
        <img src="{{ a.photo }}&width=560"
             srcset="{{ a.photo }}&width=280 280w, {{ a.photo }}&width=560 560w, {{ a.photo }}&width=750 750w"
             sizes="(max-width: 767px) 280px, 296px"
             alt="Photo d'un acheteur du même produit chez notre fournisseur"
             width="280" height="373" loading="lazy" decoding="async"
             style="width: 100%; aspect-ratio: 3 / 4; object-fit: cover; display: block; background: #EDE4D3;">
        {%- endif -%}
        <div style="padding: 14px; display: flex; flex-direction: column; gap: 8px;">
          <div style="display: flex; gap: 2px;">
            {%- for i in (1..5) -%}
              {%- if i <= a.etoiles -%}
            <svg width="15" height="15" viewBox="0 0 24 24" fill="#B4532A" aria-hidden="true"><path d="M12 2l3 6.5 7 .8-5.2 4.7 1.4 6.9L12 17.5 5.8 20.9l1.4-6.9L2 9.3l7-.8z"></path></svg>
              {%- else -%}
            <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="#C9A98F" stroke-width="1.6" aria-hidden="true"><path d="M12 2l3 6.5 7 .8-5.2 4.7 1.4 6.9L12 17.5 5.8 20.9l1.4-6.9L2 9.3l7-.8z"></path></svg>
              {%- endif -%}
            {%- endfor -%}
          </div>
          <p class="ch-avis-texte" style="font-size: 14px; line-height: 1.5; color: #2B1F14; margin: 0;">{{ a.texte }}</p>
        </div>
      </div>
      {%- endfor -%}
    </div>
```

Et dans le `<style>` en fin de snippet, ajouter :

```css
  /* Le rail defile au doigt sur mobile et a la molette sur desktop. Pas de
     JavaScript : le defilement natif suffit, et la page n'a rien a charger. */
  .ch-avis-rail { scrollbar-width: none; -ms-overflow-style: none; }
  .ch-avis-rail::-webkit-scrollbar { display: none; }
  /* Quatre lignes, pour que toutes les cartes d'une fiche aient la meme hauteur
     quelle que soit la longueur de l'avis. */
  .ch-avis-texte { display: -webkit-box; -webkit-box-orient: vertical; -webkit-line-clamp: 4; overflow: hidden; }
  @media (min-width: 768px) { .ch-avis-carte { width: 296px !important; } }
```

La règle `@media (max-width: 767px) { .ch-avis-cartes { grid-template-columns: 1fr !important; } }` disparaît, la classe n'existant plus.

- [ ] **Étape 3 : pousser sur le thème en ligne**

```bash
python3 push_sections.py snippets/ch-avis.liquid
```

Attendu : `theme : Avis 2026-09-17`, puis `snippets/ch-avis.liquid` poussé, zéro `userErrors`. Si `garde_gmc` refuse le fichier, lire les chaînes fautives qu'il nomme et les retirer du snippet plutôt que de forcer.

- [ ] **Étape 4 : vérifier que le storefront sert bien le nouveau rendu**

```bash
curl -s "https://chateliers.com/products/le-massif" | grep -c "ch-avis-rail"
```

Attendu : au moins 1. Si 0, republier le même fichier : un push reste parfois invisible jusqu'au second (constaté le 15/09, 8 minutes de décalage).

- [ ] **Étape 5 : commit**

```bash
git add "Niches/arbre-a-chat/build-theme/snippets/ch-avis.liquid" \
        "Niches/arbre-a-chat/build-theme/backup-avis-2026-09-20"
git commit -m "feat(arbre-a-chat): bloc avis en carrousel, photo 3/4 en haut, texte pince a quatre lignes"
```

---

### Tâche 5 : contrôle sur le site réel

**Fichiers :**
- Créer : `build-theme/verif_avis.py`

- [ ] **Étape 1 : écrire le harnais**

Il contrôle, pour chaque fiche ACTIVE portant le métachamp, que la page servie montre le rail, le bon nombre de cartes, et que chaque texte affiché est bien celui du relevé. Un harnais qui ne vérifie que la présence d'un marqueur ne vérifie rien : le contrôle porte sur le contenu.

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Controle le bloc avis sur les pages reellement servies.

Un marqueur present ne prouve rien : ce harnais compte les cartes et relit
chaque texte affiche contre le releve. Il lit aussi le code HTTP avant de
conclure, un 429 de Shopify se lisant sinon comme une page vide.
"""
import html
import json
import re
import sys
import time
import urllib.request
from pathlib import Path

RACINE = Path(__file__).parent
RELEVE = json.loads((RACINE / "avis" / "releve-2026-09-20.json").read_text())
SELECTION = json.loads((RACINE / "avis" / "selection-2026-09-20.json").read_text())
BASE = "https://chateliers.com/products/"
UA = "Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 Safari/604.1"


def page(handle):
    req = urllib.request.Request(BASE + handle, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=30) as r:
        if r.status != 200:
            raise SystemExit(f"ARRET : {handle} rend {r.status}")
        return r.read().decode("utf-8", "replace")


def main():
    echecs = []
    for handle, cartes in SELECTION.items():
        time.sleep(1.5)          # une seule navigation par page, Shopify bride
        corps = page(handle)
        if len(corps) < 40000:
            echecs.append(f"{handle} : page de {len(corps)} octets, probablement bridee")
            continue
        rails = corps.count('class="ch-avis-rail"')
        vues = corps.count('class="ch-avis-carte"')
        attendu = len(cartes) * max(rails, 1)
        if rails == 0:
            echecs.append(f"{handle} : aucun rail")
        elif vues != attendu:
            echecs.append(f"{handle} : {vues} carte(s) pour {attendu} attendue(s)")
        pool = RELEVE["produits"][handle]["avis"]
        for c in cartes:
            texte = pool[c["index"]]["texte"]
            if html.escape(texte, quote=False) not in corps and texte not in corps:
                echecs.append(f"{handle} : texte absent de la page, index {c['index']}")
        # une photo par carte, dans le cadre 3/4
        if "aspect-ratio: 3 / 4" not in corps and any(c.get("photo") for c in cartes):
            echecs.append(f"{handle} : cadre 3/4 absent")
    print("\n".join(echecs) if echecs else f"{len(SELECTION)} fiche(s) conformes")
    return 1 if echecs else 0


if __name__ == "__main__":
    sys.exit(main())
```

- [ ] **Étape 2 : lancer le harnais**

Lancer : `python3 verif_avis.py`
Attendu : `13 fiche(s) conformes`. Toute ligne d'échec se traite avant de continuer, jamais en abaissant le contrôle.

- [ ] **Étape 3 : regarder la page pour de vrai, en mobile**

```bash
python3 cdp_headless.py --url "https://chateliers.com/products/le-massif" \
        --viewport 390x844 --capture /tmp/avis-mobile.png
```

Regarder la capture : les six photos doivent commencer au même Y dans chaque carte, avoir la même taille, et le rail doit laisser dépasser un morceau de la carte suivante.

- [ ] **Étape 4 : commit**

```bash
git add "Niches/arbre-a-chat/build-theme/verif_avis.py"
git commit -m "test(arbre-a-chat): harnais du bloc avis, qui compte les cartes et relit chaque texte"
```

---

### Tâche 6 : consigner

**Fichiers :**
- Modifier : `Niches/arbre-a-chat/_index.md` (frontmatter : étape et date)
- Modifier : `🗂️ DASHBOARD.md` (ligne de la niche, prochaine action)
- Modifier : `📜 Journal sessions.md` (entrée du 2026-09-20)

- [ ] **Étape 1 : écrire les trois entrées**

Ce qui doit y figurer, et qui ne se déduit d'aucun fichier : le bloc avis est passé à six cartes ; les avis portant une réserve ont été remplacés, jamais coupés ; deux fiches restent sous le format (nid fermé à deux cartes, hamac à une) parce que la réserve du fournisseur est saturée de freins réels, et non par choix de présentation.

- [ ] **Étape 2 : commit**

```bash
git add "Niches/arbre-a-chat/_index.md" "🗂️ DASHBOARD.md" "📜 Journal sessions.md"
git commit -m "docs(arbre-a-chat): bloc avis en carrousel pose le 20/09, deux fiches sous le format"
```
