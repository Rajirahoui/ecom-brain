---
type: plan
niche: doudou-peluche
marque: Calinuage
date: 2026-11-01
---

# Plan d'exécution — ebook « Les 7 premiers jours » (Calinuage)

> **Pour les exécutants :** SOUS-SKILL REQUIS : `superpowers:subagent-driven-development` ou `superpowers:executing-plans`, tâche par tâche. Les étapes sont en cases à cocher.

**Goal :** produire un PDF A4 de 12 pages, illustré, offert avec chaque commande contenant une peluche, et préparer sans rien publier le circuit de diffusion.

**Architecture :** un dossier `build-theme/ebook/` qui tient le contenu (données Python), le gate de copy, le rendu HTML, la série d'images ChatGPT et la production du PDF. Le circuit de diffusion est produit en fichiers locaux, jamais poussé. Tout réemploie ce que la niche a déjà : le pilote img2img de `carrousel_peluches.py`, les listes de mots interdits de `outils/gate_articles.py`, les tests de `build-theme/tests/`.

**Tech Stack :** Python 3, HTML/CSS imprimés en A4, Chrome headless par CDP (`_Scripts/cdp_headless.py`), pytest.

**Spec :** `Niches/doudou-peluche/Design, ebook offert « Les 7 premiers jours » (2026-11-01).md`

## Contraintes globales

Valeurs copiées du design, elles s'appliquent à toutes les tâches.

- Exactement **12 pages**, PDF sous **4 Mo**.
- **Zéro tiret cadratin** (`—`) dans tout texte client.
- Mots bannis : la liste `MOTS_BANNIS` de `outils/gate_articles.py`.
- Interdits du pivot du 20/10 : la liste `PIVOT_INTERDIT` de `outils/gate_articles.py` (« certificat », « en 71 », « norme ce », « marquage ce », « dès la naissance », « ne convient pas aux moins de »).
- Zéro promesse de sommeil, zéro affirmation sur le contenu du colis, zéro prix, zéro lien produit.
- Voix du BRIEF : vouvoiement, « nous », phrases courtes, zéro emoji.
- Images : **aucune personne**, aucune main, aucune silhouette.
- Tokens : fond `#FBF8F2`, encre `#273444`, bleu `#3D6A8E`, bleu clair `#CFE3F2` et `#EAF3FA`, filets `#E3DDD2`. Titres Fraunces, texte Nunito, auto-hébergés depuis `theme/assets/`. **Aucun appel à Google Fonts.**
- **Rien n'est poussé sur le thème ni sur la boutique.** Le thème en ligne est MAIN. Les tâches produisent des fichiers locaux ; Raji pousse après revue.

## Points de vigilance

Cinq façons de rater que le design implique sans qu'une tâche les exerce d'office. Chacune reçoit son test dans la tâche qui porte le code.

1. **Quota ChatGPT épuisé en pleine série** : la limite arrive comme un message texte normal, elle se déguise en timeout. La série doit s'arrêter net, garder les images déjà tirées, et le dire. → tâche 4.
2. **Rendu identique à une image déjà tirée** (fil qui resert une image déjà payée) : doit faire échouer la série, pas entrer dans le PDF. → tâche 4.
3. **Un lien de la page 12 mort ou qui redirige ailleurs** : le gate doit refuser, pas avertir. → tâche 1.
4. **Apostrophes et accents** : « dès la naissance » écrit avec une apostrophe typographique, ou en capitales, doit être attrapé comme la forme simple. → tâche 1.
5. **PDF imprimé avant que les polices soient chargées** : le texte sort en police de secours sans erreur. L'impression attend `document.fonts.ready`. → tâche 5.

---

### Tâche 1 — Contenu des 12 pages et gate de copy

**Fichiers**
- Créer : `Niches/doudou-peluche/build-theme/ebook/contenu.py`
- Créer : `Niches/doudou-peluche/build-theme/ebook/gate_ebook.py`
- Créer : `Niches/doudou-peluche/build-theme/tests/test_ebook_contenu.py`

