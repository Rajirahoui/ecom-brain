---
type: plan
title: Images de sections, plan d'implémentation
niche: arbre-a-chat
created: 2026-09-02
tags: [ecom, plan, images, fiche, arbre-a-chat]
---

# Images de sections, plan d'implémentation

> **Pour un agent exécutant :** SOUS-SKILL REQUISE. Utiliser `superpowers:subagent-driven-development` (recommandé) ou `superpowers:executing-plans` pour dérouler tâche par tâche. Les étapes sont des cases à cocher.

**But :** donner à chaque emplacement d'image hors carrousel une photo dédiée, sans texte gravé, au bon ratio et au bon poids, sur les 21 fiches.

**Architecture :** le socle cesse de piocher dans `product.media`. Un métachamp `fiche.bandes[].src` porte l'URL d'un fichier dédié, avec repli sur l'indice de galerie tant qu'une fiche n'est pas migrée. Les fichiers vivent dans Shopify Files, jamais dans la galerie d'un produit. Une table Python unique dit quel fichier sert quel emplacement.

**Pile :** Python 3 sans dépendance (urllib), Admin GraphQL via `build-theme/shopify.py`, Liquid, ChatGPT piloté par CDP sur le port 9222.

**Spec :** `Niches/arbre-a-chat/Spec — images de sections (2026-09-02).md`

## Contraintes globales

Elles s'appliquent à toutes les tâches, sans être répétées.

- Répertoire de travail : `Niches/arbre-a-chat/build-theme/`. Tous les chemins du plan y sont relatifs sauf mention contraire.
- **On ne touche pas aux carrousels de galerie.** Aucune tâche ne modifie `product.media`, n'ajoute ni ne retire une slide. Décision de Raji du 02/09.
- Aucun fichier produit ici ne porte de texte gravé : ni phrase, ni chiffre, ni cote, ni délai, ni avis.
- Halal : zéro visage d'homme non consenti, aucune femme, aucune fausse urgence, aucun chiffre non sourcé.
- Voix : français accentué, zéro tiret cadratin, aucun aveu d'ignorance.
- Gabarits : `bandeau` 2400 × 880, `carre` 1200 × 1200, `duo` 1400 × 1176, `vignette` 1200 × 1200.
- Format de sortie : WebP qualité 82. Aucun fichier de section au-dessus de 250 Ko.
- Nommage : `ch-<cle>-<sujet>.webp`. Jamais un nom généré par Shopify.
- Génération : toujours avec au moins une image existante du site jointe en référence de rendu. Le text2img pur est refusé.
- Quota ChatGPT Plus : environ 90 générations par jour, 3 à 12 minutes par image. La limite arrive comme une réponse texte normale, pas comme une erreur : toujours lire la fin du fil avant de conclure à une panne.
- Poussée de thème : `python3 push_sections.py --theme=<id apercu> sections/<fichier>` d'abord. La mise en ligne vient ensuite, explicitement, et le socle a la sienne en tête de la vague 1.
- Vérification sur un thème d'aperçu : **toujours par session à cookie**, jamais par `preview_theme_id` dans l'URL de la fiche. Recette à la tâche 1, étape 5.
- Téléversement idempotent : `televerser()` demande d'abord à Files si le nom existe et rend son URL au lieu de renvoyer. Relancer une vague interrompue ne crée donc aucun doublon suffixé, même si `images_urls.json` a été perdu.
- Contrôle avant envoi : `televerser()` refuse une extension autre que `.webp`, un fichier au-dessus de 250 Ko, et des cotes qui ne sont pas celles du gabarit **nommé à l'appel**. Les gestes de vague nomment toujours leur gabarit.
- Commit après chaque tâche, message en français, sans tiret cadratin.

> [!note] Le repli ne se paie pas en `format:`, mesuré le 02/09
> La branche de repli sert `image_url: width: 2400` et `width: 1200`, calées sur le gabarit comme la spec § 9 le demande. Le CDN Shopify sert déjà du WebP par négociation de contenu dès que le client annonce `Accept: image/webp`, ce que fait tout navigateur, et le paramètre `format=webp` n'y change rien : sur `04-coton.png`, 145 782 octets en `width=1040` contre 166 212 en `width=1200`, à l'octet près avec ou sans `format=webp`. Le surcoût réel du repli élargi est donc d'environ 20 Ko par fente carrée et de zéro sur la fente large, dont la source est plus petite que 2400 px. Un relevé fait sans en-tête `Accept` mesure le PNG que personne ne reçoit et multiplie l'écart par dix. Ne pas ajouter `format: 'webp'` : le paramètre est inerte, seul `format=jpg` est honoré par ce CDN.

---

### Tâche 1 : le socle sait servir une image dédiée

**Fichiers :**
- Créer : `verif_images.py`
- Modifier : `sections/ch-fiche-socle.liquid` lignes 45, 66, 80, 85

**Interfaces :**
- Produit : le contrat Liquid `b.src` et `b.alt`, consommé par la tâche 4 et par toutes les vagues.

- [ ] **Étape 1 : écrire les checks qui échouent**

Créer `verif_images.py` :

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Verifie le contrat des images de sections, hors carrousel.

