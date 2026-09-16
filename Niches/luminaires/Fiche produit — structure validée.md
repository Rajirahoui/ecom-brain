---
type: reference
niche: luminaires
cerveau: TECHNIQUE
etape: 6
store: sduiz1-1g.myshopify.com
theme: 207213265226 (publié le 2026-09-09)
gabarit: templates/product.json
valide_par: Raji
valide_le: 2026-09-09
tags: [shopify, horizon, fiche-produit, estrora, structure]
---

# Fiche produit Estrora — structure validée

> Validée par Raji le **2026-09-09** sur `applique-murale-en-verre`, avec la consigne :
> *« cette fiche prod là est bien, je veux maintenant que tu gardes cette structure — pour toutes les fiches prod. »*
>
> Ce fichier est la **référence d'acceptation**. La méthode de portage vit dans
> `Niches/luminaires/Plan — Fiche produit Shopify (Horizon).md` ; le persona et les
> angles dans [[BRIEF NICHE]]. Ici : ce qui est en place, et ce qu'il faut fournir
> pour qu'un nouveau produit atteigne la même fiche.

## La structure ne se duplique pas — elle est déjà partagée

Les 7 produits rendent **le même `templates/product.json`**. Il n'y a donc rien à
recopier d'un produit à l'autre : ajouter un produit lui donne la structure
automatiquement. Ce qui change d'un produit à l'autre, ce sont **les métachamps**.
Une section sans sa donnée ne s'affiche pas — elle ne se remplit jamais au jugé.

Copie de contrôle du gabarit : `Niches/luminaires/theme/product.json`.

## Ordre des sections

| # | Clé | Bloc | Ce qu'elle rend |
|---|---|---|---|
| 1 | `main` | `sections/estrora-fiche` | Galerie à gauche, buybox à droite. Contient la note étoilée, le titre, le prix, les 4 puces bénéfice, le bundle, le bouton et les logos de paiement. |
| 2 | `e_reassurance` | `estrora-reassurance` | Bande défilante à 4 icônes. |
| 3 | `e_temoignages` | `estrora-temoignages` | « Ce qu'en disent les acheteurs » — carrousel de 3 avis. |
| 4 | `e_rendu` | `estrora-rendu` | « Le rendu, chez vous » — grille éditoriale de 6 scènes. |
| 5 | `e_mesures` | `estrora-mesures` | « Combien de place elle prend » — schéma coté. |
| 6 | `e_specs` | `estrora-specs` | « L'installation » — 3 étapes numérotées. |
| 7 | `e_installation` | `estrora-installation` | Les 3 mêmes étapes en images. |

Puis le pied de page. **Rien après** — retiré le 2026-09-09 sur demande de Raji :
`e_jamais`, `e_engagements`, `e_faq`, `e_avis`, `product_recommendations`.
Conséquences assumées et dites : plus de FAQ indexable, et plus aucun lien d'une
fiche vers les autres hormis le menu et le pied.

## Contrat de métachamps — ce qu'il faut fournir par produit

| Métachamp | Type | Alimente | Si absent |
|---|---|---|---|
| `custom.avis_note` | `number_decimal` | Étoiles au-dessus du titre | Ligne masquée |
| `custom.avis_nombre` | `number_integer` | « N avis vérifiés » | Ligne masquée |
| `custom.avis_liste` | `json` — `[{texte, pays, date}]` | Carrousel de témoignages | Section masquée |
| `custom.avis_source` | `text` | Origine des avis | Non affiché (paragraphe retiré du bloc le 2026-09-09) |
| `custom.photos_design` | `list.file_reference` | « Le rendu, chez vous » | **Repli** : les mises en situation du carrousel |
| `custom.photos_installation` | `list.file_reference` | Images de pose | Section masquée |

La section mesures n'a pas de métachamp : elle choisit seule, dans le carrousel
produit, l'image dont le texte alternatif contient `dimension`, `longueurs`,
`tailles` ou `formats`. Un sélecteur d'image manuel existe dans le bloc si
l'automatisme se trompe.

## Amener un nouveau produit à parité

1. Créer le produit et son carrousel. Un texte alternatif juste sur **l'image cotée** suffit à faire apparaître la section mesures.
2. Téléverser les scènes retenues dans les fichiers Shopify, puis renseigner `custom.photos_design`. Sans ça la section tourne sur le carrousel — acceptable, mais moins tenu.
3. Téléverser les 3 étapes de pose, puis `custom.photos_installation`.
4. Relever les avis à la source, puis `avis_note`, `avis_nombre`, `avis_liste`.
5. Vérifier le rendu réel, pas le gabarit.

## Vérification

```bash
for h in <handles>; do
  curl -sSL "https://estrora.com/products/$h" | python3 -c "
import sys; s=sys.stdin.read()
print([m for m in ['estrora-note\"','estrora-temo\"','estrora-rendu\"','estrora-mes\"','estrora-inst\"'] if m in s])"
done
```

État au 2026-09-09 : `applique-murale-en-verre` a les 5 sections ; les 6 autres ont
rendu et mesures seulement.

## Décisions figées le 2026-09-09

- **Titres de section** : un seul corps, jeton `--e-h2` — 32 px, 24 px sous 620 px.
- **Étoiles** : jeton `--e-etoile` en `#F2B01E`. Deux couches superposées, celle du dessus rognée à la largeur de la note, pour une demi-étoile exacte.
- **Mobile** : images de section arrondies à 16 px avec marge latérale, modèle relevé au CDP sur universabatjour.com (350 px de large dans 390, rayon porté par le parent).
- **Logos de paiement** : liste fixée dans le réglage `paie_types` de la section fiche. Vider le champ fait retomber sur `shop.enabled_payment_types`.

## Points ouverts, non résolus par cette structure

- Les 7 produits sont à **0,00 €**. Le bundle affiche « 0,00 € l'unité ».
- **Shopify Payments n'est pas activé** : seul PayPal est encaissable, alors que six logos sont affichés.
- La fiche annonce **« Verre soufflé & aluminium »** ; la fiche fournisseur dit `Type d'ombre : Acrylique`, et deux acheteurs se contredisent sur la matière. À trancher avant de vendre.
- Les avis affichés viennent de la fiche fournisseur, et la ligne d'origine a été retirée à la demande de Raji. Exposition Omnibus connue et acceptée.
