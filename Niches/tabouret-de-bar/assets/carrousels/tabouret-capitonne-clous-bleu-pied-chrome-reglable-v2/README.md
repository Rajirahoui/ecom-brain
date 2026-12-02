---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar réglable en velours bleu roi, dossier à oreilles capitonné à boutons et bordé de clous argentés, vérin, repose-pieds en T et socle rond chromés, assise de 63 à 84 cm, hauteur totale 95 à 116 cm — lot de 2"
fournisseur: "Temu 603490046850420"
created: 2026-12-02
statut: carrousel prêt (2026-12-02), fait sur le PC
---

# Carrousel v2 — Tabouret de bar bleu capitonné à clous, pied chromé, réglable

Nouveau produit N116 : la fiche existait dans le vault, pas sur la boutique. Configuration : `_travail/config.json` (`scratchpad/cfg_n116.py` / `cfg_n117.py`) ; prompts : `../_outils/carrousel_v2.py`.

**Décor :** D3, îlot en chêne miel cannelé à plan en quartz blanc, mur en enduit beige chaud, planches à découper contre le mur, parquet de chêne. Le bleu et le chrome ressortent.
- Pichet en céramique blanche avec des branches d'eucalyptus, planche ronde en noyer vide.

**Références** :
- 1 : `galerie/07`, trois-quarts sur fond blanc ;
- 2 : `galerie/01`, de face ;
- 3 : `galerie/02`, de profil ;
- 4 : `galerie/04`, de dos (vrai dos) ;
- 5 : `galerie/05`, cotes : 95 à 116 cm, 63 à 84 cm, assise 46 x 43,5, socle 45 cm ;
- 6 : `galerie/01` recadrée sur le dossier capitonné (macro).

**Cas particuliers :**
- **Pivot** : jamais montré ni décrit (règle de Raji).
- **Vraie vue de dos** : image 9 = dos, image 10 = gros plan du dos.
- **Hauteur réglable** : deux panneaux, Îlot (plan d'environ 90 cm, « 63 à 65 cm ») et Table haute (plan d'environ 105 cm, « 75 à 80 cm »), phrase « Ce tabouret se règle de 63 à 84 cm : il convient aux deux. » Script repris du N77 (réglable, socle chromé), `_travail/guide_hauteurs.py`, constantes reprises sur le profil : Sol y = 1180, assise y = 458, socle x 380 à 865 (10,78 px/cm), colonne nue 690-805 et 920-1030, repose-pieds en T 815-905. Le repose-pieds est sur le fourreau : la colonne est raccourcie ou rallongée au-dessus de lui.
- **Cotes :** « 95 à 116 cm » (hauteur totale), « 63 à 84 cm » (assise) et « 45 cm » (socle), du fournisseur. `../_outils/cotes_v2.py trace _travail/03-cotes-base.png 03-cotes.png 1100 720 "v:95 à 116 cm:158:585:1010" "v:63 à 84 cm:495:760:880" "h:45 cm:304:708:1165"`.
- **Avis** : pas de carte d'avis. L'image 12 est une situation.
- **Marque** de l'annonce : jamais citée.

**Moteur :** Codex compte 1, le 02-12, avec la synchro git en pause pendant la génération (`scratchpad/gen.sh`).

**Retouches :**
- Prise de l'image 1 (point entre les trous) : une plaque française a été greffée avec `../_outils/prise_greffe.py --teinte`, boîte 46,146,109,210, puis un flou de 0,8. Avant : `_travail/01-ilot-deux-tabourets-avant-prise.png`.
- Prise de l'image 12 (prise allemande à clips) : même greffe, boîte 123,60,178,116, puis un flou de 0,8. Avant : `_travail/12-situation-avant-prise.png`.
- Marges des images 6, 8, 9 et 11 ramenées à 80 % (`_travail/marges.py`). Versions brutes : `_travail/*-brut.png`.

**Contrôle :** les 12 images ont été regardées. Le produit est fidèle aux photos du fournisseur :
- velours bleu roi, dossier à oreilles capitonné à boutons en losanges, rangée de clous argentés sur le dossier et autour de l'assise, dos lisse ;
- vérin, levier, repose-pieds en T et socle rond chromés ;
- aucune étiquette, aucune personne, aucune vue sur l'extérieur, prises françaises.
