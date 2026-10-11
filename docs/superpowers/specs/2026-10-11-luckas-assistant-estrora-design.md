# Luckas, l'assistant du store Estrora : design

Date : 2026-10-11 · Store : Estrora (`Niches/luminaires`) · Cerveau : 03 TECHNIQUE (build) + 02 CRÉATION (textes des réponses)

## But

Un visiteur d'estrora.com pose une question dans un chat. Luckas répond tout de suite, en français naturel, à partir de réponses écrites et vérifiées. Quand il ne sait pas, il le dit et donne l'adresse mail de contact.

Succès mesuré :
- au moins 90 % des questions du banc de test reçoivent la bonne réponse ;
- 0 réponse inventée (aucun texte qui ne vient pas de la base) ;
- 0 € de coût de fonctionnement ;
- le chat ne ralentit pas la page (rien de lourd chargé avant que le visiteur ouvre le chat).

## Décisions de Raji (2026-10-11)

- Le robot s'appelle **Luckas**. C'est l'assistant de Raji, il travaille pour lui.
- Il est **construit par nous**, sans app Shopify tierce (Shopify Inbox et Tidio écartés).
- Son cerveau est **gratuit et local** : aucune IA payante, aucun serveur. Il tourne dans le navigateur du visiteur (option A).
- Il répond comme un humain : phrases naturelles, logiques, chaleureuses.
- Il doit couvrir « absolument toutes » les questions possibles.
- Quand il ne trouve pas : « Écrivez-nous à contact@estrora.com, nous vous répondons sous 24 h ouvrées. »
- **Luckas n'apparaît que sur les fiches produit** et connaît le produit de la page : le client n'a jamais à le nommer (Raji, 2026-10-11).
- Le client doit avoir l'impression de parler à une personne : **aucun menu, aucun choix cliquable**, **zéro faute d'orthographe**, et un **temps de réponse humain** (Raji, 2026-10-11, après relecture de la première version).

## Règles non négociables

