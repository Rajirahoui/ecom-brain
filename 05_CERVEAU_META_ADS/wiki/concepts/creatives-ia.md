---
alias-note: enrichi 2026-07-20 par le coaching invite Malcom (138)
type: concept
title: Creatives IA — pipeline complet (module 5.2)
created: 2026-07-20
updated: 2026-11-03
tags: [creas, ia, higgsfield, meta-ads]
sources: [[05_CERVEAU_META_ADS/wiki/sources/2026-07-20-qamar-creatives-module|2026-07-20-qamar-creatives-module]], [[2026-11-03-qamar-v2-boutique]]
---

# Creatives IA — pipeline complet

Module 5.2 (Jawed, ecom depuis 2019) + coachings juin 2026 ou l'IA est devenue la voie par defaut (« la majorite des videos IA des eleves = Higgsfield »). Cout : abonnements 30-40 EUR/mois vs UGC 100-400 EUR/video. Claims cited.

<!-- v2:2026-11-03-qamar-v2-boutique -->
> [!important] Formation Qamar **v2** (2026-11) — fait foi
> La vidéo v2 **051 « Créa statiques »** est un **doublon exact** de la v1 067 (même durée, mêmes exemples Mudwater / FlowState) : rien ne change pour les statiques IA. Nouveaux outils IA cités dans le module Boutique v2 : **Google Flow** (Nano Banana Pro, génération par lots de 20, format 1:1) et le « reference sheet » produit, réutilisable pour les créas ; Higgsfield aussi pour adapter les images de la boutique [035 08:59-10:58] [037 09:22-10:25].
> Source : [[2026-11-03-qamar-v2-boutique]]. Le contenu v1 ci-dessous est conservé ; ce qui contredit cet encadré est **remplacé par la v2**.


## Le pipeline

1. **Mock-up produit** (Gemini) : veille branding → screenshot du concurrent prefere → iteration conversationnelle (« parler a l'IA comme a un vrai designer ») → visuel fond blanc carre = l'asset racine de tout le reste.
2. **Statiques** (Gemini/Nano Banana via Freepik 9 EUR/mois) : image concurrent + image produit → « genere un visuel identique avec mon produit » ; l'IA RATE le texte → generer sans texte, l'ajouter sur Canva. Batch 5-10/jour ([[creas-statiques]]).
3. **Videos courtes < 15 s** (Higgsfield ; modeles Sora/Seedance/Kling) : 12 s, 9:16, 720p suffit (1080p = beaucoup plus de credits, sauf Kling 3.0 ou 1080p ≈ 720p). Deux techniques de prompt :
   - **SAML** (Sujet precis / Action / Mise en scene / Lumiere-style) — meta-prompt ChatGPT qui deplie la description scene par scene.
   - **Reverse engineering** (preferee) : donner a Gemini la video du concurrent + l'image de son produit → il rend le prompt complet → coller dans Higgsfield.
   - JAMAIS de texte a l'ecran dans un prompt video (l'IA le rate) — texte ajoute apres sur CapCut.
