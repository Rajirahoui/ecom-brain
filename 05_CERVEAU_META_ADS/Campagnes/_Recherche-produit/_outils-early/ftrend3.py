import json, re, sys, datetime
src = sys.argv[1]; minage = '2026-08-04'
d = json.loads(open(src, encoding='utf-8', errors='ignore').read())
while isinstance(d, str): d = json.loads(d)
seen = set(l.strip().lower() for l in open('deja-vus2.txt', encoding='utf-8') if l.strip())
CORE = {'US','GB','CA','AU','DE','FR','NL'}
EXTRA = re.compile(r"(?i)(shipping|protection|insurance|warranty|garantie|e-?book|guide|gift|cadeau|offert|geschenk|free\b|gratuit|mystery|priority|processing|express|vip|membership|subscription|abonnement|refill pack|tip\b|donation)")
LAB = re.compile(r"(?i)\b(salve|balm|baume|softgels?|capsules?|kapseln|gummies|gummy|gélules?|tablets|tincture|elixir|serum|sérum|creams?|crème|creme|lotion|moisturi[sz]er|cleanser|toner|retinol|collagen|collagène|kollagen|vitamins?|supplements?|complément|probiotics?|protein|protéine|creatine|créatine|tea|thé|tee|coffee|café|kaffee|shilajit|ashwagandha|magnesium|magnésium|mushroom|mascara|lashes|eyelash|cils|foundation|perfume|parfum|fragrance|eau de|shampoo|shampoing|conditioner|deodorant|déodorant|toothpaste|whitening|blanchiment|detox|keto|cbd|thc|nicotine|vape|hemp|chanvre|syrup|sirop|honey|miel|lube|drops|gouttes|tropfen|druppels|oil|huile|öl|olie|patches|pflaster|powder|poudre|pulver|soap|savon|seife|zeep|gel|spray|balsam|extract|extrait|formula|fórmula|ferritin|nattokinase|cortisol|glp-1|ozempic|libido|testosterone|menopause|ménopause|prostate|cholesterol|glucose|diabet\w*|blood sugar|hearing|nebuli[sz]er|tens|ems|sciati\w*|neuropath\w*|arthrit\w*|plantar|fasciitis|bunion|hallux|posture|brace|orthos\w*|orthop\w*|knee strap|compression|incontinence|bladder|snor\w*|apnea|tinnitus|migraine|denture|dentier|veneers?|wart|verrue|fungus|mycose|acne|acné|wrinkles?|rides|anti-?aging|anti-?âge|tattoo|eye drops|dry eye|catheter|insoles?|semelles?|massager|massage|masseur|relief|pain|douleur|schmerz\w*|pijn|lymph\w*|drainage|cellulite|weight loss|minceur|slimming|fat burn|bloat\w*|gut|digest\w*|sleep aid|melatonin|mélatonine|sex\w*|erotic|lingerie|condom|vagin\w*|penis|erection|period|menstru\w*|pregnan\w*|postpartum|post-partum|breast)\b")
FASH = re.compile(r"(?i)\b(dress|robe|kleid|jeans?|pants|pantalon|hose|shirt|chemise|blouse|top|sweater|pull|hoodie|sweatshirt|jacket|veste|jacke|coat|manteau|mantel|skirt|jupe|bra|soutien-gorge|leggings?|bikini|swimsuit|maillot|shorts|jumpsuit|cardigan|vest|gilet|blazer|abaya|hijab|kaftan|polo|t-shirt|tshirt|socks|chaussettes|slippers?|chaussons|shoes|chaussures|sneakers?|boots|bottes|sandals?|heels|hat|bonnet|beanie|cap|casquette|scarf|écharpe|shawl|châle|gloves|gants|underwear|boxer|briefs|culotte|panties|pyjama|pajamas?|tights|collants?|strumpfhose|shapewear|bodysuit|corset|ring|bague|necklace|collier|bracelet|earrings?|boucles|pendant|pendentif|jewel\w*|bijou\w*|watch|montre|wallet|portefeuille|handbag|sac à main|purse)\b")
stats = {}; out = []
def inc(k): stats[k] = stats.get(k, 0) + 1
for r in d:
    dom = (r['d'] or '').lower().replace('www.', '')
    acs = r.get('acs') or {}
    tot = sum(v or 0 for v in acs.values()); core = sum(v or 0 for k, v in acs.items() if k in CORE)
    if not tot or core / tot < 0.5: inc('hors_coach'); continue
    if dom in seen: inc('vu'); continue
    best = [b for b in (r.get('best') or []) if not EXTRA.search(b['t'] or '')]
    if not best: inc('sans_produit'); continue
    main = best[0]
    if LAB.search(main['t'] or ''): inc('labo_sante'); continue
    if FASH.search(main['t'] or ''): inc('mode_bijou'); continue
    if not main['pub'] or main['pub'] < minage: inc('produit_vieux_ou_inconnu'); continue
    a = r['a'] or 0; tt = r.get('t'); inact = max((tt or a) - a, 0)
    if inact > 3 * max(a, 1): inc('ratio'); continue
    inc('garde')
    h = r.get('h') or {}; hs = [h[k] for k in sorted(h)]
    mk = ','.join(f"{k}{round(100*(v or 0)/tot)}" for k, v in sorted(acs.items(), key=lambda kv: -(kv[1] or 0))[:3])
    out.append(dict(d=dom, cc=r.get('cc'), a=a, inact=inact, p=r['p'], cur=r['cur'], mk=mk, h=hs[-8:], main=main, best=best))
out.sort(key=lambda x: -x['a'])
print(len(d), 'lignes', stats)
for x in out:
    print(f"{x['d'][:28]:28} prod{x['main']['pub']} A{x['a']:>4}/I{x['inact']:>4} p{x['p']} {x['cur']} {x['mk'][:16]:16} h{x['h']} | {x['main']['t'][:50]} {x['main']['pr']}")
json.dump(out, open(src.rsplit('.',1)[0] + '-sl3.json', 'w', encoding='utf-8'), ensure_ascii=False)