**Interfaces**
- Consomme : `MOTS_BANNIS`, `PIVOT_INTERDIT` importés de `outils/gate_articles.py`.
- Produit : `contenu.PAGES` (liste de 12 dicts) et `gate_ebook.controler(pages, hors_ligne=False) -> list[str]` qui rend la liste des refus, vide si tout passe.

Chaque entrée de `PAGES` porte : `cle`, `titre`, `chapeau`, `geste`, `repere`, `eviter`, `image`, `legende`. Les pages hors jour laissent à vide ce qui ne les concerne pas. Le texte des 12 pages suit le tableau § 4 du design, dans la voix du BRIEF.

- [ ] **Étape 1 : écrire le test qui échoue**

```python
def test_douze_pages():
    assert len(contenu.PAGES) == 12

def test_aucun_tiret_cadratin():
    assert gate_ebook.controler(contenu.PAGES, hors_ligne=True) == []

def test_refuse_le_tiret_cadratin():
    piege = [{**contenu.PAGES[0], "chapeau": "un guide — tout doux"}]
    assert any("tiret cadratin" in r for r in gate_ebook.controler(piege, hors_ligne=True))

def test_refuse_le_pivot_malgre_apostrophe_et_capitales():
    piege = [{**contenu.PAGES[0], "chapeau": "DÈS LA NAISSANCE"}]
    assert gate_ebook.controler(piege, hors_ligne=True) != []
    piege = [{**contenu.PAGES[0], "chapeau": "il n’y a pas de certificat"}]
    assert gate_ebook.controler(piege, hors_ligne=True) != []

def test_refuse_un_lien_mort_page_12():
    piege = [{**contenu.PAGES[11], "sources": [("Titre", "https://exemple.invalid/404")]}]
    assert any("lien" in r for r in gate_ebook.controler(piege))
```

- [ ] **Étape 2 : lancer, vérifier l'échec**

Run : `cd Niches/doudou-peluche/build-theme && python3 -m pytest tests/test_ebook_contenu.py -v`
Attendu : FAIL, module `ebook.contenu` absent.

- [ ] **Étape 3 : écrire `contenu.PAGES`**

Les 12 pages du § 4 du design. Page 12 porte en plus `sources`, liste de couples `(libellé, url)`. Les trois sources candidates du § 8 sont **ouvertes et relues** avant d'être écrites ; celle qui ne dit pas ce qu'on lui fait dire est retirée, pas remplacée au jugé.

- [ ] **Étape 4 : écrire `controler(pages, hors_ligne=False) -> list[str]`**

Normalise avant de chercher : minuscules, apostrophes typographiques ramenées à l'apostrophe droite, accents conservés. Contrôle le nombre de pages, le tiret cadratin, `MOTS_BANNIS`, `PIVOT_INTERDIT`, les emoji, et hors `--hors-ligne` ouvre chaque url de `sources` en exigeant un 200 sans redirection vers un autre domaine.

- [ ] **Étape 5 : lancer, vérifier le passage**

Run : `python3 -m pytest tests/test_ebook_contenu.py -v` → PASS

- [ ] **Étape 6 : commit**

```bash
git add Niches/doudou-peluche/build-theme/ebook/contenu.py Niches/doudou-peluche/build-theme/ebook/gate_ebook.py Niches/doudou-peluche/build-theme/tests/test_ebook_contenu.py
git commit -m "feat(calinuage): contenu des 12 pages du guide et son gate de copy"
```

---

### Tâche 2 — Impression PDF dans le pilote CDP

**Fichiers**
- Modifier : `_Scripts/cdp_headless.py`
- Créer : `_Scripts/tests/test_cdp_pdf.py`

**Interfaces**
- Produit : `imprimer_pdf(url: str, sortie: Path, largeur_po: float = 8.27, hauteur_po: float = 11.69) -> Path`, qui attend `document.fonts.ready` avant `Page.printToPDF` et écrit les octets décodés.

- [ ] **Étape 1 : écrire le test qui échoue**

