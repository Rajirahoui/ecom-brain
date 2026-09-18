---
date: 2026-09-15
theme_live: 200017871231
pages_lues: 58
harnais: verif_gmc_theme --live 0 échec · verif_gmc 15/15
statut: 16 contradictions corrigées le 15/09 (coherence_site.py, 39 écritures, sauvegarde backup-coherence-2026-09-15) · reste la meta description du shop, hors API
---

# Audit de cohérence du site servi (2026-09-15)

Lecture humaine des 58 pages publiques du thème live (sitemap 51 URL + 6 policies + panier), téléchargées par `build-theme/audit_coherence.py --telecharger live`. Les deux harnais sont verts ; ce relevé liste ce qu'ils ne voient pas. Rien n'a été corrigé.

## Ce qui est cohérent partout

- Entité, SIREN, SIRET, adresse, téléphone, mail, horaires 9 h-18 h, TVA 293 B : identiques sur contact, coordonnées, mentions, CGV, CGU, confidentialité, suivi, footer.
- Délais 1-3 / 3-17 / 4-20 j ouvrés, cutoff 12 h, France métropolitaine seule, livraison offerte sans minimum : Livraison = policy expédition, et CGV, CGU, FAQ, 19 fiches renvoient à la page Livraison sans reciter un autre chiffre.
- Retours : 14 j légaux étendus à 30 j, retour gratuit sans condition, remboursement 14 j : page Retours = policy remboursement = CGV art. 10 = FAQ = fiches.
- Pages et policies jumelles : seuls les titres diffèrent (CGV = terms-of-service, Confidentialité = privacy-policy, Mentions = legal-notice, Retours = refund-policy, Livraison = shipping-policy + bloc suivi).
- Compteurs du menu (6 arbres, 4 griffoirs, 3 parcours, 4 pièces) = catalogue. Lots de poteaux « par 2 à 27,90 € / par 4 à 49,90 € » = variantes réelles.
- Aucune promesse d'offert, aucun code, aucune remise, remises Shopify EXPIRED.

## Contradictions relevées

### A. Reprise 30 jours « s'il ne l'adopte pas » contre « état neuf »
- 19 fiches : « Il ne l'adopte pas ? On le reprend, port compris. Trente jours pour qu'il choisisse l'arbre. » FAQ : « trente jours pour nous le renvoyer, satisfait ou remboursé ».
- Retours, policy, CGV art. 10 : « à l'état neuf, en état d'être remis sur le marché », « Les Produits endommagés, salis ou incomplets ne sont pas repris ».
- Un arbre essayé trois semaines par un chat n'est pas neuf. La promesse commerciale et la condition légale ne décrivent pas le même retour. Décision Raji : soit la reprise accepte un produit utilisé (retirer « état neuf » et « salis » des trois textes légaux), soit la fiche cesse de promettre l'essai.

### B. Cotes, poids, matière « sur chaque fiche » : faux sur 4 arbres
- Promesses : accueil « chaque dimension est publiée au centimètre », « la matière et la fixation sont dites en clair sur chaque fiche » ; FAQ « la base et le poids sont écrits sur chaque fiche », « Chaque fiche donne la hauteur et l'empreinte au sol » ; histoire « Les cotes en clair sur chaque fiche » ; blog Gifi « le poids et la matière publiés sur chaque fiche. Aucune de nos pages ne cache le poids » ; blog Fabriquer « publient leurs cotes, leur poids de colis et leur mode de fixation ».
- Réalité : 170 « Le fabricant publie la hauteur et rien d'autre » (0 poids, 0 empreinte, 0 matière de structure) ; nid « ni la hauteur, ni l'emprise au sol, ni les cotes du nid » ; sol-plafond « ni l'empreinte au sol, ni la charge » ; compact sans poids ni matière de structure. Seuls 184 et Massif portent un poids ; seul le Massif porte un poids de colis.
- Reco : reformuler les promesses globales en « chaque cote affichée porte sa source » (ce qui est vrai) et retirer « le poids », « chaque dimension », « chaque fiche donne la hauteur et l'empreinte ».

### C. « En bois » et « pas dans l'aggloméré » contre la 184 en panneau de particules
- Accueil « DU BOIS, PAS DU CARTON », « Des arbres à chat en bois » ; collection H1 « Nos arbres à chat en bois » ; 19 fiches « nos arbres à chat en bois, 6 références » ; Massif « le poteau vissé dans l'aggloméré prend du jeu… Ici la vis tient dans le bois » ; blog Fabriquer « jamais de l'aggloméré ».
- 184 : « Structure en panneau de particules… pas en bois massif ». Le site vend donc un aggloméré tout en le désignant comme ce qui casse. Pas un mensonge (la 184 le dit), une contradiction de positionnement. Décision Raji : renommer la collection « Arbres à chat » et le bloc 184 « arbres à chat, 6 références », ou sortir la 184.

### D. Le délai « dans votre mail de commande » (19 fiches)
- Fiches : « s'affiche sur la page Livraison et dans votre mail de commande ». Livraison : « confirmé par e-mail au moment de l'expédition ». Le mail de confirmation de commande Shopify ne contient pas le délai sauf si le gabarit a été modifié (Paramètres → Notifications, hors API). À vérifier par Raji ; sinon remplacer par « dans votre mail d'expédition ».

### E. Massif : « délais publiés sur la page Livraison et sur cette fiche »
- La fiche ne porte aucun délai. Variante non listée de l'ancienne promesse « sur la fiche ». Retirer « et sur cette fiche » dans `ch-fiche.liquid`.

### F. Guide des 7 jours « qu'on envoie avec chaque commande »
- Page guide : « la méthode qu'on envoie avec chaque commande ». Aucune automatisation d'envoi connue. Variante de « guide dans le carton ». Remplacer par « à lire en ligne » (formule déjà utilisée sur la 184).

