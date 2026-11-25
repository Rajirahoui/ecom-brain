---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar années 50 en similicuir noir : dossier rembourré (42 x 32 cm) sur un dos en noyer cintré et deux montants noirs, coussin rond épais (45 cm), quatre pieds fuselés en bois teinte noyer à embouts dorés, repose-pieds carré noir, assise fixe à 66 cm, hauteur totale 97 cm — lot de 2"
fournisseur: "Temu 605807953473466"
created: 2026-11-25
statut: sur la fiche en brouillon (2026-11-25), fait sur le PC
---

# Carrousel v2 — Tabouret de bar années 50 en similicuir noir, 66 cm

Nouveau produit N101 : la fiche existait dans le vault, pas sur la boutique. Même annonce pour trois coloris (N101 noir, N102 vert, N103 blanc), trois fiches. Configuration : `_travail/config.json` (commune : `scratchpad/cfg_n101_n103.py`) ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D16, îlot cannelé bleu ciel à plan en marbre blanc veiné, meubles crème à panneaux, parquet miel. Le noir, le noyer et le doré ressortent.
- Pichet en céramique blanche avec des tulipes blanches, planche ronde en noyer vide.

**Références** :
- 1 : `galerie/07`, deux noirs devant un îlot, l'un de face, l'autre de dos ;
- 2 : `galerie/11`, quatre noirs devant un îlot ;
- 3 : `galerie/06` recadrée, de face et de profil (cotes ignorées) ;
- 4 : case « Back » de `galerie/13` (version blanche), forme du dos seulement ;
- 5 : `galerie/06`, cotes : 97 cm, 66 cm, dossier 42 x 32, assise 45, coussin 6, 45 x 45 au sol ;
- 6 : `galerie/07` recadrée, dossier et assise de près (macro).

**Cas particuliers :**
- **Similicuir** « crazy horse » du fournisseur : la fiche dit similicuir.
- **Pivot** éventuel : jamais montré ni décrit (règle de Raji).
- **Vraie vue de dos** : image 9 = dos, image 10 = gros plan du dos.
- **Hauteur fixe** : un panneau Îlot (plan de 90 à 95 cm, fiche) avec la phrase « Assise fixe à 66 cm : pour un plan de 90 à 95 cm. »
  - Script repris du N85 (garniture foncée, pieds bois), `_travail/guide_hauteurs.py`. Graines entre les pieds, au-dessus et au-dessous du repose-pieds. Sol y = 1121, assise y = 393, seuil 14.
- **Cotes :** 97 cm (hauteur totale) et 66 cm (assise), du fournisseur.
- **Avis** : carte sur l'image 12. Les avis du noir sont en espagnol (« fáciles de montar y bastante comodos ») et en allemand : pas d'avis en français sur ce coloris. La carte reprend l'avis en français du coloris VERT, même modèle et même annonce (Christian Bejani, 30-09-2026, 5 étoiles) : « Très bon produit, solide, facile à monter, très confortable. Merci et bravo. » Mots inchangés ; seule la majuscule de « Merci » a été ajoutée.
- **Marque** de l'annonce : jamais citée.

**Moteur :** Codex compte 1, le soir du 25-11. Images 6, 8 et 11 récupérées dans `generated_images` (Codex bloqué après la génération).

**Retouches :**
- Prise de l'image 1 (point central, marques en haut et en bas) : une plaque française a été greffée avec `../_outils/prise_greffe.py --teinte`, boîte 1089,186,1149,246, puis un flou de 0,8. Avant : `_travail/01-ilot-deux-tabourets-avant-prise.png`.
- Prise du fond de l'image 12 (point central, marques sur les côtés) : même greffe, boîte 1133,268,1187,320, puis un flou de 0,8. Avant : `_travail/12-fond-avis-avant-prise.png`. Carte : `_travail/carte_avis.py`, y = 6, sur les meubles hauts.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`). Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle aux photos du fournisseur :
- dossier rembourré en similicuir noir sur un dos en noyer cintré, deux montants plats noirs ;
- coussin rond épais en similicuir noir, petit cadre en bois sous l'assise ;
- quatre pieds fuselés teinte noyer à embouts dorés, repose-pieds carré noir ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.

## Sur la boutique (2026-11-25)

- Produit créé **en brouillon** par `_Scripts/tb_produits.py` (via `scratchpad/creer_brouillons.py`, sans lecture de la vitrine) : `tabouret-de-bar-noir-similicuir-noyer-66-cm-lot-de-2`, 12 images, `gid://shopify/Product/16417579336005`. Vérifié : DRAFT, 12 médias, alts identiques à la fiche.
