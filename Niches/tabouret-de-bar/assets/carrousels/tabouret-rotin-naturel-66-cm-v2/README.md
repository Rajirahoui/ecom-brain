---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar en rotin tressé naturel, coque d'une pièce sur quatre pieds en acier noir, assise fixe à 66 cm — lot de 2"
fournisseur: "Temu 604384222104195"
created: 2026-11-17
statut: en ligne (2026-11-17), génération automatique du lot
---

# Carrousel v2 — Tabouret de bar en rotin tressé naturel, 66 cm

Fait par la génération automatique lancée par Raji le 17-11, sur le kit du gris (`../tabouret-tissu-lin-gris-clair-v2/`). Seuls le bloc produit, la matière de l'image 4, le décor, les références, les cotes, le guide et l'avis changent.

**Décor :** D17 « Terrazzo », pour les images 1 et 12. D17 a un îlot : composition du gabarit, les deux tabourets devant l'îlot habillé de terrazzo clair (éclats terracotta, noirs et gris), plan en terrazzo assorti, façades blanches sans poignée derrière, étagère en chêne clair avec quelques céramiques crème, parquet en chêne naturel. L'îlot est décrit à 95 cm de haut, pour aller avec l'assise fixe à 66 cm (66 + 25 à 30 cm = 91 à 96 cm). Ajouts du brief : prise murale française sur le flanc de l'îlot, deux objets sur le plan (un vase en céramique terracotta avec quelques tiges d'eucalyptus, un petit bol blanc vide), aucune nourriture.

**Références jointes au moteur** (toutes viennent de `refs/temu-604384222104195/`) :

| Fichier | Source | Rôle |
|---|---|---|
| `refs/1-produit-fournisseur.jpg` | `galerie/01.jpg` (identique à `detail/07.jpg`) | forme : deux tabourets de trois-quarts, sans texte ; la seule vue nette du fournisseur sans cotes |
| `refs/2-client-profil.jpeg` | avis n° 15, coloris jaune (`avis-photos/015-1.jpeg`) | la courbe de la coque vue de côté, les quatre pieds fins et le cadre repose-pieds |
| `refs/3-client-couleur.jpeg` | avis n° 10, coloris jaune (`avis-photos/010-1.jpeg`) | vraie couleur du rotin (paille dorée, un peu plus soutenue que la galerie) et tressage du dossier et de l'assise, vus d'en haut |
| `refs/4-client-dos.jpeg` | avis n° 9, coloris jaune (`avis-photos/009-1.jpeg`) | dos réel : deux tabourets vus de trois-quarts arrière devant un îlot ; vues de dos seulement |
| `refs/6-client-matiere.jpeg` | avis n° 10, coloris jaune (`avis-photos/010-2.jpeg`) | bord enroulé et brins bouclés autour, pour l'image 4 (avec la 3 pour la couleur) |

Cotes : `refs/5-cotes-fournisseur.jpg` (`galerie/03.jpg`).

Le modèle n'existe qu'en un coloris (« jaune » chez le fournisseur, rotin naturel sur la fiche) : toutes les photos de clients sont du coloris vendu. L'avis n° 10 (2 étoiles, « plus foncés que sur la photo ») sert de référence de couleur justement parce qu'il montre la teinte réelle ; il n'est pas cité.

**Cas particuliers du brief (§ 3) :**
- Hauteur fixe (66 cm) : le guide n'a qu'un panneau, recentré. Le panneau dessine un îlot de 95 cm et pas de 90 cm : avec 90 cm, l'écart ne serait que de 24 cm, hors de la règle « 25 à 30 cm » écrite en tête du guide. La phrase du bas donne 91 à 96 cm, ce qui reste dans la fourchette du fabricant (89 à 99 cm, idéalement 96 cm).
- Dos : il existe de vraies vues de dos de ce modèle (avis n° 9, n° 4 et n° 1). Les images 9 et 10 restent donc des vues de dos.
- Tabouret avec dossier : l'image 7 garde le gros plan dossier + assise.
- Avis : un vrai avis qui convient existe (n° 7). L'image 12 garde donc la carte.

**Moteur :** Codex (`_Scripts/codex_image_cli.sh`, sans fenêtre), via `_travail/generer_codex.sh` (copie du kit du rouge : garde-temps de 7 min, une relance), deux files en parallèle (`fileA`, `fileB`), puis des files courtes pour les reprises (`fileC` : images 4 et 1 ; `fileD` et `fileE` : fond 12). Les 11 images sont sorties au premier passage, 50 à 75 s chacune. Pas de quota touché, ChatGPT web (secours) pas utilisé.

Les prompts sont écrits par `_travail/ecrire_prompts.py`. Les mots propres au gris dans les cadrages (« six squares », « rolled edge », colonne, levier, anneau et socle chromés) y sont remplacés par leur équivalent pour cette coque tressée sur quatre pieds en acier noir. Le profil strict et la coupe à droite de l'image 7 reprennent les renforts du scandinave.

| # | Fichier | Contrôle (17/11) |
|---|---|---|
| 1 | `01-ilot-deux-tabourets.png` | **Refaite une fois.** L'essai 1 (`_travail/01-ilot-deux-tabourets-essai1-prise-allemande.png`) avait une prise ronde à griffes de terre en haut et en bas (modèle allemand). Consigne de prise précisée (type E, broche de terre en haut, pas de griffes) ; l'essai 2 a une prise française nette sur le flanc de l'îlot, vérifiée au zoom. 2 tabourets entiers devant l'îlot en terrazzo, plan en terrazzo, façades blanches, étagère en chêne avec céramiques crème, vase terracotta à eucalyptus et bol blanc vide sur le plan, parquet chêne. Aucune fenêtre. Produit fidèle : coque d'une pièce au bord enroulé, chevrons sur trois montants au dossier, assise tressée, quatre pieds fins noirs, cadre repose-pieds carré. Les deux tabourets prennent environ 69 % de la largeur (un peu plus que les 60 % du gabarit, produit bien visible). |
| 2 | `02-fond-blanc-deux-angles.png` | Fond blanc ; à gauche de trois-quarts, à droite presque de face. |
| 3 | `03-cotes.png` | `_travail/cotes.py` : hauteur totale 102 cm, assise à 66 cm du sol, assise de 42,5 cm de large. Mesures sur la base : haut du dossier y = 138, bas du pied avant droit y = 1125, dessus de l'assise au coin avant droit y = 535. Pas de profondeur d'assise (39 cm) ni de profondeur au sol (52 cm), illisibles de face ; pas de largeur au sol (42,5 cm) : sur la vue, l'écart des pieds avant est nettement plus étroit que l'assise, la même valeur s'y contredirait. |
| 4 | `04-macro-rotin.png` | **Refaite une fois.** L'essai 1 (`_travail/04-macro-rotin-essai1-ambre-tachete.png`) montrait un rotin ambré et tacheté, façon canne naturelle, plus foncé que les photos de clientes. Essai 2 : paille dorée claire, stries fines et régulières, bord enroulé en diagonale du bas à gauche vers la droite, brins bouclés et ligatures croisées. |
| 5 | `05-guide-hauteurs.png` | `_travail/guide_hauteurs.py`. Un panneau : îlot de 95 cm, assise de 66 cm, « 25 à 30 cm » entre les deux ; « Assise fixe à 66 cm : ce tabouret va avec un plan de 91 à 96 cm. » Silhouette tirée de `06-profil.png` (sol y = 1152, assise y = 458), entière. Masque adapté au tressage ajouré : pixels saturés ou sombres, puis fermeture plus forte sur la coque pour boucher les jours. |
| 6 | `06-profil.png` | Profil strict, dossier à gauche : un pied avant, un pied arrière, la barre latérale du repose-pieds. |
| 7 | `07-gros-plan-dossier-assise.png` | Gros plan du dossier et de l'assise, coupé à droite, gauche dégagée. |
| 8 | `08-face.png` | Face stricte, symétrique. |
| 9 | `09-dos.png` | Dos : tressage en chevrons vu de l'arrière, trois montants ligaturés, bord enroulé, conforme à la photo de la cliente (avis n° 9). |
| 10 | `10-gros-plan-dos.png` | Gros plan de dos de trois-quarts, coupé à gauche, haut des pieds en bas. |
| 11 | `11-trois-quarts-avant.png` | Trois-quarts avant, tourné vers la gauche. |
| 12 | `12-avis-client.png` | Fond `_travail/12-fond-avis.png`, carte `_travail/carte_avis.py` posée à y = 330, entre les deux tabourets. **Prise retouchée** : les trois essais du fond (`_travail/12-fond-avis-essai1/2-prise-ambigue.png`, `_travail/12-fond-avis-essai3-prise-allemande.png`) ont donné une prise ronde avec une marque en haut et une en bas, lisible comme des griffes de terre allemandes, même avec la consigne précisée. Le fond de l'essai 2 est gardé (centre le plus large, plaque carrée) et sa prise seule est remplacée par la prise française de l'image 1 (même décor, même terrazzo, même plaque), teinte ramenée à celle de la plaque d'origine : `_travail/prise_francaise.py`. |

**Avis retenu (image 12) :** avis n° 7 de `refs/temu-604384222104195/avis.json`, coloris jaune (le seul coloris du modèle), 5 étoiles, 15 nov. 2025. Texte complet : « Tabourets superbes, bien protégés pendant la livraison , de très bonne qualité ! » La partie sur la livraison est coupée avec […], mots inchangés : « Tabourets superbes, […] de très bonne qualité ! ». La carte porte seulement les étoiles et la citation, sur trois lignes pour tenir entre les deux tabourets. Choisi pour « superbes » et « très bonne qualité », l'esprit de la carte crème. Les autres candidats : le n° 1 (« Très joli tabourets de bonne qualité et superbe rendu dans ma cuisine », écarté pour la faute d'accord qu'on n'a pas le droit de corriger) et le n° 3 (« assise confortable », écarté : le même avis dit « ce n'est pas du rotin naturel », on n'en cite pas un extrait flatteur).

