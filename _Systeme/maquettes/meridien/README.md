---
type: maquette
titre: "MÉRIDIEN 42 — page vitrine horlogère animée (reconstruction Awwwards)"
statut: v1 livrée
created: 2026-09-23
updated: 2026-09-26
tags: [maquette, portfolio, 3d, webgl, animation]
---

# MÉRIDIEN 42 — page vitrine de montre, 3D temps réel (démonstration portfolio)

Page d'accueil seule, hors Shopify, hors pipeline usine. Elle sert à montrer un niveau d'exécution front « Awwwards » à quelqu'un qui demande « tu sais faire un site ? ».

C'est la **reconstruction, à l'identique, de la chorégraphie de thewatch.60fps.fr** (studio 60fps, Awwwards Site of the Day du 17/08/2026). On a gardé la même longueur de page, les mêmes animations et le même design system. Changent : la montre (la nôtre), le nom (« M 42 »), les textes (en français) et la police.

## Ouvrir

**Double-cliquer sur `Ouvrir Méridien 42.command`.** Le site s'ouvre dans Chrome. Passer en plein écran (`ctrl + cmd + F`) et défiler lentement. Fermer la fenêtre du Terminal arrête le site.

- Un double-clic sur `site/index.html` ne suffit pas : le navigateur refuse de charger les modèles 3D depuis un fichier local. Le lanceur démarre donc un petit serveur local (Python, déjà présent sur macOS).
- Format visé : **ordinateur** (1440 × 900 et plus). Pas d'adaptation mobile, par choix du 26/09.
- Aucune connexion n'est nécessaire : polices, modèles et images sont tous dans `site/`.
- Si macOS bloque le lanceur au premier lancement : clic droit dessus, puis **Ouvrir**.

## Ce que la page montre (14 sections, 34 625 px de défilement)

| # | Scène | Animation |
|---|---|---|
| 0 | Chargement | l'anneau se trace et devient le sélecteur ; la montre arrive depuis la caméra ; « M 42 » glisse lettre par lettre |
| 1 | Héros | la montre de face devant « M 42 » ; elle suit la souris ; anneau à 4 secteurs pour changer de finition ; clic maintenu pour s'approcher |
| 2 | La montre mécanique | mots géants qui passent au noir au milieu de l'écran ; la montre fait un tour complet et montre son dos |
| 3 | Texte vertical | colonnes qui apparaissent une à une ; lettres géantes en fermeture éclair ; le fond vire au gris |
| 4 | Démontage | vis dévissées, verre envolé, boîtier sorti ; rangée de pièces, laser, noms ; loupe au survol, fiche au clic, flèches ← → ; remontage |
| 5 | Cœur mécanique | acte noir, 20 000 particules en rubans avec traînées, compteur de secondes en direct |
| 6 | Remontage + calibre | la montre se reconstruit dans le noir ; mots blancs sur noir ; retour de la lumière |
| 7 | Courbes élégantes | gros plan du dessus, reflets sur le verre, réticule pointillé, titre lettre par lettre |
| 8 | Trois atouts | la montre glisse à droite, colonne de texte à gauche |
| 9 | Profil affiné | profil posé sur l'horizon, couronne qui tourne, plongée dans le cadran |
| 10 | Bracelet | maillons vrillés qui s'alignent, puis se séparent et tombent |
| 11 | Photos | photos N&B qui montent deux fois plus vite que le texte |
| 12 | Couleurs | fond dégradé de la finition, nom géant, anneau, effacement en vague |
| 13 | Modèle 146 G | tableau des 10 pièces qui se dessine en cascade |
| 14 | Final | « M 42 » et 4 montres (acier, noir DLC, or jaune, or rose) qui regardent la souris ; clic : rideau noir et retour en haut dans la finition choisie |

## Fabrication

| Élément | Choix |
|---|---|
| 3D | three.js r180, une seule montre assemblée (`site/models/m42.glb`, 5,8 Mo) : boîtier et bracelet de l'ENC-9, mouvement squelette de l'OSTA-1 logé à l'intérieur, cadran anthracite, décalque ORÉE, logos d'origine retirés |
| Rendu | lumière de studio seule (environnements construits en code), passe finale contraste et gamma, voile et nuages de fond animés |
| Animation | Lenis (défilement lissé) + GSAP ScrollTrigger, timelines calées au pixel sur l'original |
| Polices | Montserrat 430 (à la place de Nekst, qui est commerciale) et Inter 400, hébergées dans `site/fonts/` |
| Accessibilité | clavier, mode « animations réduites », repli si la 3D ne se charge pas |
| Tests | 564 tests automatiques au vert à la livraison |

Le code source vit dans `~/Desktop/Meridien-42` (git, branche `refonte/60fps`, commit `b2379c3`). L'analyse complète de l'original est dans `~/Desktop/Meridien-42/.superpowers/analyse-60fps/` (captures, vidéo, rapport de 1 200 lignes).

## Crédits

- Modèles 3D : ENC-9 (https://sketchfab.com/3d-models/bb5cf73bf7004d4192ee9794ab0a0eb9) et OSTA-1 (https://sketchfab.com/3d-models/9c62d8646d554353a1e28e0ffdf36869) par joseph.deepak19, licence CC BY 4.0, modifiés. Le crédit apparaît en bas de la page.
- Chorégraphie reconstruite d'après thewatch.60fps.fr, à titre d'étude : c'est aussi mentionné en bas de la page. Aucun fichier de l'original n'est repris (ni code, ni police, ni image, ni modèle).
- Photos : rendus de notre propre montre. Aucune personne.

## Limites connues (livraison sans le contrôle visuel final, à la demande de Raji)

- Dans l'acte noir, le mouvement vu d'en haut se lit moins proprement que chez l'original : on voit des ponts épars au lieu d'un disque net.
- Pas de version mobile.
- `_ancienne-version-bleu-nuit/` : images de la première version, abandonnée. On peut les supprimer.
