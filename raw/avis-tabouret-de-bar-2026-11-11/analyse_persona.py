# Comptage des thèmes dans les avis (Trustpilot + Amazon + Reddit FR) pour le persona tabouret de bar.
# Sortie : themes.json (comptes + meilleurs candidats verbatims par thème), affichage du tableau.
import json, re, glob, sys, collections, os
sys.stdout.reconfigure(encoding='utf-8')
T = {
 'livraison_delai': r"livr|délai|delai|attendu|attente|retard|reçu (au bout|après)|jamais reçu|pas reçu|colis|transporteur|semaines?",
 'service_client': r"service client|sav|remboursement|rembours|réclamation|reclamation|réponse|joindre|mail|contact|retour (accepté|refusé|du produit)|renvoy",
 'casse_emballage': r"cass[ée]|abîm|abim|endommag|ray[ée]|rayure|choc|emballage|carton|fissur|bris[ée]|enfonc",
 'montage': r"montage|monter|notice|vis\b|visser|boulon|pièces? manquant|trou|percage|perçage|clé allen|outil",
 'confort': r"confort|inconfort|assise|mousse|rembourr|dur\b|dure\b|mal (au|aux) (dos|fesses)|fesses|coussin|moelleux",
 'hauteur': r"hauteur|trop haut|trop bas|plan de travail|îlot|ilot|comptoir|\b\d{2}\s?cm\b|genoux|jambes",
 'stabilite': r"bancal|instable|stable|stabilit|grinc|bouge|vacill|branl|wobble|tangu|se desserr|jeu\b",
 'solidite_qualite': r"solide|solidit|fragile|qualit|cheap|bas de gamme|vérin|verin|pivot|s'affaisse|descend tout seul|cass[ée] (au bout|après)|tient",
 'conformite': r"conforme|photo|couleur|teinte|différent|different|pas le même|descriptif|description|matière|matiere",
 'tissu_entretien': r"velours|tissu|tache|nettoy|entretien|boulo|peluch|poils?|lavable|déchir|dechir|simili|cuir",
 'repose_pied': r"repose[- ]pieds?|pieds? ne touchent|poser les pieds",
 'sol': r"parquet|carrelage|sol\b|patins?|feutres?|embouts?",
 'prix': r"prix|cher|rapport qualité|qualité[- /]prix|vaut|bon marché|pas cher|économ",
 'esthetique_desir': r"beau|belle|magnifique|joli|élégant|elegant|design|déco|deco|compliment|s'intègre|s'integre|style|look|superbe|sublime",
 'usage_scene': r"cuisine|îlot|ilot|apéro|apero|repas|petit[- ]déj|enfants?|famille|invités|invites|amis|bar\b|télétravail|teletravail|terrasse",
 'P_verin': r"vérin|verin|descend tout seul|redescend|ne remonte|ne tient (pas|plus) en position|manette|piston|hydraulique",
 'P_bancal': r"bancal|boiteu|instable|pas stable|pas très stable|vacill|je me balance|pieds? tordu|caler",
 'P_montage_defaut': r"trous? (mal|ne |pas )|repercer|percer|vis manqu|manque.{0,20}vis|pas de vis|filetage|foiré",
 'P_revetement': r"simili|similicuir|faux cuir|skaï|skai|pel(e|é)|craquel|désagr|effrit|se déchir|déchiré|tach",
 'P_assise_dure': r"assise (dure|trop dure|inconfortable|très dure)|dur(e)? (au|aux) fesses|mal aux fesses|on glisse|glisse|inconfortable|pas confortable",
 'P_hauteur_inadaptee': r"trop haut|trop bas|trop grand|recouper|hauteur.{0,40}(faible|pas adapté|ne correspond)|plan de travail de \d|repose[- ]?pieds?.{0,30}(bas|haut)",
 'P_bruit': r"grinc|couin|bruit",
 'P_frais_retour': r"frais (de )?(retour|renvoi)|retour.{0,30}(à (notre|ma|votre) charge|payant)|\d+ ?(€|euros).{0,25}(retour|renvoi)",
 'P_origine_cachee': r"royaume[- ]uni|angleterre|grande[- ]bretagne|\buk\b|douane|brexit|chine|asie",
 'P_duree_vie': r"au bout d'(un|une|1)|après (\d|un|deux|quelques) (an|mois|semaines)|(1|un|deux|2|trois|3) ans? (après|plus tard)|ne tiennent pas dans le temps",
}
RX = {k: re.compile(v, re.I) for k, v in T.items()}
A = []
for f in glob.glob('tp_*.json'):
    d = json.load(open(f, encoding='utf-8'))
    avis = d['avis'][:1000] if 'mondedutabouret' in f and os.environ.get('ECHANTILLON') else d['avis']  # 1 000 premiers = 200 par note, sans filtre de mot
    for v in avis:
        txt = re.sub(r'</?em>', '', ((v.get('titre') or '') + '. ' + (v.get('texte') or '')).strip())
        A.append({'src': 'trustpilot:' + d['domaine'], 'note': v.get('note'), 'texte': txt, 'date': (v.get('date') or '')[:10]})
