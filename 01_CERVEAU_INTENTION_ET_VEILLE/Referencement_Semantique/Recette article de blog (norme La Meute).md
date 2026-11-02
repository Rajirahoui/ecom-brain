---
type: recette
title: Recette article de blog : norme La Meute, module Blogs
cerveau: INTENTION
etape: 7a
source: "raw/transcripts/*la-meute-11-11-blogs-* et *la-meute-app-18-blogs-* (27 leçons, ~76 000 mots)"
etabli: 2026-09-03
tags: [seo, blog, redaction, paa, formatage]
---

# ✍️ Recette article de blog

> Norme extraite du module Blogs de la formation le 2026-09-03, après qu'un premier lot de 5 articles l'a ratée sur neuf points. Elle vaut pour **toutes les niches**, pas seulement la première.
> Méthode et carte des mots-clés : `Mots_Cles_SEO_GEO`. Hub : [[00_Cerveau INTENTION]].

## 1. Les neuf règles, et ce qu'elles interdisent

| # | Règle | Ce qu'elle interdit |
|---|---|---|
| 1 | **2 000 mots minimum** sur un sujet généraliste | Répondre à la question puis s'arrêter. L'algorithme compare la profondeur aux concurrents, pas la justesse de la réponse |
| 2 | **Un H3 ne vit jamais seul** : deux minimum sous un H2 qui en porte | Un titre n'existe que s'il apparaît au moins deux fois. Seul le H1 est unique |
| 3 | **FAQ bâtie sur les PAA réelles de Google**, verbatim | Inventer des questions. La formulation de Google *est* la donnée |
| 4 | **Auteur en prénom + nom**, ou nom de plume assumé | « L'équipe », « admin », le nom de la marque. Google doit pouvoir relier à une personne |
| 5 | **Encart « À retenir »** encadré, 4 puces d'une ligne, après l'intro | Le pavé qui commence sans résumé |
| 6 | **Sommaire automatique** dans un encart, aucun Hn dedans | Le sommaire tapé à la main, et le sommaire en H2 qui concurrence le plan |
| 7 | **Intro en trois temps** : réponse directe, nuance, ouverture | Une intro qui fait durer le suspense. La réponse va dans la première phrase |
| 8 | **Image à la une en paysage**, images internes utiles | L'image décorative posée pour meubler |
| 9 | **Paragraphes de 2 à 4 lignes**, listes d'une ligne par item, encarts colorés | Le pavé de texte, jugé sur mobile d'abord |

## 2. La structure, dans l'ordre

```
image à la une (paysage)  →  H1  →  auteur + date publiée + date éditée
→  intro 3 temps  →  encart « À retenir » (4 puces)  →  sommaire auto
→  H2 + contenu  ×N (min 2)  →  tableau(x)  →  FAQ sur PAA  →  CTA + maillage
→  encart de partage  →  avis étoiles (application, non posée à ce jour)
```

## 3. Les zones chaudes

Le Googlebot ne lit pas tout. Il attaque par les **zones chaudes** : H1, les Hn, **les mots en gras**, les liens internes. Le mot-clé s'y place en priorité, et le gras sert à désigner l'important, pas à décorer. Parcimonie : 2 à 6 `<strong>` par article, **jamais dans un Hn** (double signal, red flag).

## 4. Récolter les PAA

Google bloque Firecrawl et l'API Ubersuggest ne rend pas le texte des questions. Le Chrome **headless** prend un captcha à la première requête (constaté le 2026-09-09). La route qui marche est **un Chrome visible, profil neuf, piloté en CDP** : `python3 _Scripts/paa_google.py "requête 1" "requête 2"` ouvre une fenêtre, accepte le consentement, déplie les quatre premières questions et écrit `paa.json`. Quatre requêtes espacées de huit secondes sont passées sans captcha.

- Cliquer une PAA en fait apparaître d'autres : déplier avant d'extraire, on passe de 5 à 7 questions typiquement.
- **Filtrer le bruit** : Google mélange aux PAA ses filtres interactifs (« Quel âge a votre chat ? », « Est-ce un chat d'intérieur ou d'extérieur ? ») et des questions en anglais. Ce ne sont pas des PAA.
- Reprendre la formulation **telle quelle**. La reformuler perd exactement ce qui fait la valeur de la technique.

## 5. Le balisage FAQPage

