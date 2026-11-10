---
type: mode-emploi
title: Comment le robot Instagram utilise cette banque
niche: le-sac-chat
cerveau: CREATION
created: 2026-09-11
updated: 2026-09-11
tags: [instagram, robot, codex, contenu, chat]
---

# Comment le robot Instagram utilise cette banque

> Ce dossier ne pilote rien. Il **fournit la matière** : de quoi parler, et
> comment l'écrire. La production tourne ailleurs — vault `Obsidian Google`,
> scripts `social-post.py` / `social-image-gpt.py`, déployés dans
> `~/.claude/lesacchat/`.

## Les trois fichiers

| Fichier | Pour qui | Contient |
|---|---|---|
| `moments.json` | le robot / Codex | 232 scènes réelles, classées, avec source et score |
| `Banque de moments.md` | un humain | la même chose, lisible, sources cliquables |
| `Gabarit d'écriture Instagram (mesuré).md` | les deux | la forme, mesurée sur 80 publications du compte de référence |

## Le format de `moments.json`

```json
{
  "genere": "2026-09-11",
  "regle": "un moment = une scene reelle. Ne jamais presenter ces verbatims comme vecus par nous.",
  "familles": { "lien-et-calins": 28, "reveil-et-nuit": 26, "...": 0 },
  "moments": [
    {
      "famille": "lien-et-calins",
      "langue": "fr",
      "genre": "fil",
      "score": 947,
      "texte": "Mon chat pose ses deux pattes sur ma peau et commence à appuyer…",
      "sub": "chats",
      "fil": "titre du fil d'origine",
      "url": "https://www.reddit.com/…"
    }
  ]
}
```

`familles` porte le **poids éditorial** de chaque famille, mesuré sur le compte
de référence. Il sert à tirer le sujet du jour : on tire une famille au hasard
pondéré par ce poids, puis un moment non encore utilisé dans cette famille.
C'est ce qui garantit que le sac reste à **11 %** des publications et que le
compte ne redevient pas une vitrine.

## Ce que le robot en fait, dans l'ordre

1. **Tirer une famille** au hasard pondéré (`familles`), en écartant celles
   déjà servies les 3 derniers jours.
2. **Tirer un moment** dans cette famille, le plus haut score non utilisé.
   Tenir la liste des `url` déjà servies — un moment ne se raconte qu'une fois.
3. **Écrire la légende** avec le gabarit : narrateur = le chat, ~170 mots,
   9 paragraphes de 17 mots, accroche de 40 caractères, 6 points de suspension,
   6 émojis, question finale 1 fois sur 4, signature 1 fois sur 3.
4. **Décider de la scène dessinée** à partir du moment tiré — c'est lui qui
   donne le décor, la pose et l'heure. Les images du compte de référence sont
   dans `raw/instagram-hugo_and_nemo_the_mainecoons-2026-09-11/images/` (569),
   à regarder pour la composition, jamais à copier.
5. **Passer le gate** avant publication (ci-dessous).

## 🔴 Les trois règles qui ne se négocient pas

**1. On ne s'attribue jamais la scène.** Les verbatims viennent de vrais
propriétaires. Le gate HALAL (`00_CERVEAU_MERE/04_Conformité HALAL`) interdit
de présenter comme vécu ce qui ne l'est pas. La formulation juste raconte le
moment que **le lecteur** reconnaît — « tu connais ce moment où… » — ou passe
par le chat narrateur, qui est une convention lisible, pas une affirmation.

**2. Le sac ne s'invite pas.** Famille `transport-et-sac` : 8 sur 100, comme le
compte de référence. Sur les 92 autres publications, aucun produit, aucun prix,
aucun nom de modèle.

**3. Rien de sombre.** Le générateur écarte déjà mort, euthanasie, maladie
grave, maltraitance, accident, et les sujets politiques qui traînaient dans
`r/france`. Si un moment triste passe malgré le filtre, il se jette : un compte
qui divertit ne s'installe pas là-dessus, et exploiter la détresse pour vendre
est interdit par le gate.

## Régénérer la banque

```bash
python3 _Scripts/banque_moments.py
```

Relit les corpus de `raw/`, réécrit `moments.json` et `Banque de moments.md`.
Pour élargir la matière, relancer d'abord une collecte :

```bash
node _Scripts/reddit_collecte.mjs 40 --vie    # la vie quotidienne
node _Scripts/reddit_collecte.mjs 40          # le transport
node _Scripts/reddit_relire.mjs raw/reddit-vie-de-chat-<date> 400 --vie
```

## Provenance

- `raw/instagram-hugo_and_nemo_the_mainecoons-2026-09-11/` — 80 légendes, 569 images
- `raw/reddit-transport-chat-2026-09-11/` — 5 649 fils, 533 lus, 42 490 commentaires
- `raw/reddit-vie-de-chat-2026-09-11/` — 2 723 fils

> [!warning] Famille `fatigue-de-l-humain` — constat du 2026-10-04
> Poids 13, mais **3 moments seulement** dans `moments.json`, et aucun n'est utilisable : un chat abandonné au déménagement (triste, pas de chute), un anxiolytique conseillé entre propriétaires (santé : renvoi vétérinaire obligatoire), un chat caché dans le train pour ne pas payer (fraude, refusée au GATE HALAL). Si cette famille sort au tirage : reprendre d'abord un sujet **déjà tiré et jamais publié** (`sorties/*-brief.md` sans images), sinon retirer la famille et retirer au sort. Enrichir la banque sur cette famille reste à faire.
