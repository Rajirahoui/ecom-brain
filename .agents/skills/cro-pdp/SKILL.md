---
name: cro-pdp
description: Auditer ou construire une page produit (PDP) qui convertit un trafic déjà réchauffé — les 5 questions fondatrices, la structure canonique (images à gauche, buy box à droite), les 7 éléments du buy box, les 6 images produit, les sections de support à choisir selon les objections réelles, les 6 principes de psychologie de conversion, les 8 erreurs qui tuent la conversion, l'ordre de correction en audit. À utiliser pour toute PDP recevant du trafic Product/Most Aware, du retargeting, de l'email ou la sortie d'une presell ; quand l'ajout au panier est faible malgré un bon scroll ; quand l'AOV stagne. Triggers : "PDP", "page produit", "buy box", "fiche produit", "audit PDP", "ajout au panier faible", "product page", "galerie produit".
---


# PDP — faire cliquer « Ajouter au panier »

> Le job unique d'une PDP : convaincre un acheteur incertain de cliquer « Ajouter au panier ». Le reste est du bruit `[S-LP]`.

## Quand l'utiliser / ne pas

**Utiliser** : trafic chaud, retargeting, email, sortie de presell ; PDP destination d'un funnel 2-pages ; ajout au panier faible avec bon scroll ; AOV qui stagne avec catalogue « bundlable ».
**Ne pas** : sur un hook court envoyé à un Unaware (le défaut est l'architecture, `cro-funnel-architecture`) ; blocage au panier/checkout (diagnostiquer le funnel d'abord) ; collection ou offer page (autres structures).

## Principes