Usage : python3 verif_images.py
Sortie : une ligne par check, code 1 si au moins un echoue.
"""
import re
import sys
from pathlib import Path

RACINE = Path(__file__).parent
SOCLE = (RACINE / "sections" / "ch-fiche-socle.liquid").read_text(encoding="utf-8")

CHECKS = []


def check(nom):
    def deco(f):
        CHECKS.append((nom, f))
        return f
    return deco


@check("le socle lit b.src avant l'indice de galerie")
def _lit_src():
    assert "b.src != blank" in SOCLE, "aucune lecture de b.src dans le socle"


@check("le repli sur l'indice de galerie est conserve")
def _repli():
    assert "imgs[b.image]" in SOCLE, "le repli a ete supprime, une fiche non migree perdrait ses images"


@check("les largeurs demandees sont celles des fentes")
def _largeurs():
    w = sorted(set(re.findall(r"image_url: width: (\d+)", SOCLE)))
    assert w == ["1200", "2400"], f"largeurs trouvees : {w}, attendu 1200 et 2400"


@check("width et height poses sur les images dediees")
def _dimensions():
    assert 'width="2400" height="880"' in SOCLE, "bandeau sans width/height"
    assert 'width="1200" height="1200"' in SOCLE, "carre sans width/height"


def main():
    ko = 0
    for nom, f in CHECKS:
        try:
            f()
            print(f"  ok   {nom}")
        except AssertionError as e:
            ko += 1
            print(f"  ECHEC {nom} : {e}")
    print(f"\n{len(CHECKS) - ko}/{len(CHECKS)}")
    sys.exit(1 if ko else 0)


if __name__ == "__main__":
    main()
```

- [ ] **Étape 2 : lancer, vérifier que ça échoue**

Lancer : `python3 verif_images.py`
Attendu : les 4 checks en ECHEC, code 1.

- [ ] **Étape 3 : modifier le socle**

Dans `sections/ch-fiche-socle.liquid`, remplacer la ligne 45 :

```liquid
  {% assign im = imgs[b.image] %}
```

par :

```liquid
  {% assign im = imgs[b.image] %}
  {%- if b.src != blank -%}
    {%- assign im_large = b.src -%}
    {%- assign im_carre = b.src -%}
    {%- assign im_alt = b.alt -%}
    {%- assign im_dedie = true -%}
  {%- else -%}
    {%- assign im_large = im | image_url: width: 2400 -%}
    {%- assign im_carre = im | image_url: width: 1200 -%}
    {%- assign im_alt = im.alt -%}
    {%- assign im_dedie = false -%}
  {%- endif -%}
```

Remplacer la ligne 66 :

```liquid
        {% if im %}<img src="{{ im | image_url: width: 1400 }}" alt="{{ im.alt | escape }}" loading="lazy" class="ch-so-large">{% endif %}
```

par :

```liquid
        {% if im_large != blank %}<img src="{{ im_large }}" alt="{{ im_alt | escape }}"{% if im_dedie %} width="2400" height="880"{% endif %} loading="lazy" class="ch-so-large">{% endif %}
```

Remplacer les lignes 80 et 85, identiques toutes les deux :

```liquid
          {% if im %}<img src="{{ im | image_url: width: 1040 }}" alt="{{ im.alt | escape }}" loading="lazy" class="ch-so-carre">{% endif %}
```

par :

```liquid
          {% if im_carre != blank %}<img src="{{ im_carre }}" alt="{{ im_alt | escape }}"{% if im_dedie %} width="1200" height="1200"{% endif %} loading="lazy" class="ch-so-carre">{% endif %}
```

- [ ] **Étape 4 : lancer, vérifier que ça passe**

Lancer : `python3 verif_images.py`
Attendu : `4/4`, code 0.

- [ ] **Étape 5 : pousser sur un thème d'aperçu et regarder une fiche non migrée**

`preview_theme_id` posé dans l'URL d'une fiche est ignoré par Shopify : la réponse est celle du thème en ligne, octet pour octet. Il faut une session, c'est-à-dire un cookie posé sur la racine du domaine puis renvoyé sur la fiche.

```bash
python3 push_sections.py --theme=199333577087 sections/ch-fiche-socle.liquid
jar=$(mktemp)
curl -s -o /dev/null -c "$jar" "https://chateliers.com/?preview_theme_id=199333577087"
curl -s -b "$jar" "https://chateliers.com/products/hamac-mural" \
  | grep -o '<img src="[^"]*"[^>]*class="ch-so-[a-z]*"' | grep -o 'width=[0-9]*' | sort | uniq -c
```

Attendu : `2 width=1200` et `1 width=2400`. Ce sont les largeurs que seul le socle patché demande, sur une fiche non migrée qui passe donc par le repli.

Témoin obligatoire, sans le cookie, à quatre secondes d'intervalle pour ne pas se faire jeter par le throttle :

```bash
curl -sL "https://chateliers.com/products/hamac-mural?preview_theme_id=199333577087" \
  | grep -o '<img src="[^"]*"[^>]*class="ch-so-[a-z]*"' | grep -o 'width=[0-9]*' | sort | uniq -c
```

Attendu : `2 width=1040` et `1 width=1400`, les largeurs d'avant le patch. Si les deux commandes rendent la même chose, la session d'aperçu n'a pas pris et l'étape ne prouve rien.

> [!warning] Ne jamais compter un nom de classe
> `grep -c "ch-so-carre"` rend 5 sur la page **non patchée** : la feuille de style porte le même nom. Une vérification bâtie dessus aurait donné PASS sur le code d'avant. Un grep de vérification porte sur une chaîne que seul le code patché produit, jamais sur un nom partagé avec le CSS.

- [ ] **Étape 6 : commit**

```bash
git add "Niches/arbre-a-chat/build-theme/verif_images.py" "Niches/arbre-a-chat/build-theme/sections/ch-fiche-socle.liquid"
git commit -m "feat(arbre-a-chat): le socle sait servir une image dediee, repli conserve"
```

---

### Tâche 2 : téléverser un fichier vers Shopify Files

**Fichiers :**
- Créer : `televerser_images.py`

**Interfaces :**
- Consomme : `shopify.gql(query, variables)` de `shopify.py`.
- Produit : `televerser(chemin: Path, alt: str) -> str` qui rend l'URL CDN définitive, et `supprimer(file_id: str) -> None`.

- [ ] **Étape 1 : écrire le test qui échoue**

Créer `test_televerser.py` :

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Test d'integration : televerse un fichier jetable, verifie l'URL, le supprime."""
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from televerser_images import televerser, supprimer  # noqa: E402

TMP = Path("/tmp/ch-test-televersement.webp")


def main():
    subprocess.run(
        ["python3", "-c",
         "from PIL import Image; Image.new('RGB',(8,8),(237,228,211)).save('%s','WEBP')" % TMP],
        check=True)
    url, fid = televerser(TMP, "Carre de test, a supprimer")
    assert url.startswith("https://cdn.shopify.com/"), f"URL inattendue : {url}"
    assert url.endswith(".webp"), f"extension perdue : {url}"
    print("ok   televersement :", url)
    supprimer(fid)
    print("ok   suppression")


if __name__ == "__main__":
    main()
```

- [ ] **Étape 2 : lancer, vérifier que ça échoue**

Lancer : `python3 test_televerser.py`
Attendu : `ModuleNotFoundError: No module named 'televerser_images'`.

- [ ] **Étape 3 : écrire le téléverseur**

Créer `televerser_images.py` :

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Televerse une image vers Shopify Files et rend son URL CDN definitive.

Files, pas product.media : un fichier verse dans un produit apparaitrait
dans le carrousel, et le carrousel est hors perimetre.

Usage bibliotheque :
    from televerser_images import televerser
    url, fid = televerser(Path("ch-a1-deux-chats.webp"), "Deux chats sur l'arbre")

Usage ligne de commande :
    python3 televerser_images.py <fichier> "<texte alternatif>"
"""
import json
import mimetypes
import sys
import time
import urllib.request
import uuid
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from shopify import gql  # noqa: E402

M_STAGED = """
mutation($input: [StagedUploadInput!]!) {
  stagedUploadsCreate(input: $input) {
    stagedTargets { url resourceUrl parameters { name value } }
    userErrors { field message }
  }
}"""

M_CREATE = """
mutation($files: [FileCreateInput!]!) {
  fileCreate(files: $files) {
    files { id fileStatus alt }
    userErrors { field message }
  }
}"""

M_DELETE = """
mutation($ids: [ID!]!) {
  fileDelete(fileIds: $ids) { deletedFileIds userErrors { field message } }
}"""

Q_STATUS = """
query($id: ID!) {
  node(id: $id) {
    ... on MediaImage { fileStatus image { url width height } }
  }
}"""


def _multipart(url, champs, nom_fichier, octets, mime):
    """POST multipart/form-data vers la cible S3 de Shopify, sans dependance."""
    limite = uuid.uuid4().hex
    corps = b""
    for cle, val in champs:
        corps += (f"--{limite}\r\n"
                  f'Content-Disposition: form-data; name="{cle}"\r\n\r\n'
                  f"{val}\r\n").encode()
    corps += (f"--{limite}\r\n"
              f'Content-Disposition: form-data; name="file"; filename="{nom_fichier}"\r\n'
              f"Content-Type: {mime}\r\n\r\n").encode()
    corps += octets + f"\r\n--{limite}--\r\n".encode()
    req = urllib.request.Request(
        url, data=corps,
        headers={"Content-Type": f"multipart/form-data; boundary={limite}"})
    with urllib.request.urlopen(req) as r:
        if r.status not in (200, 201, 204):
            raise RuntimeError(f"televersement refuse : {r.status}")


def televerser(chemin: Path, alt: str):
    """Rend (url_cdn, file_id). Leve RuntimeError si Shopify refuse."""
    chemin = Path(chemin)
    octets = chemin.read_bytes()
    mime = mimetypes.guess_type(chemin.name)[0] or "image/webp"

    r = gql(M_STAGED, {"input": [{
        "filename": chemin.name, "mimeType": mime,
        "resource": "FILE", "httpMethod": "POST"}]})
    err = r["data"]["stagedUploadsCreate"]["userErrors"]
    if err:
        raise RuntimeError(f"stagedUploadsCreate : {err}")
    cible = r["data"]["stagedUploadsCreate"]["stagedTargets"][0]

    _multipart(cible["url"],
               [(p["name"], p["value"]) for p in cible["parameters"]],
               chemin.name, octets, mime)

    r = gql(M_CREATE, {"files": [{
        "originalSource": cible["resourceUrl"],
        "contentType": "IMAGE", "alt": alt}]})
    err = r["data"]["fileCreate"]["userErrors"]
    if err:
        raise RuntimeError(f"fileCreate : {err}")
    fid = r["data"]["fileCreate"]["files"][0]["id"]

    for _ in range(60):
        n = gql(Q_STATUS, {"id": fid})["data"]["node"]
        if n and n.get("fileStatus") == "READY":
            return n["image"]["url"], fid
        if n and n.get("fileStatus") == "FAILED":
            raise RuntimeError(f"traitement echoue pour {chemin.name}")
        time.sleep(2)
    raise RuntimeError(f"toujours pas READY apres 120 s : {chemin.name}")


def supprimer(file_id: str):
    r = gql(M_DELETE, {"ids": [file_id]})
    err = r["data"]["fileDelete"]["userErrors"]
    if err:
        raise RuntimeError(f"fileDelete : {err}")


if __name__ == "__main__":
    url, fid = televerser(Path(sys.argv[1]), sys.argv[2])
    print(json.dumps({"url": url, "id": fid}, ensure_ascii=False))
```

