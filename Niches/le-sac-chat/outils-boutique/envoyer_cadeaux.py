"""Envoie les cadeaux promis par le bloc « Inclus avec votre sac » des fiches produit.

Pour chaque commande payée qui contient un sac et qui n'a pas encore été servie :
  1. crée une carte cadeau Shopify de 20 €, au nom du client, valable 1 an ;
  2. Shopify l'envoie par e-mail au client, avec un message qui donne le lien de l'ebook
     (le-sac-chat.com/ebook-offert, redirection vers le PDF dans Contenu > Fichiers) ;
  3. pose l'étiquette `cadeaux-envoyes` sur la commande.
Si une commande servie est ensuite annulée ou remboursée en entier, la carte est désactivée
et la commande reçoit l'étiquette `cadeaux-annules`. Le bloc des fiches l'annonce.

Seules comptent les commandes passées après la mise en ligne du bloc (date dans cadeaux-etat.json).
État et journal (cadeaux-envoyes.jsonl) : ~/.claude/lesacchat/cadeaux/. launchd lance la copie de ce
dossier-là (hors du Bureau, que macOS protège) : après une modification ici, recopier les deux fichiers
envoyer_cadeaux.py et admin.py dans ~/.claude/lesacchat/cadeaux/.

Usage :
    python3 envoyer_cadeaux.py            # aperçu, rien n'est créé
    python3 envoyer_cadeaux.py --ecrire   # crée les cartes, Shopify envoie les e-mails
Lancé toutes les 15 minutes par ~/Library/LaunchAgents/com.lesacchat.cadeaux.plist.
"""
import datetime
import json
import os
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
# État et journal au même endroit, que le script tourne depuis le vault ou depuis la copie de launchd.
DOSSIER = os.path.expanduser("~/.claude/lesacchat/cadeaux")
ETAT = os.path.join(DOSSIER, "cadeaux-etat.json")
JOURNAL = os.path.join(DOSSIER, "cadeaux-envoyes.jsonl")

MONTANT = "20.00"
VALIDITE_JOURS = 365
# Gabarits des fiches qui affichent le bloc (snippets/cadeaux-inclus.liquid). Un sac = une fiche sur l'un d'eux.
GABARITS_SACS = {
    "kit-demo", "sac-a-dos-2-chat", "sac-a-dos-extensible", "sac-a-dos-pour-chat-2", "sac-a-dos-pour-chaton",
    "sac-avions-voyage", "sac-dos-exten-1", "sac-dos-pliable", "sac-extentible-avion", "sac-pour-2-chat",
    "sac-transport-avion-soupl", "sac-voyage", "transport-extensible", "sac-bandouliere-bleu",
}
MESSAGE = ("Merci pour votre commande ! Voici votre carte cadeau de 20 €, valable 1 an sur le-sac-chat.com. "
           "Votre ebook offert : le-sac-chat.com/ebook-offert")
PAYEE = {"PAID", "PARTIALLY_REFUNDED"}
REMBOURSEE = {"REFUNDED", "VOIDED"}


def a_droit_aux_cadeaux(commande, gabarits_sacs=GABARITS_SACS):
    if commande.get("test") or commande.get("cancelledAt"):
        return False
    if commande.get("displayFinancialStatus") not in PAYEE:
        return False
    if "cadeaux-envoyes" in (commande.get("tags") or []):
        return False
    client = commande.get("customer") or {}
    if not client.get("id") or not client.get("email"):
        return False
    return any(((li.get("product") or {}).get("templateSuffix") or "") in gabarits_sacs
               for li in commande["lineItems"]["nodes"])


def a_annuler(commande):
    tags = commande.get("tags") or []
    if "cadeaux-envoyes" not in tags or "cadeaux-annules" in tags:
        return False
    return bool(commande.get("cancelledAt")) or commande.get("displayFinancialStatus") in REMBOURSEE


def _depuis():
    if os.path.exists(ETAT):
        return json.load(open(ETAT, encoding="utf-8"))["depuis"]
    depuis = datetime.datetime.now(datetime.timezone.utc).replace(microsecond=0).isoformat()
    os.makedirs(DOSSIER, exist_ok=True)
    json.dump({"depuis": depuis}, open(ETAT, "w", encoding="utf-8"))
    return depuis


