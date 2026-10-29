# Créas Meta Calinuage, reprises des concurrents (29/10)

Six créas refaites d'après le dossier `~/Downloads/META-CONCU` relevé sur TrendTrack : quatre statiques du gabarit **Brease** (peluche lestée scandinave) et deux vidéos du gabarit **Hugwaii** (peluche qui avance vers la caméra). Aucune pub n'est créée ici : c'est Raji qui lance.

Chaque créa part du **vrai packshot du catalogue** (`assets/<produit>/01-couverture.png`) en référence image-to-image, donc le produit affiché est celui qui est vendu. Le texte n'est jamais généré par un modèle : il est posé par code, aux polices du site (Fraunces pour les titres, Nunito pour le reste).

## Ce qui a été repris, et ce qui ne pouvait pas l'être

| Créa concurrente | Reprise | Écart assumé |
|---|---|---|
| Brease, vache highland dans les Highlands | `ca-highland` | aucun, Calinuage a le même produit |
| Brease, lapin dans la neige (9:16) | `ca-hiver` | ours bouclé à la place du lapin, plus lisible sur neige |
| Brease, infographie « 200 g contre 2,3 kg » | `ca-double` | **le chiffre ne transfère pas** : les peluches Calinuage ne sont pas lestées. L'argument chiffré devient la formule 1 + 1, qui est une offre réelle du site |
| Brease, femme endormie + mains d'homme | **non reprise** | gate HALAL : aucune femme, aucun visage d'homme. Remplacée par `ca-panda`, pendant statique de la vidéo |
| Hugwaii, vache highland qui marche | `ca-video-highland` | aucun, même produit |
| Hugwaii, panda roux qui marche | `ca-video-panda` | aucun, même produit |

## Les six fichiers

Tout est dans `sorties/`.

| Fichier | Format | Titre de l'image | Page de destination |
|---|---|---|---|
| `ca-highland.png` | 1080 × 1350 | Des Highlands. À son lit. | `/products/peluche-vache-highland-rousse-25-cm` |
| `ca-hiver.png` | 1080 × 1920 | Pour les longues soirées d'hiver. | `/products/peluche-ours-beige-tout-boucle` |
| `ca-double.png` | 1080 × 1350 | Deux fois le même. Pour le jour où il disparaît. | `/products/doudou-plat-lapin-tetes-d-ours` |
| `ca-panda.png` | 1080 × 1350 | Tout le monde a un ours. Lui a un panda roux. | `/products/peluche-panda-roux-kawaii-16-cm` |
| `ca-video-highland-habillee.mp4` | 768 × 960, 6,6 s | Il arrive. Et il ne repartira plus. | `/products/peluche-vache-highland-rousse-25-cm` |
| `ca-video-panda-habillee.mp4` | 768 × 960, 6,6 s | Tout le monde a un ours. Lui, un panda roux. | `/products/peluche-panda-roux-kawaii-16-cm` |

