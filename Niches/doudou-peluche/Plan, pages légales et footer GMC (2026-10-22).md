---
type: plan
niche: "Doudou et peluche"
date: 2026-10-22
cerveau: INTENTION
statut: à exécuter
tags: [ecom, gmc, merchant-center, legal, calinuage, plan]
---

# Pages légales, livraison et footer GMC : plan d'implémentation

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal :** rendre calinuage.com soumissible à Google Merchant Center comme chateliers.com : six politiques, pages légales en `/pages/`, plan du site HTML, footer complet, livraison France seule offerte, retours 30 jours partout.

**Architecture :** les textes légaux partent d'un instantané des textes Chateliers (`donnees/legal_source_chateliers.json`), transformés par `donnees/legal.py` (remplacements contrôlés, chaque cible doit exister sinon arrêt), puis posés par `pageCreate/pageUpdate` et `shopPolicyUpdate`. Le plan du site est une section Liquid calculée. Le footer se pose par `donnees/navigation.py`. Un harnais `outils/verif_legal.py` lit le live et l'Admin API ; il est écrit en premier et doit échouer avant les corrections.

**Tech Stack :** Python 3 stdlib, `boutique.py` (Admin GraphQL, `verifier_boutique`), Liquid, `themeFilesUpsert` fichier par fichier.

**Spec :** décisions de Raji du 22/10/2026 (ci-dessous) + modèle Chateliers (`Niches/arbre-a-chat/Plan — conformité GMC (2026-09-14).md`, `Plan — pages légales et JSON-LD (2026-09-09).md`).

## Décisions de Raji, 22/10/2026

| Sujet | Décision |
|---|---|
| E-mail public | `contact@calinuage.com` (boîte à créer chez OVH par Raji) |
| Délai | Préparation 1 à 3 jours ouvrés + acheminement 3 à 17 jours ouvrés = 4 à 20 jours ouvrés |
| Retours | Rétractation légale 14 jours étendue à 30 jours satisfait ou remboursé, retour gratuit |
| Livraison | France métropolitaine seule, offerte sans seuil ; supprimer Standard 7,99 €, Express 10,99 €, zones UE et International |
| Pages | Comme Chateliers : politiques Shopify ET pages `/pages/` |

## Global Constraints

- Boutique `016bth-kb.myshopify.com` ; jeton `bash _Scripts/shopify_token.sh calinuage` ; `verifier_boutique` avant toute écriture.
- Entité littérale (`00_CERVEAU_MERE/01_Constantes_Operateur` § 1) : `Raji Rahoui, entrepreneur individuel (EI)`, `178 Chemin des Postes, 59120 Loos, France`, SIREN `109 561 860`, SIRET `109 561 860 00015`, `non applicable, article 293 B du CGI`, `+33 7 81 23 36 28`, horaires `du lundi au vendredi, de 9 h à 18 h (heure de Paris)`.
- Chaînes de délai, une seule fois dans le code : `1 à 3 jours ouvrés`, `3 à 17 jours ouvrés`, `4 à 20 jours ouvrés`.
- Doudous brodés : exception art. L221-28 (ni repris ni échangé, défaut couvert) dans retours et CGV.
- Confidentialité : on garde la politique Shopify déjà générée pour Calinuage (aucun Clarity ni Google Ads sur ce store : recopier le bloc cookies de Chateliers décrirait des outils absents), seul l'e-mail change.
- Le thème `Calinuage v2` est **MAIN** : jamais `pousser.sh`, jamais de push complet. Un fichier à la fois par `themeFilesUpsert`, après relecture du fichier live (sessions parallèles).
- Zéro tiret cadratin. Sauvegarde des pages et politiques avant écriture dans `build-theme/backup-legal-2026-10-22/`.
- « bien meuble » et « instructions de montage » dans les CGV sont des citations du Code de la consommation : on les garde.

## Review Focus

