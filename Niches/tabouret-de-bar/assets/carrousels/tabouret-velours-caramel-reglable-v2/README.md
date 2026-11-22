---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar en velours caramel, coque à coutures verticales, vérin, anneau repose-pieds et socle rond noirs, assise réglable de 63 à 85 cm — lot de 2"
fournisseur: "Temu 609430003368149"
created: 2026-11-22
statut: sur la fiche en brouillon (2026-11-22), fait sur le PC
---

# Carrousel v2 — Tabouret de bar velours caramel, réglable

Nouveau produit N6 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` ; prompts : `../_outils/carrousel_v2.py`.

⛔ **Pivot :** la fiche Temu annonce une rotation à 360°. Elle n'est ni montrée ni écrite (règle de Raji).

**Décor :** D10 « Zellige vert d'eau ».
- Îlot en zellige vert d'eau, plan en travertin, à 95 cm ; meubles en chêne clair.
- Petite cruche blanche de lavande séchée, bol en grès couleur sable vide.

**Références** (photos du fournisseur ; aucun avis) :
- 1 : `galerie/15`, deux tabourets caramel sur fond blanc ;
- 2 : `galerie/09`, en cuisine ;
- 3 : `galerie/12`, profil ;
- 4 : `galerie/10`, vraie vue de dos (couture centrale) ;
- 5 : `galerie/08`, cotes ;
- 6 : `galerie/13`, recadrée sur le dossier.

**Cas particuliers :**
- **Vraie vue de dos** : image 9 de dos, image 10 gros plan du dos.
- **Réglable de 63 à 85 cm** : le guide a deux panneaux.
  - Îlot d'environ 90 cm : assise de 63 à 65 cm.
  - Table haute d'environ 105 cm : assise de 75 à 80 cm.
  - Le profil montre le vérin en haut ; l'échelle en est tirée (85 cm d'assise, 108,5 cm au total, comme les 109 cm du fournisseur). Le repose-pieds est supposé fixe. Détail en tête de `_travail/guide_hauteurs.py`.
- **Cotes :** 87 à 109 cm (hauteur totale) et 63 à 85 cm (assise), du fournisseur. La cote de 46 cm du dessin fournisseur, ambiguë (largeur ou diagonale), n'est pas tracée.
- **Aucun avis** : l'image 12 est une situation.

**Moteur :** Codex compte 2, tout au premier essai.
- Teinte : sur fond blanc, le velours sort un peu plus saturé que la photo du fournisseur (saturation 0,59 contre 0,43, même teinte). En situation (image 1), il colle à la photo `galerie/09`. Gardé.

**Retouches :**
- Prise de l'image 1 : conforme, laissée.
- Prise de l'image 12 (léger point entre les trous) : remplacée par la plaque française du n° 64 (`../_outils/prise_greffe.py --teinte`), flou de 0,9. Avant : `_travail/12-situation-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 %.

**Contrôle :** les 12 images ont été regardées. Produit fidèle :
- velours caramel ;
- coque à coutures verticales, prolongées sur l'avant de l'assise ;
- couture centrale au dos ;
- vérin noir avec manette, anneau repose-pieds et socle rond noirs.

## Sur la boutique (2026-11-22)

- Produit créé **en brouillon** par `_Scripts/tb_produits.py` (via `scratchpad/creer_brouillons.py`, sans lecture de la vitrine bloquée en 429) : `tabouret-de-bar-velours-caramel-reglable-lot-de-2` (`gid://shopify/Product/16403509576005`), 12 images.
- Vérifié par l'API Admin : statut DRAFT, 12 médias, ordre et textes alternatifs OK.
