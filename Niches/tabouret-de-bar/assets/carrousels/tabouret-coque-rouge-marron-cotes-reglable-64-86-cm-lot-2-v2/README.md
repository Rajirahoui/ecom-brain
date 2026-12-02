---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar réglable à coque enveloppante en forme de bol, effet cuir vieilli rouge-marron, surpiquée de côtes verticales, coussin d'assise, vérin, levier, repose-pieds en boucle rectangulaire et socle rond (51 cm) noirs, assise de 64 à 86 cm — lot de 2"
fournisseur: "Temu 606471190375406"
created: 2026-12-02
statut: carrousel prêt (2026-12-02), fait sur le PC
---

# Carrousel v2 — Tabouret de bar marron réglable, coque enveloppante, 64 à 86 cm

Nouveau produit N139 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` (`scratchpad/cfg_n139.py`, structure reprise du velours caramel, produit réécrit) ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D16, îlot à façade cannelée bleu ciel, plan épais en marbre blanc veiné de gris, meubles crème à petits boutons laiton, parquet de chêne miel. Le cognac et le noir ressortent.
- Pichet en céramique blanche avec des branches d'olivier, planche ronde en noyer vide.

**Références** (1200 px ramenées à 1000) :
- 1 : `galerie/05`, deux tabourets en cuisine (décor ignoré) ;
- 2 : `galerie/01` recadrée, de face sur fond blanc (schéma coté, chiffres ignorés) ;
- 3 : `galerie/01` recadrée, de profil ;
- 5 : `galerie/01`, cotes : 64-86, 86-108, coque 37, assise 34 x 40, coussin 7, dossier 33, socle 51 ;
- 6 : `galerie/05` recadrée sur le dossier (macro).

**Cas particuliers :**
- **Matière** non précisée par le fournisseur : « effet cuir vieilli » d'après les photos, à confirmer (fiche).
- **Couleurs** : la galerie montre sept couleurs, seule la variante « Rouge-marron » est en vente : références marron seulement.
- **Rotation** annoncée par le fournisseur : ni montrée ni écrite (règle de Raji).
- **Repose-pieds** en boucle rectangulaire devant la colonne, comme sur le schéma.
- **Pas de vue de dos** : image 9 = trois-quarts droite, image 10 = vérin, levier, repose-pieds et socle.
- **Hauteur réglable** : deux panneaux, Îlot (plan d'environ 90 cm, assise « 64 à 65 cm ») et Table haute (plan d'environ 105 cm, assise « 75 à 80 cm »), « Ce tabouret se règle de 64 à 86 cm : il convient aux deux. » Guide copié du velours caramel, constantes reprises sur `_travail/06-profil-brut.png` : socle x 354 à 889 (51 cm, 10,5 px/cm), assise cachée par la coque de profil, placée à 33 cm sous le haut de la coque (y = 430), sol y = 1182, colonne nue 560-840 et 930-1000, tranche 600-800. Repose-pieds supposé fixe.
- **Cotes :** « 86 à 108 cm » (hauteur totale) et « 64 à 86 cm » (assise), du fournisseur. `../_outils/cotes_v2.py trace _travail/03-cotes-base.png 03-cotes.png 1117 720 "v:86 à 108 cm:134:620:1090" "v:64 à 86 cm:392:760:880"`.
- **Avis** : aucun avis sur la fiche Temu. L'image 12 est une situation.
- **Marque** de l'annonce : jamais citée.

**Moteur :** Codex compte 2 le 02-12, synchro git en pause pendant la génération.

**Retouches :**
- Prises des images 1 (point entre les trous, encoches) et 12 (prise allemande) : une plaque française a été greffée avec `../_outils/prise_greffe.py --teinte`, boîtes 313,93,368,150 et 26,54,79,110, puis un flou de 0,8 (image 1) et de 1,2 (image 12). Avant : `_travail/*-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`). Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle aux photos du fournisseur :
- coque enveloppante en bol, effet cuir vieilli rouge-marron, côtes surpiquées à l'intérieur du dossier, coussin d'assise ;
- vérin, levier, repose-pieds en boucle rectangulaire et socle rond noirs ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.