- [ ] **Étape 4 : lancer, vérifier que ça passe**

Lancer : `python3 test_televerser.py`
Attendu : `ok   televersement : https://cdn.shopify.com/...` puis `ok   suppression`.

- [ ] **Étape 5 : commit**

```bash
git add "Niches/arbre-a-chat/build-theme/televerser_images.py" "Niches/arbre-a-chat/build-theme/test_televerser.py"
git commit -m "feat(arbre-a-chat): televersement d'une image vers Files, avec attente du statut READY"
```

---

### Tâche 3 : la table des 66 emplacements

**Fichiers :**
- Créer : `images_sections.py`
- Créer : `test_images_sections.py`

**Interfaces :**
- Produit : `BANDES: dict[tuple[str, int], tuple[str, str, str]]` clé `(cle_maquette, indice_bande)` vers `(fichier, gabarit, alt)`, `MUTUALISE: dict[tuple, tuple]`, `MASSIF: dict[str, tuple]`, `VIGNETTES: dict[str, tuple]`, `GABARITS: dict[str, tuple[int, int]]`, et `fichier_de(cle, indice) -> str` qui résout la mutualisation.

- [ ] **Étape 1 : écrire le test qui échoue**

Créer `test_images_sections.py` :

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""La table des images de sections tient ses comptes et ses regles."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from images_sections import (BANDES, MUTUALISE, MASSIF, VIGNETTES,  # noqa: E402
                             GABARITS, fichier_de)


def main():
    assert len(BANDES) == 60, f"{len(BANDES)} bandes de socle, attendu 60"
    assert len(MASSIF) == 6, f"{len(MASSIF)} emplacements Massif, attendu 6"
    assert len(VIGNETTES) == 8, f"{len(VIGNETTES)} vignettes, attendu 8"
    assert len(MUTUALISE) == 4, f"{len(MUTUALISE)} mutualisations, attendu 4"
    print("ok   comptes des emplacements")

    fichiers = {fichier_de(c, i) for c, i in BANDES}
    fichiers |= {f for f, _, _ in MASSIF.values()}
    fichiers |= {f for f, _, _ in VIGNETTES.values()}
    assert len(fichiers) == 70, f"{len(fichiers)} fichiers uniques, attendu 70"
    print("ok   70 fichiers uniques")

    for cle, cible in MUTUALISE.items():
        assert cible in BANDES, f"{cle} pointe {cible}, absent de BANDES"
        assert fichier_de(*cle) == BANDES[cible][0], f"{cle} ne resout pas vers {cible}"
    print("ok   la mutualisation resout")

    for src, (f, gab, alt) in list(BANDES.items()) + list(MASSIF.items()) + list(VIGNETTES.items()):
        assert gab in GABARITS, f"{src} : gabarit inconnu {gab}"
        assert f.startswith("ch-") and f.endswith(".webp"), f"{src} : nom hors convention {f}"
        assert alt and len(alt) > 15, f"{src} : alt vide ou trop court"
        assert "—" not in alt, f"{src} : tiret cadratin dans l'alt"

    par_fiche = {}
    for (cle, _), (_, _, alt) in BANDES.items():
        par_fiche.setdefault(cle, []).append(alt)
    for cle, alts in par_fiche.items():
        assert len(alts) == len(set(alts)), f"{cle} : deux alt identiques sur la meme fiche"
    print("ok   gabarits, noms et alt")


if __name__ == "__main__":
    main()
