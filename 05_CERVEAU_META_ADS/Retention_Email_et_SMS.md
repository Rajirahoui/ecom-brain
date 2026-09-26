---
type: methode
title: Rétention — email & SMS sur la base construite par la publicité
cerveau: META
updated: 2026-09-26
tags: [email, sms, retention, klaviyo, flows, cpa]
---

# ✉️ Rétention — email & SMS

> **Mission.** Monétiser la base client que la publicité a payée, à un coût d'acquisition très inférieur. Le trafic payant est déjà acheté : le laisser repartir sans rien capitaliser, c'est repayer Meta pour chaque vente suivante.
> **Entrées** : store qui tourne, base client qui se constitue, `BRIEF NICHE` § 0 (voix) et § 1 (vocabulaire du persona).
> **Sortie** : trois flows automatisés et un popup de capture, conformes au gate et au RGPD.
> **Le montage pas à pas** (Klaviyo, DNS, API, popup, les 9 mails) : [[05_CERVEAU_META_ADS/Recette montage flows email Klaviyo]]. Ce fichier-ci garde le pourquoi et les règles.
> **Hub du cerveau** : [[05_CERVEAU_META_ADS/00_Cerveau META]].

---

> [!important] Décision d'architecture — 2026-08-12
> Le vault n'a **pas de cerveau rétention**, et il n'en aura pas tout de suite. Les cinq cerveaux couvrent l'intention, la création, la technique, la niche et l'interruption ; la relation client après l'achat n'appartient formellement à aucun.
>
> **Ce fichier reste dans META** — la base qu'il monétise est celle que la publicité a payée. Le rattachement est imparfait : envoyer un message à une liste que l'on possède n'est pas de l'interruption. Il est assumé.
>
> **Pourquoi ne pas créer le lobe maintenant** : aucun store n'est live, donc la rétention n'a rien sur quoi travailler. Un cerveau, c'est un hub, une place dans l'anneau de relais, une entrée dans le PLAYBOOK et dans la table de routage. Créer tout ça pour un seul fichier, avant la première vente, produirait exactement la structure vide que la discipline de liens sert à éviter.
>
> **Condition de graduation — à relire quand elle est atteinte :**
> - un premier store live avec une base client réelle, **et**
> - deux des trois suivants : la rétention pèse une part mesurée du chiffre d'affaires · des métriques propres deviennent nécessaires (LTV, taux de réachat, attrition) · le sujet dépasse trois fichiers.
>
> Tant qu'un seul de ces éléments manque, on enrichit ce fichier. Le jour où la condition est remplie, la question se rouvre — elle n'est pas close, elle est **datée**.

## 1. Quand

Pas au lancement. La source place le déclenchement autour de **5 000 € de CA par jour**, quand la base client devient significative (`wiki/sources/2026-08-12-guide-rayecom-free-debutant` §5.C) `asserted`. Avant, il n'y a personne à qui écrire — le temps passé là est du temps volé au testing.

Ordre de grandeur annoncé : l'email marketing peut représenter **jusqu'à 30 % du chiffre d'affaires** sur les boutiques qui l'exploitent, à un coût très inférieur au trafic froid. Chiffre `asserted`, à vérifier sur ses propres données.

Outil cité : **Klaviyo**, intégré nativement à Shopify.

> [!note] Pratique retenue le 2026-09-03 — contradiction consignée
> Sur Olyvor, trois flows (Bienvenue, Abandon de checkout, Post-achat) et le popup ont été montés **au lancement, à 0 commande**. Motif : le plan gratuit de Klaviyo les rend gratuits, et ils travaillent dès le premier visiteur. Le seuil de 5 000 € par jour ci-dessus reste la claim de RayEcom ; le live EcomBoss avec Rayan dit « dès le premier trafic payant » (`wiki/sources/2026-08-20-ecom-boss-lives-redif-10-02-2025-e-mailing-klaviyo-avec-rayan`). Les autres flows attendent toujours des données : liste dans la recette, §9.

## 2. Les deux flows

### Panier abandonné

> [!note] Version de la source, pas celle qu'on monte
> La table ci-dessous est la séquence RayEcom. La séquence montée sur Olyvor est H+1 / J+1 / J+3, **sans aucune remise avant 24 h** (Tom Boeglin, `wiki/sources/2026-09-03-tom-boeglin-10-flows-emailing-klaviyo`), avec le code à J+3 réservé aux non-inscrits. Détail : recette §3.8.

