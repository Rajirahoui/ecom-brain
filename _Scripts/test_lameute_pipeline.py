#!/usr/bin/env python3
"""Tests de _Scripts/lameute_pipeline.py — ingest de la formation app.lameuteecom.com.

Lancer : python3 _Scripts/test_lameute_pipeline.py
Zero dependance externe : ce vault ne porte pas de venv de test.

Ce que le module doit savoir faire, et rien de plus :
  - normaliser un titre pour comparer deux versions de la formation ;
  - fabriquer un slug de transcript stable pour une leçon ;
  - reconnaitre qu'une leçon de la nouvelle plateforme est la MEME video qu'une
    leçon deja transcrite du temps de Skool (titre + duree) — sinon on
    retranscrit 3 h de video pour rien ;
  - trier les leçons en trois paniers : a transcrire, deja couvert, sans video.

La duree est la cle qui tranche : la refonte a re-uploade les memes videos sur
Bunny (memes durees a la seconde), et n'a rien re-tourne. Cf journal 2026-08-26.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import lameute_pipeline as lp  # noqa: E402

FAILED = []


def check(nom, condition, detail=""):
    if condition:
        print(f"  ok   {nom}")
    else:
        FAILED.append(nom)
        print(f"  ECHEC {nom} {detail}")


def test_norm_titre():
    print("norm_titre")
    check("retire la numerotation de tete",
          lp.norm_titre("4. Trouver son persona") == "trouver son persona")
    check("retire les accents",
          lp.norm_titre("Prérequis avant de te lancer") == "prerequis avant de te lancer")
    check("& et 'et' sont la meme chose",
          lp.norm_titre("Amazon & Jungle Scout") == lp.norm_titre("Amazon et Jungle Scout"))
    check("apostrophe typographique = apostrophe droite",
          lp.norm_titre("L’importance d’une veille") == lp.norm_titre("L'importance d'une veille"))
    check("marqueur (NOUVEAU) ignore",
          lp.norm_titre("3. (NOUVEAU) Lister ses Concurrents")
          == lp.norm_titre("Lister ses Concurrents"))
    check("numerotation a deux niveaux retiree",
          lp.norm_titre("10.2 Louage et Location (2)") == lp.norm_titre("Louage et Location (2)"))


LECON = {
    "id": "be18bf3f-2b97-4879-ac5a-ac10107bfb94",
    "module": "Google Ads", "module_ordre": 16, "order": 7,
    "titre": "8. Analyser marché Google Ads", "duree_s": 1280,
    "url": "https://vz-x.b-cdn.net/abc/playlist.m3u8?token=t",
    "isText": False, "isQuiz": False,
}


def test_slug_lecon():
    print("slug_lecon")
    s = lp.slug_lecon(LECON)
    check("porte la source, le module et le rang",
          s == "la-meute-app-16-google-ads-08-analyser-marche-google-ads", s)
    check("stable d'un appel a l'autre", s == lp.slug_lecon(LECON))
    check("rang affiche en base 1 sur deux chiffres", "-08-" in s, s)
    accents = dict(LECON, titre="1. Prérequis avant de te lancer", order=0)
    check("slug sans accent ni majuscule",
          lp.slug_lecon(accents).endswith("-01-prerequis-avant-de-te-lancer"),
          lp.slug_lecon(accents))


ANCIENS = [
    {"titre": "5. Recherche de Niche", "cours": "13 - Google Ads", "duree_s": 763},
    {"titre": "9. Campagne Search Acquisition", "cours": "13 - Google Ads", "duree_s": 1356},
    {"titre": "Présentation de Claude IA", "cours": "7 - Intelligence Artificielle", "duree_s": 300},
]


def test_apparie_ancien():
    print("apparie_ancien")
    meme = dict(LECON, titre="7. Recherche de Niche", duree_s=763)
    check("meme titre + meme duree = meme video",
          (lp.apparie_ancien(meme, ANCIENS) or {}).get("titre") == "5. Recherche de Niche")
    tolere = dict(meme, duree_s=765)
    check("2 s d'ecart restent la meme video",
          lp.apparie_ancien(tolere, ANCIENS) is not None)
    retourne = dict(meme, duree_s=900)
    check("ecart de duree = video re-tournee, pas d'appariement",
          lp.apparie_ancien(retourne, ANCIENS) is None)
    inedit = dict(LECON, titre="12. A/B Test Shopping", duree_s=594)
    check("titre inconnu = pas d'appariement",
          lp.apparie_ancien(inedit, ANCIENS) is None)
    sans_duree = dict(meme, duree_s=None)
    check("duree absente = on n'affirme rien",
          lp.apparie_ancien(sans_duree, ANCIENS) is None)


def test_apparie_titre_proche():
    print("apparie_ancien — titre voisin, meme duree")
    # Cas reel : la leçon est reprise telle quelle dans un autre module, avec un
    # mot change ("se lancer" / "te lancer"). Meme video, meme duree.
    proche = dict(LECON, titre="3. Prérequis avant de se lancer", duree_s=1155)
    anciens = ANCIENS + [{"titre": "4. Prérequis avant de te lancer",
                          "cours": "13 - Google Ads", "duree_s": 1155}]
    check("titre voisin + duree identique = meme video",
          (lp.apparie_ancien(proche, anciens) or {}).get("titre") == "4. Prérequis avant de te lancer")
    # Garde-fou : deux leçons SANS RAPPORT peuvent durer exactement pareil.
    collision = dict(LECON, titre="2. Classer ses niches", duree_s=1356)
    check("meme duree mais titre etranger = pas d'appariement",
          lp.apparie_ancien(collision, anciens) is None,
          lp.apparie_ancien(collision, anciens))


def test_plan_doublon_interne():
    print("plan — doublon interne")
    a = dict(LECON, titre="4. Mono ou Multi Produit ?", module="Google Ads",
             order=3, duree_s=318, bunny="6a37b4fb")
    b = dict(LECON, titre="9. Mono ou Multi Produit ?", module="Recherche de Niche Ads",
             module_ordre=4, order=8, duree_s=318, bunny="6a37b4fb")
    p = lp.plan([b, a], ANCIENS)
    check("la meme video n'est transcrite qu'une fois",
          len(p["a_transcrire"]) == 1, [l["titre"] for l in p["a_transcrire"]])
    check("la premiere rencontree est celle qui passe",
          p["a_transcrire"][0]["module"] == "Recherche de Niche Ads")
    check("le doublon est trace, pas jete",
          [d["lecon"]["module"] for d in p["doublon_interne"]] == ["Google Ads"])
    check("le doublon pointe la leçon retenue",
          p["doublon_interne"][0]["retenu"]["module"] == "Recherche de Niche Ads")


def test_plan():
    print("plan")
    lecons = [
        dict(LECON, titre="7. Recherche de Niche", order=6, duree_s=763),      # deja couvert
        dict(LECON, titre="8. Analyser marché Google Ads", order=7),           # a transcrire
        dict(LECON, titre="Évaluation n°3", order=8, isQuiz=True, url=None),   # sans video
        dict(LECON, titre="Informations", order=9, isText=True, url=None),     # sans video
    ]
    p = lp.plan(lecons, ANCIENS)
    check("quatre paniers",
          set(p) == {"a_transcrire", "deja_couvert", "sans_video", "doublon_interne"}, sorted(p))
    check("la nouveaute part en transcription",
          [l["titre"] for l in p["a_transcrire"]] == ["8. Analyser marché Google Ads"],
          [l["titre"] for l in p["a_transcrire"]])
    check("la video reprise est signalee couverte",
          [c["lecon"]["titre"] for c in p["deja_couvert"]] == ["7. Recherche de Niche"])
    check("l'appariement porte l'ancien titre",
          p["deja_couvert"][0]["ancien"]["titre"] == "5. Recherche de Niche")
    check("quiz et texte n'ont pas de video",
          [l["titre"] for l in p["sans_video"]] == ["Évaluation n°3", "Informations"])
    check("aucune leçon perdue",
          len(p["a_transcrire"]) + len(p["deja_couvert"]) + len(p["sans_video"])
          + len(p["doublon_interne"]) == len(lecons))


MASTER = (
    "#EXTM3U\n#EXT-X-VERSION:3\n"
    '#EXT-X-STREAM-INF:BANDWIDTH=442552,RESOLUTION=640x360\n360p/video.m3u8\n'
    '#EXT-X-STREAM-INF:BANDWIDTH=289144,RESOLUTION=426x240\n240p/video.m3u8\n'
    '#EXT-X-STREAM-INF:BANDWIDTH=2191704,RESOLUTION=1920x1080\n1080p/video.m3u8\n'
    '#EXT-X-STREAM-INF:BANDWIDTH=1076488,RESOLUTION=1280x720\n720p/video.m3u8\n'
)


def test_choisit_variante():
    print("choisit_variante")
    check("visuel : la plus haute definition", lp.choisit_variante(MASTER, visuel=True) == "1080p",
          lp.choisit_variante(MASTER, visuel=True))
    check("audio seul : la plus basse", lp.choisit_variante(MASTER, visuel=False) == "240p",
          lp.choisit_variante(MASTER, visuel=False))
    check("master vide : rien a choisir", lp.choisit_variante("#EXTM3U\n", visuel=True) is None)


def test_segments():
    print("segments")
    # Bunny valide chaque requete separement : le token doit suivre CHAQUE segment.
    url = ("https://vz-b6c.b-cdn.net/6f68/1080p/video.m3u8"
           "?token=HS256-abc&token_path=%2F6f68%2F&expires=1787715202")
    src = ("#EXTM3U\n#EXT-X-TARGETDURATION:6\n#EXTINF:6.000,\nvideo0.ts\n"
           "#EXTINF:6.000,\nvideo1.ts\n#EXT-X-ENDLIST\n")
    segs = lp.segments(src, url)
    check("un segment par EXTINF, dans l'ordre",
          segs == ["https://vz-b6c.b-cdn.net/6f68/1080p/video0.ts"
                   "?token=HS256-abc&token_path=%2F6f68%2F&expires=1787715202",
                   "https://vz-b6c.b-cdn.net/6f68/1080p/video1.ts"
                   "?token=HS256-abc&token_path=%2F6f68%2F&expires=1787715202"], segs)
    check("les directives ne sont pas prises pour des segments",
          all(not x.endswith("m3u8") and "#" not in x for x in segs), segs)
    deja = "#EXTM3U\n#EXTINF:6.000,\nhttps://autre.net/a.ts?token=x\n"
    check("une URL deja absolue passe telle quelle",
          lp.segments(deja, url) == ["https://autre.net/a.ts?token=x"])
    check("playlist sans segment = liste vide", lp.segments("#EXTM3U\n", url) == [])


def test_reessaie():
    print("reessaie")
    # Le CDN lache un segment de temps en temps (Errno 54) : une seule coupure
    # ne doit pas condamner 389 segments deja tires.
    essais = {"n": 0}

    def capricieuse():
        essais["n"] += 1
        if essais["n"] < 3:
            raise ConnectionResetError(54, "Connection reset by peer")
        return "contenu"

    check("rend le resultat apres deux echecs",
          lp.reessaie(capricieuse, essais=3, pause=0) == "contenu")
    check("s'arrete des que ca passe", essais["n"] == 3, essais["n"])

    def morte():
        raise ConnectionResetError(54, "Connection reset by peer")

    try:
        lp.reessaie(morte, essais=2, pause=0)
        check("releve l'erreur quand tout echoue", False, "aucune exception")
    except ConnectionResetError:
        check("releve l'erreur quand tout echoue", True)

    def bonne_du_premier_coup():
        essais["n"] += 1
        return 42
    essais["n"] = 0
    check("n'appelle qu'une fois si ca marche",
          lp.reessaie(bonne_du_premier_coup, essais=3, pause=0) == 42 and essais["n"] == 1)


def test_entete_md():
    print("entete_md")
    l = dict(LECON, duree_s=1280)
    t = "\n".join(lp.entete_md(l, mots=2400, frames=[]))
    check("frontmatter ferme", t.count("---") == 2, t[:80])
    check("type transcript", "type: transcript" in t)
    check("source nommee, pas Skool",
          'source: "La Meute — app.lameuteecom.com"' in t and "Skool" not in t)
    check("module en clair", 'module: "Google Ads"' in t)
    check("duree en hms", "duree: 00:21:20" in t, t)
    check("URL de la leçon, pas l'URL signee de la video",
          "app.lameuteecom.com/formation/" in t and "token=" not in t, t)
    check("tag de source", "la-meute-app" in t)
    check("leçon sans id : pas d'URL bidon",
          'source_url: ""' in "\n".join(lp.entete_md(dict(l, id=None), mots=1, frames=[])))
    check("compte de mots", "mots: 2400" in t)
    avec = "\n".join(lp.entete_md(l, mots=10, frames=[(3, "t000003.jpg")]))
    check("couche visuelle annoncee quand il y a des images",
          "1 images cles" in avec and "raw/la-meute-app/frames/" in avec, avec)
    check("pas de bloc visuel sans image", "images cles" not in t)


if __name__ == "__main__":
    for t in (test_norm_titre, test_slug_lecon, test_apparie_ancien, test_apparie_titre_proche, test_plan_doublon_interne, test_plan, test_choisit_variante, test_segments, test_reessaie, test_entete_md):
        t()
    print()
    if FAILED:
        print(f"{len(FAILED)} ECHEC(S) : " + ", ".join(FAILED))
        sys.exit(1)
    print("tout vert")
