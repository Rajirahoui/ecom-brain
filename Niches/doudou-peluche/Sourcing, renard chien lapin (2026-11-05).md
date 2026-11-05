---
niche: doudou-peluche
marque: Calinuage
type: sourcing
date: 2026-11-05
donnees: _donnees/sourcing-2026-11-05/ (chercher.py, trier.py, fiche.py, pastilles.py, recherches-*.json, fiches-*.json, planche-*.png)
objet: completer les collections peluche lapin, renard et chien a 4 produits
---

# Sourcing renard, chien, lapin : le canal ne les a pas

Lié : [[BRIEF NICHE]]

Demande : 6 produits pour monter `peluche-lapin` de 3 a 4, `peluche-renard` de 1 a 4 et
`peluche-chien` de 2 a 4. Volume vise : 6 600, 3 600 et 3 600 recherches par mois.

**Resultat : 0 produit sur 6.** Ce n'est pas un echec de methode, c'est le meme constat
que le 15 et 16/10, remesure avec des donnees neuves et sans soft-ban cette fois.

## Ce qui a ete mesure

- 2 vagues, 25 requetes (francais puis anglais), **222 cartes uniques**, aucun captcha.
- Requete de controle banale avant et apres chaque vague : toujours servie. Les 0 resultat
  releves sont donc vrais, ils ne sont pas un blocage.
- 4 fiches produit ouvertes au Chrome affiche, 35 s entre chacune, aucun captcha.
- Grille appliquee : coefficient = vente / (achat + port), seuil 2,5, port 1,99 € sous le
  seuil de gratuite de 10 €, vente de reference 24,90 € en 30 cm.

## Pourquoi chaque animal tombe

| Animal | Ce que le rayon contient | Verdict |
|---|---|---|
| **Renard** | porte-cles, etuis a cartes photo, chauffe-mains, capes de deguisement, accessoires cosplay | aucune peluche renard vendable, deja le verdict du 16/10 (R1 a R4 « introuvable ») |
| **Lapin** | Miffy, Ratthew, Digital Circus, Pip et Posy, Avengers, Walten Files, Movie Merchandise | licences, veto HALAL ; les deux lapins propres sont le grognon 42 cm **deja en ligne** et un lapin a 13,19 € (coefficient 1,89) |
| **Chien** | surtout des jouets **pour** chiens : la requete FR « peluche chien » est ambigue et inutilisable | les vraies peluches sont des races realistes a 9,99 a 16,99 € |

## Les trois pistes serieuses, et ce qui les tue

| Fiche | Prix | Ce que la recherche promettait | Ce que la fiche dit |
|---|---|---|---|
| `1005013212584456` | 10,49 € (11,49 € le 16/10) | renard, loutre, chat, chien en 25 et 35 cm | une seule couleur selectionnable, **otter**. Ni renard, ni chien, ni chat. Coefficient 2,37 a 24,90 €, 2,85 a 29,90 € |
| `1005013194135629` | 7,19 € | « ours, lapin, canard, renard », 27 coloris, coefficient 2,71 | **contrefacon Five Nights at Freddy's** : les 27 pastilles sont Freddy, Bonnie, Chica et Foxy, etiquettes de licence visibles, une etiquette Walmart. Veto HALAL |
| `1005013335522127` | 9,99 € | husky realiste | une seule variante, 22 cm, gris-bleu, 3 vendus. Coefficient 2,08 a 24,90 €, **2,50 a 29,90 €** |

`1005013300780548` (assortiment de Noel a 3,19 €, coefficient 4,81) n'a jamais servi son
corps de page depuis la France : seul le pied de page est rendu. Meme motif que les quatre
fiches « introuvables depuis la France » du 16/10.

## Le piege a retenir

Le titre d'une fiche peut blanchir une licence en mots d'animaux. « ours, lapin, canard,
renard » decrivait Freddy, Bonnie, Chica et Foxy. Ni le prix, ni le titre, ni la grille ne
l'ont vu : **seule la planche de pastilles l'a montre**. Aucun import ne part sans que ses
vignettes de coloris soient regardees une a une.

## La decision qui reste a Raji

Le seuil de 2,5 a 24,90 € ferme le rayon. A 29,90 € il s'entrouvre : le husky passe a 2,50
et le Border Collie a 2,27. Trois chemins, aucun gratuit :

1. **Monter le 30 cm a 29,90 €.** Ouvre le chien, laisse le lapin a 3 et le renard a 1.
   Touche les 40 fiches en ligne : c'est une decision de prix, pas de sourcing.
2. **Sortir le renard de la carte SEO.** Deux campagnes a trois semaines d'ecart disent
   qu'il n'existe pas sur ce canal. `peluche-renard` reste a 1 produit, donc hors index
   des que le seuil de noindex passe a 4.
3. **Changer de canal** pour le rayon 0+, comme la decision du 15/10 le posait deja.

## Outillage laisse en place

- `_donnees/sourcing-2026-11-05/chercher.py` : une page par requete, 25 s de pause, requete
  de controle avant et apres, arret seulement sur soft-ban **confirme**. 25 requetes sans
  captcha la ou la campagne du 16/10 est morte a la 52e sans pouvoir conclure.
- `trier.py` : la grille en code (coefficient, port, refus licence puis format puis
  jouet-pour-chien), avec un controle interne qui tourne a chaque appel.
- `fiche.py` : lecture d'une fiche au Chrome affiche, **un navigateur par fiche** (la cible
  se detache apres navigation et le websocket tombe en pleine serie).
- `pastilles.py` : planche numerotee des vignettes de coloris, pour la licence et le gate
  HALAL. Sans elle, la contrefacon FNAF entrait au catalogue.
- `_Scripts/cdp_headless.py` accepte `visible=True` : AliExpress sert un captcha au
  headless, pas au Chrome affiche.
