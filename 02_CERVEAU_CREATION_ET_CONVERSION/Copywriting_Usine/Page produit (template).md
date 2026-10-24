---
type: template
title: Page produit — template (structure de référence)
updated: 2026-07-07
tags: [ecom, template, page-produit, copy, cro]
---

# 🛍️ Page produit — `<produit>`

> Structure de référence d'UNE page produit. Remplie par [[02_CERVEAU_CREATION_ET_CONVERSION/copy]] (textes, étape 5) + design (ordre des sections fixé au blueprint, étape 4). Une copie par produit dans `Niches/<niche>/`.
> Source unique du contenu : le [[02_CERVEAU_CREATION_ET_CONVERSION/BRIEF NICHE (template)|BRIEF NICHE]] rempli — vocabulaire du persona, angle, objections, preuve. Chaque bloc cite son champ BRIEF.
> Build : les champs de ce fichier alimentent `create-product` + theme sections (cf Recette build Shopify (MCP), Blueprint store (template) §3 et §8).

```yaml
produit: 
collection: 
statut: draft | validé copy | buildé
mots_cles_cibles:        # depuis BRIEF §6 SEO
  - principal: 
  - secondaires: []
```

---

## Above-the-fold

Tout visible sans scroll sur mobile (SHIP GATE CRO).

**H1** — formule : `[Produit] + [bénéfice n°1] + [mot-clé principal]` (≤ 70 caractères) :
> 

**Prix** : `XX,XX €` TTC
**Compare-at** : `—` *(uniquement si le prix barré est VRAI et justifiable — champ `prix_barre_justifie` du BRIEF §4. Sinon : aucun prix barré.)*

