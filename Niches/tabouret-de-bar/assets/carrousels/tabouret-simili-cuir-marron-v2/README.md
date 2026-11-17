---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar simili cuir marron cognac capitonné, pivotant, assise fixe à 66,5 cm — lot de 2"
fournisseur: "Temu 601102599222829"
created: 2026-11-17
statut: en attente, génération bloquée par le quota d'images (Codex et ChatGPT web) ; reprise après 22 h 26 le 17-11
---

# Carrousel v2 — Tabouret simili cuir marron cognac capitonné

Génération automatique lancée par Raji le 17-11, sur le kit du gris (`../tabouret-tissu-lin-gris-clair-v2/`) et le script Codex du rouge (`../tabouret-simili-rouge-reglable-v2/_travail/generer_codex.sh`). Ce qui change : le bloc produit, la matière de l'image 4, le décor, les références, les cotes, le guide et l'avis.

**État au 17-11, 12 h 47 :** références, prompts, scripts, textes alternatifs et carte d'avis prêts. Aucune image générée : Codex répond `usage_limit_reached` (fenêtre de 24 h, fin vers 22 h 26), et ChatGPT web avait déjà épuisé son quota d'images vers 12 h 37 (message du coordinateur). Un seul essai Codex a été fait, sur l'image 1 (journal : `_travail/01-ilot-deux-tabourets.png.codex.png.log`). Shopify n'a pas été touché : la fiche garde son carrousel v1.

