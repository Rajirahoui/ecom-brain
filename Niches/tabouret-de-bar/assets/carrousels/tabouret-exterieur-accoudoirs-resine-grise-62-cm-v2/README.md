---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar d'extérieur à accoudoirs, style Adirondack, en résine HDPE grise aspect bois, assise à 62 cm — à l'unité"
fournisseur: "Temu 604152545526486"
created: 2026-11-21
statut: sur la fiche en brouillon (2026-11-22), fait sur le PC
---

# Carrousel v2 — Tabouret de bar extérieur à accoudoirs, résine grise

Brouillon B2 de `../_production-v2.md` (§ Brouillons), fait sur le PC dans la session principale. Prompts : `_travail/ecrire_prompts.py`.

**Décor :** D23 « Poutres et blanc chaulé », en intérieur.
- Îlot en planches chaulées, plan en chêne à 90 cm.
- Cruche en grès de romarin, planche ronde en olivier.
- Appareil à 25° à droite, lumière de gauche.

**Références** (`refs/temu-604152545526486/`, photos du fournisseur, aucun avis) :
- 1 : tabouret seul ;
- 2 : en situation ;
- 3 : assise et accoudoirs de près ;
- 4 : vraie vue de trois-quarts arrière, d'où les images 9 et 10 ;
- 5 : cotes ;
- 6 : lattes de près.

**Cas particuliers :**
- **Assise inclinée**, à 62 cm à l'avant et 55 cm à l'arrière : le guide dit « Assise fixe à 62 cm à l'avant : pour un plan de 85 à 90 cm ».
- **Cotes tracées :** 62 cm et 119 cm. Les largeurs (70 × 85 cm d'encombrement) ne sont pas tracées, car elles sont illisibles de trois-quarts.
- **Vendu à l'unité**, mais l'image 1 montre deux tabourets (gabarit).
- **Aucun avis** : l'image 12 est une situation.

**Moteur :** Codex compte 2, `../_outils/codex_carrousel.py`.
- Images 3 et 10 : Codex est resté bloqué après avoir fini l'image, et le délai est tombé.
  - Image 3 : reprise dans `~/.codex-compte2/generated_images/01a20042…`. Les cotes sont tracées sur cette base, gardée sous `_travail/03-cotes-base-utilisee.png`.
  - Image 10 : reprise dans `01a20055…`.
- Depuis, `codex_carrousel.py` reprend seul l'image d'un essai bloqué.

**Retouches :**
- Prises des images 1 et 12, allemandes : remplacées par la plaque française du n° 64 (`../_outils/prise_greffe.py --teinte`). Avant : `_travail/*-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 %.
- Guide des hauteurs : silhouette tirée de `_travail/06-profil-brut.png`, avec les vides sous l'accoudoir et entre les pieds rouverts.

**Contrôle :** les 12 images ont été regardées. Produit fidèle :
- cinq lattes en éventail à sommet arrondi ;
- larges accoudoirs plats sur les pieds avant ;
- assise à lattes avec bandeau ;
- traverses basses et planche repose-pieds ;
- vis en inox ;
- résine grise aspect bois.

Ni dehors, ni personne, ni texte.

## Sur la fiche Shopify (2026-11-22)

- 12 images à la place des 9 du v1 sur `tabouret-de-bar-exterieur-accoudoirs-resine-grise-62-cm` (`gid://shopify/Product/16373542781253`), **en brouillon**.
- Envoi par `../_outils/envoi_shopify.py`, avec sauvegarde du v1 dans `_travail/sauvegarde-medias-avant.json`.
- Vérifié par l'API Admin : 12 médias, ordre et textes alternatifs OK.