| # | Moment | Contenu proposé par la source | Verdict |
|---|---|---|---|
| 1 | **30 min** après l'ajout | rappel simple | licite |
| 2 | **2 h** | réduction 10 % **+ urgence de stock** | ⚠️ voir encadré |
| 3 | **24 h** | réduction 20 %, ton personnel, « comme si c'était le fondateur » | ⚠️ voir encadré |

> [!danger] Deux corrections sur ce flow
> **L'urgence de stock** (email 2) n'est licite que si elle est **vraie** — inventaire réellement bas, lu dans Shopify. Une mention de rareté générée par un template est un mensonge, veto HALAL §4. Un rappel sans rareté fonctionne : le panier abandonné est déjà un signal d'intérêt, il n'a pas besoin d'être forcé.
>
> **« Comme si c'était le fondateur »** (email 3) : si le fondateur écrit réellement, c'est licite — et c'est même la meilleure version. Si c'est une persona simulée, c'est une tromperie. La formulation de la source dit « comme si », ce qui trahit exactement le problème. Ici : **c'est le fondateur ou ce n'est personne.**
>
> **Escalade de réduction** — 10 % puis 20 % à 24 h : légitime commercialement, mais elle apprend au client à abandonner son panier pour obtenir la remise. À surveiller sur les clients récurrents.

### Post-achat

Rôle : rassurer à chaque étape après l'achat. Effet annoncé : moins de sollicitations SAV, plus de confiance, des clients qui rachètent avant même d'avoir reçu leur première commande.

> [!important] C'est ici que la conformité dropshipping se joue
> Le post-achat est le premier endroit où le client apprend ce qui se passe réellement. C'est donc là que doivent figurer, **sans détour** : le fonctionnement en sur-commande, le délai **décomposé** (traitement + acheminement) identique à celui du site, et la procédure de retour.
>
> Les templates par défaut de Shopify sont écrits pour un marchand qui expédie lui-même : ils sont **faux par défaut** en dropshipping et se réécrivent. Le détail technique — ces e-mails sont des *notification templates*, une variante de Liquid non couverte par la référence des thèmes — est traité dans `03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/Configuration_Shopify/Code_Theme_Liquid` §4bis.

## 3. SMS

Canal direct, peu saturé. La source annonce une lecture moyenne **dans les 3 minutes** suivant la réception (`asserted`), contre des heures pour un email.

Sa force est sa faiblesse : l'intrusion est immédiate. Deux règles ici :

- **consentement explicite et traçable** — RGPD, et opt-in séparé de celui de l'email ;
- **fréquence basse**. Un SMS de trop ne coûte pas un désabonnement, il coûte la marque.

## 4. Cadre RGPD — ce que la source ne mentionne pas

Elle ne dit rien du consentement. Sur le marché FR/EU, c'est bloquant :

| Point | Exigence |
|---|---|
| Consentement | libre, spécifique, éclairé, **traçable**. Case pré-cochée interdite |
| Désinscription | présente dans **chaque** message, en un clic, effective |
| Finalité | annoncée à la collecte — on n'utilise pas une adresse de commande pour de la prospection sans base légale |
| Conservation | durée définie, purge des inactifs |
| Sous-traitant | Klaviyo est un sous-traitant : à mentionner dans la politique de confidentialité |

## 5. Anti-patterns

1. **Lancer les flows avant d'avoir une base** — du temps volé au testing.
2. **Urgence ou rareté** générée par template sans lecture de l'inventaire réel.
3. **Écrire « au nom du fondateur »** sans que ce soit lui.
4. **Réutiliser le template Shopify par défaut** en dropshipping — faux sur le mode d'expédition et le délai.
5. **Importer une base** ou écrire sans consentement traçable.
6. **Escalader les réductions** au point d'apprendre au client à abandonner son panier.
7. **Traiter le SMS comme un email** — la tolérance de fréquence n'est pas la même.

## 6. Definition of done

- [ ] Déclenchement décidé sur un seuil de volume écrit, pas sur l'envie.
- [ ] Flow panier abandonné en place, **sans rareté fabriquée**.
- [ ] Flow post-achat en place, portant la mention dropshipping et le délai décomposé, identiques au site.
- [ ] Tout message signé par une personne réelle.
- [ ] Consentement traçable, désinscription en un clic, politique de confidentialité à jour.
- [ ] Part du CA attribuée à l'email mesurée sur nos données — pas reprise de la source.