if os.path.exists('amazon-avis.json'):
    for v in json.load(open('amazon-avis.json', encoding='utf-8')):
        if 'France' not in (v.get('date') or '') and v.get('date'): continue  # avis FR seulement
        A.append({'src': 'amazon:' + v['asin'], 'note': v.get('note'), 'texte': (v.get('titre') or '') + '. ' + v['texte'], 'date': v.get('date'), 'produit': v.get('produit')})
PERT = re.compile(r"tabouret|chaises? (de )?bar|chaises? haute|îlot|ilot|snack|plan de travail", re.I)
if os.path.exists('reddit.json'):
    for p in json.load(open('reddit.json', encoding='utf-8')):
        if p.get('lang') != 'fr' or not PERT.search(p['titre']) or re.search(r'bébé|bebe|toilette|Tripp|McDo|Macdonald', p['titre'], re.I): continue
        A.append({'src': 'reddit:' + p.get('sub', ''), 'note': None, 'texte': p['titre'] + '. ' + (p.get('texte') or ''), 'url': p['url']})
        for c in p.get('commentaires') or []: A.append({'src': 'reddit:' + p.get('sub', ''), 'note': None, 'texte': c['texte'], 'url': p['url']})
if os.path.exists('forums.json'):
    vus = set()
    for x in json.load(open('forums.json', encoding='utf-8')):
        if not re.search(r'forumconstruire|houzz|doctissimo|forum', x['url']): continue
        for m in x.get('messages') or []:
            if 'a écrit:' in m or re.search(r'Inscription|cookies|adsbygoogle|Auto promo|Ancienneté|Voir la fiche|réponses Forum|ForumConstruire|Contacts \|', m) or re.match(r'^\S+ (Auteur du sujet )?Le \d\d/\d\d/\d{4}', m): continue
            if m[:70] in vus: continue
            vus.add(m[:70]); A.append({'src': 'forum:' + x['url'].split('/')[2], 'note': None, 'texte': m, 'url': x['url']})
A = [a for a in A if len(a['texte']) > 30]
print('corpus', len(A), collections.Counter(a['src'].split(':')[0] for a in A))
def bucket(a):
    n = a['note']
    if n is None: return 'forum'
    return 'neg' if n <= 3 else 'pos'
out = {}
for b in ['neg', 'pos', 'forum']:
    sub = [a for a in A if bucket(a) == b]
    if not sub: continue
    c = collections.Counter(k for a in sub for k, r in RX.items() if r.search(a['texte']))
    print(f'\n== {b} ({len(sub)} avis)')
    for k, n in c.most_common(): print(f'  {k:18} {n:5}  {100*n/len(sub):5.1f} %')
    out[b] = {'n': len(sub), 'themes': dict(c)}
json.dump(out, open('themes.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
json.dump(A, open('corpus.json', 'w', encoding='utf-8'), ensure_ascii=False)
