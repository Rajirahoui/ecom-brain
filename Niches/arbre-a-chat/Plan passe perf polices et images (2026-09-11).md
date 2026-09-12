---
niche: arbre-a-chat
etape: 7, passe perf
date: 2026-09-11
statut: Raji a rebascule sur 199884308863 ; theme corrige 199887192447 pret, non publie
---

# Passe perf : polices auto-hébergées, hero prioritaire, images calibrées

> **Pour un exécutant :** les étapes se cochent dans l'ordre. Chaque tâche finit par une vérification qui produit une preuve, jamais une impression. Rien ne part sur le thème publié sans que le rendu ait été contrôlé sur le duplicata.

**Objectif :** faire tomber le LCP mobile de l'accueil sous 2,5 s en labo, en supprimant la chaîne série vers Google Fonts et le poids mort accumulé au head.

**Approche :** les six corrections tiennent dans quatre fichiers du thème et un réglage d'app. On les applique sur un thème dupliqué, on contrôle le rendu à l'œil et à la sonde, puis on publie, puis seulement on remesure. Un thème d'aperçu n'est pas servi par le cache pleine page : toute comparaison de temps entre un aperçu et un publié est fausse, c'est la leçon du 2026-08-31.

**Outils :** API Admin Shopify en direct (jeton `_Scripts/shopify_token.sh`, 24 h), `npx lighthouse@12` avec le Chrome local, `curl`.

> [!warning] Suite du 2026-09-12 : Raji a rebasculé sur la première copie, un thème corrigé attend
> Vers 00:56 heure de Paris, Raji a publié `199884308863` sur la foi d'un score PageSpeed d'un seul tir juge meilleur. Ce thème **n'a pas l'enrichissement des articles** de la veille : trois snippets absents et l'ancien `sections/ch-article.liquid`. Les deux guides programmés, `demenager-avec-un-chat` le 12/09 à 07:24Z et `chat-court-partout-comme-un-fou` le 13/09 à 15:11Z, portent `[[PRODUIT]]` dans leur texte : sous ce thème le marqueur sort en clair.
> **Thème corrigé publié par Raji le 2026-09-11 à 23:12:34Z : `199887192447` « Passe perf + articles 2026-09-12 »**, construit sur celui que Raji a choisi. Il reçoit l'enrichissement complet, et les 8 Ko de CSS d'article quittent la feuille globale pour `assets/chatelier-article.css`, appelée seulement si `request.page_type == 'article'`. Justification mesurée : les 37 classes de ce bloc n'apparaissent que dans `ch-article`, `ch-auteur`, `ch-encart-produit` et `ch-resume-ia`, aucune ailleurs. L'accueil garde donc le CSS allégé, les articles retrouvent leur mise en page.
> **Vérifié après publication.** En ligne : bon thème servi, accueil avec les polices maison, sans Google Fonts ni Inter ni Brand Agents, hero prioritaire, et sans la feuille d'article ; article avec sa feuille dédiée, bloc auteur, résumé IA, barre de progression, et aucun marqueur brut. `verif_conseils.py --theme 199887192447` : 17/17 et le SKIP attendu.
> **Les deux thèmes sont équivalents**, aperçu contre aperçu, 3 tirs alternés : accueil score médian 63 contre 63, FCP 4 764 contre 4 982 ms, LCP 9 130 contre 8 982 ms, les deux bimodaux avec un tir rapide chacun à 85 et 90. Article 83 contre 82, la feuille dédiée pesant 2,2 Ko transférés. Rendre les articles n'a donc rien coûté sur l'accueil.
> **Mesure du publié à cache chaud, 3 tirs, contre la baseline d'avant la passe :** score 62 vers 65 · FCP 4 527 vers 3 511 ms · LCP 8 066 vers 7 408 ms · Speed Index 5 927 vers 5 532 ms · CLS 0,015 vers 0. Article publié, un tir : 65.
> **L'accueil est bimodal, et c'est la seule cause du bruit.** Peinture observée 263 ms ou 2 400 ms selon le tir, score 84 ou 65, sans changement de code. Nos ressources sont toutes chargées vers 300 ms dans les deux cas : polices maison, feuille du thème, image du hero. Dans les tirs lents, la peinture attend une rafale de plateforme : modules `shop-js` de synchronisation du panier, Shop Pay et checkout accéléré, `login_with_shop` callback et finalize, `checkout-web` polyfills, pixels web, télémétrie monorail et otlp, plus les appels de Clarity.
> **Il ne reste que deux leviers, tous deux commerciaux :** désinstaller Microsoft Clarity, et retirer les boutons de paiement accéléré. Le reste n'est pas modifiable depuis le thème. Les chantiers encore techniques sont ailleurs : `fetchpriority="high"` sur l'image LCP de la fiche dans `sections/ch-fiche.liquid`, et la hauteur non réservée de la barre d'achat qui porte le CLS de 0,072.
> **Débat du score clos, 12/09 vers 01:30.** Relevés PageSpeed de Raji sur le thème corrigé en ligne : 65, 66, 80 puis 91, sans changement de code entre les quatre. Sur l'ancien thème : 73 et 78. Le thème en ligne dépasse donc l'ancien sur le meilleur relevé, et la dispersion atteint 26 points sur une page identique. Règle pour la suite sur cet accueil : médiane de trois tirs, jamais deux tirs isolés.
> **Deux pièges de mesure retenus.** Un score pris à la minute d'une publication mesure un cache de page vide : c'est le pire moment, et c'est ce qui a produit le 66 alarmant. Et ne jamais lancer une batterie de mesures et un audit multi-agents sur le même domaine en même temps : Cloudflare répond 429 avec une page qui se lit comme une page vide.

