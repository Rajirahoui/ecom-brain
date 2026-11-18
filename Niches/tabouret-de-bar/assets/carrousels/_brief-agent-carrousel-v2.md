# Brief — un carrousel v2 « Le Tabouret de Bar », de bout en bout, pour UN modèle

Tu fais UN carrousel produit de 12 images pour la boutique Shopify « Le Tabouret de Bar » (le-tabouret-de-bar.com) et tu le mets en ligne sur la fiche d'origine du modèle. Raji (le propriétaire) a validé le rendu sur un essai et a demandé la génération automatique de tous les modèles : tu n'as aucune question à lui poser. Décide selon ce brief et note tes décisions dans le README.

Tes paramètres (temu, slug, handle, gid, décor, dossier de travail) sont dans le message qui t'a lancé.

## 1. Lis d'abord (dans cet ordre)

1. Le modèle à reproduire, fait le 17-11 : `Niches/tabouret-de-bar/assets/carrousels/tabouret-tissu-lin-gris-clair-v2/`
   - `README.md` : ce qui est attendu, image par image ;
   - `_travail/ecrire_prompts.py` : structure EXACTE des 11 prompts. Tu ne changes que le bloc produit (PRODUIT, DOS, FINI), la matière de l'image 4, le décor et les références ;
   - génération : voir § 4 (kit Codex du rouge) ;
   - `_travail/cotes.py`, `_travail/guide_hauteurs.py`, `_travail/carte_avis.py` : images 3, 5 et 12.
   - `planche-contact.jpg` : le rendu attendu.
2. Le gabarit et ses règles : `~/.claude/projects/-Users-redle-Desktop-Ecom-Brain/memory/carrousel-tabouret-v2-gabarit.md`.
3. Ton décor : la ligne de ton code (D1 à D27) dans `Niches/tabouret-de-bar/Décors — bibliothèque (d'après Maison Pavane).md`. Reprends son texte anglais dans le bloc DECOR et ajoute toujours : une prise murale française (« one white French wall socket (round, with two round holes, European style) »), deux objets au plus sur le plan, aucune nourriture. Si le décor n'a pas d'îlot (table, comptoir), adapte la composition de l'image 1 et de l'image 12 à ce meuble, comme pour D4 dans le gris.
4. Les données du modèle : `Niches/tabouret-de-bar/refs/temu-<temu>/` (`fiche.md`, `fiche.json`, `avis.json`, `avis.md`, `galerie/`, `detail/`, `avis-photos/`) et `Niches/tabouret-de-bar/fiches-produits/<slug>.json` (titre, `caracteristiques`, `alts` actuels).

## 2. Dossier

Crée `Niches/tabouret-de-bar/assets/carrousels/<slug>-v2/` avec `refs/`, `prompts/`, `_travail/`. Copie le kit du gris dans `_travail/` et corrige le chemin `D=` de `generer_web.sh`.

Références (comme le gris) : `refs/1-produit-fournisseur` (meilleure vue nette du fournisseur, sans texte si possible), `refs/2-…` et `refs/3-…` (photos de clients du MÊME modèle, de préférence du même coloris : vraie couleur, coutures, profil), `refs/4-client-dos` (vue de dos réelle), `refs/5-cotes-fournisseur` (image de la galerie avec les cotes), `refs/6-client-matiere`. Regarde les photos avant de choisir (planche contact avec PIL). Ne joins jamais les images v1 ni les photos de Maison Pavane.

## 3. Cas particuliers (décisions déjà prises, applique-les)

