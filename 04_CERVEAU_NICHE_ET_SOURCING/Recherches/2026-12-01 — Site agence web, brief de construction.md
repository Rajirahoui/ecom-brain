---
type: brief
date: 2026-12-01
projet: site de l'agence web de Raji (hors pipeline ecom)
marche: BE francophone
tags: [site-vitrine, seo, mega-menu, cloudflare-pages, agence-web]
---

# Site agence web · brief de construction

Brief écrit sur le Mac le 2026-12-01 pour le PC Windows. La mémoire de Claude ne passe pas d'un PC à l'autre : tout ce qui a été décidé dans la conversation du Mac est ici. Hub : [[00_Cerveau NICHE]]. Recherche SEO d'origine : [[2026-11-30 — Création de sites, clients francophones (SEMrush BE)]].

Ce projet est hors du pipeline usine. Ce n'est pas un store Shopify : c'est le site vitrine du service de création de sites de Raji, en Belgique, pour des clients francophones.

## Ce qui est déjà fait (ne pas refaire)

- Nom d'entreprise enregistré à la BCE.
- Nom de domaine acheté.

Ces deux valeurs ne sont pas écrites ici : les demander à Raji au début de la session.

## Décisions prises (ne pas rouvrir)

1. **Site statique, hébergement gratuit sur Cloudflare Pages.** L'usage commercial y est autorisé, la bande passante est illimitée et le HTTPS est automatique. Ne pas utiliser Vercel Hobby (usage commercial interdit) ni GitHub Pages (pas fait pour un site d'entreprise).
2. **Pas de paiement, pas de boutique.** Le site prend des demandes de devis et pousse à appeler.
3. **Formulaire de devis : Web3Forms** (gratuit, environ 250 demandes par mois). Chaque demande arrive par email chez Raji. La clé d'accès s'obtient en tapant l'email de réception sur web3forms.com : c'est Raji qui la récupère dans sa boîte.
4. **Bouton d'appel : un lien `tel:`** avec le numéro de Raji, bien visible sur mobile.
5. **Mot-clé principal : « agence web »** (1 900 recherches/mois, KD 39), décidé par Raji le 2026-11-30 : il veut des clients, pas des gens qui cherchent à faire leur site eux-mêmes.
6. **Le domaine passe sur les serveurs DNS de Cloudflare** (gratuit). C'est ce qui permet de servir le domaine nu (`exemple.be`) sur Pages. En option, Cloudflare Email Routing peut transférer `contact@domaine` vers la boîte de Raji.

## Choix technique par défaut