```

- [ ] **Étape 2 : lancer, vérifier que ça échoue**

Lancer : `python3 test_images_sections.py`
Attendu : `ModuleNotFoundError: No module named 'images_sections'`.

- [ ] **Étape 3 : écrire la table**

Créer `images_sections.py`. Les indices de bande viennent du relevé des métachamps en ligne du 02/09 : chaque fiche à socle porte `colonnes` en 0, `texte_image` en 1, `image_texte` en 2.

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Quel fichier sert quel emplacement d'image, hors carrousel.

Source unique de verite pour les 66 emplacements et les 70 fichiers.
Les cles de maquette sont celles de porter_bandes.HANDLES.
"""

GABARITS = {
    "bandeau": (2400, 880),
    "carre": (1200, 1200),
    "duo": (1400, 1176),
    "vignette": (1200, 1200),
}

# (cle_maquette, indice_bande) -> (fichier, gabarit, alt)
BANDES = {
    ("a1", 0): ("ch-a1-deux-chats.webp", "bandeau", "Deux chats installes a deux niveaux differents de l'arbre de 184 cm, dans un salon"),
    ("a1", 1): ("ch-a1-matieres.webp", "carre", "Poteau gaine de sisal naturel contre un plateau en peluche beige, vus de pres"),
    ("a1", 2): ("ch-a1-emprise.webp", "carre", "Base de l'arbre de 184 cm posee au sol entre un canape et un mur"),
    ("a2", 0): ("ch-a2-etages.webp", "bandeau", "Chat en observation sur le plateau haut de l'arbre de 170 cm, devant une fenetre"),
    ("a2", 1): ("ch-a1-matieres.webp", "carre", "Poteau de sisal naturel et plateforme en peluche beige, vus de pres"),
    ("a2", 2): ("ch-a2-autoportant.webp", "carre", "Arbre de 170 cm debout contre un mur, sans fixation ni percage"),
    ("a3", 0): ("ch-a3-cinq-niveaux.webp", "bandeau", "Arbre du sol au plafond dresse dans l'angle d'un petit salon"),
    ("a3", 1): ("ch-a3-matieres.webp", "carre", "Tronc gaine de corde de sisal et embout reglable en appui sous le plafond"),
    ("a3", 2): ("ch-a3-sans-percage.webp", "carre", "Embout superieur en appui contre le plafond, aucun trou dans le mur"),
    ("a4", 0): ("ch-a4-cotes.webp", "bandeau", "Arbre compact pose au sol a cote d'un fauteuil, echelle visible"),
    ("a4", 1): ("ch-a4-matieres.webp", "carre", "Poteau en sisal beige et couchage en peluche grise, vus de pres"),
    ("a4", 2): ("ch-a4-configurations.webp", "carre", "Les memes elements assembles de deux facons, cote a cote"),
    ("a5", 0): ("ch-a5-deux-niches.webp", "bandeau", "Deux chats, chacun dans une niche fermee du meme arbre"),
    ("a5", 1): ("ch-a4-matieres.webp", "carre", "Sisal beige du poteau et peluche grise du couchage, vus de pres"),
    ("a5", 2): ("ch-a5-rebord.webp", "carre", "Perchoir a rebord releve, un chat couche contre le bord"),
    ("a6", 0): ("ch-a6-premier-arbre.webp", "bandeau", "Chaton devant le nid ferme en feutre camel, pose au sol"),
    ("a6", 1): ("ch-a6-matieres.webp", "carre", "Feutre camel epais et tenons de bois clair, vus de pres"),
    ("a6", 2): ("ch-a6-modules.webp", "carre", "Les trois blocs du nid empiles, alignes au ras"),
    ("g1", 0): ("ch-g1-ou-le-poser.webp", "bandeau", "Griffoir vertical de 42 cm pose contre l'accoudoir d'un canape"),
    ("g1", 1): ("ch-g1-cotes.webp", "carre", "Griffoir vertical de face, base ronde visible au sol"),
    ("g1", 2): ("ch-g1-base.webp", "carre", "Base ronde et plate du griffoir, a ras du parquet"),
    ("g3", 0): ("ch-g3-ou-ca-se-pose.webp", "bandeau", "Griffoir feuille fixe au mur pres du canape, a hauteur de chat"),
    ("g3", 1): ("ch-g3-matiere.webp", "carre", "Sisal tisse serre et nervures brodees de la feuille, vus de pres"),
    ("g3", 2): ("ch-g3-objet.webp", "carre", "La feuille seule sur un mur clair, rien ne trahit un accessoire pour chat"),
    ("g4", 0): ("ch-g4-boucle.webp", "bandeau", "Griffoir souris suspendu a un crochet mural par sa boucle de corde"),
    ("g4", 1): ("ch-g4-matiere.webp", "carre", "Corde de sisal tressee en spirale, vue de pres"),
    ("g4", 2): ("ch-g4-composition.webp", "carre", "La souris et la feuille posees ensemble sur le meme mur"),
    ("g5", 0): ("ch-g5-deux-planches.webp", "bandeau", "Les deux planches murales fixees l'une au-dessus de l'autre, un chat en appui"),
    ("g5", 1): ("ch-g5-matiere.webp", "carre", "Sisal tisse fin et dense d'une planche, vu de pres"),
    ("g5", 2): ("ch-g5-bord.webp", "carre", "Surjet cousu sur le bord d'une planche, vu de pres"),
    ("m1", 0): ("ch-m1-trajet.webp", "bandeau", "Les trois elements du parcours alignes sur un mur, un chat en mouvement"),
    ("m1", 1): ("ch-m1-matieres.webp", "carre", "Bois clair et equerre apparente d'une marche du parcours"),
    ("m1", 2): ("ch-m1-avant-de-percer.webp", "carre", "Trace au crayon du trajet sur le mur, avant la pose"),
    ("m2", 0): ("ch-m2-elements.webp", "bandeau", "Les cinq elements du parcours en pin massif montes sur un mur"),
    ("m2", 1): ("ch-m2-matieres.webp", "carre", "Veine du pin massif d'une passerelle, vue de pres"),
    ("m2", 2): ("ch-m1-avant-de-percer.webp", "carre", "Repere au crayon sur le mur avant le percage du parcours"),
    ("m3", 0): ("ch-m3-ou-le-poser.webp", "bandeau", "Hamac mural pose sous une fenetre, un chat couche au soleil"),
    ("m3", 1): ("ch-m3-matieres.webp", "carre", "Toile de coton matelassee et traverse en pin, vues de pres"),
    ("m3", 2): ("ch-m3-fixation.webp", "carre", "Les deux tourillons de pin et la traverse fixes au mur, sol degage dessous"),
    ("b1", 0): ("ch-b1-premier-jour.webp", "bandeau", "Sachet kraft d'herbe sechee ouvert au pied d'un arbre a chat neuf"),
    ("b1", 1): ("ch-b1-sachet.webp", "carre", "Sachet kraft refermable pose a plat, herbe sechee visible"),
    ("b1", 2): ("ch-b1-reaction.webp", "carre", "Chat qui renifle une pincee d'herbe sechee posee sur un plateau"),
    ("j1", 0): ("ch-j1-ce-quil-fait.webp", "bandeau", "Chat qui mache le jouet souris, seul sur un tapis"),
    ("j1", 1): ("ch-j1-format.webp", "carre", "Le jouet souris dans une main ouverte, pour donner l'echelle"),
    ("j1", 2): ("ch-j1-offert.webp", "carre", "Le jouet souris pose dans le carton d'un arbre, avant fermeture"),
    ("bs", 0): ("ch-bs-deux-points.webp", "bandeau", "L'arbre au fond du salon et le griffoir contre le canape, dans la meme piece"),
    ("bs", 1): ("ch-bs-contenu.webp", "carre", "L'arbre Le Massif et le griffoir de 42 cm cote a cote sur fond clair"),
    ("bs", 2): ("ch-bs-ou-poser.webp", "carre", "Griffoir de 42 cm cale contre l'accoudoir du canape"),
    ("bd", 0): ("ch-bd-usure.webp", "bandeau", "Poteau de sisal use a cote d'un poteau neuf, sur le meme arbre"),
    ("bd", 1): ("ch-bd-contenu.webp", "carre", "L'arbre, deux poteaux de rechange et la housse lavable, reunis"),
    ("bd", 2): ("ch-bd-remplacement.webp", "carre", "Deux vis retirees, le poteau se depose de l'arbre"),
    ("bc", 0): ("ch-bc-composition.webp", "bandeau", "La feuille et la souris decalees sur le meme mur, vue large"),
    ("bc", 1): ("ch-bc-contenu.webp", "carre", "Les deux motifs du lot poses a plat, cote a cote"),
    ("bc", 2): ("ch-bc-ou-les-poser.webp", "carre", "Les deux motifs poses a hauteur de chat, decales l'un de l'autre"),
    ("bm", 0): ("ch-bm-mur-fini.webp", "bandeau", "Le parcours mural et le hamac montes sur le meme mur, un chat au hamac"),
    ("bm", 1): ("ch-bm-contenu.webp", "carre", "Les elements du parcours en pin et le hamac en toile, poses a plat"),
    ("bm", 2): ("ch-m1-avant-de-percer.webp", "carre", "Trace au crayon du mur complet, le hamac place en premier"),
    ("p1", 0): ("ch-p1-usure.webp", "bandeau", "Poteau de sisal mange par les griffes sur un arbre par ailleurs intact"),
    ("p1", 1): ("ch-p1-contenu.webp", "carre", "Poteau gaine de sisal, ses inserts et sa visserie, poses a plat"),
    ("p1", 2): ("ch-p1-compatibilite.webp", "carre", "Insert du poteau presente face au logement de l'arbre Le Massif"),
}

# Emplacement qui reprend le fichier d'un autre : la macro appartient a la famille.
MUTUALISE = {
    ("a2", 1): ("a1", 1),
    ("a5", 1): ("a4", 1),
    ("m2", 2): ("m1", 2),
    ("bm", 2): ("m1", 2),
}

# Le Massif : sections/ch-fiche.liquid, hors generateur. Cle -> (fichier, gabarit, alt)
MASSIF = {
    "maison_salon": ("ch-massif-salon.webp", "duo", "Chat installe sur le perchoir du Massif dans un salon"),
    "maison_sisal": ("ch-massif-sisal.webp", "duo", "Griffes d'un chat sur le poteau de sisal du Massif"),
    "maison_bouclette": ("ch-massif-bouclette.webp", "duo", "Chat endormi sur la bouclette d'un couchage du Massif"),
    "maison_niche": ("ch-massif-niche.webp", "duo", "Niche fermee du Massif, entree ronde en bois clair"),
    "onglet_matieres": ("ch-massif-matieres.webp", "duo", "Poteau de sisal et panneau de chene du Massif, vus de pres"),
    "onglet_livraison": ("ch-massif-carton.webp", "duo", "Carton du Massif ouvert au sol, pieces calees dans la mousse"),
}

# Bloc « dans le carton ». Cle du metachamp fiche.offerts -> (fichier, gabarit, alt)
VIGNETTES = {
    "guide": ("ch-off-guide.webp", "vignette", "Livret Les 7 premiers jours pose a plat"),
    "jouet": ("ch-off-jouet.webp", "vignette", "Jouet souris a l'herbe a chat, seul sur fond clair"),
    "visserie": ("ch-off-visserie.webp", "vignette", "Sachet de visserie ouvert, vis et cle visibles"),
    "chevilles": ("ch-off-chevilles.webp", "vignette", "Chevilles murales en tas sur fond clair"),
    "sangle": ("ch-off-sangle.webp", "vignette", "Sangle de fixation murale a cliquet, enroulee"),
    "tenons": ("ch-off-tenons.webp", "vignette", "Deux tenons de bois clair poses cote a cote"),
    "boucle": ("ch-off-boucle.webp", "vignette", "Boucle de corde de sisal posee a plat"),
    "deux-planches": ("ch-off-planches.webp", "vignette", "Les deux planches murales empilees, vues de dessus"),
}


def fichier_de(cle, indice):
    """Le fichier a servir, mutualisation resolue."""
    src = MUTUALISE.get((cle, indice), (cle, indice))
    return BANDES[src][0]
```

- [ ] **Étape 4 : lancer, vérifier que ça passe**

Lancer : `python3 test_images_sections.py`
Attendu : les quatre lignes `ok`, aucune assertion.

- [ ] **Étape 5 : commit**

