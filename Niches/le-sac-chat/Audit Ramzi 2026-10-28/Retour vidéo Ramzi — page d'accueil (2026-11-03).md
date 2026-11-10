---
type: retour-audit
niche: le-sac-chat
page: accueil
auteur: Ramzi
recu: 2026-11-03
video: ~/Desktop/audit ramzi/Home-le-sac-chat.mov
transcript_brut: raw/transcripts/2026-11-03-ramzi-audit-home-le-sac-chat.md
---

# Retour vidéo de Ramzi : page d'accueil le-sac-chat

Vidéo de 15 min 04 s, reçue le 2026-11-03, en réponse à l'audit envoyé le 2026-10-28 (même dossier). Le transcript Whisper brut est dans `raw/transcripts/2026-11-03-ramzi-audit-home-le-sac-chat.md`. Ce fichier croise ce que Ramzi dit avec ce qu'il montre à l'écran (une image relevée toutes les 5 secondes). Quand il pointe un élément sans le nommer, l'élément visé est écrit entre crochets. Les horodatages sont au format mm:ss.

Ses outils à l'écran : des extensions Chrome signées « @mayboutik » (« Structure Hn », « Unicité de l'information », « Audit images »), les DevTools en vue iPhone 16 et le code source de la page.

## Ce qu'il attend : la liste des corrections

### Hero

1. **Changer la sous-ligne « Du chaton au Maine Coon de 10 kg ».** « Maine Coon » ne parle pas à tout le monde. Il veut une phrase qui concerne tous les visiteurs et qui pousse à l'achat ou lève un frein à l'achat. (00:50)
2. **Les étoiles « 4.8 » ne doivent pas tromper.** Tout le hero est un lien vers `/collections/sac-a-dos-pour-chat`. Il clique sur les étoiles et tombe sur la collection, pas sur les avis. « Faut pas faire de clics trompeurs comme ça. » (01:58)
3. **Le badge « Livraison gratuite » et les étoiles prennent trop de hauteur.** Les présenter autrement. (02:10)
4. Simple question, pas une consigne : tout le hero envoie vers « Sac à dos pour chat ». À toi de voir si c'est la meilleure collection. (01:20)

### Cartes collections « Sac de transport pour chat »