Alimenté par un métachamp `custom.faq` de type `json`, une liste d'objets `{q, a}`, rendu par la section d'article. **Ne jamais parser le corps de l'article** pour le construire : un balisage décalé d'une question rend un rich result faux, ce qui est pire qu'absent.

## 6. Le gabarit par store

La recette dit *quoi* ; le squelette HTML, les classes, les métachamps et les champs de la fiche article dépendent du thème de chaque store. Pour Chateliers (arbre à chat), la base validée le 2026-09-09 est dans `Niches/arbre-a-chat/Gabarit : article de blog (base 2026-09-09)` : on la copie pour chaque nouveau guide. Un nouveau store écrit le sien à côté de son BRIEF, au même format.

## 7. Ce que la recette ne couvre pas encore

- **Les avis étoiles** en bas d'article demandent une application Shopify. Non tranchée.
- **La capture d'e-mail** et le lead magnet ont leur propre leçon dans le module, non appliquée.
- **L'indexation manuelle après publication** a sa leçon aussi, à lire au moment du premier passage en ligne.

> [!warning] Le piège de la règle 1
> Passer de 800 à 2 000 mots ne se fait pas en délayant : la formation dit elle-même que le pavé de texte est ce qui tue une page. Les mots ajoutés doivent être de la matière (mécanismes, cotes, cas limites, comparaisons), pas des phrases. Sur une niche où l'on s'interdit d'inventer un chiffre, ça veut dire **plus de recherche par article**, pas plus de rédaction.

## 8. Variante format court (décision de Raji du 2026-11-02)

> [!important] Elle remplace la règle 1 sur les deux stores, Chateliers et Calinuage
> Les 2 000 mots de la norme La Meute ne sont plus la cible. **700 à 900 mots, fourchette fermée : plancher ET plafond.** Les huit autres règles tiennent toutes.

Pourquoi : relevé GSC du 2026-11-02 sur `sc-domain:chateliers.com`, 90 jours. Les trois articles d'information de Chateliers tiennent position 7,8 à 9,0 (`combien-de-m2-pour-un-chat-en-appartement` 207 impressions, `herbe-a-chat-a-quoi-ca-sert` 168, `chat-court-partout` 141). Les pages de collection sont position 62 à 79. `pourtoimonchat.com`, autorité 22, porte son trafic par des articles d'information purs (`chat-noir-signification` 289, `mon-chat-perd-ses-poils` 187). À autorité faible, l'article d'information rank et la longueur n'est pas le facteur : c'est la **couverture de requêtes** qui manque. Trois fois plus d'articles au même budget de rédaction bat trois fois plus de mots sur le même sujet.

### Le squelette resserré

```
intro : réponse directe en 2 phrases (pas 3 paragraphes)
→ encart RÉPONSE RAPIDE : 2 phrases + 3 puces
→ encart À RETENIR : 4 puces d'une ligne
→ sommaire auto
→ 3 à 5 H2 de fond (viser 4), 90 à 150 mots chacun
→ 1 tableau récapitulatif, exactement un
→ 0 ou 1 figure légendée, au choix du rédacteur
→ H2 FAQ : 4 à 5 PAA verbatim, réponse de 2 lignes
→ H2 commerciale courte + maillage
```

Ce qui **sort** du gabarit long, et ne doit plus apparaître : la section « Pour qui est ce guide », la section « En résumé » (doublon de À retenir), les H2 de fond au-delà du cinquième. Un H3 reste interdit en solitaire : sous ce format, le plus souvent on n'en met aucun.

**La figure devient optionnelle, 0 ou 1** (arbitrage du 2026-11-02). Le gate Calinuage refusait « aucune figure dans le corps » : ce refus tombe, parce qu'une figure par article sur 28 articles est une phase de sourcing à part entière, et parce que la règle 8 de la norme demande une image *utile*, pas une image. Les trois autres refus de figure tiennent quand une figure est présente : sans texte alternatif, sans légende, sans dimensions. Le motif « aucune figure » sort aussi du contrôle négatif du gate, sinon le contrôle négatif cesse de contrôler.

**Compter les H2.** « 3 à 5 H2 de fond » exclut la H2 de FAQ et la H2 commerciale, qui sont au squelette. Dans le HTML, cela fait **5 à 7 `<h2>`** au total. Le gate compte les `<h2>` et retire les deux du squelette : c'est cette soustraction qui doit être écrite dans le code, pas une borne devinée.

