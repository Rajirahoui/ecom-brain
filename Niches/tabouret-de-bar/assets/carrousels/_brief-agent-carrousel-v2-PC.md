# Brief PC — ce qui change par rapport à `_brief-agent-carrousel-v2.md` (PC Windows, 21-11)

Lis d'abord `_brief-agent-carrousel-v2.md` (même dossier) : il reste la règle. Ce fichier ne dit que ce qui change sur le PC Windows, et pour les 10 modèles en brouillon du 21-11. En cas de conflit, ce fichier l'emporte.

## Modèles à imiter (faits sur le PC le 18-11)

- Les kits PC complets, avec `README.md`, `_travail/ecrire_prompts.py`, `cotes.py`, `guide_hauteurs.py`, `marges.py` et `planche-contact.jpg` :
  - `tabouret-transparent-pieds-noirs-65-cm-v2/` : hauteur fixe, aucun avis, pas de dos ;
  - `tabouret-exterieur-resine-tressee-acacia-100-cm-v2/` : extérieur ;
  - `tabouret-pliant-noir-80-cm-v2/` : pliant ;
  - `tabouret-velours-bleu-canard-reglable-v2/` : réglable ;
  - `tabouret-chenille-terracotta-65-cm-lot-4-v2/`.
- Prends le plus proche de ton modèle comme base de `_travail/`.
- La carte d'avis (image 12) : `tabouret-tissu-lin-gris-clair-v2/_travail/carte_avis.py`.
- Le fichier mémoire `carrousel-tabouret-v2-gabarit.md` du brief n'existe que sur le Mac. Le README du gris et sa planche-contact le remplacent.

## Génération

- Commande :

  ```
  python -I -X utf8 ../_outils/codex_carrousel.py <dossier v2> <nom> [<nom> ...] --compte 1 --paralleles 1
  ```

  - Lancement en arrière-plan.
  - Une seule génération à la fois : trois autres agents tournent en même temps que toi, et la RAM du PC sature au-delà de 4 à 5 Codex.
  - Le script bascule seul sur le compte 2 si le compte 1 atteint sa limite.
  - Le compte 2 est à sa limite jusqu'au 21-11 à 23 h 05.
  - Code de sortie 3 : les deux comptes sont à sec. Arrête-toi et rapporte où tu en es.
- Jamais ChatGPT web, jamais Kie ni Nano Banana.
- La synchro git du vault tourne pendant ton travail. Si une image générée disparaît du dossier v2, relance seulement cette image.

## Scripts PIL

- Lance-les avec `python -I -X utf8`. PIL est installé.
- Les polices sont dans `../_polices/` : `DMSans.ttf` et `Gloock-Regular.ttf`.

## Prises murales (brief § 5)

- Petites marques (point entre les trous, encoche, trait en bas) :

  ```
  ../_outils/prise_nettoyage.py --vertical x0,x1,y0,y1
  ```

  `--vertical` suit l'ombre du creux. `--ligne` laisse souvent une tache claire.
- Prise vraiment allemande (griffes de terre en haut et en bas, plusieurs marques) : greffe une plaque française propre.

  ```
  ../_outils/prise_greffe.py <donneur> 109,384,167,446 <ton image> <boîte de la plaque> <sortie> [--teinte]
  ```

  - Donneur : `../tabouret-bois-assise-selle-reglable-v2/copies/tabouret-bois-assise-selle-reglable--bois-et-metal-01.png`.
  - Boîte de la plaque : repère-la sur un agrandissement quadrillé.
  - `--teinte` : pour une scène chaude ou sombre.
  - Contrôle le fichier `.zoom.png`.

## Mise en ligne (remplace le § 6 du brief, points 1 à 5)

1. Dans `fiches-produits/<slug>.json`, mets `carrousel` à `<slug>-v2` et `alts` à tes 12 textes alternatifs.
   - Écris le fichier avec `json.dumps(d, ensure_ascii=False, indent=1)` et garde le saut de ligne final.
   - Ne touche à aucune autre clé.
2. Lance `python -I -X utf8 ../_outils/envoi_shopify.py <slug> --essai`, puis la même commande sans `--essai`.
   - Le script sauvegarde les médias en place, envoie les 12 JPEG, attend qu'ils soient prêts, retire les 9 anciens et vérifie par l'API Admin.
3. **Le produit est en BROUILLON et il y reste.** Ne change jamais son statut.
   - Pas de vérification par l'URL publique : un brouillon renvoie 404.
   - La vérification du script suffit : 12 médias, premier texte alternatif identique.
4. Si l'API répond 401, renouvelle le jeton :

   ```
   SHOPIFY_ENV_FILE=~/.shopify-tabouret.env bash "C:/Users/redle/OneDrive/Bureau/Ecom Brain Reda/_Scripts/shopify_token.sh"
   ```

## Règles de Raji à ne pas oublier

- Aucune caractéristique qui ne se voit pas sur les vraies photos.
- Pivot à 360° interdit sans son accord, même si la fiche Temu l'annonce. Une caractéristique douteuse ne va ni dans le prompt ni dans une image.
- Le dossier v1 du modèle (`<slug>-v1/`) ne sert jamais de référence.
