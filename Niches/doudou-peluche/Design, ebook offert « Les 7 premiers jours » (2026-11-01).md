---
type: design
niche: doudou-peluche
marque: Calinuage
date: 2026-11-01
statut: en ligne le 2026-11-03
---

# Design — ebook offert « Les 7 premiers jours » (Calinuage)

> Décidé avec Raji le 2026-11-01, en deux passes de questions, relecture constructeur entre les deux. Rien ne se construit avant son GO sur ce document.
> Modèle de référence : le guide Chateliers, `output/ebook-chateliers/build.py`, `Niches/arbre-a-chat/build-theme/guide_pdf.py`, `guide_heberger.py`, `guide_email.py`.

## 1. Intention

Calinuage vend un cadeau. Le moment qui compte n'est pas l'achat, c'est l'ouverture du colis devant l'enfant. Un guide court, offert avec la commande, occupe ce moment : il donne au parent sept gestes simples pour que la peluche devienne *la* peluche, pas un jouet de plus dans le bac.

Ce que ça sert côté boutique, dans l'ordre :
1. une raison d'acheter chez nous plutôt qu'en marketplace ;
2. un objet qui rassure sur le sérieux de la marque alors qu'aucun avis client n'existe encore ;
3. une après-vente qui désamorce les deux motifs de déception : l'enfant ne s'y attache pas, la peluche se perd.

## 2. Objectifs, non-objectifs, anti-objectifs

**Objectifs**
- Un PDF A4 de 12 pages, lisible sur téléphone, sous 4 Mo.
- Belles images photoréalistes, une seule peluche en fil rouge sur tout le document.
- Produit par script rejouable, pas à la main dans Canva.
- Diffusé comme chez Chateliers : lien stable + bloc dans les e-mails + page publique.

**Non-objectifs**
- Pas de capture d'e-mail, pas de popup, pas d'app d'envoi.
- Pas de version imprimée glissée dans le colis.
- Pas de guide pour la ligne bébé (langes, plaids, couvertures, doudous plats). Peluches seulement.
- Pas de mention sur les 120 fiches produit dans ce lot.

