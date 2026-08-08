---
type: template
title: Plan lancement — template (étape 9)
updated: 2026-07-07
tags: [ecom, template, lancement, marketing]
---

# 🚀 Plan lancement — `<niche>`

> Rempli par [[05_CERVEAU_META_ADS/marketing]] à l'étape 9 du [[📖 PLAYBOOK]], APRÈS le GO du [[00_CERVEAU_MERE/05_SHIP GATE]]. Copier dans `Niches/<niche>/Plan lancement.md`.
> Tout le plan dérive du [[02_CERVEAU_CREATION_ET_CONVERSION/BRIEF NICHE (template)]] rempli de la niche : canaux = champ « où il traîne », angles des créas = section Angle, promesses = jamais au-delà de ce que le produit tient ([[00_CERVEAU_MERE/04_Conformité HALAL]]).
> Règle : **le bloc 0 (tracking) se coche AVANT tout le reste.** Un euro dépensé sans mesure est un euro perdu.

```yaml
niche: 
store: 
date_live: 
budget_total_30j: 
statut: préparation | actif | bilan fait
```

---

## 0. Tracking — AVANT tout

Rien ne se lance tant que chaque case n'est pas cochée (skill : `marketing-skills:analytics-tracking`) :

- [ ] Pixel Meta installé et vérifié (événement test reçu)
- [ ] Pixel TikTok installé si canal retenu (idem)
- [ ] Événements e-commerce actifs : ViewContent, AddToCart, InitiateCheckout, Purchase — testés avec une commande test
- [ ] Convention UTM posée : `utm_source` / `utm_medium` / `utm_campaign=<niche>-launch` / `utm_content=<créa>` — toutes les URL sortantes taguées
- [ ] Requête `run-analytics-query` de référence exécutée à J0 (sessions, conversion, AOV — la baseline avant trafic) et résultat collé ici :

```
[baseline J0 — coller le résultat]
```

- [ ] Analytics Shopify vérifiés accessibles (`get-shop-info` → bon store)

## 1. Canaux retenus (1-2 max)

Pas de dispersion : 1-2 canaux, choisis par le champ **« où il traîne »** du BRIEF — pas par habitude.

| Canal | Justification (citer le champ du BRIEF) | Organique / paid | Rôle |
|---|---|---|---|
| | « où il traîne » : ... | | canal principal |
| | | | canal secondaire (optionnel) |

Canaux écartés + raison (1 ligne chacun — évite d'y revenir sans nouvelle donnée) :

## 2. Calendrier 30 jours

| Semaine | Organique | Paid | Email |
|---|---|---|---|
| S1 (J1-J7) | | lancement campagnes test (3-5 créas, budget test) | séquence bienvenue active dès J1 |
| S2 (J8-J14) | | lecture J+7 → couper les créas mortes, scaler ce qui tient les seuils (bloc 6) | panier abandonné vérifié en prod |
| S3 (J15-J21) | | itération : nouvelles créas sur l'angle gagnant | |
| S4 (J22-J30) | | stabilisation ou pivot (bloc 6) | annonce fin de promo (date RÉELLE, bloc 4) |

Remplir chaque cellule avec des actions concrètes (quoi, où, qui — Claude exécute, cf règle full-auto du [[📖 PLAYBOOK]]).

## 3. Créas

Skills : `marketing-skills:ad-creative` · `marketing-skills:social-content` · images `nanobanana`.

⚠️ Rappel halal sur CHAQUE créa : zéro visage d'homme visible, aucune femme dans le cadre, produit fidèle jamais déformé, zéro promesse fausse — [[00_CERVEAU_MERE/04_Conformité HALAL]].

| Créa | Angle du BRIEF utilisé | Format | Canal | Statut |
|---|---|---|---|---|
| C1 | angle principal : ... | image statique | | à produire |
| C2 | angle secondaire 1 : ... | vidéo courte | | à produire |
| C3 | douleur n°1 en hook | image statique | | à produire |
| C4 | | | | |
| C5 | | | | |

3-5 créas au lancement, chacune sur UN angle du BRIEF (jamais un angle improvisé). `utm_content` = identifiant de la créa.

## 4. Promo de lancement

Mécanisme d'urgence **réel uniquement** (GATE HALAL — un compteur bidon = NO-GO rétroactif) :

```yaml
code: LANCEMENT<XX>        # créé via create-discount à l'étape 6
remise: 
date_fin_REELLE:           # date ferme, annoncée, RESPECTÉE — le code meurt ce jour-là
mecanisme:                 # ex. -15 % premiers 30 jours du store — vrai et vérifiable
apres_promo:               # le prix remonte vraiment (sinon le prix barré devient un mensonge)
```

## 5. Emails

Skill : `marketing-skills:email-sequence`. Les textes vivent dans `Niches/<niche>/Copy.md` (étape 5) — ici on ne réécrit pas, on référence et on active :

| Séquence | Emails | Déclencheur | Source texte | Actif |
|---|---|---|---|---|
| Bienvenue | 3 (J0 merci+code, J2 histoire/angle, J5 preuve+garantie) | inscription newsletter/popup | Copy.md § emails | ⬜ |
| Panier abandonné | 2 (H+1 rappel simple, H+24 rappel + garantie) | checkout abandonné | Copy.md § emails | ⬜ |
| Post-achat | 2 (confirmation transparente sur-commande + délai, suivi expédition) | Purchase | Copy.md § emails | ⬜ |

Rappel : email post-achat = transparence délai ≤ 30 j (halal + droit conso EU).

## 6. Budget & seuils de décision

| Canal | Budget 30 j | Répartition S1/S2/S3/S4 |
|---|---|---|
| | | test-lourd S1, scale S2-S4 si seuils tenus |
| **Total** | = budget_total_30j | |

**Seuils posés AVANT le lancement** (on décide à froid, on exécute à chaud) :

```yaml
cac_max:            # € — au-delà, la créa/campagne est coupée
roas_min:           # ex. 2,0 — en dessous à J+14, pivot d'angle
regles:
  continuer:  ROAS ≥ roas_min ET CAC ≤ cac_max → scaler +20-30 %/semaine
  pivoter:    conversion store OK mais créas chères → nouvel angle (angles secondaires du BRIEF)
  couper:     J+14, ROAS < 1 malgré 2 itérations de créas → stop paid, bilan anticipé, DASHBOARD à jour
```

## 7. KPI cibles

| KPI | J+7 | J+30 | Réel J+7 | Réel J+30 |
|---|---|---|---|---|
| Sessions | | | | |
| Taux de conversion % | | | | |
| AOV € | | | | |
| CAC € | | | | |
| ROAS | | | | |

Cibles réalistes pour un store neuf (pas de chiffres décoratifs) ; mesure via `run-analytics-query` + gestionnaires de pub.

## 8. Feedback loop (étape 10)

- **Date du bilan J+7 :** `____` · **Date du bilan J+30 :** `____` (les fixer maintenant, au calendrier)
- Ce qui part au wiki (mode INTELLIGENCE, export → `raw/` → ingest) :
  - angle/créa gagnant vs perdants (avec chiffres datés)
  - offre : la promo a-t-elle converti ? le prix a-t-il tenu ?
  - patterns CRO observés (pages qui fuient, objections revenues en SAV)
  - verdict canal : le champ « où il traîne » du BRIEF était-il juste ?
- MAJ [[🗂️ DASHBOARD]] (statut `feedback`) + [[📜 Journal sessions]].
- Objectif : le store N+1 part plus intelligent que le store N.