**Décor :** D20 « Bleu nuit et marbre blanc », pour les images 1 et 12. Îlot peint bleu nuit (90 cm), plan en marbre blanc épais veiné de gris, meubles hauts blancs, parquet chêne foncé à bâtons rompus. Ajouts du brief : prise murale française (décrite en détail : deux trous ronds, une broche de terre en haut, ni griffes ni broche en bas), deux objets sur le plan (un vase de fleurs blanches, une petite carafe d'eau), aucune nourriture. D20 a un îlot : la composition du gabarit ne change pas. Assise à 66,5 cm pour un plan de 90 cm : le haut du dossier (98 cm) dépasse un peu le plan, le prompt de l'image 1 le dit.

**Références jointes au moteur** (toutes viennent de `refs/temu-601102599222829/`) :

| Fichier | Source | Rôle |
|---|---|---|
| `refs/1-produit-fournisseur.jpg` | `galerie/09.jpg`, tabouret de gauche recadré seul | forme : vue nette, légèrement de trois-quarts, fond blanc, sans texte |
| `refs/2-client-profil.jpeg` | avis n° 10, coloris Brun (`avis-photos/010-1.jpeg`), recadrée pour retirer la personne debout à droite | vraie couleur, baquet vu de côté, assise épaisse, pieds noirs |
| `refs/3-client-capitons.jpeg` | avis n° 4, coloris Brun (`avis-photos/004-1.jpeg`), logo du four flouté | capitonnage à boutons, passepoil, surpiqûres ; lumière chaude, le prompt prend la couleur des photos 1 et 2 |
| `refs/4-fournisseur-dos.jpg` | `galerie/02.jpg`, tabouret de droite vu de dos, sans les pictos | dos réel du même modèle ; vues de dos seulement |
| `refs/6-client-matiere.jpeg` | avis n° 4 (`avis-photos/004-1.jpeg`, recadrée sur l'assise) | simili cuir, pour l'image 4 (avec la 2 pour la couleur) |

Cotes : `refs/5-cotes-fournisseur.jpg` (`galerie/03.jpg`).

**Cas particuliers du brief (§ 3) :**
- Hauteur fixe (66,5 cm) : le guide n'a qu'un panneau, l'îlot. 66,5 + 25 à 30 cm = un plan de 90 à 95 cm, le plan conseillé de la fiche. Plan dessiné à 93 cm. Phrase du bas : « Assise fixe à 66,5 cm : pour un îlot de 90 à 95 cm. »
- Dos : aucune photo de client prise de dos, mais le fournisseur en a une vraie (`galerie/02.jpg`, tabouret de droite). Les images 9 et 10 restent des vues de dos.
- Avec dossier, lot de 2 : rien à adapter.
- Avis : un vrai avis qui convient existe (n° 1). L'image 12 garde la carte.

**Produit (bloc PRODUIT des prompts) :** simili cuir (PU) cognac à effet vieilli, dossier baquet aux côtés qui descendent en courbe vers l'assise, passepoil, capitonnage à 13 boutons en quatre rangées décalées (3, 4, 3, 3), coussin d'assise de 9 cm surpiqué, cadre pivotant noir sous l'assise, quatre pieds carrés en acier noir mat un peu évasés, repose-pieds rond noir boulonné aux pieds. Ni chrome, ni vérin, ni socle rond.

**Moteur prévu :** Codex (`_Scripts/codex_image_cli.sh`, sans fenêtre), via `_travail/generer_codex.sh` (garde-temps de 7 min, une relance, code 3 = quota), deux files au plus. Secours : `_travail/generer_web.sh` avec `_travail/gpt_image_web.mjs` (version corrigée du rouge, qui referme son onglet), seulement si Codex répond « usage limit ».

Les prompts sont écrits par `_travail/ecrire_prompts.py` (structure exacte du gris). Repris des autres modèles du lot : le profil strict renforcé du rouge, la prise française détaillée du métal noir.

**Avis retenu (image 12) :** avis n° 1 de `refs/temu-601102599222829/avis.json`, coloris 【Brun】 (le coloris de la fiche), 5 étoiles, 15 avr. 2026. Texte complet : « Très bonne qualité, très bien emballé, très confortable, robuste, et beau design ! ». Coupé avec […], mots inchangés : « Très bonne qualité, […] très confortable, robuste, et beau design ! ». « Très bien emballé » est retiré parce qu'il parle de l'envoi. La carte porte seulement les étoiles et la citation (`_travail/carte_avis.py`, rendu vérifié sur un fond provisoire). Écartés : n° 10 (« super look avec la table, confortable et de belle qualité... super content », bon aussi), n° 6 (faute « assisse » qu'on ne peut pas corriger), n° 3 (parle du prix et de la livraison), n° 4 (fautes).

## Reprise (après 22 h 26)

```bash
cd "/Users/redle/Desktop/Ecom Brain/Niches/tabouret-de-bar/assets/carrousels/tabouret-simili-cuir-marron-v2"
./_travail/generer_codex.sh 01-ilot-deux-tabourets 02-fond-blanc-deux-angles 03-cotes-base 04-macro-simili 06-profil > _travail/fileA.log 2>&1 &
./_travail/generer_codex.sh 07-gros-plan-dossier-assise 08-face 09-dos 10-gros-plan-dos 11-trois-quarts-avant 12-fond-avis > _travail/fileB.log 2>&1 &
```

Puis, après contrôle de chaque image (§ 5 du brief) :
1. `_travail/cotes.py` : mesurer `HAUT`, `ASSISE`, `SOL` et les bords sur `_travail/03-cotes-base.png`, placer les tracés listés en bas du script, puis `python3 _travail/cotes.py _travail/03-cotes-base.png 03-cotes.png`.
2. `_travail/guide_hauteurs.py` : mesurer `SEAT` et `COUPE` sur `06-profil.png`, puis `python3 _travail/guide_hauteurs.py <polices> 06-profil.png 05-guide-hauteurs.png`.
3. `python3 _travail/carte_avis.py <polices> _travail/12-fond-avis.png 12-avis-client.png [haut de la carte]`.
4. Mise en ligne (§ 6 du brief) : sauvegarde des médias v1, 12 JPEG qualité 86, `carrousel_un.py`, vérification, fiche `.json`, planche contact. Les 12 textes alternatifs sont prêts dans le dossier de travail du lot (`alts.json`).
