---
type: livrable
title: Carrousels produit, sol-plafond 256 cm (CHAT-A7, A8, A9)
niche: arbre-a-chat
statut: 30 slides en ligne ; 6 slides fausses remplacées le 2026-09-30 (vert 03, 05, 09 ; brun 03, 05, 09)
updated: 2026-09-30
tags: [ecom, carrousel, images, arbre-a-chat]
---

# 🖼️ Carrousels des trois sol-plafond 256 cm

> [!danger] Corrigé le 2026-09-30 : cette note se trompait sur les cotes du vert et du brun
> Le visuel de cotes ci-dessous est celui du **beige** (`AMT0296BG`). Le vert (`AMT0249GN`) et le
> brun (`AMT0249BN`) sont un autre châssis, que le fabricant publie à **230 à 252 cm** sur base
> 40 × 44. La section « Pourquoi les cotes ne sont pas les mêmes sur les trois » supposait à tort
> que hauteur et charge valaient pour les trois. Et la consigne de la slide 03 imposait une corde
> naturelle sur planche nue : juste sur le beige, fausse sur le vert (corde teintée verte, plateaux
> en peluche). Détail, preuves et slides remplacées : `Fiches, sol-plafond en trois coloris (2026-09-29).md`.

> Trois fiches DRAFT ouvertes le 22/09, galeries vides sauf une ou deux photos fournisseur.
> 10 slides par coloris, carré 1254 × 1254, grammaire « arbres » de la spec des carrousels.
> Pilote : `build-theme/carrousel_solplafond.py`. Pose sur Shopify : `build-theme/medias_solplafond.py`.

## Ce que l'ouverture des galeries a appris

Les trois coloris ne sont **pas le même objet repeint**, et c'est ce qui décide de la production.

| Coloris | SKU | Code PAWZ | Ce que la galerie montre |
|---|---|---|---|
| beige | `CHAT-A8-BEIGE256` | `AMT0296BG` | crème et bois clair, niche coffre, hamac large |
| vert | `CHAT-A7-PALMIER` | `AMT0249GN` | colonnes vert sauge, niche verte, rampe |
| brun | `CHAT-A9-CHAMPIGNON` | `AMT0249BN` | poteaux bruns, plateaux verts, marche et hamac champignon rouges |

Conséquence : **aucune slide où le produit se voit ne se mutualise**. Partager un macro de sisal crème
sur la fiche brune montrerait un article que l'acheteur ne recevra pas, ce qui est une description fausse
au sens du gate HALAL. Seules la synthèse (rendue par code) et le carton (aucun produit dedans) sont
communs. Le schéma des poteaux de rechange, qui mutualisait trois slides sur cinq, ne s'applique pas ici.

## Les quatre verrous

1. **Produit** : `refs/chat-a7-palmier/produit/`, `refs/chat-a8-beige256/produit/`, `refs/chat-a9-champignon/produit/`.
   Packshot PAWZ par coloris, lifestyle quand il existe, et le visuel de cotes du fournisseur.
   Récolte du 25/09 sur la PDP `1005009936581189` ouverte en Chrome visible, 42 fichiers, 23 exploitables.
2. **Vivant** : `refs/vivants/chat-tabby-reel.jpg`, rappelé dans chaque prompt qui contient le chat.
   Un seul chat sur les trois carrousels, celui de toute la boutique.
3. **Typographie** : serif Young Serif, ligne à 9 % de la hauteur, deux lignes maximum, brun d'encre
   `#2B1F14`, alignée à gauche, marge 6 %, aucun cadre. Le moteur choisit l'emplacement.
4. **Décor** : l'appartement parisien de toute la boutique, parquet chevrons, moulures, canapé bouclette,
   palette `#2B1F14 · #B4532A · #FDFBF7 · #F5EFE6 · #EDE4D3 · #E2D7C3`. Les slides validées de
   `assets/chat-a1-184/` servent de référence de mise en scène, une par rôle.

## Les 10 slides

| # | Fichier | Idée unique | Texte gravé | Source de la valeur |
|---|---|---|---|---|
| 01 | `01-packshot.png` | le produit seul, pour le flux Shopping | **aucun texte** | — |
| 02 | `02-salon.png` | il prend la hauteur, pas le sol | Le plafond devient son terrain. | angle BRIEF |
| 03 | `03-sisal.png` | la matière qui tient les griffes, macro | Poteaux gainés de sisal. | `specs.matiere` |
| 04 | `04-calage.png` | il se cale, rien à percer | Elle se cale, rien à percer. | `specs.montage` |
| 05 | `05-hauteur.png` | la hauteur, du sol au plafond | 237 à 256 cm, du sol au plafond. | visuel de cotes fournisseur |
| 06 | `06-niche.png` | la niche habitée | beige : Sa niche fermée, 40 × 28 cm. · vert et brun : Il a sa pièce à lui. | visuel de cotes (beige seul) |
| 07 | `07-griffes.png` | le chat griffe le sisal | Le sisal est là pour ses griffes. | `specs.matiere` |
| 08 | `08-hamac.png` | le hamac habité, tout en haut | beige : Le hamac fait 33 cm de large. · vert et brun : Le hamac, tout en haut. | visuel de cotes (beige seul) |
| 09 | `09-synthese.png` | synthèse quatre coins, **rendue par code** | Sisal naturel · 237 à 256 cm · 20,5 kg annoncés · Sans percer | visuel de cotes fournisseur |
| 10 | `10-carton.png` | le carton reçu | Livraison offerte en France. | réglage boutique, repris de A1 |

