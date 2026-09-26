---
type: source
title: "Tom Boeglin — 10 flows emailing indispensables pour votre e-commerce (Klaviyo)"
created: 2026-09-26
updated: 2026-09-26
tags: [email, klaviyo, flows, crm, retention, youtube]
sources: "[[raw/transcripts/2026-09-03-tom-boeglin-10-flows-emailing-klaviyo]]"
auteur: "Tom Boeglin, fondateur d'une agence d'email marketing e-commerce qui travaille uniquement sur Klaviyo"
url: "https://www.youtube.com/watch?v=enzjuPQFgK4"
publie: 2023-05-05
duree: 00:08:30
conflit_interet: "l'auteur vend la prestation décrite et place un lien partenaire Klaviyo en description"
---

# Tom Boeglin — 10 flows emailing indispensables pour votre e-commerce (Klaviyo)

## Résumé

Un catalogue des dix automatisations Klaviyo qu'une agence met en place chez un client, rangées en trois phases CRM : intention d'achat, post-achat, relance des inactifs. Chaque flow a son déclencheur et une ou deux recommandations. C'est la stratégie de départ du montage Olyvor du 2026-09-03 (vault Obsidian Google Ads), qui n'en a retenu que trois pour un store sans commandes. Transcript capturé par Obsidian Web Clipper le 2026-09-03, versé ici le 2026-09-26.

## Claims

- **[00:00:07]** `asserted` — La stratégie CRM se divise en **trois phases** : le parcours d'intention d'achat (tout ce qui se déclenche avant la commande), l'expérience post-achat, et la relance des clients inactifs. → concepts: [[Flows email]]
- **[00:00:34]** `asserted` — **Welcome flow** : une offre de bienvenue contre l'adresse, collectée par formulaire ou popup ; la séquence présente la marque et les best-sellers et rappelle l'offre. Il conditionne la croissance de la base opt-in. Faire des A/B tests sur l'offre **jusqu'à au moins 3 % de taux de soumission** du popup. → concepts: [[Flows email]], [[Lead magnet]]
- **[00:01:17]** `asserted` — **Browse abandonment** (déclencheur `Viewed Product`) : il ne touche que les profils déjà connus et suivis par cookie. **Un seul mail** : la personne n'a pas exprimé d'envie d'acheter, plus serait intrusif. → concepts: [[Flows email]]
- **[00:01:54]** `asserted` — **Abandon de panier** (déclencheur `Added to Cart`, qui demande un bout de code sur le CMS) : contenu proche de l'abandon de checkout ; il bloque l'envoi du browse abandonment. → concepts: [[Flows email]]
- **[00:02:42]** `asserted` — **Abandon de checkout** (déclencheur `Started Checkout`) : **2 à 4 mails** ; **aucune réduction dans les 24 premières heures**, sinon la marge est sacrifiée pour rien ; une séquence différente pour les prospects et pour les acheteurs. Qui atteint ce palier ne reçoit plus les deux flows précédents. → concepts: [[Flows email]]
- **[00:03:19]** `asserted` — **Back-in-stock** (code supplémentaire, bouton « me notifier » à la place de l'ajout au panier) : un mail très simple, le produit le plus haut possible, son nom dans l'objet ; un 2ᵉ mail identique 2-3 jours après, **aux seuls non-ouvreurs**. → concepts: [[Flows email]]
- **[00:04:17]** `asserted` — **Anniversaire** : collecter la date par une 2ᵉ étape du popup ou un formulaire sur la page de confirmation de commande ; premier mail **une semaine avant** (plus de chances d'être lu), un autre le jour J ; offre différente pour les meilleurs clients, pour cultiver l'exclusivité. → concepts: [[Flows email]]
- **[00:05:38]** `asserted` — **Post-achat** (déclencheur `Placed Order`) : entre la commande et la réception, le client ouvre n'importe quel mail — **le seul moment où le taux d'ouverture dépasse 60 %**. Y prévoir un guide d'utilisation (produit technique) ou d'entretien, et des mails calés sur le **délai moyen entre la 1ʳᵉ et la 2ᵉ commande**, là où l'e-commerce perd le plus de clients. → concepts: [[Flows email]], [[Trame SAV]]
- **[00:06:28]** `asserted` — **Replenishment** : pour les consommables seulement, un mail quelques jours avant la fin estimée du produit ; une incitation au premier réachat pour créer l'habitude. → concepts: [[Flows email]]
- **[00:07:00]** `asserted` — **NPS** ~30 jours après l'achat : la 1ʳᵉ question intégrée au mail (Typeform ou un outil de sondage — le nom du second est inaudible dans la transcription), puis d'autres questions (packaging, délais) pour trouver les lacunes à corriger. → concepts: [[Flows email]]
- **[00:07:38]** `asserted` — **Winback** : l'agence a testé beaucoup d'offres et « rarement vu des résultats convaincants ». Mieux vaut une **enquête** sur la raison du non-réachat, avec une incitation à la fin, pour corriger ce qui fait partir les clients. → concepts: [[Flows email]]

## Contradictions repérées

- **Remise dans l'abandon** — le guide RayEcom (`wiki/sources/2026-08-12-guide-rayecom-free-debutant` §5.C) donne −10 % à 2 h puis −20 % à 24 h. Ici : aucune remise avant 24 h. Les deux se gardent. La pratique retenue sur Olyvor suit Tom Boeglin (code à J+3).
- **Quand démarrer** — Tom Boeglin ne fixe pas de seuil. RayEcom place les flows vers 5 000 € de CA par jour ; le live EcomBoss avec Rayan (`wiki/sources/2026-08-20-ecom-boss-lives-redif-10-02-2025-e-mailing-klaviyo-avec-rayan`) dès le premier trafic payant. Olyvor a monté trois flows à 0 commande.
- **Convergence** — la séquence retard proactive de Rayan et le guide d'utilisation post-achat de Tom Boeglin occupent la même fenêtre (commande → réception) pour la même raison : c'est le moment où le client lit tout.
- ⚠️ Vigilance gate : aucune fausse urgence dans le welcome ni dans le back-in-stock. Une rupture annoncée doit être réelle (`00_CERVEAU_MERE/04_Conformité HALAL`).

## Hook opérationnel

`knowledge_domain: ecommerce`

- **Cerveau META (rétention)** — la recette de montage tirée d'Olyvor : `05_CERVEAU_META_ADS/Recette montage flows email Klaviyo` (§1 les 3 flows montés, §9 les 7 reportés, avec les recommandations de cette source).
