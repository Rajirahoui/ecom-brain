# Recette — Flows email Klaviyo (méthode Qamar, ingérée 2026-07-20)

> Source : formation Qamar Ecom, module Email marketing (7 leçons). Intelligence : wiki [[email-marketing-flows]], [[delivrabilite-email]].
> **Prérequis : ne mettre ça en place qu'une fois le testing validé et la pub déjà rentable** — sinon on casse le rythme de testing (1 testing/semaine minimum).
> Rendement annoncé : l'email = **15-30 % du CA** d'une marque, à ~0 € de coût média (marge ~50 % contre ~30 % en acquisition Meta).

## Setup (une fois)
1. Installer Klaviyo depuis l'App Store Shopify → vérifier que l'intégration est **enabled**.
2. Sender name = **nom de la marque** ; email pro `contact@…` ; canal **email only** au départ.
3. Settings → Organisation : timezone **Europe/Paris**, devise **EUR**.
4. Consent : **double opt-in** (recommandé RGPD — moins d'emails collectés mais liste très engagée) ou single opt-in (plus de volume). Si double : traduire l'email de confirmation (Settings → Others → Consent page).
5. Créer un **template maître** réutilisable dans Saved Templates.

## Règles de rédaction (valables pour tous les emails)
- **1 email = 1 message = 1 objectif** (ramener sur le site). Attention réelle du lecteur : **3-5 secondes**.
- **Objet + preview text** = le levier du taux d'ouverture. Jouer l'intrigue, **ne pas révéler le chiffre** (« Un code promo vous attend » / « … une réduction supplémentaire de… »).
- **Mobile first** : 60-90 % des lecteurs. Gérer le **dark mode Gmail** (contrastes forts, logo PNG avec ombre blanche derrière, sinon logo noir invisible).
- **Bloc primaire** (offre + CTA) **au-dessus de la ligne de flottaison** ; bloc secondaire = bénéfices émotionnels puis fonctionnels ; **2e CTA en bas**.
- **100 Ko max par email** (au-delà, Gmail tronque l'email en plein milieu). Vérifier dans Preview. Le poids dépend du nombre de sections, pas des images.
- Copywriting en **pyramide inversée** (lignes qui raccourcissent en descendant).
- **Pas de boutons réseaux sociaux** (échappatoire) ; **lien unsubscribe obligatoire** (mieux qu'un signalement spam).
- Réglages : logo 140 px, block padding 15, icônes 280 px sur mobile, splits en left-to-right.

## Flow 1 — Panier abandonné (le plus rentable avec Welcome)
Trigger *Started Checkout* · filtres : `Placed Order = 0 times since starting this flow` + « pas dans ce flow depuis 7 jours » · Trigger Split par `Items` si plusieurs produits · statut **Live**.

| # | Délai | Contenu |
|---|---|---|
| E1 | **T+30 min** (défaut Klaviyo 3 h → à remplacer) | « Votre panier vous attend » + bloc panier dynamique + CTA (URL Back-to-cart) + **objection n°1** + trust |
| E2 | **+5 h** | **Objection n°2** (+ code promo possible) |
| E3 | **+10 h** | **Objection n°3** (+ code promo) |

1 email = 1 objection. Objections fréquentes : livraison trop chère, doute sur l'efficacité, prix. Si le prix revient trop → problème de valeur perçue en amont (les ads ne convertiront pas non plus). Astuce data : envoyer un email demandant **pourquoi** le panier a été abandonné.

## Flow 2 — Welcome
Liste dédiée « Welcome » alimentée par 2 pop-ups (PC + mobile, format **pop-up centré** > fly-out), déclenchés **après 45 secondes** sur le site. Coupon **statique -10 %** généré dans Shopify. Même filtre `Placed Order = 0 times`.

| # | Délai | Contenu |
|---|---|---|
| E1 | **immédiat** | Code promo -10 % en bloc primaire + objections en secondaire |
| E2 | **+1 jour** | « Vous n'avez pas encore utilisé votre code » + nouvelle objection |
| E3 | **+1 jour** | Rappel d'expiration + objection |

Page Success du pop-up : indiquer de vérifier les spams et de mettre l'expéditeur en boîte principale (gain de délivrabilité).

## Flow 3 — Post-purchase (satisfaction, pas vente)
Flow *Customer Thank You*, trigger *Placed Order*. Le cross-sell immédiat est jugé trop agressif.

| # | Délai | Contenu |
|---|---|---|
| E1 | **J+1** | Merci + comment fonctionne le produit + preuve de satisfaction |
| E2 | **J+4** | **Réassurance livraison** — ⚠️ annoncer le **délai réel** (voir gate ci-dessous) |
| E3 | **J+9/J+10** | Après réception : code de remerciement / produits complémentaires |

## Segmentation & campagnes
- **Seuil de délivrabilité : toujours > 35 % de taux d'ouverture.** En dessous → risque de bascule en spam (arbitré par Gmail/Yahoo/Microsoft) → resserrer les segments et **exclure les non-ouvreurs**.
- Segments de base (auto-actualisés) : ouvreurs (`opened ≥ 2 fois / 30 j`), **non-ouvreurs (`0 fois / 30 j` → à exclure)**, clickers, acheteurs (`placed order ≥ 1`), acheteurs d'un produit précis.
- **Calendrier éditorial mensuel** : mixer informer / éduquer / promouvoir / engager. La promo seule tue l'open rate.
- Envoi : nommer la campagne, inclure/exclure les segments, objet + preview, template maître, **vérifier < 100 Ko**, **s'envoyer un test**, puis planifier (ex. vendredi 8h30, timezone Paris).

## ☪️ GATE HALAL — points à corriger par rapport à la méthode enseignée
1. **« Dernier jour pour utiliser votre code »** (E3 Welcome) : à n'écrire **que si le code expire réellement** ce jour-là — configurer l'expiration réelle dans Shopify. Sinon c'est un mensonge.
2. **Réductions** : le prix de référence doit être un prix réellement pratiqué (exigence halal *et* droit FR/UE). Pas de prix barré gonflé.
3. **Étoiles et avis** dans les emails : jamais d'étoiles décoratives ni de note moyenne sans avis réels vérifiables. Demander de vrais avis (Trustpilot) est licite — cf [[avis-importes-et-conformite]].
4. **Réassurance livraison** : la formation fait écrire « arrive d'ici 3 à 5 jours ouvrés » alors que les délais réels sont de 6-8 jours (parfois 10). **Annoncer le délai réel** — un délai annoncé doit être tenu.
5. **Claims produit** (« approuvé par des podologues », « élimine la douleur ») : uniquement si vrais et documentés ; risque de rejet publicitaire en plus.
6. **Jamais de statistique inventée** (« dans 95 % des cas… »).
7. **Visuels** : les bannières et pop-ups suivent la même règle que les créas — cf ☪️ GATE HALAL ([[dropshipping-halal]]) : pas de femme sans hijab ; visages = divergence entre savants, position à trancher par l'utilisateur.
