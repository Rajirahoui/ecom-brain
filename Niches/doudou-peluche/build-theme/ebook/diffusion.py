"""Circuit de diffusion du guide : la page du site et les deux blocs d'e-mail.

Rien ne part vers Shopify ici. Le thème en ligne est MAIN, donc tout push est public
à la seconde : ce module écrit des fichiers dans `ebook/sortie/`, Raji pousse après revue.

Le guide part avec les peluches seulement : la ligne bébé (langes, plaids, couvertures,
doudous plats) n'a ni rituel du soir ni enfant qui adopte. Le bloc teste donc le type
du produit, comme celui de Chateliers teste le type « Arbre » (`arbre-a-chat/build-theme/guide_email.py`).

Le guide est réservé aux clientes (Raji, 03/11) : le PDF ne se télécharge nulle part sur le site,
son seul lien part dans les deux e-mails de commande. Un fichier des Fichiers Shopify reste
servi à qui connaît son URL, on ne le verrouille pas sans app : il est donc déposé sous un nom
tiré au hasard, et son lien stable porte un jeton. Introuvable, pas protégé.

Les e-mails pointent ce lien, jamais le CDN : le jour où le PDF est remplacé, les e-mails déjà
partis continuent de mener au bon fichier.

La page est en noindex : `doudou-endormissement` et `laver-un-doudou`, publiés le 01/11,
tiennent déjà ce terrain, et une page de plus leur mangerait leurs mots-clés. Le noindex est posé
par `snippets/cl-meta.liquid`, dans le head : un `<meta robots>` écrit dans le corps d'une page
n'est pas lu par Google.

Le corps de la page est du HTML simple, sans Liquid : Shopify rend `page.content` tel quel, un
filtre `asset_url` y resterait du texte. L'image vient donc des Fichiers Shopify, et son URL est
passée par `ebook/mise_en_ligne.py`.

Usage : python3 ebook/diffusion.py   écrit la page et les deux blocs dans ebook/sortie/
"""
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
SORTIE = ICI / "sortie"
THEME_ASSETS = ICI.parent / "theme" / "assets"
APERCU = "guide-apercu.png"

CHEMIN_PDF = "/guide-7-premiers-jours-e397518fac9b08f7"
LIEN_PDF = "https://calinuage.com" + CHEMIN_PDF
LIEN_PAGE = "https://calinuage.com/pages/guide-7-premiers-jours"
CONTACT = "contact@calinuage.com"
# Le bon de 5 euros, cree le 03/11. Code volontairement illisible : un « MERCI5 » se tape
# au hasard, et le bon est reserve a celles qui ont commande.
# Raji, 07/12 : le bon part des 2 peluches dans la commande (cl_peluches, somme des quantites).
CODE_BON = "MERCI5-TSW8X52A"

DEBUT = "{% comment %} CALINUAGE guide debut : pose par ebook/diffusion.py {% endcomment %}"
FIN = "{% comment %} CALINUAGE guide fin {% endcomment %}"

# Chaque gabarit Shopify expose ses propres variables. « Confirmation d'expedition »
# n'a ni subtotal_line_items ni resume de commande : y reprendre la boucle du gabarit
# de commande laisserait cl_guide a faux et le bloc invisible, sans la moindre erreur.
GABARITS = {
    "commande": dict(
        titre="Votre guide « Les 7 premiers jours »",
        phrase="Un geste par jour pour que la peluche devienne la sienne. Vous pouvez le lire "
               "dès maintenant, avant l’arrivée du colis.",
        boucle="{% for line in subtotal_line_items %}",
        type_ligne="line.product.type",
        ou_coller="Paramètres > Notifications > Confirmation de commande > Modifier le code, "
                  "juste avant la ligne « <h3>Résumé de la commande</h3> ».",
    ),
    "expedition": dict(
        titre="Le guide « Les 7 premiers jours » vous attend",
        phrase="La peluche arrive. Le guide donne les sept gestes des premiers jours, à lire "
               "avant de la donner.",
        boucle="{% for line in fulfillment.fulfillment_line_items %}",
        type_ligne="line.line_item.product.type",
        ou_coller="Paramètres > Notifications > Confirmation d’expédition > Modifier le code, "
                  "juste avant la ligne « {% for line in fulfillment.fulfillment_line_items %} » "
                  "qui ouvre la liste des articles expédiés.",
    ),
}


