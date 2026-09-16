# -*- coding: utf-8 -*-
"""Construit les 7 pages legales FR d'Estrora depuis raw/pages-legales-fr/.
Applique les corrections du gabarit 03_.../Pages legales (gabarits FR) SS2 et SS4,
plus l'adaptation entite belge (BCE au lieu de SIRET)."""
import re, os, json, html

RAW = "/Users/redle/Desktop/Ecom Brain/raw/pages-legales-fr"
OUT = "/tmp/claude-501/-Users-redle-Desktop-Ecom-Brain/08f1e87c-4f63-4976-b32b-f0a85cb80a3b/scratchpad/pages"
os.makedirs(OUT, exist_ok=True)

NOM_SITE  = "Estrora"
SOCIETE   = "Estrora"
URL       = "https://estrora.com"
EMAIL     = "contact@estrora.com"
ADRESSE   = "Rue des Eburons 66, Boîte 01, 4000 Liège, Belgique"
EXPLOITANT = "Reda Tahraoui"
PAYS      = "France, Belgique"
RETRACT   = "14"

# emplacements qui restent ouverts : donnee reelle inconnue, jamais inventee
V_BCE   = "{NUMERO_ENTREPRISE_BCE — À REMPLIR}"
V_TVA   = "{NUMERO_TVA — À REMPLIR}"
V_RESP  = "Reda Tahraoui"
V_DPO   = "Reda Tahraoui"
V_TEL   = "0467079575"
V_HOR   = "du lundi au vendredi, de 9h à 18h"
V_PREP  = "1 à 2"
V_ACH   = "1 à 7"
V_TOT   = "2 à 9"
V_CUT   = "{HEURE_CUTOFF — À REMPLIR}"
V_ADRET = "Estrora — Reda Tahraoui, Rue des Eburons 66, Boîte 01, 4000 Liège, Belgique"
V_MED   = "{MEDIATEUR — ADHESION NON SOUSCRITE, LIGNE A COMPLETER AVANT LIVE}"

def strip_front(t):
    t = re.sub(r"^---\n.*?\n---\n", "", t, flags=re.S)
    return re.sub(r"^>\s*Extraction verbatim.*?\n", "", t, flags=re.M)

