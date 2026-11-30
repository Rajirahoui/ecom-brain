"""Keep only keywords where someone looks for a person/company to build their site (SEMrush BE pulls)."""
import json, re, sys, glob, unicodedata
from collections import Counter, defaultdict

def norm(s):
    return ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if unicodedata.category(c) != 'Mn')

rows = {}
for f in sys.argv[1:] or sorted(glob.glob('r[0-9]*.json')):
    for seed, lst in json.load(open(f)).items():
        for r in lst:
            if r['p'] not in rows or (r['v'] or 0) > (rows[r['p']]['v'] or 0):
                rows[r['p']] = r

SITE = r"(site|sites|website|websites|webshop|webshops|webwinkel|boutique en ligne|boutiques en ligne|e[- ]?commerce|landing ?page|one ?page|vitrine)"
HIRE = [
    rf"\b(creation|conception|realisation|developpement|refonte|creatie|ontwikkeling)\b.*\b{SITE}\b",
    rf"\b{SITE}\b.*\b(creation|conception|realisation|developpement|refonte)\b",
    r"\b(agence|agences|bureau|webbureau|webbureaus|agency|studio)\b.*\b(web|site|sites|digital|digitale|e[- ]?commerce|webdesign|internet|shopify|wordpress)\b",
    r"\b(web|digital|digitale|e[- ]?commerce|webdesign|internet|shopify|wordpress)\b.*\b(agence|agences|bureau|agency)\b",
    r"\bweb ?designers?\b", r"\bwebdesign\b",
    r"\b(developpeur|developpeuse|developpeurs|webdeveloper|web developer|webontwikkelaar|ontwikkelaar)\b",
    r"\b(createur|createurs|createrice|concepteur|conceptrice|webmaster|maker)\b.*\b(site|sites|web|internet|website)\b",
    rf"\b(prix|cout|couts|tarif|tarifs|devis|combien|budget|kosten|kost|prijs|offerte)\b.*\b{SITE}\b",
    rf"\b{SITE}\b.*\b(prix|cout|couts|tarif|tarifs|devis|kosten|kost|prijs|offerte|pas cher|goedkoop)\b",
    r"\b(laten maken|laten bouwen|laten ontwerpen|laten ontwikkelen)\b",
    r"\bfaire (creer|faire|realiser|developper)\b",
    rf"\b(freelance|independant|zelfstandige)\b.*\b({SITE}|web)\b", rf"\b({SITE}|web)\b.*\b(freelance|independant)\b",
]
HIRE = [re.compile(p) for p in HIRE]
DIY = re.compile(r"\b(gratuit|gratuite|gratuitement|gratis|free|facile|builder|constructeur|comment|hoe|tuto|tutoriel|tutorial|formation|formations|cours|opleiding|"
                 r"salaire|salaris|loon|emploi|job|jobs|vacature|vacatures|stage|stagiaire|offre d'emploi|recrutement|cv|"
                 r"logiciel|application|appli|app|wix|jimdo|canva|google site|google sites|soi-meme|soi meme|zelf|"
                 r"definition|c'est quoi|qu'est ce|wat is|betekenis|ecole|etudes|etudiant|bachelier|master|diplome|"
                 r"exemple|exemples|voorbeeld|voorbeelden|modele|modeles|template|templates|theme|themes|ia|ai|chatgpt|generateur|generator|"
                 r"devenir|worden|metier|beroep|competences|portfolio|logo|stock|"
                 r"rencontre|porno|casino|login|connexion|inloggen)\b")
# shops: "boutique en ligne vêtements", "webshop kleding" without any hire word
SHOP_ONLY = re.compile(r"\b(boutique en ligne|webshop|e[- ]?commerce)\b")

CITIES = ['liege','bruxelles','brussel','brussels','namur','charleroi','mons','verviers','tournai','wavre','nivelles','louvain-la-neuve','arlon','huy',
          'waterloo','braine-l\'alleud','braine','ath','mouscron','la louviere','dinant','marche','bastogne','spa','eupen','seraing','herstal','gembloux',
          'ottignies','antwerpen','anvers','gent','gand','brugge','bruges','leuven','louvain','hasselt','mechelen','malines','kortrijk','courtrai','aalst',
          'oostende','ostende','genk','sint-niklaas','roeselare','turnhout','lier','geel','dendermonde','vilvoorde','halle','ninove','tienen','zaventem',
          'wallonie','vlaanderen','flandre','belgique','belgie','belgium','limburg','limbourg','hainaut','luxembourg','brabant','kempen','clermont',
          'fleron','heusy','aubel','barchon','battice','herve','lontzen','thimister','welkenraedt','henri-chapelle','la calamine','kelmis','neu-moresnet',
          'malmedy','rocourt','ans','chaudfontaine','esneux','visé','vise','soumagne','blegny','dison','pepinster','theux','stavelot','sprimont','embourg',
          'ixelles','uccle','etterbeek','anderlecht','schaerbeek','woluwe','jette','auderghem','forest','evere']