### Ce que le gate doit refuser en plus

| # | Refus | Raison |
|---|---|---|
| a | moins de 700 ou plus de 900 mots | la fourchette est fermée des deux côtés |
| b | moins de 3 ou plus de 5 H2 dans le corps | au-delà, l'article redevient long |
| c | zéro ou plus d'un tableau | le tableau remplace les sections coupées, il n'est pas optionnel |
| d | moins de 4 ou plus de 5 entrées dans la FAQ | 7 ou 8 PAA ramenaient la longueur |
| e | présence de « En résumé » ou « Pour qui est ce guide » | sections supprimées du format |
| f | une **durée ou une part** dans le corps, dont la phrase ne nomme aucun des organismes déclarés dans la fiche | voir ci-dessous. Ne vise **pas** les cotes, les prix, les matières, les âges en axe de tableau ni les décomptes du texte |

### Le chiffre sourcé (règle du 2026-11-02, périmètre arrêté le même jour)

Le gate Calinuage interdisait toute statistique de sommeil, ce qui fermait le plus gros gisement mesuré de la niche. Règle remplaçante, décidée par Raji : **une statistique est autorisée si et seulement si l'organisme qui la publie est nommé en clair dans la même phrase** (OMS, Inserm, Santé publique France, AAP…). Une statistique sans source nommée est un chiffre inventé au sens du gate HALAL : refus bloquant. Ce que ça n'autorise pas : un diagnostic, un conseil médical, une posologie. On décrit ce qui est publié, on renvoie au professionnel pour le reste.

**Le périmètre, parce que la règle lue au mot tue les deux lots.** Elle ne vise que les **statistiques de durée et de part** : combien d'heures un bébé dort, quelle proportion de bébés, à quel âge une étape arrive. Elle ne vise pas :

| Hors périmètre | Exemples |
|---|---|
| Les faits du catalogue | `76 x 76 cm`, `42 cm`, `19,90 euros`, gaze de coton, doudou plat |
| Les libellés d'axe d'un tableau | la colonne « 4 mois », la ligne « sieste du matin » |
| Les décomptes du texte | « trois gestes », « deux coloris », « quatre niveaux » |
| Un âge qui désigne un lecteur | « un bébé de quatre mois », tant qu'aucune durée n'est affirmée |

**Le tableau.** Une phrase d'attribution placée **immédiatement avant** le `<table>` couvre toutes ses cellules. Sans cette autorisation, un tableau mois par mois est inécrivable, puisqu'aucune cellule n'est une phrase. Le gate lit la phrase qui précède le tableau et y cherche un organisme déclaré.

**Comment le gate sait.** Il ne devine pas. Chaque fiche du manifeste porte `sources`, une liste d'organismes nommés. Le gate cherche dans le corps les motifs de durée (`N heures`, `N h`, `N à N heures`, `N minutes`) et de part (`N %`), isole la phrase de chaque occurrence, et refuse celle qui ne nomme aucun organisme de `sources`. Une fiche sans durée dans le corps n'a pas besoin de `sources` : le refus ne se déclenche jamais, et c'est volontaire.

**Le lien sortant.** Nommer l'organisme suffit. Aucun lien cliquable n'est exigé, et `LIENS_EXTERNES_AUTORISES` reste à son seul domaine : une liste blanche qui grandit à chaque article est une liste blanche qui ne garde plus rien.

**Chateliers n'a pas d'organisme à citer sur le léchage, la morsure de jeu ou le pipi hors litière, et n'en a pas besoin : ses 15 articles s'écrivent à zéro statistique.** Le refus (f) ne se déclenche donc jamais chez lui. On n'invente pas une liste d'autorités pour avoir le droit de poser un chiffre dont l'article n'a pas besoin.

### Ce que ce format ne change pas

Le budget de crawl n'est **pas** le facteur limitant mesuré : `chateliers.com` compte 64 pages indexées, Google les crawle toutes et le sitemap est lu sans erreur. Ce qui limite, c'est le nombre de requêtes couvertes (245 requêtes, environ 2 500 impressions sur 90 jours) et la position sur les pages qui vendent. Le format court est le bon choix parce qu'il multiplie les articles à budget constant, pas parce qu'il économise du crawl.