**Anti-objectifs** (ça rate même si le PDF sort)
- Un guide qui parle du produit au lieu de parler de l'enfant. C'est un cadeau, pas une plaquette.
- Une affirmation non vérifiable : conseil de pédiatre inventé, statistique sans source, promesse de sommeil, affirmation sur ce que contient un colis que personne n'a encore reçu.
- Une réouverture du sujet sécurité et certificats, fermé par le pivot du 20/10.
- Un PDF de 12 Mo illisible en 4G (le défaut exact de l'export Canva de Chateliers).
- Une promesse affichée sur le site avant que le circuit sache la tenir.

## 3. Décisions de Raji

Première passe :

| Question | Décision |
|---|---|
| Sujet | « Les 7 premiers jours », transposition du guide Chateliers |
| Lecteur | parent d'un enfant de 3 à 12 ans qui vient de recevoir la peluche |
| Images | zéro personne, scènes d'objet uniquement |
| Héroïne | une seule peluche, fil rouge sur les 12 pages |
| Génération | pilotée par moi via Chrome debug, conversation ChatGPT verrouillée |
| Diffusion | offert avec la commande, pas de capture d'e-mail |
| Format | 12 pages |
| Dernière page | « Pour aller plus loin », sources françaises vérifiées |

Deuxième passe, après relecture constructeur :

| Question | Décision | Ce que ça entraîne |
|---|---|---|
| Périmètre | **peluches seulement** | bloc e-mail conditionné au type `Peluche`, comme Chateliers le conditionne au type `Arbre` ; la page du rituel du soir reste autorisée (BRIEF § 3 : « peluches seulement, jamais la ligne bébé ») |
| Remise en double | **citée, sans le prix** | aucun chiffre dans le PDF, donc il ne périme pas quand la remise bouge |
| Publication | **tout prêt, rien poussé** | le thème en ligne est MAIN, tout push est public ; on construit en local et on attend le GO |
| E-mails | **confirmation + expédition** | deux gabarits à coller par Raji dans l'admin, aucune API n'écrit les notifications |

### Arbitrages que j'ai pris moi-même

| Point | Décision | Pourquoi |
|---|---|---|
| Sécurité en page 02 | supprimée, et la source DGCCRF retirée de la page 12 | le pivot du 20/10 a sorti normes et certificats du site, un guide qui les rouvre relance la question auprès du client |
| Page `/pages/guide-7-premiers-jours` | **noindex**, maillée depuis les 6 articles du 01/11 | `doudou-endormissement.html` et `laver-un-doudou.html` couvrent déjà le terrain des pages 06 et 08 ; une page de plus leur mange leurs mots-clés |
| Peluche héroïne | l'ours de `ours-boucle` (référence réelle du catalogue) | le lecteur peut vouloir l'acheter ; on ne met pas en avant un ours qui n'existe pas |
| Décor des images | l'ours seulement, jamais la scène de `cal-chambre.jpg` | berceau à barreaux et mobile = décor de nourrisson, contredit la cible 3-12 et la règle de couchage |
| Contenu du colis | aucune affirmation | zéro commande reçue, le délai n'est même pas constaté (BRIEF § 0) ; ce qui touche au colis s'écrit au conditionnel |
| Outillage PDF | ajouter `Page.printToPDF` à `_Scripts/cdp_headless.py` | il ne sait faire que `captureScreenshot` |

## 4. Le contenu, page par page

Gabarit par page de jour, repris de Chateliers : bandeau `JOUR 0X` + barre de progression 7 points · titre · image + légende · **LE GESTE DU JOUR** · *Le repère utile* · *À éviter*.

| # | Page | Ce qu'elle dit |
|---|---|---|
| 01 | Couverture | « Les 7 premiers jours ». Sous-titre : des gestes simples pour qu'elle devienne sa peluche. Mention basse : un geste par jour, quelques minutes suffisent. |
| 02 | Avant le premier câlin | Comment lire ce guide : sept repères, pas un calendrier, et c'est l'enfant qui donne le rythme. Un geste pratique, au conditionnel : si elle arrive un peu tassée du voyage, l'ébouriffer à la main lui rend son volume. Encadré sombre « Le bon rythme » : on peut refaire un jour autant de fois qu'il le faut. |
| 03 | Jour 1 — Les présentations | Laisser l'enfant ouvrir lui-même et la découvrir sans la lui mettre dans les bras. *Éviter* : décider à sa place que c'est son doudou. |
| 04 | Jour 2 — Son nom | C'est l'enfant qui nomme. Le nom transforme un objet en personnage. *Éviter* : proposer un nom et insister. |
| 05 | Jour 3 — Sa place | Un endroit à elle, visible, à hauteur d'enfant : où elle dort la nuit, où elle attend le jour. *Éviter* : le bac à jouets, où elle redevient anonyme. |
| 06 | Jour 4 — Le rituel du soir | La faire entrer dans le coucher, toujours au même moment, toujours dans le même ordre. Aucune promesse de sommeil. *Éviter* : s'en servir comme récompense ou comme menace. |
| 07 | Jour 5 — La première sortie | Voiture, école, chez mamie. Et la règle qui évite la perte : elle sort quand quelqu'un la porte, jamais dans un sac ouvert. |
| 08 | Jour 6 — Le premier bain | Lavage à la main à l'eau tiède, ou cycle délicat à 30° dans un filet. Séchage à plat, loin du radiateur, jamais de sèche-linge. Deux phrases qui n'affirment rien sur le colis : une étiquette d'entretien cousue sur la peluche prime toujours sur ce guide, et on ne lave pas plus souvent que nécessaire, l'odeur fait partie de l'attachement. |
| 09 | Jour 7 — Ce qui la fait durer | Une couture reprise à temps, les bouloches. Puis le double : le même modèle reste commandable, pour qu'un second soit possible le jour où le premier se perd. **Aucun prix, aucun lien.** *Éviter* : la remplacer en cachette par un modèle presque pareil. |
| 10 | Le dépannage express | Quatre situations : il ne la regarde pas · elle est perdue · elle sent encore le neuf · un frère ou une sœur la réclame. Une seule chose changée à la fois. |
| 11 | Le mémo à garder | Cinq points à retenir, puis trois lignes à remplir : son nom, sa place, la date de son arrivée. La page qu'on prend en photo. |
| 12 | Besoin d'un coup de main | contact@calinuage.com + lien contact. Bloc « Pour aller plus loin ». Signature. |

Règles de copy partout : vouvoiement, « nous », phrases courtes, zéro emoji, **zéro tiret cadratin**, mots signature du BRIEF (tout doux, câlin, dodo, petit bout, en double, la crèche). Mots bannis du BRIEF interdits. Zéro mention de certificat, de norme EN 71, de « dès la naissance ». Zéro promesse de sommeil.

## 5. Les images

**Style** : photoréaliste, lumière douce, fonds crème et bleu de la marque, zéro personne, zéro texte dans l'image.

**Référence produit** : les photos de la fiche `ours-boucle`. Première génération chaînée sur une vraie photo produit, puis chaque image suivante prend la précédente en référence pour que l'ours ne dérive pas. Règle du vault : jamais de text2img pur.

**Réemploi** (zéro génération) : `visuels/ambiance/cal-double.jpg`, recadrée sur sa partie droite, l'ours dans le sac à dos, hors du berceau → page 07.

**À générer, 8 images** :

| Page | Scène |
|---|---|
| 01 couverture | l'ours assis au bord d'un lit d'enfant, fin de journée, large espace vide en haut pour le titre |
| 02 | l'ours qui dépasse d'un carton kraft ouvert, papier de soie, sur un parquet |
| 03 jour 1 | l'ours posé seul au milieu d'un tapis de chambre, vu de face |
| 04 jour 2 | l'ours sur un bureau d'enfant, à côté d'une petite étiquette vierge et d'un crayon |
| 05 jour 3 | l'ours installé sur une étagère basse, entre deux livres |
| 06 jour 4 | l'ours posé sur un lit d'enfant fait, veilleuse allumée, chambre dans le noir doux (sur le lit, pas sous la couette) |
| 08 jour 6 | l'ours propre sur un étendoir, pinces en bois, serviette, lumière de jour |
| 09 jour 7 | l'ours à côté d'un petit nécessaire de couture, bobine et bouton, table en bois |

**Pendant la série, Raji ne lance pas de génération de son côté**, sinon on se vole les images (profil Chrome partagé).

**Gate halal** : chaque image regardée avant d'entrer dans le PDF. Zéro personne, donc zéro visage et zéro femme par construction. Une main ou une silhouette qui apparaît = image rejetée et régénérée.

## 6. Fabrication

- Code : `Niches/doudou-peluche/build-theme/ebook/build.py`, sur le patron de `output/ebook-chateliers/build.py`. Pages A4 en 794 × 1123 px, images en base64, un seul HTML.
- Tokens relevés dans `theme/assets/calinuage.css` : fond `#FBF8F2`, encre `#273444`, bleu `#3D6A8E`, bleu clair `#CFE3F2` et `#EAF3FA`, filets `#E3DDD2`. Titres **Fraunces**, texte **Nunito**, les deux déjà auto-hébergés en woff2 dans le thème. On ne rappelle pas Google Fonts (leçon LCP de Chateliers).
- HTML → PDF en Chrome headless par CDP, après ajout de `Page.printToPDF` à `_Scripts/cdp_headless.py`. Pas de Canva : un ré-export reperd les corrections à chaque passe.
- Images en JPEG qualité 85, largeur plafonnée.
- **Contrôle de fin de build, bloquant** : exactement 12 pages · poids sous 4 Mo · aucun tiret cadratin · aucune chaîne bannie (liste tirée du BRIEF, plus « certificat », « EN 71 », « dès la naissance », « norme ») · chaque lien de la page 12 répond.

## 7. Diffusion

Tout se construit, **rien ne se pousse** avant le GO de Raji. Le thème en ligne est MAIN, et `outils/pousser.sh` refuse le thème publié : toute écriture passerait par `outils/upsert.py` en direct, donc publique à la seconde.

Ordre, une fois le GO donné :
1. PDF dans `Niches/doudou-peluche/build-theme/assets/guide-7-premiers-jours.pdf`.
2. Dépôt dans Fichiers Shopify + redirection stable `calinuage.com/guide-pdf` → le CDN. Les e-mails déjà partis survivent au remplacement du fichier. Patron : `arbre-a-chat/build-theme/guide_heberger.py`.
3. Page `/pages/guide-7-premiers-jours`, **noindex** : de quoi parle le guide, aperçu de deux pages, bouton de téléchargement. Maillée depuis les 6 articles du 01/11.
4. Deux blocs de notification, conditionnés au type `Peluche`, produits par script et **collés par Raji** dans Paramètres > Notifications : confirmation de commande, puis confirmation d'expédition.
5. Une fois seulement l'étape 4 faite : lien dans le bandeau header et dans le pied de page.

Le site n'annonce le guide qu'une fois les e-mails capables de le livrer. Valeur « transparence sur la transaction ».

## 8. Sources de la page 12

Toutes françaises, chacune ouverte et relue avant d'être posée. Pas de source sécurité ni norme : le pivot du 20/10 a fermé ce sujet.
- mpedia.fr (Association française de pédiatrie ambulatoire), le doudou et l'objet transitionnel.
- Naître et grandir, l'attachement à un objet.
- Une source publique sur l'entretien et le lavage des peluches.

Un lien qui ne répond pas, ou qui ne dit pas ce qu'on lui fait dire, est retiré. Si moins de trois tiennent, la page affiche celles qui tiennent. On n'en invente pas une.

## 9. Ce qui reste au constructeur

- Le texte exact des 12 pages, dans la voix du BRIEF.
- Les prompts image mot à mot.
- La mise en page fine, calée sur le CSS de Chateliers puis reteintée aux couleurs Calinuage.
- Le Liquid des deux blocs e-mail.

## 10. Ce qu'on ne sait pas encore

- Le délai de livraison réel n'est pas constaté. Le guide ne cite aucun délai.
- Ce que contient le colis : aucune commande reçue. Rien ne s'affirme dessus.
- Le quota d'images ChatGPT du jour. S'il casse en cours de série, les pages déjà illustrées restent bonnes et la série reprend le lendemain.

## 7. Mise en ligne, 2026-11-03

GO de Raji. `ebook/mise_en_ligne.py` a déposé le PDF et l'aperçu dans les Fichiers, créé la 301
`calinuage.com/guide-pdf`, publié `/pages/guide-7-premiers-jours` et poussé l'image de la carte
dans le thème MAIN. Vérifié sur le site servi : page 200 en noindex, PDF 200 de 2 259 387 octets
(l'octet près du fichier local), carte présente sur une fiche peluche et absente d'un doudou plat.

Deux décisions prises à ce moment, contre le design du 01/11 :

| Point | Avant | Maintenant | Pourquoi |
|---|---|---|---|
| Mention sur les fiches | non-objectif du lot | carte `cl-guide-offert` sur les fiches de type Peluche | Raji l'a demandée le 03/11 ; le cadeau se décide avant l'achat, pas après |
| Noindex | `<meta robots>` dans le corps de la page | posé dans le head par `snippets/cl-meta.liquid` | une balise robots écrite dans `page.content` n'est pas lue, la page serait restée indexable |

Le corps de la page est devenu du HTML simple : Shopify ne rend aucun filtre Liquid dans
`page.content`, l'aperçu vient donc des Fichiers et non d'un `asset_url`.

Reste à la main, admin > Paramètres > Notifications : les deux blocs de `ebook/sortie/`. Tant
qu'ils ne sont pas collés, le guide ne part pas avec la commande, il se lit sur le site. La carte
est écrite pour ça : elle ne parle ni du colis ni de l'e-mail.

## 8. Réservé aux clientes, 2026-11-03

Raji, le même jour : le PDF ne doit pas être téléchargeable, il est offert à qui achète. Trois
gestes, vérifiés sur le site servi :

- `/guide-pdf` supprimé (404), et le PDF déposé sous ce nom supprimé lui aussi : il a été public
  quarante minutes, on ne le garde pas en ligne.
- Le PDF redéposé sous un nom tiré au hasard, derrière un lien stable à jeton que seuls les deux
  e-mails citent. Contrôlé : 200, `application/pdf`, 2 259 387 octets.
- La page `/pages/guide-7-premiers-jours` présente le guide et dit comment le recevoir. Elle ne
  porte plus aucun lien vers le PDF. La carte de la fiche envoie sur elle, pas sur le fichier.

> [!warning] Ce n'est pas un verrou
> Un fichier des Fichiers Shopify reste servi à qui connaît son URL. Sans app de produit
> numérique, on rend introuvable, on ne protège pas. Qui reçoit le lien peut le transmettre.

Conséquence directe : le seul circuit de livraison est désormais les deux blocs d'e-mail de
`ebook/sortie/`, à coller à la main. Tant qu'ils ne sont pas collés, la carte de la fiche promet
un cadeau que rien ne livre et doit sortir de la fiche.

## 9. La bande des cadeaux inclus, 2026-11-03

Raji a vu la rangée de tuiles de La Fontaine Chat et l'a voulue pour Calinuage. Maquette validée
le jour même (`Niches/doudou-peluche/maquette-cadeaux/bande-cadeaux-inclus.html`), variante à trois
tuiles, en ligne dans la foulée. Elle **remplace** la carte du guide : deux blocs qui annoncent le
même cadeau se contrediraient.

| Tuile | Barré | Pourquoi |
|---|---|---|
| Le guide des 7 premiers jours, 12 pages | aucun | il n'a jamais été vendu |
| Un bon de 5 € | 5,00 € | c'est sa valeur réelle |
| Livraison offerte, délai du réglage | aucun | elle est offerte à tout le monde |

Pas de total annoncé en haut de bande, contrairement à la référence : avec deux lignes sans
montant, il n'y a pas de somme à faire. Même règle que la décision n°7 du plan Chateliers du 02/11.

**Le bon** est une remise de classe ORDER, un usage par cliente, code `MERCI5-TSW8X52A`. Le code est
illisible exprès : un « MERCI5 » se tape au hasard, et le bon est réservé à celles qui ont commandé,
comme le PDF. Les deux règles automatiques ont été passées en `orderDiscounts: true` pour qu'il se
cumule avec les paliers, `productDiscounts` reste à `false` pour que les deux paliers continuent de
s'exclure. Mesuré au panier réel : trois peluches, 79,70 devient 59,70, soit 15 € de palier plus 5 €
de bon.

Deux défauts corrigés après la première mise en ligne, mesurés sur le site servi : la couverture
rendue à 72 px se lisait comme une page blanche, et les trois valeurs ne s'alignaient pas.

Le circuit de livraison reste le même, et il reste à la main : tant que les deux blocs d'e-mail ne
sont pas collés, ni le guide ni le bon ne partent, et la bande doit sortir de la fiche.
