# Fiche produit — version validée par Raji le 2026-09-07

Copie figée de `Fiche.dc.html` (desktop 1440) et `FicheMobile.dc.html` (mobile 390),
plus les deux captures de contrôle. Les fichiers de travail continuent d'évoluer
dans `maquette-src/` ; ceux-ci ne bougent plus.

## Ce qui a été validé

**Ligne de flottaison** — reprise de `sac-cabine.com` et `le-sac-chat.com` :
vignettes verticales à gauche, image à droite avec loupe et zoom plein écran,
titre porteur de la spec (`[NOM] — Ø 48 cm | Travertin`), mention d'avis honnête,
prix, description courte, 4 puces bénéfice, badges de spec, sélecteurs matière et
diamètre, bouton portant le prix, moyens de paiement, garantie ciblée sur le
diamètre, trois cartes déroulantes (Description / Expédition et retours / Garantie).

**Juste après le fold** — la bande de réassurance pleine largeur qui défile en
boucle (4 mentions), puis le simulateur d'échelle : la suspension redessinée au
bon diamètre au-dessus d'une table de 160 cm, avec un verdict écrit.

**Reste de la page** — 3 bénéfices, 6 détails d'usage, caractéristiques, contenu
du carton, installation en 3 étapes, section Engagements, FAQ à 5 objections,
emplacement d'avis vide et assumé, cross-sell, footer.

**Panier** — tiroir à droite en desktop, feuille quasi plein écran en mobile :
steppers par ligne, retrait, sous-total, ligne Livraison offerte, total,
cross-sell « Souvent choisi avec », état vide travaillé.

## Écarté des concurrents, et pourquoi

| Pratique | Motif |
|---|---|
| `189€` barré → `129€`, « Économisez 60€ », badge Soldes | prix de référence jamais pratiqué — directive Omnibus + gate HALAL §3 |
| Compte à rebours de promotion | fausse urgence — gate HALAL §4. Celui de sac-cabine affiche « L'offre est terminée » en production |
| « 4,6/5 · 4000+ clients », 15 témoignages nommés | aucun client à ce jour — gate HALAL §3 |
| « Garantie 2 ans Protection <marque> » | garantie commerciale non souscrite. Remplacée par la garantie légale de conformité, vraie et opposable |
| « Retours gratuits 90 jours » | le plancher réel est 14 jours |

## À remplir avant toute mise en ligne

`[NOM DU PRODUIT]`, `[PRIX]`, et toutes les lignes `[VALEUR]` des caractéristiques
(hauteur, longueur de câble, poids, culot, puissance, indice de protection, origine).
Les diamètres 28 / 48 / 72 cm et les cinq matières sont une hypothèse de catalogue,
à confirmer au sourcing. La troisième puce — le bord qui descend sous le culot —
est une affirmation produit à vérifier sur la pièce réelle.

## Rejouer le rendu de contrôle

    node render.mjs Fiche.dc.html /tmp/f.html
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new \
      --hide-scrollbars --force-device-scale-factor=0.5 --window-size=1440,7600 \
      --screenshot=/tmp/fiche.png "file:///tmp/f.html"
