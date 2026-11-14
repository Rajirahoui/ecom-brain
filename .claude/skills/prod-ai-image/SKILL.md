---
name: prod-ai-image
description: Écrire des prompts d'image IA qui rendent juste du premier coup — pour les statics publicitaires (les 7 blocs : instruction de référence, modificateur de marque, mise en page par zones, copy exacte entre guillemets, direction photo/rendu, indices de réalisme natifs, ratio + ambiance) et pour les assets/retouches (méthode 4-D, routage des modèles, retouche minimale avec liste PRESERVE, règles anti-échec). Couvre le packshot « placé, jamais décrit », le rendu du texte, les faux UI, les natifs ultra-organiques, la cohérence de personnage, et les garde-fous (aucune personne réelle, aucune marque tierce, aucun faux avant/après). À utiliser avant toute génération d'image (Higgsfield, Nano Banana, GPT Image, Seedream, Soul) ou pour corriger un rendu raté. Triggers : "prompt image", "génère une image", "Nano Banana", "GPT Image", "Higgsfield", "Seedream", "packshot", "visuel IA", "retouche IA", "le rendu est raté".
---


# Prompts d'image IA — complets, autonomes, sans échec silencieux

Chaque prompt doit être **complet à lui seul** : aucune référence à un autre prompt, aucun crochet non rempli. Il doit pouvoir être collé dans l'outil avec les images jointes et donner une ad prête à diffuser sans retouche.

> Catalogue de modèles à la date des sources : vérifier les modèles disponibles et leurs paramètres dans l'outil (ex. exploration/recommandation de modèles du connecteur) avant de router.

## Mode A — Statics publicitaires : les 7 blocs (dans cet ordre) `[S-STA]`

1. **Instruction de référence** (comment utiliser les images jointes)
   - Formats de marque complets : « Utilise les images jointes comme référence de marque. Reproduis exactement le design produit, les couleurs et le style typographique. »
   - Natifs/UGC : « Images jointes = référence de couleur et de packaging UNIQUEMENT. Aucune mise en page publicitaire ni finition pro. Ceci doit ressembler à la photo d'une vraie personne. »
   - Curiosité sans produit : « Images jointes = référence de ton visuel UNIQUEMENT. N'inclure aucun produit, logo ni marque. »
   - **Recréation d'un template** : « Image 1 = référence de mise en page : reproduis composition, zones, hiérarchie, traitement typographique, proportions et dispositif d'offre. Ne reproduis ni son produit, ni son logo, ni ses couleurs, ni aucun de ses mots. Image 2 = le vrai produit de la marque. »
2. **Modificateur de marque** : le paragraphe de 50-75 mots du `brand-dna` (couleurs hex, typo, direction photo, ambiance). **Jamais sur les formats natifs/UGC** (la finition casse le réalisme).
3. **Mise en page par zones** avec proportions explicites (« tiers supérieur : … », « 55 % gauche : … », « 20 % inférieurs : … »), positions, rapports de taille (« surdimensionné », « au moins 35 % de la hauteur »), ce qui chevauche quoi.
4. **Copy exacte entre guillemets**, verbatim, + traitement par élément (graisse, casse, couleur, emphase : « le mot TUEUR sur un surlignage rouge »). Moins d'éléments de texte = meilleur rendu ; au-delà de 6, scinder en deux variantes.
5. **Direction photo / rendu** : designé → objectif et lumière (« 50 mm f/2.8, légèrement en plongée, lumière studio douce ») ; illustration → style nommé précisément. Le style suit le ton du concept : jamais de finition studio sur un natif, jamais de grain téléphone sur un hero premium.
6. **Indices de réalisme** (natifs/UGC uniquement — c'est ce qui fait passer le one-shot) : *appareil* (« photo iPhone, léger grain de capteur, vignettage discret ») · *composition* (« légèrement décentré, bord du produit coupé, trouvé plutôt que composé ») · *écriture* (« lettrage au feutre irrégulier, minuscules, un mot plus appuyé, pas centré ») · *objets* (« post-it de travers, pli horizontal, coin qui rebique, scotch froissé ») · *environnement* (« arrière-plan naturellement flou avec [détails réels], lumière de fenêtre chaude ») · *anti-marque* (« aucun logo en surimpression ; l'identité passe uniquement par le packaging visible »).
7. **Ratio + ambiance** : 2-4 adjectifs d'ambiance ; ratio **4:5** pour tout static (master — conflit C13), passé **en paramètre** de l'outil ; le mentionner en mots de cadrage (« cadre vertical 4:5 ») est toléré quand le pipeline l'a validé, jamais de syntaxe de paramètre (« --ar ») dans la prose (conflit C28).

