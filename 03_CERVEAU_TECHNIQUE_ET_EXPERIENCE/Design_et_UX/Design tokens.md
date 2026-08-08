---
type: ressource
title: Design tokens (système) — instanciation par niche
updated: 2026-07-07
tags: [ecom, design, tokens, brand]
---

# 🎨 Design tokens (système)

> Le système de tokens réutilisable. [[03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/design]] l'**instancie** pour chaque niche à partir du champ `direction_art` du BRIEF NICHE ([[02_CERVEAU_CREATION_ET_CONVERSION/BRIEF NICHE (template)]], section 7) — le système lui-même ne change jamais.
> Résultat : une table de tokens dans le [[03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Blueprint store (template)]], appliquée au build (étape 6 du [[📖 PLAYBOOK]]), vérifiée au gate Brand du [[00_CERVEAU_MERE/05_SHIP GATE]].

---

## 1. Principe — 3 couches

| Couche | Contenu | Change par niche ? |
|---|---|---|
| **Primitives** | Palette brute (10-12 valeurs hex), échelle typo (modulaire), échelle spacing (base 4/8 px) | Valeurs oui, structure non |
| **Sémantiques** | `fond` · `surface` · `texte` · `texte-secondaire` · `accent` · `accent-texte` · `succès` · `erreur` · `bordure` | Mapping oui, noms non |
| **Composants** | Bouton (primaire/secondaire), carte produit, badge, input, lien | Dérivés des sémantiques uniquement |

Règles :
1. Un composant ne référence **jamais** une primitive directement — toujours un token sémantique. (Changer la niche = changer le mapping sémantique, tous les composants suivent.)
2. Une niche = **une** instanciation complète, figée dans le blueprint. Zéro valeur ad hoc ajoutée en cours de build.
3. Le système (noms, couches, règles) vit ici ; les valeurs vivent dans `Niches/<niche>/Blueprint store.md`.

## 2. Dérivation palette depuis le BRIEF

Méthode, dans l'ordre :

1. **Lire `direction_art`** du BRIEF : mood (3 adjectifs) + références visuelles + anti-références. Citer le champ dans le blueprint.
2. **Choisir l'accent** : la couleur d'accent = l'émotion d'achat de la niche (pas le goût de Raji, pas la couleur "tendance"). L'accent porte le CTA — il doit dire au persona "c'est pour moi, j'achète".
3. **Invoquer `ui-ux-pro-max:ui-ux-pro-max`** : piocher dans ses 161 palettes une palette compatible mood + accent, puis **valider** contrastes et cohérence avec le skill. Ne pas inventer une palette à main levée si une palette validée existe.
4. **Appliquer la règle 60-30-10** :
   - **60 %** — neutre (fond, surfaces) : blanc cassé, gris chaud/froid selon mood.
   - **30 %** — secondaire (headers, sections alternées, footer, illustrations).
   - **10 %** — accent : **RÉSERVÉ aux CTA et signaux d'achat** (bouton acheter, prix promo réelle, badge stock réel). Un accent qui décore partout ne signale plus rien.
5. **Vérifier contre les anti-références** du BRIEF : si la palette évoque ce qui "fait arnaque" pour ce persona → recommencer au point 2.
6. **Contraste WCAG AA minimum** : 4.5:1 pour tout texte (3:1 pour texte ≥ 24 px). Vérifier notamment `accent-texte` sur `accent` (le CTA est le pire récidiviste). Mesurer, pas estimer.

Sortie = table primitives + mapping sémantique dans le blueprint :

```yaml
primitives:
  neutre-100: "#..."   # fond
  neutre-200: "#..."   # surface (cartes)
  neutre-700: "#..."   # texte secondaire
  neutre-900: "#..."   # texte
  secondaire: "#..."
  accent: "#..."
  accent-contraste: "#..."   # texte sur accent, AA validé
  succes: "#..."
  erreur: "#..."
semantiques:
  fond: neutre-100
  surface: neutre-200
  texte: neutre-900
  accent: accent        # CTA uniquement
```

## 3. Typographie

