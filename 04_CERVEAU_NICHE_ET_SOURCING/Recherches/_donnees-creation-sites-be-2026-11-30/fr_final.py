"""French-speaking Belgian clients only: from clients.json, keep keywords with a French marker or a Walloon/Brussels place."""
import json, re, unicodedata
def norm(s): return ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if unicodedata.category(c) != 'Mn')
d = json.load(open('clients.json'))
FLAM = re.compile(r"\b(antwerpen|gent|brugge|leuven|hasselt|mechelen|kortrijk|aalst|oostende|genk|sint-niklaas|roeselare|turnhout|lier|geel|dendermonde|vilvoorde|ninove|tienen|zaventem|kempen|limburg|waregem|lokeren|beveren|mol|ronse|vlaanderen|belgie|brussel|prijzen|prijs|laten|maken|bouwen|bureau|bedrijf|offerte|op maat|professioneel|betaalbaar|kmo|zelfstandige|goedkoop|ontwerp\w*|ontwikkel\w*|voor|webwinkel)\b")
FRMARK = re.compile(r"\b(creation|creer|cree|conception|concepteur|realisation|developpement|developpeur|developpeuse|refonte|agence|agences|site|sites|internet|vitrine|boutique|en ligne|prix|cout|tarif|tarifs|devis|combien|pas cher|de|du|des|pour|d'un|d'une|la|le|les|un|une|createur|faire|professionnel|independant|entreprise|liege|bruxelles|namur|charleroi|mons|verviers|tournai|wavre|nivelles|wallonie|belgique|huy|arlon|waterloo|brabant wallon|louvain-la-neuve|dinant|mouscron|la louviere|hainaut|luxembourg|ath|gembloux|ottignies|spa|eupen|seraing|herstal|braine|soignies|binche|marche-en-famille|malmedy|bastogne|ciney|andenne|fleurus|chatelet|ixelles|uccle|anderlecht|schaerbeek|woluwe|etterbeek|forest|jette|evere|auderghem)\b")
JOB = re.compile(r"\b(it|cv|salaire|emploi|job|jobs|stage|formation|devenir|vacature)\b")
BARE = {'webdesign','webdesigner','web designer','webdesigners','developpeur web','developpeur','webmaster','web developer','webdesign webdesigner','web design','responsive webdesign'}
METIER = re.compile(r"\b(restaurant|horeca|coiffeur|coiffure|avocat|asbl|association|cabinet|dentiste|dentaire|medecin|medical|kine|kinesitherapeute|artisan|artisans|photographe|hotel|plombier|electricien|notaire|comptable|architecte|immobilier|garage|boulangerie|traiteur|psychologue|osteopathe|infirmier|veterinaire|club|sport|fitness|salon|beaute|esthetique|commercant|independant|independants|pme|startup|start-up|entreprise|entreprises|ecole|mariage|evenement|chambre d'hote|gite|b&b)\b|(?<!e-)(?<!e )\bcommerce\b")
CITY = re.compile(r"\b(liege|bruxelles|brussels|namur|charleroi|mons|verviers|tournai|wavre|nivelles|wallonie|belgique|belgium|huy|arlon|waterloo|brabant wallon|louvain-la-neuve|dinant|mouscron|la louviere|hainaut|luxembourg|ath|gembloux|ottignies|spa|eupen|seraing|herstal|braine-l'alleud|braine-le-comte|braine|soignies|binche|marche-en-famine|malmedy|bastogne|ciney|andenne|fleurus|chatelet|ixelles|uccle|anderlecht|schaerbeek|woluwe|etterbeek|forest|jette|evere|auderghem|clermont|fleron|heusy|aubel|barchon|battice|herve|lontzen|thimister|welkenraedt|henri-chapelle|la calamine|kelmis|neu-moresnet|rocourt|ans|chaudfontaine|esneux|vise|soumagne|blegny|dison|pepinster|theux|stavelot|sprimont|embourg|perwez|genappe|gerpinnes|mettet|neufchateau|jodoigne|tubize|rixensart|la hulpe|waremme|hannut|aywaille|trooz|beyne-heusay|grace-hollogne|flemalle|saint-nicolas|oupeye|jemeppe|ottignies-louvain-la-neuve|libramont|bertrix|virton|durbuy|hotton|rochefort|philippeville|couvin|chimay|thuin|lessines|enghien|leuze|peruwelz|comines|estaimpuis)\b")
def fam(n):
    if re.search(r"\b(prix|cout|couts|tarif|tarifs|devis|combien|budget|pas cher)\b", n): return 'Prix / devis'
    if METIER.search(n): return 'Par métier / type de client'
    if re.search(r"\b(e[- ]?commerce|boutique en ligne|boutiques en ligne|webshop|shopify|woocommerce|prestashop)\b", n): return 'E-commerce / boutique en ligne'
    if re.search(r"\bvitrine\b", n): return 'Site vitrine'
    if re.search(r"\b(refonte|refaire)\b", n): return 'Refonte'
    if re.search(r"\b(wordpress|landing ?page|one ?page|webflow)\b", n): return 'WordPress / landing / one page'
    if re.search(r"\b(agence|agences|agency|studio)\b", n): return 'Agence'
    if re.search(r"\b(web ?designers?|webdesign|developpeur|developpeuse|freelance|independant|createur|concepteur|webmaster)\b", n): return 'Webdesigner / développeur / freelance'
    return 'Création de site (général)'
keep, mixte, voisin = [], [], []
for o in d:
    n = norm(o['p'])
    if FLAM.search(n) or JOB.search(n) or n in BARE or o['lang'] == 'NL': continue
    o['fam2'] = fam(n); m = CITY.search(n); o['ville'] = m.group(1) if m else ''
    if o['fam'].startswith('Voisin'): voisin.append(o); continue
    (keep if FRMARK.search(n) else mixte).append(o)
for L in (keep, mixte, voisin): L.sort(key=lambda x: -x['v'])
json.dump(dict(keep=keep, mixte=mixte, voisin=voisin), open('fr_final.json', 'w'), ensure_ascii=False)
print('FR clients', len(keep), sum(o['v'] for o in keep), '| langue mixte', len(mixte), sum(o['v'] for o in mixte), '| voisins', len(voisin), sum(o['v'] for o in voisin))
from collections import Counter
c, cv = Counter(), Counter()
for o in keep: c[o['fam2']] += 1; cv[o['fam2']] += o['v']
for k, v in cv.most_common(): print(f"  {k:40} {c[k]:5} mots {v:7}")
print('mixte top:', [(o['p'], o['v']) for o in mixte[:15]])
print('>=50:', sum(1 for o in keep if o['v'] >= 50), '>=70:', sum(1 for o in keep if o['v'] >= 70))