SUBS = [
    # --- corrections du 2026-09-07, AVANT les regles generiques ---
    # pas de quantite maximale : la clause garde sa fonction, sans chiffre invente
    (r"en quantités importantes et comportant plus de \[Nombre maximum d.articles\]",
     "en quantités manifestement incompatibles avec un usage personnel"),
    # modification (5-2) et annulation (5-3) : le delai generique valait 14 jours,
    # incompatible avec une expedition sous 1 a 2 jours ouvres
    (r"\[Nombre de jours\] au moins avant", "avant"),
    # moyens de paiement : aucune passerelle n'est activee, on n'en promet aucun
    (r"\[Autres moyens de paiement\]",
     "Les moyens de paiement effectivement disponibles sont ceux affichés au moment du règlement."),
    # article 8 : la liste des pays doit etre celle du parametrage de livraison
    (r"livrés en France métropolitaine et à l.international",
     "livrés en France et en Belgique"),
    # article 10 : contredisait la politique de retour, ou les frais sont a notre charge
    (r"les frais de retour restant à la charge du Client",
     "les frais de retour étant à la charge du Vendeur"),
    # l'editeur est une personne physique ; ces deux tournures passent AVANT les regles generiques
    (r"\[Nom du site\] édité par \[Nom de la société\]",
     NOM_SITE + ", nom commercial exploité par " + EXPLOITANT + " (personne physique)"),
    (r"Le responsable publication est une personne morale\.",
     "Le responsable de la publication est une personne physique."),
    # identite
    (r"\[Nom de la société\]|\[Nom de société\]", SOCIETE),
    (r"\[Nom du [Ss]ite\]", NOM_SITE),
    (r"\[URL du site\]|\[URL site web\]", URL),
    (r"\[Adresse (?:de la )?société\]|\[adresse société\]", ADRESSE),
    (r"\[Code Postal et Ville\]", "4000 Liège"),
    (r"\[contact@entreprise\.com\]|\[contact@entreprise\.fr\]|\[contact@email\.com\]|"
     r"\[contact@tonentreprise\.com\]|\[Email pro de la boutique\]|contact@horlogeavenue\.com", EMAIL),
    (r"\[Prénom et Nom\]|\[Prénom Nom\]", V_RESP),
    (r"\[Téléphone\]|\[téléphone\]|\[Numéro tel\]", V_TEL),
    # entite belge : pas de SIRET, pas de RCS, pas de capital
    (r"Capital social\s*:\s*\[[^\]]*\]", ""),
    (r"Numéro Siret\s*:\s*\[numéro siret\]", "Numéro d'entreprise (BCE) : " + V_BCE),
    (r"SIRET\s*:\s*\[numéro siret\]", "Numéro d'entreprise (BCE) : " + V_BCE),
    (r"\[numéro siret\]", V_BCE),
    (r"Numéro TVA\s*:\s*\[Numéro TVA\]", "Numéro de TVA : " + V_TVA),
    (r"\[Numéro TVA\]|\[numéro TVA\]", V_TVA),
    (r"\[Ville immatriculation société[^\]]*\]", "Liège"),
    # produits / pays / delais
    (r"\[Catégorie de produits 1\]", "Luminaires d'intérieur"),
    (r"\[Catégorie de produits 2\]", "Lampes et suspensions décoratives"),
    (r"\[Catégorie de produits 3\]", "Éclairage d'appoint et accessoires"),
    (r"\[Pays\]", PAYS),
    (r"\[Nombre de jours\]", RETRACT),
    (r"entre \[x\] et \[x\] jours ouvrés", "sous " + V_TOT + " jours ouvrés"),
    (r"\[x\]", "{DELAI — À CONSTATER PAR COMMANDE TEST}"),
    (r"\[Nombre maximum d'articles\]", "{QUANTITE_MAX_PAR_COMMANDE — À REMPLIR}"),
    (r"\[Vos délais de livraison\]", V_TOT + " jours ouvrés"),
    (r"\[Autres moyens de paiement\]", "{MOYENS_PAIEMENT — À REMPLIR APRES ACTIVATION DU CHECKOUT}"),
    # correction SS2 #3 : mediateur nomme en dur
    (r"Médiateur du site [^\n]*CM2C[^\n]*\.", 
     "Médiateur de la consommation : " + V_MED +
     " Le Client peut également recourir à la plateforme européenne de règlement en ligne des litiges "
     "accessible à l'adresse https://ec.europa.eu/consumers/odr."),
    # correction SS2 #4 : clause "delais indicatifs" qui vide le delai ferme de sa portee
    (r"Toutefois, ces délais sont communiqués à titre indicatif\.",
     "Les délais applicables sont ceux affichés sur la page Politique d'expédition et sur la fiche de chaque produit."),
    # correction SS2 : hebergeur, la phrase "prestataire dans l'UE" contredit Shopify Inc / Ottawa
    (r"Le site \[?URL du site\]? est hébergé chez un prestataire sur le territoire de l’Union Européenne[^\n]*?\)", ""),
    (r"Le site " + re.escape(URL) + r" est hébergé chez un prestataire sur le territoire de l’Union Européenne[^\n]*?\)", ""),
    # le responsable publication d'Estrora n'est pas une personne morale
    (r"Le responsable publication est une personne morale\.", ""),
]

def apply_subs(t):
    for pat, rep in SUBS:
        t = re.sub(pat, rep.replace("\\", "\\\\"), t)
    return t

HEAD = re.compile(r"^(ARTICLE\s+\d+\s*[-–].*|\d+\.\s+\S.*|[A-ZÀ-Ü][A-ZÀ-Ü\s'’,ÉÈÊÀÇÔÛÎ-]{3,60})$")

def to_html(text, title):
    out = ["<h1>%s</h1>" % html.escape(title)]
    for line in text.split("\n"):
        s = line.strip()
        if not s:
            continue
        if HEAD.match(s) and len(s) < 90:
            out.append("<h2>%s</h2>" % html.escape(s))
        else:
            s = html.escape(s)
            s = s.replace(html.escape(EMAIL), '<a href="mailto:%s">%s</a>' % (EMAIL, EMAIL))
            s = s.replace(V_TEL, '<a href="tel:+32467079575">%s</a>' % V_TEL)
            out.append("<p>%s</p>" % s)
    return "\n".join(out)

