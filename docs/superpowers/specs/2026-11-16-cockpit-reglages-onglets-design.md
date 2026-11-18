# Cockpit V3 : Réglages en onglets, pages Mon compte et Équipe (design court)

Validé par Raji le 2026-11-16. Canvas : https://claude.ai/artifact/4ZP1p6xsGnLcy3kpnX6F6F

## Intention

Piloter depuis le Cockpit les outils de la machine (connexions, serveurs MCP, skills) au lieu d'aller dans les fichiers de config, et finir les deux pages du menu compte qui pointaient encore vers Réglages.

## Objectifs

- `Reglages.dc.html` : trois onglets internes, au style « tabs like bookmark » (21st.dev, k3menn) : onglets gris collés, coins hauts arrondis, ligne de base, l'actif en blanc qui recouvre la ligne et se fond dans le contenu.
  - **API** : le contenu actuel (11 connexions, plafonds). Claude passe en abonnement Max avec deux jauges (5 h, semaine), comme la capture Providers, conformément à l'architecture serveur actée (setup-token).
  - **MCP** : champ « lien GitHub ou URL » + Ajouter ; liste des serveurs réels avec état du 16/11, type (http, stdio, plugin), portée, interrupteur.
  - **Skills** : champ lien GitHub + Ajouter, filtre texte, pastilles Projet / Perso / Plugins ; groupes par plugin repliables, interrupteur par plugin et par skill.
- `Compte.dc.html` (nouveau) : profil, sécurité (mot de passe, double facteur, sessions), préférences.
- `Equipe.dc.html` (nouveau) : Raji seul, Propriétaire ; invitation par e-mail ; tableau des 3 rôles et de leurs droits.
- `Sidebar.dc.html` : Mon compte et Équipe pointent vers leurs pages. La carte Équipe sort de Réglages.

## Non-objectifs

- Aucun branchement réel (maquette). Pas d'enveloppe par onglet sur le canvas : les onglets se cliquent dans l'artboard.
- Pas de mobile dédié au-delà des règles `@media` existantes.

## Anti-objectifs

- Aucun faux membre d'équipe, aucun chiffre inventé : compteurs et états viennent de l'état réel du 16/11, sinon `[placeholder]`.
- Aucun secret ni e-mail réel dans la maquette.

## Approches

1. **Un seul `Reglages.dc.html`, onglets en état interne** (retenu) : un fichier, le clic change d'onglet sur place, cohérent avec les autres pages interactives.
2. Trois artboards séparés liés par `href` : chaque onglet visible sur le canvas, mais le cadre et les onglets dupliqués trois fois.
3. Un gabarit piloté par une prop + trois enveloppes : visible et sans duplication, mais trois fichiers de plus pour une maquette.

## Laissé au constructeur

Textes d'aide, ordre exact des listes, dimensions des artboards neufs (1440 de large, hauteur selon contenu).

## Itération 2 (16/11, réponses de Raji)

- L'outil s'appelle **Cortex** ; logo : cerveau de profil en circonvolutions, un seul trait noir, sans tuile (blanc sur fond sombre).
- Onglet API : retour aux lignes simples ; un bouton + par service ouvre une pop-up qui liste ses clés par site et permet d'en ajouter ou d'en retirer. Un service vidé de ses clés repasse « Non branché ».
- MCP : la carte d'ajout disparaît, un + en tête de liste ouvre une pop-up à deux onglets (lien GitHub ou JSON) avec la portée (Local, Perso, Projet), validation avant ajout.
- Équipe : l'invitation passe dans une pop-up ouverte par un +, e-mail validé.
- Skills : ajout inchangé ; inventaire complet des plugins ; filtre et pastille source combinés sans message faux.
- Corrections de relecture : select contrôlés, Prénom éditable, menu compte accessible en mobile, interrupteurs à 3:1, date TrendTrack 15/11.
