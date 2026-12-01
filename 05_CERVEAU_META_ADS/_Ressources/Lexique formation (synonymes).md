---
type: ressource
created: 2026-12-01
tags: [formation, qamar, recherche, lexique]
---

# Lexique de la formation : les mots de Raji, ceux de la formation, et les fautes de transcription

Hub : [[05_CERVEAU_META_ADS/00_Cerveau META|META]] · règle d'usage : [[Règles du cerveau Meta]] § Leçons d'erreurs, règle 1.

**Pourquoi ce fichier.** Raji ne pose pas ses questions avec les mots de la formation : il dit « image » ou « créa image » là où la vidéo dit « statique ». Et la transcription automatique écrit parfois les mots de travers (« ADCET » pour ad set, « ROS » pour ROAS). Une recherche faite avec un seul mot rate des passages. C'est ce qui a produit l'erreur du 01-12 sur les statiques.

**Comment s'en servir.**
1. Repérer dans la question de Raji le ou les sujets (colonne « Sujet »).
2. Chercher avec **toute la ligne** de mots, dans les deux formations. Utiliser `grep` sans `-E` : les `\|` séparent les mots.
   `grep -rin "<regex de la ligne>" "05_CERVEAU_META_ADS/raw/formation-qamar-ecom" "05_CERVEAU_META_ADS/raw/formation-qamar-ecom-v2"`
3. Lire chaque passage trouvé dans son contexte avant de répondre, et citer [mm:ss].
4. Un mot nouveau de Raji ou une nouvelle faute de transcription → l'ajouter à la bonne ligne.

| Sujet | Mots de Raji et mots courants | Mots de la formation | Fautes de transcription vues | Regex prête à copier |
|---|---|---|---|---|
| **Statique** | image, créa image, pub image, visuel, photo, affiche | statique, créa statique, créative statique, static ad, image fixe, native, carrousel | créastatique, stratique | `statique\|static\|stratique\|image fixe\|créa image\|crea image\|visuel\|native\|carrousel\|carousel` |
| **Vidéo** | vidéo, film, reel | créa vidéo, UGC, head talking, face caméra, motion design | — | `vid[ée]o\|UGC\|head talking\|face cam[ée]ra\|motion` |
| **Ensemble de pubs** | ensemble, groupe, asset (« dans chaque asset »), B001… | ad set, ensemble de publicités | ADCET, ACET, CET, AD7, « la de 7 », adcet, ad-set, add-set | `ad set\|adset\|ad-set\|add-set\|asset\|adcet\|acet\|\bCET\b\|AD7\|de 7\|ensemble de pub` |
| **Pub** | pub, créa, annonce | publicité, ad, créative, creative | — | `\bpub\b\|\bpubs\b\|publicit\|\bad\b\|\bads\b\|cr[ée]a\b\|cr[ée]as\b\|cr[ée]ative` |
| **Variante** | version, déclinaison, 1.1 / 1.2 / 1.3 | variante, V1 V2 V3, dupliquer | — | `variante\|\bV[123]\b\|d[ée]clinaison\|dupliqu` |
| **Hook** | début, accroche, les premières secondes | hook, 3 premières secondes, 10 premières secondes | crochet | `hook\|accroche\|crochet\|premi[eè]res secondes` |
| **Gros texte sur l'image** | gros titre, titre sur la créa, texte dessus | headline, promesse, texte dessus | — | `headline\|texte dessus\|promesse\|gros titre` |
| **Texte de la pub** | texte, description, légende | ad copy, texte principal, copywriting, titre (champ Meta) | — | `ad copy\|texte principal\|copywriting\|titre` |
| **Persona** | persona, avatar, sous-avatar, cible, client idéal, à qui je parle | persona, avatar client, cible, audience. ⚠️ « avatar » seul désigne aussi la personne filmée (UGC, avatar IA) : lire le contexte | — | `persona\|avatar\|cible\|audience\|client id[ée]al` |
| **ROAS** | rentabilité, retour | ROAS, retour sur dépenses publicitaires | ROS, R.O.S | `ROAS\|\bROS\b\|R\.O\.S\|retour sur les d[ée]penses\|retour sur d[ée]penses` |
| **Seuil de rentabilité** | rentable ou pas, point mort | break-even, ROAS BE, BE, CPA max | breakeven | `break-even\|breakeven\|\bBE\b\|CPA max` |
| **Ajout au panier** | panier, mis au panier | ATC, add to cart, coût par ajout au panier | CPATC, coût par agé, coût paragé, coup parage | `\bATC\b\|CPATC\|ajout au panier\|ajouts au panier\|par ag[ée]\|parag[ée]\|coup parage` |
| **Paiement commencé** | checkout, a commencé à payer | paiement initié, infos de paiement | — | `paiement initi\|checkout\|informations de paiement\|infos de paiement` |
| **Panier moyen** | prix moyen d'une commande | panier moyen, AOV | — | `panier moyen\|\bAOV\b` |
| **Campagne à budget de campagne** | la campagne | CBO, budget de campagne | « c'est Buo » | `\bCBO\b\|c'est Buo\|budget de campagne` |
| **Budget par ensemble** | — | ABO, budget d'ensemble | — | `\bABO\b\|budget d'ensemble\|budget de l'ensemble` |
| **Couper** | arrêter, éteindre, désactiver, stopper | couper, cut, kill | — | `couper\|\bcoupe\b\|coupé\|\bcut\b\|\bkill\|d[ée]sactiv\|stopp` |
| **Monter le budget** | augmenter, pousser | scaler, scaling, scale | — | `scal\|augmenter le budget\|monter le budget\|monter budget` |
| **Concurrent copié** | le concurrent, le modèle | preuve, proof, concurrent direct | — | `concurrent\|preuve\|proof` |
| **Méthode de recherche** | le produit qu'on copie | early market, proof market, angle switch, seasonal | — | `early market\|proof market\|angle switch\|seasonal` |
| **Page avant la fiche** | article, page d'avant | pre-lander, advertorial, listicle, landing page, LP | prix l'under | `pre-lander\|pré-lander\|prelander\|prix l'under\|advertorial\|listicle\|landing` |
| **Bibliothèque Meta** | bibliothèque, ads library | bibliothèque publicitaire, Meta Ads Library | — | `biblioth[eè]que publicitaire\|ads? library` |
| **CPM** | prix de l'affichage | CPM, coût pour 1 000 impressions | — | `\bCPM\b\|co[uû]t pour 1 000\|co[uû]t pour 1000` |
| **CPC** | prix du clic | CPC, coût par clic | — | `\bCPC\b\|co[uû]t par clic` |
| **CTR** | taux de clic | CTR | — | `\bCTR\b\|taux de clic` |
| **Hook rate** | gens qui regardent le début | hook rate, lectures de 3 secondes | — | `hook rate\|3 sec` |
| **Gagnant** | qui marche, qui vend | winner, gagnante, validée, prouvée, qui scale | winneuse | `winn\|gagnant\|valid[ée]\|prouv[ée]` |