# --- 3 pages courtes : reecrites en entier depuis le gabarit SS4 (le pack les livrait abimees)
EXPEDITION = u"""DÉLAIS DE LIVRAISON
Toutes les commandes sont préparées et expédiées sous %(prep)s jours ouvrés (hors week-ends et jours fériés).
%(site)s livre dans les pays suivants : %(pays)s.
Délai de préparation : %(prep)s jours ouvrés
Délai d'acheminement : %(ach)s jours ouvrés
Délai total estimé : %(tot)s jours ouvrés
À chaque commande, vous recevez un e-mail de confirmation, puis un second e-mail de confirmation d'expédition contenant votre numéro de suivi.
Le transporteur peut varier selon le poids, la quantité, la disponibilité des produits, le montant du panier et le pays d'expédition.
FRAIS DE LIVRAISON
La livraison est offerte vers la France et la Belgique, sans condition de montant de commande. Aucun frais de port n'est facturé au moment du paiement.
""" % dict(site=NOM_SITE, pays=PAYS, prep=V_PREP, ach=V_ACH, tot=V_TOT)

RETOUR = u"""DROIT DE RÉTRACTATION
Conformément à la réglementation, vous disposez de %(ret)s jours à compter de la réception de votre colis pour exercer votre droit de rétractation et demander un retour ou un échange, sans avoir à justifier de motif.
Pour que le retour soit accepté :
l'article est retourné dans son état d'origine et complet (emballage, accessoires, notice) ;
le produit est à l'état neuf, en état d'être remis sur le marché ;
la facture d'achat est jointe au colis.
Les frais d'expédition du retour sont à notre charge. Aucune condition de montant de commande ne s'applique.
ARTICLES DÉFECTUEUX OU ENDOMMAGÉS
Si vous recevez un colis endommagé ou un article présentant un défaut, vous pouvez demander un échange ou un remboursement. Écrivez-nous à %(mail)s en joignant des photos du problème constaté.
PROCÉDURE DE RETOUR
Pour toute demande, écrivez-nous à %(mail)s. Après validation, les produits sont renvoyés à l'adresse suivante : %(adret)s
Un formulaire de rétractation est à votre disposition en annexe de nos conditions générales de vente.
REMBOURSEMENT
Une fois l'article reçu et inspecté, le remboursement est effectué sur votre moyen de paiement d'origine, dans un délai de quatorze jours au plus.
""" % dict(ret=RETRACT, mail=EMAIL, adret=V_ADRET)

COORD = u"""%(site)s, nom commercial exploité par %(exp)s (personne physique)
Adresse : %(adr)s
Numéro d'entreprise (BCE) : %(bce)s
Numéro de TVA : %(tva)s
Service client ouvert %(hor)s.
E-mail : %(mail)s
Téléphone : %(tel)s
""" % dict(site=NOM_SITE, exp=EXPLOITANT, adr=ADRESSE, bce=V_BCE, tva=V_TVA, hor=V_HOR, mail=EMAIL, tel=V_TEL)


RGPD_ENTETE = u"""RESPONSABLE DU TRAITEMENT
Le responsable du traitement des données collectées sur %(url)s est %(exp)s, exploitant le nom commercial %(site)s, %(adr)s.
Contact pour toute question relative aux données personnelles : %(mail)s.
%(exp)s assure également la fonction de point de contact pour la protection des données.
BASES LÉGALES DES TRAITEMENTS
Exécution du contrat : traitement des commandes, paiement, livraison, service après-vente et gestion des retours.
Obligation légale : conservation des pièces comptables et des factures, réponse aux demandes des autorités.
Consentement : envoi de communications commerciales, dépôt des cookies non strictement nécessaires. Le consentement se retire à tout moment, sans que ce retrait remette en cause la licéité du traitement effectué avant.
Intérêt légitime : sécurité du site, prévention de la fraude, mesure d'audience agrégée.
DURÉES DE CONSERVATION
Données de commande et pièces comptables : conservées pendant la durée légale de conservation comptable applicable à l'exploitant.
Données de compte client : conservées tant que le compte est actif, puis supprimées ou anonymisées.
Données de prospection commerciale : trois ans à compter du dernier contact de votre part.
Cookies et traceurs soumis au consentement : treize mois au maximum, le consentement étant redemandé à l'échéance.
"""

