---
type: carrousel
niche: "Tabouret de bar"
produit: "Tabouret de bar à coussins, tissu vert sapin, réglable, lot de 2"
fournisseur: "Temu 601101558970824"
created: 2026-11-12
statut: brouillon (non branché sur Shopify)
---

# Carrousel — tabouret de bar à coussins, tissu vert sapin, v1

Même schéma que les carrousels retenus, avec les règles de Raji du 2026-11-12 :
- slide 2 : tabourets **de dos face à l'îlot, vus de trois-quarts arrière** ;
- **pas de slide pivot** ;
- **même avis que le premier carrousel**, avec la ligne de provenance.

Tout a été fait avec Codex en ligne de commande. Prompts : `PROMPTS.md`.

**Sources :**
- **Produit** : `Niches/tabouret-de-bar/refs/temu-601101558970824/` (20 photos, 4 variantes, 1 vidéo). Coloris : vert (« Green », 89,40 € le lot de 2 au relevé). Vues : `galerie/05.jpg` ; cotes : `galerie/03.jpg`.
- ⚠️ **Le titre Temu dit « Wooden » (bois), à tort.** La fiche dit « Contain Wooden Materials : No », et les photos montrent du tissu et du métal. Aucune mention de bois.
- **Cotes fournisseur, non mesurées** :
  - charge 300 lb, soit 136 kg ;
  - assise réglable de 63 à 85 cm (62,99 à 84,99 cm) ;
  - assise 48 × 40 cm ;
  - dossier 50 cm de large et 25 cm de haut ;
  - socle Ø 36 cm.
- **Décor** : la même cuisine que les carrousels simili et lin.

| # | Fichier | Rôle | Texte gravé |
|---|---|---|---|
| 1 | `01-cover-fond-blanc.png` | Cover, lot de 2 sur fond blanc | aucun |
| 2 | `02-ilot-matin.png` | 4 tabourets de dos face à l'îlot, trois-quarts arrière, petit-déjeuner servi | aucun |
| 3 | `03-hauteur.png` | La bonne hauteur | « Assise de 63 à 85 cm / pour un plan de 90 à 110 cm » |
| 4 | `04-macro-tissu.png` | La matière : une main appuie sur l'assise à double coussin | aucun |
| 5 | `05-tient-136-kg.png` | La tenue | « Tient 136 kg » · « Vérin à gaz » · « Socle Ø 36 cm » |
| 7 | `07-confort.png` | Le confort | « Pour manger / midi et soir » · « Coussin lombaire » · « Assise double épaisseur » · « Repose-pieds » |
| 9 | `09-dossier.png` | Le dossier | « Le dos bien calé » · « Dossier large de 50 cm » |
| 10 | `10-cotes.png` | Les cotes | « Toutes les cotes » + 50 · 48 · 40 · 25 · 63 à 85 cm · Ø 36 cm |
| 11 | `11-avis-client.png` | L'avis, entre les 2 tabourets | carte de Chirine D., mot pour mot, + « Avis sur le tabouret en velours marron » |

## Adaptations au modèle

- **Tenue (5)** : le fournisseur donne 300 lb, converties en 136 kg. On n'arrondit pas à 150 kg.
- **Matière (4)** : la main appuie sur l'assise pour montrer son moelleux. Le fournisseur annonce un tissu « waterproof » : on ne le montre pas, rien ne le prouve.
- **Confort (7)** : pas d'accoudoirs. Les annotations portent sur le coussin lombaire et l'assise double épaisseur, visibles sur les photos du fournisseur.
- **Slide 9** : le dossier est large et bas (50 × 25 cm), donc l'argument est sa largeur.
- **Slide 10** : la première version portait des libellés en mots, absents des carrousels validés. Elle a été refaite avec les seuls chiffres ; l'ancienne est dans `archive/`.

## Avis (slide 11)

Carte de Chirine D. reprise à l'identique, sur ordre de Raji, avec la ligne « Avis sur le tabouret en velours marron ». Ne jamais retirer cette ligne. Provenance à déclarer avant la mise en ligne.

## Contrôle du 2026-11-12

9 PNG en 1254 × 1254, avec des hash distincts. Chaque image a été relue : textes exacts, cotes conformes à la planche fournisseur, produit fidèle (dossier ovale sur arceau en U, coussin lombaire, assise double, vérin, repose-pieds et socle noirs), aucun extérieur visible, aucun visage, aucune mention de pivot ni de bois.
