---
type: ressource
title: Recette transcription vidéo — de n'importe quelle vidéo au wiki
updated: 2026-08-08
tags: [ecom, intelligence, wiki, transcript, recette]
---

# 🎬 Recette transcription vidéo — mode INTELLIGENCE

> Convertir n'importe quelle vidéo (YouTube, TikTok, Reels, Loom, MP4 local, cours privé) en **connaissance exploitable** dans le wiki.
> Entrée : une URL ou un fichier. Sortie : une page `wiki/sources/` citée, des entités/concepts liés, et un **hook opé** utilisable dans le pipeline usine.
> Mode : INTELLIGENCE ([[CLAUDE.md]] § routing). Ne jamais lancer ce flux au milieu d'un build de store.

> **Hub outillage** : [[_Systeme/00_Outillage]].

```
vidéo ──┬─ VOIE A  sous-titres existants ──┐
        └─ VOIE B  audio → Whisper local ──┴─→ SRT ─→ raw/transcripts/YYYY-MM-DD-<slug>.md  (IMMUABLE)
                                                          │
                                              flux ingest (§3, high-touch, OK avant écriture)
                                                          ↓
                              wiki/sources/ + wiki/entities/ + wiki/concepts/ → index.md + log.md → git
                                                          ↓
                                   hook opé : BRIEF NICHE · swipe copy · teardown · offre
```

---

## 0 — Installation (une fois)

```bash
brew install yt-dlp ffmpeg      # capture + audio
uv tool install mlx-whisper     # Whisper local, optimisé Apple Silicon
```

| Point | Valeur |
|---|---|
| Modèle par défaut | `mlx-community/whisper-large-v3-turbo` (~1,5 Go, téléchargé au 1er run) |
| Vitesse | ~15× temps réel sur puce M — une vidéo d'1 h ≈ 4 min |
| Coût | 0 € — tout tourne en local, aucune API, fonctionne hors ligne une fois le modèle en cache |
| Confidentialité | l'audio ne sort jamais de la machine |