```bash
git add "Niches/arbre-a-chat/build-theme/images_sections.py" "Niches/arbre-a-chat/build-theme/test_images_sections.py"
git commit -m "feat(arbre-a-chat): la table des 66 emplacements d'image et de leurs 70 fichiers"
```

---

### Tâche 4 : `porter_bandes` écrit `src` et `alt`

**Fichiers :**
- Modifier : `porter_bandes.py`
- Ne crée PAS `images_urls.json` : le fichier reste absent, `urls_en_ligne()` rend un dictionnaire vide, et le repli de la tâche 1 continue de servir. Ce sont les vagues 5 à 10 qui le peuplent.

**Interfaces :**
- Consomme : `images_sections.BANDES`, `images_sections.fichier_de`.
- Produit : dans le métachamp `fiche.bandes`, les clés `src` et `alt` pour tout emplacement dont le fichier est déjà en ligne.

- [ ] **Étape 1 : écrire le check qui échoue**

Ajouter à `verif_images.py`, juste avant `def main():` :

```python
@check("porter_bandes ecrit src et alt")
def _porte_src():
    src = (RACINE / "porter_bandes.py").read_text(encoding="utf-8")
    assert "images_urls.json" in src, "porter_bandes ne lit pas la table des URL"
    assert '"src"' in src, "porter_bandes n'ecrit pas la cle src"
    assert '"alt"' in src, "porter_bandes n'ecrit pas la cle alt"
```

- [ ] **Étape 2 : lancer, vérifier que ça échoue**

Lancer : `python3 verif_images.py`
Attendu : le nouveau check en ECHEC, les autres passants.

- [ ] **Étape 3 : modifier `porter_bandes.py`**

Après la ligne `from nettoyer_copy import nettoyer, nettoyer_spec  # noqa: E402`, ajouter :

```python
from images_sections import BANDES, fichier_de  # noqa: E402

RACINE = Path(__file__).parent
URLS = RACINE / "images_urls.json"


def urls_en_ligne():
    """Fichier -> URL CDN, pour les images deja televersees. Vide si le fichier manque."""
    if not URLS.exists():
        return {}
    return json.loads(URLS.read_text(encoding="utf-8"))
```

Dans `construire()`, ligne 108, juste après `bandes, rates = [], []`, ajouter :

```python
        dispo = urls_en_ligne()
```

Toujours dans `construire()`, la branche `if b["type"] != "faq":` des lignes 127 à 132 devient :

```python
            if b["type"] != "faq":
                i = index.get(cle(b["alt"]))
                if i is None:
                    rates.append((b["type"], b["alt"]))
                else:
                    d["image"] = i
                pos = len(bandes)
                fichier = fichier_de(k, pos) if (k, pos) in BANDES else None
                if fichier and fichier in dispo:
                    d["src"] = dispo[fichier]
                    d["alt"] = BANDES[(k, pos)][2]
```

`pos` vaut `len(bandes)` parce que `d` n'est ajouté à la liste qu'après : c'est bien l'indice final de la bande, celui que `BANDES` utilise. `k` est la clé de maquette, `a1`, `g3`, `bm`, la même que dans `BANDES`.

- [ ] **Étape 4 : lancer les deux vérifications**

Lancer : `python3 verif_images.py`
Attendu : tous les checks passants.

Lancer : `python3 porter_bandes.py --verifier`
Attendu : l'appariement par alt passe comme avant, et aucune bande ne porte encore de `src` puisque `images_urls.json` est absent. C'est le comportement voulu : le repli tient tant qu'aucune image n'est téléversée.

- [ ] **Étape 5 : commit**

```bash
git add "Niches/arbre-a-chat/build-theme/porter_bandes.py" "Niches/arbre-a-chat/build-theme/verif_images.py"
git commit -m "feat(arbre-a-chat): porter_bandes pose src et alt quand l'image dediee existe"
```

---

### Tâche 5 : vague 1, les six arbres

**Fichiers :**
- Créer : `../assets/sections/ch-a1-*.webp` et les 15 autres, 16 fichiers
- Modifier : `images_urls.json`

**Interfaces :**
- Consomme : `images_sections.BANDES`, `televerser_images.televerser`.
- Produit : 16 entrées dans `images_urls.json`, fichier vers URL CDN.

- [ ] **Étape 0 : mettre le socle en ligne, une seule fois, avant tout `--ecrire`**

La tâche 1 n'a poussé `ch-fiche-socle.liquid` que vers le thème d'aperçu. Tant que le thème MAIN porte l'ancienne version, il ignore `b.src` : les 16 images de cette vague seraient téléversées, référencées dans les métachamps, et invisibles. Cette étape passe en tête de la vague 1, et elle ne se repasse pas aux vagues suivantes.

```bash
cd "Niches/arbre-a-chat/build-theme"
python3 verif_images.py
python3 push_sections.py sections/ch-fiche-socle.liquid
```

Attendu : `6/6` d'abord, puis le nom du thème MAIN et `1 fichier(s) pousse(s)`. `push_sections.py` sans `--theme` vise le thème en ligne, c'est ici le geste voulu.

Contrôler qu'une fiche non migrée rend toujours ses trois images, sur le thème en ligne cette fois :

```bash
curl -s "https://chateliers.com/products/hamac-mural" \
  | grep -o '<img src="[^"]*"[^>]*class="ch-so-[a-z]*"' | grep -o 'width=[0-9]*' | sort | uniq -c
```

Attendu : `2 width=1200` et `1 width=2400`. Ce sont les largeurs du socle patché, servies par le repli. Si ce sont `1040` et `1400`, la poussée n'a pas pris et la vague ne doit pas commencer.

- [ ] **Étape 1 : lister ce qui est à produire**

```bash
cd "Niches/arbre-a-chat/build-theme"
python3 -c "
from images_sections import BANDES, fichier_de, GABARITS
vus=set()
for (c,i),(f,g,a) in BANDES.items():
    if c[0]!='a': continue
    f=fichier_de(c,i)
    if f in vus: continue
    vus.add(f); print(f, GABARITS[g], '|', a)
print(len(vus),'fichiers')"
```

Attendu : 16 fichiers.

- [ ] **Étape 2 : ouvrir Chrome en debug et générer**

```bash
mkdir -p ~/.chrome-debug-claude
nohup "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" \
  --remote-debugging-port=9222 --user-data-dir="$HOME/.chrome-debug-claude" \
  --no-first-run --no-default-browser-check "https://chatgpt.com/" &
curl -sL http://127.0.0.1:9222/json/version
```

Un chat par famille. Joindre en référence de rendu la slide de galerie correspondante depuis `../assets/chat-a1-184/`, et le dire explicitement : « ceci est ma référence de rendu absolue ». Le prompt décrit le sujet de la colonne `alt`, jamais un texte à écrire dans l'image.

Récupérer le rendu par son attribut `alt` commençant par « Image générée », jamais par sa position verticale. Prévoir 900 s de timeout par image.

- [ ] **Étape 3 : recadrer, convertir et vérifier le poids**

```bash
cd "Niches/arbre-a-chat"
python3 - <<'EOF'
from PIL import Image
from pathlib import Path
import sys
sys.path.insert(0, "build-theme")
from images_sections import BANDES, fichier_de, GABARITS

src = Path("assets/sections/brut")
out = Path("assets/sections"); out.mkdir(parents=True, exist_ok=True)
for (c, i), (f, g, a) in BANDES.items():
    if c[0] != "a":
        continue
    f = fichier_de(c, i)
    b = src / f.replace(".webp", ".png")
    if not b.exists() or (out / f).exists():
        continue
    w, h = GABARITS[g]
    im = Image.open(b).convert("RGB")
    r = max(w / im.width, h / im.height)
    im = im.resize((round(im.width * r), round(im.height * r)), Image.LANCZOS)
    x, y = (im.width - w) // 2, (im.height - h) // 2
    im.crop((x, y, x + w, y + h)).save(out / f, "WEBP", quality=82, method=6)
    print(f, (out / f).stat().st_size // 1024, "Ko")
EOF
```

Attendu : 16 lignes, aucune au-dessus de 250 Ko. Une image trop lourde se réexporte en qualité 78 avant de descendre plus bas.

- [ ] **Étape 4 : contrôler à l'œil, un par un**