- **Pas de photo client** : prends les photos du fournisseur pour la couleur et les détails (galerie, detail).
- **Pas de vue de dos réelle** (ni client ni fournisseur) : pas de dos inventé (consigne de Raji, 17-11). Les images 9 et 10 deviennent deux AUTRES POSITIONS du tabouret entier, sur fond blanc, prises parmi les angles visibles dans les photos réelles et qui ne montrent pas l'arrière : par exemple trois-quarts avant depuis l'autre côté (l'image 11 est tournée à gauche, celle-ci à droite), profil droit, ou vue de face légèrement plongeante qui montre le dessus de l'assise. L'image 10 peut être un gros plan d'une de ces positions, coupé à gauche comme le gabarit. Garde des noms numérotés 09-… et 10-….
- **Tabouret sans dossier** : l'image 7 devient un gros plan de l'assise ; les vues de dos restent des vues de l'arrière du tabouret.
- **Hauteur fixe** : le guide (image 5) n'a qu'un panneau, celui du plan qui va avec l'assise. Règle : comptez 25 à 30 cm entre l'assise et le dessus du plan (assise vers 60-65 cm : îlot de 90 cm ; assise vers 75-80 cm : table haute de 105 cm). La phrase du bas dit la hauteur d'assise du modèle et le plan conseillé. Recentre le panneau seul sur la planche.
- **Réglable** : deux panneaux comme le gris, avec la vraie plage du modèle (si elle ne monte pas assez pour une table haute, mets le panneau que la plage permet, comme le noir pivotant : « Bar 100 cm »).
- **Image 12** : un VRAI avis de ce modèle (même fiche Temu), en français, 4 ou 5 étoiles, de préférence du même coloris. Il doit parler du produit (beau, fidèle aux photos, montage facile, bonne qualité, confortable). Mots inchangés, coupe avec […] permise. Étoiles et citation seulement : ni nom, ni date, ni modèle. Rien qui nomme Temu, un fournisseur, la livraison ou le prix. **S'il n'existe aucun avis qui convient** : pas d'avis, pas de carte (consigne de Raji, 17-11). L'image 12 devient une 2e photo en situation, sans aucun texte. Mêmes décor et produit que l'image 1, autre cadrage (un seul tabouret de trois-quarts près du meuble, ou les deux vus d'un autre angle). Nomme-la `12-situation.png`.
- **Lot de 4** : l'image 1 montre quand même deux tabourets (gabarit).
- **Cotes (image 3)** : valeurs du fournisseur seulement (fiche, galerie). Jamais de « Ø ». Mesure les coordonnées sur la base générée (balayage des lignes non blanches, comme le gris). Ne trace pas une valeur qui ne se lit pas sur la vue.

## 4. Génération

- **Moteur principal : Codex** (sans fenêtre). Copie `Niches/tabouret-de-bar/assets/carrousels/tabouret-simili-rouge-reglable-v2/_travail/generer_codex.sh`, corrige `D=`, `R3` et les noms d'images, puis lance au plus deux files en parallèle. Le script appelle `_Scripts/codex_image_cli.sh` avec un garde-temps de 7 min et une seule relance. Il sort avec le code 3 en cas de quota.
- **Depuis le 18-11, prends plutôt `tabouret-transparent-pieds-chromes-66-cm-v2/_travail/generer_codex.sh`.** La synchro git du vault (`pull --rebase --autostash`) peut recréer un dossier v2 en pleine génération ; une file lancée par `cd "$D"` avec des chemins relatifs reste alors dans l'ancien dossier supprimé, et toutes ses générations suivantes échouent. Ce script travaille en chemins absolus, avec les sorties et les journaux dans ton dossier de travail du scratchpad (`SORTIES`), et ne copie l'image dans le dossier v2 qu'une fois finie. Corrige `D=`, `SORTIES=`, les références et les noms.
- **Secours : ChatGPT web**, seulement si Codex répond « usage limit ». Le Chrome invisible du robot (port 9444) a saturé le 17-11 vers 11 h 33 : plus de composeur, connexions qui expirent. Prends la version corrigée du script : `tabouret-simili-rouge-reglable-v2/_travail/gpt_image_web.mjs`, qui referme son onglet même en cas d'erreur. D'autres agents utilisent ce Chrome : n'ouvre que tes propres onglets, ne ferme jamais un onglet qui n'est pas à toi, jamais `browser.close()`.
- Si les deux moteurs sont bloqués, arrête-toi et rapporte où tu en es.
- Les scripts PIL tournent avec `python3` (pas `python3 -I` : PIL est dans le site utilisateur). Polices : `/private/tmp/claude-501/-Users-redle-Desktop-Ecom-Brain/d6f86e86-f8d4-4578-bb6c-e27e1ccaca76/scratchpad/fonts` (`DMSans.ttf`, `Gloock-Regular.ttf`).

## 5. Contrôle de CHAQUE image (regarde-la, zoome si besoin)

