# Avis et discussions bruts — tabouret de bar (collecte du 2026-11-11)

Couche `raw/`, immuable. Collecte faite pour le persona et les verbatims de la niche tabouret de bar (marché France). Lecture : `Niches/tabouret-de-bar/Persona et verbatims (2026-11-11).md`.

Toutes les collectes passent par le Chrome de débogage du port **9251** (profil `~/.claude/pw-tabouret-profile`, VPN France), parce que Trustpilot, Reddit et Amazon refusent les appels directs (403).

| Fichier | Source | Contenu |
|---|---|---|
| `tp_mondedutabouret.fr.json` | Trustpilot | 3 713 avis sur 8 056. Les **1 000 premiers** = 200 par note (1 à 5★), sans filtre de mot : c'est l'échantillon des comptages. Les suivants viennent des filtres par période et par mot cherché (hauteur, vérin, confort…). |
| `tp_tabouret.fr.json`, `tp_www.4-pieds.com.json`, `tp_chaisier.fr.json`, `tp_dimehouse.fr.json`, `tp_drawer.fr.json`, `tp_heth.fr.json` | Trustpilot | Tous les avis publiés (11, 27, 48, 61, 271, 320). |
| `amazon-produits.json` | Amazon.fr, 18 recherches | Produits trouvés, prix, nombre d'avis, sélection retenue. |
| `amazon-avis.json` | Amazon.fr, compte de Raji connecté | Avis des tabourets de bar les plus commentés, par note (`filtre`). Le champ `date` dit le pays (« Avis laissé en France le… ») : l'analyse ne garde que la France. |
| `reddit.json` | old.reddit.com en HTML | 448 fils (69 en français) et leurs commentaires. Peu de fils français sur le sujet. |
| `forums.json` | Bing, puis lecture des pages | 115 pages : 16 fils de forums (10 Forum Construire, Doctissimo, aufeminin, PC Astuces, Système D, Bricoleur du dimanche) et des guides de marque sur la hauteur, l'îlot, la cuisine ouverte. Messages en double à dédoublonner (citations). |
| `corpus.json` | dérivé | Corpus nettoyé et unifié (Trustpilot, Amazon France, Reddit pertinent, forums), produit par `analyse_persona.py`. |
| `themes.json`, `candidats_verbatims.json` | dérivés | Comptages par thème et verbatims candidats. |

## Scripts

`tp_collect2.mjs <domaine>` (Trustpilot, reprend sans doublon ; avec un compte connecté il passe la page 10) · `amazon.mjs` (reprise possible, `CLICS` et `MAXP` en variables) · `reddit.mjs` · `forums.mjs` · `analyse_persona.py` (`ECHANTILLON=1` pour ne compter que les 1 000 avis non filtrés de Monde du Tabouret).

## Limites

- Trustpilot exige un compte au-delà de la page 10 de chaque filtre.
- Amazon n'affiche qu'une centaine d'avis par filtre de note.
- Le relevé des « Autres questions posées » de Google a buté sur un captcha (`../../04_CERVEAU_NICHE_ET_SOURCING/Recherches/_donnees-semantique-tabouret-2026-11-11/google_paa.mjs`, à relancer avec Raji devant l'écran).
- Ces avis servent à comprendre le client. Aucun n'est republiable sur un store.
