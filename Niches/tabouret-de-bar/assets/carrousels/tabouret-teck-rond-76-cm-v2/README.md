---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar en teck brut, assise ronde épaisse, sans dossier, quatre pieds ronds rustiques, deux barreaux à deux hauteurs, assise fixe à 76 cm — à l'unité"
fournisseur: "Temu 606452752207338"
created: 2026-11-24
statut: sur la fiche en brouillon (2026-11-24), fait sur le PC
---

# Carrousel v2 — Tabouret de bar en bois de teck, assise ronde, 76 cm

Nouveau produit N28 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D14 « Noir mat et noyer ».
- Pichet en grès blanc avec branches d'olivier, planche en chêne clair vide.

**Références** :
- 1 : `galerie/09`, face sur fond blanc ;
- 2 : `galerie/04`, trois-quarts sur fond blanc (lignes de cotes ignorées) ;
- 3 : `galerie/02`, dessus de l'assise (grain et nœuds) ;
- 5 : `galerie/04`, cotes (76 cm, 37 x 37 cm) ;
- 6 : `galerie/02`, bois.
- `galerie/01`, `03`, `05` à `08` et `detail/` : images de synthèse ou montages avec texte, pieds et barreaux différents : pas utilisés.

**Cas particuliers :**
- **Sans dossier**, **pas de vue de dos** (presque identique de tous côtés) : image 9 = vue plongeante, image 10 = gros plan des pieds.
- **Hauteur fixe** : un seul panneau, Îlot de bar (plan de 100 à 105 cm), « Assise fixe à 76 cm : pour un plan de 100 à 105 cm. » Guide copié du N20.
- **Cotes :** 76 cm seulement. Les 37 cm au sol ne se lisent pas sur une base de trois-quarts.
- **Avis** : aucun avis sur la fiche Temu. L'image 12 est une situation.
- **Matière** : la fiche technique Temu parle de « panneaux de particules de bois massif » ; le prompt dit seulement « teck, grain naturel ». À vérifier à réception (fiche, `a_valider`).
- **Titre** changé le 24-11 : « Tabouret de bar en bois de teck, assise ronde, 76 cm — à l'unité » (avant : « en teck »). `tb_produits` refusait le titre, qui ne portait pas le mot de sa collection `tabouret-de-bar-bois` (règle de Raji du 15-11).

**Moteur :** Codex, le 24-11. Compte 1 pour les images 1 et 2 ; compte 2 ensuite (compte 1 à sa limite de 5 h à 18h35). Image 4 : délai dépassé, image reprise dans le dossier de Codex (déjà générée). Tout au premier essai.

**Retouches :**
- Prise de l'image 1 (allemande : broches en haut et en bas) : plaque française greffée (`../_outils/prise_greffe.py --teinte`, boîte 92,378,143,433). Avant : `_travail/01-ilot-deux-tabourets-avant-prise.png`. La prise de l'image 12 était déjà française.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`).

**Contrôle :** les 12 images ont été regardées. Produit fidèle :
- assise ronde épaisse en teck clair, grain et petits nœuds ;
- quatre pieds ronds rustiques légèrement évasés, deux barreaux à deux hauteurs ;
- aucune personne, aucune vue sur l'extérieur, prises françaises.

## Sur la boutique (2026-11-24)

- Produit créé **en brouillon** par `_Scripts/tb_produits.py` (via `scratchpad/creer_brouillons.py`, sans lecture de la vitrine) : `tabouret-de-bar-teck-assise-ronde-76-cm`, 12 images, `gid://shopify/Product/16411630698821`. Vérifié : DRAFT, 12 médias, alts identiques à la fiche.