4. **Videos longues** :
   - **Mashup** : plusieurs clips courts + voix off ElevenLabs + CapCut + sous-titres — 31 s montees en ~15 min.
   - **Cartoon IA** (Pixar-like, « en train d'exploser », ROAS 3-5 annonces par Jawed) : deroule scene par scene → 1 image de reference/scene → animation Kling 3.0 → voix ElevenLabs (Kling ne gere pas le lip-sync francais) → CapCut (muter Kling, x1.3 si les levres vont plus vite). Personnages non humains possibles (ingredients personnifies) — **le format le plus compatible gate**.
   - **Head talking** (HeyGen) : avatar + script ChatGPT + b-rolls a intervalles reguliers pour le dynamisme ; watermark en gratuit.
5. **Capitalisation** : dossier d'assets (clips, prompts, images de reference) reutilisables ; la diversite massive nourrit Andromeda ([[algorithme-meta-creas]]).

## Regles de qualite IA (coaching 064)

- IA reussie = plans multiples qui changent en permanence (les artefacts se noient dans le mouvement) ; IA ratee = plan fixe unique (le spectateur scrute le visage) + voix monotone.
- Le tournage smartphone reste recommande quand le produit est simple a filmer ; l'IA debloque les contextes impossibles (pas de chien, marche allemand sans parler allemand).

## ⚠️ Verdict gate (transversal)

- **Compatible** : mock-ups, statiques factuelles, b-rolls produit, cartoon a personnages non humains, mashup en claims produit (JAMAIS de « je »), avatar qui DEMONTRE le produit.
- **NON conforme** : avatar/voix IA qui TEMOIGNE d'une experience client inventee (« ma femme a cru que j'avais maigri », « j'ai remplace mon cafe... ») = faux temoignage synthetique — normalise par la formation sans reserve, interdit par notre gate ; temoignages textes generes (« demander a Claude de creer un temoignage », 055) ; faux personnages tiers (« Docteur Melanie ») ; avatars feminins ; visages d'hommes selon le gate. Reformulation licite : passer du « je » aux claims produit factuels.

## Economie des credits Higgsfield (coaching 138, invite Malcom — chiffres inedits)

| Element | Cout |
|---|---|
| Abonnement d'entree | **49 USD/mois ≈ 1 200 credits** |
| 1 image 2K (Nano Banana Pro) | **2 credits** |
| 1 b-roll video 3 s en **720p** (Kling 3.0) | **6-8 credits** |
| 1 video en 4K | **~30 credits** — **a proscrire** |
| 1 video Marketing Studio 10 s | 50 credits |
| **Toutes les videos d'UN produit** | **~100 credits sur 1 200** |
| Cible « usine a b-rolls » | 300-500 credits/mois |

**Regles de resolution** : **720p pour la video** (« Meta degrade de toute facon la 4K — vous defoncez 30 credits pour qu'il bousille votre qualite » [46:38]) · **1K ou 2K pour les images** (la 4K alourdit Shopify).

**Le b-roll est un cout FIXE amorti sur N creas**, pas un cout par crea : les concurrents reutilisent toujours les memes b-rolls. Constitution d'une banque : **5-6 h, une journee** — ensuite les creas se montent « a l'appel ». A comparer aux ~150 EUR d'un UGC humain qui ne donne que ~3 b-rolls.

Durees : crea classique **30-40 s**, VSL 2-3 min, b-roll **3-5 s**. Voix off : sa propre voix passee dans **Adobe Podcast** (app mobile) pour un rendu studio — pas besoin de materiel.

Pipeline de replication scene par scene : scraper la page concurrente (**GoFullPage**) + la page fournisseur Alibaba → prompt d'analyse persona/angles → reperer la video gagnante (tri par daily spend en UE, par impressions aux US) → **screenshot de chaque scene + description** → l'IA rend 2 prompts par scene (image puis video) → image d'abord, validee, **puis image → video**. Structure de travail : un projet par activite, **un sous-projet par produit**.

⚠️ **Deux reserves majeures sur ce coaching** : (1) il enseigne la **reproduction plan par plan** de la crea du concurrent, avec substitution des personnages/decors comme seule barriere — c'est un ecart de nature avec l'[[iteration-100-pourcent]] du formateur principal, et l'invite a lui-meme encaisse un **DMCA lui coutant 2 semaines de chiffre** ; (2) le **Marketing Studio** de Higgsfield est vendu pour produire des « temoignages » et unboxings par des **avatars de personnes qui n'existent pas** → faux temoignages, **a rejeter** (seul l'usage b-roll/produit est recuperable). L'invite constate aussi que la bibliotheque d'avatars est majoritairement feminine, ce qui impose un filtrage manuel permanent.

## Outils (2026)

Higgsfield (hub video, modeles Sora/Seedance/Kling 3.0 — Sora annonce en arret « fin septembre ») · Gemini/Nano Banana (images, replication) · Freepik 9 EUR/mois (acces Nano Banana + Seedream) · ElevenLabs (voix, [[voix-off-sans-musique]]) · HeyGen (avatars parlants) · CapCut (montage final) · ChatGPT/Claude (scripts, prompts, angles).
