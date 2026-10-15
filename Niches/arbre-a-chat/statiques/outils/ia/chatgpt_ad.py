"""Génère une pub statique dans un onglet ChatGPT DÉDIÉ (jamais celui de Raji).

  python3 chatgpt_ad.py <id_onglet> <ref_mise_en_page> <ref_produit> <consigne.txt> <sortie.png>
"""
import sys
from pathlib import Path

sys.path.insert(0, "/Users/rajirahoui/Documents/Ecom Brain/_Scripts")
import chatgpt_img2img as M  # noqa: E402
import json, urllib.request  # noqa: E402

TID = sys.argv[1]


def mon_onglet(port=M.PORT):
    tabs = json.load(urllib.request.urlopen(f"http://127.0.0.1:{port}/json/list", timeout=8))
    return next(t for t in tabs if t["id"] == TID)


M.onglet_chatgpt = mon_onglet


def main(ref_page, ref_produit, consigne, sortie):
    chat = M.Chat()
    if not chat.connecte():
        raise SystemExit("ChatGPT non connecté dans cet onglet")
    chat.fil_neuf()
    chat.joindre([ref_page, ref_produit])
    chat.ecrire(Path(consigne).read_text(encoding="utf-8"))
    chat.envoyer(attendues=2)
    chat.attendre(0)
    chat = M.Chat()
    w, h, alt = chat.dernier_rendu(sortie)
    print(f"{sortie} {w}x{h}")


if __name__ == "__main__":
    main(*sys.argv[2:6])