def _commandes(gql, requete):
    q = """query($c:String,$q:String){ orders(first:50, after:$c, query:$q, sortKey:CREATED_AT){ pageInfo{hasNextPage endCursor}
      nodes{ id name createdAt test cancelledAt displayFinancialStatus tags
        customer{ id email firstName }
        lineItems(first:30){ nodes{ product{ handle templateSuffix } } } } } }"""
    out, c = [], None
    while True:
        d = gql(q, {"c": c, "q": requete})["orders"]
        out += d["nodes"]
        if not d["pageInfo"]["hasNextPage"]:
            return out
        c = d["pageInfo"]["endCursor"]


def _noter(ligne):
    os.makedirs(DOSSIER, exist_ok=True)
    with open(JOURNAL, "a", encoding="utf-8") as j:
        j.write(json.dumps(ligne, ensure_ascii=False) + "\n")


def _carte_de(commande_id):
    if not os.path.exists(JOURNAL):
        return None
    for l in open(JOURNAL, encoding="utf-8"):
        x = json.loads(l)
        if x.get("commande_id") == commande_id and x.get("carte"):
            return x["carte"]
    return None


def main(ecrire):
    sys.path.insert(0, ICI)
    from admin import gql
    depuis = _depuis()
    commandes = _commandes(gql, f"created_at:>='{depuis}'")
    maintenant = datetime.datetime.now(datetime.timezone.utc)
    for c in commandes:
        if a_droit_aux_cadeaux(c):
            print(f"{c['name']} : carte de {MONTANT} € + ebook pour {c['customer']['email']}")
            if not ecrire:
                continue
            d = gql("""mutation($i:GiftCardCreateInput!){ giftCardCreate(input:$i){ giftCard{ id lastCharacters expiresOn } userErrors{ field message code } } }""",
                    {"i": {"initialAmount": {"amount": MONTANT, "currencyCode": "EUR"},
                           "customerId": c["customer"]["id"],
                           "expiresOn": (maintenant + datetime.timedelta(days=VALIDITE_JOURS)).date().isoformat(),
                           "note": f"Offerte avec la commande {c['name']} (bloc « Inclus avec votre sac »)",
                           "recipientAttributes": {"id": c["customer"]["id"],
                                                   "preferredName": c["customer"].get("firstName") or "",
                                                   "message": MESSAGE,
                                                   "sendNotificationAt": (maintenant + datetime.timedelta(minutes=1)).isoformat()}}})["giftCardCreate"]
            if d["userErrors"] or not d["giftCard"]:
                print("   ERREUR :", d["userErrors"])
                continue
            gql("""mutation($id:ID!,$t:[String!]!){ tagsAdd(id:$id, tags:$t){ userErrors{ message } } }""",
                {"id": c["id"], "t": ["cadeaux-envoyes"]})
            _noter({"date": maintenant.isoformat(), "commande": c["name"], "commande_id": c["id"],
                    "client": c["customer"]["id"], "carte": d["giftCard"]["id"],
                    "fin_carte": d["giftCard"]["lastCharacters"], "expire": d["giftCard"]["expiresOn"]})
            print("   carte créée, e-mail programmé")
        elif a_annuler(c):
            carte = _carte_de(c["id"])
            print(f"{c['name']} : annulée ou remboursée, carte {carte} à désactiver")
            if not ecrire or not carte:
                continue
            d = gql("""mutation($id:ID!){ giftCardDeactivate(id:$id){ giftCard{ id enabled } userErrors{ message } } }""",
                    {"id": carte})["giftCardDeactivate"]
            gql("""mutation($id:ID!,$t:[String!]!){ tagsAdd(id:$id, tags:$t){ userErrors{ message } } }""",
                {"id": c["id"], "t": ["cadeaux-annules"]})
            _noter({"date": maintenant.isoformat(), "commande": c["name"], "commande_id": c["id"],
                    "carte_desactivee": carte, "erreurs": d["userErrors"]})


if __name__ == "__main__":
    main("--ecrire" in sys.argv)
