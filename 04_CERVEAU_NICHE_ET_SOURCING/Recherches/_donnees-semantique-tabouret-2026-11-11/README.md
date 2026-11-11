# Sémantique par page — tabouret de bar (2026-11-11)

Sortie : onglet « Sémantique » du tableur `../2026-11-02 — Mots-clés tabouret de bar (SEMrush FR).xlsx` (sauvegarde d'avant écriture : `sauvegarde-tableur-avant-onglet-semantique.xlsx`).

| Fichier | Rôle |
|---|---|
| `suggest.py` → `suggest.json` | Suggestions Google FR (API de saisie semi-automatique) pour les 59 pages : la page seule, + a…z, + « pour, avec, sans… », + « quel, comment, pourquoi… ». 3 441 requêtes, 5 218 suggestions. |
| `concurrents_pages.py` → `pages_www.*.json` | Pages collections et guides de tabouret.fr, Chaisier, H&H, Dimehouse, Maison Pavane (sitemaps, sans les fiches produit). |
| `mdt_pages.mjs` → `pages_mdt.json` | Les 84 pages collections et guides de Monde du Tabouret, lues dans le Chrome 9251 (le site renvoie 429 aux scripts). |
| `accueils_concurrents.json` | Pages d'accueil des 7 concurrents (positionnement, bandeaux). |
| `semantique.py` → `candidats.json` | Candidats par page : mots qui reviennent avec le sujet dans les suggestions, les 19 633 mots SEMrush, les pages concurrentes et les avis. |
| `distinctifs.txt` | Les mêmes candidats, classés par ce qu'ils ont de propre à la page. |
| `selection.py` | **La sélection finale**, faite à la main sur ces données (règles de la formation en tête de fichier). |
| `ecrire_onglet.py` | Écrit l'onglet. |
| `google_paa2.mjs` → `google_paa.json` | « Autres questions » de Google, sur les requêtes-questions (Google ne les affiche pas sur les requêtes de collection). Liste des requêtes : `selection_questions.json`. 75 sur 127 faites le 2026-11-11 ; relancer pour finir (reprise sans doublon), captcha à cocher à la main. Les questions de relance de l'aperçu IA (« votre cuisine… ») sont à écarter. |
| `selection_paa.py` | Les questions de l'onglet remplacées par des questions Google (source P). Lu par `ecrire_onglet.py`. |
