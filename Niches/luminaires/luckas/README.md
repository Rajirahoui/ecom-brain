# Luckas, l'assistant du chat Estrora

Luckas répond dans le chat du site à partir des fichiers du dossier `base/`. Il n'invente rien : une question qu'il ne trouve pas part vers contact@estrora.com.

## Ajouter une réponse

1. Ouvrir le fichier du bon thème dans `base/` (livraison, commande, retours, marque, produit, conseil, conversation).
2. Ajouter un bloc :

    ## identifiant-court
    @sujet du sujet en quelques mots   (sert quand Luckas hésite : « Vous parlez du … ou de … ? »)
    - une façon de poser la question
    - une autre façon (en mettre 20 ou plus : SMS, fautes, tournures belges)
    > La réponse, en phrases simples.
    > Une deuxième façon de dire la même chose.

3. Ajouter 3 questions de test dans `banc/questions.md`, écrites autrement que dans la base.
4. Lancer, depuis le dossier Ecom Brain :

    node _Scripts/luckas/compiler.mjs Niches/luminaires/luckas
    node _Scripts/luckas/banc.mjs Niches/luminaires/luckas

5. Si tout passe, demander à Claude de pousser `luckas-base.json` sur le thème.

## Règles

- Jamais de « — », jamais « fournisseur », jamais « n'hésitez pas », pas d'émoji.
- Une donnée produit inconnue reste inconnue : on ne l'écrit pas.
- Les produits : leurs faits sont dans `produits.json`. Une valeur `null` fait répondre « je n'ai pas l'information » avec le mail.
- `questions-sans-source.md` liste les questions fréquentes auxquelles personne n'a encore donné de réponse vraie : c'est là que tes réponses sont les plus utiles.
