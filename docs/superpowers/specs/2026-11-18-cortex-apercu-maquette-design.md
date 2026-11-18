# Cortex, structure de la maquette sans fausse donnée : design court

Date : 2026-11-18. Demande de Raji : « les pages Ventes, Google, Meta, etc. doivent encore afficher la même chose qu'avant ; quand c'est connecté on voit les vraies données ; en attendant, le client peut voir un aperçu de ce qui sera affiché ».

## Réponses de Raji (questions du 18/11)
- **Forme** : « exactement les mêmes que la maquette sur toutes les pages » : Recherche, Ventes (« il manque des colonnes »), SEO, Contenu (ce qu'il y a sous le calendrier), Google, Meta, Créas, Actions. « Mais sans fausse donnée, et dire ce qu'il manque à connecter. »
- **Mélange de sources** : bloc par bloc. Chaque carte montre le vrai dès que sa source est branchée, son cadre vide sinon.
- **Blocs retirés des pages mixtes** : ils reviennent partout (Search Console dans Contenu, Google Ads et Ship gate dans la fiche niche, « 7 derniers jours » sur l'accueil…).

## Approches
1. **Retenue : la structure exacte de la maquette, valeurs vides.** On reprend le JSX de 89a0a16 (le portage fidèle de la maquette V3), avec les mêmes cartes, titres, libellés de KPI, colonnes, courbes et filtres. Chaque valeur inventée est remplacée par un vide honnête (« — », un tableau sans ligne, une courbe sans barres). Chaque bloc porte une ligne « À brancher : <source> » avec un lien vers Réglages.
2. Écartée : la maquette avec ses chiffres d'exemple, étiquetés « Exemple ». Raji a dit « sans fausse donnée ».
3. Écartée : la maquette floutée derrière une carte. Ce n'était pas « exactement la maquette ».

## Le design
- **Un composant partagé** : un cadre « À brancher » par bloc. Il nomme la source manquante (Shopify, Search Console, Google Ads, Meta Ads, Merchant Center, GA4, note du vault) et ce qu'elle remplira, avec un lien vers Réglages. Il est posé dans le bloc lui-même, sans remplacer l'écran entier.
- **Vide honnête** :
  - KPI à « — » ;
  - tableaux avec leurs en-têtes de colonnes de maquette et une ligne vide qui dit la source ;
  - courbes avec leurs axes, sans barres.

  Aucun chiffre, nom de campagne, produit ou date inventé.
- **Contrôles** :
  - les filtres et sélecteurs de période qui agissent sur du vrai marchent ;
  - ceux d'un bloc non branché sont désactivés, avec un title qui dit pourquoi ;
  - aucun bouton actif qui ne fait rien (règle zéro faux contrôle).
- **Bloc branché** : ses données réelles via les connecteurs existants (Shopify Admin dans `src/lib/integrations/shopify.ts`, vault). Une colonne de maquette que la source branchée ne fournit pas reste dans le tableau, vide, avec la source qui la remplira.
- **Pages** : toutes celles de l'inventaire, sauf Réglages et l'Assistant (`.superpowers/apercu/inventaire.md` du worktree `ecom-cockpit-apercu`).

## Laissé au constructeur
Le découpage des fichiers et le texte exact de chaque ligne « À brancher ». Ce texte est court, en français, sans tiret cadratin, et nomme la source et ce qu'elle apportera.
