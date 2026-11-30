# Cortex : les pages Sites (design)

Date : 30/11/2026. Maquette validée par Raji le même jour, sur le canvas Cortex :
- rangée « Sites (30/11) » ;
- planches `Sites`, `Site`, `SiteCode`, `SitesMobile`, `SiteMobile`.

## Intention

Raji ne trouvait pas le site d'une niche dans Cortex : la toile n'était joignable que par la carte de l'Assistant. Il veut une entrée « Sites » dans la barre latérale, la liste de tous les sites, et pouvoir retravailler un site comme dans Shopify ou Claude Design :
- un clic sur un texte le réécrit ;
- un clic sur le reste (image, bouton, section) le commente.

## Choix de Raji (questions du 30/11)

- La sidebar mène à **tous les sites** : on choisit, puis on voit la vue recommandée (maquette, versions, aperçu Shopify une fois codé).
- **Les deux** : texte réécrit sur place, reste commenté.
- Sans site : « Faire le site avec l'IA » ouvre l'Assistant guidé (partir de zéro ou calquer une boutique).

## Objectifs

- `/sites` : une carte par niche de l'usine, avec vignette, état, versions, changements en attente et action.
  - États : « vN à relire », « Le Mac dessine », « Codé, aperçu », « En ligne », « Pas encore de site ».
  - Les niches abandonnées sont repliées en bas.
- `/sites/<niche>` : la dernière version de la maquette en mode « Retravailler » par défaut.
  - Mode « Toile » : la vue existante.
  - Une fois le code fini : l'aperçu Shopify réel (lien et captures), puis « Retravailler », qui fait une version suivante.
- Retravailler :
  - **texte** : un clic ouvre un éditeur prérempli, posé sur l'élément au bureau, en feuille du bas au téléphone. OK enregistre le changement (avant, après) et montre le nouveau texte dans la planche.
  - **reste** : une bulle de commentaire sur l'élément.
  - Les changements s'empilent à droite, puis partent au Mac en un lot (« Envoyer N changements », c'est la correction existante qui fait la v+1).
- Téléphone 390 : même chose, la planche en pleine largeur.

## Non-objectifs

- Écrire directement dans la planche ou dans Shopify : le vault reste la seule source. Un texte réécrit part au Mac, qui le reprend mot pour mot, et les contrôles de copie restent valables.
- Éditer images, couleurs ou mise en page à la souris : on les commente.
- Publier le thème : jamais sans le SHIP GATE et le GO de Raji.

## Anti-objectifs

- Une planche du Mac qui sort de son cadre isolé, ou un message de la planche cru sans contrôle :
  - le parent n'accepte que les messages de son propre iframe ;
  - les champs sont typés et bornés ;
  - rien n'est injecté en HTML.
- Un changement perdu ou envoyé deux fois.

## Le design

1. **Sélection dans la planche.** La route à jeton injecte, après `__composants.js`, un script de même origine `__retravail.js`.
   - Inactif tant que le parent n'envoie pas `{cortex: "mode", actif: true}`.
   - Actif :
     - il souligne l'élément survolé ;
     - au clic (phase de capture, sans effet sur la planche), il envoie au parent `{cortex: "clic", genre: "texte" | "element", cible, description, texte, rect}` ;
     - `cible` est un chemin CSS calculé depuis `body` (balise et `:nth-of-type`), 500 caractères au plus ;
     - `texte` (2 000 au plus) est le texte actuel de l'élément.
   - Un élément est un « texte » s'il n'a pas d'enfant élément et porte du texte, ou si c'est un titre, un paragraphe, un lien ou un bouton qui ne contient que du texte en ligne.
   - Le parent renvoie `{cortex: "apercu", cible, texte}` pour montrer le nouveau texte. L'aperçu est perdu au rechargement : la liste des changements fait foi.
2. **Données.** `cortex_maquette_commentaires` gagne deux colonnes :
   - `cible`, 500 au plus : `null` pour un commentaire de planche ;
   - `avant`, 2 000 au plus : non `null` pour un texte réécrit, où `texte` porte le nouveau texte.

   Migration `20261218100000_cortex_sites.sql`.
3. **Corrections envoyées au Mac**, une ligne par changement :
   - texte : `Titre (Fichier), texte « avant » [cible] : remplacer mot pour mot par « après ».`
   - élément : `Titre (Fichier), élément « description » [cible] : commentaire.`
   - planche : inchangé.
4. **Pages.**
   - Entrée « Sites » (icône fenêtre) dans le groupe Pilotage, après Niches ; elle est aussi dans la feuille Menu au téléphone.
   - `/sites/<niche>` reprend le chargement de la page toile existante, avec retour « Sites ».
5. **Aperçu Shopify** sur `/sites/<niche>` : la tâche code fille de la dernière version validée, finie, avec `apercuStore` (lien `myshopify.com/?preview_theme_id=`, captures).

## Laissé au constructeur

Les classes CSS, le découpage des composants, et la façon de placer l'éditeur au-dessus de l'iframe (rect multiplié par l'échelle).