1. Mention « 14 jours » de confort restée dans un réglage live du thème (templates JSON modifiés dans l'admin) alors que le local est corrigé : le harnais lit le HTML servi, pas les fichiers.
2. Lien du footer vers une page non publiée ou vers une ancre `/pages/aide#...` : chaque lien du footer servi doit rendre 200.
3. Remplacement Chateliers qui ne trouve pas sa cible (texte Chateliers changé depuis l'instantané) : `legal.py` doit s'arrêter, pas publier un texte à moitié converti.
4. Plan du site avec une collection vide ou noindex : elle ne s'affiche pas (même règle que Chateliers, `products_count == 0`).
5. Suivi de commande : pas de Track123 sur Calinuage (`/apps/track123` rend 404) ; la page renvoie vers l'e-mail d'expédition et l'espace client, jamais vers `/apps/track123`.

---

### Task 1 : harnais `verif_legal.py` (rouge d'abord)

**Files :** Create `build-theme/outils/verif_legal.py`, `build-theme/tests/test_legal.py`

**Interfaces :** Produces `controler_page(chemin: str, html: str) -> list[str]` (échecs), `liens_footer(html: str) -> list[str]`, `main() -> int`.

- [ ] Step 1 : `tests/test_legal.py` : `controler_page("/pages/cgv", "<p>Chateliers</p>")` contient un échec ; idem pour `—`, `sous 14 jours`, `loris09890` ; une page propre rend `[]` ; `liens_footer` extrait les `href` du `<footer>`.
- [ ] Step 2 : `python3 tests/test_legal.py` échoue (module absent).
- [ ] Step 3 : écrire `verif_legal.py`. Contrôles live (curl, code HTTP lu d'abord, page < 20 Ko = throttle, erreur bruyante) :
  - pages 200 : `/pages/{livraison,retours,cgv,cgu,mentions-legales,confidentialite,contact,suivi-de-commande,plan-du-site}`, `/policies/{legal-notice,terms-of-service,privacy-policy,refund-policy,shipping-policy,contact-information}` ;
  - les trois chaînes de délai sur `/pages/livraison` et `/policies/shipping-policy` ;
  - `trente (30) jours` sur `/pages/retours` et `/policies/refund-policy` ;
  - `contact@calinuage.com` sur mentions, cgv, contact, retours, confidentialite ;
  - chaînes interdites sur toutes ces pages + `/` + une fiche : `Chateliers`, `chateliers`, `Nos meubles`, `votre arbre`, `Arbres à chat`, `Maine`, `—`, `loris09890`, `sous 14 jours`, `14 jours pour changer`, `Rétractation 14 jours`, `Retours 14 jours` ;
  - chaque lien du footer de `/` rend 200, et `/pages/plan-du-site` en fait partie ;
  - Admin API : 6 politiques non vides ; livraison = une zone `France`, une méthode à 0 €, sans condition.
- [ ] Step 4 : tests unitaires verts ; `python3 outils/verif_legal.py` **échoue** sur le live (attendu : politiques absentes, footer, livraison).
- [ ] Step 5 : commit.

### Task 2 : livraison France seule offerte

**Files :** Create `build-theme/donnees/livraison.py`

- [ ] Step 1 : script : `verifier_boutique`, lit le profil général, supprime par `deliveryProfileUpdate` (`zonesToDelete` UE et International, `methodDefinitionsToDelete` Standard 7,99 € et Express) puis met la méthode Standard restante à 0 € sans condition (`methodDefinitionsToUpdate`, `conditionsToDelete` du seuil 65 €). Sauvegarde JSON du profil avant.
- [ ] Step 2 : lancer, relancer : la seconde passe n'a rien à faire. Contrôle livraison du harnais vert.

### Task 3 : textes légaux (politiques + pages)

**Files :** Create `build-theme/donnees/legal.py`, `build-theme/donnees/legal_source_chateliers.json` (instantané lecture seule)

**Interfaces :** Produces `textes() -> dict[str, str]` (clé = type de politique ou handle de page), `poser(env)`.

- [ ] Step 1 : test dans `tests/test_legal.py` : `textes()` ne contient ni `Chateliers` ni `chateliers.com` ni `Nos meubles` ni `—` ; contient `contact@calinuage.com`, les trois chaînes de délai, `L221-28` dans `REFUND_POLICY` et `cgv` ; la liste des produits des CGV cite peluches et doudous ; un remplacement dont la cible manque lève `KeyError`.
- [ ] Step 2 : écrire `legal.py` : remplacements globaux (`Chateliers` → `Calinuage`, `chateliers.com` → `calinuage.com`), puis remplacements ciblés au texte exact : liste des produits des CGV, paragraphe « Préparation à la commande » (livraison et politique), ajout L221-28 (retours, CGV), page suivi sans Track123. `PRIVACY_POLICY` et `confidentialite` = politique Calinuage live, e-mail remplacé. Pages `contact` = `CONTACT_INFORMATION`.
- [ ] Step 3 : tests verts.
- [ ] Step 4 : `poser` : sauvegarde, `shopPolicyUpdate` × 6, `pageCreate/pageUpdate` pour les 8 pages (publiées, sans suffixe sauf `plan-du-site`). Relancer = mises à jour identiques.

### Task 4 : plan du site et footer

**Files :** Create `theme/sections/cl-plan-du-site.liquid`, `theme/templates/page.plan-du-site.json` ; Modify `donnees/navigation.py` (`_pied`)

- [ ] Step 1 : section portée de `ch-plan-du-site.liquid` (collections non vides avec produits, blog Conseils, Aide et commande, La maison), aux classes et couleurs Calinuage (`cl-page`), H1 « Plan du site », mobile 390 px d'abord.
- [ ] Step 2 : `_pied()` : Boutique inchangée ; Aide = Livraison `/pages/livraison`, Retours `/pages/retours`, Suivi de commande `/pages/suivi-de-commande`, Questions fréquentes `/pages/aide`, Contact `/pages/aide#contact`, Conseils ; Informations = Mentions légales, CGV, CGU, Confidentialité (en `/pages/`), Plan du site.
- [ ] Step 3 : `shopify theme check` 0 erreur ; upsert des deux fichiers sur le thème MAIN ; `python3 donnees/navigation.py`.

### Task 5 : « 14 jours » devient « 30 jours » dans le thème

**Files :** Modify `theme/snippets/cl-tiroir-menu.liquid`, `cl-tiroir-panier.liquid`, `theme/sections/cl-page-aide.liquid`, `cl-pied.liquid`, `cl-annonce.liquid`, `cl-castelet.liquid`, `cl-produit.liquid`, `cl-panier.liquid`, `theme/templates/index.json`, `page.aide.json`, `product.json`, `donnees/arborescence.py`, `maquette-v2/cats_seo.py`, `theme/config/settings_data.json` (`delai_livraison` = `4 à 20 jours ouvrés`)

- [ ] Step 1 : pour chaque fichier, relire le live ; si différent du local, rapatrier le live d'abord.
- [ ] Step 2 : remplacer : « Retours sous 14 jours » → « Retours sous 30 jours » ; « 14 jours pour changer d'avis » → « 30 jours pour changer d'avis » ; « Rétractation 14 jours » → « Retours 30 jours » ; « Retours 14 jours » → « Retours 30 jours ».
- [ ] Step 3 : upsert fichier par fichier ; relancer les scripts qui posent les FAQ de collection (`arborescence.py`) et la copy SEO (`catalogue.py`) si leur métachamp porte la phrase.
- [ ] Step 4 : `python3 tests/tous.py` vert.

### Task 6 : vérification finale

- [ ] `python3 outils/verif_legal.py` : tout vert sur le live.
- [ ] Capture 390 px du footer et du plan du site (`_Scripts/cdp_headless.py`).
- [ ] `_index.md` : `etape_suivante` et `updated` ; commit.

## Reste pour Raji

- Créer la boîte `contact@calinuage.com` chez OVH.
- Paramètres → Général : e-mail de la boutique et e-mail expéditeur = `contact@calinuage.com`.
- Merchant Center : saisie (délai, retours 30 jours, livraison offerte), sur le modèle `Niches/arbre-a-chat/GMC — fiche de saisie (2026-09-10).md`.
