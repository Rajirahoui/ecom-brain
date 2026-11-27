# Fiche produit tabouret : deux sections image + texte communes à toutes les fiches

Date : 2026-11-27. Validé par Raji (« ok go ») sur la proposition faite dans la conversation.

## Intention

Raji : « dans la première section image avec texte de toutes les fiches produit je veux une image qui peut aller dans toutes les fiches prod et qui sert pour le SEO et le client surtout. Fais-moi 2 sections image texte, il faut qu'elles servent à retirer des frictions aux clients, elles doivent être utiles. »

## Ce qui change

1. **Section « Quelle hauteur d'assise pour votre tabouret de bar ? »** (`tb-p-hauteur`, juste sous les 4 avis) : le schéma dessiné est remplacé par une vraie photo. On y voit un îlot de cuisine et un mètre ruban déroulé du sol jusqu'au plateau. Aucun tabouret reconnaissable n'apparaît, pour que la photo aille sur toutes les fiches. Le texte actuel est gardé et enrichi : mots du client, mots en gras, sémantique.
2. **Nouvelle section « Comment reconnaître un tabouret de bar solide ? »** (`tb-p-solidite`). Elle répond à la solidité, première douleur du persona (34 % des avis de 1 à 3 étoiles) et à l'objection « pas cher, ça ne vaut rien ». Elle se place sous les deux sections de hauteur (« Le bon tabouret en 3 étapes »), comme prévu dans `Copy.md`. La photo montre un adulte installé à un îlot, cadré au-dessus de l'assise, sans modèle reconnaissable. Le texte couvre les points à vérifier : piétement, vérin et socle, charge maximale, pied bancal, vis à resserrer. Il renvoie aux caractéristiques de la fiche et à la garantie légale de 2 ans.

## Approches considérées

- **Solidité** (retenue) : la plus grosse douleur, et un texte vrai sur toutes les fiches puisqu'il guide au lieu de promettre.
- **Confort pour manger** : proposée en option 2, non retenue par Raji.
- **Montage** : écartée, parce que « outils fournis » n'est pas prouvé sur les 135 modèles.

## Contraintes

- **Rien de faux sur une fiche.** La charge s'écrit « quand le fabricant la donne », car seules 165 fiches sur 315 la donnent. Aucune promesse qui dépend d'un modèle.
- **SEO** (mémoires `seo-regles-hn-raji`, `accueil-sections-texte-seo`) : « tabouret de bar » dans chaque H2, un texte vrai avec du `<strong>` jamais doublé sur la page, alt descriptif, nom de fichier en mots-clés, jeu des devinettes passé par un devineur neutre.
- **Images par Codex** (gratuit). Montrées à Raji avant la pose.
- **Publication.** Thème dupliqué, préversion, puis « go » de Raji. Aucune mention de la Chine ni de Temu.

## Laissé au constructeur

- Mise en page : image à gauche et texte à droite, sur fond crème, comme sur l'accueil (`.hauteurs-bloc`). En mobile, l'image passe au-dessus du texte.
- Images posées par `image_picker` dans `product.json`, avec `image_url` et `srcset`.
