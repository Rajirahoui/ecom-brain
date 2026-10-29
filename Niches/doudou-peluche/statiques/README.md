# Statiques Meta Calinuage (24/10)

Trois images 1080 × 1350, une par angle du BRIEF § 3. Aucune pub n'est créée : c'est Raji qui lance. Titre posé par code (Fraunces du site), photo générée avec un vrai produit du catalogue.

| Fichier | Angle | Titre de l'image | Texte principal | Titre de la pub | Page de destination |
|---|---|---|---|---|---|
| `meta-cadeau.png` | Le cadeau adopté | Ses yeux. Ce moment. | Le paquet s'ouvre, ses yeux brillent, et il ne le lâche plus. Des peluches toutes douces à offrir, livraison offerte. | Le cadeau qu'il ne lâchera plus | `/products/peluche-ours-beige-tout-boucle` |
| `meta-double.png` | En double | Jamais sans lui. | Doudou oublié à la crèche ? Son jumeau l'attend à la maison. Formule 1 + 1 : 5 € de moins sur le second. | Un doudou, et son jumeau | `/products/doudou-plat-lapin-tetes-d-ours` |
| `meta-soir.png` | Le rituel du soir | Bonne nuit, loulou. | Le câlin du soir, le gardien de ses nuits. Peluches toutes douces, livraison offerte, retours 14 jours. | Le câlin du soir | `/products/peluche-chien-westie-42-cm` |

## Répliques concurrents (29/10)

Six statiques calquées sur les statiques réellement actives des vendeurs de peluches (modèles dans `refs/ads-concurrents/`). Formules de texte relevées sur le marché : question d'ouverture, « Pas X. Mais Z. » (contre Keep'Love), bullets de réassurance. Aucune pub n'est créée : Raji valide puis lance.

| Fichier | Type (modèle) | Titre de l'image | Texte principal | Titre de la pub | Destination |
|---|---|---|---|---|---|
| `meta-callouts.png` | features (Corolle) | Pour toute une vie. + 3 pastilles | Vous cherchez un vrai cadeau de naissance ? Pas un vêtement trop petit dans 3 mois. Un nounours au poil bouclé tout doux, qu'on garde toute une vie. Livraison offerte. | Le cadeau qu'on garde | `/products/peluche-ours-beige-tout-boucle` |
| `meta-heros.png` | émotion (Jellycat avion) | Aussi doux qu'un câlin. | Aussi doux qu'un câlin. Des peluches toutes douces qui deviennent vite le compagnon préféré. Livraison offerte, retours 14 jours. | Aussi doux qu'un câlin | `/products/peluche-singe-rouge-a-longs-bras` |
| `meta-jumeau.png` | deal réel (Kaloo retarg + post-it 055) | post-it : Le jumeau à −5 € | Doudou perdu, soirée de larmes ? Son jumeau l'attend à la maison. Formule 1 + 1 : 5 € de moins sur le second doudou. | Un doudou, et son jumeau | `/products/doudou-plat-lapin-tetes-d-ours` |
| `meta-collection.png` | collage (Jellycat flat-lay) | Un câlin pour chacun. | Du requin rigolo au nounours classique : une peluche pour chaque enfant. Toutes douces, livraison offerte. | Un câlin pour chacun | `/collections/peluche` |
| `meta-coffret.png` | cadeau (Béké-Bobo boîte kraft) | Prêt à offrir. + Livraison offerte | Un cadeau de naissance prêt à offrir : le doudou et sa couverture toute douce, assortis. Livraison offerte. | Prêt à offrir | `/collections/coffret-naissance` |
| `meta-banc.png` | native (forme Lapetitenuit, sans faux personnage) | aucun texte | Vous connaissez ce moment. Le sac vidé deux fois, les poches, la voiture : le doudou n'est nulle part, et la soirée s'annonce longue. Un doudou, ça ne se remplace pas. Sauf si le même, exactement, attend sagement à la maison. C'est pour ça que nos doudous se prennent aussi en double : 5 € de moins sur le second. Doudous tout doux, livraison offerte, retours 14 jours. | Le jumeau qui sauve la soirée | `/products/doudou-plat-lapin-tetes-d-ours` |

Gates avant lancement : aucune femme à l'image, produit fidèle au catalogue, offre affichée réelle et permanente, zéro compte à rebours. `meta-coffret` ne part en pub que si le coffret expédié contient une vraie boîte prête à offrir. `meta-banc` : la copy ne joue aucun personnage, elle parle au parent en 2e personne.

Qamar 055 à l'exploitation : un prospect voit l'ad ~7 fois ; itérations majeures seulement (changer headline ou prix, pas le fond, sinon Andromeda compte une duplication) ; veille concurrentielle hebdo ; le retargeting packshot + prix (format Kaloo) viendra après les premières ventes.

Régénérer : `python3 statiques.py --bases` (img2img ChatGPT, saute les bases déjà là), `python3 statiques.py --collection` (collage par code), puis `python3 statiques.py --rendre`.

À mesurer (synthèse wiki « Statique gagnante e-commerce ») : CTR et coût par clic par angle ; CTR faible = l'accroche rate, CTR fort sans vente = la page ou l'offre ; renouveler tous les 20 à 30 jours.