5. **Le sujet de la photo (le sac, le chat, l'homme) doit être au centre, sac bien visible.** (02:26 à 03:58)
   - « Sac de transport pour chaton » (sac bulle) : bonne, « c'est bien mis en avant ». C'est le modèle.
   - « Sac transport chat extensible » (homme en blouse de dos chez le vétérinaire) : on voit surtout l'homme de dos, le sac est au fond.
   - « Sac de transport pour 2 chats » (gare) : sac légèrement excentré. « La plus acceptable » des trois à refaire.
   - « Caisse de transport pour chat » (quai de gare) : pas réaliste. L'image montre un sac et non une caisse, posé ouvert dehors, avec un chat qui dort.

### Identité visuelle

6. **Trop de couleurs** : rose, bleu-violet, noir, rosé, gris. Il ne voit pas l'intention. Il ajoute « on se prend pas trop la tête non plus sur ça ». (03:58)

### Bloc « Sac de transport pour grand chat : 7 kg, 10 kg et XXL »

7. **Le bouton « Découvrez nos sacs chat » envoie vers `/collections/sac-de-transport-avion-pour-chat`.** Il doit envoyer vers la collection des grands chats. Le reste du bloc est validé. (04:47)
   Il vérifie aussi en vue mobile : la liste à puces est une vraie liste, la hauteur est acceptable (« j'ai vu pire largement »).

### « Nos sacs bestsellers »

8. **Afficher le montant économisé** dès que l'économie a au moins deux chiffres (exemple : 69,99 € au lieu de 87,49 €, soit 17,50 €). Selon lui, le prix barré seul n'est pas perçu comme l'économie. (05:37)
9. **Le bouton « ACHETER » ouvre la fiche, il n'ajoute pas au panier.** « Fais attention aux mots que tu emploies. » C'est un bouton « voir », pas un bouton « acheter ». (06:23)

### Enchaînement des sections

10. **Bloc « Sac de transport pour chat : confort et ventilation ».** Le bouton mène vers `/collections/sac-transport-chat-extensible`, mais le texte parle de confort et de ventilation : il manque le lien logique entre le texte et le bouton. Après réflexion il précise : « le problème c'est le texte, pas le lien », car ce bloc redit ce que disent déjà les blocs précédents. Il signale aussi « il manque un espace là » [probablement au-dessus de ce bloc, collé aux bestsellers]. (06:40 à 07:09)
11. **Ne pas enchaîner deux sections du même type visuel.** « Confort et ventilation » puis « Le meilleur sac de transport pour chat : extensible, avion, sac à dos » ont la même forme (image + texte + bouton rose). Il a cru que le second menait à une collection, alors que son bouton est « Notre histoire ». Présenter « Notre histoire » autrement et revoir les mots, qui font penser à une collection. (07:09 à 08:20)
12. [Lecture probable] **Remonter un carrousel produit entre ces deux blocs** pour casser la répétition : « tu pourrais inverser, tu fais monter ça entre les deux et ça passe ». À l'écran, il passe des bestsellers au bloc confort, puis au bloc « Notre histoire » et au carrousel « Pour les grands chats (7-10 kg) ». (08:41)

### Texte SEO replié en bas de page

13. **Supprimer le bloc « En savoir plus sur l'univers du sac de transport pour chat »** (le texte replié « Sac de transport pour chat : guide complet 2026 », avec ses liens). « Ça sert à rien, ça ne sert vraiment à rien. » Les liens internes se font dans les sections visibles : « on ne le cache pas ». Il le répète à 11:45 : « ça je t'ai dit de le supprimer ». (09:15)

### Balises Hn

14. **Le H1 est caché.** Le H1 existe (« Sac de transport pour chat », `h1.hero-title-seo`), mais le titre que l'on voit est un `<p class="hero-title" aria-hidden="true">`. « Tu as mis le H1, tu l'as caché. » (09:35 à 10:55)
15. **Code trop lourd.** CSS en ligne partout, « c'est tout fait avec de l'IA, ça se voit ». Il demande un code « plus fluide, plus allégé ». (10:15 à 11:01)
16. **Pas de H4 sur les titres d'avis** (« Excellent produit ! », « Parfait pour mon chat »…) : mettre du `<p>`. Les H2 et H3 sont validés. (11:01 à 11:47)

### Liens internes : une seule fois chaque URL par page

La règle qu'il pose (11:47) : « sur chaque page, il faut que tu envoies qu'une seule fois vers un lien ». Lu dans l'extension « Unicité de l'information » :

17. **Produits : 24 liens pour 8 produits.** Chaque carte fait 3 liens vers la même fiche (l'image, le titre, le bouton). Il veut un seul lien qui englobe toute la carte. Valable pour les bestsellers et pour « Pour les grands chats ». (11:47 à 12:45)
18. **Collections : 14 liens, dont des doublons.** (12:45 à 13:19)
    - `sac-transport-chat-extensible` ×3 : la carte collection, le bouton du bloc confort, le texte replié.
    - `sac-a-dos-pour-chat` ×2 : le hero, le texte replié.
    - `sac-de-transport-avion-pour-chat` ×2 : le bouton du bloc grand chat, le texte replié.
    Supprimer le texte replié (point 13) et corriger le bouton grand chat (point 7) règle ces trois cas.
19. **`/collections/all` : lien inutile, à supprimer.** Il le trouve dans le tiroir panier. (13:15)
20. **Blog : 8 liens pour 4 articles.** Chaque article fait 2 liens (la carte entière et le titre). Un seul. Il soupçonne aussi un lien de plus en mobile. (13:19 à 14:05)
21. **Le bouton « Voir ce sac » du quiz pointe vers `/` (l'accueil).** « Voir ce sac, faudrait voir où c'est que tu l'as mis. » (14:05)

### Images

22. **Deux images trop lourdes**, chargées en 1920 px pour un affichage en 300 × 300 : (14:05 à 14:45)
    - `sac_chat_modifie_1_5b9d054c…webp` : 779 Ko (carte « Sac de transport pour 2 chats »)
    - `sac_ferme_chat_ferme_1080x1080_b98…webp` : 536,5 Ko (carte « Caisse de transport pour chat »)
    Le reste est correct : la bannière mobile à 202 Ko est « raisonnable », 22 images toutes en WebP, 0 alt manquant, 2,86 Mo au total.

### Ce qu'il valide

- Les trois questions du haut de page (qui es-tu, comment peux-tu m'aider, pourquoi toi) : « pour moi tu as fait le job ». Il précise que la quasi-totalité des élèves n'y arrive pas.
- Le quiz « Quel sac est fait pour votre chat ? » : « très très bien fait ».
- Les H2 et H3.
- La conclusion : « pas tant de trucs que ça à rajouter, elle est propre ta page d'accueil ». Il termine par « relance-moi pour la suite ».

## Transcript annoté, dans l'ordre de la vidéo

**00:00 à 00:50.** À l'écran : le hero (bandeau « Tout à -20 % cet automne · Livraison gratuite », titre « Sac de transport pour chat confortable, ventilé et sécurisé », bouton « Découvrir nos sacs pour chat », étoiles 4.8). Il dit : « quand on arrive tu dois répondre aux trois questions : qui es-tu ? Le Sac Chat, très beau logo. Comment est-ce que tu peux m'aider ? Avec des sacs pour chat, c'est écrit dans le nom, il y a un chat avec un sac. Pourquoi est-ce que je te choisirais toi et pas un autre ? Parce qu'ils sont confortables, ventilés et sécurisés. Pour moi tu as fait le job. »

**00:50 à 01:36.** À l'écran : son curseur sur « Du chaton au Maine Coon de 10 kg », puis un clic dans l'image qui ouvre la collection « Sac à dos pour chat ». Il dit : « le Maine Coon on connaît, mais ça parle pas forcément à tout le monde. Tu vas mettre quelque chose qui va pousser à l'achat ou quelque chose qui lève le frein à l'achat. » Puis : « quand tu cliques n'importe où ça t'amène vers les sacs à dos pour chat, c'est toi qui sais si c'est la meilleure collection. » Il demande aussi si tu fais plusieurs sites, puisque tu es en recherche de niche en même temps que l'audit.

**01:36 à 01:58.** À l'écran : rien de nouveau, il lit ton méga menu « sur mon autre écran » (les volumes de ton message). Passage confus au son : il cite « 8 130 » et une histoire de somme des volumes que le méga menu n'additionne pas, puis « là c'est mieux ». Rappel : sa consigne précédente était de donner le volume du mot exact, pas la somme.

**01:58 à 02:26.** À l'écran : il clique sur les étoiles 4.8 et arrive sur `/collections/sac-a-dos-pour-chat`. Il dit : « c'est dommage, quand on clique sur les avis on peut pas les voir. Faut pas faire de clics trompeurs comme ça. Je pense que tu peux faire mieux niveau présentation pour livraison gratuite et les avis, ça prend trop de place en hauteur. »

**02:26 à 03:58.** À l'écran : les 4 cartes collections. Il passe le curseur sur chaque photo (détail au point 5). Il dit : « si tu veux le sujet sur une photo, le mieux c'est qu'il soit au centre. » Sur la carte « Caisse » : « c'est pas réaliste, je pense pas qu'il y a des gens qui ont un sac de transport pour chat, une caisse en plus, une caisse ça c'est un sac, et qui le laisse ouvert dehors. Le sujet de la photo c'est le sac, le chat, plus l'homme. »

**03:58 à 04:47.** À l'écran : le quiz (poids du chat, nombre de chats, puis résultat « Le plus populaire · Sac à dos extensible · Voir ce sac »), puis retour en haut de page. Il dit : « Quel sac est fait pour vous, c'est très très bien fait. » Puis, sur l'ensemble : « il y a du rose, du bleu, du noir, une sorte de rosé et du gris, je trouve qu'il y a trop de couleurs. »

**04:47 à 05:33.** À l'écran : le bloc grand chat. Un clic sur « Découvrez nos sacs chat » ouvre « Sac de transport chat avion ». Puis la vue mobile dans les DevTools. Il dit : « le problème c'est que ça envoie pas vers la collection pour les gros chats, donc corrige ça. » Il croit voir une fausse liste à puces, vérifie dans le code, puis se reprend : « non c'est vrai, j'ai rien dit. »

**05:33 à 06:23.** À l'écran : les bestsellers (prix, prix barré, dimensions, étiquettes, bouton « ACHETER »). Il dit : « quand il y a deux chiffres minimum c'est bien de mettre le montant économisé aussi, parce que le montant de base barré, psychologiquement, c'est pas l'économie qu'on fait. »

**06:23 à 06:40.** À l'écran : un clic sur « ACHETER » ouvre la fiche « Sac de transport zippé pour chaton », sans ajout au panier. Il dit : « attention, quand j'appuie ça achète pas. Faut que tu fasses attention aux mots que tu emploies. Le bouton c'est un bouton voir, c'est pas un bouton acheter. »

**06:40 à 08:20.** À l'écran : le bloc « Confort et ventilation », dont le bouton ouvre la collection extensible, puis le bloc « Le meilleur sac… » avec son bouton « Notre histoire ». Il dit : « il faut qu'il y ait un lien entre ce que tu dis et le bouton : pourquoi ça parle de confort et de ventilation ? Le problème c'est le texte, c'est pas le lien. » Puis : « je te conseille de ne pas enchaîner plusieurs sections qui sont les mêmes types de sections. Là tu renvoies vers une collection, là vers une collection… ah non, c'est vers notre histoire. C'est parce que les mots que tu as utilisés, j'ai l'impression que c'est une collection. Le même type visuel de section, ça porte à confusion. Présente ta chose différemment. »

**08:20 à 09:00.** À l'écran : il remonte toute la page pour récapituler l'ordre (collections, quiz, bloc collection, produits…). Il dit : « t'as ça qui est très très puissant, le fait de remettre un bloc de produits. Tu pourrais inverser, tu fais monter ça entre les deux et ça passe. »

**09:00 à 09:35.** À l'écran : « Pour les grands chats (7-10 kg) », les avis, le blog, la FAQ, puis le texte replié qu'il déplie. Il dit : « ça je te déconseille clairement, ça ne sert vraiment à rien. Toute cette section : si t'as du lien à faire, fais-le dans les différentes sections, on ne le cache pas. »

**09:35 à 11:01.** À l'écran : l'extension « Structure Hn », puis le code source et l'inspecteur sur le hero. Il dit : « ton H1 je le vois pas clairement. On va partir dans le code. Tu as mis le H1, tu l'as caché mon frère. C'est tout fait avec de l'IA, ça se voit, le CSS qu'il met comme ça c'est chaud. Il faudra que tu fasses quelque chose au niveau du code qui soit plus fluide, plus allégé. »

**11:01 à 11:47.** À l'écran : les étiquettes Hn posées sur la page (H2 sur les sections, H3 sur les cartes, H4 sur les titres d'avis, H3 sur la FAQ). Il dit : « H2, H3, t'as bien fait le travail. H4 je ne le mettrais pas, je mets du P. Et ça [le texte replié] je t'ai dit de le supprimer. C'est bon pour moi. »

**11:47 à 13:19.** À l'écran : l'extension « Unicité de l'information » (détail aux points 17 à 19). Il dit : « la règle c'est que sur chaque page tu envoies qu'une seule fois vers un lien. Là t'as 3 liens qui envoient vers ce produit, c'est un thème mal codé. Si tu peux changer au niveau du code, faire en sorte que peu importe où on clique ça va vers cette fiche produit, un seul lien qui englobe tout, ça va améliorer grandement le maillage interne. » Puis sur les collections : « un lien là et un lien ici, c'est pas bon. Collection all, ça sert à rien, faut le supprimer. »

**13:19 à 14:05.** À l'écran : la section blog et ses doublons. Il dit : « il y a un lien sur tout l'encart, c'est bien, mais il y a un lien différent sur le nom de l'article. Ça revient vers la même URL, mais c'est un autre lien. Soit il y a deux liens, soit sur mobile il y a un autre lien. C'est important pour le maillage interne. »

**14:05 à 14:51.** À l'écran : les « Autres liens » de l'extension (« Voir ce sac » vers `/`), puis l'extension « Audit images ». Il dit : « voir ce sac, faudrait voir où c'est que tu l'as mis. » Puis : « c'est raisonnable c'est du 200. Celle-là en 700 Ko faut l'optimiser, celle-là aussi, 500 Ko. Après on est ok. »

**14:51 à 15:04.** Il dit : « il n'y a pas tant de trucs que ça à rajouter, elle est propre ta page d'accueil. Relance-moi pour la suite. »

## Points à arbitrer avant d'appliquer

- **Point 13 contre notre règle actuelle.** Le vault garde le texte SEO replié (cours La Meute 9.12 sur la balise `summary`/`details`, et la règle « replié, jamais retiré » sur les collections). Ramzi demande de le retirer de l'accueil et de faire les liens dans les sections visibles. Ses doublons de liens (point 18) viennent en partie de ce bloc.
- **Point 8 et le gate HALAL.** Afficher l'économie en euros met le prix barré en avant. Le prix barré doit rester un vrai prix de référence.
