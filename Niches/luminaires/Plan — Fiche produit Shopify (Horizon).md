---
type: plan
niche: luminaires
cerveau: TECHNIQUE
etape: 6
store: sduiz1-1g.myshopify.com
theme_source: 207115059530 (Horizon, main)
created: 2026-09-08
updated: 2026-09-08
tags: [shopify, horizon, liquid, fiche-produit, estrora]
---

# Plan — Porter la fiche produit validée en thème Shopify Horizon

> **Pour l'exécutant :** SOUS-SKILL REQUIS — `superpowers:subagent-driven-development` (recommandé) ou `superpowers:executing-plans`. Les étapes sont en cases à cocher.

**But** — Porter la maquette fiche produit validée par Raji le 2026-09-07 sur le thème Horizon d'Estrora, sans jamais toucher au thème publié.

**Architecture** — Horizon ne possède pas de `sections/main-product.liquid`. La fiche est rendue par `sections/product-information.liquid`, composée de **blocs de thème** déclarés dans `templates/product.json`. On garde donc les blocs natifs pour tout ce qui existe déjà (galerie, prix, sélecteurs de variantes, bouton d'achat, accordéons) et on n'écrit de Liquid que pour les cinq parties que Horizon n'a pas : bande de réassurance, simulateur d'échelle, engagements, FAQ produit et section de transparence.

**Stack** — Shopify Liquid, blocs de thème Horizon, Admin REST Asset API (`2025-07`), CSS sans framework, zéro JavaScript de dépendance externe.

**Spec** — `Niches/luminaires/maquette-src/valide/2026-09-07-fiche-produit/` (`Fiche.dc.html` 1045 l., `FicheMobile.dc.html` 939 l., `README.md`, captures de contrôle).

**Emplacement de ce plan** — rangé dans `Niches/luminaires/` et non dans `docs/`, parce que la table de source de vérité de `CLAUDE.md` place les artefacts d'une niche dans `Niches/<niche>/`.

## Contraintes globales

Elles s'appliquent à **chaque** tâche, sans être répétées ensuite.

- **Jamais d'écriture sur le thème `main` publié (207115059530).** Tout se fait sur la copie non publiée créée en tâche 1.
- **Palette, copiée telle quelle de la maquette** — fond `#E9E3D8` · texte `#241F19` · laiton `#8A6220` · laiton foncé (survol) `#5E4214`.
- **Typographie** — `Marcellus, Georgia, serif` pour les titres · `Jost, 'Helvetica Neue', sans-serif` graisses 300/400/500 pour le corps.
- **Interdits de gate, repris du README de la maquette** — aucun prix barré ni « Économisez X », aucun badge Soldes, aucun compte à rebours, aucune note ni témoignage client, aucune garantie commerciale de marque. La garantie affichée est **la garantie légale de conformité de 2 ans**, et le retour est de **14 jours**.
- **Délai de livraison affiché** — 2 à 9 jours ouvrés (1-2 de préparation, 1-7 d'acheminement). C'est le seul délai paramétré sur le store.
- **Aucune donnée inventée.** Une caractéristique non sourcée ne s'affiche pas : le bloc la masque, il ne la remplit pas.
- **Français** — accents corrects partout, y compris dans les `label` et `info` des schémas.
- **Chaque fichier poussé par l'Asset API** `PUT /admin/api/2025-07/themes/<THEME_ID>/assets.json` avec `{"asset":{"key":"...","value":"..."}}`.
- **Identifiants** — `~/.shopify-ecombrain.env`, jamais dans le vault. Jeton valable 24 h, renouvelé par `bash _Scripts/shopify_token.sh`.

---

## Structure des fichiers

| Fichier | Responsabilité |
|---|---|
| `assets/estrora.css` | tokens de marque + styles des cinq blocs custom. Un seul fichier CSS, chargé une fois. |
| `layout/theme.liquid` | **modifié** — une ligne de `stylesheet_tag` et le préchargement des deux polices. |
| `blocks/estrora-reassurance.liquid` | bande pleine largeur, 4 mentions en boucle. |
| `blocks/estrora-simulateur.liquid` | simulateur d'échelle : le luminaire au bon diamètre au-dessus d'une table de 160 cm, verdict écrit. |
| `blocks/estrora-engagements.liquid` | trois engagements + garantie légale. Remplace la fausse garantie de marque. |
| `blocks/estrora-faq.liquid` | accordéon de 5 objections, alimenté par des `blocks` imbriqués. |
| `blocks/estrora-transparence.liquid` | « ce que nous affichons, ce que nous n'affichons pas » — l'angle de la niche. |
| `templates/product.json` | **remplacé** — compose blocs natifs + blocs custom dans l'ordre de la maquette. |

Un bloc de thème Horizon dont le nom **ne commence pas** par `_` est ajoutable par le marchand dans l'éditeur. Les cinq blocs custom sont donc nommés sans underscore.

---

### Tâche 1 : Thème de travail isolé

**Fichiers** — aucun fichier local. Opération API seule.

**Produit** — un `THEME_ID` de copie non publiée, réutilisé par toutes les tâches suivantes.

- [ ] **Étape 1 : dupliquer le thème publié**

```bash
cd "/Users/redle/Desktop/Ecom Brain"
set -a && . "$HOME/.shopify-ecombrain.env" && set +a
curl -sS -X POST "https://${SHOPIFY_SHOP}/admin/api/2025-07/themes.json" \
  -H "X-Shopify-Access-Token: ${SHOPIFY_ACCESS_TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{"theme":{"name":"Estrora — fiche produit (travail)","src":"","role":"unpublished"}}'
```

Si `src` vide est refusé, dupliquer par copie d'assets : lister les 481 clés du thème 207115059530 et les réécrire une à une dans le nouveau thème.

- [ ] **Étape 2 : vérifier que la copie existe et n'est PAS publiée**

```bash
curl -sS "https://${SHOPIFY_SHOP}/admin/api/2025-07/themes.json" \
  -H "X-Shopify-Access-Token: ${SHOPIFY_ACCESS_TOKEN}" | python3 -m json.tool | grep -E '"id"|"role"|"name"'
```

Attendu : le thème `207115059530` reste `"role": "main"`. Le nouveau est `"role": "unpublished"`.

- [ ] **Étape 3 : noter l'identifiant**

Écrire le `THEME_ID` obtenu en tête de ce plan, sous « Contraintes globales ». Toutes les tâches suivantes l'utilisent.

- [ ] **Étape 4 : commit**

```bash
git add "Niches/luminaires/Plan — Fiche produit Shopify (Horizon).md"
git commit -m "plan: portage de la fiche produit validée sur Horizon"
```

---

### Tâche 2 : Tokens de marque

**Fichiers** — Créer `assets/estrora.css` · Modifier `layout/theme.liquid`

**Interfaces** — Produit les variables CSS `--e-fond`, `--e-texte`, `--e-laiton`, `--e-laiton-fonce`, `--e-serif`, `--e-sans`. Les cinq blocs des tâches 3 à 7 les consomment et n'écrivent aucune couleur en dur.

- [ ] **Étape 1 : écrire le test de rendu**

Créer `_Scripts/theme_check.sh` :

```bash
#!/usr/bin/env bash
# theme_check.sh <THEME_ID> <motif> — vérifie qu'un motif est présent dans une fiche produit rendue.
set -euo pipefail
THEME_ID="$1"; MOTIF="$2"
: "${SHOPIFY_SHOP:?}" "${SHOPIFY_ACCESS_TOKEN:?}" "${SHOPIFY_STOREFRONT_PASSWORD:?}"
JAR=$(mktemp)
curl -sS -c "$JAR" -d "form_type=storefront_password&utf8=%E2%9C%93&password=${SHOPIFY_STOREFRONT_PASSWORD}" \
  "https://${SHOPIFY_SHOP}/password" > /dev/null
HTML=$(curl -sS -b "$JAR" "https://${SHOPIFY_SHOP}/products/galet-applique-murale-verre-aluminium?preview_theme_id=${THEME_ID}")
rm -f "$JAR"
if grep -q "$MOTIF" <<< "$HTML"; then echo "OK   motif trouvé : $MOTIF"; else echo "FAIL motif absent : $MOTIF"; exit 1; fi
```

`SHOPIFY_STOREFRONT_PASSWORD` est le mot de passe de la vitrine, à ajouter à `~/.shopify-ecombrain.env`. Le récupérer par `GET /admin/api/2025-07/online_store/preferences.json` ou dans l'admin.

- [ ] **Étape 2 : lancer le test, vérifier qu'il échoue**

```bash
chmod +x _Scripts/theme_check.sh
set -a && . "$HOME/.shopify-ecombrain.env" && set +a
bash _Scripts/theme_check.sh "$THEME_ID" "estrora.css"
```

Attendu : `FAIL motif absent : estrora.css`

- [ ] **Étape 3 : écrire la feuille de style**

Contenu de `assets/estrora.css` :

```css
:root{
  --e-fond:#E9E3D8;
  --e-texte:#241F19;
  --e-laiton:#8A6220;
  --e-laiton-fonce:#5E4214;
  --e-serif:Marcellus,Georgia,serif;
  --e-sans:Jost,'Helvetica Neue',sans-serif;
  --e-max:1280px;
}
.estrora{color:var(--e-texte);font-family:var(--e-sans);font-weight:300}
.estrora h1,.estrora h2,.estrora h3{font-family:var(--e-serif);font-weight:400;letter-spacing:.01em}
.estrora a{color:var(--e-laiton);text-decoration:none}
.estrora a:hover{color:var(--e-laiton-fonce)}
.estrora-wrap{max-width:var(--e-max);margin:0 auto;padding:0 24px}
```

Pousser :

```bash
python3 - <<'PY'
import json,os,urllib.request
SHOP=os.environ["SHOPIFY_SHOP"];TOKEN=os.environ["SHOPIFY_ACCESS_TOKEN"];TID=os.environ["THEME_ID"]
v=open("/tmp/estrora.css").read()
r=urllib.request.Request(f"https://{SHOP}/admin/api/2025-07/themes/{TID}/assets.json",
  data=json.dumps({"asset":{"key":"assets/estrora.css","value":v}}).encode(),method="PUT",
  headers={"X-Shopify-Access-Token":TOKEN,"Content-Type":"application/json"})
print(json.load(urllib.request.urlopen(r))["asset"]["key"])
PY
```

- [ ] **Étape 4 : brancher la feuille dans le layout**

Lire `layout/theme.liquid` par l'Asset API, insérer **juste avant** `</head>` :

```liquid
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Marcellus&family=Jost:wght@300;400;500&display=swap">
  {{ 'estrora.css' | asset_url | stylesheet_tag }}
```

Repousser le fichier entier.

- [ ] **Étape 5 : relancer le test, vérifier qu'il passe**

```bash
bash _Scripts/theme_check.sh "$THEME_ID" "estrora.css"
```

Attendu : `OK motif trouvé : estrora.css`

- [ ] **Étape 6 : commit**

```bash
git add _Scripts/theme_check.sh
git commit -m "feat(theme): tokens de marque Estrora et script de contrôle de rendu"
```

---

### Tâche 3 : Bloc bande de réassurance

**Fichiers** — Créer `blocks/estrora-reassurance.liquid`

**Interfaces** — Consomme les variables CSS de la tâche 2. Produit un bloc de type `estrora-reassurance`, référencé par `templates/product.json` en tâche 8.

- [ ] **Étape 1 : lancer le test, vérifier qu'il échoue**

```bash
bash _Scripts/theme_check.sh "$THEME_ID" "estrora-reassurance"
```

Attendu : `FAIL`

- [ ] **Étape 2 : écrire le bloc**

```liquid
{%- comment -%} Bande de réassurance — 4 mentions en boucle. Aucun chiffre commercial. {%- endcomment -%}
<div class="estrora estrora-reassurance" {{ block.shopify_attributes }}>
  <div class="estrora-reassurance__piste">
    {%- for i in (1..2) -%}
      <div class="estrora-reassurance__groupe" aria-hidden="{% if forloop.index > 1 %}true{% else %}false{% endif %}">
        <span>{{ block.settings.m1 }}</span><span>·</span>
        <span>{{ block.settings.m2 }}</span><span>·</span>
        <span>{{ block.settings.m3 }}</span><span>·</span>
        <span>{{ block.settings.m4 }}</span><span>·</span>
      </div>
    {%- endfor -%}
  </div>
</div>
<style>
  .estrora-reassurance{background:var(--e-texte);color:var(--e-fond);overflow:hidden;padding:14px 0}
  .estrora-reassurance__piste{display:flex;width:max-content;animation:estrora-defile 32s linear infinite}
  .estrora-reassurance__groupe{display:flex;gap:28px;padding-right:28px;font-size:14px;letter-spacing:.04em;white-space:nowrap}
  @media (prefers-reduced-motion:reduce){.estrora-reassurance__piste{animation:none}}
  @keyframes estrora-defile{from{transform:translateX(0)}to{transform:translateX(-50%)}}
</style>
{% schema %}
{
  "name": "Estrora — réassurance",
  "settings": [
    {"type":"text","id":"m1","label":"Mention 1","default":"Livraison offerte en France et en Belgique"},
    {"type":"text","id":"m2","label":"Mention 2","default":"Expédition sous 1 à 2 jours ouvrés"},
    {"type":"text","id":"m3","label":"Mention 3","default":"Retour sous 14 jours"},
    {"type":"text","id":"m4","label":"Mention 4","default":"Garantie légale de conformité de 2 ans"}
  ],
  "presets": [{"name":"Estrora — réassurance"}]
}
{% endschema %}
```

Pousser par l'Asset API sous la clé `blocks/estrora-reassurance.liquid`.

- [ ] **Étape 3 : ajouter le bloc au template pour le tester**

Lire `templates/product.json`, ajouter dans `sections.<id>.blocks` une entrée `{"type":"estrora-reassurance","settings":{}}` et son identifiant dans `block_order`. Repousser.

- [ ] **Étape 4 : relancer le test, vérifier qu'il passe**

```bash
bash _Scripts/theme_check.sh "$THEME_ID" "estrora-reassurance"
bash _Scripts/theme_check.sh "$THEME_ID" "Garantie légale de conformité de 2 ans"
```

Attendu : `OK` sur les deux.

- [ ] **Étape 5 : commit**

```bash
git commit --allow-empty -m "feat(theme): bloc bande de réassurance"
```

---

### Tâche 4 : Bloc simulateur d'échelle

C'est le levier absent de tous les concurrents relevés au teardown du 07/09. Il rend visible le diamètre réel au-dessus d'une table de 160 cm et écrit le verdict.

**Fichiers** — Créer `blocks/estrora-simulateur.liquid`

**Interfaces** — Consomme les variables CSS de la tâche 2 et le métachamp `custom.diametre_cm` du produit (nombre entier, en centimètres). Si le métachamp est absent, le bloc ne s'affiche pas.

- [ ] **Étape 1 : créer la définition de métachamp**

```bash
python3 - <<'PY'
import json,os,urllib.request
SHOP=os.environ["SHOPIFY_SHOP"];TOKEN=os.environ["SHOPIFY_ACCESS_TOKEN"]
p={"metafield_definition":{"name":"Diamètre (cm)","namespace":"custom","key":"diametre_cm",
   "type":"number_integer","owner_type":"PRODUCT"}}
r=urllib.request.Request(f"https://{SHOP}/admin/api/2025-07/metafield_definitions.json",
  data=json.dumps(p,ensure_ascii=False).encode("utf-8"),method="POST",
  headers={"X-Shopify-Access-Token":TOKEN,"Content-Type":"application/json; charset=utf-8"})
print(json.load(urllib.request.urlopen(r)))
PY
```

- [ ] **Étape 2 : renseigner le métachamp sur Galet (Ø 13,5 cm → 14, arrondi documenté)**

Le type `number_integer` n'accepte pas de décimale. Poser `14` et écrire dans le bloc « environ », jamais « 13,5 ».

- [ ] **Étape 3 : lancer le test, vérifier qu'il échoue**

```bash
bash _Scripts/theme_check.sh "$THEME_ID" "estrora-simulateur"
```

Attendu : `FAIL`

- [ ] **Étape 4 : écrire le bloc**

```liquid
{%- comment -%} Simulateur d'échelle. Ne s'affiche que si le diamètre est renseigné. {%- endcomment -%}
{%- assign d = product.metafields.custom.diametre_cm.value -%}
{%- if d and d > 0 -%}
  {%- assign table = block.settings.largeur_table | default: 160 -%}
  {%- assign ratio = d | times: 100 | divided_by: table -%}
  <section class="estrora estrora-simu" {{ block.shopify_attributes }}>
    <div class="estrora-wrap">
      <h2>{{ block.settings.titre }}</h2>
      <div class="estrora-simu__scene" role="img"
           aria-label="Le luminaire, d'environ {{ d }} centimètres, dessiné au-dessus d'une table de {{ table }} centimètres.">
        <div class="estrora-simu__objet" style="width:{{ ratio }}%"></div>
        <div class="estrora-simu__table"><span>Table de {{ table }} cm</span></div>
      </div>
      <p class="estrora-simu__verdict">
        {%- if ratio < 25 -%}
          Environ {{ d }} cm au-dessus d'une table de {{ table }} cm : la pièce se lit comme un point de lumière, pas comme une pièce maîtresse. Posez-en deux ou trois alignées si vous voulez qu'elle tienne la table.
        {%- elsif ratio <= 45 -%}
          Environ {{ d }} cm au-dessus d'une table de {{ table }} cm : la proportion est juste pour un exemplaire seul.
        {%- else -%}
          Environ {{ d }} cm au-dessus d'une table de {{ table }} cm : la pièce domine la table. Vérifiez la hauteur sous plafond avant de commander.
        {%- endif -%}
      </p>
    </div>
  </section>
{%- endif -%}
<style>
  .estrora-simu{background:var(--e-fond);padding:64px 0}
  .estrora-simu h2{font-size:30px;margin:0 0 32px}
  .estrora-simu__scene{position:relative;display:flex;flex-direction:column;align-items:center;justify-content:flex-end;min-height:260px}
  .estrora-simu__objet{aspect-ratio:1;border-radius:50%;background:radial-gradient(circle at 50% 45%,#F7E6C4,var(--e-laiton));max-width:220px}
  .estrora-simu__table{width:100%;height:14px;background:var(--e-texte);border-radius:3px;margin-top:40px;position:relative}
  .estrora-simu__table span{position:absolute;top:22px;left:50%;transform:translateX(-50%);font-size:13px;letter-spacing:.04em}
  .estrora-simu__verdict{max-width:640px;margin:56px auto 0;text-align:center;font-size:17px;line-height:1.6}
</style>
{% schema %}
{
  "name": "Estrora — simulateur d'échelle",
  "settings": [
    {"type":"text","id":"titre","label":"Titre","default":"À quoi elle ressemble chez vous"},
    {"type":"number","id":"largeur_table","label":"Largeur de table de référence (cm)","default":160}
  ],
  "presets": [{"name":"Estrora — simulateur d'échelle"}]
}
{% endschema %}
```

- [ ] **Étape 5 : relancer le test, vérifier qu'il passe**

```bash
bash _Scripts/theme_check.sh "$THEME_ID" "estrora-simu"
bash _Scripts/theme_check.sh "$THEME_ID" "Table de 160 cm"
```

- [ ] **Étape 6 : vérifier le cas où le diamètre manque**

Tester la fiche `waveline-suspension-lineaire-led-noire`, qui n'a pas le métachamp. Le bloc doit être **absent** du HTML, pas vide.

```bash
! bash _Scripts/theme_check.sh "$THEME_ID" "estrora-simu" && echo "OK bloc masqué sans diamètre"
```

- [ ] **Étape 7 : commit**

```bash
git commit --allow-empty -m "feat(theme): bloc simulateur d'échelle"
```

---

### Tâche 5 : Bloc engagements

Remplace la « garantie 2 ans Protection <marque> » des concurrents par la garantie légale, vraie et opposable.

**Fichiers** — Créer `blocks/estrora-engagements.liquid`

- [ ] **Étape 1 : lancer le test, vérifier qu'il échoue**

```bash
bash _Scripts/theme_check.sh "$THEME_ID" "estrora-engagements"
```

- [ ] **Étape 2 : écrire le bloc**

```liquid
<section class="estrora estrora-engagements" {{ block.shopify_attributes }}>
  <div class="estrora-wrap">
    <h2>{{ block.settings.titre }}</h2>
    <ul>
      <li><strong>Garantie légale de conformité</strong><span>2 ans, prévue par le code de la consommation. Nous n'y ajoutons aucune garantie commerciale.</span></li>
      <li><strong>Retour sous 14 jours</strong><span>Délai légal de rétractation, à compter de la réception.</span></li>
      <li><strong>Expédition sous 1 à 2 jours ouvrés</strong><span>Acheminement de 1 à 7 jours. Soit 2 à 9 jours en tout.</span></li>
      <li><strong>Ce que nous ne savons pas, nous l'écrivons</strong><span>Une caractéristique non mesurée reste absente de la fiche. Elle n'est jamais approximée.</span></li>
    </ul>
  </div>
</section>
<style>
  .estrora-engagements{padding:64px 0;background:var(--e-fond)}
  .estrora-engagements h2{font-size:30px;margin:0 0 32px}
  .estrora-engagements ul{list-style:none;margin:0;padding:0;display:grid;gap:24px;grid-template-columns:repeat(auto-fit,minmax(240px,1fr))}
  .estrora-engagements li{border-top:1px solid rgba(36,31,25,.18);padding-top:16px;display:flex;flex-direction:column;gap:8px}
  .estrora-engagements strong{font-family:var(--e-serif);font-weight:400;font-size:18px}
  .estrora-engagements span{font-size:14px;line-height:1.6;opacity:.8}
</style>
{% schema %}
{
  "name": "Estrora — engagements",
  "settings": [{"type":"text","id":"titre","label":"Titre","default":"Nos engagements"}],
  "presets": [{"name":"Estrora — engagements"}]
}
{% endschema %}
```

- [ ] **Étape 3 : relancer le test, vérifier qu'il passe**

```bash
bash _Scripts/theme_check.sh "$THEME_ID" "Garantie légale de conformité"
```

- [ ] **Étape 4 : vérifier qu'aucun interdit n'est réintroduit**

```bash
for MOT in "Économisez" "Soldes" "prix barré" "4,6/5" "Protection Estrora" "90 jours"; do
  if bash _Scripts/theme_check.sh "$THEME_ID" "$MOT" 2>/dev/null; then echo "ALERTE : interdit présent — $MOT"; exit 1; fi
done
echo "OK aucun motif interdit"
```

- [ ] **Étape 5 : commit**

```bash
git commit --allow-empty -m "feat(theme): bloc engagements avec garantie légale"
```

---

### Tâche 6 : Bloc FAQ produit

**Fichiers** — Créer `blocks/estrora-faq.liquid`

**Interfaces** — Utilise le bloc natif `blocks/_accordion-row.liquid` si son schéma l'autorise en imbrication ; sinon, accordéon natif `<details>`/`<summary>`, sans JavaScript.

- [ ] **Étape 1 : lire le bloc natif pour décider**

```bash
python3 - <<'PY'
import json,os,urllib.request,urllib.parse
SHOP=os.environ["SHOPIFY_SHOP"];TOKEN=os.environ["SHOPIFY_ACCESS_TOKEN"];TID=os.environ["THEME_ID"]
q=urllib.parse.urlencode({"asset[key]":"blocks/_accordion-row.liquid"})
r=urllib.request.Request(f"https://{SHOP}/admin/api/2025-07/themes/{TID}/assets.json?{q}",
  headers={"X-Shopify-Access-Token":TOKEN})
print(json.load(urllib.request.urlopen(r))["asset"]["value"])
PY
```

Si le schéma expose `"name": "accordion-row"` en type public, l'imbriquer. Sinon, écrire l'accordéon en `<details>`.

- [ ] **Étape 2 : lancer le test, vérifier qu'il échoue**

```bash
bash _Scripts/theme_check.sh "$THEME_ID" "estrora-faq"
```

- [ ] **Étape 3 : écrire le bloc, version `<details>`**

```liquid
<section class="estrora estrora-faq" {{ block.shopify_attributes }}>
  <div class="estrora-wrap">
    <h2>{{ block.settings.titre }}</h2>
    {%- for i in (1..5) -%}
      {%- assign kq = 'q' | append: i -%}
      {%- assign kr = 'r' | append: i -%}
      {%- assign q = block.settings[kq] -%}
      {%- assign r = block.settings[kr] -%}
      {%- if q != blank and r != blank -%}
        <details class="estrora-faq__item">
          <summary>{{ q }}</summary>
          <div class="estrora-faq__reponse">{{ r }}</div>
        </details>
      {%- endif -%}
    {%- endfor -%}
  </div>
</section>
<style>
  .estrora-faq{padding:64px 0}
  .estrora-faq h2{font-size:30px;margin:0 0 24px}
  .estrora-faq__item{border-bottom:1px solid rgba(36,31,25,.18)}
  .estrora-faq__item summary{cursor:pointer;padding:18px 0;font-size:17px;list-style:none;display:flex;justify-content:space-between;gap:16px}
  .estrora-faq__item summary::after{content:"+";color:var(--e-laiton)}
  .estrora-faq__item[open] summary::after{content:"–"}
  .estrora-faq__reponse{padding:0 0 20px;font-size:15px;line-height:1.7;max-width:70ch;opacity:.85}
</style>
{% schema %}
{
  "name": "Estrora — FAQ produit",
  "settings": [
    {"type":"text","id":"titre","label":"Titre","default":"Vos questions"},
    {"type":"text","id":"q1","label":"Question 1","default":"Sous quel délai serai-je livré ?"},
    {"type":"textarea","id":"r1","label":"Réponse 1","default":"Nous expédions sous 1 à 2 jours ouvrés. L'acheminement prend de 1 à 7 jours. Soit 2 à 9 jours ouvrés au total."},
    {"type":"text","id":"q2","label":"Question 2","default":"Puis-je retourner la pièce ?"},
    {"type":"textarea","id":"r2","label":"Réponse 2","default":"Oui, sous 14 jours à compter de la réception, sans avoir à vous justifier."},
    {"type":"text","id":"q3","label":"Question 3","default":"Quelle garantie s'applique ?"},
    {"type":"textarea","id":"r3","label":"Réponse 3","default":"La garantie légale de conformité de 2 ans. Nous n'y ajoutons aucune garantie commerciale de marque."},
    {"type":"text","id":"q4","label":"Question 4","default":"Pourquoi certaines caractéristiques ne sont-elles pas indiquées ?"},
    {"type":"textarea","id":"r4","label":"Réponse 4","default":"Parce que nous ne les avons pas mesurées. Nous préférons une case vide à un chiffre approximatif, y compris quand cela nous dessert."},
    {"type":"text","id":"q5","label":"Question 5","default":"D'où viennent les pièces ?"},
    {"type":"textarea","id":"r5","label":"Réponse 5","default":"Nos luminaires sont fabriqués par des ateliers partenaires hors Union européenne et expédiés sur commande. Nous l'écrivons plutôt que de le laisser deviner."}
  ],
  "presets": [{"name":"Estrora — FAQ produit"}]
}
{% endschema %}
```

- [ ] **Étape 4 : relancer le test, vérifier qu'il passe**

```bash
bash _Scripts/theme_check.sh "$THEME_ID" "estrora-faq"
bash _Scripts/theme_check.sh "$THEME_ID" "2 à 9 jours ouvrés"
```

- [ ] **Étape 5 : commit**

```bash
git commit --allow-empty -m "feat(theme): bloc FAQ produit à cinq objections"
```

---

### Tâche 7 : Bloc transparence

Porte l'angle désigné à l'étape 2b : **la transparence vérifiable**. Le grief n° 1 des 248 verbatims est le dropshipping caché.

**Fichiers** — Créer `blocks/estrora-transparence.liquid`

- [ ] **Étape 1 : lancer le test, vérifier qu'il échoue**

```bash
bash _Scripts/theme_check.sh "$THEME_ID" "estrora-transparence"
```

- [ ] **Étape 2 : écrire le bloc**

```liquid
<section class="estrora estrora-transparence" {{ block.shopify_attributes }}>
  <div class="estrora-wrap estrora-transparence__grille">
    <div>
      <h2>Ce que nous affichons</h2>
      <ul>
        <li>Les cotes que nous avons relevées sur la pièce.</li>
        <li>Le délai réel, préparation et acheminement séparés.</li>
        <li>La garantie légale, celle qui existe.</li>
        <li>Le fait que nos pièces sont expédiées sur commande.</li>
      </ul>
    </div>
    <div>
      <h2>Ce que nous n'affichons pas</h2>
      <ul>
        <li>Aucun prix barré : nous n'avons jamais pratiqué de prix plus haut.</li>
        <li>Aucun compte à rebours : la promotion qui se termine ce soir revient demain.</li>
        <li>Aucune note ni témoignage : nous n'avons pas encore de clients.</li>
        <li>Aucun stock « presque épuisé ».</li>
      </ul>
    </div>
  </div>
</section>
<style>
  .estrora-transparence{padding:64px 0;background:var(--e-texte);color:var(--e-fond)}
  .estrora-transparence h2{font-size:24px;margin:0 0 20px;color:var(--e-fond)}
  .estrora-transparence__grille{display:grid;gap:48px;grid-template-columns:repeat(auto-fit,minmax(280px,1fr))}
  .estrora-transparence ul{margin:0;padding:0;list-style:none;display:grid;gap:14px}
  .estrora-transparence li{font-size:15px;line-height:1.6;padding-left:18px;position:relative;opacity:.9}
  .estrora-transparence li::before{content:"—";position:absolute;left:0;color:var(--e-laiton)}
</style>
{% schema %}
{
  "name": "Estrora — transparence",
  "settings": [],
  "presets": [{"name":"Estrora — transparence"}]
}
{% endschema %}
```

- [ ] **Étape 3 : relancer le test, vérifier qu'il passe**

```bash
bash _Scripts/theme_check.sh "$THEME_ID" "Ce que nous n'affichons pas"
```

- [ ] **Étape 4 : commit**

```bash
git commit --allow-empty -m "feat(theme): bloc transparence, angle de la niche"
```

---

### Tâche 8 : Composition du template produit

**Fichiers** — Modifier `templates/product.json`

**Interfaces** — Consomme les cinq types de blocs des tâches 3 à 7, plus les blocs natifs Horizon déjà présents dans le template d'origine.

- [ ] **Étape 1 : sauvegarder le template d'origine**

```bash
python3 - <<'PY'
import json,os,urllib.request,urllib.parse
SHOP=os.environ["SHOPIFY_SHOP"];TOKEN=os.environ["SHOPIFY_ACCESS_TOKEN"];TID=os.environ["THEME_ID"]
q=urllib.parse.urlencode({"asset[key]":"templates/product.json"})
r=urllib.request.Request(f"https://{SHOP}/admin/api/2025-07/themes/{TID}/assets.json?{q}",
  headers={"X-Shopify-Access-Token":TOKEN})
v=json.load(urllib.request.urlopen(r))["asset"]["value"]
open("/tmp/product.json.bak","w").write(v); print(len(v),"octets sauvegardés")
PY
```

- [ ] **Étape 2 : composer l'ordre de la maquette**

Ordre validé, de haut en bas : galerie + buybox *(blocs natifs, inchangés)* → `estrora-reassurance` → `estrora-simulateur` → bénéfices *(natif)* → caractéristiques *(natif)* → `estrora-engagements` → `estrora-faq` → `estrora-transparence` → recommandations *(natif)*.

Ajouter chaque bloc custom dans `sections.<section_id>.blocks` avec une clé stable (`estrora_reassurance`, `estrora_simulateur`, …) et placer ces clés dans `block_order` aux bons rangs. Ne supprimer aucun bloc natif.

- [ ] **Étape 3 : pousser et vérifier que le JSON reste valide**

```bash
python3 -c "import json;json.load(open('/tmp/product-nouveau.json'));print('JSON valide')"
```

Puis pousser sous `templates/product.json`.

- [ ] **Étape 4 : vérifier les cinq blocs sur une fiche réelle**

```bash
for M in estrora-reassurance estrora-simu estrora-engagements estrora-faq estrora-transparence; do
  bash _Scripts/theme_check.sh "$THEME_ID" "$M"
done
```

Attendu : cinq `OK`.

- [ ] **Étape 5 : vérifier qu'aucun interdit n'est apparu**

Rejouer la boucle de motifs interdits de la tâche 5, étape 4.

- [ ] **Étape 6 : commit**

```bash
git commit --allow-empty -m "feat(theme): composition de la fiche produit selon la maquette validée"
```

---

### Tâche 9 : Contrôle visuel contre la maquette

**Fichiers** — Créer `Niches/luminaires/screenshots/2026-09-08-fiche-horizon-desktop.png` et `-mobile.png`

- [ ] **Étape 1 : capturer la fiche rendue, desktop**

```bash
set -a && . "$HOME/.shopify-ecombrain.env" && set +a
JAR=$(mktemp)
curl -sS -c "$JAR" -d "form_type=storefront_password&utf8=%E2%9C%93&password=${SHOPIFY_STOREFRONT_PASSWORD}" "https://${SHOPIFY_SHOP}/password" > /dev/null
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --hide-scrollbars \
  --force-device-scale-factor=0.5 --window-size=1440,7600 \
  --screenshot="Niches/luminaires/screenshots/2026-09-08-fiche-horizon-desktop.png" \
  "https://${SHOPIFY_SHOP}/products/galet-applique-murale-verre-aluminium?preview_theme_id=${THEME_ID}"
```

Si le mot de passe vitrine bloque le mode headless, désactiver temporairement la protection, capturer, la réactiver aussitôt.

- [ ] **Étape 2 : capturer en mobile**

Même commande avec `--window-size=390,8000`, sortie `-mobile.png`.

- [ ] **Étape 3 : comparer aux captures validées**

Ouvrir côte à côte avec `maquette-src/valide/2026-09-07-fiche-produit/fiche-pc.png` et `fiche-mobile.png`. Vérifier, dans l'ordre : palette, polices, ordre des sections, présence des cinq blocs, absence des motifs interdits.

- [ ] **Étape 4 : consigner les écarts**

Écrire les écarts constatés dans `Niches/luminaires/Plan — Fiche produit Shopify (Horizon).md`, en fin de document, sous un titre « Écarts au 2026-09-08 ». Un écart accepté se motive ; un écart non accepté devient une tâche.

- [ ] **Étape 5 : commit**

```bash
git add "Niches/luminaires/screenshots/"
git commit -m "test(theme): captures de contrôle de la fiche produit Horizon"
```

---

## Ce que ce plan ne fait pas

- **Il ne publie rien.** Le thème de travail reste `unpublished` et le store sous mot de passe. Le passage en `main` demande le SHIP GATE 5/5 et le GO de Raji.
- **Il ne touche pas à l'accueil.** La maquette d'accueil était « en revue » au 07/09, pas validée. Seule la fiche produit l'est.
- **Il ne pose aucun prix.** Les sept produits sont à 0,00 €. Un prix affiché à zéro sur une fiche rendue est un défaut connu, et attendu, tant que le sourcing n'est pas fait.
- **Il ne refait pas le panier.** Le tiroir panier de la maquette existe déjà en natif dans Horizon (`sections/cart-drawer-section.liquid`). Le reprendre serait une réécriture sans gain.