Ouvrir chaque fichier. Rejeter et régénérer si l'un des cinq est vrai : du texte apparaît, une femme apparaît, un visage d'homme apparaît, l'objet montré n'est pas celui vendu, le sujet sort du carré central sur un bandeau.

- [ ] **Étape 5 : téléverser et écrire les URL**

```bash
cd "Niches/arbre-a-chat/build-theme"
python3 - <<'EOF'
import json
from pathlib import Path
from images_sections import BANDES, fichier_de
from televerser_images import televerser

urls_p = Path("images_urls.json")
urls = json.loads(urls_p.read_text(encoding="utf-8")) if urls_p.exists() else {}
for (c, i), (_, gabarit, alt) in BANDES.items():
    if c[0] != "a":
        continue
    f = fichier_de(c, i)
    if f in urls:
        continue
    chemin = Path("..") / "assets" / "sections" / f
    url, _fid = televerser(chemin, alt, gabarit)
    urls[f] = url
    print("ok", f)
    urls_p.write_text(json.dumps(urls, ensure_ascii=False, indent=1), encoding="utf-8")
EOF
```

Attendu : 16 lignes `ok`, `images_urls.json` à 16 entrées.

Le gabarit est passé à `televerser()`, jamais deviné : un fichier qui n'est pas un WebP, qui dépasse 250 Ko, ou dont les cotes ne sont pas celles du gabarit nommé est refusé sur place, avant le moindre appel réseau. Une vague coupée en route se relance telle quelle : les fichiers déjà dans `images_urls.json` sont sautés, et pour les autres `televerser()` demande à Files si le nom existe déjà avant d'envoyer. Aucun doublon suffixé, même si le journal a été perdu.

- [ ] **Étape 6 : écrire les métachamps et vérifier en ligne**

```bash
python3 porter_bandes.py --handles=a1,a2,a3,a4,a5,a6 --verifier
python3 porter_bandes.py --handles=a1,a2,a3,a4,a5,a6 --ecrire
curl -sL "https://chateliers.com/products/arbre-a-chat-184-cm-7-poteaux-sisal-2-condos-hamac" \
  | grep -o 'ch-a1-[a-z-]*\.webp' | sort -u
python3 verif_images.py
```

`--handles` n'est pas décoratif. Sans lui, `--ecrire` réécrit les 20 fiches, et cette vague emporterait toute édition de `specs_maquettes` ou de `nettoyer_copy` faite entre-temps par une autre session. Une vague n'écrit que ce qu'elle vient de pourvoir.

Attendu : `ch-a1-deux-chats.webp`, `ch-a1-emprise.webp`, `ch-a1-matieres.webp`.

- [ ] **Étape 7 : commit**

```bash
git add "Niches/arbre-a-chat/assets/sections" "Niches/arbre-a-chat/build-theme/images_urls.json"
git commit -m "feat(arbre-a-chat): vague 1, les 16 images de sections des six arbres"
```

---

### Tâche 6 : vague 2, griffoirs et muraux

**Fichiers :**
- Créer : 20 fichiers `../assets/sections/ch-g*.webp` et `ch-m*.webp`
- Modifier : `images_urls.json`

**Interfaces :** identiques à la tâche 5.

- [ ] **Étape 1 : lister ce qui est à produire**

```bash
python3 -c "
from images_sections import BANDES, fichier_de, GABARITS
vus=set()
for (c,i),(f,g,a) in BANDES.items():
    if c[0] not in 'gm': continue
    f=fichier_de(c,i)
    if f in vus: continue
    vus.add(f); print(f, GABARITS[g], '|', a)
print(len(vus),'fichiers')"
```

Attendu : 20 fichiers. `ch-m1-avant-de-percer.webp` n'apparaît qu'une fois : il sert m1 et m2.

- [ ] **Étape 2 : générer**

Même méthode qu'à la tâche 5, étape 2. Références de rendu : `../assets/chat-g3-feuille/`, `chat-g4-souris/`, `chat-g5-planche2/`, `chat-g1-poteau42/`, `chat-m1-parcours3/`, `chat-m2-parcours5/`, `chat-m3-hamac/`.

Attention sur `ch-g1-cotes.webp` : la bande s'appelle « Les cotes » mais l'image ne porte **aucun chiffre**. Les cotes sont dans le HTML de la bande, à côté.

- [ ] **Étape 3 : recadrer et convertir**

Reprendre le script de la tâche 5, étape 3, en remplaçant `if c[0] != "a":` par `if c[0] not in "gm":`.

Attendu : 20 lignes, aucune au-dessus de 250 Ko.

- [ ] **Étape 4 : contrôler à l'œil**

Mêmes cinq critères de rejet qu'à la tâche 5, étape 4.

- [ ] **Étape 5 : téléverser**

Reprendre le script de la tâche 5, étape 5, en remplaçant `if c[0] != "a":` par `if c[0] not in "gm":`.

Attendu : 20 lignes `ok`, `images_urls.json` à 36 entrées.

- [ ] **Étape 6 : écrire et vérifier**

```bash
python3 porter_bandes.py --handles=g1,g3,g4,g5,m1,m2,m3 --ecrire
curl -sL "https://chateliers.com/products/hamac-mural" | grep -o 'ch-m3-[a-z-]*\.webp' | sort -u
python3 verif_images.py
```

Attendu : `ch-m3-fixation.webp`, `ch-m3-matieres.webp`, `ch-m3-ou-le-poser.webp`.

- [ ] **Étape 7 : commit**

```bash
git add "Niches/arbre-a-chat/assets/sections" "Niches/arbre-a-chat/build-theme/images_urls.json"
git commit -m "feat(arbre-a-chat): vague 2, les 20 images de sections des griffoirs et des muraux"
```

---

### Tâche 7 : vague 3, les bundles

**Fichiers :**
- Créer : 11 fichiers `../assets/sections/ch-b[scdm]-*.webp`
- Modifier : `images_urls.json`

**Interfaces :** identiques à la tâche 5. Dépend de la tâche 6 : `ch-m1-avant-de-percer.webp` sert aussi le mur complet et doit déjà être en ligne.

- [ ] **Étape 1 : lister ce qui est à produire**

```bash
python3 -c "
from images_sections import BANDES, fichier_de, GABARITS
import json,pathlib
dispo=json.loads(pathlib.Path('images_urls.json').read_text()) if pathlib.Path('images_urls.json').exists() else {}
vus=set()
for (c,i),(f,g,a) in BANDES.items():
    if c not in ('bs','bd','bc','bm'): continue
    f=fichier_de(c,i)
    if f in vus or f in dispo: continue
    vus.add(f); print(f, GABARITS[g], '|', a)
print(len(vus),'fichiers a produire')"
```

Attendu : 11 fichiers. `ch-m1-avant-de-percer.webp` est absent de la liste, il vient de la vague 2.

- [ ] **Étape 2 : générer**

Même méthode. Un bundle montre ses composants ensemble : joindre en référence les packshots des deux produits concernés, pris dans leurs dossiers d'assets respectifs.

- [ ] **Étape 3 : recadrer et convertir**

Script de la tâche 5, étape 3, avec `if c not in ("bs", "bd", "bc", "bm"):`.

- [ ] **Étape 4 : contrôler à l'œil**

Mêmes cinq critères. Sixième critère propre aux bundles : les deux produits du pack sont tous les deux visibles et identifiables.

- [ ] **Étape 5 : téléverser**

Script de la tâche 5, étape 5, avec `if c not in ("bs", "bd", "bc", "bm"):`.

Attendu : 11 lignes `ok`, `images_urls.json` à 47 entrées.

- [ ] **Étape 6 : écrire et vérifier**

```bash
python3 porter_bandes.py --handles=bs,bd,bc,bm --ecrire
curl -sL "https://chateliers.com/products/mur-complet-parcours-hamac" | grep -o 'ch-[a-z0-9-]*\.webp' | sort -u
python3 verif_images.py
```

Attendu : `ch-bm-contenu.webp`, `ch-bm-mur-fini.webp`, `ch-m1-avant-de-percer.webp`.

- [ ] **Étape 7 : commit**

```bash
git add "Niches/arbre-a-chat/assets/sections" "Niches/arbre-a-chat/build-theme/images_urls.json"
git commit -m "feat(arbre-a-chat): vague 3, les 11 images de sections des bundles"
```

