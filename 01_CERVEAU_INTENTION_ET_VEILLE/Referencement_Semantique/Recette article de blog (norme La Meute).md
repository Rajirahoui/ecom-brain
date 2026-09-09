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
