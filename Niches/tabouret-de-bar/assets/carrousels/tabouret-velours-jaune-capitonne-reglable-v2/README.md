---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar en velours jaune moutarde capitonné en carrés, dossier bas, vérin à gaz, repose-pieds en boucle et socle rond noirs, assise réglable de 62 à 83 cm — lot de 2"
fournisseur: "Temu 603566550923120"
created: 2026-11-24
statut: sur la fiche en brouillon (2026-11-24), fait sur le PC
---

# Carrousel v2 — Tabouret de bar jaune en velours capitonné, réglable

Nouveau produit N50 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D18 « Marbre noir veiné » (îlot blanc : le jaune et le noir ressortent).
- Pichet en céramique blanche avec eucalyptus, planche ronde en chêne clair vide.

**Références** :
- 1 : `galerie/01`, deux tabourets sur fond blanc ;
- 2 : `galerie/02`, face ;
- 3 : `galerie/03`, profil ;
- 4 : `galerie/04`, vraie vue de dos ;
- 5 : `galerie/08`, cotes (40 x 40 cm, dossier 26 cm, assise 37 cm, 62-83 cm, 85-106 cm, socle 39 cm) ;
- 6 : `galerie/05`, capitonnage de près ;
- 7 : `galerie/06`, repose-pieds de près (gardée).

**Cas particuliers :**
- **Vraie vue de dos** : image 9 = dos lisse, image 10 = gros plan du dos.
- **Hauteur réglable** : deux panneaux, Îlot (plan d'environ 90 cm, assise « 62 à 65 cm ») et Table haute (plan d'environ 105 cm, assise « 75 à 80 cm »), « Ce tabouret se règle de 62 à 83 cm : il convient aux deux. » Script repris du N26 (`_travail/guide_hauteurs.py`). Échelle prise sur le dossier (23 cm au-dessus de l'assise, d'après 85-106 / 62-83 cm) ; colonne raccourcie entre le levier et le repose-pieds.
- **Cotes :** « 85 à 106 cm » (hauteur totale) et « 62 à 83 cm » (assise), du fournisseur.
- **Avis** : aucun avis sur la fiche Temu. L'image 12 est une situation.
- **Pivot** éventuel du fournisseur : ni montré ni écrit (règle de Raji).

**Moteur :** Codex compte 2, le 24-11 (compte 1 à sa limite), tout au premier essai.

**Retouches :**
- Image 11 un peu plus orangée que les références (teinte 42° contre 46°) : velours recalé de +4° (pixels jaunes seulement). Avant : `_travail/11-trois-quarts-avant-avant-teinte.png`.
- Prise de l'image 1 (allemande) : plaque française greffée (`../_outils/prise_greffe.py --teinte`, boîte 1106,174,1162,231). Avant : `_travail/01-ilot-deux-tabourets-avant-prise.png`.
- Prise de l'image 12 (allemande) : même greffe, boîte 1147,86,1200,144, puis flou de 0,8. Avant : `_travail/12-situation-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`).

**Contrôle :** les 12 images ont été regardées. Produit fidèle :
- velours jaune moutarde capitonné en carrés sur l'avant, dos lisse ;
- vérin, manette, repose-pieds en boucle et socle rond noirs ;
- aucune personne, aucune vue sur l'extérieur, prises françaises.

## Sur la boutique (2026-11-24)

- Produit créé **en brouillon** par `_Scripts/tb_produits.py` (via `scratchpad/creer_brouillons.py`, sans lecture de la vitrine) : `tabouret-de-bar-jaune-velours-capitonne-reglable-lot-de-2`, 12 images, `gid://shopify/Product/16412119171397`. Vérifié : DRAFT, 12 médias, alts identiques à la fiche.