### G. Poteaux de rechange : pour tous les arbres ou pour le Massif seul ?
- 4 fiches poteau : « prévu pour Le Massif, où la compatibilité est établie », « Il va sur n'importe quel arbre ? Non ». Griffoir vertical : « Notre poteau de rechange est prévu pour les arbres ». Accueil, collection, FAQ, histoire : « le sisal se remplace, l'arbre reste » sans restriction, alors que les 184, 170, compact, nid, sol-plafond n'annoncent aucun poteau remplaçable.
- Reco : « prévu pour Le Massif » sur le griffoir vertical, et « sur Le Massif » dans les 4 phrases génériques.

### H. Deux chats ou trois
- Titre et meta de Notre histoire : « trois chats ». Corps : Vladimir et Simba, « Deux chats sous le même toit ». Bandeau du header : « J'ai deux chats ». Guide : « Écrit à partir de deux chats ». Corriger le titre et la meta.

### I. Textes légaux entre eux
- ~~Hébergeur~~ : corrigé le 15/09, 151 O'Connor partout (décision Raji).
- ~~Juridiction~~ : corrigé le 15/09, droit français et tribunaux de droit commun sur mentions, policy legal-notice et CGU (décision Raji).
- CGV art. 2 liste « Griffoirs et pièces de rechange, Arbres muraux » : manquent Arbres à chat et Accessoires.
- CGV art. 4 « en écrivant par courrier à l'adresse du Vendeur mentionnée ci-dessus » : aucune adresse postale dans l'article. Ajouter 178 Chemin des Postes.
- Remboursement : CGV « 14 j à compter de la notification » ; Retours « une fois l'article reçu et inspecté, 14 j au plus ». Aligner (le report jusqu'à réception est légal, l'écrire dans les deux).
- CGU Livraison « numéro de suivi au plus tard 3 jours ouvrés après votre commande » : faux pour une commande passée après 12 h (4 j ouvrés). Écrire « au plus tard 3 jours ouvrés après le début de la préparation » ou « 4 jours ouvrés ».
- Retours et FAQ : titre et meta « sous quatorze jours » alors que tout le site dit 30 jours. Titre reco : « Retours et rétractation : 30 jours satisfait ou remboursé ».
- Mentions 9.1 : icônes « Twitter, Facebook, LinkedIn et Google Plus » et « application mobile » qui n'existent pas ; 7.4 « filiales » ; « Données Personnelles de Santé ». Résidus de gabarit.

### J. Mineur
- `/collections/frontpage` (dans le sitemap) : rendu Horizon brut, « Page d'accueil », filtres « En stock / En rupture de stock », prix « €59,00 ». Retirer du sitemap (noindex) ou supprimer la collection.
- Feuille, planche, hamac : « le guide explique comment repérer avant de percer ». Seuls les deux parcours ont une section « Avant de percer ». Pointer vers elle ou retirer.
- FAQ « Les griffoirs et parcours muraux se fixent au mur avec des chevilles » : la souris se pend à un crochet. Ajouter « sauf la souris ».
- Livraison « selon le pays d'expédition » alors qu'un seul pays est servi.
- Blog m² « Nos arbres muraux se composent élément par élément » : trois références fixes, pas de composition.

## Exécution (15/09)

- Hébergeur et juridiction : écrits (`coherence_legal.py`).
- Les 16 contradictions : décisions prises (A fiches sans essai, C renommer sans viser la 184, D mail de commande gardé), script `build-theme/coherence_site.py` écrit le 15/09 : 38 écritures puis le H1 de la collection (métachamp `custom.h1`). Contrôle sur les 58 pages re-téléchargées : aucune ancienne phrase servie, harnais 0 échec et 15/15. Reste hors API : la meta description du shop (Boutique en ligne → Préférences → « Description ») porte encore « Cotes du fabricant publiées. », reprise sur l'accueil, les policies et le panier ; à remplacer par « Chaque cote affichée porte sa source. ». Le script est idempotent, relance :

```
cd "Niches/arbre-a-chat/build-theme" && set -a && source ~/.shopify-ecombrain.env && set +a && python3 coherence_site.py --ecrire && python3 verif_gmc_theme.py --live
```

## Vitesse mobile (15/09, suite à la question de Raji)

Diagnostic dans la mémoire `psi-simule-penalise-le-theme-en-ligne` : le score PSI mobile est un artefact de simulation (scripts Shopify, pixels, Clarity rejoués ×4 avant le LCP) ; en bridage réel le live fait 99 (accueil) et 98 (Massif). Seul vrai poids mobile : la fiche Massif codée en dur, 34 images sans taille ni lazy. `build-theme/perf_images_massif.py` (15/09, idempotent, sauvegarde `backup-perf-massif-2026-09-15/`) : `&width=1000` sur 31 images, `loading="lazy" decoding="async"` sur 18. Résultat mobile : images 1 941 → 1 176 Ko, page 3 211 → 2 569 Ko, CLS 0,957 → 0, PSI simulé 40 → 66, bridage réel 98 (LCP 1,8 s). Reste : le rail mobile (7 visuels de 90 à 150 Ko) que Chrome précharge même en lazy, et les PNG de cotes qui ne passent pas en webp par URL.

## Ordre proposé
1. A et C : décisions Raji, elles touchent l'offre.
2. B, D, E, F, G, H : copy, un script de substitution ciblée sur le thème GMC (jamais de push de section complète, `garde_gmc.py`).
3. I : `remplir_entite.py` et `shopPolicyUpdate` pour les policies, page CGU à la main.
4. Après chaque correction : chaîne fautive dans `INTERDITS_SITE` de `verif_gmc_theme.py`, puis `--live`.
