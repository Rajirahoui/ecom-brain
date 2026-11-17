---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar simili cuir gris chromé à accoudoirs, réglable — lot de 2"
fournisseur: "Temu 605581544943010"
created: 2026-11-17
statut: bloqué à la génération (quotas Codex et ChatGPT web atteints), 5 images sur 12 prêtes, rien de changé sur Shopify
---

# Carrousel v2 — Tabouret simili cuir gris chromé à accoudoirs

Lot de la génération automatique du 17-11, sur le gabarit du gris clair (`../tabouret-tissu-lin-gris-clair-v2/`). Même kit ; seuls changent le bloc produit, la matière, le décor, les références et les cotes.

**Décor :** D18 « Marbre noir veiné », pour les images 1 et 12. Le décor a un îlot : composition « îlot », comme D6 (`../tabouret-velours-gris-accoudoirs-v2/`). Le texte anglais de la bibliothèque est repris ; s'y ajoutent une prise française de type E sur le flanc de l'îlot, deux objets sur le plan (un vase de branches d'olivier et une planche en bois ronde) et aucune nourriture.

**Le modèle :** simili cuir gris ardoise, coque d'une pièce, dossier à 6 carrés (3 × 2) et assise à 9 carrés (3 × 3). Les accoudoirs sont des tubes chromés : seul le bras horizontal est gainé de simili gris, le coude, le montant et l'embout restent chromés. Levier, vérin, repose-pieds rond et socle disque sont chromés. L'ancienne consigne de la fiche (`carrousel_cfg.lock`) disait « 2 colonnes × 3 rangées » : les photos montrent 3 × 2.

**Références jointes au moteur** (toutes viennent de `refs/temu-605581544943010/`) :

| Fichier | Source | Rôle |
|---|---|---|
| `refs/1-produit-fournisseur.jpg` | `galerie/05.jpg` (identique à `variantes/02.jpg`), coloris Gris, sans texte | forme et couleur : deux tabourets de trois-quarts |
| `refs/2-client-profil.jpeg` | avis n° 5, coloris Noir | forme des accoudoirs, de la coque et du chrome vus de côté ; le prompt interdit d'en prendre la couleur |
| `refs/3-client-couleur.jpeg` | avis n° 21, coloris Gris | vrai gris du simili, manchon d'accoudoir gris, chrome |
| `refs/4-client-dos.jpeg` | avis n° 12 (photo 2), coloris Noir | vraie vue de dos de trois-quarts : dossier uni, bras gainés, embouts ; vues de dos seulement |
| `refs/6-client-matiere.jpeg` | avis n° 21 (photo 4), coloris Gris | grain et couture du simili gris, pour l'image 4 |

Cotes : `refs/5-cotes-fournisseur.jpg` (`galerie/04.jpg`). Les seules photos client du coloris Gris (avis n° 21) sont des gros plans du chrome et du manchon : les vues entières viennent du coloris Noir.

**Moteur :**
- Codex (`_travail/generer_codex.sh`, deux files) a fait les images 1, 2, 3 (base), 4 et 7 au premier essai.
- Vers 12 h 37, Codex a répondu « usage limit reached » (compte plus, remise à zéro annoncée dans environ 9 h 48, donc vers 22 h 25).
- Le secours ChatGPT web (`_travail/generer_web.sh`, Chrome 9444) a répondu aussitôt « Vous avez épuisé votre quota d'images » pour les images 6 et 9. Ses deux onglets se sont refermés.
- Les deux moteurs sont bloqués : arrêt, comme le prévoit le brief.

| # | Fichier | Contrôle (17/11) |
|---|---|---|
| 1 | `01-ilot-deux-tabourets.png` | Prête. 2 tabourets entiers devant l'îlot blanc, plan et crédence en marbre noir veiné d'or, placards blancs, parquet chêne clair. Vase d'olivier et planche ronde sur le plan, rien d'autre. Prise française de type E (deux trous, broche de terre en haut) vérifiée au zoom. Aucune fenêtre visible. Produit fidèle. Les tabourets occupent environ 70 % de la largeur. |
| 2 | `02-fond-blanc-deux-angles.png` | Prête. À gauche de trois-quarts, à droite presque de face. |
| 3 | `03-cotes.png` | Prête. `_travail/cotes.py` trace le dossier de 30 cm, l'assise de 43 cm de large, de 55 à 76 cm du sol, la hauteur totale de 92 à 113 cm et le socle de 41 cm. La base est tournée d'environ 25° au lieu de 15° : la largeur d'assise est tracée en oblique, parallèle à la face avant. La profondeur d'assise (38 cm) ne se lit pas sur cette vue. |
| 4 | `04-macro-simili.png` | Prête. Simili gris ardoise, grain fin, couture piquée en diagonale. |
| 5 | `05-guide-hauteurs.png` | À faire, il attend `06-profil.png`. Le texte de `_travail/guide_hauteurs.py` est prêt ; il reste à mesurer SOL, SEAT et ZONES sur le profil. |
| 6 | `06-profil.png` | À générer. |
| 7 | `07-gros-plan-dossier-assise.png` | Prête. Gros plan du dossier, de l'assise et des accoudoirs, coupé à droite. |
| 8 | `08-face.png` | À générer. |
| 9 | `09-dos.png` | À générer. Il existe une vraie vue de dos (avis n° 12, Noir) : ce sera une vraie vue de dos. |
| 10 | `10-gros-plan-dos.png` | À générer. |
| 11 | `11-trois-quarts-avant.png` | À générer. |
| 12 | `12-avis-client.png` | À générer (fond `_travail/12-fond-avis.png`). La carte `_travail/carte_avis.py` est prête. |

**Guide des hauteurs (image 5).** Le tabouret se règle de 55 à 76 cm. Au plus haut, il touche à peine le bas de la plage d'une table haute de 105 cm (75 à 80 cm), et la fiche conseille un plan de 80 à 100 cm. Le guide aura donc deux panneaux, comme celui du noir pivotant :
- îlot de 90 cm, assise de 60 à 65 cm ;
- bar de 100 cm, assise de 70 à 75 cm.

La phrase du bas sera : « Ce tabouret se règle de 55 à 76 cm : pour un plan de 80 à 100 cm. »

**Avis retenu (image 12).**
- Avis n° 1 de `avis.json`, 5 étoiles, du 24 juil. 2026, coloris Noir.
- Aucun avis en français pour le coloris Gris : il n'y a que « ok » et un 2 étoiles en allemand.
- L'avis est repris en entier, mots inchangés : « Confortable, élégant, solide, facile à entretenir très satisfaite Je recommande ».
- La carte porte seulement les étoiles et la citation.

## Reprise

1. Relancer les 6 images manquantes avec Codex, quand le quota est revenu : `_travail/generer_codex.sh 06-profil 08-face 12-fond-avis` et `_travail/generer_codex.sh 09-dos 10-gros-plan-dos 11-trois-quarts-avant`, deux files au plus.
2. Mesurer SOL, SEAT et ZONES sur `06-profil.png`, puis lancer `python3 _travail/guide_hauteurs.py <polices> 06-profil.png 05-guide-hauteurs.png`.
3. Faire la carte : `python3 _travail/carte_avis.py <polices> _travail/12-fond-avis.png 12-avis-client.png [y de la carte]`.
4. Mise en ligne : le brief du lot, § 6. La sauvegarde des médias v1 est déjà faite, dans le dossier de travail de la session : `sauvegarde-produit/tabouret-simili-gris-chrome-accoudoirs-v1-medias.json`, 9 médias. Les 12 textes alternatifs sont déjà écrits dans `alts.json`, dans le dossier de travail du lot.

Rien n'a été changé sur Shopify, et la fiche `fiches-produits/tabouret-simili-gris-chrome-accoudoirs.json` pointe toujours vers le v1.