> [!success] État au 2026-09-11 à 22:30Z : copie v2 `199885128063` publiée, sources du vault alignées
> **Mesure sur le publié, à cache égal, médiane de 3 tirs, baseline du 11/09 contre passe en ligne.**
> Accueil : FCP 4 527 → 2 228 ms · LCP 8 066 → 3 866 ms · Speed Index 5 927 → 2 228 ms · CLS 0,015 → 0 · score 62 → 86, les trois tirs à 71, 86 et 93.
> Fiche Le Massif : FCP 5 715 → 2 696 ms · LCP 11 150 → 7 143 ms · Speed Index 7 821 → 4 152 ms · score 58 → 69, les trois tirs à 66, 69 et 79.
> **Aucune régression trouvée.** La seule image sans `src` de la fiche est créée par JavaScript, mesure 0 par 0, reste invisible, et existe à l'identique sur l'ancien thème : contrôlée des deux côtés par sonde DOM.
> **Ce qui reste sur la fiche, prochain chantier :** son image LCP, le packshot du Massif, n'a pas `fetchpriority="high"` (`lcp-discovery-insight` le signale, `priorityHinted` à faux) ; c'est le même correctif que le hero de l'accueil, à porter dans `sections/ch-fiche.liquid`. Son délai de rendu reste irrégulier d'un tir à l'autre, même sur le publié, à instruire avec le CLS de la barre d'achat.
> **Publié et contrôlé en ligne** : zéro requête Google Fonts, zéro préchargement Inter, les deux `@font-face` maison, `fetchpriority="high"` sur le hero, embed Brand Agents absent. Les cinq sources `build-theme` ont été alignées par substitution et vérifiées identiques octet pour octet au thème en ligne, sans commit.
> **Copie v2** « Passe perf polices v2 2026-09-11 », prise sur le thème en ligne à 21:51Z, après l'enrichissement des guides. Les substitutions de la passe y sont réappliquées depuis un module qui affirme chaque remplacement, avec un résultat identique au test à blanc fait sur le contenu en ligne.
> **Vérifié** : sommes de contrôle des 530 fichiers contre le live, seuls les 7 fichiers de la passe et les 2 polices diffèrent, `config/settings_data.json` identique ; `verif_conseils.py --theme 199885128063` 17/17 et 1 SKIP attendu ; classes `ch-*` et app blocks identiques au live sur l'accueil et un article ; zéro requête Google Fonts et zéro Inter servis ; rendu contrôlé en Young Serif et Figtree.
> **Mesure décisive, aperçu contre aperçu, médiane de 3, avant / v2 / v2 avec `azurefd.net` bloqué :**
> accueil mobile : FCP 7 885 / 7 307 / 2 314 ms · LCP 13 768 / 11 790 / 4 249 ms · score 57 / 58 / 83 · première peinture observée 2 447 / 1 407 / 301 ms.
> fiche Le Massif : FCP 7 837 / 2 159 / 2 364 ms, bimodal avec Brand Agents · LCP 13 488 / 12 443 / 5 425 ms · score 56 / 64 / 76.
> **Lecture :** le gain de la passe polices est réel mais masqué par l'embed Clarity « Brand Agents ». Sa chaîne Azure injecte une feuille de style en priorité maximale puis la police Barlow depuis Google avant la première peinture. Lighthouse ne la classe pas en ressource bloquante, parce qu'elle est injectée, mais la simulation 4G lente la compte. Raji a tranché le 2026-09-12 : on coupe. `brandAgents_js` est passé à `disabled` sur la v2 seule, `clarity_js` reste actif, et le site en ligne n'est pas touché tant que Raji n'a pas publié.
> **Mesure finale, Brand Agents coupé, aperçu, médiane de 3 :** fiche Le Massif FCP 7 837 → 2 361 ms · LCP 13 488 → 5 050 ms · Speed Index 8 594 → 2 921 ms · score 56 → 77, les trois tirs à 75, 77 et 79. Première peinture observée 2 540 → 517 ms.
> **L'accueil ne se conclut pas en aperçu.** Ses trois tirs donnent 62, 62 et 91. La cause est la barre d'aperçu Shopify, absente d'un thème publié : un iframe, 183 Ko de JS vendor, 96 Ko de CSS et une police Inter de 48 Ko en priorité haute. Quand elle arrive avant la première peinture, celle-ci passe de 308 à 1 500 ms observés, et le score chute. Le TTFB n'y est pour rien, un tir à 353 ms a rendu 89. Le chiffre d'accueil se prendra sur le publié.
> **Hors passe, à suivre :** CLS fiche 0,072, antérieur à la passe mais désormais systématique, porté par une vignette sans dimensions dans la barre d'achat ; délai de chargement de l'image LCP de la fiche ; sources `build-theme` à aligner par substitution après la bascule, jamais par régénération.

