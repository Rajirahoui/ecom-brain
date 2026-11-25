---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar réglable sans dossier, assise ronde en similicuir anthracite à surpiqûre blanche, vérin, repose-pieds et socle noirs, assise de 62,5 à 83,5 cm"
fournisseur: "Temu 601099681894997"
created: 2026-11-25
statut: sur la fiche en brouillon (2026-11-25), fait sur le PC
---

# Carrousel v2 — Tabouret de bar réglable en similicuir anthracite, 62,5 à 83,5 cm

Nouveau produit N67 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D12, cuisine blanche, colonnes en chêne, îlot en chêne clair, trois globes plissés. L'anthracite ressort.
- Vase en céramique blanche avec des branches d'olivier, petite pile de bols en grès gris.

**Références** :
- 1 : `galerie/06`, trois-quarts sur fond blanc ;
- 2 : `galerie/02`, autre angle ;
- 3 : `galerie/07`, deux tabourets anthracite près d'une table haute (décor ignoré) ;
- 5 : `galerie/03`, coloris beige, cotes : assise 32,5 cm, socle 38,5 cm, 62,5 à 83,5 cm ;
- 6 : `galerie/06` recadrée (380,0,1220,440), assise et surpiqûre (macro).
- Coloris brun (`galerie/01`, `04`, `05`) : pas joint.

**Cas particuliers :**
- **Surpiqûre** : un zigzag blanc de petits X, comme une couture de balle de baseball. Elle a été décrite ainsi pour que Codex la reproduise.
- **Sans dossier** : image 9 = vue plongeante, image 10 = gros plan du pied.
- **Pivot** éventuel : jamais montré ni décrit (règle de Raji).
- **Hauteur réglable** : deux panneaux, Îlot (62,5 à 65 cm, plan d'environ 90 cm) et Table haute (75 à 80 cm, plan d'environ 105 cm), avec la phrase « Ce tabouret se règle de 62,5 à 83,5 cm : il convient aux deux. »
  - Script repris du tabouret vintage simili marron réglable (`_travail/guide_hauteurs.py`), constantes reprises sur le profil.
  - Échelle : socle de 38,5 cm, soit 14,44 px/cm. Assise y = 134, sol y = 1136 : l'assise est à environ 69 cm sur la photo.
  - Le repose-pieds est fixé sur le fût bas. La colonne est donc raccourcie ou rallongée au-dessus de lui : ZONES (460, 720), TRANCHE (470, 710).
  - La phrase du bas, codée en dur, disait « 62 à 83 cm » : corrigée.
- **Cotes :** « 62,5 à 83,5 cm » (assise, qui est aussi la hauteur totale) et « 38,5 cm » (socle), du fournisseur.
- **Avis** : 20 avis. La carte reprend un avis 5 étoiles du coloris Brun (même modèle), mots inchangés : « excellent siège de comptoir, un cadeau qui a fait bonne impression ! ».
  - Seul l'accent de « siège » a été rétabli.
  - La carte est posée en haut de l'image. Elle cache une partie des suspensions, mais jamais le produit : plus bas, elle couvrait les repose-pieds.
- **Marque** de l'annonce : jamais citée.

**Moteur :** Codex compte 1, le 25-11, tout au premier essai. Les images 8 et 11 ont été récupérées dans `generated_images` : Codex était resté bloqué après la génération (code 124 à 450 s).

**Retouches :**
- Prises des images 1 et 12 : déjà françaises, rien à faire.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`). Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle :
- assise ronde épaisse en similicuir anthracite, zigzag blanc sur le bord ;
- levier noir, colonne noire, repose-pieds en anneau ouvert, socle rond noir ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.

## Sur la boutique (2026-11-25)

- Produit créé **en brouillon** par `_Scripts/tb_produits.py` (via `scratchpad/creer_brouillons.py`, sans lecture de la vitrine) : `tabouret-de-bar-reglable-similicuir-anthracite`, 12 images, `gid://shopify/Product/16413243441477`. Vérifié : DRAFT, 12 médias, alts identiques à la fiche.
- 1er envoi coupé pendant l'upload des images (connexion fermée par le serveur de stockage) ; aucun produit créé (vérifié par le handle) ; 2e envoi passé.
