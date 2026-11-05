#!/usr/bin/env python3
"""Passe les cartes relevees dans la grille Calinuage et rend les candidats.

Grille (selection_finale.md du 16/10) : coefficient = vente / (achat + port), seuil 2,5.
Port : 1,99 € sous le seuil de gratuite de 10 €, 0 au-dessus.
Deux refus durs avant tout chiffre : la licence (contrefacon, veto HALAL) et le format
(porte-cles, coussin, jouet POUR chien : la requete FR « peluche chien » en est pleine).
"""
import json, glob, re, sys

SEUIL = 2.5
PORT = 1.99
GRATUIT_DES = 10.0
PRIX_VENTE = {"30cm": 24.90, "haut": 29.90}

LICENCE = r"pokemon|pokémon|umbreon|disney|stitch|labubu|miffy|jellycat|sanrio|kuromi|hello kitty|ratthew|digital circus|pip et posy|anime|cosplay|garfield|totoro|bubu|dudu|sonic|mario|barbapapa|moana|pochita|buzz|gravity falls|chainsaw|blackpink|born pink|squishmallow|incroyables? (jouets|peluches) num|digital circus|movie merchandise|walten files|avengers|gashapon|boîte aveugle|boite aveugle|rement|ikimon|bjd|ikea|djungelskog|kaloo|histoire d'ours|doudou et compagnie"
FORMAT = r"porte-cl|porte cl|keychain|étui|etui à|chauffe-main|oreiller|coussin|pillow|cushion|déguisement|bandeau|marionnette|pendentif|épingle|sac à|handbag|chausson|pantoufle|slipper|trousse|sac de rangement|bouquet|lampe|veilleuse"
POUR_CHIEN = r"jouet pour chien|jouets pour chien|à mâcher|a macher|qui couine|dentition|animaux de compagnie|pour chats|pour chien en peluche|anti-?ennui|interactif.{0,20}chien|dog chew|squeaky"

ANIMAUX = {
    "renard": r"\brenard|\bfox\b",
    "chien": r"\bchien\b|\bdog\b|husky|corgi|shiba|teckel|border collie|labrador|chiot|puppy|westie",
    "lapin": r"\blapin|\bbunny\b|\brabbit\b|usagi",
}


def port(prix):
    return 0.0 if prix >= GRATUIT_DES else PORT


def coefficient(prix, vente):
    return round(vente / (prix + port(prix)), 2)


def refus(titre, texte=""):
    t = (titre + " " + texte).lower()
    if re.search(LICENCE, t):
        return "licence"
    if re.search(POUR_CHIEN, t):
        return "jouet pour chien"
    if re.search(FORMAT, t):
        return "format"
    return None


def animal(titre):
    t = titre.lower()
    return [a for a, rx in ANIMAUX.items() if re.search(rx, t)]


def charger():
    vus = {}
    for f in sorted(glob.glob("recherches-*.json")):
        for lot in json.load(open(f))["lots"]:
            if lot["requete"] == "phone case":
                continue
            for a in lot["articles"]:
                a["requete"] = lot["requete"]
                vus.setdefault(a["id"], a)
    return list(vus.values())


def _controle():
    assert port(5.0) == PORT and port(12.0) == 0.0
    assert coefficient(7.97, 24.90) == 2.5, coefficient(7.97, 24.90)
    assert refus("Porte-clés queue renard") == "format"
    assert refus("Jouet pour chien en peluche qui couine") == "jouet pour chien"
    assert refus("Peluche Pokémon lapin") == "licence"
    assert refus("Peluche renard couché 30 cm") is None
    assert animal("Peluche husky réaliste") == ["chien"]


if __name__ == "__main__":
    _controle()
    arts = charger()
    print(f"{len(arts)} cartes uniques relevees\n")
    for cible in ANIMAUX:
        lignes = []
        for a in arts:
            if cible not in animal(a["titre"]):
                continue
            p = a["prix"] and float(a["prix"].replace(",", "."))
            r = refus(a["titre"], a.get("texte", ""))
            c = coefficient(p, PRIX_VENTE["30cm"]) if p else None
            ch = coefficient(p, PRIX_VENTE["haut"]) if p else None
            lignes.append((r, -(c or 0), a, p, c, ch))
        lignes.sort(key=lambda x: (x[0] is not None, x[1]))
        gardes = [l for l in lignes if l[0] is None and l[4] and l[4] >= SEUIL]
        print(f"===== {cible} : {len(lignes)} cartes, {len(gardes)} passent la grille")
        for r, _, a, p, c, ch in lignes:
            tag = r or (f"OK coef {c}" if c and c >= SEUIL else f"coef {c} < {SEUIL}" if c else "prix absent")
            if r is None:
                print(f"  [{tag:<16}] {a['id']} {str(p):>6} € (coef 29,90 : {ch})  ventes={a['ventes']}  {a['titre'][:88]}")
        print()