> [!warning] Historique, 2026-09-11 : tâches 0 à 6 faites sur le duplicata `199884308863`, devenu périmé, NE PAS LE PUBLIER
> Baseline publiée, trois tirs : accueil LCP médian 8 066 ms, score 62 · fiche LCP médian 11 150 ms, score 58.
> Contrôlé sur le duplicata : zéro requête Google Fonts, zéro préchargement Inter, deux polices seulement dans `document.fonts` (Figtree 400-700, Young Serif 400), hero en `fetchpriority="high"` sur les deux versions, vignettes servies en 400 px au lieu de 700, embed Brand Agents absent et Clarity présent. Rendu contrôlé à la capture : hero, grille catalogue, tiroir menu mobile, tiroir panier.
> **Mesure à cache égal, aperçu contre aperçu, trois tirs chacun, accueil mobile :** FCP 8 055 → 2 352 ms · LCP 12 967 → 3 790 ms · Speed Index 8 316 → 2 690 ms · score 57 → 86 · CLS 0,013 → 0 · TBT 10 → 42 ms, toujours vert. **Le délai de rendu du LCP tombe de 9 212 à 334 ms** : la chaîne Google Fonts était bien la cause. Quatre origines tierces disparaissent (deux Azure, deux Google), six fichiers de police deviennent deux, 500 Ko de moins par chargement. Les absolus d'aperçu sont gonflés par l'absence de cache pleine page, seul l'écart vaut ; le publié se remesure après bascule.
> **Prochain goulot après publication :** le délai de chargement du hero, 2 472 ms en aperçu contre 956 ms mesurés en publié le 10/09. À relire sur le publié avant d'y toucher.
> **Dérive découverte après coup.** Une autre session a mis en ligne l'enrichissement des guides à 21:35Z, après la copie de 21:18Z : publié tel quel, `199884308863` effacerait trois snippets et deux fichiers d'article. L'application de son script de fusion a été refusée par le garde-fou de la session. La passe est refaite sur une copie fraîche du thème en ligne, avec les mêmes substitutions, regroupées dans un module qui affirme chaque remplacement.

**Diagnostic source :** audit Lighthouse mobile du 2026-09-10 sur le thème publié `199439483263`. Score performance 66, FCP 4,2 s, LCP 7,2 s, TBT 0 ms, CLS 0. Les quatre phases du LCP : TTFB 627 ms, délai de chargement 956 ms, téléchargement 360 ms, **délai de rendu 5 223 ms soit 73 %**. Le délai de rendu est la cible ; le reste est déjà sain.

## Chantiers du 2026-09-12, prêts sur la copie `199887847807`, non publiée

**Image LCP de la fiche.** `fetchpriority="high"` posé dans `sections/ch-fiche.liquid` sur la galerie desktop et sur la première image du rail mobile. Le packshot y figure trois fois : la troisième est la vignette de 46 px de la barre d'achat, laissée intacte.

