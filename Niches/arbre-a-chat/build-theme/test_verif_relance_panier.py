#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""La lecture d'un panier Storefront : qui a gagne, le code ou l'offre."""
from verif_relance_panier import lire_panier

PANIER_CODE = {
    "cost": {"subtotalAmount": {"amount": "199.0"}, "totalAmount": {"amount": "179.1"}},
    "discountCodes": [{"code": "OCTOBRE10", "applicable": True}],
    "discountAllocations": [{"discountedAmount": {"amount": "19.9"}, "code": "OCTOBRE10"}],
}
PANIER_OFFRE = {
    "cost": {"subtotalAmount": {"amount": "199.0"}, "totalAmount": {"amount": "189.0"}},
    "discountCodes": [{"code": "OCTOBRE10", "applicable": False}],
    "discountAllocations": [{"discountedAmount": {"amount": "10.0"}, "title": "CH-OFFRE-dix-des-cent-vingt"}],
}


def test_le_code_applique_se_lit():
    p = lire_panier(PANIER_CODE)
    assert p == {"sous_total": 199.0, "total": 179.1, "code_applique": True, "remises": ["OCTOBRE10"]}


def test_le_code_refuse_se_lit_et_l_offre_reste():
    p = lire_panier(PANIER_OFFRE)
    assert p["code_applique"] is False
    assert p["remises"] == ["CH-OFFRE-dix-des-cent-vingt"]
    assert p["total"] == 189.0
