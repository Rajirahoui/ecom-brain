---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar en tissu effet daim marron : dossier incurvé surpiqué (canaux verticaux qui se rejoignent en pointes au milieu), dos lisse, assise épaisse à passepoil, quatre pieds ronds noirs à embouts dorés, cadre repose-pieds noir, assise fixe à 68,5 cm, hauteur totale 100 cm — lot de 2"
fournisseur: "Temu 603524675035153"
created: 2026-12-02
statut: carrousel prêt (2026-12-02), fait sur le PC
---

# Carrousel v2 — Tabouret de bar en tissu effet daim marron, dossier surpiqué, embouts dorés, 68,5 cm

Nouveau produit N152 : la fiche existait dans le vault, pas sur la boutique. Même annonce que le N153 (noir). Même modèle que le blanc à pieds chromés (`tabouret-simili-blanc-pieds-chromes-68-cm`) : configuration reprise, matière et pieds changés (`scratchpad/cfg_n152_153.py marron`) ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D11, îlot blanc mat minimal à plan blanc, mur blanc, parquet de chêne clair, lumière latérale nette. Le marron et les embouts dorés ressortent.
- Pichet en céramique blanche avec des branches d'olivier, planche ronde en noyer vide.

**Références :**
- 1 : `galerie/17` recadrée, le marron (cotes ignorées) ;
- 2 : `galerie/15`, deux marron dans une pièce ;
- 3 : `detail/30`, le même modèle en noir de trois-quarts (forme seulement) ;
- 4 : `detail/32`, le noir de dos (forme du dos) ;
- 5 : `galerie/17`, cotes : 100, 68,5, assise 42 x 40 x 6, dossier 34, repose-pieds 24,3, 42 x 45 ;
- 6 : `galerie/19`, dossier de près (macro).

**Cas particuliers :**
- **Renfort croisé** annoncé, visible seulement sous l'assise : pas montré.
- **Vraie vue de dos** : image 9 = dos, image 10 = gros plan du dos.
- **Hauteur fixe** : un panneau Îlot (plan de 95 à 100 cm, fiche) avec la phrase « Assise fixe à 68,5 cm : pour un plan de 95 à 100 cm. » Script repris du blanc à pieds chromés, `_travail/guide_hauteurs.py`. Sol y = 1180, assise y = 400, seuil 14, graines 626,650, 626,800, 626,1000 et 626,1150.
- **Cotes :** 100 cm (hauteur totale) et 68,5 cm (assise), du fournisseur. `../_outils/cotes_v2.py trace _travail/03-cotes-base.png 03-cotes.png 1137 820 "v:100 cm:110:600:1010" "v:68,5 cm:432:790:880"`.
- **Avis** : un seul avis sur l'annonce, sans texte. L'image 12 est une situation.
- **Marque** de l'annonce : jamais citée.

**Moteur :** Codex compte 2 le 02-12, synchro git en pause pendant la génération.

**Retouches :**
- Prise de l'image 12 : une plaque française a été greffée avec `../_outils/prise_greffe.py --teinte` (plaque source 109,384,165,444 ; la prise d'origine avait une broche en trop entre les trous), boîte 1114,51,1184,121, puis un flou de 0,8. Avant : `_travail/12-situation-avant-prise.png`. La prise de l'image 1 est déjà française : laissée telle quelle.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`), puis gris clairs neutralisés (`scratchpad/neutre.py`). Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle aux photos du fournisseur :
- dossier incurvé en tissu effet daim marron, surpiqué de canaux verticaux qui se rejoignent en pointes au milieu, dos lisse ;
- assise épaisse à passepoil ;
- quatre pieds ronds noirs à embouts dorés, cadre repose-pieds noir ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.