```python
def test_imprime_un_html_local_en_pdf(tmp_path):
    page = tmp_path / "p.html"
    page.write_text("<!doctype html><title>t</title><body>bonjour")
    pdf = cdp_headless.imprimer_pdf(page.as_uri(), tmp_path / "p.pdf")
    assert pdf.read_bytes()[:5] == b"%PDF-"

def test_attend_les_polices_avant_impression():
    assert "document.fonts.ready" in inspect.getsource(cdp_headless.imprimer_pdf)
```

- [ ] **Étape 2 : lancer, vérifier l'échec**

Run : `python3 -m pytest _Scripts/tests/test_cdp_pdf.py -v`
Attendu : FAIL, `imprimer_pdf` n'existe pas.

- [ ] **Étape 3 : implémenter `imprimer_pdf`**

Même plomberie websocket que les fonctions de capture déjà dans le fichier. `Page.printToPDF` rend du base64 ; `printBackground` à vrai, marges à zéro.

- [ ] **Étape 4 : lancer, vérifier le passage** → PASS

- [ ] **Étape 5 : commit**

```bash
git add _Scripts/cdp_headless.py _Scripts/tests/test_cdp_pdf.py
git commit -m "feat(scripts): impression PDF par CDP, polices chargées avant le tir"
```

---

### Tâche 3 — Rendu HTML des 12 pages

**Fichiers**
- Créer : `Niches/doudou-peluche/build-theme/ebook/rendu.py`
- Créer : `Niches/doudou-peluche/build-theme/tests/test_ebook_rendu.py`

**Interfaces**
- Consomme : `contenu.PAGES` (tâche 1).
- Produit : `rendu.html(pages, images: dict[str, Path] | None) -> str`. Une image absente rend un bloc gris à sa place, pour que la mise en page se travaille avant la série ChatGPT.

Patron de mise en page : `output/ebook-chateliers/build.py`, reteinté aux tokens Calinuage. Pages de 794 × 1123 px. Polices lues dans `theme/assets/fraunces-latin.woff2` et `nunito-latin.woff2`, inlinées en base64 dans une règle `@font-face`.

- [ ] **Étape 1 : écrire le test qui échoue**

```python
def test_douze_sections_page():
    assert rendu.html(contenu.PAGES, None).count('class="page"') == 12

def test_aucune_police_distante():
    assert "fonts.googleapis" not in rendu.html(contenu.PAGES, None)

def test_les_tokens_de_marque_sont_la():
    out = rendu.html(contenu.PAGES, None)
    assert "#FBF8F2" in out and "#273444" in out and "#3D6A8E" in out

def test_image_absente_ne_casse_pas_le_rendu():
    assert "<img" not in rendu.html(contenu.PAGES, {})
```

- [ ] **Étape 2 : lancer, vérifier l'échec** → FAIL

- [ ] **Étape 3 : implémenter `rendu.html`**

- [ ] **Étape 4 : lancer, vérifier le passage** → PASS

- [ ] **Étape 5 : commit**

```bash
git add Niches/doudou-peluche/build-theme/ebook/rendu.py Niches/doudou-peluche/build-theme/tests/test_ebook_rendu.py
git commit -m "feat(calinuage): rendu HTML A4 du guide, tokens et polices locales"
```

---

### Tâche 4 — Les 8 images ChatGPT

**Fichiers**
- Créer : `Niches/doudou-peluche/build-theme/ebook/images.py`
- Créer : `Niches/doudou-peluche/build-theme/tests/test_ebook_images.py`

**Interfaces**
- Consomme : `_chat`, `_ferme`, `ATTENTE_MAX`, `PAS`, `envoyer_avec_references`, `tirer_rendu`, `compte`, `doublon` tels que `carrousel_peluches.py` les importe et les définit.
- Produit : `images.SCENES` (liste de 8 dicts `cle`, `fichier`, `scene`), `images.REFERENCES` (liste des `Path` de verrous produit et de la première référence de rendu), `images.consigne(scene) -> str`, `images.generer(cles=None)` qui écrit dans `Niches/doudou-peluche/assets/ebook/`, et `images.doublon` réexporté depuis `carrousel_peluches`.

