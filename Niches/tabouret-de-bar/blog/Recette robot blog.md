---
type: recette
niche: "Tabouret de bar"
created: 2026-11-23
tags: [tabouret-de-bar, blog, robot]
---

# Robot blog — un article par jour

> **Ordre de Raji (2026-11-23)** : chaque jour, un article sur le blog « Actualités » de le-tabouret-de-bar.com. On prend la PAA suivante de la file, on écrit, on fait l'image avec ChatGPT dans le Chrome connecté, on publie. Le PC reste allumé ; c'est la session Claude ouverte qui le fait, une fois par jour.
>
> Stratégie et ordre : `Blog — Stratégie PAA (2026-11-23).md`. File : `blog/file-paa.json`. Outils : `_Scripts/tb_blog.py`, `_Scripts/chatgpt_image_blog.mjs`.

Toutes les commandes se lancent depuis la racine du vault, avec `PYTHONIOENCODING=utf-8`.

1. **Jeton Shopify** : `SHOPIFY_ENV_FILE=~/.shopify-tabouret.env bash _Scripts/shopify_token.sh`.
2. **Déjà fait aujourd'hui ?** `python _Scripts/tb_blog.py etat`. Si `publie_aujourdhui` est vrai, on s'arrête. Jamais deux articles le même jour, jamais de rattrapage.
3. **La PAA du jour** : `python _Scripts/tb_blog.py suivant`. Le H1 est la question. S'il ne contient pas « tabouret de bar » (accordé ou coupé), on le reformule le moins possible pour qu'il le porte.
4. **Matière** :
   - les PAA voisines, dans `blog/_donnees-paa-2026-11-23/questions.json` (mêmes recherches de départ) : elles donnent les H2 et la FAQ ;
   - la page qui tient la PAA aujourd'hui (colonne `tient_la_place`), lue pour couvrir au moins ce qu'elle dit ;
   - la fiche de la collection liée (`collections-seo/<lien>.md`) et `Persona et verbatims (2026-11-11).md` pour les chiffres réels et les mots des clients.
   - On ne traite qu'en une ligne le sujet d'un futur article de la file : il aura le sien.
5. **Produits** : `python _Scripts/tb_blog.py produits <collection>` puis 1 ou 2 produits ACTIFS. Les cotes se lisent dans la fiche du produit, jamais inventées. Pas de prix dans l'article : il change avec le lot.
6. **Écrire** `blog/articles/<date>-<handle>/corps.html` et `article.json` (n, title, handle, summary, seo_title < 60 car., seo_description 140-160 car., image_alt, tags). Modèle : l'article du 2026-11-23.
   - Intro de 80 mots au plus, réponse dès la 1re phrase, lien principal dans l'intro (accueil avec l'ancre « tabouret de bar », sinon `/collections/<lien>`).
   - Bloc `tb-produits` juste après l'intro, **image, nom et bouton seulement, aucune description** (Raji, 23/11) :
     `<div class="tb-produits"><div class="tb-produit"><img src=… alt=… loading="lazy"><p class="tb-produit-nom">Nom</p><a class="tb-produit-btn" href="/products/…">Voir le tabouret …</a></div>…</div>`. Images non cliquables. 3 liens au total.
   - **Aucun style en ligne** : la DA (polices, couleurs, tailles) vient du thème, `assets/tb-blog.css`. Le lint le refuse.
   - Environ 6 H2, 2 H3 chacun, « tabouret de bar » dans chaque Hn, sans commencer tous les H2 par le mot-clé suivi de deux-points.
   - Encadré « Conseil » (`<blockquote><p><strong>Conseil :</strong> …</p></blockquote>`), un tableau si utile, FAQ de 5 questions en H3 + JSON-LD FAQPage identique.
   - 8 `<strong>` au moins, utiles au SEO. Ni tiret long, ni `**`, ni bloc Sources.
6 bis. **Copywriting exceptionnel** (Raji, 23/11 : « beau à lire, bien à lire ») : skill `copywriting` avant d'écrire. Partir des mots et des scènes des clients (`Persona et verbatims`), phrases courtes et longues en alternance, une idée par section, du concret (genoux qui cognent, jambes qui pendent) plutôt que des adjectifs, aucun chiffre inventé. Puis `python .claude/skills/copy-qa-voice/scripts/voice-lint.py <texte>` (texte sans balises) : 0 signal.
7. **Contrôle** : `python _Scripts/tb_blog.py lint <dossier>` jusqu'à `ok: true`.
8. **Jeu des devinettes** : `python _Scripts/tb_blog.py devinettes <dossier>` écrit les textes masqués (intro + une section par H2). Depuis le 23/11, `chatgpt_devinette.mjs` ne trouve plus le mode « Non personnalisé » dans la nouvelle interface de ChatGPT et refuse d'envoyer : on fait deviner les textes, collés dans le prompt (jamais le chemin du dossier, qui contient la réponse), par un agent neuf `general-purpose`, modèle `haiku`, sans outil. Chaque texte doit donner « tabouret de bar ». Un texte raté se réécrit (mémoire `jeu-des-devinettes-seo`), puis on reteste.
9. **Image** : `prompt-image.txt` (le vrai produit mis en avant joint en référence, scène liée à la question, mains sans visage si une personne apparaît, 16:9, ni texte ni logo), puis `node _Scripts/chatgpt_image_blog.mjs <url photo produit> <dossier>/prompt-image.txt <dossier>/image.png`. Contrôler l'image à l'œil (produit fidèle, anatomie, aucun texte), puis la convertir en `image.webp` (Pillow, qualité 82, 1600 px de large). Code 2 = ChatGPT déconnecté : prévenir Raji, ne rien publier sans image.
10. **Publier** : `python _Scripts/tb_blog.py publier <dossier>` (refait le lint, refuse un 2e article du jour ou un titre en double, met la file à jour).
11. **Vérifier** l'article en ligne (HTTP 200, titre, image), puis ajouter une ligne au `📜 Journal sessions` et dans `_index.md` de la niche.
