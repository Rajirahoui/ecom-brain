# Pubs qui durent : sacs de transport pour chat

Relevé du **2026-10-29**, fait pour le-sac-chat.com. Sources : bibliothèque publicitaire Meta (sans compte) et Centre de transparence publicitaire Google (région France). Chrome sans fenêtre lancé pour l'occasion, IP belge, aucun VPN, aucune pub cliquée, aucune boutique Shopify ni Amazon ouverte. Les textes et images relevés servent à l'analyse : on ne les copie pas.

## En bref

- **En France, presque personne ne tient une pub de sac pour chat dans la durée sur Meta.** Les recherches françaises ne sortent que 4 pubs de vendeurs actives depuis 60 jours ou plus, chez deux annonceurs : **Weloca** (sac bandoulière chien et chat : 136 j, 111 j, et 87 j via une page nommée « Europe 1 ») et **Cabaïa** (88 j, lancement de sa gamme). La seule autre pub française de plus de 60 jours est un catalogue (PetNov, 265 j). Les autres annonceurs français ont démarré il y a moins de 3 semaines, et plusieurs utilisent les mêmes vidéos fournisseur.
- **Les pubs qui durent sont surtout américaines** : Travel Cat (yourcatbackpack.com) fait tourner 18 pubs (sacs à dos, plus un abri de voiture) depuis 178 à 298 jours, Pet family 318 j, Laipaw 273 j, Pawveras 149 j, Tuft & Paw 148 j, Tavo 141 j. Kitastic est plus récent (65 j) mais pousse 56 versions de la même pub. En Europe hors France : Explorepets (Pays-Bas) 219 j, Weloca en Italie 190 j, Sweet Animal (Italie) 160 j.
- **L'angle qui dure le plus, pondéré par la longévité, est « balade / aventure »** (38 % des jours cumulés des pubs longues), devant **« gros chat / espace, confort »** (17 %) et **« ton chat déteste sa caisse : ce n'est pas sa faute »** (10 %). Vu par annonceur, et non par pub, les angles se resserrent : balade 18 %, espace 14 %, design 13 %, stress du véto 10 %, sécurité en voiture 10 %.
- **Ce qu'on ne voit pas en France et qui tient ailleurs** : l'aventure et la sortie « enrichissement » (US), le gros chat et l'espace (US), l'objection « mon chat déteste sa caisse » retournée (US, et chez des vétérinaires à domicile en Espagne depuis 91 et 111 jours), le voyage en avion (US), la sécurité en voiture « crash-test » (US). L'Italie teste l'espace et la caisse détestée depuis 44 jours.
- **Ce qui est déjà encombré en France** : « emmenez-le partout, mains libres » avec un sac bandoulière ou ventral. Six nouveaux annonceurs depuis le 8 octobre, aucun n'a encore fait ses preuves.
- **Google Shopping en France** : sur 15 domaines, un seul montre un sac pour chat dans ses annonces visibles : **Chatounette** (annonce lancée le 10-04-2024, 5 à 6 millions d'affichages en France). Sa vignette montre un **sac porté** en bandoulière avec deux chatons dedans. Les autres boutiques chat poussent des niches et des fontaines, avec des **scènes d'intérieur et un chat** : c'est la vignette qui domine. Huit des domaines n'ont aucune pub Google en France sur 30 jours.

## 1. Méthode

### Meta Ad Library

- URL de base : `https://www.facebook.com/ads/library/?active_status=active&ad_type=all&country=<PAYS>&is_targeted_country=false&media_type=all&q=<mot-clé>&search_type=keyword_unordered`. La bibliothèque trie par impressions, de la plus vue à la moins vue.
- Quand une recherche dépassait ce que j'ai lu (US, « sac chat »), je l'ai refaite avec le filtre de dates `start_date[max]=2026-08-30`. Ce filtre ne garde que les pubs actives diffusées avant le 30 août, donc celles de 60 jours ou plus. Toutes les dates renvoyées étaient bien antérieures au 30-08.
- Les données (date de début, nombre de versions, format, texte, titre, CTA, lien) viennent des réponses JSON de la page elle-même. Formats : « dynamique (DCO) » = Meta assemble plusieurs images et textes ; « catalogue (DPA) » = annonce de catalogue produit. Quand la 1re ligne du texte fait tout un paragraphe, elle est coupée après une ou deux phrases, signalé par « […] ». Le premier visuel a été regardé sur l'image d'aperçu (affiche de la vidéo ou 1re image), voir `planches/`.
- **Groupe** : une carte de la bibliothèque. **Versions** : le « X annonces utilisent ce contenu ». **Pub (concept)** : même annonceur, même titre, même première ligne. Plusieurs groupes identiques sont fusionnés, et la durée retenue est celle du groupe le plus ancien.
- **Longévité** : jours entre la date « Diffusion commencée le » et le 2026-10-29. « Longue » = 60 jours ou plus, soit un début au plus tard le 2026-08-30.
- **Tri** : sont gardées les pubs de vendeurs de sacs ou de transport pour chat (ou chien et chat). Sont écartés les produits hors sujet (litière, croquettes, harnais, poussettes, tentes, peluches, livres…). Les **témoins** sont des annonceurs qui ne vendent pas de sac mais vendent la peur de la caisse ou du véto (vétérinaires à domicile, calmants). Je les note à part, sans les compter dans les angles.

| Pays | Mot-clé | Résultats annoncés | Groupes lus | Lecture complète | Remarque |
|---|---|---|---|---|---|
| FR | « sac à dos chat » | 187 | 185 | oui |  |
| FR | « sac de transport chat » | 42 | 36 | oui |  |
| FR | « sac transport chat » | 42 | 36 | oui |  |
| FR | « sac chat » | 1375 | 185 | non (tri par impressions) | variante ajoutée |
| FR | « sac chat » | 311 | 185 | non (tri par impressions) | variante ajoutée, filtre « diffusée avant le 30-08 » |
| FR | « sac de transport animaux » | 71 | 66 | oui | variante ajoutée |
| FR | « sac hublot chat » | 2 | 2 | oui | variante ajoutée |
| DE | « Katze » | 7461 | 38 | non (tri par impressions) | contrôle : la recherche marche |
| DE | « Katzenrucksack » | 0 | 0 | oui |  |
| DE | « Katzentransporttasche » | 0 | 0 | oui |  |
| DE | « Katzentasche » | 0 | 0 | oui | variante ajoutée |
| DE | « Rucksack Katze » | 10 | 10 | oui | variante ajoutée |
| DE | « Transporttasche Katze » | 5 | 5 | oui | variante ajoutée |
| ES | « mochila gato » | 48 | 45 | oui |  |
| ES | « transportín gato » | 59 | 54 | oui |  |
| ES | « mochila para gatos » | 10 | 9 | oui | variante ajoutée |
| IT | « trasportino gatto » | 34 | 34 | oui |  |
| IT | « zaino gatto » | 23 | 22 | oui |  |
| IT | « borsa trasporto gatto » | 10 | 10 | oui | variante ajoutée |
| NL | « kat » | 6583 | 49 | non (tri par impressions) | contrôle : la recherche marche |
| NL | « draagtas kat » | 0 | 0 | oui |  |
| NL | « kattentas » | 0 | 0 | oui |  |
| NL | « reistas kat » | 6 | 6 | oui | variante ajoutée |
| NL | « rugzak kat » | 12 | 12 | oui | variante ajoutée |
| NL | « transporttas kat » | 0 | 0 | oui | variante ajoutée |
| US | « cat backpack » | 703 | 157 | non (tri par impressions) |  |
| US | « cat backpack » | 78 | 70 | oui | filtre « diffusée avant le 30-08 » |
| US | « cat carrier » | 3366 | 152 | non (tri par impressions) |  |
| US | « cat carrier » | 185 | 152 | oui | filtre « diffusée avant le 30-08 » |

- 29 pages de recherche Meta : les 13 demandées, 3 refaites avec le filtre de dates, 6 variantes et 2 contrôles pour l'Allemagne et les Pays-Bas (où les mots-clés demandés ne renvoient presque rien), 3 variantes françaises, 1 espagnole et 1 italienne. Plus 6 pages rechargées pour capturer les cartes qui manquaient. 1 224 groupes lus, **72 pubs de vendeurs retenues** (40 longues, 32 récentes) et 10 pubs témoins.

### Google Transparency

- Page `https://adstransparency.google.com/?region=FR&domain=<domaine>&preset-date=Last+30+days&platform=SHOPPING`, une page par domaine, 16 s d'écart (une autre passe tournait sur Transparency au même moment).
- La liste des annonces des 30 derniers jours vient de la réponse `SearchCreatives` de la page. Attention : la grille affichée mélange des annonces plus anciennes, donc je ne me fie qu'à la liste.
- Pour les 7 annonces produit des boutiques chat, j'ai ouvert le détail (`GetCreativeById`, région France) : 1re diffusion en France, affichages en France et les 3 variantes de produit. 8 domaines sans annonce Shopping ont aussi été vérifiés tous formats confondus.

## 2. Meta : pubs longues retenues (60 jours ou plus)

| # | Pays | Annonceur → domaine | Début (jours) | Versions | Format | Premier visuel | Hook (1re ligne, mot à mot) | Titre · CTA | Angle | Preuve |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | US | Pet family → petfamily.us | 2025-12-15 (318 j) | 1 | image | Sac à dos à hublot porté au dos dans la rue, chat visible dans la bulle (porteuse de dos) | 🐾 Space Capsule Pet Backpack – the perfect choice for taking your furry friend out! *(« Le sac à dos capsule spatiale, le choix parfait pour sortir avec votre boule de poils ! »)* | Cat Bag · Book now | Balade / aventure. CTA « Book now » sur une pub produit. | [capture](captures/meta/us_2025-12-15_1531333318120605.jpg) · [bibliothèque](https://www.facebook.com/ads/library/?id=1531333318120605) |
| 2 | US | Travel Cat - Your Cat Backpack → yourcatbackpack.com | 2026-01-04 (298 j) | 3 (3 groupes) | image, vidéo | Gros plan d’un sac à dos turquoise ouvert, le chat sort la tête et les pattes | The World's #1 Selling Cat Backpack! *(« Le sac à dos pour chat n°1 des ventes au monde ! »)* | Make Every Trip An Adventure · Shop now | Balade / aventure. Accroche = preuve « n°1 des ventes ». | [capture](captures/meta/us_2026-01-04_1919755815599585.jpg) · [bibliothèque](https://www.facebook.com/ads/library/?id=1919755815599585) |
| 3 | US | Travel Cat - Your Cat Backpack → yourcatbackpack.com | 2026-01-05 (297 j) | 1 | image | Randonneuse de dos, sac à dos à hublot, chat dans la bulle, désert rouge ; bandeau titre | Adventure is calling—and your cat’s invited. 🐾 *(« L'aventure vous appelle, et votre chat est invité. »)* | Meow-tain Top Goals! · Shop now | Balade / aventure. | [capture](captures/meta/us_2026-01-05_1203923951699660.jpg) · [bibliothèque](https://www.facebook.com/ads/library/?id=1203923951699660) |
| 4 | US | Travel Cat - Your Cat Backpack → yourcatbackpack.com | 2026-01-05 (297 j) | 3 (3 groupes) | vidéo | Chat dans un sac vu du dessus, au bord d’un lac | Explore beyond the great indoors with Travel Cat 🎒 🐾 *(« Explorez au-delà de la maison avec Travel Cat. »)* | Explore Beyond The Great Indoors · Shop now | Balade / aventure. | [capture](captures/meta/us_2026-01-05_1391721532454558.jpg) · [bibliothèque](https://www.facebook.com/ads/library/?id=1391721532454558) |
| 5 | US | Travel Cat - Your Cat Backpack → yourcatbackpack.com | 2026-01-21 (281 j) | 6 (6 groupes) | image, vidéo | Porteur de dos qui traverse une rivière, sac à dos sur le dos ; texte « The Navigator Earth » | Still thinking about it? If you’ve been looking at cat backpacks, this is the one built for real life—comfortable for your cat, easy for you, and made for everyday adventures. […] *(« Vous hésitez encore ? Si vous cherchez un sac à dos pour chat, voici celui qui est fait pour la vraie vie : confortable pour votre chat, simple pour vous, pensé pour les aventures de tous les jours. »)* | Your Cat’s New Favorite Ride · Shop now | Gros chat / espace, confort (+ balade / aventure). Relance (« Still thinking about it? ») ; 6 groupes, image et vidéo. | [capture](captures/meta/us_2026-01-21_872678475648363.jpg) · [bibliothèque](https://www.facebook.com/ads/library/?id=872678475648363) |
| 6 | US | Laipaw → laipaw.com | 2026-01-29 (273 j) | 1 | dynamique (DCO) | Sac cabas jaune motif abeille, chaton blanc qui dépasse | This is something every pet owner needs 🐶🐱 *(« Tout propriétaire d'animal en a besoin. »)* | Travel with your furry friends in style and comfort with our Little Bee Design Cat Dog Carrier Bags. These portable […] · Learn more | Autre : design / marque. Catalogue dynamique ; style. | [capture](captures/meta/us_2026-01-29_1230469151996052.jpg) · [bibliothèque](https://www.facebook.com/ads/library/?id=1230469151996052) |
| 7 | US | Travel Cat - Your Cat Backpack → yourcatbackpack.com | 2026-02-04 (267 j) | 1 | image | Femme en terrasse, sac à dos posé sur la table avec le chat dedans | #𝟏 𝐂𝐚𝐭 𝐁𝐚𝐜𝐤𝐩𝐚𝐜𝐤 𝐟𝐨𝐫 𝐀𝐝𝐯𝐞𝐧𝐭𝐮𝐫𝐞 𝐂𝐚𝐭𝐬 *(« Le sac à dos n°1 pour chats aventuriers. »)* | Make Every Trip An Adventure · Shop now | Balade / aventure. Preuve « #1 Cat Backpack ». | [capture](captures/meta/us_2026-02-04_706891119044717.jpg) · [bibliothèque](https://www.facebook.com/ads/library/?id=706891119044717) |
| 8 | US | Travel Cat - Your Cat Backpack → yourcatbackpack.com | 2026-02-04 (267 j) | 1 | image | Collage de 4 photos : gros chats dans le sac à dos, sac porté | Worried traditional cat carriers or backpacks can't hold all that floof? *(« Vous craignez que les sacs et sacs à dos classiques ne puissent pas porter toute cette fourrure ? »)* | The "Purrfect" Cat Carrier: "The Fat Cat" Cat Backpack · Shop now | Gros chat / espace, confort. Produit « The Fat Cat » : « holds the most weight on the market ». | [capture](captures/meta/us_2026-02-04_1634150654615165.jpg) · [bibliothèque](https://www.facebook.com/ads/library/?id=1634150654615165) |
| 9 | US | Travel Cat - Your Cat Backpack → yourcatbackpack.com | 2026-02-04 (267 j) | 1 | vidéo | Porteuse de dos avec le sac à dos, texte « Features on The Navigator that just make sense » | Meet “The Navigator Earth" Convertible Cat Backpack 🌎 *(« Découvrez « The Navigator Earth », le sac à dos convertible pour chat. »)* | The Cat Backpack For Explorers · Shop now | Balade / aventure. Démo des fonctions. | [capture](captures/meta/us_2026-02-04_903513185559291.jpg) · [bibliothèque](https://www.facebook.com/ads/library/?id=903513185559291) |
| 10 | US | Travel Cat - Your Cat Backpack → yourcatbackpack.com | 2026-02-04 (267 j) | 2 | vidéo | Chat assis dans le sac à dos, vu de l’intérieur, texte en surimpression | Her cat hated carriers... until THIS. 🎒 Real cat parent. Real results. *(« Son chat détestait les sacs de transport… jusqu'à CELUI-CI. Vraie propriétaire, vrais résultats. »)* | Backpack training works 🐱 · Shop now | Stress véto / chat qui se débat. « Her cat hated carriers… until THIS » ; UGC. | [capture](captures/meta/us_2026-02-04_1626074411861386.jpg) · [bibliothèque](https://www.facebook.com/ads/library/?id=1626074411861386) |
| 11 | FR | PetNov.shop → petnov.shop | 2026-02-06 (265 j) | 1 | catalogue (DPA) | Gamelle panda (1re carte du catalogue) | (pas de texte principal) | Gamelle Élevée en Céramique et Bambou – Confort Digestif et Design Adorable pour Chat & Petit Chien · Shop now | Autre : catalogue. Le sac bandoulière n’est qu’une carte parmi d’autres. | [capture](captures/meta/fr_2026-02-06_1574436957213084.jpg) · [bibliothèque](https://www.facebook.com/ads/library/?id=1574436957213084) |
| 12 | US | Travel Cat - Your Cat Backpack → yourcatbackpack.com | 2026-02-08 (263 j) | 1 | vidéo | Coffre de SUV rouge ouvert | Carriers are great - but what about before and after the drive? *(« Les sacs de transport, c'est bien, mais avant et après le trajet en voiture ? »)* | Your Cat Needs a Safe Place in the Car · Shop now | Autre : sécurité en voiture (+ avion / cabine). Produit « Pack n Paw » : abri pliant qui s’attache à la ceinture (voiture, hôtel). | [capture](captures/meta/us_2026-02-08_1961199311095851.jpg) · [bibliothèque](https://www.facebook.com/ads/library/?id=1961199311095851) |
| 13 | US | Travel Cat - Your Cat Backpack → yourcatbackpack.com | 2026-02-08 (263 j) | 1 | vidéo | Deux personnes à une table de pique-nique dehors | Taking your cat outside isn’t a stunt. *(« Sortir son chat, ce n'est pas un numéro de cirque. »)* | This Shouldn’t Be Weird · Shop now | Balade / aventure. « Taking your cat outside isn’t a stunt » (sac Navigator). | [capture](captures/meta/us_2026-02-08_2011715649388881.jpg) · [bibliothèque](https://www.facebook.com/ads/library/?id=2011715649388881) |
| 14 | US | Travel Cat - Your Cat Backpack → yourcatbackpack.com | 2026-02-10 (261 j) | 1 | vidéo | Selfie d’une femme avec un chat sur l’épaule (UGC face caméra) | Most cats don’t hate backpacks. *(« La plupart des chats ne détestent pas les sacs à dos. »)* | Backpack Success Starts Before You Ever Leave Home · Shop now | Stress véto / chat qui se débat. « Most cats don’t hate backpacks » : habituer le chat à la maison. | [capture](captures/meta/us_2026-02-10_1257799546295713.jpg) · [bibliothèque](https://www.facebook.com/ads/library/?id=1257799546295713) |
| 15 | US | Travel Cat - Your Cat Backpack → yourcatbackpack.com | 2026-02-10 (261 j) | 1 | vidéo | Voyageuse dans un couloir d’aéroport, sac posé sur la valise ; texte « Flying with your furiend just got a lot easier » | Cats take their cues from us. *(« Les chats se calquent sur nous. »)* | Calm Travel Starts With You · Shop now | Avion / cabine (+ stress véto / chat qui se débat). « Cats take their cues from us » : votre calme fait le sien. | [capture](captures/meta/us_2026-02-10_1934524927459918.jpg) · [bibliothèque](https://www.facebook.com/ads/library/?id=1934524927459918) |
| 16 | NL | Explorepets → explorepets.nl | 2026-03-24 (219 j) | 2 (2 groupes) | dynamique (DCO) | Gros plan d’un hublot avec un reflet de lumière, chat derrière | Reis comfortabel met uw huisdier in deze innovatieve rugzak die ook op de borst gedragen kan worden voor een betere gewichtsverdeling. […] *(« Voyagez confortablement avec votre animal dans ce sac à dos innovant, qui se porte aussi sur la poitrine pour mieux répartir le poids. »)* | (sans titre) · Order now | Autre : mains libres (+ avion / cabine). Sac porté au dos ou sur le ventre, « meilleure répartition du poids ». | [capture](captures/meta/nl_2026-03-24_24792287790469563.jpg) · [bibliothèque](https://www.facebook.com/ads/library/?id=24792287790469563) |
| 17 | US | Travel Cat - Your Cat Backpack → yourcatbackpack.com | 2026-04-04 (208 j) | 1 | dynamique (DCO) | Homme sur une colline, sac à dos, le chat passe la tête par le haut | Tracking movement. Listening to the wind. Reading the landscape. Exploration engages a cat’s instincts without pushing their limits. Get the gear you need to make it happen. *(« Suivre un mouvement. Écouter le vent. Lire le paysage. »)* | This Is Mental Stimulation · Shop now | Balade / aventure. Enrichissement : « Exploration engages a cat’s instincts ». | [capture](captures/meta/us_2026-04-04_1177406811029006.jpg) · [bibliothèque](https://www.facebook.com/ads/library/?id=1177406811029006) |
| 18 | US | Travel Cat - Your Cat Backpack → yourcatbackpack.com | 2026-04-04 (208 j) | 1 | vidéo | Promeneur en capuche dans la neige, sac à dos à hublot ; texte « POV: You’re on a snowy walk with your adventure cat » | New environment. Lots to look at. *(« Nouvel endroit. Plein de choses à regarder. »)* | Look How Calm They Are · Shop now | Gros chat / espace, confort (+ balade / aventure). Fat Cat : base large, le chat se tourne et se pose. | [capture](captures/meta/us_2026-04-04_2742604366078085.jpg) · [bibliothèque](https://www.facebook.com/ads/library/?id=2742604366078085) |
| 19 | US | Travel Cat - Your Cat Backpack → yourcatbackpack.com | 2026-04-04 (208 j) | 1 | dynamique (DCO) | Chat qui sort la tête d’un sac à dos devant un immeuble vitré | Cats are built to observe, track, and explore. *(« Les chats sont faits pour observer, pister et explorer. »)* | You Don’t Have to Wait Until They’re “Brave” · Shop now | Balade / aventure. | [capture](captures/meta/us_2026-04-04_921366094123924.jpg) · [bibliothèque](https://www.facebook.com/ads/library/?id=921366094123924) |
| 20 | US | Travel Cat - Your Cat Backpack → yourcatbackpack.com | 2026-04-05 (207 j) | 1 | image | Maine coon installé dans un sac à dos ouvert à filet, dehors | When cats feel supported, they settle in naturally. *(« Quand le chat se sent soutenu, il s'installe tout seul. »)* | Comfort Changes Everything · Shop now | Gros chat / espace, confort (+ balade / aventure). « A stable, breathable backpack… without stress ». | [capture](captures/meta/us_2026-04-05_913223008219392.jpg) · [bibliothèque](https://www.facebook.com/ads/library/?id=913223008219392) |
| 21 | US | Travel Cat - Your Cat Backpack → yourcatbackpack.com | 2026-04-05 (207 j) | 1 | dynamique (DCO) | Homme de dos sur une colline, sac à dos, chat qui regarde | Not rushed. Not overwhelmed. *(« Sans être pressé. Sans être débordé. »)* | Let Them Take It All In · Shop now | Balade / aventure. Le même homme que la pub « Mental Stimulation ». | [capture](captures/meta/us_2026-04-05_1502579651514997.jpg) · [bibliothèque](https://www.facebook.com/ads/library/?id=1502579651514997) |
| 22 | IT | Weloca → weloca.co | 2026-04-22 (190 j) | 1 | dynamique (DCO) | Femme dans une cuisine qui montre le sac bandoulière (UGC) | ✨ Progettato per i vostri spostamenti quotidiani insieme al vostro cane o gatto ✨ *(« Conçu pour vos trajets du quotidien avec votre chien ou chat (version italienne de la pub française). »)* | Scorte limitate · Shop now | Autre : l'emmener partout (+ mains libres). Version italienne de la pub française de 136 j ; titre « Scorte limitate ». | [capture](captures/meta/it_2026-04-22_910950501993088.jpg) · [bibliothèque](https://www.facebook.com/ads/library/?id=910950501993088) |
| 23 | US | Travel Cat - Your Cat Backpack → yourcatbackpack.com | 2026-05-04 (178 j) | 6 (6 groupes) | image, vidéo | Bannière jaune « Indoor cat, but outside curious? » avec photos des sacs | Life doesn’t stop because you have a cat and neither should they. From backpacks to harnesses, Travel Cat makes it easier to bring your cat into your everyday routine, safely and comfortably. *(« La vie ne s'arrête pas parce que vous avez un chat, et la sienne non plus. »)* | Made for Life With Cats · Shop now | Autre : l'emmener partout. 6 groupes image et vidéo. | [capture](captures/meta/us_2026-05-04_3392932820858319.jpg) · [bibliothèque](https://www.facebook.com/ads/library/?id=3392932820858319) |
| 24 | US | Happy Paws Pet Supplies → happypawspetsupplies.net | 2026-05-20 (162 j) | 1 | catalogue (DPA) | Sac cabas rose imprimé chat, fond blanc | Everything your pet needs with free Shipping! *(« Tout ce dont votre animal a besoin, livraison offerte ! »)* | Pet Canvas Shoulder Bag, Cute Cat Carrier Can Expose Head · Shop now | Autre : catalogue. Catalogue dynamique. | [capture](captures/meta/us_2026-05-20_1345322410795958.jpg) · [bibliothèque](https://www.facebook.com/ads/library/?id=1345322410795958) |
| 25 | IT | Sweet Animal → sweet-animal.com | 2026-05-22 (160 j) | 4 (4 groupes) | dynamique (DCO) | Sac ventral noir posé à plat sur un lit, sans animal | 🚇 Portare il tuo cane o gatto in braccio durante passeggiate, viaggi o mezzi pubblici è una fatica. Lo sai meglio di chiunque. *(« Porter ton chien ou ton chat dans les bras en balade, en voyage ou dans les transports, c'est épuisant. Tu le sais mieux que personne. »)* | Zaino Pet&Go · Shop now | Autre : mains libres (+ l'emmener partout). 4 groupes ; « transports en commun ». | [capture](captures/meta/it_2026-05-22_1681869926344511.jpg) · [bibliothèque](https://www.facebook.com/ads/library/?id=1681869926344511) |
| 26 | US | Pawveras → pawveras.store | 2026-06-02 (149 j) | 1 | vidéo | Randonneuse de dos en forêt avec le sac à dos, texte « not cramped at all » | Finally, a carrier your pet actually enjoys. The Space Capsule Backpack gives them a full panoramic view while staying cool and comfortable inside. *(« Enfin un sac que votre animal aime vraiment : vue panoramique, au frais et à l'aise. »)* | (sans titre) · Order now | Gros chat / espace, confort (+ balade / aventure). Vue panoramique et fraîcheur. | [capture](captures/meta/us_2026-06-02_1467545395140273.jpg) · [bibliothèque](https://www.facebook.com/ads/library/?id=1467545395140273) |
| 27 | US | Tuft & Paw → tuftandpaw.com | 2026-06-03 (148 j) | 1 | dynamique (DCO) | Chat noir couché au fond du sac, texte « Super spacious inside » | (pas de texte principal) | Porto Cat Carrier · Shop now | Gros chat / espace, confort (+ design / marque). Sac « Porto ». | [capture](captures/meta/us_2026-06-03_989146327309072.jpg) · [bibliothèque](https://www.facebook.com/ads/library/?id=989146327309072) |
| 28 | US | Tuft & Paw → tuftandpaw.com | 2026-06-03 (148 j) | 1 | dynamique (DCO) | Homme qui parle face caméra chez lui (UGC) | Life with cats is AMAZING 🐈  but most cat products aren’t. At tuft + paw, we make thoughtfully designed, high-quality products for cats and their people. […] *(« La vie avec un chat est GÉNIALE, mais la plupart des produits pour chat ne le sont pas. »)* | Modern Cat Carrier · Shop now | Autre : design / marque. « most cat products aren’t [amazing] » ; titre « Travel in Style ». | [capture](captures/meta/us_2026-06-03_1585509153168343.jpg) · [bibliothèque](https://www.facebook.com/ads/library/?id=1585509153168343) |
| 29 | US | Tavo Pets → us.tavopets.com | 2026-06-10 (141 j) | 3 (3 groupes) | dynamique (DCO) | Siège-sac auto en gros plan, intérieur | Treat your cat to first-class travel with a premium crash-tested pet car seat, carrier, or stroller from Tavo Pets. *(« Offrez à votre chat un voyage en première classe : siège auto, sac ou poussette testés au crash-test. »)* | Adventure-Ready Pet Gear \| Tavo Pets · Shop now | Autre : sécurité en voiture (+ avion / cabine). « crash-tested » ; siège auto, sac et poussette. | [capture](captures/meta/us_2026-06-10_2775489386154755.jpg) · [bibliothèque](https://www.facebook.com/ads/library/?id=2775489386154755) |
| 30 | FR | Weloca → weloca.co | 2026-06-15 (136 j) | 1 | vidéo | Femme debout dans une cuisine, sac bandoulière porté avec l’animal (UGC) | ✨ Conçu pour vos trajets du quotidien aux côtés de votre chien ou chat ✨ | Stock limité · Shop now | Autre : l'emmener partout (+ mains libres). Titre « Stock limité » depuis 136 j : urgence non vérifiable. | [capture](captures/meta/fr_2026-06-15_1738096903858989.jpg) · [bibliothèque](https://www.facebook.com/ads/library/?id=1738096903858989) |
| 31 | IT | Weloca → weloca.co | 2026-06-26 (125 j) | 2 (2 groupes) | dynamique (DCO) | Femme dans la rue devant une bouche de métro, petit chien dans le sac bandoulière | 🐾 Pronti per l’avventura? Che sia per una passeggiata, un appuntamento dal veterinario o per tutti i giorni, la borsa da trasporto Weloca ti permette di portare il tuo cane o il tuo gatto in totale sicurezza e comfort! *(« Prêts pour l'aventure ? Balade, rendez-vous chez le véto ou tous les jours, le sac Weloca emmène votre chien ou chat. »)* | Edizione limitata · Shop now | Balade / aventure (+ stress véto / chat qui se débat). « una passeggiata, un appuntamento dal veterinario o per tutti i giorni ». | [capture](captures/meta/it_2026-06-26_2095037444766447.jpg) · [bibliothèque](https://www.facebook.com/ads/library/?id=2095037444766447) |
| 32 | US | Beelaunch.us → bit.ly | 2026-07-03 (118 j) | 1 | vidéo | Personne en pull à poche kangourou, petit chien assis devant | 🎄 Christmas is coming... *(« Noël arrive… »)* | Fleece Sweater Kangaroo Pouch Pet Carrier · Order now | Cadeau (+ mains libres). Pull à poche, pas un sac. | [capture](captures/meta/us_2026-07-03_1654585175631269.jpg) · [bibliothèque](https://www.facebook.com/ads/library/?id=1654585175631269) |
| 33 | FR | Weloca → weloca.co | 2026-07-10 (111 j) | 6 (6 groupes) | dynamique (DCO), vidéo | Sac bleu posé sur une valise à roulettes, petit chien dedans | L'indispensable pour vos prochaines vacances ! 🚨 | Stock limité · See details | Avion / cabine. Sac « avion, voiture, train » ; titre « Stock limité ». | [capture](captures/meta/fr_2026-07-10_1535389874723344.jpg) · [bibliothèque](https://www.facebook.com/ads/library/?id=1535389874723344) |
| 34 | US | Pawras → pawras.com | 2026-07-27 (94 j) | 2 (2 groupes) | vidéo | Chat détendu, allongé dans le sac extensible (gros plan) | "It's too expensive..." *(« C'est trop cher… »)* | Tap below to grab yours. · Shop now | Prix / promo (+ gros chat / espace, confort). « We accidentally made more… When this batch is gone, the price goes back up » : rareté à vérifier. | [capture](captures/meta/us_2026-07-27_1086579537058772.jpg) · [bibliothèque](https://www.facebook.com/ads/library/?id=1086579537058772) |
| 35 | US | WezzaFemme → wezzafemme.com | 2026-08-01 (89 j) | 1 | image | Femme en casquette qui tient un sac à dos à façade transparente, chat dedans, jardin | Your cat hates every carrier you've tried? It's not your cat's fault *(« Votre chat déteste tous les sacs que vous avez essayés ? Ce n'est pas sa faute. »)* | Safety Meets Comfort · Order now | Stress véto / chat qui se débat (+ sécurité). | [capture](captures/meta/us_2026-08-01_2313624272742560.jpg) · [bibliothèque](https://www.facebook.com/ads/library/?id=2313624272742560) |
| 36 | FR | Cabaïa → cabaia.fr | 2026-08-02 (88 j) | 1 | dynamique (DCO) | Sac bordeaux ouvert, un chien couché dedans, intérieur clair | NOUVEAU : Le sac de transport pour animaux CABAIA 🐶🐱 | Le sac de transport pour animaux CABAIA · Learn more | Autre : design / marque. Lancement de la gamme le 2 août. | [capture](captures/meta/fr_2026-08-02_2213762279411908.jpg) · [bibliothèque](https://www.facebook.com/ads/library/?id=2213762279411908) |
| 37 | FR | Europe 1 → weloca.co | 2026-08-03 (87 j) | 1 | vidéo | Femme debout dans une cuisine, sac bandoulière porté (même vidéo que Weloca 136 j) | ✨ Conçu pour vos trajets du quotidien aux côtés de votre chien ou chat ✨ | Stock limité · Shop now | Autre : l'emmener partout (+ mains libres). Page « Europe 1 » qui pousse weloca.co : page média détournée ou renommée. | [capture](captures/meta/fr_2026-08-03_3314640232051224.jpg) · [bibliothèque](https://www.facebook.com/ads/library/?id=3314640232051224) |
| 38 | US | WezzaFemme → wezzafemme.com | 2026-08-05 (85 j) | 1 | vidéo | Même femme, sac à dos transparent, chat dedans | There's one thing every vet wishes cat owners knew before buying a carrier. *(« Il y a une chose que tout véto aimerait que les propriétaires sachent avant d'acheter un sac de transport. »)* | Don't Risk It — Upgrade Now · Order now | Stress véto / chat qui se débat (+ sécurité). « every vet wishes cat owners knew » : autorité du véto. | [capture](captures/meta/us_2026-08-05_1394868382529948.jpg) · [bibliothèque](https://www.facebook.com/ads/library/?id=1394868382529948) |
| 39 | US | Kitastic → kitastic.com | 2026-08-25 (65 j) | 56 (38 groupes) | vidéo | Homme âgé qui tient deux chats, chacun dans un sac écharpe crème ; texte « Use this carrier » | The most comfortable cat carrier is FINALLY back!❤️😸 *(« Le sac de transport le plus confortable est ENFIN de retour ! »)* | TODAY ONLY! 50% OFF! #CatSafetyFirst ❤️ · Shop now | Prix / promo (+ gros chat / espace, confort). 38 groupes, 56 versions ; « TODAY ONLY! 50% OFF! » depuis 65 j = fausse urgence. | [capture](captures/meta/us_2026-08-25_1067472759470693.jpg) · [bibliothèque](https://www.facebook.com/ads/library/?id=1067472759470693) |
| 40 | US | Pawras → pawras.com | 2026-08-26 (64 j) | 1 | vidéo | Chat assis à côté d’une caisse plastique, au sol | Two vet visits. One towel fight. That's when I finally switched carriers. *(« Deux visites chez le véto. Une bagarre avec la serviette. C'est là que j'ai enfin changé de sac. »)* | ⭐ 4.8/5 — 10,000+ Satisfied Cat Parents · Shop now | Stress véto / chat qui se débat. Titre « ⭐ 4.8/5 — 10,000+ Satisfied Cat Parents ». | [capture](captures/meta/us_2026-08-26_1760477071937196.jpg) · [bibliothèque](https://www.facebook.com/ads/library/?id=1760477071937196) |

Chaque ligne est une pub. « Versions » additionne les « X annonces utilisent ce contenu » de tous ses groupes. Le lien « bibliothèque » ouvre la pub dans la bibliothèque Meta ; sans compte, cette page peut rester blanche, la capture fait foi.

## 3. Meta : pubs récentes (moins de 60 jours), notées à part

| # | Pays | Annonceur → domaine | Début (jours) | Versions | Format | Premier visuel | Hook (1re ligne, mot à mot) | Titre · CTA | Angle | Preuve |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | FR | Weloca → weloca.co | 2026-09-25 (34 j) | 5 (5 groupes) | dynamique (DCO), vidéo | Teckel blotti dans une écharpe verte portée contre soi | Marre de laisser votre chien ou votre chat à la maison dès que vous sortez ? | Livraison gratuite · Shop now | Autre : l'emmener partout. | [capture](captures/meta/fr_2026-09-25_1795530551486434.jpg) · [bibliothèque](https://www.facebook.com/ads/library/?id=1795530551486434) |
| 2 | FR | Cabaïa → cabaia.fr | 2026-10-02 (27 j) | 2 | dynamique (DCO) | Homme avec un vélo dans la rue, sac à dos de transport ; texte « NOUVEAU » | -10% avec code COMPAGNON | Le confort partagé, imaginé avec la SPA · Learn more | Prix / promo (+ design / marque). Code -10 % ; caution de la SPA. | [capture](captures/meta/fr_2026-10-02_1080495304979888.jpg) · [bibliothèque](https://www.facebook.com/ads/library/?id=1080495304979888) |
| 3 | FR | Luna & Compagnie → petitchienvoyage.com | 2026-10-08 (21 j) | 1 | carrousel | Femme avec une écharpe et un petit chien ; bannière « OFFRE À NE PAS MANQUER ! 25 % + 2 cadeaux » | Emmenez votre petit compagnon partout avec vous 🐾 | Luna & Compagnie · Shop now | Autre : l'emmener partout (+ prix / promo). | [capture](captures/meta/fr_2026-10-08_1449073240494553.jpg) · [bibliothèque](https://www.facebook.com/ads/library/?id=1449073240494553) |
| 4 | FR | EclireHome → eclire.com | 2026-10-22 (7 j) | 2 (2 groupes) | vidéo | Chat tigré posé sur une table ronde, texte « DON’T TELL MOM… » | 🎒 En balade ensemble – confortable pour toi et ton animal. | ✨Sac de transport pour animaux de compagnie · Shop now | Balade / aventure (+ mains libres). Même vidéo fournisseur que Countdiss. | [capture](captures/meta/fr_2026-10-22_1831266114736209.jpg) · [bibliothèque](https://www.facebook.com/ads/library/?id=1831266114736209) |
| 5 | FR | Cital → doulia-store.com | 2026-10-27 (2 j) | 2 (2 groupes) | vidéo | Chat roux tenu à bout de bras dans un harnais ventral, sur l’herbe | Il gigote dans vos bras ? Il déteste sa caisse ? 🐾 PatteNomade™ le porte contre vous, ventre soutenu, pattes libres. […] | Votre chat contre vous, mains libres · Shop now | Stress véto / chat qui se débat (+ mains libres). Même vidéo fournisseur que Colody. | [capture](captures/meta/fr_2026-10-27_1145738617882486.jpg) · [bibliothèque](https://www.facebook.com/ads/library/?id=1145738617882486) |
| 6 | FR | Cabaïa → cabaia.fr | 2026-10-27 (2 j) | 6 (3 groupes) | vidéo | Femme à genoux, un chat entre dans un sac marine, fond blanc de studio | NOUVEAU : Les sacs de transport pour animaux imaginés avec la SPA. | Le confort partagé, imaginé avec la SPA · Learn more | Autre : design / marque. Lancement « imaginé avec la SPA ». | [capture](captures/meta/fr_2026-10-27_2207313650198589.jpg) · [bibliothèque](https://www.facebook.com/ads/library/?id=2207313650198589) |
| 7 | FR | Colody.fr B → colody.fr | 2026-10-28 (1 j) | 2 (2 groupes) | vidéo | Femme assise, chien blanc en écharpe | 🐶🐱 Vous aimeriez emmener votre compagnon partout, mais porter sa caisse de transport devient vite encombrant ?✨ Avec ce sac de transport 2-en-1, gardez votre petit chien ou votre chat près de vous pendant vos […] | (sans titre) · Shop now | Autre : l'emmener partout (+ mains libres). | [capture](captures/meta/fr_2026-10-28_1433111275061651.jpg) · [bibliothèque](https://www.facebook.com/ads/library/?id=1433111275061651) |
| 8 | FR | Colody.fr B → colody.fr | 2026-10-28 (1 j) | 2 (2 groupes) | vidéo | Chat roux tenu dans un sac ventral (même vidéo que Cital) | 🐶🐱 Vous adorez sortir avec votre compagnon, mais transporter une caisse encombrante vous complique la vie ?✨ Pour les promenades, les petites courses ou les sorties du quotidien, ce sac de transport 2-en-1 vous permet […] | (sans titre) · Shop now | Autre : mains libres. | [capture](captures/meta/fr_2026-10-28_1095796026421351.jpg) · [bibliothèque](https://www.facebook.com/ads/library/?id=1095796026421351) |
| 9 | FR | Mousty → mousty.shop | 2026-10-29 (0 j) | 1 | dynamique (DCO) | Sac à dos à roulettes sur fond blanc, chat dedans | (pas de texte principal) | Sac de transport à roulettes et sac à dos pour chat et petit chien · Shop now | Autre : catalogue. | [capture](captures/meta/fr_2026-10-29_1858851345116585.jpg) · [bibliothèque](https://www.facebook.com/ads/library/?id=1858851345116585) |
| 10 | FR | Homebyme France → amazon.fr | 2026-10-29 (0 j) | 1 | vidéo | Sac à dos noir avec un chat, sur l’herbe ; texte « Sac de transport chiens et chats » | Publicité - achat perso 🔗 Commente avec le mot SAC pour recevoir le lien de ce sac de transport pour chien ou chat bien pratique ! 🐕🐈 | (sans titre) · Shop now | Autre. Affiliation Amazon (« Commente avec le mot SAC »). | [capture](captures/meta/fr_2026-10-29_1065016596582659.jpg) · [bibliothèque](https://www.facebook.com/ads/library/?id=1065016596582659) |
| 11 | FR | Countdiss-B → countdiss.com | 2026-10-29 (0 j) | 1 | vidéo | Chat tigré posé sur une table ronde (même vidéo qu’Eclire) | 🐶❤️ Votre petit compagnon adore vous accompagner partout ? | (sans titre) · Shop now | Autre : mains libres (+ l'emmener partout). | [capture](captures/meta/fr_2026-10-29_1893632041604824.jpg) · [bibliothèque](https://www.facebook.com/ads/library/?id=1893632041604824) |
| 12 | IT | Revera Glow → it.ultradentclean.com | 2026-09-15 (44 j) | 1 | image | Comparatif en 2 photos : chat dans une caisse rigide / chat dans le sac extensible | «Il mio gatto odia il trasportino.» Lo diciamo tutti. Ma non è il carattere. *(« “Mon chat déteste sa caisse.” On le dit tous. Mais ce n'est pas son caractère. »)* | Non è il carattere. È lo spazio. · Shop now | Gros chat / espace, confort (+ stress véto / chat qui se débat). « Non è il carattere. È lo spazio. » | [capture](captures/meta/it_2026-09-15_28799597673010802.jpg) · [bibliothèque](https://www.facebook.com/ads/library/?id=28799597673010802) |
| 13 | IT | Revera Glow → it.ultradentclean.com | 2026-09-15 (44 j) | 1 | image | Infographie « Il doppio dello spazio in tre secondi », sac sur fond blanc | Due cerniere. Tre secondi. Il doppio dello spazio interno. *(« Deux fermetures éclair. Trois secondes. Deux fois plus d'espace dedans. »)* | Non è il carattere. È lo spazio. · Shop now | Gros chat / espace, confort. | [capture](captures/meta/it_2026-09-15_1399536661724846.jpg) · [bibliothèque](https://www.facebook.com/ads/library/?id=1399536661724846) |
| 14 | IT | Revera Glow → it.ultradentclean.com | 2026-09-15 (44 j) | 1 | image | Infographie en 4 cases : véto, voiture, train, avion | Non è solo il veterinario. È tutto il resto. *(« Ce n'est pas que le véto. C'est tout le reste. »)* | Non è il carattere. È lo spazio. · Shop now | Stress véto / chat qui se débat (+ avion / cabine). | [capture](captures/meta/it_2026-09-15_1140113042017784.jpg) · [bibliothèque](https://www.facebook.com/ads/library/?id=1140113042017784) |
| 15 | IT | Weloca → weloca.co | 2026-09-25 (34 j) | 6 (6 groupes) | dynamique (DCO), vidéo | Homme barbu qui porte l’écharpe marron avec un chien | Stanco di dover lasciare il tuo cane o gatto a casa ogni volta che esci? *(« Marre de devoir laisser ton chien ou ton chat à la maison à chaque sortie ? »)* | Spedizione Gratuita · Shop now | Autre : l'emmener partout. | [capture](captures/meta/it_2026-09-25_1640680161023592.jpg) · [bibliothèque](https://www.facebook.com/ads/library/?id=1640680161023592) |
| 16 | US | Pawras → pawras.com | 2026-09-30 (29 j) | 3 (2 groupes) | image | Infographie « Side Effects May Include: » avec le sac extensible et un chat | Your cat has excellent timing. 😼 *(« Votre chat a un sens du timing parfait. »)* | More Space. Happier Travels. · Shop now | Gros chat / espace, confort (+ prix / promo). « Secret Sale is live ». | [capture](captures/meta/us_2026-09-30_1431217582241063.jpg) · [bibliothèque](https://www.facebook.com/ads/library/?id=1431217582241063) |
| 17 | ES | Comotú mascotas → comotumascotas.com | 2026-10-04 (25 j) | 1 | vidéo | Vendeuse en animalerie qui tient une caisse rose | ¿Sabías que separar el comedero del agua o elegir el transportín adecuado cambia por completo el bienestar de tu michi? 🐱✨ *(« Saviez-vous que séparer la gamelle de l'eau, ou choisir la bonne caisse, change tout pour le bien-être de votre chat ? »)* | Transportines, rascadores y más en web 🛍️ · Shop now | Autre. Conseil bien-être : « elegir el transportín adecuado ». | [capture](captures/meta/es_2026-10-04_1574479077745925.jpg) · [bibliothèque](https://www.facebook.com/ads/library/?id=1574479077745925) |
| 18 | US | Callie Gifts → callie.com | 2026-10-07 (22 j) | 4 (2 groupes) | image | Femme avec une écharpe personnalisée au prénom, petit chien dedans | 🐾🌈 Custom pet sling carrier with a colorful wrapped name! Hands-free, comfortable, perfect for travel or daily walks. A great birthday gift for dog & cat lovers. *(« Sac écharpe personnalisé au prénom en couleurs ! Mains libres, confortable, idéal en voyage ou en balade. Un beau cadeau d'anniversaire. »)* | Personalized Multicolor Wrapped Name Pet Sling Carrier Crossbody Travel Bag Hands-Free Birthday Gift for Dog Cat Lovers · Shop now | Cadeau (+ mains libres). | [capture](captures/meta/us_2026-10-07_1664711555218954.jpg) · [bibliothèque](https://www.facebook.com/ads/library/?id=1664711555218954) |
| 19 | US | Duckbe Custom Gifts → duckbe.com | 2026-10-09 (20 j) | 1 | image | Couple en sweats brodés au nom de l’animal | Keep your furry baby close wherever you go. 🐾 Personalize a pet carrier hoodie with their name or portrait for cozy walks, errands, and cuddle time. *(« Gardez votre boule de poils près de vous partout. »)* | Personalized Pet Carrier Hoodie \| Custom Embroidery Pet Pouch Unisex Hoodie Pet Parent Gift · See details | Cadeau. Sweat à poche, pas un sac. | [capture](captures/meta/us_2026-10-09_1726489282375898.jpg) · [bibliothèque](https://www.facebook.com/ads/library/?id=1726489282375898) |
| 20 | US | Chupiedoesntgiveameow → yourcatbackpack.com | 2026-10-12 (17 j) | 1 | carrousel | Sphynx dans un sac à dos à hublot orange devant une fresque | I don’t give a meow about how big the adventure is, as long as I get to join😺 *(« Je me fiche de la taille de l'aventure, du moment que j'en suis. »)* | Chupiedoesntgiveameow · Shop now | Balade / aventure. Page d’un créateur qui pousse yourcatbackpack.com. | [capture](captures/meta/us_2026-10-12_3471235866418256.jpg) · [bibliothèque](https://www.facebook.com/ads/library/?id=3471235866418256) |
| 21 | US | Chupiedoesntgiveameow → yourcatbackpack.com | 2026-10-12 (17 j) | 1 | carrousel | Sphynx dans le sac à dos, un perroquet perché à côté | Why walk when you can be transported directly between naps😹❤️ *(« Pourquoi marcher quand on peut être transporté d'une sieste à l'autre ? »)* | Chupiedoesntgiveameow · Shop now | Balade / aventure. Humour (« transported directly between naps »). | [capture](captures/meta/us_2026-10-12_1054400504304418.jpg) · [bibliothèque](https://www.facebook.com/ads/library/?id=1054400504304418) |
| 22 | US | Stoney Clover Lane → stoneycloverlane.com | 2026-10-14 (15 j) | 1 | vidéo | Femme qui parle face caméra (UGC) | Something for you. Something for your best friend. Meet Paws & Petals, our first-ever pet collection featuring pet carriers, pouches & the sweetest animal patches. […] *(« Un truc pour vous. Un truc pour votre meilleur ami. »)* | For You & Your Best Friend · Shop now | Autre : design / marque (+ cadeau). Collection mode, personnalisation. | [capture](captures/meta/us_2026-10-14_1093243433514456.jpg) · [bibliothèque](https://www.facebook.com/ads/library/?id=1093243433514456) |
| 23 | US | Ibiyaya PET Products → us.ibiyaya.com | 2026-10-15 (14 j) | 1 | catalogue (DPA) | Sac à dos sur fond blanc (packshot) | We’ve made pet strollers since 2002. *(« Nous fabriquons des poussettes pour animaux depuis 2002. »)* | Ultralight Pro Pet Backpack Carrier, Front-Facing Cat-Dog Travel Bag · Shop now | Autre : catalogue. | [capture](captures/meta/us_2026-10-15_1542937680979213.jpg) · [bibliothèque](https://www.facebook.com/ads/library/?id=1542937680979213) |
| 24 | US | Luna Hollow → lunahollow.co | 2026-10-16 (13 j) | 2 (2 groupes) | vidéo | Gros plan d’un sac à hublot, chat dedans, texte sur la chaleur | The real reason bubble cat backpacks turn into greenhouses 😓 *(« La vraie raison pour laquelle les sacs à hublot deviennent des serres. »)* | All the View, None of the Greenhouse · Shop now | Gros chat / espace, confort. « bubble cat backpacks turn into greenhouses ». | [capture](captures/meta/us_2026-10-16_2124839175069019.jpg) · [bibliothèque](https://www.facebook.com/ads/library/?id=2124839175069019) |
| 25 | US | Van Ness Pet Products → chewy.com | 2026-10-16 (13 j) | 1 | vidéo | Femme qui fait entrer un chat dans une caisse bleue, dans un cabinet | Stressed pussycat? 😿😖 Don’t know her. 😸 *(« Un chat stressé ? Connais pas. »)* | Calm Carrier = Happy Cat! 😺 · Shop now | Stress véto / chat qui se débat. Caisse « E-Z load » vendue chez Chewy. | [capture](captures/meta/us_2026-10-16_998667199931186.jpg) · [bibliothèque](https://www.facebook.com/ads/library/?id=998667199931186) |
| 26 | US | Travel Cat - Your Cat Backpack → yourcatbackpack.com | 2026-10-21 (8 j) | 2 | vidéo | Homme sur un chemin en forêt, chat en laisse ; texte « Come with me for a walk » | New trails. New smells. New adventures! 🐈🌿 Grab The Navigator Cat Backpack and let your cat explore the world at their own pace. *(« Nouveaux sentiers, nouvelles odeurs, nouvelles aventures ! »)* | From Car Rides to Cat Walks 🐈 · Shop now | Balade / aventure. | [capture](captures/meta/us_2026-10-21_1668391004891678.jpg) · [bibliothèque](https://www.facebook.com/ads/library/?id=1668391004891678) |
| 27 | US | Travel Cat - Your Cat Backpack → yourcatbackpack.com | 2026-10-21 (8 j) | 3 | vidéo | Chat à la fenêtre, texte « Maybe in another life » | Your cat doesn't care how far you go. They're just happy to be part of the adventure. 🐈 *(« Votre chat se moque de la distance : il est juste content d'être de l'aventure. »)* | More Adventures. More Memories. ❤️ · Shop now | Balade / aventure. | [capture](captures/meta/us_2026-10-21_4565592583759338.jpg) · [bibliothèque](https://www.facebook.com/ads/library/?id=4565592583759338) |
| 28 | IT | Kymoonn → kymoonn.com | 2026-10-23 (6 j) | 2 (2 groupes) | vidéo | Chat roux sur les genoux, sac transparent à tête d’ourson au premier plan | ✨ 🎒 🐾【Dì addio alle spalle doloranti e al caldo per il tuo pet】 *(« Dis adieu aux épaules douloureuses et à la chaleur pour ton animal. »)* | (sans titre) · Order now | Autre : mains libres (+ gros chat / espace, confort). « spalle doloranti e caldo ». | [capture](captures/meta/it_2026-10-23_4022476261228474.jpg) · [bibliothèque](https://www.facebook.com/ads/library/?id=4022476261228474) |
| 29 | US | Roseionly store → roseionly.com | 2026-10-23 (6 j) | 1 | vidéo | Femme avec un chien blanc en écharpe ; texte « Take Them Everywhere » | 🐱🐶 Portable pet carrier with a 2-in-1 design—choose from crossbody, single-shoulder, or handheld styles, and it can even double as a short leash.🔄 *(« Sac de transport 2-en-1 : bandoulière, épaule ou main, et même laisse courte. »)* | (sans titre) · Shop now | Autre : mains libres. | [capture](captures/meta/us_2026-10-23_4671464263069879.jpg) · [bibliothèque](https://www.facebook.com/ads/library/?id=4671464263069879) |
| 30 | US | Callbacke → callbacke.com | 2026-10-23 (6 j) | 1 | vidéo | Rayon d’animalerie couvert de sacs écharpes | 😤 Tired of Bulky Carriers That Strain Your Shoulders and Stress Your Pet? Meet the 2-in-1 Sling & Backpack That Frees Your Hands. *(« Marre des sacs encombrants qui fatiguent vos épaules et stressent votre animal ? Voici le sac écharpe et sac à dos 2-en-1 qui libère vos mains. »)* | (sans titre) · Shop now | Autre : mains libres (+ stress véto / chat qui se débat). | [capture](captures/meta/us_2026-10-23_2300024364117625.jpg) · [bibliothèque](https://www.facebook.com/ads/library/?id=2300024364117625) |
| 31 | NL | Vezano → vezano.eu | 2026-10-27 (2 j) | 4 (4 groupes) | dynamique (DCO), image | Tête de chat roux derrière un hublot rond ; texte « Waarom heeft deze tas een raam? » et « -42 % » | Een plastic reismand is lomp, zwaar en past nergens bij. En je hond of kat zit in het halfdonker en ziet niets van wat er gebeurt. 😿 *(« Une caisse en plastique est lourde, encombrante et ne va avec rien. Et votre chien ou chat reste dans la pénombre sans rien voir. »)* | Weg met de plastic reismand · Shop now | Autre : design / marque (+ prix / promo). Contre la caisse plastique. | [capture](captures/meta/nl_2026-10-27_29446457644972624.jpg) · [bibliothèque](https://www.facebook.com/ads/library/?id=29446457644972624) |
| 32 | DE | Hbga-shop4 → hbga-shop.com | 2026-10-28 (1 j) | 4 (4 groupes) | vidéo | Mains qui tiennent le sac à dos, chat assis à côté | 🐾✨ “Dein Hund wird nach 10 Minuten Spaziergang müde und will nicht mehr laufen? Du schleppst ständig eine sperrige Transporttasche mit, die nur Platz wegnimmt? […] *(« Votre chien est fatigué après 10 minutes de balade ? Vous traînez une caisse encombrante ? »)* | 🔥【Otto Platz 1!】3-in-1 Multifunktionaler Haustier-Rucksack mit Leine 🐶🐱 Spaziergang + Tragen + Umhängen in Einem✨ · Shop now | Autre : mains libres (+ balade / aventure). Chien en priorité. | [capture](captures/meta/de_2026-10-28_1514800533793386.jpg) · [bibliothèque](https://www.facebook.com/ads/library/?id=1514800533793386) |

## 4. Témoins : la peur de la caisse vendue par d'autres

| # | Pays | Annonceur → domaine | Début (jours) | Versions | Format | Premier visuel | Hook (1re ligne, mot à mot) | Titre · CTA | Angle | Preuve |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | ES | Vet2Go → itunes.apple.com | 2026-07-10 (111 j) | 7 (4 groupes) | vidéo | Vétérinaire face caméra, dehors, sous-titre « Sabías que puedes hacer una… » | ¿Tu gato se estresa cada vez que ve el transportín?🙀 Con Vet2Go, el veterinario va a tu casa para que reciba atención en un entorno donde se siente seguro. Descarga la app y reserva tu cita 📲 *(« Votre chat stresse dès qu'il voit sa caisse de transport ? »)* | Veterinario a domicilio · Install now | Stress véto / chat qui se débat. Vétérinaire à domicile (app). Témoin : vend la visite, pas le sac. | [capture](captures/meta/es_2026-07-10_1025717777091337.jpg) · [bibliothèque](https://www.facebook.com/ads/library/?id=1025717777091337) |
| 2 | US | Kachews → kachews.com | 2026-07-27 (94 j) | 1 | image | Chat tigré endormi sur un plaid | I found something at the vet's office last month that changed things for my cat. *(« J'ai trouvé chez le véto, le mois dernier, quelque chose qui a tout changé pour mon chat. »)* | This Is What Actually Calm Looks Like. · Learn more | Stress véto / chat qui se débat. Compléments calmants ; récit « caisse qui tremble sur mes genoux » chez le véto. | [capture](captures/meta/us_2026-07-27_2467984773708838.jpg) · [bibliothèque](https://www.facebook.com/ads/library/?id=2467984773708838) |
| 3 | ES | Vet2Go → vet2go.es | 2026-07-30 (91 j) | 2 (2 groupes) | image | Femme accroupie, chat tigré à côté d’une caisse plastique ouverte | 🐱 ¿Tu gato desaparece en cuanto ve el transportín? *(« Votre chat disparaît dès qu'il voit la caisse ? »)* | ¿Por qué tu gato odia ir al veterinario? 🐱 · Learn more | Stress véto / chat qui se débat. Témoin, article de blog Vet2Go. | [capture](captures/meta/es_2026-07-30_2191843971736591.jpg) · [bibliothèque](https://www.facebook.com/ads/library/?id=2191843971736591) |
| 4 | ES | Pharmadiet Veterinary - España → instagram.com | 2026-09-15 (44 j) | 1 | carrousel | Illustration : chat noir tenu par des mains, titre « ¿Cómo relajar a un gato antes de ir al veterinario? » | 🐱🩺 Para muchos gatos, la visita al veterinario empieza mucho antes de entrar en consulta.​ *(« Pour beaucoup de chats, la visite chez le véto commence bien avant la consultation. »)* | Pharmadiet Veterinary - España (@pharmadiet.es) • Instagram photos and videos · See details | Stress véto / chat qui se débat. Témoin (labo vétérinaire). | [capture](captures/meta/es_2026-09-15_1552217459494662.jpg) · [bibliothèque](https://www.facebook.com/ads/library/?id=1552217459494662) |
| 5 | IT | Dott.ssa Valentina Fresta - Veterinario a Domicilio → valentinafresta.com | 2026-09-28 (31 j) | 2 (2 groupes) | image | Portrait d’une vétérinaire, texte « Il trasportino può restare in cantina » | Se il tuo gatto sparisce appena vede il trasportino, non serve inseguirlo. *(« Si votre chat disparaît dès qu'il voit la caisse, inutile de lui courir après. »)* | Il veterinario viene a casa tua · Book now | Stress véto / chat qui se débat. Témoin (véto à domicile). | [capture](captures/meta/it_2026-09-28_1505581408047887.jpg) · [bibliothèque](https://www.facebook.com/ads/library/?id=1505581408047887) |
| 6 | US | Heather's Mobile Pet Salon LLC → heathersmobilepetsalon.com | 2026-10-04 (25 j) | 2 | dynamique (DCO) | Toiletteuse qui tient un chat devant un camion | Waiting rooms full of other pets? 😿 That can undo any calm your cat had left before the groom even starts. *(« Des salles d'attente pleines d'animaux ? De quoi ruiner le peu de calme qui reste à votre chat. »)* | Cat Grooming That Comes To You 🐱 · Book now | Stress véto / chat qui se débat. Témoin ; « No carrier and no stress ». | [capture](captures/meta/us_2026-10-04_1103525398745432.jpg) · [bibliothèque](https://www.facebook.com/ads/library/?id=1103525398745432) |
| 7 | US | The Schwarzman Animal Medical Center → amcny.org | 2026-10-07 (22 j) | 1 | image | Radio d’un chat dans son sac au contrôle de l’aéroport | #UsdanPetTips Travel Advisory: Never send your pet through the X-ray unit at airport security! ✈️🐾 *(« Conseil voyage : ne faites jamais passer votre animal dans le scanner de l'aéroport ! »)* | Flying with your pet this summer? Read this first. · Learn more | Avion / cabine. Témoin (conseil santé). | [capture](captures/meta/us_2026-10-07_1785460669322270.jpg) · [bibliothèque](https://www.facebook.com/ads/library/?id=1785460669322270) |
| 8 | ES | TomVets → tomvets.es | 2026-10-09 (20 j) | 1 | dynamique (DCO) | Vétérinaire qui ausculte un chat roux à la maison | ¿Tu compañero ya es mayor y cada vez le cuesta más ir al veterinario? 💛 *(« Votre compagnon vieillit et le véto lui coûte de plus en plus ? »)* | Veterinarios a domicilio · Learn more | Stress véto / chat qui se débat. Témoin. | [capture](captures/meta/es_2026-10-09_1592726095989768.jpg) · [bibliothèque](https://www.facebook.com/ads/library/?id=1592726095989768) |
| 9 | ES | Vet2Go → itunes.apple.com | 2026-10-21 (8 j) | 13 (5 groupes) | vidéo | Vétérinaire qui parle face caméra, dehors | ¿Tu gato se estresa cada vez que ve el transportín?🙀 Con Vet2Go, el veterinario va a tu casa para que reciba atención en un entorno donde se siente seguro. *(« Votre chat stresse dès qu'il voit sa caisse de transport ? »)* | Veterinario a domicilio en Madrid 🐈 · Install now | Stress véto / chat qui se débat. Témoin (même accroche que la pub de 111 j). | [capture](captures/meta/es_2026-10-21_1808804127107976.jpg) · [bibliothèque](https://www.facebook.com/ads/library/?id=1808804127107976) |
| 10 | ES | Vet2Go → play.google.com | 2026-10-27 (2 j) | 1 | vidéo | Chat qui file au ras du sol, texte « Tu gato se estresa » | Ten a mano siempre a tu veterinario a domicilio en Madrid. Descarga la app ahora. *(« Ayez toujours votre véto à domicile sous la main, à Madrid. »)* | Veterinario a domicilio · Install now | Stress véto / chat qui se débat. Témoin. | pas de capture · [bibliothèque](https://www.facebook.com/ads/library/?id=1488983129743500) |

Les deux pubs les plus longues de cette liste (Vet2Go, Espagne, 111 et 91 jours) ouvrent toutes les deux sur le moment où le chat voit la caisse.

## 5. Google Transparency, région France, 30 derniers jours, Shopping

| Domaine | Annonces 30 j (filtre Shopping) | Annonces produit | Annonces texte | Annonceur | Capture |
|---|---|---|---|---|---|
| chatounette.com | 4 | 1 | 3 | LLL ASSETS LIMITED | [grille](captures/transparency/chatounette.com.jpg) |
| jaime-vraiment-chat.com | 1 | 1 | 0 | L'Amazone | [grille](captures/transparency/jaime-vraiment-chat.com.jpg) |
| lucybalu.com | 4 | 3 | 1 | LucyBalu | [grille](captures/transparency/lucybalu.com.jpg) |
| minouland.com | 2 | 2 | 0 | Minou Land | [grille](captures/transparency/minouland.com.jpg) |
| weloca.co | 2 | 0 | 2 | Weloca | [grille](captures/transparency/weloca.co.jpg) |
| cabaia.fr | 24 | 10 | 14 | VALTEX | [grille](captures/transparency/cabaia.fr.jpg) |
| zoomalia.com | 300 à 400 (« ~400 » affiché) | 25 sur les 40 premières | 15 sur les 40 premières | E2EVOLUTION SAS | [grille](captures/transparency/zoomalia.com.jpg) |
| laboutiquedumainecoon.com | 0 | 0 | 0 | — | [grille](captures/transparency/laboutiquedumainecoon.com.jpg) |
| cat-trotter.com | 0 | 0 | 0 | — | [grille](captures/transparency/cat-trotter.com.jpg) |
| catchicshop.com | 0 | 0 | 0 | — | [grille](captures/transparency/catchicshop.com.jpg) |
| chatfilou.com | 0 | 0 | 0 | — | [grille](captures/transparency/chatfilou.com.jpg) |
| doulia-store.com | 0 | 0 | 0 | — | [grille](captures/transparency/doulia-store.com.jpg) |
| petnov.shop | 0 | 0 | 0 | — | [grille](captures/transparency/petnov.shop.jpg) |
| colody.fr | 0 | 0 | 0 | — | [grille](captures/transparency/colody.fr.jpg) |
| mousty.shop | 0 | 0 | 0 | — | [grille](captures/transparency/mousty.shop.jpg) |

Les annonces « texte » sont des annonces de recherche qui sortent aussi sous le filtre Shopping : ce ne sont pas des vignettes. Les 8 domaines à 0 ont été revérifiés sans filtre de format : **aucune annonce Google en France sur 30 jours** pour laboutiquedumainecoon.com, cat-trotter.com, catchicshop.com, chatfilou.com, doulia-store.com, petnov.shop, colody.fr et mousty.shop.

### Annonces produit des boutiques chat (détail ouvert)

| Domaine · annonce | 1re diffusion en France | Affichages en France | Vignette(s) et classe | Titre | Prix | Capture |
|---|---|---|---|---|---|---|
| chatounette.com · [CR05472782121816817665](https://adstransparency.google.com/advertiser/AR12534922440616181761/creative/CR05472782121816817665?region=FR) (LLL ASSETS LIMITED) | 2024-04-10 (dernière le 2026-10-28) | 5 à 6 M (10-04-2024 → 31-07-2026) | 3 variantes : **sac porté** en bandoulière (sac jaune, 2 chatons dedans, buste d'une personne) ; gilet sur mannequin, **produit seul sur fond blanc** ; pantoufles tête de chat, **fond blanc** | « Sac de transport respirant e… », « Gilet d'hiver pour chat (Couleur:… », « Pantoufles tête de chat (Couleur:… » | non affiché (champ « [Prix] ») | [détail](captures/transparency/chatounette.com_CR05472782121816817665.jpg) |
| jaime-vraiment-chat.com · [CR00573331782728941569](https://adstransparency.google.com/advertiser/AR17002621742029471745/creative/CR00573331782728941569?region=FR) (L'Amazone) | 2024-05-27 (dernière le 2026-10-28) | 4,5 à 5 M | Maneki Neko en céramique : **mise en scène sans chat** (pas un sac) | « Maneki Neko Chat porte bonheur japonais en Céramique, Rouge » | 29,90 €, 39,90 €, 44,90 € (+ 3,95 € de port) | [détail](captures/transparency/jaime-vraiment-chat.com_CR00573331782728941569.jpg) |
| minouland.com · CR08097207637336129537 | 2026-09-01 | non affiché | niche dans la neige avec un chat : **scène extérieure avec chat** | « Niche exterieur pour chat - Isolation triple couche » | 56,90 €, 74,90 € ; livraison gratuite | [détail](captures/transparency/minouland.com_CR08097207637336129537.jpg) |
| minouland.com · CR09472739014881574913 | 2026-09-13 | non affiché | fontaine, gros plan d'un chat qui boit : **scène intérieure avec chat** | « Fontaine à eau chat céramique ultra-silencieuse - Filtrante » | « [Prix] » | [détail](captures/transparency/minouland.com_CR09472739014881574913.jpg) |
| lucybalu.com · CR15894416335942189057 et CR01090364730414989313 | 2026-09-03 | non affiché | niches en feutre (grise, beige, moutarde) et hamac mural, chacun avec un chat dans un salon : **scène intérieure avec chat** | « Niche pour chat en feutre fait main – PEBBLE \| LucyBalu » | « [Prix] » | [détail 1](captures/transparency/lucybalu.com_CR15894416335942189057.jpg), [détail 2](captures/transparency/lucybalu.com_CR01090364730414989313.jpg) |
| lucybalu.com · CR12233337834320166913 | 2026-09-14 | non affiché | litière (image non lue) | « Litière TOFU agglomérante & peu poussiéreuse \| LucyBalu » | 9,90 € (+ 9,95 € de port), 66,90 € | [détail](captures/transparency/lucybalu.com_CR12233337834320166913.jpg) |

- **weloca.co** : 2 annonces texte depuis le 3 et le 8 mars 2025, « Anti-arthrose Chien - 120 Bouchées savoureuses - Satisfait ou remboursé ». Weloca vend donc son sac sur Meta et un complément pour chien sur Google.
- **cabaia.fr** (VALTEX) : 10 annonces produit, toutes de bagagerie (sac à dos Voyager, valise sac à dos, trousse de toilette, sac de voyage). Le sac pour animaux n'apparaît pas encore.
- **zoomalia.com** (E2EVOLUTION SAS) : environ 300 annonces sur 30 jours. Sur l'échantillon affiché (80 tuiles, 40 annonces) : croquettes, foin, litière, maisons de toilette, paniers. Pas de sac de transport. Ouvrir les 300 aurait demandé autant d'appels, je ne l'ai pas fait.

Planche des vignettes : [`planches/vignettes-shopping-fr.jpg`](planches/vignettes-shopping-fr.jpg).

## 6. Agrégations

### 6.1 Angles pondérés par la longévité (pubs de vendeurs, catalogues exclus)

Le poids d'une pub est son nombre de jours de diffusion au 2026-10-29. Une pub de 267 jours pèse donc 27 fois plus qu'une pub de 10 jours.

**Pubs longues (60 j et plus), par pub**

| Angle | Pubs (concepts) | Somme des jours | Part pondérée | Plus ancienne | Annonceurs |
|---|---|---|---|---|---|
| Balade dehors / aventure | 11 | 2755 | 37.7 % | 318 j | Pet family, Travel Cat - Your Cat Backpack, Weloca |
| Gros chat / espace et confort | 6 | 1260 | 17.2 % | 281 j | Pawveras, Travel Cat - Your Cat Backpack, Tuft & Paw |
| Stress du véto / chat qui se débat | 5 | 766 | 10.5 % | 267 j | Pawras, Travel Cat - Your Cat Backpack, WezzaFemme |
| Autre : l'emmener partout au quotidien (ne plus le laisser seul) | 4 | 591 | 8.1 % | 190 j | Travel Cat - Your Cat Backpack, Weloca |
| Autre : design / marque (remplacer la caisse plastique) | 3 | 509 | 7.0 % | 273 j | Cabaïa, Laipaw, Tuft & Paw |
| Autre : sécurité en voiture (crash-test, ceinture) | 2 | 404 | 5.5 % | 263 j | Tavo Pets, Travel Cat - Your Cat Backpack |
| Autre : mains libres / confort du porteur | 2 | 379 | 5.2 % | 219 j | Explorepets, Sweet Animal |
| Voyage en avion ou cabine | 2 | 372 | 5.1 % | 261 j | Travel Cat - Your Cat Backpack, Weloca |
| Prix / promo | 2 | 159 | 2.2 % | 94 j | Kitastic, Pawras |
| Cadeau | 1 | 118 | 1.6 % | 118 j | Beelaunch.us |

**Pubs longues, par annonceur (chaque annonceur compte une fois par angle, pour sa pub la plus ancienne) : corrige le poids de Travel Cat**

| Angle | Pubs (concepts) | Somme des jours | Part pondérée | Plus ancienne | Annonceurs |
|---|---|---|---|---|---|
| Balade dehors / aventure | 3 | 741 | 18.3 % | 318 j | Pet family, Travel Cat - Your Cat Backpack, Weloca |
| Gros chat / espace et confort | 3 | 578 | 14.3 % | 281 j | Pawveras, Travel Cat - Your Cat Backpack, Tuft & Paw |
| Autre : design / marque (remplacer la caisse plastique) | 3 | 509 | 12.6 % | 273 j | Cabaïa, Laipaw, Tuft & Paw |
| Stress du véto / chat qui se débat | 3 | 420 | 10.4 % | 267 j | Pawras, Travel Cat - Your Cat Backpack, WezzaFemme |
| Autre : sécurité en voiture (crash-test, ceinture) | 2 | 404 | 10.0 % | 263 j | Tavo Pets, Travel Cat - Your Cat Backpack |
| Autre : mains libres / confort du porteur | 2 | 379 | 9.4 % | 219 j | Explorepets, Sweet Animal |
| Voyage en avion ou cabine | 2 | 372 | 9.2 % | 261 j | Travel Cat - Your Cat Backpack, Weloca |
| Autre : l'emmener partout au quotidien (ne plus le laisser seul) | 2 | 368 | 9.1 % | 190 j | Travel Cat - Your Cat Backpack, Weloca |
| Prix / promo | 2 | 159 | 3.9 % | 94 j | Kitastic, Pawras |
| Cadeau | 1 | 118 | 2.9 % | 118 j | Beelaunch.us |

**France seule, toutes durées**

| Angle | Pubs (concepts) | Somme des jours | Part pondérée | Plus ancienne | Annonceurs |
|---|---|---|---|---|---|
| Autre : l'emmener partout au quotidien (ne plus le laisser seul) | 5 | 279 | 54.0 % | 136 j | Colody.fr B, Luna & Compagnie, Weloca |
| Voyage en avion ou cabine | 1 | 111 | 21.5 % | 111 j | Weloca |
| Autre : design / marque (remplacer la caisse plastique) | 2 | 90 | 17.4 % | 88 j | Cabaïa |
| Prix / promo | 1 | 27 | 5.2 % | 27 j | Cabaïa |
| Balade dehors / aventure | 1 | 7 | 1.4 % | 7 j | EclireHome |
| Stress du véto / chat qui se débat | 1 | 2 | 0.4 % | 2 j | Cital |
| Autre : mains libres / confort du porteur | 2 | 1 | 0.2 % | 1 j | Colody.fr B, Countdiss-B |
| Autre | 1 | 0 | 0.0 % | 0 j | Homebyme France |

**Hors France (US, IT, ES, NL, DE), toutes durées**

| Angle | Pubs (concepts) | Somme des jours | Part pondérée | Plus ancienne | Annonceurs |
|---|---|---|---|---|---|
| Balade dehors / aventure | 15 | 2805 | 38.6 % | 318 j | Pet family, Travel Cat - Your Cat Backpack, Weloca |
| Gros chat / espace et confort | 10 | 1390 | 19.1 % | 281 j | Luna Hollow, Pawras, Pawveras, Revera Glow, Travel Cat - Your Cat Backpack, Tuft & Paw |
| Stress du véto / chat qui se débat | 7 | 823 | 11.3 % | 267 j | Pawras, Revera Glow, Travel Cat - Your Cat Backpack, Van Ness Pet Products, WezzaFemme |
| Autre : design / marque (remplacer la caisse plastique) | 4 | 438 | 6.0 % | 273 j | Laipaw, Stoney Clover Lane, Tuft & Paw, Vezano |
| Autre : sécurité en voiture (crash-test, ceinture) | 2 | 404 | 5.6 % | 263 j | Tavo Pets, Travel Cat - Your Cat Backpack |
| Autre : l'emmener partout au quotidien (ne plus le laisser seul) | 3 | 402 | 5.5 % | 190 j | Travel Cat - Your Cat Backpack, Weloca |
| Autre : mains libres / confort du porteur | 6 | 398 | 5.5 % | 219 j | Callbacke, Explorepets, Hbga-shop4, Kymoonn, Roseionly store, Sweet Animal |
| Voyage en avion ou cabine | 1 | 261 | 3.6 % | 261 j | Travel Cat - Your Cat Backpack |
| Cadeau | 3 | 160 | 2.2 % | 118 j | Beelaunch.us, Callie Gifts, Duckbe Custom Gifts |
| Prix / promo | 2 | 159 | 2.2 % | 94 j | Kitastic, Pawras |
| Autre | 1 | 25 | 0.3 % | 25 j | Comotú mascotas |

Lecture :
- Travel Cat pèse lourd dans les chiffres « par pub » : 22 de ses pubs sont retenues, dont 18 longues. La vue par annonceur confirme pourtant le même trio en tête : balade, espace, puis design et peur du véto.
- **Prix / promo** n'est presque jamais l'angle principal d'une pub longue. La promo se met dans le titre (« TODAY ONLY! 50% OFF! », « Secret Sale is live », « -10 % avec code COMPAGNON »), pas dans l'accroche.
- **Sécurité anti-évasion** n'est l'angle principal d'aucune pub. La sécurité qui revient, c'est la voiture (Tavo « crash-tested » 141 j, Travel Cat « Pack n Paw » attaché à la ceinture 263 j), classée à part. Sinon, le mot n'apparaît qu'en titre ou en second plan (WezzaFemme « Safety Meets Comfort », Kitastic « #CatSafetyFirst », Cital « Boucles réglables pour qu'il ne glisse pas »).
- **Cadeau** : seulement pour des sweats à poche ou des sacs personnalisés, et 118 jours au plus (Beelaunch, « Christmas is coming… »).

### 6.2 Les accroches qui reviennent, par pays

**France** (pubs de 34 jours et plus) :
- « ✨ Conçu pour vos trajets du quotidien aux côtés de votre chien ou chat ✨ » (Weloca 136 j, et la page « Europe 1 » 87 j) ;
- « L'indispensable pour vos prochaines vacances ! 🚨 » (Weloca 111 j) ;
- « NOUVEAU : Le sac de transport pour animaux CABAIA 🐶🐱 » (88 j) ;
- « Marre de laisser votre chien ou votre chat à la maison dès que vous sortez ? » (Weloca 34 j).
- Formules des nouveaux venus : « Vous aimeriez emmener votre compagnon partout, mais porter sa caisse de transport devient vite encombrant ? » (Colody), « Il gigote dans vos bras ? Il déteste sa caisse ? » (Cital), « Votre petit compagnon adore vous accompagner partout ? » (Countdiss), « Emmenez votre petit compagnon partout avec vous » (Luna & Compagnie).
- **Schéma français** : une question sur une gêne du quotidien (« Marre de… ? », « Vous aimeriez… mais… ? »), puis « emmener partout », « caisse encombrante », « mains libres ».

**Italie** :
- « Progettato per i vostri spostamenti quotidiani… » (Weloca 190 j, même pub que la française) ;
- « 🚇 Portare il tuo cane o gatto in braccio durante passeggiate, viaggi o mezzi pubblici è una fatica. Lo sai meglio di chiunque. » (Sweet Animal 160 j) ;
- « 🐾 Pronti per l'avventura? » (Weloca 125 j) ;
- en récent : « «Il mio gatto odia il trasportino.» Lo diciamo tutti. Ma non è il carattere. » (44 j).

**Espagne** (témoins, pas de vendeur de sac qui dure) :
- « ¿Tu gato se estresa cada vez que ve el transportín?🙀 » (Vet2Go 111 j) ;
- « 🐱 ¿Tu gato desaparece en cuanto ve el transportín? » (91 j).

**Pays-Bas** :
- « Reis comfortabel met uw huisdier in deze innovatieve rugzak die ook op de borst gedragen kan worden… » (Explorepets 219 j) ;
- en récent : « Een plastic reismand is lomp, zwaar en past nergens bij… » (Vezano 2 j).

**Allemagne** : une seule pub de sac trouvée sur les 6 recherches, lancée la veille (Hbga-shop, sac à dos 3-en-1, d'abord pour chien).

**États-Unis** :
- *Le chat qui déteste sa caisse, retourné* : « Her cat hated carriers... until THIS. » (267 j), « Most cats don't hate backpacks. » (261 j), « Your cat hates every carrier you've tried? It's not your cat's fault » (89 j), « Two vet visits. One towel fight. That's when I finally switched carriers. » (64 j).
- *« Enfin »* : « Finally, a carrier your pet actually enjoys. » (149 j), « The most comfortable cat carrier is FINALLY back! » (65 j, 56 versions).
- *Le n°1* : « The World's #1 Selling Cat Backpack! » (298 j), « #1 Cat Backpack for Adventure Cats » (267 j).
- *L'invitation dehors* : « Adventure is calling—and your cat's invited. » (297 j), « Explore beyond the great indoors » (297 j), « Taking your cat outside isn't a stunt. » (263 j).
- *Le gros chat* : « Worried traditional cat carriers or backpacks can't hold all that floof? » (267 j).
- *Les phrases courtes « sensations »* : « New smells. Different textures. Real sounds. », « New environment. Lots to look at. », « Not rushed. Not overwhelmed. » (208 à 264 j).
- *La relance* : « Still thinking about it? » (281 j).
- *L'objection prix* : « "It's too expensive..." » (94 j).

### 6.3 Les premiers visuels qui reviennent

Planches : [1](planches/premiers-visuels-1.jpg), [2](planches/premiers-visuels-2.jpg), [3](planches/premiers-visuels-3.jpg), [4](planches/premiers-visuels-4.jpg). Chaque image porte le numéro de la pub dans ce fichier : L = longues (section 2), R = récentes (section 3), T = témoins (section 4).
- **Le sac porté dehors, porteur de dos, chat qui regarde depuis le sac** (hublot ou tête qui dépasse). C'est le premier visuel le plus fréquent des pubs longues américaines : Pet family 318 j, Travel Cat 297, 281, 267 et 208 j, Pawveras 149 j. Le chat est calme et curieux, jamais en train de se débattre.
- **Le chat posé ou couché dans le sac, en gros plan** (Travel Cat 298, 267 et 207 j, Tuft & Paw 148 j, Pawras 94 j). Le message de la première seconde : il y est bien.
- **Une personne qui porte le sac bandoulière en intérieur, vidéo filmée au téléphone** : Weloca, 136 j en France, 87 j via « Europe 1 », 190 j en Italie. C'est le seul format long en France.
- **Le sac posé sur une valise** pour le voyage (Weloca 111 j), ou l'aéroport (Travel Cat 261 j).
- **Le problème montré** : un chat à côté d'une caisse plastique (Pawras 64 j, Vet2Go 91 j), ou une comparaison caisse rigide contre sac extensible (Revera Glow 44 j). Le combat lui-même est raconté dans le texte, pas filmé.
- **La personne face caméra** (Travel Cat 261 j, Tuft & Paw 148 j) : témoignage filmé au téléphone.
- **Kitastic** (65 j, 56 versions) : un homme âgé brandit deux chats, chacun dans un sac écharpe.
- **Gate HALAL** : la plupart de ces visuels montrent une femme. Pour les adapter, il faut un homme, comme le promeneur de Travel Cat (208 j), l'homme de Kitastic ou celui de Weloca Italie, ou aucune personne : sac et chat seuls.

### 6.4 Vignettes Shopping en France

Sur les vignettes des annonces produit actives des boutiques chat (10 images) :

| Classe | Nombre | Exemples |
|---|---|---|
| Scène intérieure avec chat | 5 | LucyBalu (niches en feutre, hamac), Minou Land (fontaine) |
| Produit seul sur fond blanc | 2 | Chatounette (gilet, pantoufles) |
| Sac porté | 1 | Chatounette « Sac de transport respirant », le **seul sac pour chat vu sur Google en France** |
| Scène extérieure avec chat | 1 | Minou Land (niche dans la neige) |
| Mise en scène sans chat | 1 | J'aime Vraiment Chat (Maneki Neko) |
| Sac seul sur fond blanc, sac sur fond blanc avec chat, infographie | 0 | — |

La **scène d'intérieur avec un chat** domine chez les boutiques chat françaises qui achètent du Shopping. Pour le sac lui-même, le seul exemple qui tourne longtemps (Chatounette, depuis avril 2024) montre le **sac porté avec les chats dedans**. Un seul exemple : à lire comme un indice, pas comme une règle.

### 6.5 Saturé en France, ou qui marche ailleurs mais absent en France

**Déjà encombré en France (Meta)**
- *« L'emmener partout, mains libres » (sac bandoulière ou ventral, chien et chat)*.
- Weloca le tient depuis 136 jours. Depuis le 8 octobre sont arrivés EclireHome, Luna & Compagnie, Cital, Colody, Countdiss et Mousty. Cital et Colody utilisent la même vidéo fournisseur (chat roux en sac ventral), EclireHome et Countdiss aussi (chat tigré sur une table ronde).
- Aucune de ces pubs n'a plus de 3 semaines : rien n'est prouvé, sauf chez Weloca.

**Qui dure ailleurs et qu'on ne voit pas en France**

| Angle | Preuve hors de France | En France |
|---|---|---|
| Balade / aventure / « sortir son chat d'intérieur » | Travel Cat 178 à 298 j (US), Pet family 318 j (US), Weloca Italie 125 j | une pub récente (EclireHome, 7 j) |
| Gros chat / espace, confort | Travel Cat « The Fat Cat » 267 j, Pawveras 149 j, Tuft & Paw 148 j, Pawras 94 j (US) ; Revera Glow « il doppio dello spazio » 44 j (IT) | aucune |
| « Ton chat déteste sa caisse : ce n'est pas sa faute » | Travel Cat 267 et 261 j, WezzaFemme 89 et 85 j, Pawras 64 j (US) ; vétérinaires à domicile 111 et 91 j (ES) ; Revera Glow (IT) | Cital, 2 j |
| Avion / cabine | Travel Cat 261 j (aéroport) | Weloca « vacances » 111 j, la plus proche |
| Sécurité voiture « crash-test » | Tavo 141 j, Travel Cat « Pack n Paw » 263 j (US) | aucune |
| Porté sur le ventre ou le dos, répartition du poids | Explorepets 219 j (NL), Sweet Animal 160 j (IT) | seulement dans des pubs de moins de 3 semaines |

- **Allemagne et Pays-Bas** : la bibliothèque est presque vide pour ces produits. 0 résultat sur « Katzentransporttasche », « Katzenrucksack », « Katzentasche », « kattentas », « draagtas kat » et « transporttas kat », alors que « Katze » et « kat » renvoient 7 461 et 6 583 pubs. Le seul cas long est néerlandais : Explorepets, 219 jours.

### 6.6 Ce qu'on ne peut pas reprendre tel quel (gate HALAL)

- **Fausse urgence qui dure** :
  - Kitastic « TODAY ONLY! 50% OFF! » depuis 65 jours, sur 56 versions ;
  - Weloca « Stock limité », « Scorte limitate » et « Edizione limitata » en titre depuis 111 à 190 jours ;
  - Pawras « When this batch is gone, the price goes back up » ;
  - Vezano « -42 % t/m zondag 1 november » : à vérifier.
- **Chiffres et avis** : « 10,000+ Satisfied Cat Parents » et « 4.8/5 » (Pawras), « World's #1 Selling » (Travel Cat). Ne se reprend qu'avec nos propres chiffres, vérifiables.
- **Femmes à l'image** : voir 6.3.
- **Page « Europe 1 »** : elle fait tourner la pub Weloca sous le nom d'un média. C'est une page détournée ou renommée.

## 7. Ce qui a été bloqué, et les limites

- **Rien de bloqué.** Aucun captcha, aucune demande de connexion à l'écran sur Meta : la page renvoie parfois un statut HTTP 403, mais les résultats s'affichent sans compte. Aucun 429 ni page « sorry » sur Transparency (27 chargements de page et 15 appels directs, à 16 s d'écart).
- **Page détail Meta (`?id=`)** : elle reste blanche sans compte. Les cartes manquantes ont été capturées en relançant les recherches. Sur certaines captures, la barre « Active status » collante cache le haut de la carte (l'ID est dans le nom du fichier).
- **Allemagne et Pays-Bas** : 0 résultat sur 4 des mots-clés demandés. J'ai ajouté 6 variantes et 2 recherches de contrôle.
- **US et « sac chat » (FR)** : trop de résultats pour tout lire. J'ai lu les ~150 premiers groupes par impressions, puis toutes les pubs filtrées « avant le 30-08 » (US). Couverture incomplète pour « sac chat » (1 375 résultats, presque tous hors sujet).
- **Date de début** : c'est celle de la version visible. Une pub relancée sous un nouvel ID paraît plus jeune qu'elle n'est. Les résultats de recherche ne donnent ni dépenses ni affichages : la durée est la seule preuve lue sur Meta.
- **Transparency** :
  - une annonce Shopping ne montre qu'un produit, plus 3 variantes, pas tout le catalogue ;
  - les prix sont souvent masqués (« [Prix] ») ;
  - la grille « 30 derniers jours » affiche aussi des annonces plus anciennes : seule la liste renvoyée par la page compte ;
  - Zoomalia n'est lu qu'en échantillon.
- **Domaines vérifiés en plus de la liste** : weloca.co, doulia-store.com, cabaia.fr, petnov.shop, colody.fr et mousty.shop (trouvés à l'étape 1), et chatfilou.com (relevé concurrents du jour).

## 8. Fichiers

- `captures/meta/` : une capture de carte par pub retenue, nommée `<pays>_<date de début>_<ID>.jpg`. Seul manque Vet2Go du 27-10 (témoin récent).
- `captures/transparency/` : la grille de chaque domaine (`<domaine>.jpg`) et le détail des 7 annonces produit (`<domaine>_<CR…>.jpg`).
- `planches/` : premiers visuels de toutes les pubs retenues (4 planches) et vignettes Shopping.
- Données brutes (JSON de chaque recherche et appel), hors livrable : dans le dossier temporaire de la session du 2026-10-29 (non conservées).