**CLS de la fiche, 0,072.** Ni la vignette sans dimensions, ni le chargement de police, ni le bouton sur deux lignes. La cause est dans `sections/ch-header.liquid` : la règle qui relève les CTA ancrés en bas au-dessus du bandeau de consentement le faisait par `bottom: var(--ch-consent-h, 0px) !important`. Le bandeau Shopify mesure 207 px et n'apparaît qu'à environ 6 s sous bridage ; un changement de `bottom` sur un élément fixé est un décalage de mise en page. Le style en ligne disait toujours `bottom: 0` alors que la valeur calculée valait `207px`, ce qui a écarté toute écriture JavaScript.

Correction : `transform: translateY(calc(-1 * var(--ch-consent-h, 0px))) !important`. Une transformation déplace sans toucher à la mise en page et Chrome ne la compte pas. Vérifié sous bridage 4G lente et processeur divisé par quatre : zéro décalage contre 0,0715, bord bas de la barre à 616 px et haut du bandeau à 616 px, donc aucun recouvrement, et le bouton d'ajout reste le premier élément sous le doigt au pointage.

**Mesure des deux chantiers, fiche, aperçu contre aperçu, 3 tirs alternés.** En ligne contre chantiers : CLS 0,072 contre 0,000 sur les trois tirs · FCP médian 4 865 contre 2 195 ms · Speed Index médian 5 048 contre 3 110 ms · score médian 62 contre 92, tirs 38, 62, 79 contre 63, 92, 93 · `lcp-discovery-insight` passe de `priorityHinted: false` à `true`, ce qui confirme que la priorité est bien prise en compte.

Le LCP médian passe de 9 434 à 3 055 ms, mais un tir aberrant à 17 763 ms traverse la série côté chantiers, donc ce chiffre est une tendance et pas un acquis. Les deux gains certains sont le CLS ramené à zéro, prouvé deux fois par deux instruments, et la priorité enfin reconnue sur l'image principale de la fiche.

## Contraintes globales

- **Une seule niche, un seul store** : `vzfbgt-k0.myshopify.com`. Vérifier `{ shop { myshopifyDomain } }` avant toute écriture.
- **Thème publié courant : `gid://shopify/OnlineStoreTheme/199439483263`** (« Apercu copy nette 2026-09-02 »). Il reste en UNPUBLISHED après bascule, pour retour arrière immédiat.
- **`themeDuplicate` est asynchrone.** Après l'appel, attendre que le duplicata réponde à une lecture de fichier avant d'y pousser quoi que ce soit, sinon la copie écrase les fichiers poussés, en silence.
- **`theme.files` plafonne à 250 par page.** Toute énumération de fichiers pagine avec `pageInfo.endCursor`.
- **Zéro tiret cadratin** dans tout ce qui est écrit, code et commentaires compris.
- **Aucune suppression de média** sans preuve qu'il n'est plus référencé. Raji travaille dans l'admin en parallèle.
- **Le gate HALAL et le SHIP GATE ne sont pas rouverts ici** : cette passe ne touche ni la copy, ni les prix, ni les images de contenu. Elle ne change que des attributs de chargement.

## Fichiers touchés

| Fichier | Rôle dans la passe |
|---|---|
| `assets/chatelier.css` | porte l'`@import` Google Fonts en tête de fichier, la cause n°1. L'`@import` part, les familles restent. |
| `layout/theme.liquid` | reçoit les `@font-face` auto-hébergés et les deux `preload_tag` des polices réellement utilisées. |
| `snippets/fonts.liquid` | précharge trois fichiers Inter que rien n'affiche. Il est vidé. |
| `sections/ch-accueil.liquid` | les deux `<img>` du hero, lignes 5 et 182, n'ont pas `fetchpriority="high"`. |
| `snippets/ch-carte-produit.liquid` | ligne 17, `image_url: width: 700` sans `srcset` pour une vignette affichée à 181 px. |
| `config/settings_data.json` | l'embed « Brand Agents » de Microsoft Clarity, coupé dans la v2 sur décision de Raji du 2026-09-12. Il affichait un bouton client et coûtait l'essentiel du gain (voir tâche 6). |
| `assets/figtree-latin.woff2`, `assets/youngserif-latin.woff2` | créés. Les deux seules polices que le site affiche. |

---

## Tâche 0 : baseline reproductible sur le thème publié

