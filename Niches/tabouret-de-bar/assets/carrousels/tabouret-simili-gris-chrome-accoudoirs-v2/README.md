---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar simili cuir gris chromé à accoudoirs, réglable — lot de 2"
fournisseur: "Temu 605581544943010"
created: 2026-11-17
statut: en ligne (2026-11-18), génération automatique du lot (n° 13), à valider par Raji
---

# Carrousel v2 — Tabouret simili cuir gris chromé à accoudoirs

Fait les 17 et 18-11 dans la génération automatique demandée par Raji après l'essai du gris clair (`../tabouret-tissu-lin-gris-clair-v2/`). Même gabarit de 12 images, même kit. Seuls changent le bloc produit, la matière, le décor, les références et les cotes.

**Décor :** D18 « Marbre noir veiné », pour les images 1 et 12. Le décor a un îlot : les images 1 et 12 reprennent la composition « îlot », comme D6 (`../tabouret-velours-gris-accoudoirs-v2/`). La scène comprend :
- un îlot blanc à plan épais en marbre noir veiné d'or, avec une crédence assortie ;
- des placards blancs et un parquet en chêne clair ;
- une prise française sur le flanc de l'îlot ;
- deux objets sur le plan : un vase de branches d'olivier et une planche ronde en bois.

Il n'y a aucune nourriture et aucune fenêtre.

**Le modèle :**
- simili cuir gris ardoise, une coque d'une pièce ;
- un dossier à 6 carrés (3 × 2) et une assise à 9 carrés (3 × 3) ;
- des accoudoirs en tube chromé : seul le bras horizontal est gainé de simili gris, le coude, le montant et l'embout restent chromés ;
- un levier, un vérin, un repose-pieds rond et un socle disque, tous chromés.

L'ancienne consigne de la fiche (`carrousel_cfg.lock`) disait « 2 colonnes × 3 rangées » : c'est faux, les photos montrent 3 × 2.

**Références jointes au moteur** (toutes viennent de `refs/temu-605581544943010/`) :

| Fichier | Source | Rôle |
|---|---|---|
| `refs/1-produit-fournisseur.jpg` | `galerie/05.jpg` (identique à `variantes/02.jpg`), coloris Gris, sans texte | forme et couleur : deux tabourets de trois-quarts |
| `refs/2-client-profil.jpeg` | avis n° 5, coloris Noir | forme des accoudoirs, de la coque et du chrome vus de côté ; le prompt interdit d'en prendre la couleur |
| `refs/3-client-couleur.jpeg` | avis n° 21, coloris Gris | vrai gris du simili, manchon d'accoudoir gris, chrome |
| `refs/4-client-dos.jpeg` | avis n° 12 (photo 2), coloris Noir | vraie vue de dos de trois-quarts : dossier uni, bras gainés, embouts ; vues de dos seulement |
| `refs/6-client-matiere.jpeg` | avis n° 21 (photo 4), coloris Gris | grain et couture du simili gris, pour l'image 4 |

Cotes : `refs/5-cotes-fournisseur.jpg` (`galerie/04.jpg`). Les seules photos client du coloris Gris (avis n° 21) sont des gros plans du chrome et du manchon : les vues entières viennent du coloris Noir.

**Moteur :** Codex (`_travail/generer_codex.sh`), sans fenêtre, deux files au plus.
- **17-11** : les images 1, 2, 3 (base), 4 et 7 sont passées au premier essai. Vers 12 h 37, Codex a répondu « usage limit reached ». Le secours ChatGPT web (`_travail/generer_web.sh`, Chrome 9444) a répondu aussitôt « Vous avez épuisé votre quota d'images » ; ses deux onglets se sont refermés. Les deux moteurs étant bloqués, le travail s'est arrêté.
- **18-11, 00 h 13** : le quota Codex était revenu. L'agent principal a généré l'image 6 avec le même script. Les images 8, 9, 10, 11 et le fond de l'image 12 ont suivi en deux files. Le fond 12 a demandé trois essais (voir le tableau).
- Aucune image ne vient de ChatGPT web.

Les prompts sont écrits par `_travail/ecrire_prompts.py`, sur la structure du gris. Dans les lignes de composition, les mots propres au gris ont été remplacés par ceux de ce modèle (simili cuir, accoudoirs chromés). Les accoudoirs sont nommés dans les vues 2, 6, 7, 8, 9 et 10.