- `[PRINCIPE]` Une PDP a **un** job : l'ajout au panier.
- `[PRINCIPE]` L'essentiel du pouvoir de conversion se joue **au premier écran** : images + buy box. Si le haut ne convainc pas, le bas ne sauve rien. (« 80 % » : `[PREUVE INSUFFISANTE]`.)
- `[PRINCIPE]` **Ne pas innover sur la structure** : images à gauche, buy box à droite. Le travail n'est pas de réinventer la roue, c'est de la faire tourner plus vite.
- `[PRINCIPE]` Plus l'acheteur doit réfléchir, plus la CVR baisse ; décision quasi inconsciente.
- `[PRINCIPE]` Les **images produit** sont le levier le plus sous-exploité.
- `[PRINCIPE]` Urgence **authentique** ; décision **réversible** (plus c'est facile d'annuler, plus c'est facile de commander).
- `[HEURISTIQUE dérivée d'un test réel]` Ce que les visiteurs vont chercher activement dans les menus déroulants mérite d'être remonté au premier écran — à vérifier en heatmap, pas à l'intuition `[S-LP]` `[PREUVE]` (un test A/B documenté : onglet le plus consulté ouvert par défaut → CVR nettement supérieure ; spécifique à une marque, le principe se généralise, pas l'onglet).

## Les 5 questions fondatrices (par écrit, avant toute construction)
1. **Qui je cible ?** (persona — `psy-persona-triggers`)
2. **Quel problème je résous ?** (angle — ce qui empêche de dormir, ce qu'il a déjà essayé, l'écart actuel/désiré)
3. **En quoi mon produit est la solution ?** (mécanisme, résultats spécifiques)
4. **Que lui faut-il savoir avant d'acheter ?** (bénéfices et caractéristiques)
5. **Quelles sont ses objections ?** (prix, scepticisme, comparaison, logistique)
Test de spécificité : « femmes 35-55 préoccupées par le vieillissement cutané » est exploitable ; « les gens qui veulent une meilleure peau » ne l'est pas.

## Structure canonique

```
Barre d'annonce
Navigation
[PREMIER ÉCRAN]  Images produit (gauche) | Buy box (droite)
[SECTIONS DE SUPPORT — seulement celles qui répondent à une question pré-achat réelle]
  1. Proposition unique & bénéfices clés
  2. Résultats & preuve sociale
  3. Détails / caractéristiques / ingrédients
  4. Mode d'emploi
  5. FAQ
  6. Garanties
  7. Avis clients
```

## Les 7 éléments du buy box (dans l'ordre)

| # | Élément | Rôle | Règle |
|---|---|---|---|
| 1 | **Étiquette de valeur / badge** | Amorce avant le titre | Court, spécifique, **vrai** (« Formulé par un [professionnel réel] », classement réel) |
| 2 | **Avis & preuve sociale** | Crédibilité immédiate | Note + nombre d'avis + citation (réels), cliquable vers les avis |
| 3 | **Titre** | Communiquer la valeur | Bénéfice ou citation client en dominant ; nom technique en secondaire (SEO) |
| 4 | **Abonnement & paliers de quantité** | Levier AOV et économie | Abonnement par défaut si consommable (présenté comme la meilleure affaire, jamais comme un engagement) ; 3-4 options max, économies affichées |
| 5 | **Promesses sous le prix** | Réduire l'anxiété | 3-4 lignes : durée, annulation, garantie, livraison |
| 6 | **Upsell intégré** | AOV au pic d'intention | 1 max au-dessus du bouton, réellement complémentaire ; cartes bundle en dessous ; seulement si la CVR est déjà saine `[HEURISTIQUE]` |
| 7 | **Menus déroulants** | Garder le buy box propre | Bénéfices, ingrédients, usage, objections, FAQ, livraison — le plus consulté ouvert par défaut |

## Les 6 images produit (framework)
`[S-LP]` Une galerie qui permet de comprendre l'offre **sans lire une ligne** : (1) hero sur fond propre · (2) produit en usage / mise en situation · (3) bénéfice démontré ou « money shot » · (4) détail / matière / ingrédients · (5) preuve (avis visuel réel, résultat réel autorisé) · (6) ce qu'on reçoit / échelle / comparaison. Pas que du fond blanc. (Production : `prod-ai-image` ; aucun résultat ou avant/après fabriqué.)

## Les 6 principes de psychologie de conversion
1. Clarté avant habileté · 2. Réduire la charge cognitive · 3. Preuve sociale à chaque étape · 4. Traiter les objections de façon proactive · 5. Urgence authentique · 6. Décision réversible.

## Les 8 erreurs qui tuent la conversion
1. Images génériques (fond blanc uniquement) · 2. Descriptions interminables · 3. Info importante enterrée (garantie au fond de la FAQ) · 4. Pas de test sur appareils réels · 5. Vitesse ignorée (> 3 s) · 6. Trop d'options · 7. Garantie faible ou générique (« satisfaction garantie » ne veut rien dire) · 8. Pas de collecte d'avis (relance automatisée 14-30 j après achat).

## Règles de décision

- **Ordre de correction en audit** : images → titre/étiquette de valeur → buy box → preuve sociale → sections de support (suit la concentration du pouvoir de conversion, pas la facilité).
- **Garantie à côté du prix**, jamais en pied de page ni dans la FAQ.
- **Avis** : viser 20+ ; garder les avis négatifs (un 4,6/5 nuancé est plus crédible qu'un 5/5 sur 11 avis).
- **Sections de support** : seulement celles qui répondent à une question pré-achat réelle ; mieux vaut moins que trop.
- **Leviers AOV** (bundles, paliers, abonnement) : contrôle de marge obligatoire (`strat-offer`, `perf-unit-economics`).
- **Vitesse** : viser ≤ 2 s (compression, chargement différé) ; tester iOS et Android réels jusqu'au paiement.

## Process

**Construction** : 5 questions → structure canonique → 6 images → 7 éléments du buy box → sections de support (objections réelles) → garanties visibles → vitesse → test complet sur mobiles réels.
**Audit** : données (CVR, ajout au panier, scroll, heatmap, enregistrements) → localiser le décrochage (avant l'écran, pendant le scroll, au buy box) → checklist buy box → 8 erreurs → chaque objection réelle a une réponse localisable → corrections priorisées (`perf-creative-testing`).

## Output

```
## Audit / Build PDP — [produit]
5 questions fondatrices : […]
Données de départ (audit) : CVR, ajout au panier, scroll, heatmap
Premier écran : images (6 types) […] ; buy box élément par élément […]
Sections de support retenues (objection servie) / écartées (raison)
Corrections priorisées : | # | Correction | Impact attendu | Effort | À tester ? |
```

## Checks

- [ ] 5 questions répondues avec spécificité ; structure canonique.
- [ ] 7 éléments du buy box présents ; titre = valeur ; garantie visible depuis le prix ; 3-4 options max.
- [ ] Avis réels (20+), négatifs conservés ; aucune urgence factice ; rien de fabriqué.
- [ ] ≤ 2 s ; flux complet testé sur iOS et Android.

## Exemples (neutres)

| Titre « nomenclature » | Titre « valeur » |
|---|---|
| « Masque argile vitamine C · 75 ml » | Citation client verbatim + étoiles (réelle) |
| « Filtre à eau sans fil » | « De l'eau filtrée dans chaque pièce (aucune installation) » |
Promesses sous le prix : « 30 jours d'utilisation, 1 dose par jour » · « Renouvellement mensuel, annulable à tout moment » · « Satisfait ou remboursé » · « Livraison offerte dès [seuil] ». Elles ne vendent pas : elles retirent l'anxiété.

## Dépendances

Requiert : `cro-funnel-architecture` (le trafic est-il bien prêt ?), `strat-angle-mechanism`, `rech-customer-language`, `strat-offer`, `prod-ai-image` (images). Alimente : `perf-creative-testing`. Reçoit le trafic de `cro-presell`.

## Limites

Seuils (20 avis, 3-4 options, upsell) = heuristiques de praticien. Ce skill ne couvre ni le panier ni le checkout ni le post-achat.