RGPD_DROITS = u"""VOS DROITS SUR VOS DONNÉES
Conformément au Règlement général sur la protection des données (règlement UE 2016/679), vous disposez des droits suivants :
droit d'accès à vos données et d'obtention d'une copie ;
droit de rectification des données inexactes ou incomplètes ;
droit à l'effacement de vos données, dans les limites des obligations légales de conservation ;
droit à la limitation du traitement ;
droit d'opposition au traitement, notamment à la prospection commerciale ;
droit à la portabilité des données que vous nous avez fournies ;
droit de retirer votre consentement à tout moment, pour les traitements qui en dépendent ;
droit de définir des directives relatives au sort de vos données après votre décès.
Pour exercer ces droits, écrivez à %(mail)s. Une réponse vous est apportée dans un délai d'un mois. Une preuve d'identité peut vous être demandée en cas de doute raisonnable sur l'identité du demandeur.
DROIT D'INTRODUIRE UNE RÉCLAMATION
Si vous estimez que le traitement de vos données n'est pas conforme, vous pouvez saisir l'autorité de contrôle compétente.
En Belgique : Autorité de protection des données, Rue de la Presse 35, 1000 Bruxelles, contact@apd-gba.be, www.autoriteprotectiondonnees.be.
En France : Commission nationale de l'informatique et des libertés, 3 place de Fontenoy, TSA 80715, 75334 Paris Cedex 07, www.cnil.fr.
TRANSFERTS DE DONNÉES HORS DE L'UNION EUROPÉENNE
La boutique est hébergée par Shopify Inc., dont le siège est au Canada. Le Canada bénéficie d'une décision d'adéquation partielle de la Commission européenne pour les organismes soumis à sa loi fédérale sur la protection des renseignements personnels. Les transferts qui ne relèvent pas de cette décision sont encadrés par les clauses contractuelles types adoptées par la Commission européenne.
"""

PAGES = [
    ("mentions-legales", "Mentions légales", "2026-08-29-mentions-legales.md", "LEGAL_NOTICE"),
    ("conditions-generales-de-vente", "Conditions générales de vente", "2026-08-29-cgv-conditions-generales-de-vente.md", "TERMS_OF_SALE"),
    ("conditions-de-service", "Conditions de service", "2026-08-29-cgu-conditions-de-service.md", "TERMS_OF_SERVICE"),
    ("politique-de-confidentialite", "Politique de confidentialité", "2026-08-29-politique-de-confidentialite.md", "PRIVACY_POLICY"),
    ("politique-d-expedition", "Politique d'expédition", EXPEDITION, "SHIPPING_POLICY"),
    ("politique-de-retour-et-remboursement", "Politique de retour et de remboursement", RETOUR, "REFUND_POLICY"),
    ("coordonnees", "Coordonnées", COORD, "CONTACT_INFORMATION"),
]

manifest = []
for handle, title, src, policy in PAGES:
    if src.endswith(".md"):
        raw = open(os.path.join(RAW, src), encoding="utf-8").read()
        body = apply_subs(strip_front(raw))
    else:
        body = src
    if handle == "politique-de-confidentialite":
        f = dict(url=URL, exp=EXPLOITANT, site=NOM_SITE, adr=ADRESSE, mail=EMAIL)
        body = (RGPD_ENTETE % f) + "\n" + body + "\n" + (RGPD_DROITS % f)
    htm = to_html(body, title)
    path = os.path.join(OUT, handle + ".html")
    open(path, "w", encoding="utf-8").write(htm)
    manifest.append({"handle": handle, "title": title, "policy": policy, "path": path, "bytes": len(htm)})

open(os.path.join(OUT, "manifest.json"), "w", encoding="utf-8").write(json.dumps(manifest, ensure_ascii=False, indent=2))
for m in manifest:
    print("%-42s %-30s %6d o" % (m["handle"], m["policy"], m["bytes"]))