1. **Pairing display + body** : piocher dans les 57 pairings de `ui-ux-pro-max:ui-ux-pro-max` selon le mood. Display = titres/hero (personnalité), body = tout le reste (lisibilité d'abord). **Deux fonts max** par store.
2. **Échelle modulaire** — ratio par défaut 1.25 (major third), base 16 px :

| Token | Calcul | ≈ px | Usage |
|---|---|---|---|
| `caption` | base ÷ 1.25 | 13 | mentions, labels |
| `body` | base | 16 | paragraphes — **minimum mobile absolu** |
| `h4` | ×1.25 | 20 | sous-sections |
| `h3` | ×1.25² | 25 | titres de section |
| `h2` | ×1.25³ | 31 | sections majeures |
| `h1` | ×1.25⁴ | 39 | hero (une seule par page — SHIP GATE SEO) |

3. Ratio ajustable par mood : premium/éditorial = 1.333 (plus de contraste), dense/utilitaire = 1.2. Le ratio choisi est noté dans le blueprint et ne change plus.
4. Line-height : 1.5 pour body, 1.1-1.2 pour les titres. Longueur de ligne cible 60-75 caractères.

## 4. Spacing & rythme

- **Échelle base 4/8 px** : `4 · 8 · 12 · 16 · 24 · 32 · 48 · 64 · 96`. Toute marge/padding vient de cette liste — un `13px` dans le thème = bug.
- **Respiration des sections** : padding vertical de section = 48-64 px mobile, 64-96 px desktop. Les sections se distinguent par l'espace et l'alternance `fond`/`surface`, pas par des séparateurs décoratifs.
- **Densité selon niche** (dérivée du mood du BRIEF) :

| Mood dominant | Densité | Réglage |
|---|---|---|
| Premium, calme, bien-être | Aéré | haut de l'échelle (64-96), peu d'éléments par écran |
| Tech, efficace, utilitaire | Moyen | milieu d'échelle (32-48), grilles nettes |
| Bonne affaire, énergique | Dense | bas d'échelle (24-32) — sans jamais coller les CTA |

## 5. Radius, ombres, style

Mapping mood → style (choisir via `ui-ux-pro-max:ui-ux-pro-max`, 50+ styles) :

| Mood | Radius | Ombres | Style global |
|---|---|---|---|
| Bien-être, doux, cocon | 12-16 px (soft) | diffuses, légères | arrondi, organique |
| Tech, précis, performance | 4-6 px (net) | fines ou aucune | carré, contrasté |
| Premium, minimal | 0-4 px | aucune, jeu de bordures | éditorial, très aéré |
| Ludique, accessible | 16-24 px (pilule CTA) | franches, colorées | claymorphism léger |

**Cohérence absolue : UN style par store.** Radius identique sur bouton, carte, input, badge, images. Une ombre = la même ombre partout. Mélanger soft et net dans un même store = NO-GO au gate Brand.

## 6. Images

- **Traitement uniforme** : même lumière, même type de fond, même ratio sur toutes les photos produit (1:1 pour les grilles produit, 4:5 ou 16:9 pour le hero — choisi une fois, tenu partout). Le gate Brand vérifie "photos cohérentes entre elles".
- **Poids (perf)** : produit ≤ 200 Ko, hero ≤ 400 Ko, dimensionnées à l'usage (pas de 4000 px pour une vignette), lazy-loading actif — alimente le gate Perf.
- **Règles halal** ([[00_CERVEAU_MERE/04_Conformité HALAL]], veto) : zéro visage d'homme visible · aucune femme dans le cadre · produit fidèle jamais déformé · génération nanobanana = partir du vrai produit, jamais inventer de caractéristiques visuelles.
- Alt text descriptif sur chaque image (SHIP GATE SEO).

## 7. Mapping Shopify

Où chaque token atterrit ([[03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Configuration_Shopify/Recette build Shopify (MCP)]] pour l'exécution) :

| Token | Cible Shopify |
|---|---|
| `fond` / `surface` / `texte` / `accent` | Theme settings → **Color schemes** |
| Pairing display/body | Theme settings → **Typography** (heading font / body font) |
| Échelle typo (tailles) | Theme settings (base size, heading scale) + réglages de section |
| Spacing sections | Réglages padding par section (valeurs de l'échelle uniquement) |
| Radius, ombres | Theme settings (corners, shadows) — global, jamais par section |
| Boutons | Theme settings → boutons ; le scheme accent porte le CTA |
| Ratio images | Réglages de section (grilles produit, hero) |

**Nommage des color schemes** (les schemes du thème = tokens sémantiques nommés) :
- `scheme-1` = **fond** (60 % — sections standard)
- `scheme-2` = **surface** (alternance, cartes, footer)
- `scheme-3` = **accent** (CTA, bannière promo réelle) — utilisé avec parcimonie
- Consigner la correspondance scheme ↔ token dans le blueprint : le build assigne les schemes par nom, pas au jugé.

## 8. Exemples d'instanciation (fictifs — illustration)

**Niche bien-être (bouillotte cervicale)** — mood : apaisant, chaleureux, fiable

| Token | Valeur |
|---|---|
| fond / surface | crème `#FAF6F0` / sable `#F0E8DC` |
| accent (CTA) | terracotta `#C4633E` (texte blanc, AA validé) |
| typo | display serif doux + body sans humaniste, ratio 1.25 |
| style | radius 16, ombres diffuses, aéré (64-96) |

**Niche accessoire tech (support laptop alu)** — mood : précis, efficace, sobre

| Token | Valeur |
|---|---|
| fond / surface | blanc `#FFFFFF` / gris froid `#F2F4F6` |
| accent (CTA) | bleu électrique `#1D4ED8` (texte blanc, AA validé) |
| typo | display + body = même sans-serif géométrique (2 graisses), ratio 1.2 |
| style | radius 4, sans ombres, densité moyenne (32-48) |

**Niche maison (linge de table lin)** — mood : naturel, éditorial, premium

| Token | Valeur |
|---|---|
| fond / surface | blanc cassé `#FBFAF7` / lin `#EDE9E1` |
| accent (CTA) | vert olive profond `#4A5B3E` (texte blanc, AA validé) |
| typo | display serif éditorial + body sans discret, ratio 1.333 |
| style | radius 0, bordures fines, très aéré (96), photos 4:5 |

## 9. Checklist cohérence (→ gate Brand du [[00_CERVEAU_MERE/05_SHIP GATE]])

À dérouler sur le store DRAFT avant le SHIP GATE :

- [ ] **Zéro couleur hors palette** : chaque hex du thème existe dans la table primitives du blueprint
- [ ] **Zéro font hors pairing** : deux fonts max, celles du blueprint, sur toutes les pages
- [ ] **Accent uniquement sur CTA et signaux d'achat** — aucun titre, icône ou fond décoratif en accent
- [ ] Contraste AA validé (4.5:1 texte, 3:1 grands textes), mesuré — y compris texte sur accent
- [ ] Toute marge/padding appartient à l'échelle spacing
- [ ] UN style (radius/ombres) identique sur bouton, carte, input, badge
- [ ] Images : ratio uniforme, traitement uniforme, poids dans les limites, règles halal respectées
- [ ] Color schemes Shopify nommés et mappés dans le blueprint (scheme ↔ token)
- [ ] Chaque choix de token cite le champ `direction_art` (ou l'anti-référence) du BRIEF qu'il applique

Un item rate → corriger avant de présenter le gate Brand.