**Exemple d'assemblage (structure seulement)** : « Utilise les images jointes comme référence de marque. Reproduis exactement le design produit, les couleurs et le style typographique. [MODIFICATEUR]. Crée : une ad statique sur fond crème chaud. Tiers supérieur : grand titre sans-serif gras brun espresso : "[titre verbatim]". Dessous, plus petit : "[sous-titre]". Moitié inférieure : le produit sur un plan de salle de bain en chêne clair, serviettes blanches pliées, 50 mm f/2.8, légère plongée, lumière de fenêtre douce. Petite rangée d'étoiles au-dessus du sous-titre (seulement si la note est réelle). Logo en bas à droite (seulement si le template en a un). Net, calme, crédible. Cadre vertical 4:5. »

### Le packshot : placé, jamais décrit (conflit C12)
Quand un packshot est joint : **ne pas décrire** le packaging en mots ni en hex, **pas de ligne de mise en scène** (« quatre sachets en éventail sur un socle »). Bloc unique : « Image 2 est la vraie photo du produit : [ce qu'elle montre]. Place-la dans la zone produit exactement comme photographiée. Ne la redessine pas, ne la simplifie pas, ne l'étire pas, ne l'ouvre pas, ne la remets pas en scène. [Tailles relatives]. Chaque ligne imprimée sur le packaging apparaît comme sur la photo : [liste]. Si la mise en page montre plusieurs produits, répète cette même photo à taille égale. Si elle ne montre aucun produit, n'en ajoute pas. » Sans packshot : description physique issue du `brand-dna`. **Le contrôle qualité se fait contre le fichier packshot**, jamais contre une description.

### Rendu du texte
- Titre < 10 mots : fiable ; blocs longs (manifeste, notes manuscrites) : « en lignes courtes avec retours à la ligne, PAS en paragraphes ».
- Écrire exactement nombres, devises, ponctuation.
- Faux UI (avis, posts, notes, messagerie) : décrire précisément l'habillage (avatar, badge vérifié, horodatage, compteur, barre d'état) — c'est ce qui rend crédible ; **citations réelles uniquement**.
- Manuscrit : ligne par ligne, avec « retour à la ligne » entre les lignes.

### Contrôles de congruence dans le prompt
Casting = persona (âge, morphologie, décor, tenue) · scène = promesse (titre sur l'étirement → quelqu'un qui étire) · lumière/ambiance = émotion (soulagement ≠ ombres dramatiques) · rien qui contredise la famille de format (pas de bouton CTA sur un natif de curiosité ; pas de grain sur un hero premium).

### Variantes
2-3 variantes par concept, **une variable conceptuelle à la fois** propagée à ses surfaces (conflit C9) : variante copy (même mise en page, autre verbatim) ou variante visuelle (même titre, autre monde du persona). Nommage : `NN - slug-concept - 1`.

## Mode B — Assets et retouches : méthode 4-D `[S-FILM]`

