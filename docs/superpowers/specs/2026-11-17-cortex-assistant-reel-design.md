# Cortex, Assistant réel : design court

Date : 2026-11-17. Demande de Raji : « l'assistant c'est du texte mocké, je veux que le chat fonctionne, qu'on puisse envoyer avec Entrée et que ⌘K fonctionne ». Choix de Raji : **lire et agir**. Dépôt `~/Documents/ecom-cockpit`, main `89a0a16`. Réglages n'est pas dans ce lot : une autre session le rend réel (plan `2026-11-17-cortex-etat-outils.md`).

## Approches
1. **Retenue : API Anthropic côté serveur.** Une route Next appelle l'API Messages en flux (SSE), et la boucle d'outils tourne sur le serveur avec les fonctions du vault qui existent déjà. Clé `ANTHROPIC_API_KEY` dans Netlify, payée à l'usage.
2. Écartée : l'abonnement Max de Raji. Il ne sert pas une application en ligne.
3. Écartée : un chat en lecture seule. Raji veut qu'il agisse.

## Le design
- **Modèle** : `claude-opus-5-5`, le plus capable. Cache de prompt sur le système et sur les définitions d'outils.
- **Route** `POST /api/assistant` : réservée aux sessions, et la route revérifie `utilisateurCortex`. Elle reçoit une conversation et un message, puis renvoie en flux le texte et les cartes d'action. Sans clé, elle refuse avec un message clair (« Clé Anthropic absente : ajoute ANTHROPIC_API_KEY dans Netlify. ») et le bouton Envoyer est désactivé. Jamais de fausse réponse.
- **Outils, version 1** :
  - `lister_niches` ;
  - `lire_note(chemin)` ;
  - `chercher(texte)` ;
  - `lister_taches` ;
  - `cocher_tache(niche, index, fait)` ;
  - `creer_note(chemin, contenu)` : une nouvelle note seulement, jamais d'écrasement. Refusée dans `.obsidian/`, `_Scripts/`, `.claude/` et `raw/`, et hors du vault.

  Chaque outil passe par les fonctions du vault déjà en place, qui gardent leur contrôle de version. Chaque action s'affiche dans le fil comme une carte (« Tâche cochée : … », « Note créée : … »).
- **Conversations gardées** : table Supabase `cortex_conversations` par utilisateur en mode hébergé, sur le même régime RLS que les autres tables. En local, des fichiers JSON dans `~/.cortex/conversations/`. La liste des fils, la reprise d'un fil et la suppression sont réelles. Tout le texte mocké de la maquette est retiré.
- **Saisie** : Entrée envoie, Maj+Entrée passe à la ligne, Échap arrête la génération. Le bouton Arrêter est réel.
- **⌘K / Ctrl+K partout** : une palette dans le Shell. On y tape pour aller à un écran, ou on choisit « Demander à l'assistant : … », qui ouvre un nouveau fil et l'envoie. Échap ferme la palette. Le badge ⌘K de l'accueil ouvre la même palette.
- **Erreurs** : le quota dépassé, la clé refusée ou une coupure sont dits tels quels dans le fil.

## Laissé au constructeur
Le découpage des fichiers, le format exact du flux, le faux serveur Anthropic de l'e2e et le texte du prompt système. Ce dernier est court et en français : il décrit Cortex et le vault, et dit de ne rien inventer.