Mise à jour : `brew upgrade yt-dlp` (à faire quand YouTube casse l'extracteur — arrive tous les 2-3 mois).

---

## 1 — Capture

```bash
_Scripts/transcribe.sh <URL|fichier> [options]
```

| Option | Effet |
|---|---|
| `--slug <slug>` | force le nom du fichier de sortie |
| `--lang fr` | langue prioritaire (sous-titres cibles + langue Whisper) |
| `--whisper` | saute la VOIE A, transcrit toujours l'audio (à utiliser si les sous-titres auto sont mauvais) |
| `--model <repo>` | autre modèle mlx (`whisper-small-mlx` = plus rapide, moins précis) |
| `--cookies chrome` | contenu gaté (formation payante, vidéo privée) — reprend la session du navigateur |
| `--keep-audio` | garde l'audio extrait (debug) |

**VOIE A — sous-titres existants.** Quelques secondes. Le script teste les langues en correspondance **exacte** dans l'ordre `--lang` → `fr` → `en`. Jamais de wildcard : sur YouTube, `fr` = piste d'origine alors que `fr-en` = traduction automatique depuis l'anglais, nettement plus mauvaise. Les sous-titres auto sont « roulants » (chaque ligne reprend la fin de la précédente) — la dédup est faite par `_Scripts/srt2md.py`.

**VOIE B — Whisper local.** Déclenchée automatiquement si : pas de sous-titres, `HTTP 429` de YouTube (fréquent, limitation par IP), plateforme sans sous-titres (TikTok, Reels, Loom), ou fichier local. Aucune intervention : la bascule est silencieuse et le résultat est meilleur que les sous-titres auto dans 9 cas sur 10.

**Cas particuliers**

| Situation | Commande |
|---|---|
| Fichier vidéo/audio déjà sur le Mac | `_Scripts/transcribe.sh ~/Downloads/formation.mp4 --lang fr` |
| Formation payante / vidéo privée | `--cookies chrome` (être connecté dans le navigateur) |
| Plateforme non supportée par yt-dlp | télécharger à la main → relancer sur le fichier |
| Sous-titres auto illisibles | relancer avec `--whisper --slug <autre-slug>` |
| Playlist | boucler `while read url; do ... done < urls.txt` — jamais de batch d'ingestion sans OK (§3) |

---

## 2 — Sortie brute : `raw/transcripts/`

`raw/transcripts/YYYY-MM-DD-<slug>.md` — date = **publication** de la vidéo si connue, sinon date du jour.

```yaml
type: transcript
title, source_url, chaine, duree, publie, capture, methode, mots
tags: [ecom, raw, transcript]
```

Corps = paragraphes horodatés `**[HH:MM:SS]** texte`.

> [!warning] Collision de nom transcript ↔ page source — toujours lier par chemin complet
> Le transcript (`raw/transcripts/`) et sa page source (`wiki/sources/`) portent **le même nom** : `YYYY-MM-DD-<slug>.md`. Un lien par nom seul, `[[YYYY-MM-DD-mon-slug]]`, est donc **ambigu** — Obsidian tranche tout seul et pas forcément du bon côté.
> Règle : toute référence à l'un des deux s'écrit en chemin complet, avec libellé si besoin —
> `[[raw/transcripts/YYYY-MM-DD-mon-slug]]` · `[[wiki/sources/YYYY-MM-DD-mon-slug|Titre lisible]]`.
> Ça vaut pour le champ `sources:` du frontmatter, pour `wiki/index.md`, et pour toute citation.

> [!warning] `raw/` est immuable
> On ne corrige pas un transcript, on ne le résume pas dedans, on n'y ajoute pas de notes. Un transcript raté → on relance avec un autre slug et on garde les deux. L'horodatage sert à citer précisément : `(source: [[2026-08-08-mon-slug]] @12:34)` — toute claim du wiki doit pouvoir être vérifiée à la seconde près.

Le média (mp3/mp4) n'est **pas** conservé : il vit dans un dossier temporaire effacé en fin de run. Seul le texte entre dans le cerveau.

---

## 3 — Ingest : du bruit à la connaissance

Un transcript brut n'est **pas** de la connaissance : 8 000 mots de langage parlé, redondants, avec du remplissage. Le collé-tel-quel dans le wiki est l'erreur qui tue une base. La valeur est produite ici.

Flux (high-touch — règle [[CLAUDE.md]] § Operations) :

**3.1 Anti-doublon.** Lire `wiki/index.md`. Même chaîne + même sujet déjà présent → on **enrichit** la page existante, on n'en crée pas une deuxième.

**3.2 Lecture intégrale** du transcript. Pas de skim, pas d'extraction par mots-clés.

**3.3 Restitution AVANT écriture** — 3 à 6 takeaways + les contradictions relevées, présentés à Raji. **Attendre l'OK.** Jamais d'écriture batch sans validation.

**3.4 Écriture.** Grille d'extraction d'une page `wiki/sources/YYYY-MM-DD-<slug>.md` :

| Champ | Règle |
|---|---|
| résumé | 5 lignes max — de quoi ça parle, pour qui c'est utile |
| takeaways | 3-6, **chacun avec son timestamp** `@HH:MM:SS` |
| claims | une ligne par affirmation retenue, labellisée `cited` (l'auteur donne sa source) / `asserted` (il l'affirme sans preuve) / `speculation` (il extrapole) |
| chiffres | **jamais sans unité ni date**. « 3 % de conversion » → « 3 % de taux de conversion, boutique mode FR, chiffre 2025 annoncé par l'auteur, `asserted` » |
| entités | sociétés, marques, outils, fournisseurs, personnes cités → page `wiki/entities/` (créée ou enrichie) |
| concepts | notion revenue 3 fois ou plus → page `wiki/concepts/` |
| contradictions | conflit avec une page existante → **ajouter la nouvelle claim, garder l'ancienne, lier les deux**. Jamais de suppression. |
| hook opé | ce que ça change concrètement : quelle niche, quelle offre, quelle section de page, quel angle copy. **Sans ce champ, la connaissance meurt dans le wiki.** |

**3.5 Clôture.** `wiki/index.md` (1 ligne par page, MAJ récente en premier) → `wiki/log.md` (`## [YYYY-MM-DD] ingest | <sujet> | <détail 1 ligne>`) → **git checkpoint**.

**3.6 Branchement opé.** Si le contenu sert une niche en cours, le hook part vers l'artefact concerné :

| Nature du contenu | Destination |
|---|---|
| douleurs, vocabulaire, objections d'un client type | champ `persona` du `Niches/<niche>/BRIEF NICHE.md` (`02_CERVEAU_CREATION_ET_CONVERSION/persona`) |
| structure d'offre, pricing, garantie | `02_CERVEAU_CREATION_ET_CONVERSION/offres` → section offre du BRIEF |
| tournure de vente, hook, angle | swipe file `wiki/concepts/` → `02_CERVEAU_CREATION_ET_CONVERSION/copy` |
| démontage d'un store concurrent | `04_CERVEAU_NICHE_ET_SOURCING/Teardown concurrent (template)` → `wiki/syntheses/` |
| pattern CRO, layout, section qui convertit | `wiki/concepts/` → `03_CERVEAU_TECHNIQUE_ET_EXPERIENCE/design` |
| canal d'acquisition, format d'ads | `05_CERVEAU_META_ADS/marketing` |

> [!danger] Un chiffre entendu dans une vidéo n'est pas un fait
> Rien de ce qui sort d'un transcript ne part tel quel sur un store. « 87 % des clients… » entendu chez un YouTubeur reste `asserted` : impubliable sur une page produit sans source vérifiable — `00_CERVEAU_MERE/04_Conformité HALAL`, zéro chiffre inventé. Le wiki mémorise la claim ; le `00_CERVEAU_MERE/05_SHIP GATE` décide si elle peut être affichée.

---

## 4 — Contrôles (op `lint`)

```bash
# transcripts capturés mais jamais ingérés
for f in raw/transcripts/*.md; do
  s=$(basename "$f" .md)
  grep -rqF "$s" wiki/ || echo "PAS INGÉRÉ : $s"
done
```

L'état d'ingestion **ne se marque pas** dans `raw/` (immuable) : il se déduit de la présence du slug dans `wiki/`.

---

## Erreurs courantes

| Erreur | Conséquence | Parade |
|---|---|---|
| Coller le transcript brut dans `wiki/` | wiki noyé, requêtes inutilisables | passer par la grille §3.4 — le wiki ne reçoit que du synthétisé |
| Takeaway sans timestamp | claim invérifiable 3 mois plus tard | `@HH:MM:SS` obligatoire sur chaque takeaway |
| Chiffre d'une vidéo repris comme vérité | risque GATE HALAL sur le store | label `asserted` + jamais publié sans source |
| Ingérer 10 vidéos d'affilée sans OK | 10 pages moyennes, contradictions non vues | une vidéo = une passe = un OK (§3.3) |
| Corriger/annoter un fichier de `raw/` | perte de la traçabilité | relancer avec un autre slug, garder les deux |
| Wildcard de langue (`fr.*`) | traduction auto bas de gamme prise pour l'original | langues exactes, `--lang` explicite |
| yt-dlp qui échoue sur YouTube | capture bloquée | `brew upgrade yt-dlp` ; sinon la VOIE B passe quand même |

---

## Raccourci

`/ingest-video <URL|fichier>` — enchaîne §1 → §3 avec le gate de validation au bon endroit.
