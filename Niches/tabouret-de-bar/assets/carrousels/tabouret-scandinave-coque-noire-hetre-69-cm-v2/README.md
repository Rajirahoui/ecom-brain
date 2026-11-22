---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar scandinave à coque noire, coussin en simili cuir noir, quatre pieds évasés en hêtre massif, anneau repose-pieds chromé à 30 cm, assise fixe à 69 cm — lot de 2"
fournisseur: "Temu 608958899181245"
created: 2026-11-22
statut: sur la fiche en brouillon (2026-11-22), fait sur le PC
---

# Carrousel v2 — Tabouret de bar scandinave coque noire, pieds en hêtre, 69 cm

Nouveau produit N10 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D16 « Îlot bleu ciel cannelé et marbre », choisi pour que le noir et le hêtre ressortent.
- Îlot cannelé bleu ciel, plan en marbre blanc veiné, à 97 cm ; meubles crème à poignées dorées, parquet de chêne.
- Petit bol blanc vide, bouteille en verre avec une branche d'eucalyptus.

**Références** (photos du fournisseur ; aucun avis) :
- 1 : `galerie/01`, deux tabourets sur fond blanc ;
- 2 : `galerie/02`, en situation ;
- 3 : `galerie/05`, deux tabourets de près ;
- 5 : `galerie/04`, cotes ;
- 6 : `galerie/05`, recadrée sur la coque et le coussin.

**Cas particuliers :**
- **Pas de vue de dos** :
  - image 9 : trois-quarts depuis l'autre côté ;
  - image 10 : pieds en hêtre et anneau chromé.
- **Hauteur fixe** : un panneau, « Assise fixe à 69 cm : pour un plan de 95 à 100 cm ».
- **Cotes :** 91 cm (hauteur totale), 69 cm (assise) et 43 cm (entre les pieds avant), du fournisseur.
- **Aucun avis** : l'image 12 est une situation.

**Moteur :** Codex compte 2, tout au premier essai.

**Retouches :**
- Prise de l'image 1 : conforme, laissée.
- Prise de l'image 12 (point entre les trous) : remplacée par la plaque française du n° 64 (`../_outils/prise_greffe.py --teinte`), flou de 0,8. Avant : `_travail/12-situation-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 %.

**Contrôle :** les 12 images ont été regardées. Produit fidèle :
- coque noire mate à petit dossier ;
- coussin rond en simili cuir noir surpiqué ;
- raccord noir sous l'assise ;
- quatre pieds évasés en hêtre clair, anneau repose-pieds chromé.

## Sur la boutique (2026-11-22)

- Produit créé **en brouillon** par `_Scripts/tb_produits.py` (via `scratchpad/creer_brouillons.py`, sans lecture de la vitrine bloquée en 429) : `tabouret-de-bar-scandinave-coque-noire-hetre-69-cm-lot-de-2` (`gid://shopify/Product/16403510460741`), 12 images.
- Vérifié par l'API Admin : statut DRAFT, 12 médias, ordre et textes alternatifs OK.
