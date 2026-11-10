"""Tests du choix des commandes qui reçoivent les cadeaux. Lancer : python3 test_cadeaux.py"""
from envoyer_cadeaux import a_droit_aux_cadeaux, a_annuler, MESSAGE

SACS = {"sac-a-dos-pour-chat-2", "sac-bandouliere-bleu"}

def commande(**k):
    base = {"test": False, "cancelledAt": None, "displayFinancialStatus": "PAID", "tags": [],
            "customer": {"id": "gid://shopify/Customer/1", "email": "a@b.fr", "firstName": "Léa"},
            "lineItems": {"nodes": [{"product": {"handle": "sac-a-dos-ventile-pour-chat", "templateSuffix": "sac-a-dos-pour-chat-2"}}]}}
    base.update(k)
    return base

def test_commande_payee_avec_un_sac():
    assert a_droit_aux_cadeaux(commande(), SACS)

def test_accessoire_seul_exclu():
    c = commande(lineItems={"nodes": [{"product": {"handle": "spray-calmant-pour-chat", "templateSuffix": None}}]})
    assert not a_droit_aux_cadeaux(c, SACS)

def test_deja_servie_test_annulee_ou_non_payee_exclues():
    assert not a_droit_aux_cadeaux(commande(tags=["cadeaux-envoyes"]), SACS)
    assert not a_droit_aux_cadeaux(commande(test=True), SACS)
    assert not a_droit_aux_cadeaux(commande(cancelledAt="2026-11-02T10:00:00Z"), SACS)
    assert not a_droit_aux_cadeaux(commande(displayFinancialStatus="PENDING"), SACS)

def test_sans_client_exclue():
    assert not a_droit_aux_cadeaux(commande(customer=None), SACS)

def test_remboursement_annule_la_carte():
    assert a_annuler(commande(tags=["cadeaux-envoyes"], displayFinancialStatus="REFUNDED"))
    assert a_annuler(commande(tags=["cadeaux-envoyes"], cancelledAt="2026-11-02T10:00:00Z"))
    assert not a_annuler(commande(tags=["cadeaux-envoyes"]))
    assert not a_annuler(commande(tags=["cadeaux-envoyes", "cadeaux-annules"], displayFinancialStatus="REFUNDED"))

def test_message_court_et_lien_ebook():
    assert len(MESSAGE) <= 200 and "le-sac-chat.com/ebook-offert" in MESSAGE and "—" not in MESSAGE

if __name__ == "__main__":
    for nom, f in list(globals().items()):
        if nom.startswith("test_"):
            f(); print("OK", nom)