Un seul tir ne prouve rien, le TTFB varie d'un tir à l'autre. On prend trois mesures avant de toucher quoi que ce soit.

- [x] **Étape 1 : trois runs Lighthouse sur l'accueil publié**

```bash
cd "$SCRATCH"
for i in 1 2 3; do
  CHROME_PATH="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" \
  npx --yes lighthouse@12 "https://chateliers.com/" \
    --only-categories=performance --output=json \
    --output-path="base_home_$i.json" \
    --chrome-flags="--headless=new --user-data-dir=$SCRATCH/lh-$i --no-first-run" \
    --quiet
done
```

Un profil Chrome neuf par run. Un profil partagé épingle un thème d'aperçu et fait mesurer autre chose que ce que voit le client.

- [x] **Étape 2 : relever la médiane**

```bash
python3 - <<'EOF'
import json,statistics
for m in ['first-contentful-paint','largest-contentful-paint','speed-index','total-blocking-time','cumulative-layout-shift']:
    v=[json.load(open(f'base_home_{i}.json'))['audits'][m]['numericValue'] for i in (1,2,3)]
    print(f'{m:28} médiane {statistics.median(v):8.0f}  (min {min(v):.0f} max {max(v):.0f})')
EOF
```

Attendu : LCP médian entre 5 000 et 8 000 ms. Écrire les trois chiffres dans le journal de la passe. Ce sont eux, et eux seuls, que l'après devra battre.

- [x] **Étape 3 : même mesure sur la fiche produit**

Même boucle sur `https://chateliers.com/products/le-massif`. La fiche charge le même head : la correction des polices doit y produire le même gain, et c'est la page qui convertit.

---

## Tâche 1 : auto-héberger Figtree et Young Serif

La cause n°1. Le navigateur reçoit le HTML, puis `chatelier.css`, et découvre seulement là qu'il doit ouvrir une connexion vers `fonts.googleapis.com`, la négocier en TLS, lire un CSS, puis ouvrir une seconde connexion vers `fonts.gstatic.com` pour les fichiers. Quatre allers-retours en série avant le premier pixel de texte. Les fichiers arrivent à 394 ms alors que le hero est là depuis 360 ms.

Les deux fichiers `latin` suffisent : Figtree est une police variable qui couvre 400 à 700 dans un seul fichier de 19,8 Ko, Young Serif pèse 18,6 Ko. Le sous-ensemble `latin-ext` ne sert qu'à des caractères que le français n'utilise pas.

- [x] **Étape 1 : télécharger les deux woff2 depuis Google**

```bash
cd "$SCRATCH"
curl -s "https://fonts.gstatic.com/s/figtree/v9/_Xms-HUzqDCFdgfMm4S9DaRvzig.woff2" -o figtree-latin.woff2
curl -s "https://fonts.gstatic.com/s/youngserif/v2/3qTpojO2nS2VtkB3KtkQZ1t93kY6ah7E.woff2" -o youngserif-latin.woff2
ls -l figtree-latin.woff2 youngserif-latin.woff2
file figtree-latin.woff2 youngserif-latin.woff2
```

Attendu : environ 20 Ko et 19 Ko, `file` annonce « Web Open Font Format (Version 2) » sur les deux. Un fichier de quelques centaines d'octets veut dire que Google a renvoyé une page d'erreur.

- [x] **Étape 2 : les pousser en assets du thème dupliqué**

Les fichiers binaires passent en base64 dans `themeFilesUpsert`, avec `body: { type: BASE64, value: "<base64>" }`. Les fichiers texte prennent `type: TEXT`. Un asset binaire poussé en texte serait corrompu sans erreur.

- [x] **Étape 3 : retirer l'`@import` de `assets/chatelier.css`**

La ligne 2 du fichier disparaît, rien d'autre. Les `font-family: 'Figtree'` et `'Young Serif'` des lignes 8, 9, 29 et 41 restent : elles pointeront sur les `@font-face` posés à l'étape suivante.

- [x] **Étape 4 : poser les `@font-face` et les préchargements dans `layout/theme.liquid`**

Le bloc s'insère juste avant `{{ 'chatelier.css' | asset_url | stylesheet_tag }}`, ligne 52. Les `preload_tag` doivent précéder la feuille de style pour que Shopify les remonte en Early Hints, où ils partent avant même que le HTML n'arrive.

