---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar velours bordeaux réglable — lot de 2"
fournisseur: "Temu 601099667516774"
created: 2026-11-17
statut: préparé, images pas encore générées (quota Codex et ChatGPT web épuisés le 17-11 vers 12 h 37)
---

# Carrousel v2 — Tabouret velours bordeaux réglable

Carrousel du lot automatique du 17-11, fait sur le modèle du gris (`../tabouret-tissu-lin-gris-clair-v2/`). Tout est prêt sauf les images : les deux moteurs étaient à court de quota. Rien n'a été envoyé sur Shopify, le v1 est toujours en ligne.

**Décor :** D19 « Brique et bleu nuit », pour les images 1 et 12. Le texte de la bibliothèque n'écrit pas d'îlot (mur de briques, meubles bas bleu nuit, plan en chêne massif). Décision : on place devant le mur un îlot fait des mêmes façades bleu nuit, avec un plan en chêne massif, et les tabourets sont devant cet îlot de 90 cm. Le texte anglais du décor est repris mot pour mot en tête du bloc DECOR, avec la prise française, deux objets au plus sur le plan (carafe d'eau en grès, petite plante) et aucune nourriture.

**Références jointes au moteur** (toutes viennent de `refs/temu-601099667516774/`) :

| Fichier | Source | Rôle |
|---|---|---|
| `refs/1-produit-fournisseur.jpg` | `galerie/01.jpg`, tabouret de gauche recadré | forme : vue nette de trois-quarts, coloris Bourgogne, sans texte |
| `refs/2-client-profil.jpeg` | avis n° 10, coloris Bourgogne | coque baquet vue de côté, levier, repose-pieds, socle ; couleur en lumière neutre |
| `refs/3-client-coutures.jpeg` | avis n° 2, coloris Bourgogne | carrés cousus du dossier et de l'assise, velours ; lumière chaude, couleur un peu plus rouge |
| `refs/4-client-dos.jpeg` | avis n° 1, coloris Bourgogne, recadré sur le tabouret | vraie vue de dos : coque lisse, sans capiton ; vues de dos seulement |
| `refs/6-client-matiere.jpeg` | avis n° 10, recadré sur la coque | velours et carrés, pour l'image 4 (avec la 3) |

Cotes : `refs/5-cotes-fournisseur.jpg` (`galerie/04.jpg`).

**Couleur visée.** Les photos ne s'accordent pas : le fournisseur montre un framboise profond, l'avis n° 2 un rouge vin (soleil), l'avis n° 10 un framboise rosé (jour neutre), et l'avis n° 1 parle de « rose vieilli ». Le prompt demande donc un bordeaux framboise : un rouge vin tirant sur le framboise, plus clair là où la lumière frôle le velours. Pas de rouge vif, pas de rose pâle, pas de violet.

**Cas particuliers :** aucun. Le tabouret a un dossier, une vraie vue de dos existe (avis n° 1), il est réglable de 59,5 à 81 cm : le guide garde ses deux panneaux (îlot de 90 cm, table haute de 105 cm).

**Moteur :** Codex (`_travail/generer_codex.sh`, garde-temps de 7 min, une relance). Essai unique de l'image 1 le 17-11 à 12 h 44 : refus « usage_limit_reached » (fin vers 22 h 25). ChatGPT web avait aussi épuisé son quota d'images. Arrêt sur consigne de l'agent principal, sans relance en boucle.

Les prompts sont écrits par `_travail/ecrire_prompts.py`. Seuls changent, par rapport au gris : le bloc produit (PRODUIT, DOS, FINI), la matière de l'image 4, le décor, les références, et les mots propres au gris dans les cadrages (« six squares », le profil). Le profil (image 6) reprend la consigne renforcée du rouge : vue de côté stricte, sans voir l'intérieur de la coque.

## Image 12 : avis retenu

Avis n° 2, coloris Bourgogne, 5 étoiles, 29 juil. 2025, texte entier, mots inchangés : « couleurs superbe et qualité au rendez vous. je recommande++ ». Seule l'espace avant le point est retirée.

L'avis n° 1 (même coloris : « conforme à la description », « montage facile ») n'a pas été pris. Il dit aussi que la couleur n'est pas celle de l'appellation « rouge bourgogne » mais un « rose vieilli ». Couper ce passage pour une fiche vendue « bordeaux » en changerait le sens.

Texte posé par `_travail/carte_avis.py` : étoiles et citation, ni nom ni date. Les « ++ » sont en DM Sans parce que Gloock les dessine minuscules.

## Ce qui est prêt

- `refs/` (6 fichiers), `prompts/` (11 prompts), `_travail/generer_codex.sh` (et `generer_web.sh` en secours).
- `_travail/carte_avis.py` : texte de l'avis posé, testé sur un fond provisoire.
- `_travail/cotes.py` : valeurs du fournisseur posées. Ses coordonnées sont encore celles du gris, à mesurer sur `03-cotes-base.png`.
- `_travail/guide_hauteurs.py` : plage de 59,5 à 81 cm et phrase du bas posées. `SOL`, `SEAT` et `ZONES` sont à mesurer sur `06-profil.png`.
- 12 textes alternatifs : `alts.json` du dossier de travail du lot.

## Reprise

```bash
cd "/Users/redle/Desktop/Ecom Brain/Niches/tabouret-de-bar/assets/carrousels/tabouret-velours-bordeaux-reglable-v2"
# deux files au plus en parallèle
bash _travail/generer_codex.sh 01-ilot-deux-tabourets 02-fond-blanc-deux-angles 03-cotes-base 04-macro-velours 06-profil > _travail/fileA.log 2>&1 &
bash _travail/generer_codex.sh 07-gros-plan-dossier-assise 08-face 09-dos 10-gros-plan-dos 11-trois-quarts-avant 12-fond-avis > _travail/fileB.log 2>&1 &
```

Ensuite :
1. contrôler chaque image (brief § 5) ;
2. mesurer les coordonnées, puis lancer `cotes.py`, `guide_hauteurs.py` et `carte_avis.py` (`python3`, polices du scratchpad) ;
3. faire les JPEG et la mise en ligne (brief § 6).
