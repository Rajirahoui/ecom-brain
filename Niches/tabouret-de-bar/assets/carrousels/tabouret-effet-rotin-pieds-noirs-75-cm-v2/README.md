---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar en cordage tressé effet rotin, coussin noir, quatre pieds en métal noir, repose-pieds carré à 26 cm, assise fixe à 75 cm — lot de 2"
fournisseur: "Temu 608866557372012"
created: 2026-11-21
statut: sur la fiche en brouillon (2026-11-22), fait sur le PC (voir plus bas)
---

# Carrousel v2 — Tabouret de bar effet rotin, pieds noirs, 75 cm

Nouveau produit N1 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D5 « Noyer et plan blanc ».
- Péninsule en placage noyer, plan blanc fin, à 102 cm.
- Cruche blanche de branches d'olivier, planches rondes en bois.

**Références** (photos du fournisseur) :
- 1 : tabouret de face ;
- 2 : deux tabourets dans une cuisine ;
- 3 : trois-quarts ;
- 4 : `galerie/05`, vraie vue de dos ;
- 5 : cotes ;
- 6 : tressage de près.

**Cas particuliers :**
- **Vraie vue de dos** : image 9 de dos, image 10 gros plan du dos.
- **Hauteur fixe** : un panneau, « Assise fixe à 75 cm : pour un plan de 100 à 105 cm ».
- **Cotes :** 102 cm (hauteur totale), 75 cm (assise) et 47 cm (largeur), du fournisseur. La profondeur de 52 cm n'est pas tracée.
- **Image 12 = avis réel** (n° 1, 5 étoiles, coloris Naturel, 24 oct. 2026). Texte d'origine : « Trop haut par rapport à mon îlot - dommage / Structure résistante ». La 1re phrase parle de l'îlot du client, pas du produit : elle est retirée et la coupe est marquée « […] ». La carte porte « « […] Structure résistante » ». Script : `_travail/carte_avis.py`.

**Moteur :** Codex compte 2.
- ⚠ **Erreur de description corrigée (22-11)** : la config décrivait le dossier comme « des cordons verticaux par paires ». Le vrai dossier a une dizaine de barreaux HORIZONTAUX croisés par trois tresses verticales.
  - Les images 8 et 10 avaient suivi le texte (barreaux verticaux). Elles ont été refaites avec la description corrigée. Anciens essais : `_travail/*-essai1-dossier-barreaux-verticaux.png`.
  - Les autres images avaient suivi les photos et étaient justes.

**Retouches :**
- Prises des images 1 (point entre les trous) et 12 (broches en haut et en bas, prise non française) : remplacées par la plaque française du n° 64 (`../_outils/prise_greffe.py --teinte`). Avant : `_travail/*-avant-prise.png`. Sur l'image 12, la greffe est faite sur le fond, avant la carte.
- Marges des images 6, 8, 9 et 11 ramenées à 80 %.

**Contrôle :** les 12 images ont été regardées. Produit fidèle :
- cordage tressé couleur miel, cadre enroulé ;
- dossier ajouré à barreaux horizontaux et trois tresses verticales ;
- coussin noir carré attaché par deux liens ;
- quatre pieds ronds noirs, repose-pieds carré.

## Sur la boutique (2026-11-22)

- Produit créé **en brouillon** par `_Scripts/tb_produits.py` (via `scratchpad/creer_brouillons.py`, sans lecture de la vitrine bloquée en 429) : `tabouret-de-bar-effet-rotin-pieds-noirs-75-cm-lot-de-2` (`gid://shopify/Product/16403506004293`), 12 images.
- Vérifié par l'API Admin : statut DRAFT, 12 médias, ordre et textes alternatifs OK.
