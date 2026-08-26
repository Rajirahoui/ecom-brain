#!/usr/bin/env python3
"""Tests de _Scripts/lameute_enum.py — lire le curriculum dans la charge RSC.

Lancer : python3 _Scripts/test_lameute_enum.py
Zero dependance externe.

La plateforme est un Next.js : tout le curriculum (23 modules, 312 leçons) est
serialise dans le payload RSC de N'IMPORTE QUELLE page de leçon. On n'appelle
donc aucune API : on decoupe des objets JSON dans un flux texte. Ce decoupage
est la seule partie fragile — c'est elle qu'on teste.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import lameute_enum as le  # noqa: E402

FAILED = []


def check(nom, condition, detail=""):
    if condition:
        print(f"  ok   {nom}")
    else:
        FAILED.append(nom)
        print(f"  ECHEC {nom} {detail}")


# Extrait fidele de la charge : du bruit, un module, ses leçons, du bruit.
FLUX = (
    'a:["$","div",null,{"className":"x"}]\n'
    '3:{"modules":[{"id":"f2bdaaa7-0955-445e-8c06-c18a4566b210","title":"Google Ads",'
    '"displayOrder":16,"isRequiredUnlock":false,"lessons":['
    '{"id":"be18bf3f","title":"1. Google Ads, c\'est quoi ?","displayOrder":0,'
    '"sectionTitle":null,"bunnyVideoId":"6f68a4d0","isTextLesson":false,'
    '"isQuizLesson":false,"durationSeconds":null,"createdAt":"$D2026-08-12T21:38:27.777Z"},'
    '{"id":"de95b94c","title":"2. Pourquoi utiliser Google Ads","displayOrder":1,'
    '"sectionTitle":null,"bunnyVideoId":"c0ba393f","isTextLesson":false,'
    '"isQuizLesson":false,"durationSeconds":null,"createdAt":"$D2026-08-12T21:39:00.000Z"}]},'
    '{"id":"25877001","title":"Retargeting","displayOrder":22,"isRequiredUnlock":false,'
    '"lessons":[{"id":"05a4b209","title":"1. Vidéo #1","displayOrder":0,'
    '"sectionTitle":null,"bunnyVideoId":"aaa","isTextLesson":false,'
    '"isQuizLesson":false,"durationSeconds":null,"createdAt":"$D2026-08-12T21:40:00.000Z"}]}]}\n'
    'b:["$","span",null,{"children":"fin"}]\n'
)


def test_modules_depuis_flux():
    print("modules_depuis_flux")
    mods = le.modules_depuis_flux(FLUX)
    check("les deux modules sortent", [m["title"] for m in mods] == ["Google Ads", "Retargeting"],
          [m.get("title") for m in mods])
    check("tries par displayOrder", [m["displayOrder"] for m in mods] == [16, 22])
    check("les leçons suivent leur module", len(mods[0]["lessons"]) == 2)
    check("le bruit autour n'entre pas", all("children" not in m for m in mods))
    check("dedoublonne un module vu deux fois",
          len(le.modules_depuis_flux(FLUX + FLUX)) == 2)
    check("flux sans module = liste vide", le.modules_depuis_flux("rien du tout") == [])


def test_aplatis():
    print("aplatis")
    lecons = le.aplatis(le.modules_depuis_flux(FLUX))
    check("une ligne par leçon", len(lecons) == 3, len(lecons))
    l = lecons[0]
    check("porte le module et son rang",
          l["module"] == "Google Ads" and l["module_ordre"] == 16, l)
    check("porte le rang de la leçon", l["order"] == 0)
    check("porte l'id bunny", l["bunny"] == "6f68a4d0")
    check("duree encore inconnue a ce stade", l["duree_s"] is None)
    check("URL video pas encore signee", l["url"] is None)


def test_duree_depuis_playlist():
    print("duree_depuis_playlist")
    m3u8 = ("#EXTM3U\n#EXT-X-VERSION:3\n#EXT-X-TARGETDURATION:6\n"
            "#EXTINF:6.000,\nseg0.ts\n#EXTINF:6.000,\nseg1.ts\n"
            "#EXTINF:2.360,\nseg2.ts\n#EXT-X-ENDLIST\n")
    check("somme des EXTINF arrondie", le.duree_depuis_playlist(m3u8) == 14, le.duree_depuis_playlist(m3u8))
    check("playlist maitre (sans EXTINF) = inconnu",
          le.duree_depuis_playlist("#EXTM3U\n#EXT-X-STREAM-INF:BANDWIDTH=1\n360p/video.m3u8\n") is None)


def test_url_variante():
    print("url_variante")
    u = ("https://vz-b6c540eb-5ce.b-cdn.net/6f68a4d0/playlist.m3u8"
         "?token=HS256-abc&token_path=%2F6f68a4d0%2F&expires=1787715202")
    v = le.url_variante(u, "240p")
    check("pointe la variante", v.startswith("https://vz-b6c540eb-5ce.b-cdn.net/6f68a4d0/240p/video.m3u8"), v)
    check("garde la signature", "token=HS256-abc" in v and "expires=1787715202" in v, v)


if __name__ == "__main__":
    for t in (test_modules_depuis_flux, test_aplatis, test_duree_depuis_playlist, test_url_variante):
        t()
    print()
    if FAILED:
        print(f"{len(FAILED)} ECHEC(S) : " + ", ".join(FAILED))
        sys.exit(1)
    print("tout vert")
