# Cortex : « Rédiger » en un clic et fenêtres de progression (design court)

Demande de Raji (06/12) : sur la page Sujets, un clic lance directement la préparation et la rédaction ; sur « Rédiger » et « Proposer d'autres sujets », une fenêtre dans la DA montre ce que Cortex fait pendant la recherche, au lieu d'attendre sans savoir. Maquette validée (« ok valide, code-le ») : artefact 7769a7b1-b6e1-4684-8406-52b6595f76d0, planches Main, Proposer, Fins.

## Approches

1. **Progression réelle** (retenue). Rédaction : le navigateur pilote déjà chaque étape (`suivreRedaction`), la fenêtre affiche ces étapes. Proposer : `planDeDemarrage` écrit son avancée (étape, rapports, idées) dans `demarrage.encours`, lue par une route GET sondée toutes les 1,5 s pendant l'action.
2. Progression simulée au chronomètre. Écartée : un faux état, interdit dans Cortex.
3. Fenêtre sans étapes (« Cortex cherche… » seul). Écartée : c'est l'attente « dans le vent » que Raji refuse.

## Décisions

- **Rédiger** (une ligne de sujet, statut `propose`, `a_preparer` ou `pret`, sans article vivant) : action `redigerSujetAction(id)` → `redigerSujet(id)` dans `lib/propositions/gestes.ts`. `pret` : lance directement. Sinon prépare (fiche existante si le type est posé, défauts de la niche sinon, comme `validerSujet`), puis lance si le sujet est prêt. Sinon rend `{ statut, ecarts }` sans lancer.
- L'action ne rafraîchit pas la page : la fenêtre pilote la rédaction seule. À la fermeture (« Continuer en arrière-plan », croix, Échap), elle s'arrête et `router.refresh()` : la ligne et son `SuiviRedaction` prennent le relais. Jamais deux pilotes à la fois.
- Étapes affichées : « Préparer la fiche et lire Google » (une seule étape : l'action ne donne pas d'avancée intermédiaire), puis Recherche, Brief, Rédaction, Critique, Qualité, Couverture (les `ETAPES` réelles, sans `fini`).
- Fins de la rédaction : relecture prête (lien vers Relecture), partie au Mac (« Confiée à Claude Code »), échec ou erreur (message réel), limite d'appels (« continue en arrière-plan »), sujet bloqué par un écart (« À toi de trancher » : les écarts bloquants, « Ouvrir la fiche »), analyse Google occupée (« Réessayer »).
- Ligne : un seul bouton « Rédiger » (encre) et un lien « Modifier la fiche » qui ouvre le formulaire existant. « Rédiger » reste derrière `PorteUbersuggest`.
- **Proposer** : étapes Lire ta boutique, Lire le BRIEF et la veille, Chercher chez Ubersuggest (n / 12 rapports, barre), Contrôler chaque idée. Nombre d'idées de mots-clés trouvées, sans puces. `encours` daté ; plus vieux que 330 s, il est ignoré ; effacé à la fin, succès ou erreur.
- Fins de Proposer : « N sujets proposés » (Fermer, Voir les sujets), aucun sujet retenu, passage partiel, interrompue (message réel, Réessayer).
- Fenêtre commune `FenetreTravail` sur `Fenetre` (Échap, focus piégé, aria-modal) : mascotte `reflechit` pendant, `termine` à la fin, barre de segments, liste d'étapes fait / en cours / à venir, pied.
- Copie : zéro cadratin ; « la rédaction continue » seulement là où c'est vrai (la ligne reprend le pilotage).

## Laissé au constructeur

Noms de classes CSS, découpage fin des composants, libellés secondaires.