## Pourquoi les cotes ne sont pas les mêmes sur les trois

Le visuel de dimensions du fournisseur documente **le coloris crème** : hauteur totale 237 à 256 cm,
colonne 230 cm, base 48 × 40, niche 40 × 28 × 30, hamac haut Ø 33, plateau Ø 30, charge statique totale
annoncée 20,5 kg. La hauteur et la charge sont annoncées sur les trois fiches, les autres cotes ne le
sont que là. Règle du plan des 15 produits appliquée telle quelle : **une cote absente du tableau
fournisseur ne s'affiche pas**. La niche et le hamac ne portent donc un chiffre que sur le beige.

## Ce qui ne s'affiche pas, et pourquoi

- **Le poids du produit** : jamais publié par le fabricant. Aucune slide ne l'avance.
- **La charge par plateau** : seule une charge statique totale est annoncée, et c'est une annonce, pas une mesure.
- **Le délai de livraison** : aucune commande reçue, aucun délai constaté. La slide 10 ne parle que du port offert.
- **Le nombre de niveaux** : compté sur une photo, pas écrit par le fournisseur.

## Gate HALAL

- Zéro visage, zéro personne dans le cadre sur les trente slides. Le prompt l'interdit explicitement.
- Zéro marque : le watermark PAWZ Road présent sur un visuel fournisseur ne survit à aucun rendu.
- Zéro chiffre inventé : la synthèse est rendue par code, pas par le moteur, pour que ses quatre données
  soient exactes au caractère près.
- Les photos fournisseur ne servent que de verrou. Elles sortent de la galerie quand les slides générées
  y entrent, et leur identifiant est consigné dans `build-theme/backup-solplafond-2026-09-25/`.

## Contrôles mécaniques

```bash
md5 -q Niches/arbre-a-chat/assets/chat-a8-beige256/*.png | sort | uniq -d   # aucun doublon silencieux
python3 Niches/arbre-a-chat/build-theme/medias_solplafond.py --lire         # état des trois galeries
```

Puis ouverture des dix fichiers un par un : chacun montre ce que son nom annonce. Le moteur rejoue la
composition précédente, et le téléchargement rapporte parfois l'image d'avant.

## Ce que la série a coûté en outillage, et ce qui est réparé

Cinq pannes, toutes corrigées dans les scripts versionnés.

1. **Le client websocket ne répondait pas aux pings et n'assemblait pas les trames fragmentées.** Chrome
   fermait donc la connexion au bout de quelques minutes, en plein milieu d'une attente, et le rendu était
   payé sans être récupéré. `_Scripts/cdp_headless.py` répond maintenant au ping, recolle les trames et
   nomme la fermeture au lieu de boucler.
2. **`DOM.enable` et `Runtime.enable` déversaient les événements de ChatGPT** dans une connexion qui ne
   les lisait jamais. Les commandes utilisées marchent sans, ils sont retirés.
3. **Le bouton d'envoi n'existe qu'une fois les pièces jointes montées.** Le script échouait au premier
   coup d'œil et jetait la génération. Il réessaie pendant 180 secondes.
4. **ChatGPT a changé d'interface en pleine série**, le 25/09 : le composer a perdu l'id
   `prompt-textarea`, le champ de fichiers l'id `upload-photos`, et les messages l'attribut
   `data-message-author-role`. Les sélecteurs visent désormais la fonction (classe `ProseMirror`,
   `accept="image/*"`, composer qui se vide) et non la version de l'UI.
5. **Un rendu est arrivé après 25 minutes** : le tour agentique est bien plus lent que la génération
   directe. L'attente passe de 1 500 à 2 400 secondes.

Deux pièges du moteur se sont bien produits, et les contrôles les ont attrapés :

- le téléchargement a rapporté **la slide 07 à la place de la 08** sur le brun, md5 identique, écartée ;
- le moteur a **teint le sisal en vert** et rendu un plateau en peluche sur le palmier. La consigne de la
  slide 03 nomme maintenant les deux matières, et la slide a été refaite.

## Rappel de sourcing

Les trois fiches portent un `sourcing.marge_note` : le coût est de 82,69 € (vert et brun) et 106,39 €
(beige) contre un prix public Amazon de 106,99 € et 139,99 € tenu par le fabricant lui-même. La marge ne
couvre pas le service. Production lancée quand même sur décision de Raji du 25/09 : les visuels ne
périment pas si le prix bouge. L'arbitrage prix reste dû avant toute mise en ligne, et le SHIP GATE 5/5
avant tout lancement.
