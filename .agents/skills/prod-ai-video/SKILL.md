---
name: prod-ai-video
description: Produire des vidéos IA (Grok Imagine Video 1.5 par défaut via kie.py ; Seedance et modèles similaires en secours) qui tiennent la cohérence — pipeline assets d'abord (planches personnage, états, lieux en 3/4, voix et jeu verrouillés), squelette de prompt fixe, carte spatiale verrouillée, première seconde en plan large, écrire le comportement et la physique plutôt que les émotions, format des répliques, journal d'itérations, post-production — et son adaptation aux pubs e-commerce (UGC IA, démo produit, produit comme accessoire à états, 9:16, sous-titres). Contient le système complet de direction de prompts vidéo et le système de jeu d'acteur en références. À utiliser pour écrire, corriger ou auditer un prompt vidéo IA, préparer des assets de personnage, ou produire une pub vidéo générée. Triggers : "Seedance", "vidéo IA", "prompt vidéo", "Higgsfield vidéo", "UGC IA", "acteur IA", "cohérence de personnage", "plan qui casse", "lip-sync".
---


# Vidéo IA — un modèle sans mémoire, une discipline qui en tient lieu

> **Modèle par défaut : Grok Imagine Video 1.5** (`python3 outils/kie.py video …` depuis `05_CERVEAU_META_ADS/Equipe_Ads/`, alias `grok`).
> Ce qui change par rapport aux références Seedance de cette skill : prompt en anglais de **4 096
> caractères au plus**, **15 s au plus** par génération, **son natif** (réplique entre guillemets dans
> le prompt ; pas de fichier audio en entrée), 480p pour tester puis 720p, images de référence
> appelées `@image1`, `@image2`… (7 au plus), image de début/fin par `--image-debut` / `--image-fin`.
> Les règles de cohérence, de jeu et de mise en scène ci-dessous valent pour Grok comme pour Seedance.

Source : retour de production d'un long métrage entièrement généré `[S-FILM]` (anonymisé), règles généralisées. Le modèle vidéo n'a **aucune mémoire** : si on ne décrit pas le héros entièrement dans chaque prompt, au plan suivant il a un autre visage et une autre veste. Le plus gros problème est la **cohérence** (personnages, lieux, objets d'un plan à l'autre).

## Les 5 règles qui résument tout

1. **Assets d'abord.** Ne générer aucun plan avant que chaque personnage, lieu et accessoire soit verrouillé et testé.
2. **Tout décrire, à chaque fois.** Le descripteur entre dans chaque prompt mot pour mot, jamais raccourci.
3. **Une seule chose change à la fois.** Un prompt est un mécanisme : le réécrire entièrement fait perdre ce qui marchait. Une ligne par itération, tout dans le journal.
4. **Donner moins de liberté au modèle.** Un coin plutôt qu'une pièce, une ancre plutôt qu'un espace ouvert, une carte plutôt qu'un espoir, une action par plan.
5. **Si un plan ne prend pas, simplifier le plan, pas les mots** : le couper en deux, retirer une action, changer d'angle (règle des 10-15 itérations max).

## Pré-production : les assets

**Asset = texte + image.** Le texte est un descripteur complet (inséré mot pour mot dans chaque prompt) ; l'image est la référence (ancre).