1. **Déconstruire** : intention, sujet(s), contexte ; modèle cible ; contraintes (ratio, image unique vs planche, retouche vs génération) ; donné vs manquant.
2. **Diagnostiquer** : flous (angle, lumière, palette, nombre de sujets, cadrage) ; risque d'échec connu (dérive vers l'illustration, artefacts de texte/tatouage, fusion de personnages, prompt trop long).
3. **Développer** : technique selon le type (personnage, lieu, accessoire/produit, retouche) ; rôle clair (objectif, ambiance d'image) ; structure logique.
4. **Livrer** : le prompt d'abord, puis 1-3 lignes « ce qui a changé » ; tableau avant/après pour les cas complexes. Mode détaillé (2-3 questions max) si la demande est vague et l'enjeu élevé ; mode direct sinon.

### Routage (catalogue à vérifier)

| Tâche | Modèle type | Pourquoi |
|---|---|---|
| Personnages : planches de casting, portraits, UGC, cohérence | Modèle « personnage » à identité verrouillable (ex. Soul + identifiant de personnage) | Verrouille le même visage d'une génération à l'autre |
| Lieux, environnements, plans d'ensemble | Modèle « cinéma » (ex. Soul Cinema) | Texture et grain cinéma |
| Accessoires, objets type produit | Nano Banana Pro / GPT Image | Contexte produit réaliste + texte exact sur objet |
| Retouche d'une image finie | **Nano Banana Pro d'abord**, toujours (post-traitement de l'original) | Changement minimal, le reste préservé |
| Textures « IA » à ranimer (peau, tissu, surfaces) | Seedream (passe texture uniquement) | Jamais pour une retouche ponctuelle |
| Micro-retouche locale ultime ; changement d'angle d'un lieu | GPT Image (dernier recours) | « Sale » globalement, fort localement |

Une image qui doit être reconstruite n'est pas une retouche : la régénérer.

### Règles anti-échec (tous modèles)
1. **Prose naturelle**, pas d'empilement de mots-clés (« 4k, chef-d'œuvre » ne sert à rien) ; blocs en MAJUSCULES (CHANGE / PRESERVE EXACTLY) réservés aux prompts de **retouche**.
2. **Ne pas gonfler** : 80-150 mots précis battent 400 mots dispersés.
3. **Positif > négatif** en génération : décrire ce qu'on veut (« rue déserte » plutôt que « pas de gens ») ; les piles « pas cartoon, pas anime » injectent ces concepts. En retouche, la suppression explicite est valide si on dit ce qui comble (« supprime le lampadaire ; mur de briques continu derrière »). **Exception validée en recréation de template** : nommer précisément les éléments de l'image de référence qui ne doivent pas réapparaître (« les mots JUSQU'À n'apparaissent nulle part », « aucune boîte de l'image 1 ») — exclusion ciblée, pas pile de négations (conflit C29).
4. **Ratio et résolution = paramètres** de l'outil (voir bloc 7).
5. **Lumière et matériaux techniques** plutôt qu'ambiance vague (« une seule source en douche, ratio 2:1, décroissance douce » > « lumière cinématographique dramatique » ; « béton banché » > « béton »).
6. **Palette en pourcentages** (60/30/10) dérivée des consignes, du contexte ou des références — jamais inventée par-dessus.
7. **Cohérence de personnage = identifiant de personnage + ancres d'identité**, jamais la prose seule.
8. **Dérive illustration** (photoréaliste) : éviter « planche de référence », « pictural » ; dire « photographies de studio », « photogramme de film » ; renforcer les ancres photo (pellicule, objectif, matériaux réels).
9. **Texte, tatouages, personnes réelles** : texte exact entre guillemets + police/graisse/couleur ; tatouages concrets ; **jamais une personne réelle nommée** (traduire en traits descriptifs) ; **aucune marque ni propriété intellectuelle tierce** dans le prompt.
10. **Retouche : changement minimal, PRESERVE exhaustif** ; un changement à la fois ; si le résultat en fait trop : verrouiller plus, changer moins. Une image ne repasse jamais entière deux fois dans un modèle (la texture meurt) : modifier localement, recomposer avec des masques sur l'original.

## Garde-fous

- Aucun avant/après inventé ou embelli ; respecter les politiques santé/apparence de la plateforme (`REGLES-MAISON.md`).
- Aucune preuve visuelle fabriquée (avis, notes, presse, logos « vu dans »).
- Personnes générées : pas de mineurs ; pas de ressemblance avec une personne réelle ; filtres de contenu des outils (lingerie, maillots : prévoir mannequin de couture ou produit seul).
- Les mots, logos, produits et personnes d'une ad de référence ne sont jamais reproduits : on emprunte la mise en page, pas l'œuvre.

## Contrôle qualité d'un rendu

Comparer au packshot (proportions, lignes imprimées, couleurs), à la référence (zones, hiérarchie) et à la copy approuvée (chaque mot) ; défauts typiques : mots de la référence qui « fuient », texte brouillé, fantômes derrière les gros titres, produit simplifié ou restagé, éléments ajoutés sur des écrans/couvertures, nombre de produits modifié, couleur de fond qui dérive. Un défaut partagé par la plupart des rendus = défaut de prompt : corriger le prompt et **refaire le lot**, ne pas re-rendre au cas par cas.

## Dépendances

Requiert : `rech-brand-dna` (modificateur, packshot), `static-design` (concept, hiérarchie), `copy-hooks-headlines` (copy). Utilisé par : `static-acquisition-engine`, `static-offer-engine`, `copy-native-ads`, `prod-ai-video` (assets).
