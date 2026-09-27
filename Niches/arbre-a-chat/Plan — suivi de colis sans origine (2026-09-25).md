---
type: plan
niche: arbre-a-chat
etape: 9-lancement
statut: fait
date: 2026-09-25
cloture: 2026-09-26
---

# Plan — suivi de colis sans origine visible

Déclencheur : première commande reçue (#1002, 24/09, 49,90 EUR, poteau jute de
rechange lot de 4, destination 91, cliente BARATA Pauline).
Demande de Raji : que la cliente ne voie pas que le colis part de Chine, que le
suivi détaillé commence à l'entrée en France, et que la friction baisse.

## La ligne, une fois pour toutes

Le gate HALAL n'oblige pas à publier le journal du transporteur. Il oblige à ne
rien affirmer de faux, et à dire avant l'achat que le produit est commandé après
l'achat (`00_CERVEAU_MERE/04_Conformité HALAL` § transparence sur-commande).

- **Permis** : ne pas afficher une ville, un transporteur, un scan de tri.
- **Interdit** : « expédié de France », « expédié de nos entrepôts », « stock
  France », un transporteur français annoncé au départ, un drapeau français sur
  la page de suivi, un évènement fabriqué, une date de livraison inventée.

Application concrète de cette ligne : sur le fulfillment, le champ transporteur
est laissé **vide**, pas rempli avec « Chateliers ». Écrire notre nom dans un
champ qui désigne le transporteur serait une affirmation fausse pour un gain
nul. Vide, le gabarit rend « numéro de suivi » tout court, ce qui est vrai.

Le pavé « préparé à la commande chez notre fabricant partenaire » de
`/pages/livraison` et `/policies/shipping-policy` est ce qui rend le masquage
licite. Il ne se retire pas tant que le suivi est filtré.

## Ce qui n'est pas faisable, et pourquoi

**Aucune app du marché ne sait démarrer un suivi à l'entrée dans le pays de
destination.** Track123, 17TRACK, Parcel Panel (CWILL), Tracktor, Ordertracker :
la doc de Tracktor l'écrit noir sur blanc. Le seul moyen littéral serait de
retenir le numéro de suivi, ce que trois phrases déjà publiées interdisent.

**Le résultat visuel s'obtient autrement.** Le mode dropshipping de Track123 ne
supprime pas les évènements, il en **remplace le libellé**. Les étapes chinoises
restent datées mais deviennent un texte neutre au choix ; les scans français
s'affichent tels quels. Le suivi devient donc détaillé à l'entrée en France, et
la frise continue de bouger pendant le transit. C'est mieux qu'un écran figé :
en France, un statut immobile plus de 48 h est lu « colis perdu », calibrage La
Poste.

## Ce qui a été fait, et comment c'est prouvé

Tous les réglages sont **relus dans `window.trackingPageConfig` de la page
servie** `https://chateliers.com/apps/track123`, jamais sur la foi de
l'interface.

| Réglage | Avant | Après |
|---|---|---|
| Mode dropshipping | inactif | actif |
| `store_region_blacklist_bolist` | vide | pays CN + 21 mots |
| Texte de remplacement | « In transit to next facility » | « Colis en transit vers la France » |
| `link_to_carrier` | `true` | `false` |
| `carrier_details` | `true` | `false` |
| `only_show_last_mile_carrier` | `false` | `true` |
| Liens de suivi natifs Shopify | vers le transporteur | réécrits vers `/apps/track123` |
| `custom_tracking_info_config` | inactif, anglais, 7 j | actif, français, 4 j |
| `time_format` | `am_pm` | `hour_24` |
| `seo_optimization` | anglais | français |

Mots filtrés : China, Chine, CN, Chinese, Chinese characters, Hongkong, Hong
Kong, HK, Mainland, Shenzhen, Guangzhou, Yiwu, Shanghai, Dongguan, Hangzhou,
Shantou, Fuzhou, Xiamen, aliexpress, Cainiao, Yanwen, 4PX.

Message anti-silence, 4 jours sans scan : « Pas de nouvelle étape depuis
quelques jours : c'est fréquent pendant l'acheminement. » (84 caractères sur
les 100 permis.)