Verrou produit : les photos de `assets/ours-boucle/`. Image de rendu : la dernière image validée de la série, `visuels/ambiance/cal-chambre.jpg` pour la première. Une image déjà sur le disque est sautée, donc la série est relançable.

- [ ] **Étape 1 : écrire le test qui échoue**

```python
def test_huit_scenes():
    assert len(images.SCENES) == 8

def test_chaque_consigne_interdit_les_personnes():
    for s in images.SCENES:
        c = images.consigne(s)
        assert "No people in frame" in c and "no hand" in c and "no woman" in c

def test_les_references_existent():
    for r in images.REFERENCES:
        assert r.exists(), r

def test_le_quota_arrete_la_serie(monkeypatch):
    # la limite arrive comme un message texte : aucun rendu neuf au bout de ATTENTE_MAX
    monkeypatch.setattr(images, "compte", lambda: 0)
    with pytest.raises(SystemExit, match="quota"):
        images.generer(["01"])

def test_un_rendu_doublon_arrete_la_serie(tmp_path):
    a, b = tmp_path / "a.png", tmp_path / "b.png"
    a.write_bytes(b"XX"); b.write_bytes(b"XX")
    assert images.doublon(b) == "a.png"
```

- [ ] **Étape 2 : lancer, vérifier l'échec** → FAIL

- [ ] **Étape 3 : écrire `SCENES` et `consigne(scene) -> str`**

Les 8 scènes du § 5 du design. La consigne reprend la grammaire de `carrousel_peluches.consigne` : image 1 = référence de rendu, image 2 = verrou produit à reproduire à l'identique, décor `DECOR`, puis la scène, puis « No text at all in the image », le retrait des marques, et la règle de personnes en version sans personne.

- [ ] **Étape 4 : écrire `generer(cles=None)`**

Même boucle que `carrousel_peluches.generer` : fil neuf par image, trois essais sur coupure avant envoi, attente d'un rendu neuf, refus du doublon. Message d'arrêt explicite sur le quota.

- [ ] **Étape 5 : lancer les tests** → PASS

- [ ] **Étape 6 : lancer la vraie série**

Run : `cd Niches/doudou-peluche/build-theme && python3 ebook/images.py`
Prérequis : Chrome de debug ouvert sur chatgpt.com, et **Raji ne génère rien de son côté**.
Attendu : 8 fichiers dans `assets/ebook/`. Chaque image regardée à l'œil avant la suite : une personne, une main ou une silhouette = fichier supprimé et relance.

- [ ] **Étape 7 : commit**

```bash
git add Niches/doudou-peluche/build-theme/ebook/images.py Niches/doudou-peluche/build-theme/tests/test_ebook_images.py Niches/doudou-peluche/assets/ebook/
git commit -m "feat(calinuage): les 8 images du guide, série img2img sans personne"
```

---

### Tâche 5 — Production du PDF et contrôle final

**Fichiers**
- Créer : `Niches/doudou-peluche/build-theme/ebook/produire.py`
- Créer : `Niches/doudou-peluche/build-theme/tests/test_ebook_produire.py`

**Interfaces**
- Consomme : `contenu.PAGES`, `gate_ebook.controler`, `rendu.html`, `cdp_headless.imprimer_pdf`.
- Produit : `produire.main() -> Path` vers `build-theme/assets/guide-7-premiers-jours.pdf`, et `produire.controler(pdf: Path) -> list[str]`.

`main()` refuse de rendre la main si le gate renvoie un refus, si le PDF n'a pas 12 pages, ou s'il dépasse 4 Mo. Images recompressées en JPEG qualité 85 avant inlining.

- [ ] **Étape 1 : écrire le test qui échoue**

La fixture `pdf_de(nb)` écrit dans `tmp_path` un PDF minimal de `nb` pages, pour que le contrôle du compte se teste sans lancer Chrome. Elle vit dans le fichier de test.

