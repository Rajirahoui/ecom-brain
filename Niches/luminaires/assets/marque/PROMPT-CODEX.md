# Brief Codex — Estrora : le mot-symbole, fichier logo

> Marque Estrora, niche luminaires, marché France. Boutique `sduiz1-1g.myshopify.com`.

Tu travailles dans le vault `/Users/redle/Desktop/Ecom Brain`.

## CE QUI MANQUE, ET POURQUOI

La boutique n'a **aucun fichier logo**. L'en-tête du thème écrit le mot en texte :

```
sections/estrora-entete.liquid  ->  <a class="estrora-entete__logo">ESTRORA</a>
assets/estrora.css:422          ->  font-family:var(--e-serif); font-size:19px; letter-spacing:.24em; color:var(--e-texte)
assets/estrora.css:2            ->  --e-serif:Marcellus,Georgia,serif ; --e-texte:#241F19
```

La page de paiement, elle, réclame une **image**. Sans fichier, elle affiche le nom de la boutique en police système : ce n'est pas la marque.

## OBJECTIF

Produire deux PNG dans `Niches/luminaires/assets/marque/` :

| fichier | fond | usage |
|---|---|---|
| `estrora-logo-blanc.png` | blanc pur `#FFFFFF`, opaque | page de paiement, e-mails, partenaires |
| `estrora-logo-transparent.png` | transparent | fonds crème du thème |

Largeur **2000 px**, hauteur proportionnelle. Le mot doit occuper la largeur utile, avec une marge latérale d'environ 8 % de la largeur totale et la même respiration en haut et en bas.

## LA MÉTHODE — c'est un rendu, pas un dessin

**N'utilise aucun modèle d'image.** Un générateur redessine les lettres : empattements qui bougent, `R` différents entre eux, interlettrage irrégulier. Un logo se rend depuis sa police.

Écris un script Python qui charge la police et compose le texte :

- police **Marcellus Regular**, la même que le thème. Fichier officiel, licence OFL :
  `https://github.com/google/fonts/raw/main/ofl/marcellus/Marcellus-Regular.ttf`
  Range-le dans `Niches/luminaires/assets/marque/Marcellus-Regular.ttf`, il sert de source vérifiable.
- texte exact : `ESTRORA`, en capitales ;
- couleur exacte : `#241F19` ;
- **interlettrage `0.24em`**, soit `0,24 × la taille de police` en pixels, ajouté entre chaque lettre et **jamais après la dernière** — sinon le mot paraît décentré vers la gauche ;
- pas de faux gras, pas d'ombre, pas de contour, pas de dégradé, aucun symbole ni trait ajouté.

Le script se range dans `_Scripts/` ou dans ce dossier, versionné : on doit pouvoir refaire le fichier plus tard sans reposer la question.

## CONTRAINTES NON NÉGOCIABLES

- Le mot est `ESTRORA`, sans accent, sans point, sans baseline, sans slogan.
- Aucun élément graphique en plus : pas de monogramme, pas d'ampoule, pas de cadre.
- Le fond blanc est **blanc pur** `#FFFFFF`, pas cassé, pas crème.
- Le rendu doit être net : pas de flou, pas de crénelage visible à 100 %.

## QC

```
sips -g pixelWidth -g pixelHeight Niches/luminaires/assets/marque/estrora-logo-blanc.png
sips -g pixelWidth -g pixelHeight Niches/luminaires/assets/marque/estrora-logo-transparent.png
```

- [ ] deux PNG de 2000 px de large
- [ ] `estrora-logo-blanc.png` a un fond opaque `#FFFFFF`, `estrora-logo-transparent.png` a un canal alpha
- [ ] lettres identiques à l'en-tête du site : Marcellus, `#241F19`, interlettrage `0.24em`
- [ ] mot centré, marges égales à gauche et à droite
- [ ] le script de rendu est versionné, et le relancer redonne le même fichier

Écris `README.md` dans le dossier, sur le modèle de `Niches/luminaires/assets/carrousels/macaron-ampoule-v1/`. **Ne touche pas à Shopify** — le téléversement se fait ensuite par script.