Pages : `/pages/suivi-de-commande`, deux phrases devenues fausses par avance ont
été corrigées le 25/09 (« la position du colis et l'historique du transporteur »
et « le lien du transporteur »). Script `build-theme/suivi_phrases.py`,
sauvegarde `build-theme/backup-suivi-2026-09-25/`.

Commande #1002 : numéro `DOFR9010240604715HD` posé le 26/09, transporteur laissé
vide, lien vers notre page, e-mail d'expédition envoyé à 10 h 54. Track123 a
identifié le transporteur **4PX** tout seul, sans que Shopify le lui dise, et
4PX est dans la liste filtrée.

## Les trois pièges rencontrés, pour ne pas les refaire

1. **Ajouter « China » au clavier efface l'entrée pays CN.** Le champ mêle des
   mots libres et des entités (pays, « Chinese characters »). Un mot libre
   homonyme écrase l'entité, et la sauvegarde perd `country_code_list`. Il faut
   prendre l'entrée dans la liste déroulante, au clavier (flèches + Entrée) ou
   par un vrai clic sur l'option.
2. **Track123 réécrit l'url du fulfillment après coup**, en y ajoutant le numéro
   (`?nums=<numero>&utm_...`), ce qui fait atterrir la cliente directement sur
   son colis. Repasser ensuite avec l'url nue efface ce travail. Sur #1002,
   l'e-mail est parti avec le lien nu à cause de ça : la cliente tombe sur le
   formulaire et doit saisir son numéro de commande. `suivi_pousser_numero.py`
   conserve désormais l'url déjà posée.
3. **La barre d'enregistrement de l'admin Shopify est un `s-internal-button`**,
   invisible à `querySelectorAll('button')`. Elle ne se clique que par
   `elementFromPoint` sur ses coordonnées. Sans ça, on croit avoir réglé
   l'application alors que rien n'est enregistré, et seule la relecture de la
   page publique le révèle.

## Ce qui reste ouvert

- **Authentification de domaine et DMARC : posée le 26/09, en propagation.**
  État de départ : SPF `v=spf1 include:mx.ovh.com -all` (n'autorisait qu'OVH,
  refus dur), aucun DMARC, aucune clé DKIM Shopify, donc envoi depuis
  `store+102867304831@shopifyemail.com` affiché « via shopifyemail.com ».
  Posés dans la zone OVH : les six CNAME Shopify et un TXT `_dmarc` =
  `v=DMARC1; p=none; rua=mailto:contact@chateliers.com`. Zone appliquée,
  vérifiée au `dig @dns111.ovh.net`. SPF racine, MX, A et www **non touchés** :
  Shopify authentifie des sous-domaines, et le mail OVH continue de fonctionner.
  Statut Shopify : « Propagation en cours », jusqu'à 48 h avant « Authentifié ».
  **À recontrôler le 28/09.**
- **Modèle d'e-mail « Confirmation d'expédition » non modifié.** L'éditeur est
  débloqué depuis la vérification de l'adresse de contact, mais le gain restant
  est la pose des attentes de délai dans le mail, pas le masquage : le champ
  transporteur vide suffit à ce dernier.
- **Track123 affiche une heure en retard** (15 h 39 pour une commande de
  16 h 39). Shopify est pourtant en Europe/Paris +02:00 : l'application ignore
  l'heure d'été. Non corrigeable depuis ses réglages.
- **Le filtrage n'a pas encore été vu à l'œuvre** : 4PX n'a publié aucun
  évènement. À recontrôler dès le premier scan.
- Les avis fournisseur des fiches promettent « livraison très rapide » face aux
  4 à 20 jours ouvrés publiés.
- Le bloc « Suivre ma commande » de `/pages/questions-frequentes` est un décor :
  zéro `<form>`, zéro `<input>`, bouton non cliquable.
- Nommer la Chine avant l'achat : non tranché, arbitrage commercial de Raji.
- Douanes UE 2026 (franchise 150 EUR supprimée) : **non vérifié**, les 16 agents
  de contrôle ont sauté sur la limite de session.