Les quatre pages de destination ont été vérifiées ACTIVE et servies en ligne le 29/10. Les deux vidéos basculent sur la carte de fin (nom, produit, « Je l'adopte ») à 4,4 s.

## Chiffres affichés, et leur source

Aucun chiffre n'est inventé. `25 cm`, `16 cm`, `30 ou 38 cm` viennent de `build-theme/donnees/fiches_peluches.py` ; `retours 14 jours` de `build-theme/donnees/delai_retour.py` (`JOURS`) ; `livraison offerte` de la méthode France unique à 0 € ; `la seconde à 5 € de moins` est la formule 1 + 1 déjà portée par les fiches. Si `JOURS` passe à 30 après validation Merchant Center, relancer `python3 rendu.py` après avoir corrigé le bandeau de `ca-double`.

## Gate HALAL

Les six créas passent : aucune personne visible, aucun visage, aucun chiffre ni avis inventé, aucune urgence ni rareté fabriquée, aucun prix barré. Le produit montré est le produit vendu, contrôlé contre son packshot. La statique Brease à la femme endormie a été écartée pour cette raison, pas adaptée.

## Refaire

```
python3 rendu.py        # pose le texte sur bases/*.png -> sorties/*.png
python3 habillage.py    # légende + carte de fin sur les rushes -> sorties/*-habillee.mp4
```

Les bases (`bases/`) et les rushes (`sorties/ca-video-*.mp4` sans suffixe) sortent de Flora, projet « Calinuage, créas Meta (remakes concurrents) », image-to-image Nano Banana Pro et image-to-video MiniMax H3 Max depuis le packshot. Coût du lot : **2,59 $** (8 images à 0,18 $, 2 vidéos à 0,576 $), dont 0,36 $ de reprise sur `ca-double`, qui a d'abord rendu un fond coupé par un plan de table, puis un seul doudou alors que la copy en promet deux.

## Série kawaii : huit vidéos au gabarit littéral du concurrent (29/10)

Deuxième lot, demandé par Raji : **le gabarit exact de Hugwaii**, pas une réinterprétation. Même légende mot pour mot, même mouvement, même fond studio uni, même bascule sur une carte de fin au dernier tiers. Script : `kawaii.py`, sorties `sorties/kw-<animal>.mp4`, 768 × 1024 (le 3:4 du concurrent), 6,6 s.

Les concurrents utilisent **deux cartes de fin différentes**. On garde les deux pour les départager : gabarit A sur fond bleu nuit, gabarit B sur fond vert sombre, quatre vidéos chacun.

| Fichier | Carte de fin | Fond | Page de destination |
|---|---|---|---|
| `kw-lapin.mp4` | A : MA PELUCHE CALINUAGE + COMMANDEZ | bleu nuit | `/products/peluche-lapin-kawaii-16-cm` |
| `kw-panda.mp4` | A | bleu nuit | `/products/peluche-panda-kawaii-16-cm` |
| `kw-chien.mp4` | A | bleu nuit | `/products/peluche-chien-kawaii-16-cm` |
| `kw-pingouin.mp4` | A | bleu nuit | `/products/peluche-pingouin-kawaii-16-cm` |
| `kw-tigre.mp4` | B : Tigre kawaii / qui court + Adoptez-le | vert sombre | `/products/peluche-tigre-kawaii-16-cm` |
| `kw-renard.mp4` | B | vert sombre | `/products/peluche-renard-kawaii-16-cm` |
| `kw-chat.mp4` | B | vert sombre | `/products/peluche-chat-kawaii-16-cm` |
| `kw-elephant.mp4` | B | vert sombre | `/products/peluche-elephant-kawaii-16-cm` |

Les huit pages sont vérifiées ACTIVE et servies en ligne le 29/10. La référence image n'est pas le fichier local mais **la photo publiée de la fiche** (`cdn.shopify.com`), donc la peluche animée est exactement celle que le client voit sur le site.

**Couleurs et cotes relevées au pixel sur leurs vidéos**, pas approchées : fond bleu `#1B3856`, fond vert `#1B382F`, pastille A `#FAF0F5`, rose `#FF56C1`, pastille B `#FEF3E4`, vert du bouton `#194939`. Toutes les cotes du gabarit sont écrites pour leur cadre 720 × 960 puis mises à l'échelle, donc le script suit si le format du rush change.

**Un seul écart assumé : la durée.** Les leurs font 8 s, les nôtres 6,6 s. Le 8 s coûte 0,768 $ la vidéo contre 0,576 $, soit 7,58 $ pour le lot et plus aucune marge de reprise sur le solde Flora. La proportion est conservée (carte de fin sur le dernier tiers, 4,4 s sur 6,6 s contre 5,3 s sur 8 s). Les fonds studio sont réutilisables : repasser en 8 s ne coûterait que l'étape vidéo.

**Texte repris mot pour mot** du concurrent, à la demande de Raji : « Petites pattes. Gros fou rire. » C'est leur accroche, pas une formulation Calinuage (le vouvoiement et les mots signature du BRIEF § 0 n'y sont pas). Aucune règle HALAL ne s'y oppose : pas de chiffre, pas d'avis, pas d'urgence.

**Reprises :** le pingouin est sorti assis au lieu de marcher, régénéré avec une consigne de pas explicite. Le renard a échoué en délai fournisseur, relancé sans frais. Coût du lot : **6,23 $** (9 images à 0,18 $, 8 vidéos à 0,576 $), solde Flora restant 1,92 $.

Refaire : `python3 kawaii.py` (ou `--calques` / `--monter` séparément). Les rushes bruts sont dans `rushes/`, les fonds studio dans `bases-kawaii/`.

## À mesurer

CTR et coût par clic par angle, comme pour les trois statiques du 24/10 (`../statiques/README.md`). CTR faible = l'accroche rate ; CTR fort sans vente = la page ou l'offre. Renouveler tous les 20 à 30 jours. Les deux vidéos et `ca-panda` portent le même produit sous deux formes : comparer vidéo contre statique à angle égal.
