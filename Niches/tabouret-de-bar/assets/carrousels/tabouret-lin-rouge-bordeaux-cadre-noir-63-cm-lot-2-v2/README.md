---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar en tissu bordeaux (effet lin selon la fiche, chiné mat sur les photos) : coque ronde enveloppante (dossier 26 cm), assise ronde épaisse 43 x 42,5 cm à passepoil, fin anneau noir sous l'assise, quatre pieds plats noirs jusqu'à un anneau au sol de 43 cm, repose-pieds en arc entre les pieds avant à 24 cm, assise fixe à 63,5 cm, hauteur totale 88,5 cm — lot de 2"
fournisseur: "Temu 605617716571489"
created: 2026-12-06
statut: carrousel prêt (2026-12-06), fait sur le PC
---

# Carrousel v2 — Tabouret de bar rouge bordeaux en lin, 63,5 cm

Nouveau produit N170 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` (`scratchpad 888034603823/cfg_n170.py`, structure reprise du N120 (tissu terracotta, assise ronde, pieds noirs, hauteur fixe), produit réécrit) ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D16, îlot bleu ciel cannelé à plan en marbre blanc, meubles crème à boutons dorés, parquet de chêne. Le bordeaux et le noir ressortent.
- Pichet en céramique blanche avec des tulipes blanches, planche ronde en chêne clair vide.

**Références** :
Le fournisseur ne montre le tabouret qu'en situation : références recadrées sur le tabouret, jamais le décor.
- 1 : `galerie/01` (590,255,945,835), trois-quarts ;
- 2 : `galerie/02` (95,245,400,790), de face ;
- 3 : `galerie/01` (115,295,470,905), de profil ;
- 4 : `galerie/02` (535,285,865,850), dos de trois-quarts ;
- 5 : `galerie/05`, schéma coté ;
- 6 : `galerie/08` (30,130,450,470), le tissu (macro).

**Cas particuliers :**
- **Vraie vue de dos** (photo en situation) : image 9 = dos ; image 10 = gros plan du dos.
- **Repose-pieds** : un arc entre les deux pieds avant sur les photos et le schéma ; la fiche dit « anneau noir à 24 cm du sol » (texte laissé tel quel, à revoir avec Raji).
- **Hauteur** : Un panneau, îlot (plan de 88 à 93 cm, fiche), avec la phrase « Assise fixe à 63,5 cm : pour un plan de 88 à 93 cm. » Script repris du N120 ; sol y = 1138 et assise y = 381 sur `_travail/06-profil-brut.png` (échelle sur la hauteur totale de 88,5 cm), une graine entre les deux pieds ; l'anneau au sol, vu un peu de haut, redessiné en barre plate de 2,5 cm.
- **Cotes :** du fournisseur. `../_outils/cotes_v2.py trace _travail/03-cotes-base.png 03-cotes.png 1091 590 "v:88,5 cm:184:520:1010" "v:63,5 cm:445:700:860"`.
- **Avis** : aucun avis sur l'annonce. L'image 12 est une situation.
- **Marque** de l'annonce : jamais citée.

**Moteur :** Codex compte 1, le 06-12 (11 images du premier coup), synchro git en pause pendant la génération, bac à sable Windows « unelevated » (plus de fenêtre d'autorisation).

**Retouches :**
- Prise de l'image 12 (prise allemande à quatre trous) : plaque française greffée (`../_outils/prise_greffe.py --teinte`, plaque source 109,384,167,446 ; boîte 50,83,102,140), puis un flou de 0,8. Avant : `_travail/12-situation-avant-prise.png`. Prise de l'image 1 bonne d'origine.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`). Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle aux photos du fournisseur :
- tissu bordeaux mat à fin relief chiné, coque ronde lisse qui descend vers l'avant sur les côtés, assise ronde épaisse à passepoil ;
- fin anneau noir sous l'assise, quatre pieds plats noirs droits, anneau noir au sol, repose-pieds en arc entre les pieds avant ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.