CITY_RE = re.compile(r"\b(" + "|".join(re.escape(c) for c in CITIES) + r")\b")
NL = re.compile(r"\b(laten|maken|bouwen|ontwerpen|ontwikkel\w*|kosten|kost|prijs|offerte|bureau|webbureau|webwinkel|voor|een|van|het|met|goedkoop|bedrijf|bedrijven|zelfstandige|ontwikkelaar|professioneel|professionele|betaalbaar|betaalbare|op maat|kmo|antwerpen|gent|brugge|leuven|hasselt|mechelen|kortrijk|brussel|vlaanderen|belgie|limburg|aalst|oostende|genk|sint-niklaas|roeselare|turnhout|lier|geel|dendermonde|vilvoorde|halle|ninove|tienen|zaventem|kempen|waregem|lokeren|beveren|izegem|tielt|diest|aarschot|mol|herentals|maasmechelen|lommel|beringen|sint-truiden|tongeren|bilzen|oudenaarde|deinze|eeklo|knokke|ieper|torhout|menen|wetteren|zottegem|geraardsbergen|asse|dilbeek|grimbergen|ternat|merelbeke|schoten|brasschaat|kapellen|mortsel|boom|westerlo|heist|duffel|kontich|edegem|wommelgem)\b")
EN = re.compile(r"\b(agency|company|developer|builder|services?|near me|design company|brussels|belgium)\b")

def lang(n):
    if n.strip() in ('webdesign','webdesigner','web designer','webdesign webdesigner','webshop','webdesigners'): return 'FR/NL'
    if NL.search(n): return 'NL'
    if EN.search(n) and not re.search(r"\b(de|du|des|la|le|pour|creation|agence|site internet)\b", n): return 'EN'
    return 'FR'

METIERS = r"\b(restaurant|restaurants|horeca|coiffeur|coiffeuse|coiffure|kapper|kapsalon|avocat|avocats|advocaat|asbl|vzw|association|cabinet|dentiste|dentaire|tandarts|medecin|medical|dokter|kine|kinesitherapeute|kinesist|artisan|artisans|photographe|fotograaf|hotel|hotels|plombier|loodgieter|electricien|elektricien|notaire|comptable|boekhouder|architecte|architect|immobilier|immo|vastgoed|garage|boulangerie|traiteur|psychologue|osteopathe|infirmier|veterinaire|club|sport|fitness|salon|beaute|esthetique|commercant|commerce|winkel|indépendant|independant|independants|zelfstandige|zelfstandigen|pme|kmo|startup|start-up|entreprise|entreprises|bedrijf|bedrijven|ecole|eglise|mariage|evenement)\b"
def family(n):
    if re.search(r"\b(referencement|seo|sea|marketing|communication|google ads|social media|reseaux sociaux|digital marketing|marketing digital|branding|content|contenu|texte|redaction|copywriting|tekst)\b", n) and not re.search(r"\b(creation|conception|realisation|webdesign|laten maken|bouwen)\b", n): return 'Voisin : marketing / SEO / communication'
    if re.search(r"\b(prix|cout|couts|tarif|tarifs|devis|combien|budget|pas cher|kosten|kost|prijs|offerte|goedkoop)\b", n): return 'Prix / devis'
    if re.search(METIERS, n) and not re.search(r"\b(entreprise|entreprises|bedrijf|bedrijven)\b$", n.split(' pour ')[0]): return 'Par métier / type de client'
    if re.search(r"\b(e[- ]?commerce|boutique en ligne|boutiques en ligne|webshop|webwinkel|shopify|woocommerce|prestashop)\b", n): return 'E-commerce / boutique en ligne'
    if re.search(r"\bvitrine\b", n): return 'Site vitrine'
    if re.search(r"\b(refonte|refaire)\b", n): return 'Refonte'
    if re.search(r"\b(wordpress|landing ?page|one ?page|webflow)\b", n): return 'WordPress / landing / one page'
    if re.search(r"\b(web ?designers?|webdesign|developpeur|developpeuse|webdeveloper|web developer|ontwikkelaar|freelance|independant|createur|concepteur|webmaster)\b", n): return 'Webdesigner / développeur / freelance'
    if re.search(r"\b(agence|agences|bureau|webbureau|agency|studio)\b", n): return 'Agence'
    return 'Création de site (général)'

out = []
for p, r in rows.items():
    n = norm(p)
    if DIY.search(n): continue
    if not any(h.search(n) for h in HIRE): continue
    # a pure shop query ("boutique en ligne vetement") is not a hire query
    if SHOP_ONLY.search(n) and not re.search(r"\b(creation|conception|realisation|developpement|refonte|agence|prix|cout|tarif|devis|laten|maken|bouwen|bureau|freelance|developpeur|webdesign|web designer|createur|faire)\b", n):
        continue
    m = CITY_RE.search(n)
    out.append(dict(p=p, v=r['v'] or 0, kd=r['kd'], cpc=r['cpc'], intents=r['in'], tr=r.get('tr'),
                    lang=lang(n), fam=family(n), ville=m.group(1) if m else ''))
out.sort(key=lambda x: -x['v'])
json.dump(out, open('clients.json', 'w'), ensure_ascii=False)
print('mots uniques', len(rows), '→ clients', len(out), 'volume', sum(o['v'] for o in out))
c, cv = Counter(), Counter()
for o in out:
    c[(o['lang'], o['fam'])] += 1; cv[(o['lang'], o['fam'])] += o['v']
for k, v in sorted(cv.items(), key=lambda x: -x[1]):
    print(f"{k[0]:3} {k[1]:40} {c[k]:5} mots {v:7}")
