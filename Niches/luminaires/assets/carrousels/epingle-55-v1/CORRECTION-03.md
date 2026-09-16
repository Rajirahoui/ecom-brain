# Correction — remplacer la slide 03 du carrousel epingle-55

> Contrôle visuel du 2026-09-14. Neuf slides sur dix sont validées. La 03 est rejetée.

## Ce qui est rejeté et pourquoi

`03-escalier-gris-duplex-lyon.png` montre un **escalier à limon central avec marches suspendues et câbles métalliques**, dans une **cage à double hauteur** avec poutre apparente.

La recette l'interdit nommément : « Ce qui est refusé, même en photo réelle : villa d'architecte, piscine à débordement, penthouse, loft de 200 m², maison de vacances, hôtel, showroom, **escalier suspendu**, **double hauteur**. »

Le `RECHERCHE-DECORS.md` conclut « le cadrage exclut toute impression de double hauteur spectaculaire ». Le rendu dit le contraire : la cage est ouverte sur deux niveaux et les appliques sont posées hors d'atteinte, à une hauteur où personne ne pose une applique murale.

## Ce qu'il faut faire

1. Archiver la version rejetée dans `archive/03-escalier-gris-duplex-lyon-REFUSE.png` pour garder la trace de décision.
2. Chercher **un décor neuf**, jamais publié dans la niche. Lance d'abord `python3 _Scripts/decors_utilises.py luminaires --exclure` et écarte tout lieu de la liste, y compris les six autres décors de ce carrousel.
3. Le décor de remplacement doit être un **logement français ordinaire** : plinthes, interrupteurs, prises, radiateur, mobilier de grande surface, pièce habillée. Marches pleines si c'est un escalier, garde-corps simple, mur plein, hauteur sous plafond normale.
4. Générer `03-<nouveau-slug>.png`, 1254 × 1254 px, **deux appliques dorées en miroir**, symétriques, même hauteur et même échelle.
5. Supprimer l'ancien fichier `03-escalier-gris-duplex-lyon.png` du dossier de sortie une fois le nouveau validé.
6. Mettre à jour l'entrée n°2 de `RECHERCHE-DECORS.md` et le prompt correspondant dans `PROMPTS.md`.
7. Noter le rejet et son motif dans `wiki/concepts/decors-reels-generation-images-produit.md`.

## Ce qui ne change pas

Les neuf autres slides sont validées et ne se régénèrent pas. Le verrou produit, la finition dorée et la règle des deux appliques par décor restent ceux du `PROMPT-CODEX.md` de ce dossier.

Contrôle de fin : `ls *.png | wc -l` doit toujours rendre **10**.
