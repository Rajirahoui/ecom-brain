# Constantes compte — Meta Ads

> Source unique des identifiants et réglages du compte. ⚠️ **Jamais de mot de passe, token ou moyen de paiement ici.**

## Identités
- Business Manager : _(à renseigner)_
- Compte publicitaire (ID) : _(à renseigner)_
- Page Facebook : _(à renseigner)_
- Compte Instagram : _(à renseigner)_
- Boutique cible : _(à renseigner — Shopify)_

## Tracking
- Pixel (ID) : _(à renseigner)_
- CAPI : _(non configuré / configuré — vérifié le … via événement test)_
- Domaine vérifié : _(oui/non)_

## Règles budgétaires (💸 GATE BUDGET)
- Budget test par défaut : _(à valider avec l'utilisateur — aucune dépense sans OK explicite)_
- CPA max / ROAS cible par produit : _(à calculer par produit, cf [[📖 PLAYBOOK Meta]] Étape 0)_

### Tildane — ardoise lumineuse (calcul du 2026-11-21, méthode vidéo 061)
Compte pub « Tildane Ad Account » 979626014755647 · portefeuille Tildane 2121995444960358 · pixel 1112450508168555.
Hypothèses : client en France (TVA 20 % incluse dans le prix affiché, régime assujetti normal) · coût produit **livraison comprise** donné par Raji : 1 ardoise 10,30 € · 2 ardoises **16,90 €** · 3 ardoises 21,70 € (**supposé**, non confirmé) · option 14 feutres (+4 € par ardoise au client) : **~1 € de coût** par ardoise (estimation de Raji) · frais Shopify Payments estimés 2 % + 0,25 € · TVA de la pub Meta neutre (n° TVA donné à Meta) · abonnement Shopify (fixe mensuel) hors calcul · aucune marge de sécurité remboursements.

| Pack | Prix TTC | Coût produit | Marge = **CPA max** | **ROAS de rentabilité** |
|---|---|---|---|---|
| 1 ardoise · 7 feutres | 39,90 € | 10,30 € | 21,90 € | **1,82** |
| 2 ardoises · 7 feutres | 70,90 € | 16,90 € | 40,52 € | **1,75** |
| 3 ardoises · 7 feutres | 97,90 € | 21,70 € | 57,68 € | **1,70** |
| 1 ardoise · 14 feutres | 43,90 € | 11,30 € | 24,16 € | **1,82** |
| 2 ardoises · 14 feutres | 78,90 € | 18,90 € | 45,02 € | **1,75** |
| 3 ardoises · 14 feutres | 109,90 € | 24,70 € | 64,44 € | **1,71** |
| Mix 60/30/10 % (7 feutres) | 55,00 € (panier moyen) | — | 31,06 € | **1,77** |

💸 **GATE BUDGET validé par Raji le 2026-11-22 : testing 100 €/jour, France seule** (vidéo 059). Lancement toujours conditionné au SHIP GATE 4/4.

Grille Qamar (061) : 1,3 top · 1,4-1,5 ça va · 1,5-1,6 élevé · ~2 trop haut, sauf si la preuve scale à ce niveau. ✅ Taxe UE de 3 €/colis **incluse** dans les 10,30 € (confirmé par Raji le 21/11).

### Tildane — chaussettes de travail, Allemagne (coût donné par Raji le 2026-12-16)
Coût produit : **6,30 € la première paire, livraison comprise, puis +1 € par paire en plus dans la même commande**. TVA belge 21 % incluse dans le prix, frais de paiement estimés comme pour l'ardoise (~0,26 € + 1,3 %).

| Pack | Prix TTC | Coût produit | Marge = **CPA max** | **ROAS de rentabilité** |
|---|---|---|---|---|
| 1 paire | 24,90 € | 6,30 € | ~13,70 € | **1,82** |
| 2 paires | 39,90 € | 7,30 € | ~24,90 € | **1,60** |
| 3 + 3 gratis (6 paires) | 39,90 € | 11,30 € | ~20,90 € | **1,91** |
| Mix des 4 premières commandes réelles (12-12 → 16-12) | 36,15 € (panier moyen) | — | ~20,10 € | **1,80** |

### Tracking Tildane — vérifié le 2026-11-21 (Gestionnaire d'évènements)
Pixel « Tildane Pixel » 1112450508168555, propriétaire BM Tildane, créé par Red Pro le 11/11, partagé avec le compte pub 979626014755647, catégorie aucune. Intégrations : **API Conversions • Pixel Meta** via l'app Shopify « Facebook & Instagram » (partage Maximum, vidéo 057). Diagnostics : aucun problème. Domaine tildane.com : **non vérifié** dans le BM. Correspondance automatique avancée sur le site : **désactivée**. Bannière cookies Shopify active (consentement requis BE/FR) : le pixel navigateur ne part qu'après acceptation.
⚠️ Ne jamais tester le pixel depuis le PC de Raji : son logiciel de protection bloque `fbevents.js` et la bannière cookies dans Chrome. Tester depuis un téléphone en 4G.
Test de bout en bout le 21/11 (cookies acceptés) : PageView, ViewContent, AddToCart, InitiateCheckout reçus par le pixel. Bug : 1 ajout = 2 AddToCart (évènement `submit` + requête `/cart/add.js`) ; corrigé (thème `202288071000` publié le 21/11 vers 17h). Les AddToCart reçus **avant** ce correctif sont doublés.

### Préréglage de colonnes « Qamar KPI » (vidéo 062) — créé le 2026-11-21
Préréglage id `1778753856547514` (compte Tildane). Ordre : Diffusion · Nom de l'ensemble de publicités · Budget · CPM · CTR (lien) · **Hook rate 3 secs** (indicateur personnalisé = lectures vidéo 3 s ÷ impressions, format %) · CPC (lien) · Coût/ajout au panier · Coût/paiement initié · Coût/achat · ROAS des achats · Valeur de conversion des achats · Montant dépensé · Achats.