**Promesse hero** (1 phrase = l'angle du BRIEF §3, dans le vocabulaire du persona §1) :
> 

**CTA** (verbe d'action, couleur accent des tokens) :
> 

**Badges réassurance** (3 max, tous VRAIS) :
- ⬜ Paiement sécurisé (badges des moyens réellement activés)
- ⬜ Garantie : `…` (celle du BRIEF §4)
- ⬜ Livraison : `délai réel, ≤ 30 j` (jamais un délai embelli)

## Galerie

Visuels générés selon le plan images du blueprint (§7) — halal vérifié (zéro visage d'homme, aucune femme, produit fidèle).

| # | Visuel | Alt text (descriptif + mot-clé si naturel) |
|---|---|---|
| 1 | Packshot principal | |
| 2 | Contexte d'usage | |
| 3 | Détail matière/finition | |
| 4 | Échelle / dimensions | |
| 5+ | | |

## Bloc bénéfices (3-5)

Vocabulaire EXACT du persona (BRIEF §1 — jamais notre jargon). Chaque bénéfice ancré dans une caractéristique réelle : pas de preuve → pas de bénéfice.

> [!important] Règle Raji du 2026-08-28 — bullets ÉMOTIONNELS, jamais des specs
> Les bullets de la buy box sont **émotionnels, en structure problème → solution** (la douleur du persona → ce que le produit y change). **Interdit** d'y lister des caractéristiques sèches (« Hauteur 165 cm », « Ø 12 cm », « Charge 20 kg ») : les specs vivent dans l'accordéon Dimensions et le tableau dimensions — jamais dans les bullets. Un bullet qui commence par un chiffre est presque toujours une spec déguisée. Prérequis : persona §1 + angle §3 du BRIEF écrits — ces bullets ne s'écrivent pas avant.
>
> **Méthode des trois pourquoi (Raji, 2026-10-24).** Pour chaque bullet, demander « pourquoi ? » trois fois et écrire la réponse au troisième : c'est là qu'est l'émotion. Exemple, une peluche singe : longs bras → pourquoi ? il fait un câlin autour du cou → pourquoi ? l'enfant se sent tenu → pourquoi ? le parent voit son cadeau devenir le refuge de son enfant. Le bullet parle au parent qui offre et montre la scène qu'il va vivre. Une ligne sur mobile (38 caractères chez Calinuage).

| Bénéfice (mots du persona) | Caractéristique preuve (réelle, vérifiée fournisseur) | Champ BRIEF |
|---|---|---|
| | | désirs / douleur n° |
| | | |
| | | |

## Bloc preuve (RÉELLE, disponible à J0)

Store neuf = pas d'avis. Interdit d'en inventer (04_Conformité HALAL §3). On compense :

- **Garantie** (texte exact, conditions honnêtes) :
- **Démonstration honnête** (visuel/vidéo du produit réel, gros plan matière) :
- **Transparence** (sur-commande/dropshipping annoncé, délai réel, qui nous sommes) :
- *(Plus tard : avis réels via l'app d'avis quand ils existent — jamais avant.)*

Champ BRIEF : preuve.j0.

## Traitement des objections

Reprendre la table objections du BRIEF §1 — chaque objection a sa réponse SUR la page (SHIP GATE CRO).

| Objection (BRIEF §1) | Section/texte qui répond | Où sur la page |
|---|---|---|
| | | (badge / bénéfice / FAQ / garantie / description) |
| | | |
| | | |

## Description longue

Structure scannable (paragraphes courts, sous-titres, listes) — specs 100 % réelles (HALAL §2) :

1. **Accroche** — reformule la douleur n°1 (BRIEF §1) dans ses mots :
2. **Le mécanisme** — pourquoi ce produit règle le problème (angle §3) :
3. **Specs réelles** — matière, dimensions, poids, origine (mesures fournisseur vérifiées) :
   | Spec | Valeur |
   |---|---|
   | | |
4. **Ce qu'il n'est pas** — cadrer honnêtement (pas de promesse non tenue) :
5. **Livraison & retours** — délai réel ≤ 30 j, sur-commande annoncé, rétractation 14 j :

## FAQ produit

4-8 questions : objections restantes + requêtes longue traîne du BRIEF §6 (chaque Q = une vraie requête ou une vraie objection).

| Question | Réponse (vraie, concise) | Source (BRIEF objection / mot-clé) |
|---|---|---|
| | | |
| | | |

## Cross-sell

| Produit lié | Lien logique (bundle BRIEF §4 / usage complémentaire) |
|---|---|
| | |

Règle CRO : cross-sell en bas de page uniquement — rien ne détourne du CTA principal.

## SEO

- **Title** (≤ 60 car., mot-clé principal au début) :
- **Meta description** (≤ 155 car., bénéfice + CTA) :
- **URL handle** (kebab-case, mot-clé) :
- **Schema Product** (JSON-LD) à valider avant SHIP GATE :
  - [ ] name, description, image, sku
  - [ ] offers : prix, devise EUR, availability réelle
  - [ ] PAS de aggregateRating/review tant qu'il n'existe aucun avis réel (schema mensonger = HALAL §3 + pénalité Google)
- **Maillage** : lien vers la collection parente + 1-2 pages contenu si existantes.

Validation finale à l'étape 7 (passe SEO) puis 05_SHIP GATE §3.

## ☪️ Checklist HALAL du produit

Extrait de 04_Conformité HALAL — à cocher AVANT le build (étape 6). Un item rate → le produit ne se crée pas.

- [ ] Produit licite, pas de contrefaçon ni marque copiée
- [ ] Description 100 % vraie : matière, origine, dimensions, poids = mesures fournisseur vérifiées
- [ ] Aucune promesse sur ce que le produit ne fait pas
- [ ] Zéro avis/témoignage/chiffre inventé sur la page (texte, badges, schema)
- [ ] Zéro fausse urgence/rareté (compare-at vrai, pas de compteur bidon, stock affiché = stock vrai)
- [ ] Images : zéro visage d'homme visible · aucune femme dans le cadre · produit fidèle jamais déformé
- [ ] Délai affiché ≤ 30 j ET tenable, visible avant l'achat
- [ ] Transparence sur-commande/dropshipping présente sur la page
- [ ] Fournisseur fiable identifié, paiement intégral à la commande

---

Page validée (copy + halal) → statut `buildé` après `create-product` en DRAFT → suivi dans 🗂️ DASHBOARD.
