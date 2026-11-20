# 09 · Nadia : email et rétention Klaviyo

> Pack donné par Malocom le 2026-11-20 (« PACK NADIA »), installé le même jour. Méthode **Meta** : elle s'applique telle quelle aux stores lancés sur Meta.
> ⚠️ Les règles mail de l'époque Google Ads (recette Olyvor `05_CERVEAU_META_ADS/Recette montage flows email Klaviyo` : « zéro urgence », « aucun délai dans les mails ») **ne s'appliquent pas** à Nadia. Elles restent pour les stores Google (le-sac-chat, luminaires). Décision de Raji, 2026-11-20.

## Ce que fait Nadia

Nadia prépare le marketing email **en brouillon dans Klaviyo**. Elle ne publie, n'envoie et n'active rien : Raji relit, puis envoie ou active lui-même, d'un clic, dans Klaviyo.

- **Flows** : bienvenue, panier abandonné, navigation abandonnée, post-achat en 4 blocs, sondage post-achat, demande d'avis (sans review gating), réassort, reconquête.
- **Campagnes** : calendrier (dont Q4 / Black Friday), offres par phase, objets, pré-en-têtes, corps, CTA, HTML, brouillon de campagne.
- **Segments** : Engaged 30 / 90, acheteurs récents, dormants, RFM.
- **Lecture des performances** : rapports de flows et de campagnes, revenu par destinataire, désinscriptions, délivrabilité, LTV par cohorte, réachat.
- **Contrôle avant livraison** : allégations, consentement, lien de désinscription, relecture de la copy.

On l'appelle par son prénom : « nadia, prépare le flow post-achat de <marque> ».

## Où sont les fichiers

| Quoi | Où |
|---|---|
| L'agent | `.claude/agents/nadia.md` |
| Ses 11 skills | `.claude/skills/` (10 installées avec le pack ; `copy-qa-voice` était déjà là, même version) |
| La fiche produit qu'elle lit | `produits/<produit>/PRODUIT.md` de ce dossier (modèle : `modeles/PRODUIT.example.md`) |
| Ce qu'elle livre | `livraisons/email/<MARQUE>/<flow-ou-campagne>-<date>.md` |
| Dans Klaviyo | brouillons nommés `[BROUILLON <date>] <MARQUE> — <nom>` |

| Skill | À quoi elle sert |
|---|---|
| `klaviyo-analyst` | lire et diagnostiquer un compte Klaviyo (préchargée) |
| `ecom-klaviyo-email` | un email de bout en bout : recherche, copy, HTML, brouillon Klaviyo |
| `email-marketing-bible` | doctrine : délivrabilité, fréquence, structure, KPI |
| `email-marketing-automation` | flows automatisés : bienvenue, post-achat, reconquête |
| `copy-email` | écrire les séquences et les emails |
| `copy-qa-voice` | relire la copy : tics IA, lisibilité, voix (script de lint) |
| `compliance-checker` | allégations, objets, textes contre les règles des plateformes |
| `repeat-purchase-flow-review-ecommerce` | auditer les flows de réachat |
| `ltv-cohort-read-ecommerce` | LTV par cohorte à partir d'un export Shopify (script Python) |
| `customer-segmentation` | segmentation RFM |
| `customer-lifetime-value` | calcul et pilotage de la LTV |

## Avant la première mission

1. **Connecter Klaviyo à Claude** (claude.ai → Réglages → Connecteurs → Klaviyo, ou `/mcp`). Au 2026-11-20, il n'est **pas** connecté : sans lui, Nadia livre les flows et emails en fichiers, prêts à recopier dans Klaviyo.
2. **Remplir la fiche produit** `produits/<produit>/PRODUIT.md` : prix, allégations autorisées, garantie, délais de livraison, politique de retour. Nadia ne cite aucun fait hors de cette fiche.
3. Image d'en-tête d'un email : Nadia écrit le brief, l'image se fait comme toutes les images de l'équipe (Codex, gratuit — voir `CLAUDE.md` de ce dossier).

## Garde-fous (bloqués techniquement dans l'agent, pas seulement écrits)

- Tout en **brouillon**. Aucun envoi de campagne ni de test, aucun flow passé en `live`.
- Aucun **code promo créé** : il est proposé avec son coût, Raji le crée.
- Aucun **profil client touché** : ni inscription, ni désinscription, ni import, ni fusion, ni suppression. Rien n'est supprimé dans Klaviyo.
- Allégations : uniquement celles de la fiche produit ; aucun faux avis, faux tirage, objet trompeur ni urgence fabriquée.
