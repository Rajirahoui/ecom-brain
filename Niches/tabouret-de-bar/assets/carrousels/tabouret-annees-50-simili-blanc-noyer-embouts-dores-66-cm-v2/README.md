---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar années 50 en similicuir blanc cassé : dossier rembourré (42 x 32 cm) sur un dos en noyer cintré et deux montants noirs, coussin rond épais (45 cm), quatre pieds fuselés en bois teinte noyer à embouts dorés, repose-pieds carré noir, assise fixe à 66 cm, hauteur totale 97 cm — lot de 2"
fournisseur: "Temu 605807953473466"
created: 2026-11-25
statut: sur la fiche en brouillon (2026-11-25), fait sur le PC
---

# Carrousel v2 — Tabouret de bar années 50 en similicuir blanc cassé, 66 cm

Nouveau produit N103 : la fiche existait dans le vault, pas sur la boutique. Même annonce pour trois coloris (N101 noir, N102 vert, N103 blanc), trois fiches. Configuration : `_travail/config.json` (commune : `scratchpad/cfg_n101_n103.py`) ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D19, mur de briques rouges, meubles bas bleu nuit, plan en chêne massif, sol en pierre grise claire. Le blanc cassé, le noyer et le doré ressortent.
- Pichet en céramique blanche avec des branches d'olivier, planche ronde en chêne clair vide.

**Références** :
- 1 : `galerie/09`, deux blancs devant un îlot, l'un de face, l'autre de dos ;
- 2 : `galerie/12`, quatre blancs autour d'une table haute ;
- 3 : `galerie/13` recadrée, le tabouret sur fond blanc sous quatre angles (légendes ignorées) ;
- 4 : case « Back » de `galerie/13`, vue de dos ;
- 5 : `galerie/06`, cotes : 97 cm, 66 cm, dossier 42 x 32, assise 45, coussin 6, 45 x 45 au sol ;
- 6 : `galerie/09` recadrée, dossier et assise de près (macro).

**Cas particuliers :**
- **Similicuir** « crazy horse » du fournisseur : la fiche dit similicuir.
- **Pivot** éventuel : jamais montré ni décrit (règle de Raji).
- **Vraie vue de dos** : image 9 = dos, image 10 = gros plan du dos.
- **Hauteur fixe** : un panneau Îlot (plan de 90 à 95 cm, fiche) avec la phrase « Assise fixe à 66 cm : pour un plan de 90 à 95 cm. »
  - Script repris du N84 (garniture claire, pieds bois), `_travail/guide_hauteurs.py`. Graines entre les pieds, au-dessus et au-dessous du repose-pieds. Sol y = 1170, assise y = 347, seuil 10.
- **Cotes :** 97 cm (hauteur totale) et 66 cm (assise), du fournisseur.
- **Avis** : carte sur l'image 12. Le blanc n'a qu'une note sans texte (la***rd, 5 étoiles). La carte reprend l'avis en français du coloris VERT, même modèle et même annonce (Christian Bejani, 30-09-2026, 5 étoiles) : « Très bon produit, solide, facile à monter, très confortable. Merci et bravo. » Mots inchangés ; seule la majuscule de « Merci » a été ajoutée.
- **Marque** de l'annonce : jamais citée.

**Moteur :** Codex compte 1, le soir du 25-11, tout au premier essai (environ 2 minutes par image).

**Retouches :**
- Prise de l'image 1 (prise allemande à clips) : une plaque française a été greffée avec `../_outils/prise_greffe.py --teinte`, boîte 1083,134,1145,196, puis un flou de 0,8. Avant : `_travail/01-ilot-deux-tabourets-avant-prise.png`.
- Prise du fond de l'image 12 (même défaut) : même greffe, boîte 1129,150,1186,207, puis un flou de 0,8. Avant : `_travail/12-fond-avis-avant-prise.png`. Carte : `_travail/carte_avis.py`, y = 6, sur le mur de briques.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`). Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle aux photos du fournisseur :
- dossier rembourré en similicuir blanc cassé sur un dos en noyer cintré, deux montants plats noirs ;
- coussin rond épais en similicuir blanc cassé, petit cadre en bois sous l'assise ;
- quatre pieds fuselés teinte noyer à embouts dorés, repose-pieds carré noir ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.

## Sur la boutique (2026-11-25)

- Produit créé **en brouillon** par `_Scripts/tb_produits.py` (via `scratchpad/creer_brouillons.py`, sans lecture de la vitrine) : `tabouret-de-bar-blanc-similicuir-noyer-66-cm-lot-de-2`, 12 images, `gid://shopify/Product/16417618788677`. Vérifié : DRAFT, 12 médias, alts identiques à la fiche.
