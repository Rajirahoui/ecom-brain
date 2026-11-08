# Pack Agents Ads : commence ici

Ce pack installe une équipe de 4 agents IA dans Claude Code. Elle reproduit des pubs concurrentes à l'identique (images et vidéos) et des pages de vente Shopify, puis contrôle tout avant livraison.

| Agent | Rôle | Tu l'appelles quand… |
|---|---|---|
| **omar** | Directeur artistique et contrôle qualité. Il écrit les prompts image et vidéo, puis donne un verdict PASS / CORRIGER sur chaque livrable. | Avant chaque génération (prompt) et après (contrôle). |
| **hamid** | Créas statiques 1:1 : reproduire un static concurrent, le décliner, en créer. | « hamid, refais ce static pour mon produit » |
| **ziad** | Créas vidéo : reproduire une vidéo concurrente plan par plan, UGC IA, voix, sous-titres, montage. | « ziad, refais cette pub vidéo à l'identique » |
| **yassine** | Site et page produit Shopify : reproduire une page concurrente, sections Liquid, conversion. | « yassine, reproduis cette page produit » |

## Dans l'ordre
1. **`01-INSTALLATION.md`** : installer Claude Code, les outils et le pack (environ 30 min).
2. **`02-CLES-API-ET-MCP.md`** : créer tes comptes et brancher tes clés. Sans clé, aucune génération.
3. **`03-TELEGRAM.md`** : parler à tes agents depuis ton téléphone.
4. **`04-UTILISER-LES-AGENTS.md`** : les phrases exactes à dire et le déroulé de chaque mission.
5. **`05-IA-GENERATIVES.md`** : quelle IA pour quoi (Wan 3.0 et Wan 3.0 Prime en priorité).
6. **`06-META-ADS.md`** : brancher Meta pour que l'agent mette tes pubs en ligne (en pause).
7. **`07-VOIX-ULTRA-NATURELLE.md`** : le process voix ElevenLabs v4 ultra humaine.
8. **`08-NAMING.md`** : la naming convention des pubs et des fichiers.
9. **`REGLES-MAISON.md`** : les règles que les agents appliquent. Lis-les une fois.

## Contenu du pack
```
PACK-AGENTS-ADS/
├── LISEZ-MOI.md            ← tu es ici
├── 01-INSTALLATION.md
├── 02-CLES-API-ET-MCP.md
├── 03-TELEGRAM.md
├── 04-UTILISER-LES-AGENTS.md
├── 05-IA-GENERATIVES.md
├── 06-META-ADS.md
├── 07-VOIX-ULTRA-NATURELLE.md
├── 08-NAMING.md
├── REGLES-MAISON.md        ← consignes communes aux 4 agents
├── CLAUDE.md               ← chargé automatiquement dans ton dossier de travail
├── install.sh / install.ps1← installation en une commande (Mac / Windows)
├── agents/                 ← omar, hamid, ziad, yassine
├── skills/                 ← 10 compétences essentielles
├── outils/                 ← kie.py (images et vidéos via kie.ai), controle_video.py
├── config/                 ← kie.example.json (modèles et tarifs)
└── modeles/                ← PRODUIT.example.md (fiche produit à remplir) + exemple de voix
```

## Les 3 règles qui évitent 90 % des problèmes
1. **Remplis `PRODUIT.md` avant tout** (claims, prix, offre, garantie). Les agents n'inventent jamais un chiffre ni une promesse : ce qui n'est pas dans la fiche n'existe pas.
2. **Toujours une image de départ validée avant une vidéo**, et du 480p avant le 720p. Une image coûte quelques centimes, une vidéo ratée coûte 10 à 40 fois plus.
3. **Rien ne part sans le PASS d'omar.** Si omar dit CORRIGER, on corrige, on ne discute pas.

Ensuite, c'est à toi d'entraîner tes agents : chaque fois que tu corriges un résultat, demande-leur de noter la leçon (« retiens ça pour la prochaine fois »).