```python
def test_refuse_un_pdf_trop_lourd(tmp_path):
    gros = tmp_path / "g.pdf"; gros.write_bytes(b"%PDF-" + b"0" * (4 * 1024 * 1024 + 1))
    assert any("4 Mo" in r for r in produire.controler(gros))

def test_refuse_un_nombre_de_pages_faux(tmp_path, pdf_de):
    assert any("12 pages" in r for r in produire.controler(pdf_de(nb=11)))

def test_le_gate_bloque_la_production(monkeypatch):
    monkeypatch.setattr(produire.gate_ebook, "controler", lambda *a, **k: ["refus de test"])
    with pytest.raises(SystemExit):
        produire.main()
```

- [ ] **Étape 2 : lancer, vérifier l'échec** → FAIL

- [ ] **Étape 3 : implémenter `controler` puis `main`**

- [ ] **Étape 4 : lancer les tests** → PASS

- [ ] **Étape 5 : produire le vrai PDF**

Run : `python3 ebook/produire.py`
Attendu : chemin du PDF, 12 pages, poids affiché sous 4 Mo. Le PDF est ouvert et relu page par page avant la suite.

- [ ] **Étape 6 : commit**

```bash
git add Niches/doudou-peluche/build-theme/ebook/produire.py Niches/doudou-peluche/build-theme/tests/test_ebook_produire.py Niches/doudou-peluche/build-theme/assets/guide-7-premiers-jours.pdf
git commit -m "feat(calinuage): production du PDF du guide, 12 pages et 4 Mo bloquants"
```

---

### Tâche 6 — Circuit de diffusion, préparé et non poussé

**Fichiers**
- Créer : `Niches/doudou-peluche/build-theme/ebook/diffusion.py`
- Créer : `Niches/doudou-peluche/build-theme/tests/test_ebook_diffusion.py`

**Interfaces**
- Produit : `diffusion.page_liquid() -> str` et `diffusion.bloc_email(gabarit: str) -> str` pour `gabarit` dans `{"commande", "expedition"}`. Les deux écrivent dans `build-theme/ebook/sortie/`, rien ne part vers Shopify.

Patrons : `arbre-a-chat/build-theme/guide_email.py` pour la forme du bloc et ses marqueurs de début et de fin, `guide_heberger.py` pour le lien stable.

- [ ] **Étape 1 : écrire le test qui échoue**

```python
def test_le_bloc_est_conditionne_au_type_peluche():
    for g in ("commande", "expedition"):
        assert "Peluche" in diffusion.bloc_email(g)

def test_les_deux_blocs_pointent_le_lien_stable_pas_le_cdn():
    for g in ("commande", "expedition"):
        bloc = diffusion.bloc_email(g)
        assert "calinuage.com/guide-pdf" in bloc and "cdn.shopify.com" not in bloc

def test_la_page_est_en_noindex():
    assert 'name="robots"' in diffusion.page_liquid() and "noindex" in diffusion.page_liquid()

def test_la_page_ne_promet_aucun_delai_ni_prix():
    page = diffusion.page_liquid()
    assert "€" not in page and "jours ouvrés" not in page
```

- [ ] **Étape 2 : lancer, vérifier l'échec** → FAIL

- [ ] **Étape 3 : implémenter les deux fonctions**

- [ ] **Étape 4 : lancer les tests** → PASS

- [ ] **Étape 5 : commit**

```bash
git add Niches/doudou-peluche/build-theme/ebook/diffusion.py Niches/doudou-peluche/build-theme/tests/test_ebook_diffusion.py Niches/doudou-peluche/build-theme/ebook/sortie/
git commit -m "feat(calinuage): page du guide et blocs e-mail, prêts à pousser"
```

---

## Ce que Raji fait, et seulement lui

1. Relire le PDF.
2. Pousser la page et héberger le PDF, quand la boutique sait encaisser.
3. Coller les deux blocs dans Paramètres > Notifications (aucune API n'écrit les gabarits de notification).
4. Une fois seulement l'étape 3 faite : le bandeau header et le pied de page annoncent le guide.
