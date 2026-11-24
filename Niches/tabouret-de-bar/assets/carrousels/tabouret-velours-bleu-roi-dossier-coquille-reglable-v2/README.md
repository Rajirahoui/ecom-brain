---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar en velours bleu roi, dossier en coquille surpiqué en éventail, dos lisse à couture centrale, vérin, manette, repose-pieds et socle rond de 41 cm noirs, assise réglable de 62,5 à 82 cm — lot de 2"
fournisseur: "Temu 607551257176381"
created: 2026-11-24
statut: sur la fiche en brouillon (2026-11-24), fait sur le PC
---

# Carrousel v2 — Tabouret de bar en velours bleu roi, dossier coquille, réglable

Nouveau produit N31 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D2 « Tasseaux noyer et travertin » (premier usage).
- Pichet en grès crème avec graminées séchées, planche ronde en noyer vide.

**Références** (`galerie/09` est une planche de quatre vues sur fond blanc, découpée et agrandie x 2) :
- 1 : face ; 2 : trois-quarts ; 3 : profil ; 4 : vraie vue de dos ;
- 5 : `galerie/11`, cotes en pouces (36,02-44,09 = 91,5-112 cm au total, 24,6-32,28 = 62,5-82 cm d'assise, socle 16,14 = 41 cm) ;
- 6 : `galerie/06`, recadrée sur le velours.

**Cas particuliers :**
- **Vraie vue de dos** : image 9 = dos (lisse, couture centrale), image 10 = gros plan du dos.
- **Hauteur réglable** : deux panneaux, Îlot (plan d'environ 90 cm, assise « 62,5 à 65 cm ») et Table haute (plan d'environ 105 cm, assise « 75 à 80 cm »), « Ce tabouret se règle de 62,5 à 82 cm : il convient aux deux. » Guide copié du N26. Échelle prise sur le socle (41 cm) : le dossier donnait une assise de 86 cm sur la photo, au-dessus de la plage.
- **Cotes :** « 91,5 à 112 cm », « 62,5 à 82 cm » et « 41 cm » (socle), du fournisseur.
- **Avis** : aucun avis sur la fiche Temu. L'image 12 est une situation.
- **Pivot** : ni montré ni écrit (règle de Raji).

**Moteur :** Codex compte 2, le 24-11, tout au premier essai.

**Retouches :**
- Prise de l'image 1 (point entre les trous) : plaque française greffée (`../_outils/prise_greffe.py --teinte`, boîte 945,108,1001,164). Avant : `_travail/01-ilot-deux-tabourets-avant-prise.png`.
- Prise de l'image 12 (marques entre et sous les trous) : même greffe, boîte 1135,111,1192,167. Avant : `_travail/12-situation-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`).

**Contrôle :** les 12 images ont été regardées. Produit fidèle :
- velours bleu roi, dossier en coquille surpiqué en éventail, assise en ailes surpiquée, dos lisse à couture centrale ;
- manette, vérin, repose-pieds et socle rond noirs ;
- aucune personne, aucune vue sur l'extérieur, prises françaises.

## Sur la boutique (2026-11-24)

- Produit créé **en brouillon** par `_Scripts/tb_produits.py` (via `scratchpad/creer_brouillons.py`, sans lecture de la vitrine) : `tabouret-de-bar-velours-bleu-roi-dossier-coquille-reglable-lot-de-2`, 12 images, `gid://shopify/Product/16411675623749`. Vérifié : DRAFT, 12 médias, alts identiques à la fiche.