1. **Luckas a tout d'une conversation humaine, sauf le mensonge.** Ton, rythme, absence de menus : tout est humain. Deux garde-fous restent, au titre du gate HALAL : une mention discrète « assistant virtuel » en petit sous le prénom dans l'en-tête, et une réponse vraie à « tu es un robot ? » (il dit qu'il est l'assistant virtuel d'Estrora et donne le contact mail). Luckas ne dit jamais qu'il est humain et ne s'invente aucune vie (« je suis au bureau », « je reviens de pause »). La mention en en-tête est un seul texte de configuration : Raji tranche s'il veut la retirer.
2. **Luckas n'invente rien.** Il ne peut renvoyer qu'une réponse écrite dans la base. Une information « non communiquée » sur la fiche reste non communiquée dans le chat.
3. **Le délai de 24 h est un engagement.** Le service client est ouvert du lundi au vendredi (page Coordonnées). La phrase devient donc « sous 24 h ouvrées » : un mail du samedi reçoit sa réponse le lundi, et la promesse reste vraie.
4. **Textes client** : aucun « — », aucune tournure « pas X, c'est Y », aucun mot qui trahit la revente (« fournisseur », « AliExpress », « Temu », « dropshipping »), aucune phrase qui nomme une déception pour rassurer ensuite. Zéro faute d'orthographe, typographie française (espaces insécables avant « : ? ! », apostrophe typographique). La compilation de la base échoue si un de ces motifs apparaît ou si le correcteur signale un mot inconnu.
5. **Aucune donnée ne quitte le navigateur.** Pas de cookie, pas d'envoi de la conversation. Rien à ajouter au bandeau cookies.

## Architecture

Quatre pièces, chacune testable seule.

| Pièce | Rôle | Emplacement |
|---|---|---|
| Moteur | Comprend la question et choisit la réponse. JavaScript pur, aucune dépendance. Réutilisable sur un autre store. | `_Scripts/luckas/moteur.mjs` + tests `_Scripts/luckas/moteur.test.mjs` |
| Base source | Les questions et réponses, lisibles et modifiables par Raji dans Obsidian. | `Niches/luminaires/luckas/base/*.md` |
| Compilateur | Lit la base source, vérifie les règles du § 4, produit un JSON compact. | `_Scripts/luckas/compiler.mjs` → `Niches/luminaires/theme/assets/luckas-base.json` |
| Interface | Le bouton d'ouverture et la fenêtre de chat, dans le thème. | `Niches/luminaires/theme/snippets/estrora-luckas.liquid` + `theme/assets/luckas.js` |

Flux : la page charge seulement le petit bouton. Au premier clic, le navigateur télécharge le moteur et la base (une fois, puis cache du CDN Shopify). Chaque question est traitée dans le navigateur.

## La base de réponses

### Format source (un fichier par thème)

```markdown
## retour-delai
- Combien de temps pour retourner un article ?
- je peux le renvoyer si ça me plait pas ?
- ya un délai pour les retours
- c possible de changer d'avis
> Vous avez 14 jours après la livraison pour changer d'avis, sans avoir à vous justifier.
```

Un titre = une intention. Les lignes `-` = des formulations de la question. La ligne `>` = la réponse. Raji ajoute une intention ou une formulation en éditant le fichier. La commande de compilation met le store à jour.

### Trois familles d'intentions

1. **Générales** : livraison, suivi, retours et rétractation de 14 jours, garantie légale, paiement, facture, pays livrés, annulation, contact, la marque.
2. **Par produit**, générées depuis les données de chaque fiche : dimensions, matière, coloris, ce qui est dans le carton, ampoule (culot, fournie ou non), installation, branchement, entretien, usage en salle de bain, variateur. Une réponse produit est un gabarit rempli par les données du produit (« La {nom} mesure {hauteur} de haut. »). Une donnée absente donne la réponse « non communiqué » puis le contact mail.
3. **Conversation** : bonjour, merci, au revoir, « tu es un robot ? », « je veux parler à quelqu'un », insultes, questions hors sujet.

### Sources (rien n'est écrit de mémoire)

- les fiches produit **telles qu'elles sont en ligne** (titre, description, métachamps `custom.*`, options et variantes), lues par l'Admin API au moment de la compilation ;
- les données structurées de `Niches/luminaires/produits/products.*.mjs` (specs, carton, pose, faqs), réécrites en voix client ;
- les pages légales en ligne : politique d'expédition, retours et remboursement, CGV, coordonnées ;
- `Banque de verbatims (2026-09-08).md` : les vraies questions des acheteurs, utilisées comme formulations ;
- les réponses que Raji ajoute.

### Volume visé

Environ 40 intentions générales, 12 intentions produit (dimensions, ampoule, etc., écrites une fois et remplies pour chacun des 16 produits), 15 intentions de conversation. Chaque intention reçoit de 20 à 40 formulations : langage écrit, langage SMS (« c koi », « ya »), fautes courantes, tournures belges et françaises. C'est ici que se joue le « toutes les réponses » : l'intelligence est écrite une fois à la construction, puis elle tourne gratuitement.

## Le moteur

1. **Normaliser** la question : minuscules, accents retirés, ponctuation retirée, abréviations SMS dépliées (« c » → « c'est », « koi » → « quoi »), mots vides retirés, racines françaises simples.
2. **Repérer le produit** : le produit de la page est le contexte par défaut. Un autre produit cité par son nom l'emporte pour cette question, puis la conversation revient au dernier produit dont on a parlé.
3. **Noter chaque intention** par BM25 sur ses formulations, avec synonymes (« lampe », « luminaire », « suspension ») et tolérance aux fautes (1 lettre d'écart à partir de 4 lettres, 2 à partir de 8).
4. **Décider** :
   - score au-dessus du seuil et net écart avec la deuxième intention : la réponse ;
   - deux intentions proches : une question de précision écrite, comme le ferait un vendeur (« Vous parlez du délai de livraison ou du retour d'un article ? ») ; la réponse suivante du client est lue dans ce contexte ;
   - intention produit sans produit connu : « Vous parlez de quel modèle ? » en texte ; le client tape le nom, même approximatif (« l'atelier », « la colonne »), et Luckas répond à la question de départ ;
   - score sous le seuil : la réponse de repli avec le lien mail.
5. **Repli** : « Je n'ai pas la réponse à cette question. Écrivez-nous à contact@estrora.com, nous vous répondons sous 24 h ouvrées. » Le lien `mailto:` pré-remplit l'objet avec le nom du produit et le corps avec la question du visiteur.

Le seuil se règle sur le banc de test, pas au jugé.

## Le rythme humain

- Pendant que Luckas « écrit », l'indicateur « Luckas écrit… » s'affiche.
- Délai avant réponse : 1,5 à 2,5 s de lecture, plus environ 20 ms par caractère de la réponse, plafonné à 9 s, avec une variation aléatoire de 15 %. Une réponse courte arrive en 2 à 3 s, une longue en 6 à 9 s.
- Une réponse de plus de deux phrases part en deux messages, avec un second délai plus court, comme une personne qui tape en deux fois.
- Si le client écrit pendant que Luckas tape, Luckas termine puis traite le nouveau message.
- Chaque intention porte deux à quatre formulations de réponse, tirées au hasard, pour que deux clients qui posent la même question ne reçoivent pas un texte identique mot pour mot. Les formulations disent toutes la même chose.
- Pas d'émoji, pas de point d'exclamation en série, pas de formule de centre d'appel (« N'hésitez pas à… », « Je reste à votre disposition »).

## L'interface

- Charte Estrora : angles vifs, filets fins, aucune carte arrondie, aucune bulle ronde.
- Le chat n'existe que sur les fiches produit (`template.name == 'product'`). Bouton d'ouverture : un onglet rectangulaire « Une question ? » en bas à droite. Sur mobile, il se place au-dessus de la barre d'ajout au panier collante et ne la couvre jamais. Il reste caché tant que le bandeau cookies est affiché.
- Aucun menu, aucun sujet cliquable, aucune proposition de questions. Le seul élément cliquable dans une réponse est l'adresse mail. Le seul bouton plein du store reste l'ajout au panier.
- En-tête : « Luckas » en titre, « assistant virtuel » en petit dessous (voir règle 1).
- À l'ouverture, Luckas se présente en moins d'une seconde et nomme le produit de la page : « Bonjour, je suis Luckas. Que voulez-vous savoir sur la suspension Atelier 27 ? » (Raji, 2026-10-11, après essai : le client doit savoir où il est). Le champ de saisie invite aussi « Votre question sur … ».
- Accessibilité : la fenêtre est un `dialog` non modal avec titre (le visiteur continue de naviguer), le focus va au champ de saisie à l'ouverture et revient à l'onglet à la fermeture, Échap ferme, les nouvelles réponses sont annoncées (`aria-live`).
- La conversation est gardée pendant la visite (`sessionStorage`), effacée à la fermeture de l'onglet.

## Tests

- **Moteur (TDD, `node --test`)** : normalisation, repérage du produit, tolérance aux fautes, décision (réponse, question de précision, repli), contexte sur deux tours.
- **Banc de questions** : un fichier de questions écrites **à part** des formulations de la base, avec la réponse attendue. Le compilateur affiche le taux de bonnes réponses. Seuil : 90 %, et 100 % de repli sur les questions hors base.
- **Compilateur** : refuse une réponse vide, un produit en ligne sans données, un motif interdit de la règle 4, un mot inconnu du correcteur (`nspell` + dictionnaire français, liste blanche pour les noms de produits).
- **Rythme** : le calcul du délai et le découpage en deux messages sont testés (bornes, plafond, phrases courtes jamais coupées).
- **Interface** : banc Playwright hors ligne, sur le modèle de `Niches/luminaires/build-theme/test_popup_cookies.mjs`. Aucune requête vers la boutique.

## Déploiement

1. Raji écrit « je t'autorise » pour l'écriture du thème (le mode auto la bloque sinon).
2. Duplication du thème publié, pose du snippet et des deux assets sur la copie.
3. Vérification en `?preview_theme_id=` sur mobile et ordinateur : place du bouton, bandeau cookies, barre collante, dix questions réelles.
4. Pose sur le thème publié avec `push_theme_file.py`, puis suppression de la copie.

## Dépendances et risques

- **La politique d'expédition n'est pas fixée** (les fiches portent encore un brouillon). Tant qu'elle ne l'est pas, les questions de délai partent sur le repli mail.
- **Seuls 9 produits sur 16 ont des données structurées locales.** Pour les autres, Luckas lit la fiche en ligne. Si elle est trop mince, les questions précises partent sur le repli.
- **Une question vraiment nouvelle n'a pas de réponse.** C'est voulu (règle 2). Les mails reçus montrent les trous, Raji les ajoute à la base.

## Hors périmètre (version 2, si les chiffres le justifient)

- relevé automatique des questions sans réponse ;
- suivi de commande dans le chat (il faut un serveur) ;
- Luckas sur le-sac-chat (le moteur le permet déjà, il faut une base) ;
- lien WhatsApp dans le repli.