```liquid
{{ 'figtree-latin.woff2' | asset_url | preload_tag: as: 'font', type: 'font/woff2' }}
{{ 'youngserif-latin.woff2' | asset_url | preload_tag: as: 'font', type: 'font/woff2' }}
<style>
  @font-face {
    font-family: 'Figtree';
    src: url({{ 'figtree-latin.woff2' | asset_url }}) format('woff2');
    font-weight: 400 700;
    font-style: normal;
    font-display: swap;
  }
  @font-face {
    font-family: 'Young Serif';
    src: url({{ 'youngserif-latin.woff2' | asset_url }}) format('woff2');
    font-weight: 400;
    font-style: normal;
    font-display: swap;
  }
</style>
```

`font-weight: 400 700` déclare la plage variable : une seule ressource sert le corps, le semi-gras et le gras. `font-display: swap` garde le comportement actuel, le texte s'affiche en police de repli puis bascule.

- [x] **Étape 5 : vérifier sur le duplicata que plus rien ne sort vers Google**

```bash
curl -s "https://chateliers.com/?preview_theme_id=<ID_DUPLICATA>" | grep -c "fonts.googleapis"
curl -s "https://chateliers.com/cdn/shop/t/<N>/assets/chatelier.css" | head -c 200
```

Attendu : `0` sur le premier, et le CSS commence par le commentaire d'en-tête, plus par `@import`. Tant que le compte n'est pas à zéro, la tâche n'est pas finie.

- [x] **Étape 6 : vérifier que les polices s'affichent vraiment**

Capture mobile du duplicata, bannière de consentement retirée. Le titre du hero doit rester en Young Serif, une serif à empattements épais. S'il tombe en Georgia, le `@font-face` ne résout pas, et ça se voit au premier coup d'œil.

---

## Tâche 2 : supprimer les trois polices Inter que rien n'affiche

Le thème Horizon précharge `inter_n4`, `inter_n5` et `inter_n7` d'après les réglages typographiques, et déclare six `@font-face` Inter dans 18 Ko de style inline. Or `chatelier.css` impose Figtree et Young Serif sur le corps, les boutons, les champs et les titres. Inter n'habille rien de visible. Trois requêtes et 18 Ko de CSS inline partent au chargement pour un résultat nul.

- [x] **Étape 1 : vider `snippets/fonts.liquid`**

Le fichier garde un commentaire qui dit pourquoi il est vide, pour que personne ne le « répare » dans six mois.

```liquid
{%- comment -%}
  Vide volontairement, passe perf du 2026-09-11.
  Horizon prechargeait ici inter_n4, inter_n5 et inter_n7 d'apres les reglages
  typographiques. Aucune de ces trois polices n'habille un pixel du site :
  assets/chatelier.css impose Figtree sur le corps et Young Serif sur les titres,
  et les deux sont auto-hebergees puis prechargees depuis layout/theme.liquid.
  Trois requetes reseau pour rien, retirees. Si un jour un reglage Horizon
  reprend la main sur la typo, c'est ici que le prechargement revient.
{%- endcomment -%}
```

- [x] **Étape 2 : contrôler d'où viennent les six `@font-face` Inter inline**

```bash
curl -s "https://chateliers.com/?preview_theme_id=<ID_DUPLICATA>" | grep -c "@font-face"
```

S'il en reste six, ils sont émis par `snippets/theme-styles-variables.liquid` via un filtre `font_face` sur les réglages, pas par `fonts.liquid`. Lire ce fichier avant de le modifier : il porte aussi les variables de taille et d'interligne, que la maquette utilise. On ne retire que les déclarations `font_face`, jamais les variables.

- [x] **Étape 3 : vérifier qu'aucun texte ne change d'allure**

Captures mobile et desktop du duplicata sur l'accueil et sur la fiche. Comparer aux captures de référence dans `Niches/arbre-a-chat/screenshots/`. Un seul bloc qui changerait de graisse ou d'interligne invalide la tâche : il faudrait alors garder l'Inter correspondant.

---

## Tâche 3 : donner la priorité au hero

Lighthouse le dit sans détour dans `lcp-discovery-insight` : « fetchpriority=high doit être appliqué » est à `false`. L'image est pourtant découvrable dans le document initial et n'est pas en chargement différé. Il ne manque que la priorité.

- [x] **Étape 1 : ajouter l'attribut sur les deux `<img>` du hero**

Dans `sections/ch-accueil.liquid`, ligne 5 pour la version desktop et ligne 182 pour la version mobile. L'attribut se pose à côté de `decoding="async"`, et rien d'autre ne bouge : ni le `srcset`, ni le `sizes`, ni le style.

