# Mot-symbole — Estrora

Fichiers logo de la marque Estrora, rendus depuis la police canonique du thème. Aucun modèle d’image n’a été utilisé.

## Statut

**Produits et contrôlés le 2026-09-16. Prêts pour l’intégration.**

| Fichier | Fond | Usage |
|---|---|---|
| `estrora-logo-blanc.png` | blanc pur `#FFFFFF`, opaque | page de paiement, e-mails, partenaires |
| `estrora-logo-transparent.png` | transparent | fonds crème du thème |

Les deux fichiers mesurent `2000 × 399 px`.

## Source et verrous

- texte exact : `ESTRORA` ;
- police : **Marcellus Regular**, fichier officiel Google Fonts sous licence OFL ;
- source : `https://github.com/google/fonts/raw/main/ofl/marcellus/Marcellus-Regular.ttf` ;
- fichier archivé : `Marcellus-Regular.ttf` ;
- SHA-256 de la police : `1cf0cd10b17d35e852729962cc1ffaffed94514895972458345e2df34abb2f81` ;
- couleur : `#241F19`, identique à `--e-texte` dans `Niches/luminaires/theme/assets/estrora.css` ;
- interlettrage : `0.24em`, ajouté uniquement entre les lettres ;
- graisse : Regular, sans faux gras ;
- aucun symbole, slogan, trait, contour, ombre ou dégradé.

Le fichier historique `estrora-mot-symbole.png` est conservé intact ; ces deux sorties répondent au format 2000 px demandé pour les usages de marque.

## Reproduction

Le script versionné `render_estrora_logo.py` réalise tout le rendu :

```bash
python3 Niches/luminaires/assets/marque/render_estrora_logo.py
```

Il nécessite Pillow. Le rendu est effectué à 4× puis réduit avec Lanczos. Le masque alpha est rééchantillonné séparément et recoloré ensuite, afin de garder `#241F19` jusque dans les pixels de bord. La taille de police maximale compatible avec les marges est calculée depuis la boîte alpha réellement rendue, puis le mot est centré sur cette boîte.

## QC final

- [x] deux PNG de 2000 px de large ;
- [x] hauteur proportionnelle identique : 399 px ;
- [x] `estrora-logo-blanc.png` est un PNG RGB sans alpha, bord et fond `#FFFFFF` ;
- [x] `estrora-logo-transparent.png` est un PNG RGBA avec un canal alpha de 0 à 255 ;
- [x] police identifiée par Pillow comme `Marcellus / Regular` ;
- [x] couleur d’encre `#241F19` ;
- [x] interlettrage `0.24em`, sans espace après le dernier `A` ;
- [x] marges visibles gauche/droite : 159 / 159 px, soit 7,95 % par côté ;
- [x] marges visibles haut/bas : 87 / 88 px ;
- [x] aucun crénelage visible à 100 % après inspection ;
- [x] régénération déterministe vérifiée par comparaison SHA-256.

Empreintes des sorties :

```text
25bae3802495e999ddcda1e92c3a45b6092daf6cc383c76319ac6af0a2f8f7fd  estrora-logo-blanc.png
7c92250443e8a828b27f82f1a17e9c6baf28f2c5de713e981d4088c546f85e59  estrora-logo-transparent.png
```

## Intégration

Livrable local uniquement. Aucune écriture Shopify n’a été effectuée.
