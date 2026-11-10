---
type: journal-boutique
niche: le-sac-chat
date: 2026-11-02
---

# Modifications boutique 2026-11-02

Ordre de Raji : remplacer, en bas de la page d'accueil, les derniers articles publiés (harnais, puces, otite, conjonctivite) par des guides de transport, sans afficher les dates.

## Bloc blog de la page d'accueil

- `sections/featured-blog.liquid` : 4 réglages « Article choisi 1 à 4 » ajoutés. Si au moins un article est choisi, la section montre ces articles. Sinon, elle montre les derniers publiés, comme avant.
- `templates/index.json`, section `featured_blog_JAkwzT` : articles choisis
  1. `comment-choisir-un-sac-de-transport-pour-chat`
  2. `sac-de-transport-avion-pour-chat-guide`
  3. `voyager-avec-son-chat-en-voiture`
  4. `combien-de-temps-un-chat-peut-rester-dans-une-cage-de-transport`
- Dates et auteur masqués (`show_date` et `show_author` à `false`).
- Poussé en deux temps sur le thème en ligne (194385117524), parce que la boutique a déjà 20 thèmes et ne peut plus en copier. D'abord la section seule : page d'accueil identique, vérifiée. Puis le choix des articles : les 4 guides s'affichent sans date, aucune erreur Liquid, capture prise.
- Retour arrière : `outils-boutique/sauvegardes-2026-11-02/` (les deux fichiers avant modification).

À vérifier par Raji : l'image du premier guide montre des mains qui rangent le chat dans le sac (gate HALAL, aucune femme sur les images).
