"""Circuit de diffusion du guide : la page du site et les deux blocs d'e-mail.

Rien ne part vers Shopify ici. Le thème en ligne est MAIN, donc tout push est public
à la seconde : ce module écrit des fichiers dans `ebook/sortie/`, Raji pousse après revue.

Le guide part avec les peluches seulement : la ligne bébé (langes, plaids, couvertures,
doudous plats) n'a ni rituel du soir ni enfant qui adopte. Le bloc teste donc le type
du produit, comme celui de Chateliers teste le type « Arbre » (`arbre-a-chat/build-theme/guide_email.py`).

Les e-mails pointent `calinuage.com/guide-pdf`, jamais le CDN : le jour où le PDF est
remplacé, les e-mails déjà partis continuent de mener au bon fichier.

La page est en noindex : `doudou-endormissement` et `laver-un-doudou`, publiés le 01/11,
tiennent déjà ce terrain, et une page de plus leur mangerait leurs mots-clés.

Usage : python3 ebook/diffusion.py   écrit la page et les deux blocs dans ebook/sortie/
"""
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
SORTIE = ICI / "sortie"
THEME_ASSETS = ICI.parent / "theme" / "assets"
APERCU = "guide-apercu.png"

LIEN_PDF = "https://calinuage.com/guide-pdf"
LIEN_PAGE = "https://calinuage.com/pages/guide-7-premiers-jours"
CONTACT = "contact@calinuage.com"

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
{{% assign cl_guide = false %}}
{conf["boucle"]}
  {{% if {conf["type_ligne"]} contains 'Peluche' %}}{{% assign cl_guide = true %}}{{% endif %}}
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
              <p style="margin-top: 20px;">Il se lit aussi <a href="{LIEN_PAGE}">en ligne</a>.</p>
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
            "téléphone. Le guide est offert avec chaque peluche, et il se lit ici sans rien donner "
            "en échange. Une question sur votre enfant ou sur le modèle reçu, écrivez-nous.")


def page_liquid():
    """La page /pages/guide-7-premiers-jours, en noindex."""
    return f"""{{% comment %}} CALINUAGE guide, page produite par ebook/diffusion.py. Ne pas editer a la main. {{% endcomment %}}
<meta name="robots" content="noindex, follow">
<div class="cn" style="max-width: 760px; margin: 0 auto; padding: 48px 20px 64px;">
  <div style="font-size: 12px; font-weight: 800; letter-spacing: .14em; color: #3D6A8E;">LE GUIDE OFFERT</div>
  <h1 class="serif" style="font-size: 40px; line-height: 1.12; margin: 14px 0 18px; color: #273444;">Les 7 premiers jours</h1>
  <p style="font-size: 18px; line-height: 1.6; color: #273444;">{texte_page()}</p>
  <img src="{{{{ 'guide-apercu.png' | asset_url }}}}" alt="Deux pages du guide Les 7 premiers jours" width="760" height="420" loading="lazy" decoding="async" style="width: 100%; height: auto; border-radius: 20px; margin: 28px 0; display: block;">
  <a class="btn" href="{LIEN_PDF}" style="background: #3D6A8E; color: #ffffff; text-decoration: none;">Télécharger le guide (PDF)</a>
  <p style="font-size: 15px; color: #273444; opacity: .8; margin-top: 28px;">Une question ? <a href="mailto:{CONTACT}" style="color: #3D6A8E;">{CONTACT}</a></p>
</div>
"""


if __name__ == "__main__":
    SORTIE.mkdir(parents=True, exist_ok=True)
    (SORTIE / "page-guide-7-premiers-jours.liquid").write_text(page_liquid(), encoding="utf-8")
    for nom in GABARITS:
        (SORTIE / f"bloc-email-{nom}.liquid").write_text(bloc_email(nom), encoding="utf-8")
    for f in sorted(SORTIE.iterdir()):
        print("écrit", f)
    print()
    for nom in GABARITS:
        print(f"bloc-email-{nom}.liquid  ->  {ou_coller(nom)}")
