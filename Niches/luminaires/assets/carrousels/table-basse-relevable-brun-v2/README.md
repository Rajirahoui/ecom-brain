# Carrousel : table basse relevable brune (v2, 2026-10-21)

> [!warning] REFUSÉ PAR RAJI, RETIRÉ DE LA FICHE LE 2026-10-21 AU SOIR
> Raji, après l'avoir vu : « supprime les carrousels que t'as fait, ça pue ». Les 3 nouvelles images ont été supprimées de la fiche. La galerie d'avant (v1, vidéo en 2e) a été remise à l'identique depuis la sauvegarde : mêmes 11 médias, même ordre, mêmes textes alternatifs. Les fichiers de ce dossier restent seulement comme trace de l'essai : ne pas les reposer.

Fiche Shopify : `table-basse-relevable-extensible-rangement`. Posé le 2026-10-21 vers 19 h 20 par `Niches/luminaires/build-media/poser_carrousel_table_v2.py`. L'ordre d'avant est sauvegardé dans `Niches/luminaires/produits/_sauvegardes/table-basse-media-avant-v2-2026-10-21.json`.

## Pourquoi une v2

Raji trouvait que le carrousel ne donnait aucune émotion. Il a demandé de copier ce qui se vend déjà. Le teardown du 2026-10-21 (`Niches/luminaires/teardown/`) a classé 17 boutiques étrangères par ventes réelles (tri best-seller de Shopify). Une seule vend vraiment cette table : **Sikaic**, dont la table 4 en 1 occupe les places 3 à 6 sur 60. La v2 reprend la structure de sa galerie (`teardown/sikaic-galerie-9-images.jpg`) :
1. la table ouverte, sans rien d'autre ;
2. la table dépliée et dressée, avec la bande fermée → levée → dépliée ;
3. les 4 positions ;
4. puis les preuves.

## Consignes de Raji pour cette passe

- Tout dans sa DA et réaliste, dans le même salon que les autres images. **Pas de fond blanc** pour cette table (décision du 2026-10-19).
- **Jamais de texte sur les images.**
- La table vide d'ouverture garnie **uniquement de plantes**.
- La table dressée **sans nourriture**, avec de belles assiettes.

## Ordre en ligne

| # | Média | Source |
|---|---|---|
| 1 | `01-plantes-depliee.png` | **nouveau** : plateau levé et déplié, trois plantes en pot |
| 2 | vidéo `video-F-seedance-15s-sans-son.mp4` | inchangée |
| 3 | `03-repas-dresse-etapes.png` | **nouveau** : table dressée pour 4 (grès ivoire, lin, verres, fleurs, bougies éteintes), bande des 3 positions en dessous |
| 4 | `04-quatre-positions.png` | **nouveau** : grille fermée / grand plateau levé / deux plateaux levés / dépliée |
| 5 | `04-rangement-coffre-v2.png` | v1 |
| 6 | `01-levee-depliee.png` | v1 (ordinateur), descendue de la 3e place |
| 7 | `02-fermee-meme-cadrage.png` | v1 |
| 8 | `08-matiere-gros-plan.png` | v1 |
| 9 | `06-dimensions-levee-v2.png` | v1 |
| 10 | `07-dimensions-fermee.png` | v1 |
| 11 | `10-tiroir-etagere.png` | v1 |

Retirées de la fiche (les fichiers restent dans `table-basse-relevable-brun-v1/`) : `03-levee-face-canape-v2`, `05-vue-canape-tele`, `09-vue-de-cote-levee`.

## Fabrication

- **Outil** : app ChatGPT, onglet Chat, « + » puis « Créer une image ». Une conversation par image. Clics réels avec un petit outil CGEvent.
- **Références** : uniquement les images clés validées de la vidéo (`assets/videos/table-basse-relevable-brun-v1/images/cle-*.png`), une par demande, avec un texte de retouche « garde exactement la même photo ». Prompts et sorties brutes dans `sources-generees/`.
- **Assemblage** : la bande et la grille sont composées par `sources-generees/assembler.py` à partir des images clés et de `gen3-grand-plateau.png`, avec des filets blancs, sans texte ni flèche.

**Contrôle fait** :
- géométrie de la table identique au modèle validé (une jonction, trois charnières, pieds carrés noirs, coffre, étagère, tiroir) ;
- aucune nourriture ;
- aucun texte ;
- même salon et même lumière que les autres images.

À noter : la table dressée porte 3 bougies, pas les 2 demandées.