---

### Tâche 8 : vague 4a, herbe, jouet et pièce de rechange

**Fichiers :**
- Créer : 9 fichiers `../assets/sections/ch-b1-*.webp`, `ch-j1-*.webp`, `ch-p1-*.webp`
- Modifier : `images_urls.json`

**Interfaces :** identiques à la tâche 5.

- [ ] **Étape 1 : lister ce qui est à produire**

```bash
python3 -c "
from images_sections import BANDES, fichier_de, GABARITS
vus=set()
for (c,i),(f,g,a) in BANDES.items():
    if c not in ('b1','j1','p1'): continue
    f=fichier_de(c,i)
    if f in vus: continue
    vus.add(f); print(f, GABARITS[g], '|', a)
print(len(vus),'fichiers')"
```

Attendu : 9 fichiers.

- [ ] **Étape 2 : générer**

Références : `../assets/chat-b1-herbe/`, `chat-cadeau-jouet/`, `chat-p1-poteau/`.

`ch-b1-reaction.webp` montre un chat qui renifle. Il ne montre pas un chat en extase : la bande dit qu'un à deux chats sur trois ne réagissent pas, l'image ne doit pas la contredire.

- [ ] **Étape 3 : recadrer et convertir**

Script de la tâche 5, étape 3, avec `if c not in ("b1", "j1", "p1"):`.

- [ ] **Étape 4 : contrôler à l'œil**

Mêmes cinq critères.

- [ ] **Étape 5 : téléverser**

Script de la tâche 5, étape 5, avec `if c not in ("b1", "j1", "p1"):`.

Attendu : 9 lignes `ok`, `images_urls.json` à 56 entrées.

- [ ] **Étape 6 : écrire et vérifier que les 20 fiches à socle sont migrées**

```bash
python3 porter_bandes.py --handles=b1,j1,p1 --ecrire
python3 verif_images.py
python3 - <<'EOF'
import json, subprocess
q = '{ products(first:50){ nodes { handle metafield(namespace:"fiche", key:"bandes"){ value } } } }'
r = json.loads(subprocess.run(["python3", "shopify.py", "-"], input=q,
                              capture_output=True, text=True).stdout)
manque = []
for n in r["data"]["products"]["nodes"]:
    mf = n.get("metafield")
    if not mf:
        continue
    for i, b in enumerate(json.loads(mf["value"])):
        if b.get("type") in ("colonnes", "texte_image", "image_texte") and not b.get("src"):
            manque.append((n["handle"], i))
print("emplacements sans src :", manque or "aucun")
EOF
```

Attendu : `aucun`. Les 60 emplacements de socle servent une image dédiée.

- [ ] **Étape 7 : commit**

```bash
git add "Niches/arbre-a-chat/assets/sections" "Niches/arbre-a-chat/build-theme/images_urls.json"
git commit -m "feat(arbre-a-chat): vague 4a, les 9 images de l'herbe, du jouet et du poteau"
```

---

### Tâche 9 : vague 4b, Le Massif

**Fichiers :**
- Créer : 6 fichiers `../assets/sections/ch-massif-*.webp`
- Modifier : `sections/ch-fiche.liquid` lignes 252, 259, 266, 273, 300, 316, 693, 701, 709, 717, 744, 750
- Modifier : `verif_images.py`

**Interfaces :**
- Consomme : `images_sections.MASSIF`.
- Produit : rien pour les tâches suivantes.

`sections/ch-fiche.liquid` est hors générateur : douze lignes pour six fichiers, parce que le desktop et le mobile portent chacun les six emplacements. Les lignes 333 et 758 servent l'onglet Infos et **ne sont pas touchées** : ses cotes sont des surcouches HTML positionnées autour de l'image, changer le ratio les déplacerait.

- [ ] **Étape 1 : écrire les checks qui échouent**

Ajouter à `verif_images.py`, avant `def main():` :

```python
FICHE = (RACINE / "sections" / "ch-fiche.liquid").read_text(encoding="utf-8")


@check("le Massif ne sert plus la slide de carton dans l'onglet livraison")
def _massif_carton():
    n = FICHE.count("chatelier-massif-12-carton.png")
    assert n == 2, f"{n} occurrences du carton, attendu 2 (les deux slides de galerie seulement)"


@check("le Massif sert ses six images dediees, desktop et mobile")
def _massif_dediees():
    for f in ("ch-massif-salon.webp", "ch-massif-sisal.webp", "ch-massif-bouclette.webp",
              "ch-massif-niche.webp", "ch-massif-matieres.webp", "ch-massif-carton.webp"):
        n = FICHE.count(f)
        assert n == 2, f"{f} apparait {n} fois, attendu 2 (desktop et mobile)"


@check("l'onglet Infos du Massif est intact")
def _massif_infos():
    assert FICHE.count("chatelier-hero-produit.jpg") == 2, \
        "l'onglet Infos a bouge, il est hors perimetre"
```

- [ ] **Étape 2 : lancer, vérifier que ça échoue**

Lancer : `python3 verif_images.py`
Attendu : les trois nouveaux checks en ECHEC. Le carton compte 4 occurrences, pas 2.

- [ ] **Étape 3 : générer les six images**

Références de rendu : `../assets/amt0279bg-sq/01-packshot.png` pour la matière et la niche, `../assets/generees/2026-08-29-salon-habite-lecture.png` pour le salon.

`ch-massif-carton.webp` reprend la scène du carton ouvert **sans la ligne « Expédié de France, reçu en 2 à 7 jours. »**. Aucun délai, nulle part dans le pixel.

- [ ] **Étape 4 : recadrer, convertir, téléverser**

```bash
cd "Niches/arbre-a-chat/build-theme"
python3 - <<'EOF'
import json
from pathlib import Path
from PIL import Image
from images_sections import MASSIF, GABARITS
from televerser_images import televerser

brut = Path("../assets/sections/brut")
out = Path("../assets/sections")
urls_p = Path("images_urls.json")
urls = json.loads(urls_p.read_text(encoding="utf-8")) if urls_p.exists() else {}
for _cle, (f, g, alt) in MASSIF.items():
    if f in urls:
        continue
    w, h = GABARITS[g]
    im = Image.open(brut / f.replace(".webp", ".png")).convert("RGB")
    r = max(w / im.width, h / im.height)
    im = im.resize((round(im.width * r), round(im.height * r)), Image.LANCZOS)
    x, y = (im.width - w) // 2, (im.height - h) // 2
    im.crop((x, y, x + w, y + h)).save(out / f, "WEBP", quality=82, method=6)
    urls[f] = televerser(out / f, alt, g)[0]
    print("ok", f, (out / f).stat().st_size // 1024, "Ko")
    urls_p.write_text(json.dumps(urls, ensure_ascii=False, indent=1), encoding="utf-8")
EOF
```

Attendu : 6 lignes `ok`, aucune au-dessus de 250 Ko.

- [ ] **Étape 5 : remplacer les douze lignes du Liquid**

Pour chacune des six images, remplacer l'URL et l'`alt` aux deux endroits, desktop et mobile.

| Ligne desktop | Ligne mobile | Ancienne image | Nouvelle |
|---|---|---|---|
| 252 | 693 | `chatelier-salon.jpg` | `ch-massif-salon.webp` |
| 259 | 701 | `chatelier-detail-sisal.jpg` | `ch-massif-sisal.webp` |
| 266 | 709 | `chatelier-detail-bouclette.jpg` | `ch-massif-bouclette.webp` |
| 273 | 717 | `chatelier-hero-produit.jpg` | `ch-massif-niche.webp` |
| 300 | 744 | `chatelier-detail-sisal.jpg` | `ch-massif-matieres.webp` |
| 316 | 750 | `chatelier-massif-12-carton.png` | `ch-massif-carton.webp` |

L'URL exacte de chaque fichier se lit dans `images_urls.json`. Poser aussi `width="1400" height="1176"` sur les douze balises, et l'`alt` de `MASSIF`.

Ne pas toucher aux lignes 64 et 502 : ce sont les slides de galerie, hors périmètre.

- [ ] **Étape 6 : lancer les checks et pousser**