```
fetchpriority="high"
```

Attention, les deux blocs `.ch-desk` et `.ch-mob` sont présents dans le HTML des deux côtés, seul l'affichage change par media query. Les deux images doivent porter l'attribut, sinon la moitié des visiteurs n'en profite pas.

- [x] **Étape 2 : vérifier que l'attribut est servi**

```bash
curl -s "https://chateliers.com/?preview_theme_id=<ID_DUPLICATA>" | grep -o 'fetchpriority="high"' | wc -l
```

Attendu : au moins 2. Il y en avait 1 avant la passe, posé ailleurs.

---

## Tâche 4 : calibrer les vignettes du catalogue

`snippets/ch-carte-produit.liquid` ligne 17 demande chaque packshot en 700 px de large, sans `srcset`, pour une vignette affichée à 181 px sur mobile. Huit images sont concernées sur l'accueil, quatre cartes rendues deux fois, en version desktop et en version mobile. Lighthouse chiffre le gaspillage à environ 140 Ko sur les seuls packshots.

Le snippet manque aussi de `width` et `height` intrinsèques. Le CLS est à 0 aujourd'hui grâce à l'`aspect-ratio` posé en style, donc ce n'est pas urgent, mais les attributs coûtent une ligne et sécurisent le jour où le style bouge.

- [x] **Étape 1 : remplacer la ligne 17 par un rendu responsive**

```liquid
    <img src="{{ product.featured_image | image_url: width: 400 }}"
         srcset="{{ product.featured_image | image_url: width: 200 }} 200w,
                 {{ product.featured_image | image_url: width: 400 }} 400w,
                 {{ product.featured_image | image_url: width: 600 }} 600w"
         sizes="(max-width: 767px) 45vw, 300px"
         alt="{{ product.featured_image.alt | default: product.title | escape }}"
         loading="lazy" decoding="async" width="400" height="400"
         style="width: 100%; aspect-ratio: 1 / 1; object-fit: cover; display: block;">
```

Les trois paliers couvrent le mobile en écran classique et en écran dense, plus le desktop. Le `sizes` reprend la vraie largeur : quatre cartes en grille sur desktop, deux par ligne sur mobile.

- [x] **Étape 2 : vérifier la largeur réellement téléchargée**

Charger le duplicata en émulation mobile et relever l'attribut `currentSrc` des vignettes. Il doit finir par `width=400`, pas `width=700`. Le `currentSrc` dit ce que le navigateur a choisi, l'attribut `src` ne dit que ce qu'on lui a proposé.

- [x] **Étape 3 : vérifier que les cartes n'ont pas bougé**

Capture de la grille catalogue de l'accueil, en mobile et en desktop. Les vignettes doivent rester nettes. Si une carte pixellise sur un écran dense, le palier 600 est mal choisi et il faut monter.

---

## Tâche 5 : l'image du méga-menu

`chatelier-salon.jpg` est servie sans paramètre de largeur, à 56 Ko, sur toutes les pages du site. **Correction au moment de l'exécution : l'image n'est pas dans le méga-menu mais dans le bandeau du tiroir panier**, `<dialog class="ch-cart-drawer">` de `sections/ch-header.liquid` ligne 66. Le tiroir est fermé au chargement, la conclusion ne change pas. C'est le troisième poids du document pour zéro pixel affiché.

- [x] **Étape 1 : localiser le rendu**

```bash
# le fichier est soit snippets/ch-mega-panneau.liquid, soit sections/ch-header.liquid
grep -n "chatelier-salon" theme/*.liquid
```

- [x] **Étape 2 : demander une largeur et différer le chargement**

L'image passe en `image_url: width: 600` avec `loading="lazy"` et `decoding="async"`. Un panneau fermé n'a aucune raison de charger avant le reste. Attention, `loading="lazy"` sur un élément caché par `display: none` ne se déclenche qu'à l'ouverture du panneau, ce qui est exactement le comportement voulu.

- [x] **Étape 3 : vérifier que le méga-menu s'affiche toujours**

Ouvrir le panneau sur le duplicata, en desktop. L'image doit apparaître. Un test au clic passe par un hit-test réel : `element.click()` en JavaScript réussit sur un élément couvert par autre chose et ment sur ce que voit un humain.

---

## Tâche 6 : désactiver l'embed « Brand Agents » de Microsoft Clarity

