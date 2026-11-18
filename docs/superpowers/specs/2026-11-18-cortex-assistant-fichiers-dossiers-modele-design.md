# Cortex Assistant : fichiers, dossiers, choix du modèle, mobile (design court)

Date : 18/11/2026. Ce que Raji a demandé : « ajouter des photos, un fichier ; dans l'arborescence des dossiers, créer une architecture de dossiers (séparer par exemple avec Calinuage), optimiser avec des dossiers et des fichiers, les nommer en les regroupant selon ce que la personne veut ; supprimer "Entrée pour envoyer, Maj+Entrée pour aller à la ligne" ; choisir le modèle IA, avec un mode auto ; optimiser le format mobile ».

## Choix de Raji
- **Fichiers joints** : photos (JPG, PNG, WebP), PDF, texte (TXT, CSV, MD), environ 10 Mo par fichier. Ils sont gardés avec la conversation dans un stockage privé, et restent visibles quand on rouvre le fil.
- **Dossiers** : les trois options.
  - Arborescence libre : niveaux illimités ; renommer ou supprimer un dossier ; renommer une conversation ; la déplacer, y compris par glisser-déposer.
  - Fichiers dans les dossiers : l'Assistant les lit dans toutes les conversations du dossier.
  - Rangement automatique : à la première réponse, l'Assistant nomme la conversation et la range dans le dossier qui convient, ou propose d'en créer un. On peut toujours déplacer ou renommer ensuite.
- **Modèle** : un sélecteur avec Auto, Fable 5.2, Opus 5.5, Sonnet 5.5 et Haiku 5.5.
  - Auto choisit à chaque message : Sonnet 5.5 pour une question simple, Opus 5.5 dès qu'il y a un fichier, une action d'écriture dans le vault ou une demande longue.
  - Le modèle utilisé s'affiche sous chaque réponse.
- La ligne d'aide « Entrée pour envoyer… » est supprimée. Le comportement des touches reste le même.

## Approches
1. **Retenue : stockage Supabase privé et blocs base64 côté serveur.**
   - Les fichiers vont dans un bucket privé Supabase Storage, servi par la clé `service_role` seulement, et sont décrits dans une table `cortex_fichiers`.
   - Le serveur relit chaque fichier et l'envoie à Claude en bloc `image` ou `document` base64. Le cache de prompt évite de repayer l'historique.
   - En local, les fichiers vont dans `~/.cortex/fichiers`.
2. Écartée : la Files API d'Anthropic. Elle ajoute un second stockage à synchroniser, alors qu'il faut de toute façon garder le fichier chez nous pour l'afficher.
3. Écartée : fichiers dans le navigateur seulement. Ils seraient perdus au rechargement et absents des autres appareils.

## Règles
- **Accès** :
  - chaque fichier appartient à un utilisateur ; aucune lecture d'un fichier d'un autre ;
  - le type est vérifié par son contenu (octets magiques), pas seulement par l'extension ;
  - la taille est bornée côté serveur ;
  - le nom est nettoyé ;
  - aucune URL publique.
- **Fichiers de dossier** : ceux du dossier et de ses parents sont envoyés dans le contexte de chaque message du fil. Un budget total est borné, et ce qui dépasse le budget est dit clairement, sans troncature muette.
- **Mode Auto** : choix déterministe, sans appel supplémentaire. Le rangement automatique, lui, fait un petit appel Haiku 5.5 en sortie structurée, après la première réponse.
- **Mobile, en 390 px** :
  - la saisie est collée en bas, au-dessus du clavier et de la barre d'onglets ;
  - les dossiers s'ouvrent en tiroir ;
  - pièces jointes et sélecteur de modèle sont accessibles au pouce ;
  - aucun débordement horizontal.
