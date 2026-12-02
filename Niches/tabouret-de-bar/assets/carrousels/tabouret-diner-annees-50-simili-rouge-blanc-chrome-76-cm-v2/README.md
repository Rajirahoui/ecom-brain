---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar style diner années 50 : dossier rembourré en similicuir rouge à large bande blanche, assise carrée rouge à passepoil blanc, structure en tube d'acier chromé, deux traverses repose-pieds (avant et arrière), assise fixe à 76 cm, hauteur totale 110 cm — à l'unité"
fournisseur: "Temu 603710180719865"
created: 2026-12-02
statut: carrousel prêt (2026-12-02), fait sur le PC
---

# Carrousel v2 — Tabouret de bar rouge années 50, style diner, 76 cm

Nouveau produit N128 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` (`scratchpad/cfg_n128.py`, repose-pieds corrigé ensuite dans la config) ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D7, sol en carreaux de ciment noir, blanc et gris, table haute en chêne sur pieds noirs, crédence en carreaux ciment gris et blancs, étagère en chêne avec des plantes. Le rouge et le chrome ressortent.
- Pichet en céramique blanche avec des tulipes blanches, planche ronde en chêne clair vide.

**Références** (2000 px ramenées à 1000) :
- 1 : `galerie/01`, trois-quarts avant ;
- 2 : `galerie/02`, trois-quarts ;
- 3 : `galerie/03`, profil ;
- 4 : `galerie/05`, trois-quarts arrière (vrai dos) ;
- 5 : `galerie/04`, cotes : 110, dossier 40 x 33, assise 38 x 35, 76, repose-pieds 43 cm sous l'assise ;
- 6 : `galerie/01` recadrée, dossier de près (macro).

**Cas particuliers :**
- **Variante Temu « Pourriture »** : traduction de l'allemand « Rot » (rouge). Photos rouge et blanc.
- **Repose-pieds** : deux traverses chromées, une entre les pieds avant, une entre les pieds arrière ; aucune barre sur les côtés (photos du fournisseur). La première image 6 montrait une barre latérale : refaite avec « seen end-on … NO bar along the side ». Ancienne version : `_travail/_v1-06/`.
- **Vraie vue de dos** (d'après `galerie/05`) : image 9 = dos, image 10 = gros plan du dos. Dos du dossier rouge uni, sans bande.
- **Hauteur fixe** : un panneau Îlot de bar (plan de 100 à 105 cm, fiche) avec la phrase « Assise fixe à 76 cm : pour un plan de 100 à 105 cm. » Script repris du N20, `_travail/guide_hauteurs.py`. Sol y = 1196, assise y = 397, seuil 14, graines 627,975 et 627,560.
- **Cotes :** 110 cm (hauteur totale) et 76 cm (assise), du fournisseur. `../_outils/cotes_v2.py trace _travail/03-cotes-base.png 03-cotes.png 1113 790 "v:110 cm:142:640:1010" "v:76 cm:442:750:880"`.
- **Avis** : quatre 5 étoiles, un seul texte, en allemand : pas de carte (règle du N92). L'image 12 est une situation.
- **Marque** de l'annonce : jamais citée.

**Moteur :** Codex compte 2 le 02-12, synchro git en pause pendant la génération.

**Retouches :**
- Prise de l'image 1 (prise allemande) : une plaque française a été greffée avec `../_outils/prise_greffe.py --teinte`, boîte 41,148,120,221, puis un flou de 0,8. Avant : `_travail/01-table-haute-deux-tabourets-avant-prise.png`. Prise de l'image 12 : déjà française.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`). Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle aux photos du fournisseur :
- dossier rectangulaire aux angles arrondis, rouge à large bande blanche verticale devant, rouge uni derrière ;
- assise carrée rouge à passepoil blanc, structure en tube chromé, pieds arrière cintrés ;
- deux traverses repose-pieds, avant et arrière ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.
