#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Verifie le JSON-LD Produit de la fiche.

La page promet trente jours satisfait ou rembourse, port compris. Le schema
doit dire la meme chose : Merchant Center compare les deux et refuse la
contradiction.
"""
import sys
from pathlib import Path

S = (Path(__file__).parent / "snippets" / "ch-schema.liquid").read_text(encoding="utf-8")

ATTENDU = [
    ('"merchantReturnDays": 30', "la fenetre de retour doit dire 30 jours, comme la page"),
    ("schema.org/FreeReturn", "le retour est annonce port compris sur la page"),
    ('"@type": "OfferShippingDetails"', "shippingDetails manque, Merchant Center le demande"),
    ('"priceValidUntil"', "priceValidUntil manque"),
    ("incompletes contains page.handle", "les pages legales encore en variables doivent etre noindex"),
    ("pol_incompletes contains fin_chemin", "les policies encore en variables doivent etre noindex"),
    ("for img in product.images limit: 4", "le Product doit pousser plusieurs images"),
    ('"url": {{ p.url | prepend: shop.url | json }}\n      }', "les items de collection doivent etre des URL seules"),
    ("collection.metafields.custom.faq.value", "la collection doit lire sa FAQ dans custom.faq, jamais dans le corps"),
    ('"@type": "FAQPage"', "FAQPage attendu (collections depuis le 2026-11-08, articles via ch-article)"),
]
INTERDIT = [
    ('"merchantReturnDays": 14', "contredit les 30 jours de la page"),
    ("ReturnFeesCustomerResponsibility", "contredit le port compris de la page"),
    ('"name": {{ p.title | json }}', "Product imbrique dans l'ItemList : Google l'evalue en fiche marchand incomplete"),
]


def main():
    rate = 0
    for aiguille, pourquoi in ATTENDU:
        if aiguille in S:
            print(f"  ok    present : {aiguille}")
        else:
            rate += 1
            print(f"  RATE  attendu absent : {aiguille} ({pourquoi})")
    for aiguille, pourquoi in INTERDIT:
        if aiguille in S:
            rate += 1
            print(f"  RATE  interdit present : {aiguille} ({pourquoi})")
        else:
            print(f"  ok    absent : {aiguille}")
    total = len(ATTENDU) + len(INTERDIT)
    print(f"{total - rate}/{total} checks passes")
    return 1 if rate else 0


if __name__ == "__main__":
    sys.exit(main())
