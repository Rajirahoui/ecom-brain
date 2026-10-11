"""Economie unitaire Calinuage : coefficient et coffret.

L'entité est en franchise en base de TVA (article 293 B du CGI, confirmé par
Raji le 2026-10-01) : le prix affiché TTC est le montant encaissé, rien n'est
reversé. Le coefficient se calcule donc sur le prix affiché.
"""

TVA = 1.0
PANIER_MIN = 100.0


def coefficient(prix_vente_ttc, achat_livre):
    """Prix encaissé divisé par le coût d'achat livré."""
    return round((prix_vente_ttc / TVA) / achat_livre, 2)


def coffret(lignes):
    """Somme d'un coffret : prix, coût, coefficient, et panier >= 100 EUR."""
    prix = round(sum(l["prix"] for l in lignes), 2)
    cout = round(sum(l["cout"] for l in lignes), 2)
    return {
        "prix": prix,
        "cout": cout,
        "coefficient": (prix / TVA) / cout if cout else 0.0,
        "panier_ok": prix >= PANIER_MIN,
    }