Refais une image (2 essais en plus au plus, en corrigeant le prompt) si :
- le produit n'est pas fidèle (forme, couleur, matière, nombre de pieds, accoudoirs, levier, repose-pieds, socle) ;
- il y a une vue sur l'extérieur (fenêtre sur dehors, balcon, ciel, jardin), une personne, un texte, un logo, de la nourriture, une bouteille d'alcool ;
- une prise murale visible n'est pas française (une prise ronde avec des griffes de terre en haut et en bas est allemande : refuse-la aussi). Si deux essais ratent encore la prise, remplace la prise seule en PIL par une prise française bien dessinée d'une autre image du même décor, comme `tabouret-velours-noir-accoudoirs-60-cm-v2/_travail/prise_francaise.py`, et note-le dans le README ;
- le décor est vide (il doit être habillé) ou le produit n'est pas bien visible (image 1 : les deux tabourets entiers, environ 60 % de la largeur) ;
- les cadrages imposés ne sont pas respectés (profil strict pour 6, coupe à droite pour 7, à gauche pour 10, centre vide pour le fond de 12).

## 6. Mise en ligne

1. Sauvegarde des photos actuelles : la requête GraphQL `product(id){handle media{nodes{id alt status ... on MediaImage{image{url}}}}}`, écrite en JSON dans `/private/tmp/claude-501/-Users-redle-Desktop-Ecom-Brain/d6f86e86-f8d4-4578-bb6c-e27e1ccaca76/scratchpad/sauvegarde-produit/<slug>-v1-medias.json`. Utilise le module `_Scripts/shopify_admin.py` (`sa.assert_shop()`, `sa.gql(...)`) via `sys.path.insert`.
2. 12 JPEG qualité 86 nommés `<handle>-<NN-nom>.jpg` dans `<dossier de travail>/jpg/`, et 12 textes alternatifs en français dans `<dossier de travail>/alts.json`. Prends ceux du gris comme modèle : descriptifs, sans bourrage, avec la matière, la couleur et la vue.
3. `python3 /private/tmp/claude-501/-Users-redle-Desktop-Ecom-Brain/d6f86e86-f8d4-4578-bb6c-e27e1ccaca76/scratchpad/outils/carrousel_un.py <gid> <dossier>/jpg <dossier>/alts.json`. Le script ajoute les 12 images, attend qu'elles soient prêtes, puis retire les anciennes. Il échoue si on ne lui donne pas exactement 12 images.
4. Vérifie en ligne, avec UNE requête curl simple (sans faux User-Agent, Shopify renvoie 429 sinon) : `curl -s https://le-tabouret-de-bar.com/products/<handle>.json`, nombre d'images = 12 et premier texte alternatif = le tien.
5. Dans `fiches-produits/<slug>.json` : mets `carrousel` à `<slug>-v2` et `alts` à ta liste. Réécris le fichier avec `json.dumps(d, ensure_ascii=False, indent=1)`, en gardant le saut de ligne final s'il existait (sinon le diff explose).
6. `planche-contact.jpg` (4 × 3) et `README.md` dans le dossier v2, sur le modèle du README du gris :
   - frontmatter ;
   - décor ;
   - tableau des références ;
   - moteur ;
   - tableau de contrôle des 12 images ;
   - avis retenu (n°, coloris, étoiles, citation) ou raison du remplacement ;
   - section « En ligne sur Shopify (2026-11-17) ».

## 7. Interdits

- Ne touche pas au thème, aux prix, aux textes, aux autres produits ni aux copies.
- Ne touche pas aux fichiers partagés : table des décors, `📜 Journal sessions.md`, `🗂️ DASHBOARD.md`, la mémoire. C'est l'agent principal qui les met à jour.
- Pas de git (la synchro est automatique).
- Ne lance pas d'autres agents.
- Aucun identifiant ni secret dans le vault.

## 8. Rapport final (ta dernière réponse, en français, court)

- slug, décor, statut (en ligne / bloqué à l'étape X) ;
- références utilisées (fichier source de chacune) ;
- image 12 : avis retenu (n°, coloris, citation exacte) ou « situation » et pourquoi ;
- cas particuliers appliqués (hauteur fixe, sans dossier, dos remplacé…) ;
- images refaites et pourquoi ; défauts connus qui restent ;
- vérification en ligne (nombre d'images, premier alt) ;
- moteur utilisé, et si un quota a été touché.
