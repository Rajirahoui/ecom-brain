---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar tout vert olive : coque enveloppante basse, coussin en tissu effet lin, vérin, anneau repose-pieds et socle rond vert olive, assise réglable de 60,5 à 82 cm — lot de 2"
fournisseur: "Temu 607479618445853"
created: 2026-11-22
statut: sur la fiche en brouillon (2026-11-22), fait sur le PC
---

# Carrousel v2 — Tabouret de bar vert olive réglable, coque et coussin en lin

Nouveau produit N19 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D22 « Enduit beige et rotin » (premier usage).
- Pichet en grès beige de graminées séchées, planche ronde en olivier vide.

**Références** :
- 1 : `galerie/01`, deux tabourets sur fond blanc (`galerie/03` et `detail/01` sont la même photo) ;
- 2 : `galerie/04`, deux tabourets à un îlot ;
- 3 : photo client `avis-photos/001-1`, recadrée (vraie vue de trois-quarts côté, pour le profil de la coque) ;
- 5 : `galerie/02`, cotes (texte allemand ignoré) ;
- 6 : `galerie/01`, recadrée sur la coque et le coussin.

**Cas particuliers :**
- **Pas de vue de dos** fournisseur :
  - image 9 : trois-quarts depuis l'autre côté ;
  - image 10 : vérin, anneau et socle.
- **Hauteur réglable** : deux panneaux, Îlot (plan d'environ 90 cm, assise « 60,5 à 65 cm ») et Table haute (plan d'environ 105 cm, assise « 75 à 80 cm »), « Ce tabouret se règle de 60,5 à 82 cm : il convient aux deux. » Guide copié du N3. Échelle prise sur le socle (42 cm). Le repose-pieds suit l'assise (20 à 41,5 cm du sol, `galerie/02`) : la colonne est raccourcie d'abord SOUS l'anneau.
- **Cotes :** 75 à 96,5 cm (hauteur totale), 60,5 à 82 cm (assise) et 42 cm (socle), du fournisseur.
- **Pivot** annoncé par le fournisseur : ni montré ni écrit (règle de Raji).
- **Avis** : n° 1 parle surtout de la livraison et de l'emballage, n° 2 est en italien. L'image 12 est une situation.

**Moteur :** Codex compte 2, tout au premier essai.

**Retouches :**
- Prise de l'image 1 (prise allemande, point entre les trous) : remplacée par la plaque française du n° 64 (`../_outils/prise_greffe.py --teinte`), flou de 1,0. Avant : `_travail/01-ilot-deux-tabourets-avant-prise.png`.
- Prise de l'image 12 (floue, broche douteuse) : même greffe, flou de 1,8. Avant : `_travail/12-situation-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 %.

**Contrôle :** les 12 images ont été regardées. Produit fidèle :
- tout vert olive mat, coque basse enveloppante sans couture ;
- coussin en tissu effet lin, un peu plus gris que la coque ;
- manette sous l'assise, anneau repose-pieds, socle rond.

## Sur la boutique (2026-11-22)

- Produit créé **en brouillon** par `_Scripts/tb_produits.py` (via `scratchpad/creer_brouillons.py`, sans lecture de la vitrine bloquée en 429) : `tabouret-de-bar-vert-olive-coque-lin-reglable-lot-de-2` (`gid://shopify/Product/16403634979141`), 12 images.
- Vérifié à la création : statut DRAFT, 12 médias, alts identiques à la fiche.