- **Planche personnage = 3 images** : gros plan visage, plein pied de face **sans tête**, plein pied de dos. (Sans la tête sur le plein pied, le modèle prend le visage uniquement sur le gros plan — fin d'une classe entière de plans ratés.) Portrait 3/4 large = la planche la mieux comprise.
- **Visage** : choisir le plus *crédible*, pas le plus beau ; toujours un reflet de lumière dans la pupille (sinon visage mort, aucun jeu possible).
- **Planche volontairement neutre** : fond gris, lumière plate, peau réelle avec pores, sans retouche ; le look cinéma vit dans les lieux et les prompts vidéo, pas dans la planche.
- **Changements ponctuels** (vêtements, cicatrices) : retouche locale puis recomposition au masque sur l'original ; **une image ne repasse jamais entière deux fois dans un modèle** (la texture meurt, le visage devient plastique).
- **Test de stress** avant verrouillage : 10 générations en poses et lumières différentes, reconnaissable 10/10, aussi à côté des autres assets. Échec → réécrire la description, pas accuser le modèle.
- **La voix est une condition écrite, pas un asset** : registre, tempo, accent, manière — verrouillés dans le descripteur, collés tels quels dans le champ audio à chaque réplique ; tester la tenue entre générations.
- **Le jeu est verrouillé comme le look** : un paragraphe-profil (démarche, mains, tics, regard, comment il craque sous la pression), adapté à chaque scène mais jamais dans son cœur ; un comportement impossible dans une scène est **transféré**, pas supprimé (`references/acting-system.md`).
- **Chaque état est un asset séparé** (mouillé, blessé, autre tenue) ; mélanger les états dans un texte = le modèle les mélange entre plans. Pareil pour les lieux (jour/nuit/pluie) et les accessoires (version gros plan, version cachée…).
- **Lieux générés en 3/4** (le frontal « joli » devient un papier peint plat) avec une **ancre** (colonne, lampe, canapé) ; une seule logique de lumière (jamais deux soleils). Contrechamps : générer un coin de la même pièce ou une vidéo « caméra qui parcourt le lieu vide », capturer l'angle voulu, améliorer.
- **Nommer le rôle de chaque référence** dans le prompt (personnage / lieu) ; références de lieu avec interdiction d'hériter de la composition, de l'angle ou de la couleur. **Un seul dictionnaire de tags** pour tout le projet (`@heros`, `@lieu_cuisine_face`).

## Écrire le prompt vidéo

- **Squelette rigide, ordre fixe** : en-tête « EXACTEMENT N PERSONNAGES — AUCUN DOUBLON » ; descripteurs mot pour mot ; références de lieu ; bloc STRICT (constantes du cadre) ; **carte spatiale** ; contexte court ; action temps par temps ; préfixe de style identique à la fin. Seuls ceux dont la référence est dans le prompt existent ; interdire les doublons d'objets.
- **Présent, phrases courtes**, caméra écrite dans l'action ; densité faible : ≤ 3 phrases par temps, 8-14 phrases pour 15 s. Plans difficiles : prompt bilingue (anglais puis chinois) souvent plus stable.
- **Carte spatiale (verrouillée pour toute la scène)** : plan du lieu en quelques lignes (repères, gauche/droite **vus de la caméra**, distances en mètres, côté caméra et axe des 180° jamais franchi). Collée telle quelle dans chaque plan de la scène. Après chaque coupe, redire qui est où et regarde où.
- **La première seconde est un plan large** sans réplique ni action : le modèle « photographie » la disposition et la garde.
- **Écrire le comportement, pas les sentiments** : un objectif, un obstacle, des tactiques qui changent (blague → échec → insiste → échec → supplie), chaque changement étant un événement visible.
- **La physique, pas les adjectifs** : muscles, souffle, mâchoire, regard ; une ligne de monologue intérieur (INNER, non dit) par temps ; clignements phasés ; un micro-événement visible toutes les 1-2 s dans les plans statiques ; l'immobilité = tension tenue, jamais « personne ne bouge ».
- **Actions à la forme positive** (« tombe sur le ventre », pas « ne tombe pas sur le dos »).
- **Jamais d'âge** chiffré ni de mot évoquant un mineur, dans aucune langue (le filtre se durcit) : donner rôle, tenue, action (conflit C30).
- **Réplique = toujours la même construction** : la voix et son émotion → la réplique entre guillemets → l'action physique → la réaction du visage. Les répliques vivent uniquement dans la section audio ; bloc dur : chacun ne dit QUE sa réplique ; celui qui n'a pas de réplique se tait. ~25-30 mots parlés tiennent dans 15 s.
- **Le pouvoir à l'écran = immobilité et calme** ; en plan large tout le corps joue, en gros plan seulement les yeux et la pensée.
- **Son** : « SFX d'ambiance uniquement, pas de musique, pas de sous-titres » (musique et sous-titres en post).
- **Action complexe en ouverture du prompt** (« il est DÉJÀ en plein élan »), jamais au milieu du timing ; foule = un asset « foule » + nombre explicite ; transitions entre deux espaces sur un seuil avec contraste de lumière.

Système complet de direction (4-D, verrous de premier plan, de blocage, de regard, d'optique, de physique, de lumière, QA silencieuse) : `references/director-system.md`. Jeu d'acteur (5 piliers, profil maître, vie des yeux, atlas du mauvais jeu, échelle de performance) : `references/acting-system.md`.

## Production et post-production

- Travailler par blocs de scènes, une liste de plans par bloc (numéro, timing, prompt complet) ; descripteurs et préfixe de style comme **constantes** (une modification = tous les plans).
- **Journal** : version du prompt, ce qui a changé, verdict. Sans journal, impossible de refaire un bon plan.
- Montage en parallèle de la génération (le monteur commande les plans manquants) ; couper plus serré que l'instinct ; prévoir de rogner la première et la dernière demi-seconde (les bords dérivent).
- Nettoyage avant étalonnage (doigts, textures qui « bouillent », faux texte sur panneaux) ; étalonnage = unifier d'abord ; voix nettoyées depuis les générations ; ambiance continue en post pour coller les plans.

## Adaptation aux pubs e-commerce

- **Le produit est un asset à états** (fermé, ouvert, en main, en usage, vide) avec packshot de référence ; jamais redessiné (`prod-ai-image`, conflit C12) ; dire le nombre exact d'unités.
- **UGC IA** : personnage verrouillé (planche + voix + profil de jeu), décor du monde du persona (`psy-persona-triggers`), cadrage selfie 9:16, lumière maison ; le **hook visuel** se joue dans la 1re seconde (en pub, la règle « première seconde en plan large » cède au hook : soit un plan large *qui est déjà* le hook, soit une génération séparée du plan d'installation).
- **Démo** : physique du geste exacte (poids, contact, résultat visible) ; pas de résultat impossible ou trompeur.
- **Pas de témoignage joué** : un avatar généré ne raconte jamais une expérience client à la 1re personne (faux témoignage) ; il montre, présente et dit des claims produit ; aucun avant/après de corps en catégorie santé ; aucune promesse non autorisée dans la bouche de l'acteur (`REGLES-MAISON.md`).
- **Sous-titres et texte à l'écran ajoutés en post** (lisibles sans le son) ; durée ≤ 15 s par génération, assemblage au montage.
- Script et brief : `copy-video-script` ; hooks : `copy-hooks-headlines`.

## Préfixe de style — deux gabarits (à adapter)

- **Cinéma naturaliste** : « Photoréaliste, sans rendu 3D ni esthétique de cinématique de jeu. Lumière naturelle uniquement, contre-jour, caméra côté ombre, légère brume. Palette 60/30/10. Objectif cinéma physique, flou de mouvement à 180°. Peau au niveau du pore (duvet, grains de beauté asymétriques). Jeu : micro-pauses avant les réactions, regard précis, yeux humides avec reflets, respiration visible. Physique : gravité et inertie, ombres de contact justes. Continuité : personnages, accessoires, décor identiques à chaque coupe. 24 i/s. Audio : SFX d'ambiance uniquement, pas de musique, pas de sous-titres. »
- **UGC téléphone** : « Vidéo verticale filmée au téléphone tenu à la main, mise au point automatique qui respire légèrement, lumière de fenêtre ou plafonnier de cuisine, léger grain, cadrage imparfait, personne réelle non maquillée, décor quotidien en désordre crédible. Audio : voix proche du micro, ambiance de pièce, pas de musique. »

## Checks avant envoi

- [ ] Tous les personnages/objets présents ont leur référence et leur descripteur complet ; aucun tag obsolète.
- [ ] Carte spatiale collée ; côté caméra et axe déclarés.
- [ ] Une action principale par plan ; densité respectée.
- [ ] Comportement et physique, pas d'émotions abstraites ; actions positives ; aucun âge/mot de mineur.
- [ ] Répliques uniquement en audio, au bon format ; bloc « chacun ne dit que sa réplique ».
- [ ] Produit placé depuis la référence ; aucune promesse non conforme.
- [ ] Changement unique par rapport à l'itération précédente, consigné au journal.

## Dépendances

Requiert : `prod-ai-image` (assets, retouches), `copy-video-script`, `rech-brand-dna`. Garde-fous : `REGLES-MAISON.md`

## Limites

Règles issues d'un projet de film (`[S-FILM]`), éprouvées sur un modèle donné à une date donnée : les modèles évoluent vite, re-tester les règles « moteur » à chaque nouvelle version. Les noms de modèles et d'outils sont ceux du catalogue au moment de la source.
