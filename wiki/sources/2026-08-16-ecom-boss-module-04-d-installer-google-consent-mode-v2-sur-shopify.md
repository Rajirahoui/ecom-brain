---
type: source
title: "EcomBoss M4.D2 — Installer Google Consent Mode V2 sur Shopify"
created: 2026-08-22
updated: 2026-08-22
tags: [ecom-boss, tracking, rgpd, consent-mode, shopify]
sources: "[[raw/transcripts/2026-08-16-ecom-boss-module-04-d-installer-google-consent-mode-v2-sur-shopify]]"
auteur: "EcomBoss (Yann ou coach — voix du module boutique)"
duree: 00:10:58
conflit_interet: "formateur vendant l'accès à sa communauté Skool ; recommande Consentic, potentiellement affilié"
---

# EcomBoss M4.D2 — Installer Google Consent Mode V2 sur Shopify

## Résumé

L'étape qui rend le tracking **exploitable** en Europe : sans partenaire cookie certifié Consent Mode V2, Google jette une partie de la donnée de conversion remontée. Procédure complète avec l'app Consentic — y compris l'étape que tout le monde oublie, le pixel du checkout.

Un réglage recommandé par la vidéo est **écarté par arbitrage** (voir Contradictions).

## Claims

- **[00:00:00]** `asserted` — Sans partenaire cookie Consent Mode V2 en UE, « Google ne pourra pas utiliser l'entièreté de la donnée que vous allez lui faire remonter » — le suivi des conversions installé avant reste aveugle en partie. → concepts: [[Suivi de conversion]], [[Consent Mode V2]]
- **[00:01:28]** `asserted` — Test de conformité : l'état **par défaut** du consentement doit être tout refusé (rouge), et ne passer au vert qu'après acceptation — l'inverse (tout vert par défaut) = non conforme. Vérifiable avec l'extension Consent Mode Inspector (InfoTrust). → concepts: [[Consent Mode V2]]
- **[00:02:25]** `asserted` — Consentic est « à ma connaissance la seule application qui permet de le faire gratuitement » sur Shopify. → concepts: [[Consentic]]
- **[00:07:12]** `asserted` — Retirer le bandeau cookie **natif** de Shopify après installation, sinon doublon de bandeaux. → concepts: [[Consentic]]
- **[00:08:33]** `asserted` — Installation manuelle : code Consentic le plus haut possible sous la balise `<head>` du `theme.liquid`. → concepts: [[Consent Mode V2]], [[Liquid]]
- **[00:09:50]** `asserted` — Étape oubliée : le **checkout** ne couvre pas le thème — ajouter un pixel personnalisé (Paramètres > Événements clients), autorisations « non requis », avec le code checkout fourni par Consentic. Sans lui, les conversions du paiement échappent au consentement. → concepts: [[Suivi de conversion]], [[Consent Mode V2]]
- **[00:03:19]** `asserted` — UX du bandeau : flottant, centré, assez grand pour forcer l'interaction — un bandeau discret que le visiteur ignore = zéro consentement = zéro tracking. → concepts: [[Consent Mode V2]]

## Contradictions repérées

- **`contredit` (tranché)** — La vidéo recommande de n'afficher que « Accepter » + « Gérer les préférences » (pas de refus direct) et un texte travaillé pour maximiser l'acceptation. La CNIL exige que refuser soit aussi simple qu'accepter. **Arbitrage Raji 2026-08-22 : le bouton Refuser (ou « Continuer sans accepter ») est gardé, visible.** On prend la petite perte de taux d'acceptation, on reste carré — cohérent avec le RGPD strict des invariants Shopify.

## Hook opérationnel

`knowledge_domain: ecommerce`

- **Cerveau INTENTION** — procédure complète (Consentic + theme.liquid + pixel checkout + test Inspector) promue au § tracking de `Structures_Campagnes_Google.md`/`Merchant_Center_et_Flux_Produit.md` (réconciliation `précise`, 2026-08-22), avec la décision « bouton Refuser » datée.
- **Cerveau TECHNIQUE** — geste de build (theme.liquid, événements clients) : à intégrer à la recette build Shopify (signalé, non écrit).