def ou_coller(gabarit):
    """Où Raji colle ce bloc. Aucune API n'écrit les gabarits de notification."""
    return GABARITS[gabarit]["ou_coller"]


def bloc_email(gabarit):
    """Le bloc Liquid à coller dans une notification, marqueurs compris."""
    conf = GABARITS[gabarit]
    titre, phrase = conf["titre"], conf["phrase"]
    return DEBUT + f"""
{{% assign cl_guide = false %}}{{% assign cl_peluches = 0 %}}
{conf["boucle"]}
  {{% if {conf["type_ligne"]} contains 'Peluche' %}}{{% assign cl_guide = true %}}{{% assign cl_peluches = cl_peluches | plus: line.quantity %}}{{% endif %}}
{{% endfor %}}
{{% if cl_guide %}}
          <table class="row section">
  <tr>
    <td class="section__cell">
      <center>
        <table class="container">
          <tr>
            <td>
              <h3>{titre}</h3>
              <p>{phrase}</p>
              <table class="button main-action-cell" style="margin-top: 20px;">
                <tr>
                  <td class="button__cell"><a href="{LIEN_PDF}" class="button__text">Télécharger le guide (PDF)</a></td>
                </tr>
              </table>
              <p style="margin-top: 20px;">Ce lien est le vôtre, gardez-le : le guide n'est pas en téléchargement sur le site.</p>
              {{% if cl_peluches >= 2 %}}<p style="margin-top: 20px;">Et votre bon de 5 €, à saisir au panier sur votre prochaine commande : <strong>{CODE_BON}</strong></p>{{% endif %}}
            </td>
          </tr>
        </table>
      </center>
    </td>
  </tr>
</table>
{{% endif %}}
""" + FIN + "\n\n"


def texte_page():
    """Le texte client de la page, isolé pour que le gate de copy puisse le lire."""
    return ("Un geste par jour pour que la peluche devienne la sienne. Sept repères courts, "
            "de la découverte du paquet au premier bain, plus un mémo à garder sur votre "
            "téléphone. Le guide est réservé à nos clientes : il part par e-mail avec la commande, "
            "il ne se télécharge pas ici. Voici deux de ses pages. Une question sur votre "
            "enfant ou sur le modèle reçu, écrivez-nous.")


def page_html(url_apercu):
    """Le corps de la page /pages/guide-7-premiers-jours. Le thème pose le titre et le fil."""
    return f"""<p>{texte_page()}</p>
<p><img src="{url_apercu}" alt="Deux pages du guide Les 7 premiers jours" width="1000" height="704" loading="lazy" decoding="async"></p>
<p><strong>Comment le recevoir :</strong> commandez une peluche. Le lien du PDF vous est envoyé
par e-mail, avec la confirmation de commande, puis avec l'expédition.</p>
<p>Une question ? <a href="mailto:{CONTACT}">{CONTACT}</a></p>
"""


if __name__ == "__main__":
    SORTIE.mkdir(parents=True, exist_ok=True)
    (SORTIE / "page-guide-7-premiers-jours.html").write_text(
        page_html("https://cdn.shopify.com/.../guide-apercu.png"), encoding="utf-8")
    for nom in GABARITS:
        (SORTIE / f"bloc-email-{nom}.liquid").write_text(bloc_email(nom), encoding="utf-8")
    for f in sorted(SORTIE.iterdir()):
        print("écrit", f)
    print()
    for nom in GABARITS:
        print(f"bloc-email-{nom}.liquid  ->  {ou_coller(nom)}")