Lancer : `python3 verif_images.py`
Attendu : `9/9`. Le socle en portait 6 après la passe de correction du 02/09, les trois checks du Massif s'y ajoutent.

```bash
python3 push_sections.py --theme=199333577087 sections/ch-fiche.liquid
python3 verif_fiche.py
```

Attendu : `verif_fiche.py` toujours à 24/24. Aucune régression sur la fiche v6.

- [ ] **Étape 7 : publier et regarder**

```bash
python3 push_sections.py sections/ch-fiche.liquid
curl -sL "https://chateliers.com/products/le-massif" | grep -o 'ch-massif-[a-z-]*\.webp' | sort -u | wc -l
```

Attendu : 6.

- [ ] **Étape 8 : commit**

```bash
git add "Niches/arbre-a-chat/assets/sections" "Niches/arbre-a-chat/build-theme/sections/ch-fiche.liquid" "Niches/arbre-a-chat/build-theme/images_urls.json" "Niches/arbre-a-chat/build-theme/verif_images.py"
git commit -m "feat(arbre-a-chat): les six images de sections du Massif, sans texte grave"
```

---

### Tâche 10 : vague 4c, les vignettes du carton

**Fichiers :**
- Créer : 8 fichiers `../assets/sections/ch-off-*.webp`
- Modifier : `sections/ch-fiche-produit.liquid` (blocs `lignes_carton` et `lignes_carton_mob`)
- Modifier : `sections/ch-fiche.liquid` lignes 107, 115, 547, 555
- Modifier : `verif_images.py`

**Interfaces :**
- Consomme : `images_sections.VIGNETTES`.

Le bloc « dans le carton » rend huit clés différentes, pas deux. Et `deux-planches` est écrit dans le métachamp de `planche-murale-sisal-lot-de-2` sans avoir de `{% when %}` : cette ligne ne s'affiche pas aujourd'hui. Le `when` manquant se pose ici.

- [ ] **Étape 1 : écrire les checks qui échouent**

Ajouter à `verif_images.py`, avant `def main():` :

```python
PRODUIT = (RACINE / "sections" / "ch-fiche-produit.liquid").read_text(encoding="utf-8")


@check("les huit cles d'offert ont leur vignette")
def _vignettes():
    for f in ("ch-off-guide.webp", "ch-off-jouet.webp", "ch-off-visserie.webp",
              "ch-off-chevilles.webp", "ch-off-tenons.webp", "ch-off-boucle.webp",
              "ch-off-planches.webp"):
        assert f in PRODUIT, f"{f} absent de ch-fiche-produit.liquid"
    assert "ch-off-sangle.webp" in FICHE, "la sangle du Massif n'a pas sa vignette"


@check("deux-planches a enfin son when")
def _deux_planches():
    assert "when 'deux-planches'" in PRODUIT, \
        "planche-murale-sisal-lot-de-2 annonce un carton ampute"


@check("plus de svg generique dans les deux blocs du carton")
def _plus_de_svg():
    for depart in ("capture lignes_carton -", "capture lignes_carton_mob -"):
        i = PRODUIT.index(depart)
        bloc = PRODUIT[i:PRODUIT.index("endcapture", i)]
        assert "<svg" not in bloc, f"un SVG generique reste dans le bloc {depart}"


@check("aucune image de section au-dessus de 250 Ko")
def _poids():
    lourds = [(f.name, f.stat().st_size // 1024)
              for f in sorted((RACINE / ".." / "assets" / "sections").glob("*.webp"))
              if f.stat().st_size > 250 * 1024]
    assert not lourds, f"fichiers trop lourds : {lourds}"
```

- [ ] **Étape 2 : lancer, vérifier que ça échoue**

Lancer : `python3 verif_images.py`
Attendu : les quatre nouveaux checks en ECHEC.

- [ ] **Étape 3 : générer les huit vignettes**

Gabarit `vignette`, 1200 × 1200. Objet seul, fond crème `#FDFBF7`, aucune main, aucun texte. Référence de rendu : `../assets/amt0279bg-sq/07-pieces.png` pour la visserie et les tenons, `../assets/chat-cadeau-jouet/01-packshot.png` pour le jouet.

- [ ] **Étape 4 : recadrer, convertir, téléverser**

Reprendre le script de la tâche 9, étape 4, en remplaçant `MASSIF` par `VIGNETTES`.

Attendu : 8 lignes `ok`, `images_urls.json` à 70 entrées.

- [ ] **Étape 5 : remplacer les SVG par les vignettes**

Dans `sections/ch-fiche-produit.liquid`, pour chaque `{% when %}` du bloc `lignes_carton` puis du bloc `lignes_carton_mob`, remplacer le `<svg ...>...</svg>` par, en substituant l'URL lue dans `images_urls.json` :

```liquid
<img src="<URL de ch-off-<cle>.webp>" alt="<alt de VIGNETTES>" width="1200" height="1200" loading="lazy" style="width: 18px; height: 18px; border-radius: 4px; object-fit: cover; flex-shrink: 0;">
```

Ajouter le cas manquant, à la même place dans les deux blocs :

```liquid
{%- when 'deux-planches' -%}
<div style="display: flex; align-items: flex-start; gap: 10px;">
  <img src="<URL de ch-off-planches.webp>" alt="Les deux planches murales empilees, vues de dessus" width="1200" height="1200" loading="lazy" style="width: 18px; height: 18px; border-radius: 4px; object-fit: cover; flex-shrink: 0;">
  <div style="display: flex; flex-direction: column;">
    <span style="font-size: 14.5px; font-weight: 600; color: #2B1F14;">Les deux planches</span>
    <span style="font-size: 13.5px; color: #8A7860;">Elles se posent l'une au-dessus de l'autre</span>
  </div>
  <span style="margin-left: auto; font-size: 12px; font-weight: 700; color: #B4532A;">INCLUS</span>
</div>
```

Dans `sections/ch-fiche.liquid`, faire de même lignes 107 et 115 pour la sangle et le guide, puis lignes 547 et 555 pour leurs jumelles mobiles.

- [ ] **Étape 6 : lancer les checks et vérifier la fiche des planches**

Lancer : `python3 verif_images.py`
Attendu : `13/13`.

```bash
python3 push_sections.py --theme=199333577087 sections/ch-fiche-produit.liquid sections/ch-fiche.liquid
curl -sL "https://vzfbgt-k0.myshopify.com/products/planche-murale-sisal-lot-de-2?preview_theme_id=199333577087" \
  | grep -c "Les deux planches"
```

Attendu : au moins 1. La ligne manquante s'affiche enfin.

- [ ] **Étape 7 : publier, mesurer, boucler**

```bash
python3 push_sections.py sections/ch-fiche-produit.liquid sections/ch-fiche.liquid
python3 verif_fiche.py
python3 verif_conformite.py
python3 seo_audit.py
```

Attendu : `verif_fiche.py` à 24/24, `verif_conformite.py` sans écart, `seo_audit.py` sans `alt` vide.

Puis capture CDP en 390 px et en 1440 px sur trois fiches, une par gabarit, pour vérifier que le sujet des bandeaux tient dans le cadre mobile :

```bash
python3 ../../../_Scripts/cdp_headless.py https://chateliers.com/products/le-massif
python3 ../../../_Scripts/cdp_headless.py https://chateliers.com/products/hamac-mural
python3 ../../../_Scripts/cdp_headless.py https://chateliers.com/products/mur-complet-parcours-hamac
```

- [ ] **Étape 8 : commit et mise à jour de la record card**

```bash
git add "Niches/arbre-a-chat/assets/sections" "Niches/arbre-a-chat/build-theme/sections" "Niches/arbre-a-chat/build-theme/images_urls.json" "Niches/arbre-a-chat/build-theme/verif_images.py" "Niches/arbre-a-chat/_index.md"
git commit -m "feat(arbre-a-chat): les huit vignettes du carton, et la ligne des deux planches qui manquait"
```

Mettre `updated` et `etape_suivante` à jour dans le frontmatter de `Niches/arbre-a-chat/_index.md`, en notant ce qui reste ouvert : l'onglet Infos du Massif et ses cotes en surcouche, et les deux slides de galerie qui portent encore des avis inventés et un délai non constaté.
