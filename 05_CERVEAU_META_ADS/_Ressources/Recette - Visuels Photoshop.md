# Recette — Visuels Photoshop (méthode Qamar, ingérée 2026-07-20)

> Source : formation Qamar Ecom, module Photoshop (8 leçons). Recette purement exécutable — aucune intelligence cumulative, donc pas de page wiki.
> Prix cité : Adobe Photoshop 17,98 €/mois les 6 premiers mois puis 23,99 € (engagement 1 an), ou 26 €/mois sans engagement. Aucune alternative logicielle proposée (Canva est cité ailleurs dans la formation pour les débutants).
> Doctrine transverse : **Pareto, 5-10 min par visuel**, pas de perfectionnisme — « les gens ne zooment pas ».

## Règles globales (poids et dimensions)
- Nouveau document par défaut : 2000 × 2000 px, résolution 300, puis recadrage.
- Ne jamais dépasser **3000 px** · image classique ≤ **2500 px** · **logo < 1000 px** (idéal ~900) · **icône 500-600 px**.
- Image produit exportée : **200-300 Ko** maximum.
- **PNG** pour logo/icône (transparence) · **JPEG** pour image classique (curseur de qualité).
- Toujours `Fichier > Enregistrer sous` en **.PSD** (source rééditable), puis `Enregistrer une copie` en PNG/JPEG.
- Raccourcis clés : `Ctrl/Cmd+T` transformer (maintenir **Maj** pour ne pas déformer) · **Alt/Option + glisser** = dupliquer · **Maj + clic** avec la gomme = efface en ligne droite.
- Travailler en calques, un **dossier par élément**.

## Logo
1. Générer une base sur **Looka**, ou partir de zéro.
2. **Outil sélection d'objets** → rectangle autour du logo → Ctrl+C / Ctrl+V sur un nouveau calque → masquer l'original.
3. Recolorer : double-clic sur le calque → **Style de calque > Incrustation en couleur** (ou en dégradé, avec angle et échelle réglables).
4. Nom en dessous à l'**outil Texte** — police sobre (Arial Rounded, Futura), **semi-gras plutôt que gras**, ~30 puis ajustement. Si la police est trop serrée : Ctrl+T pour desserrer l'interlettrage.
5. Icône récupérée → `Fichier > Importer et incorporer` → **pixelliser le calque AVANT** d'utiliser la sélection d'objets (sinon l'outil échoue) ; si le détourage rate : **Gomme magique** sur les aplats puis gomme normale rayon ~10.
6. Astuce composition : décaler le logo **légèrement à gauche** pour que le texte paraisse centré ; réduire les marges blanches.

## Icônes (réassurance boutique)
- Document 500-600 px. L'icône doit **remplir tout le canevas** pour que toutes gardent la même dimension visuelle.
- Fond : **outil Ellipse** en couleur de marque ; icône recolorée en blanc (Incrustation en couleur).
- Dupliquer l'ellipse (Alt + glisser) pour chaque icône, un dossier par icône, **un seul PSD pour toutes**.
- **Homogénéité obligatoire** : si une icône est pleine et l'autre en contour, remplir la plus fine au pinceau arrondi net ~40 px blanc plutôt que de chercher une autre icône.

## Retirer du texte ou un logo d'une image
1. Base : **sélection rectangulaire → clic droit → Remplir** (remplissage contextuel). Répéter plusieurs fois si le résultat est sale.
2. Si du texte voisin doit être conservé : `Sélection > Plage de couleurs` → pipette sur la couleur du texte → augmenter la **tolérance** → `Sélection > Modifier > Dilater` de **3-5 px** → clic droit → Remplir.
3. Forme irrégulière : **Lasso** puis Remplir.
4. Finition : Pipette sur la couleur voisine + Pinceau pour masquer un résidu.
- ⚠️ Voir la note de conformité en bas de page.

## Brander une image produit (fond gris + ombre)
1. Détourer : sélection d'objets si le fond est blanc ; sinon **Plume** (clic = point, clic maintenu = courbe, Alt+clic sur le point pour repartir droit) → clic droit → **Définir une sélection, rayon 0 px**.
2. Fond : nouveau calque sous le produit + Pot de peinture en **gris très proche du blanc (F9)** — c'est ce gris qui donne l'aspect « marque ».
3. Ombre : dupliquer le calque produit → **Incrustation noir** → placer **sous** le produit → `Filtre > Flou > Flou gaussien` **4-5 px** (jamais plus, sinon cheap).
4. Nettoyer à la gomme arrondi flou (rayon 150 px petit produit, 300-600 px grand) : l'ombre ne reste que **sous** le produit, jamais derrière.
5. **Opacité de l'ombre : 25-50 %** (100 % = trop lourd). Export JPEG 200-300 Ko.

## Bannière d'accueil
- Desktop **horizontal ~1920 × 1080** (viser ~2000 px de large) ; mobile en format vertical. Le thème **Dawn** ne permet pas d'image mobile distincte → garder la version desktop.
- **Zone de texte lisible sans bandeau noir** : nouveau calque + **outil Dégradé** noir → transparent, tiré depuis le bord (technique par défaut).
- Texte : **Montserrat**, promesse/chiffre en gras + couleur de la palette, sous-texte en medium ~16. Utiliser une **zone de texte** (pas du texte libre) pour que ça tienne dans le cadre sur mobile.
- Casser les lignes en **pyramide inversée** pour pousser l'œil vers le bas et inciter au scroll.
- Ne pas s'éterniser : la home reçoit peu de trafic, les ads envoient sur la page produit.

## Bannière d'offre (au-dessus du bouton Ajouter au panier)
- Règle préalable : **un enfant doit comprendre l'offre**. « Couteau offert + 40 % » passe ; « couteau à −50 % + 40 % » non.
- Fond blanc si le contexte est blanc (JPEG) ; **couleur de fond inconnue → transparent + PNG**.
- Rectangle principal : outil Rectangle, **arrondi ~40**, rempli en dégradé.
- **Écrêtage (technique clé)** : Alt/Option + clic entre deux calques → le calque du dessus n'est visible qu'à l'intérieur de la forme en dessous. Indispensable pour que motifs et sous-rectangles ne débordent pas.
- Produit offert : copier son image **avec son ombre**, mais en **ombre blanche** (Incrustation blanc + flou plus fort) pour rester lisible sur fond foncé.
- Conseil de test : commencer par la version **simple** (la réduction seule, agrandie) ; n'ajouter le produit offert qu'après test — c'est ce que font les concurrents.
- Motifs saisonniers gratuits : **Freepik** (filtre PSD), opacité ~45 %.

## ☪️ Notes de conformité
- **Effacer le logo d'un tiers sur une photo fournisseur pour la republier comme sienne** (leçon 123) : double problème — droits d'auteur/marque, et présentation implicite d'une photo d'autrui comme sienne. Même réserve pour la réutilisation directe des visuels AliExpress sans licence. Cf [[contenu-original-meta]] : produire son propre contenu dès la première traction.
- **« 40 % de réduction »** : légitime uniquement si le prix barré est un prix réellement pratiqué. Le produit offert doit être **réellement livré**, pas un artifice de valeur perçue ([[offre-rarete-urgence-trust]]).
