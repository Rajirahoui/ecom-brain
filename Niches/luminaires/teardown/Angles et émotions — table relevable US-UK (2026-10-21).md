---
type: teardown
niche: luminaires
produit: table basse relevable (Temu 601102233034991)
created: 2026-10-21
sources: "raw/concurrents-table-relevable-2026-10-21/"
tags: [teardown, concurrents, angles, emotions, carrousel, google-shopping]
---

# Angles et émotions des concurrents : table relevable, US et UK (2026-10-21)

Demande de Raji, le 2026-10-21 : analyser les boutiques qui vendent une table basse relevable en Google Shopping, à l'étranger d'abord, pour voir l'angle et les émotions qu'elles font passer. Le but est de décider s'il faut refaire le carrousel de la fiche Estrora, que Raji trouve sans émotion.

Méthode, voir `03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Teardown concurrents (recette)` bloc D :
- Google US (requêtes `lift top coffee table` et `lift top coffee table with storage`, position New York) : 60 annonces Shopping relevées.
- Google UK (onglet Shopping, 3 requêtes, position Londres) : une cinquantaine de marchands relevés.
- Grandes enseignes et places de marché écartées (Wayfair, Bob's, Raymour, Ashley, Amazon, Debenhams, IKEA…).
- 12 boutiques US et 5 boutiques UK lues sur téléphone, avec la fiche, la galerie dans l'ordre et le texte de la page.

Données brutes, captures et galeries : `raw/concurrents-table-relevable-2026-10-21/`.

## Les boutiques lues

| Pays | Boutique | Prix | Image 1 | Émotion | Ce qui ressort |
|---|---|---|---|---|---|
| US | oakandhour.com | 229,99 $ (barré 269,99) | Rendu IA, pièce vide au sol de pierre, plateau levé, tasse | Faible | **Notre modèle en brun rustique**, mis en scène comme nous : pièce vide et ordinateur portable. Texte purement technique. |
| US | ohwill.com | 179,99 $ | Plateau levé, ordinateur, salon clair | Moyenne | **La même scène le jour puis le soir** à la lampe, une soirée film (pop-corn, plaid), une soirée jeux. |
| US | englishelm.com | 228 $ | Détouré, tasse et ordinateur | Faible | « Silent Hydraulic Lift » jusque dans le titre, « sofa companion… in compact apartments ». |
| US | fenloform.com | 139 $ (barré 150) | Salon marbre de luxe, ordinateur, appareil photo | Forte dans le texte | 524 avis, photos de vrais clients chez eux, essai 100 jours. Texte de statut (« your living space is a sanctuary »). |
| US | flycitymall.com | 179,99 $ (barré 212,99) | Salon de catalogue, table fermée, fleurs | Faible | Plan numéroté de « ce qui va où » dans les rangements. |
| US | transformertable.com | 499 $ (barré 1 070) | **Des gens qui rient sur le canapé** | Forte en photo | Main qui lève le plateau déjà garni (charcuterie, verres). Compteur et « 34 personnes l'ont dans leur panier » : refusés. |
| US | sikaic.com | 219,99 $ | Détouré, plateau ouvert | Moyenne | **Image 2 : plateau déplié et dressé pour un repas**, avec la bande fermée → levée → dressée. Mécanisme le plus proche du nôtre. |
| US | lupuk.com | 288 $ (barré 319) | Rendu, plateau levé, fond crème | Moyenne | Même lumière dorée sur toutes les images, texte de calme (« ready for whatever the day brings »). |
| US | hernest.com | 829 $ (barré 899) | Détouré, fermée | Moyenne | **Animation de la transformation dans la même pièce**, en position 3. Gros plans du mécanisme et des assemblages. |
| US | arrtle.com | 1 199 $ | Rendu, ordinateur, oranges | Faible | Titre « 2-in-1 Dining and Work Desk for Small Spaces ». Délai expliqué étape par étape. Compte à rebours : refusé. |
| US | hulalahome.com | 459,99 $ | Plateau levé, ordinateur, plaid rangé dans le coffre | Faible | Le coffre ouvert montre de vrais objets de maison (plaid, coussin). |
| US | polyandbark.com | 348,80 $ avec code | Détouré | Moyenne | « work, snack, or binge-watch in comfort », « legs only (approx. 10 minutes) », photo de chalet le soir. |
| UK | heze.co.uk | 589 £ (barré 649) | Salon, table basse avec service à thé | Moyenne | « 2 in 1 Extending Coffee / Dining Table » : table basse qui devient table à manger pour recevoir. |
| UK | mhstar.co.uk (HOMCOM) | 84,99 £ | Détouré, plateau levé | Faible | **Notre type de table en brun rustique.** Infographies façon Amazon : « Soft-close », « Strong and stable », « Say hello to a clutter-free living room », 15 kg. |
| UK | yimbly.com (HOMCOM) | 71,99 £ | Détouré | Faible | Même famille HOMCOM, même discours rangement et nettoyage facile. |
| UK | gardensanctuary.co.uk | 129,99 £ (barré 199,99) | Salon crème, table ovale cannelée | Moyenne | « vintage charm… natural warmth », fermeture douce et silencieuse. |
| UK | sofaandsofabed.com (Ozzio, italien) | 2 760 £ | Détouré | Forte en photo | **Le seul à montrer un vrai repas sur la table transformée**, le soir, dans une lumière chaude, avec des mains qui mangent. |

## Qui vend vraiment la table (classement des ventes, relevé le 2026-10-21)

Demande de Raji : « on ne réinvente pas la roue, on fait ce qui fonctionne déjà ». Mesure : le rang de la table relevable dans le classement des ventes de chaque boutique (`/collections/all?sort_by=best-selling`). Le tri n'est retenu que s'il diffère des tris par date et par prix. Données : `raw/concurrents-table-relevable-2026-10-21/best-selling.json`.

| Boutique | Tri authentique | Rang de la table relevable | Lecture |
|---|---|---|---|
| **sikaic.com** | oui | **3, 4, 5 et 6 sur 60** (gris, bleu, marron, blanc) | La table 4 en 1 porte la boutique : ses quatre coloris occupent les places 3 à 6 de toutes les ventes. |
| flycitymall.com | oui | 15 et 31 sur 55 | Se vend, sans dominer. |
| oakandhour.com | oui | 38 sur 60 | Vend peu. Leur n° 1 est une table basse carrée sans plateau relevable. |
| fenloform.com | oui | absente du top 60 | Ses 524 avis ne suivent pas les ventes : à prendre avec prudence. |
| ohwill.com, englishelm.com | oui | absente du top 60 et du top 36 | Boutiques généralistes, la table est un produit parmi d'autres. |
| mhstar.co.uk, heze.co.uk, gardensanctuary.co.uk | oui | absente du top 48 à 60 | Idem. Chez Heze, ce sont les tables à rallonge rondes qui vendent. |
| transformertable.com | non (tri ignoré) | inconnu | Les tables à manger extensibles dominent leur catalogue. |
| lupuk, hulalahome, arrtle, polyandbark, yimbly | non lisible | inconnu | Hors Shopify ou tri bloqué. |

Limite : c'est un rang, pas un volume, et la fenêtre de calcul de Shopify n'est pas publique.

**Le modèle qui fonctionne : Sikaic**, `https://www.sikaic.com/products/4-in-1-multi-function-lift-top-coffee-table-blue` (219,99 $). C'est aussi le mécanisme le plus proche du nôtre (plateau en deux parties qui se lève puis se déplie). Sa galerie, dans l'ordre :
1. Détouré sur fond blanc, plateau levé et déplié.
2. Table dépliée et dressée pour un repas (assiettes, verres, fleurs) dans un salon, avec en dessous la bande fermée → levée → dépliée.
3. Infographie des 4 usages : table basse, un côté levé, deux côtés levés, table à manger « for 4-8 People ».
4. Infographie du rangement (3 compartiments cachés, étagère, 2 portes coulissantes).
5. Dîner dressé, fenêtre enneigée.
6. Mode travail (ordinateur, petit plateau levé).
7. Fermée, coupe de fruits et fleurs.
8. Infographie matériaux (mécanisme métal, panneau P2, robustesse).
9. Dimensions.

Angle : « 4 in 1 », la table qui devient table à manger pour recevoir, et le désordre caché aux invités. Phrase de marque : « Make coming home the best part of your day. »

En Allemagne, en Italie et en Espagne (onglet Shopping, 2 requêtes par pays), le marché est tenu par les places de marché (Amazon, OTTO, Kaufland, ManoMano, Leroy Merlin) et par le haut de gamme italien (Ozzio, Altacom, 900 à 3 000 €). Le modèle exact de notre table y est vendu sous la marque MSFE (« 4 in 1 », 99,99 € sur Amazon.it et Amazon.es), et la marque fournisseur YITAHOME (« 4in1 Couchtisch ») sur Amazon.de. L'angle « 4 en 1 » est donc aussi celui des vendeurs européens. Pages brutes : `raw/concurrents-table-relevable-2026-10-21/de-it-es/`.

## Ce qui revient

**L'angle commun :** une table qui change de rôle dans la journée (café, travail, repas) sans quitter le canapé, avec le désordre caché dans le coffre. Neuf boutiques US sur douze ouvrent sur un ordinateur portable ou une tasse de café.

**Les puces récurrentes :**
- mécanisme doux et silencieux, comparé au « bruit » des autres ;
- coffre caché, salon rangé, « ce que les invités ne voient pas » ;
- utilisation depuis le canapé : manger, grignoter, travailler, regarder une série ;
- charge maximale chiffrée (plateau fermé, plateau levé) ;
- montage chronométré ;
- surface qui se nettoie, résiste à l'eau et aux rayures ;
- coins arrondis, stabilité.

**L'émotion dans les photos : faible presque partout.** Salons de catalogue en plein jour, souvent des rendus 3D, personne dedans. Les seules galeries qui touchent mettent en scène un moment : des gens réunis (Transformer Table), le soir à la lampe (Ohwill), une table dressée pour un repas (Sikaic, Ozzio).

## Le trou du marché

**Personne, en dessous de 2 000 £, ne montre un repas en train d'être pris sur le plateau levé devant le canapé, le soir.** Sikaic et Arrtle dressent bien la table, mais en plein jour, sans personne et sans lampe allumée. C'est pourtant ce que racontent les acheteurs. Les phrases les plus fortes du marché viennent de leurs avis, pas des boutiques :
- Hernest, un acheteur de New York : « After hunching over coffee tables to eat dinner and play games for the last seven years, I finally started looking for a convertible coffee table so I could actually enjoy meals at a proper table. »
- Sikaic : « I had no dinner table, have a small home… We come together for meals and game nights again! »
- Reddit r/HomeDecorating : « I eat most of my dinners in the living room… Go for the lift-top. »

C'est le persona Estrora mot pour mot (voir `Niches/luminaires/Mining verbatims — table basse relevable (2026-10-18).md`). Seul le haut de gamme italien (Ozzio, 2 760 £) ose le repas en image.

## Ce qu'on peut en tirer pour Estrora

**Le carrousel :**
- Image 1 : le repas à deux sur le plateau levé et déplié, devant le canapé, le soir, à la lumière d'une lampe. C'est le trou du marché. Deux règles de Raji à trancher avant : la nourriture sur le meuble se fait seulement sur sa demande, et la lumière doit être la même sur les 10 images (`Recette carrousel produit`, mémoire « Règles fixes carrousel »).
- Garder les images de preuve actuelles (dimensions, coffre, matière, tiroir) : tout le marché en a, le client les attend.
- Procédés qui marchent, à adapter avec notre table : la bande fermée → levée → dressée (Sikaic), la même scène le jour puis le soir (Ohwill), une main d'homme qui lève le plateau déjà garni (Transformer Table), le coffre ouvert avec de vrais objets de maison (Hulala). La vidéo de transformation en position 2 fait déjà le travail de l'animation Hernest.

**La fiche :**
- Les puces « silencieux », « charge maximale » et « montage en X minutes » ne s'ajoutent que si la fiche fournisseur Temu les donne.
- La puce de dimensions affiche encore l'ancienne table.
- Un délai découpé honnêtement (« la plupart en X jours, certains jusqu'à Y ») rassure, comme chez Oak & Hour et Arrtle.

**Refusé, gate HALAL :**
- comptes à rebours dont la date est déjà passée (Transformer Table, Arrtle) ;
- « 34 personnes l'ont dans leur panier » ;
- « S***e recently purchased » ;
- avis tous datés du même jour ;
- prix barrés permanents ;
- photos de couple ou de femme.

## Limites

- Ventes réelles inconnues. Les annonces Shopping prouvent la présence, pas la rentabilité.
- Une seule journée d'observation. US relevé depuis la France puis la Belgique avec une position simulée à New York.
- Quelques galeries incomplètes (Arrtle, Poly & Bark), décrites à partir des captures de page.
- Allemagne, Italie et Espagne pas encore faits.