> [!warning] Correction du 2026-09-11 au soir : cet embed n'est pas inutile, la tâche est suspendue
> Sur le site en ligne, `brandAgents_js` affiche un bouton fixe « Acheter les meilleurs vendeurs » en bas de l'accueil, visible par les clients, signalé par une session voisine et confirmé par capture contre une copie où l'embed est coupé. Il charge aussi un module de bouton de 223 Ko et la police Barlow depuis Google Fonts. Sa coupure retire une fonction visible, elle revenait donc à Raji. **Décision du 2026-09-12 : on coupe**, sur le coût mesuré ci-dessus. `config/settings_data.json` de la v2 passe `brandAgents_js` à `disabled` et garde `clarity_js` actif ; le widget a disparu de l'aperçu, contrôlé.

Deux app embeds Clarity sont actifs dans `config/settings_data.json`. Le premier est Clarity lui-même, 28 Ko et 238 ms de thread principal, que Raji garde s'il le veut. Le second, `brandAgents_js`, charge 115 Ko de JavaScript depuis `adsagentclientafd-b7hqhjdrf3fpeqh2.b01.azurefd.net`, dont un bloc `chunk-i18n` de 108 Ko à lui seul. C'est un agent commercial Microsoft qui n'a aucun usage sur un store français sans campagne Microsoft Ads. Il explique aussi trois des quatre origines que Lighthouse signale comme candidates au preconnect.

- [x] **Étape 1 : passer le bloc à `disabled`**

Dans `config/settings_data.json`, sous `current.blocks`, le bloc de type `shopify://apps/microsoft-clarity/blocks/brandAgents_js/...` prend `"disabled": true`. Le bloc `clarity_js` n'est pas touché.

- [x] **Étape 2 : vérifier que le domaine Azure a disparu**

```bash
curl -s "https://chateliers.com/?preview_theme_id=<ID_DUPLICATA>" | grep -c "adsagentclientafd"
```

Attendu : `0`.

- [x] **Étape 3 : vérifier que Clarity enregistre toujours**

Charger le duplicata, puis contrôler qu'une requête part vers `h.clarity.ms/collect`. Désactiver le mauvais bloc couperait la mesure d'audience sans prévenir.

---

## Tâche 7 : publier, puis mesurer

- [ ] **Étape 1 : contrôle visuel complet sur le duplicata**

Accueil, fiche Le Massif, collection, article de blog, panier. Mobile et desktop. Une passe qui touche les polices touche toutes les pages du site, pas seulement celle qu'on a mesurée.

- [ ] **Étape 2 : publier le duplicata**

`themePublish` sur l'identifiant du duplicata. L'ancien thème `199439483263` reste en UNPUBLISHED : c'est le retour arrière, il suffit de le republier.

- [ ] **Étape 3 : vérifier que le mot de passe storefront n'est pas retombé**

Il l'a déjà fait pendant une session de build. Aucune mutation ne le rétablit, ça se recoche dans l'admin. Le contrôler tout de suite, pas au moment où un visiteur tombe dessus.

- [ ] **Étape 4 : trois runs Lighthouse sur le thème publié**

Même commande qu'à la tâche 0, profils neufs, sur l'accueil et sur la fiche. Comparer les médianes aux chiffres de la baseline.

Attendu : FCP sous 2,5 s, LCP sous 2,5 s, score au-dessus de 85. Si le LCP reste au-dessus de 4 s, le coupable n'était pas celui-là : reprendre la lecture des phases avant de toucher autre chose.

- [ ] **Étape 5 : consigner**

Ligne de log dans `🗂️ DASHBOARD.md` avec les chiffres avant et après, et la liste de ce qui a été touché. Mémoire pour ce qui est réutilisable sur le store suivant.

---

## Ce que cette passe ne corrige pas, et pourquoi

- **Les deux JPEG servis sans conversion WebP** (`chatelier-detail-sisal`, `chatelier-detail-bouclette`, environ 90 Ko à eux deux). La conversion est du ressort du CDN Shopify, qui l'applique aux autres images du même dossier. À instruire à part.
- **Le reflow forcé de 31 ms** signalé par Lighthouse : il vient de `shopify-perf-kit`, le code de mesure de Shopify. Rien à corriger de notre côté.
- **420 Ko par page d'infrastructure Shopify** : hydratation du checkout, pixels web, module de synchronisation du panier. Non modifiable, déjà constaté le 2026-08-31.
- **Clarity lui-même**, 28 Ko et 238 ms. C'est un arbitrage de Raji entre la mesure d'audience et le temps de chargement, pas une décision technique.