- **Astro** en sortie statique. Un seul gabarit par type de page (ville, service, secteur), le méga menu en un composant, les pages générées depuis un fichier de données, le sitemap automatique (`@astrojs/sitemap`), les images converties en WebP au moment de la construction (`astro:assets`).
- **Le projet vit HORS du vault**, par exemple `%USERPROFILE%\Desktop\site-agence-web`. La synchro du vault pousse tout vers GitHub : un dossier `node_modules` dedans l'alourdirait de centaines de mégas. Si Raji veut travailler sur le site depuis les deux PC, lui donner son propre dépôt GitHub privé.
- Mise en ligne avec `wrangler` (l'outil en ligne de commande de Cloudflare) : `npx wrangler pages deploy dist`.

## Plan du site (méga menu)

Source : `_donnees-creation-sites-be-2026-11-30/Mega menu agence web.opml` (dans ce même dossier `Recherches/`) et la carte MindMeister https://www.mindmeister.com/app/map/4127857865. Volumes SEMrush Belgique au mot exact, jamais additionnés.

**Accueil** : « agence web » (1 900, KD 39). Mots secondaires de l'accueil : « agence web belgique » (1 300, KD 50) et « agence web digitale » (390, KD 36).

**Colonne Par ville (16)**

| Page | Volume | KD |
|---|---|---|
| Agence web Bruxelles | 1 300 | 53 |
| Agence web Namur | 720 | 25 |
| Agence web Liège | 590 | 23 |
| Agence web Wallonie | 480 | 30 |
| Agence web Charleroi | 390 | 11 |
| Agence web Brabant wallon | 320 | 40 |
| Agence web Mons | 210 | 10 |
| Agence web Luxembourg | 170 | 20 |
| Agence web Waterloo | 170 | 15 |
| Agence web Nivelles | 140 | 19 |
| Agence web Ardennes | 90 | n/d |
| Agence web Verviers | 90 | n/d |
| Agence web Wavre | 90 | n/d |
| Agence web Herstal | 70 | n/d |
| Agence web Huy | 70 | n/d |
| Agence web Louvain-la-Neuve | 70 | n/d |

Chaque page ville peut prendre en mot secondaire « création site internet + ville » : avec une ville, ce mot montre aussi des agences locales sur Google.

**Colonne Par service (5)** : Agence web design (390, KD 15) · Agence web WordPress (210, KD 29) · Agence web e-commerce (140, KD 17) · Agence web création de sites internet (110, KD 38) · Agence web Odoo (90, n/d).

**Colonne Par secteur (2)** : Agence web tourisme (170, KD 6) · Agence web associations européennes (90, n/d).

**Pages hors menu** : Devis (formulaire + bouton d'appel), Mentions légales, Politique de confidentialité.

Total : 1 accueil + 23 pages du menu + 3 pages = 27 pages.

## Données SEO complètes (à lire avant d'écrire une page)

Tout ce que SEMrush a relevé le 2026-11-30 est dans le vault. Le méga menu ci-dessus (identique à la carte MindMeister) fait foi pour la liste des pages. Les fichiers ci-dessous servent à écrire chaque page avec les bons mots.

Dans `_donnees-creation-sites-be-2026-11-30/` (ce même dossier `Recherches/`), en CSV lisible sans Excel ni Python :
- `mega-menu.csv` : chaque case du méga menu avec son volume, son KD et ses **autres graphies** (par exemple « agence web liege » 320 pour la page Liège). Les autres graphies vont dans le texte de la page, jamais sur une page à part. Le fichier contient aussi l'option B (« création site internet ») : elle n'est pas retenue pour l'accueil, mais ses lignes villes donnent les mots secondaires des pages villes. Il liste quelques candidats que la carte finale a écartés (« agence web eshop », « agence web design belgique »…) : ne pas en faire des pages.
- `mots-clients-fr.csv` : les 7 348 mots clients francophones (graphies regroupées), avec volume, KD, CPC, **famille** et **ville**. Pour chaque page, filtrer sur sa ville ou sa famille pour trouver les mots secondaires et les questions à traiter dans le texte.
- `google-be-en-direct.csv` : ce que montre Google Belgique sur chaque mot (blocs avant le premier site, hauteur, 10 premiers sites). Sert à voir les concurrents de chaque page.
- `Mega menu agence web.opml` : la carte MindMeister finale.

Le classeur complet, avec les mêmes onglets plus « À vérifier » et « Voisins » : `2026-11-30 — Création de sites, clients francophones (SEMrush BE).xlsx`. La note qui explique la recherche et les chiffres Google Maps : [[2026-11-30 — Création de sites, clients francophones (SEMrush BE)]].

## Règles SEO de Raji

- **Le mot-clé principal appartient à l'accueil**, jamais à une autre page (sinon les pages se font concurrence entre elles).
- **Chaque case du méga menu contient « agence web »**, et chaque page vise son mot exact dans le `<title>`, le H1, l'URL et la meta description.
- **Un H2 n'est jamais un lien**, et il n'y a aucun lien à côté. Les liens sont ce qui se trouve sous le H2 : tuiles, cartes, bouton d'action.
- **Sur l'accueil, la même URL n'apparaît jamais deux fois** dans le contenu. L'en-tête et le pied de page ne comptent pas.
- **Chaque page ville a un vrai texte à elle** : réalisations ou clients dans la zone, déplacement, ce que la ville a de particulier. Seize pages où seul le nom de la ville change seraient vues par Google comme des pages satellites, ignorées voire pénalisées. Si une petite ville (70-90 recherches) n'a rien de propre à dire, en parler à Raji avant de la publier.
- Balisage schema : `ProfessionalService` avec `areaServed`, `BreadcrumbList` sur les pages internes. Plus `sitemap.xml`, `robots.txt` et une balise canonique par page.
- Images : largeur et hauteur toujours renseignées, chargement différé sous la ligne de flottaison.

## Règles de texte et de design de Raji

- **Aucun tiret long « — »** dans les textes du site, même pour une heure (« de 9 h à 18 h »).
- Pas d'antithèse « pas X, c'est Y ». Pas de phrase qui commente le site lui-même. Des phrases simples qui parlent au client.
- Espaces insécables du français avant « : », « ? » et « ! ».
- **Un seul style de bouton d'action** sur tout le site.
- **Angles vifs partout.** Des filets fins plutôt que des cartes à coins arrondis ou des pilules.
- Rien qui « fait IA » : pas de titres en serif display, pas de petits libellés en majuscules espacées, pas de pastilles arrondies, pas de cartes beige à coins ronds, pas de citations en italique serif.
- Si **Méridien 42** apparaît dans les réalisations : c'est une reconstruction de thewatch.60fps.fr. Ne jamais le présenter comme un design original.
- La direction visuelle (couleurs, police, ambiance) est à valider avec Raji avant d'écrire les pages.

## Mentions légales (Belgique)

Le Code de droit économique impose sur le site : le nom et prénom de Raji, sa dénomination commerciale, son numéro d'entreprise (BCE), son adresse géographique, son email, et son numéro de TVA s'il est assujetti. Le formulaire de devis collecte des données personnelles : la politique de confidentialité dit quoi, pourquoi, combien de temps, et comment demander la suppression.

## Étapes

**Étape 1 · L'hébergeur et une première page en ligne**
1. Vérifier ce qui est déjà installé sur le PC : `node -v`, `npm -v`, `git --version`. Installer ce qui manque avec `winget` (`winget install OpenJS.NodeJS.LTS`, `winget install Git.Git`).
2. Raji crée son compte Cloudflare (gratuit) s'il n'en a pas.
3. Créer le projet Astro dans le dossier hors vault, avec une page d'accueil provisoire.
4. `npx wrangler login` : le navigateur s'ouvre, Raji clique sur « Autoriser ».
5. Créer le projet Pages et mettre en ligne. Vérifier que l'adresse `*.pages.dev` répond.
6. Ajouter le domaine dans Cloudflare. Raji remplace les serveurs DNS chez son registrar par ceux que Cloudflare donne. Ensuite, relier le domaine au projet Pages (domaine nu + `www`).
7. Vérifier que `https://domaine` affiche la page provisoire. La propagation DNS peut prendre de quelques minutes à 24 h.

**Étape 2 · Le squelette** : gabarits, méga menu, les 27 pages vides avec leurs title, H1, URL et meta, sitemap, schema.

**Étape 3 · Le contenu** : textes de chaque page (règles ci-dessus), images, formulaire Web3Forms, bouton d'appel, pages légales.

**Étape 4 · Mise en ligne et contrôle** : test mobile, vitesse (Lighthouse), tous les liens, envoi d'un devis test.

**Étape 5 · Après la mise en ligne**
- Google Search Console : ajouter le domaine, envoyer le sitemap.
- Fiche Google Business (Raji) : catégorie « Concepteur de sites Web », mode « zone desservie » (adresse cachée), vrai nom d'entreprise. La vérification se fait souvent par vidéo et prend de quelques jours à 2 semaines.
  - **Créée le 2026-12-02** par Claude, depuis le Chrome dédié (CDP 9310), compte Google de l'agence. Nom « Agence web », zone Liège, téléphone et site renseignés. La catégorie « Concepteur de sites Web » n'existe pas dans la liste française de Google : la bonne est **« Web design »**. Seule méthode de validation proposée : la vidéo en direct (rue + nom de l'entreprise + preuve de gestion, en une prise). Horaires (9 h–18 h, 7 j/7) et description encore à poser.
  - **Photos des réalisations, prêtes le 2026-12-06** : `_photos-fiche-google-business-2026-12-06/`. On y trouve le meilleur moment de chaque site : montre Méridien 42, burger STACK et pizza. Six vues de plus sont rangées dans `en-plus/`. La pizza vient de `maquette-pizza.mp4` (1440 × 900), car sa source n'est pas sur le Mac. Méridien 42 est une reconstruction de thewatch.60fps.fr : sa légende ne doit jamais le présenter comme un design original.
- Sortlist : la recherche du 2026-11-30 montre sortlist.be sur 26 des 31 pages Google de la carte. Y créer un profil.
- Avis Google : en demander à chaque client livré. Hors Bruxelles, le top 10 de Google Maps tourne autour de 10 à 30 avis.

## Ce que Raji fait lui-même

- Créer le compte Cloudflare et cliquer sur « Autoriser » au `wrangler login`.
- Changer les serveurs DNS chez son registrar.
- Récupérer la clé Web3Forms dans sa boîte mail.
- Accepter les demandes d'autorisation de Claude (installations, mise en ligne).
- Créer et vérifier la fiche Google Business.

## Encore à décider avec Raji

- Les images : ses vraies réalisations, ou des visuels générés (règle du vault : `mcp nanobanana` pour les visuels).
- La direction visuelle.
- Le numéro de téléphone et l'email qui reçoivent les devis.