| # | Fichier | Contrôle (17 et 18/11) |
|---|---|---|
| 1 | `01-ilot-deux-tabourets.png` | 2 tabourets entiers devant l'îlot blanc à plan en marbre noir veiné, vase d'olivier et planche ronde. Prise française de type E (deux trous, broche de terre en haut) vérifiée au zoom. Aucune fenêtre : la lumière n'entre que par des taches de soleil au sol. Produit fidèle. Les tabourets occupent environ 70 % de la largeur, plus que les 60 % visés, mais ils sont entiers et bien visibles. |
| 2 | `02-fond-blanc-deux-angles.png` | Fond blanc ; à gauche de trois-quarts, à droite presque de face. |
| 3 | `03-cotes.png` | `_travail/cotes.py` trace le dossier de 30 cm, l'assise de 43 cm de large, de 55 à 76 cm du sol, la hauteur totale de 92 à 113 cm et le socle de 41 cm. La base sort tournée d'environ 25° au lieu de 15° : la largeur d'assise est tracée en oblique, parallèle à la face avant. La profondeur d'assise (38 cm) ne se lit pas sur cette vue. |
| 4 | `04-macro-simili.png` | Simili gris ardoise, grain fin, couture piquée en diagonale. Ni tissu, ni velours. |
| 5 | `05-guide-hauteurs.png` | `_travail/guide_hauteurs.py`, deux panneaux. Silhouette tirée de `06-profil.png` : sol 1176, assise 462, colonne raccourcie dans le tronçon 700-850. Le creux sous l'accoudoir reste vide grâce à un remplissage depuis le point (620, 410). Le test « pixel quasi blanc » du velours gris n'a pas été repris : les reflets du chrome auraient percé la colonne. |
| 6 | `06-profil.png` | Profil strict, dossier à gauche, accoudoir gainé avec embout chromé, coude et montant chromés. |
| 7 | `07-gros-plan-dossier-assise.png` | Gros plan du dossier, de l'assise et des accoudoirs, coupé à droite. |
| 8 | `08-face.png` | Face stricte, symétrique. Le produit sortait à 98 % de la hauteur, collé au cadre : l'image a été réduite sur fond blanc pour qu'il en fasse 86 % (`_travail/recadrer_blanc.py`, original dans `_travail/08-face-brut.png`). |
| 9 | `09-dos.png` | Vraie vue de dos (référence : avis n° 12) : dossier uni, bras gainés et embouts chromés de chaque côté. Même réduction que l'image 8 (96 % → 86 %), original dans `_travail/09-dos-brut.png`. |
| 10 | `10-gros-plan-dos.png` | Gros plan de dos de trois-quarts, coupé à gauche, bras gainé et embout chromé visibles. Le coude de l'accoudoir touche le bord droit : petit écart. |
| 11 | `11-trois-quarts-avant.png` | Trois-quarts avant. |
| 12 | `12-avis-client.png` | Fond `_travail/12-fond-avis.png` (décor D18, centre vide), carte `_travail/carte_avis.py` (carte à y = 445). **Prise remplacée en PIL.** Le 1er essai (`_travail/12-fond-avis-essai1-prise-allemande.png`) et le 2e essai (`…-essai2-prise-allemande.png`, prise au centre) avaient une prise à griffes de terre en haut et en bas, de type allemand. La phrase de la prise a été renforcée deux fois. Le 3e essai (`_travail/12-fond-avis-essai3-brut.png`) est bon, sauf qu'il garde une griffe en bas. Comme le prévoit le brief, la prise seule a été remplacée par la prise française de l'image 1 (`_travail/prise_francaise.py`, même décor, teinte ramenée à celle de la plaque d'origine). |

**Guide des hauteurs (image 5).** Le tabouret se règle de 55 à 76 cm. Au plus haut, il touche à peine le bas de la plage d'une table haute de 105 cm (75 à 80 cm), et la fiche conseille un plan de 80 à 100 cm. Le guide a donc deux panneaux, comme celui du noir pivotant (`../tabouret-velours-pivotant-noir-v2/`) :
- îlot de 90 cm, assise de 60 à 65 cm ;
- bar de 100 cm, assise de 70 à 75 cm.

La phrase du bas dit : « Ce tabouret se règle de 55 à 76 cm : pour un plan de 80 à 100 cm. »

**Avis retenu (image 12).**
- Avis n° 1 de `avis.json`, 5 étoiles, du 24 juil. 2026, coloris Noir.
- Aucun avis en français ne convient pour le coloris Gris : il n'y a que « ok » et un 2 étoiles en allemand.
- L'avis est repris en entier, mots inchangés : « Confortable, élégant, solide, facile à entretenir très satisfaite Je recommande ». Seuls les retours à la ligne changent.
- La carte porte seulement les étoiles et la citation.

Il existe une vraie vue de dos (avis n° 12) et un avis qui convient. Les deux consignes de Raji du 17-11 (pas de dos inventé, pas de carte sans avis) ne changent donc rien pour ce modèle.

## En ligne sur Shopify (2026-11-18)

Ces 12 images remplacent les 9 du v1 sur `tabouret-de-bar-gris-chrome-accoudoirs-lot-de-2` (`gid://shopify/Product/16368064299333`, ACTIVE). Le v1 contenait en image 9 une carte « avis client, tabouret de bar velours marron », qui ne parlait pas de ce modèle : elle disparaît avec lui.
- La sauvegarde des médias v1 est dans le dossier de travail de la session : `sauvegarde-produit/tabouret-simili-gris-chrome-accoudoirs-v1-medias.json`.
- Envoi en JPEG qualité 86.
- Ordre de l'opération : nouvelles images ajoutées, attente qu'elles soient prêtes, puis retrait des anciennes.
- Vérifié sur `products/<handle>.json` : 12 images, premier texte alternatif « Deux tabourets de bar en simili cuir gris à accoudoirs chromés devant un îlot de cuisine blanc au plan en marbre noir ».
- Les textes alternatifs sont dans la clé `alts` de `fiches-produits/tabouret-simili-gris-chrome-accoudoirs.json`, qui pointe désormais vers ce dossier.

Planche : `planche-contact.jpg`.