## En ligne sur Shopify (2026-11-17)

Ces 12 images remplacent les 9 du v1 sur `tabouret-de-bar-rotin-naturel-66-cm-lot-de-2` (`gid://shopify/Product/16369367089477`, ACTIVE). Le v1 contenait en image 9 une carte « avis client, chaise de bar velours marron », qui ne parlait pas de ce modèle : elle disparaît avec lui.
- Sauvegarde des 9 médias v1 avant l'envoi : `scratchpad/sauvegarde-produit/tabouret-rotin-naturel-66-cm-v1-medias.json` (hors vault).
- Envoi en JPEG qualité 86, par `scratchpad/outils/carrousel_un.py` : nouvelles images ajoutées, attente qu'elles soient prêtes, puis retrait des anciennes (9 retirées, aucune erreur).
- Vérifié en ligne (`/products/<handle>.json`) : 12 images, premier texte alternatif = celui de l'image 1.
- Les textes alternatifs sont dans la clé `alts` de `fiches-produits/tabouret-rotin-naturel-66-cm.json`, qui pointe désormais vers ce dossier.

Les 3 copies (`tabouret-rotin-naturel-66-cm--c-osier`, `--c-rotin`, `--beige`) gardent le v1 pour l'instant.

Planche : `planche-contact.jpg`.
