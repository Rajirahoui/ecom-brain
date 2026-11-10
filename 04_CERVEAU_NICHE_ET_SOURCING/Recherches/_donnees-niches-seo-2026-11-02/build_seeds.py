import json, re, unicodedata, os
keep=('Maison et jardin','Équipements sportifs','Quincaillerie','Arts et loisirs','Jeux et jouets','Fournitures de bureau','Animaux et articles pour animaux de compagnie','Meubles',"Appareils photo, caméras et instruments d'optique",'Bébés et tout-petits','Bagages et maroquinerie','Véhicules et accessoires')
ban=re.compile(r"instrument|musique|alcool|vin\b|vins\b|bière|tabac|cigar|arme|chasse et tir|munition|adulte|santé|médic|pharma|casino|poker|jeux d'argent|lingerie|maillot|sexe|érotique|appareils photo|caméra|objectif|flash|véhicules >|pièces|fournitures de bureau > papier|étiquette|vis\b|écrou|boulon|rivet|clou|colle|adhésif|recharge|cartouche|consommable|ampoule|pile|batterie|fusible|joint|ressort|pièce|élastique|aiguille|perle|fil\b|tissu|ruban|bouton|crayon|stylo-bille|enveloppe|trombone|agrafe|gomme|fête|déguis|costume|bougie d'anniversaire|ballons", re.I)
lines=[l.strip() for l in open('tax/taxonomy-fr.txt') if ' - ' in l]
done=set()
for f in ['raw.json','raw2.json','raw-tb.json']:
    if os.path.exists(f): done|=set(json.load(open(f)).keys())
KEEP={'sans','mors','enclos','licous','dos','bois','tapis','puis','très','alors','repas','matelas','pas','gros','bas','frais','lis','vis','tennis','jus','avis','fois','souris','colis','radis','pois','palais','cyprès','relais','tamis','vernis','châssis','gaz','nez','prix','croix','noix','voix','choix','paradis','abris','tournevis','plus','autobus','cactus','fils'}
def sing(w):
    if w in KEEP: return w
    if w.endswith('aux') and len(w)>4: return w[:-3]+'al'
    if len(w)>3 and w[-1] in 'sx' and not w.endswith(('ss','us','is')): return w[:-1]
    return w
seeds=[]; seen=set()
for l in lines:
    path=l.split(' - ',1)[1]
    if not path.startswith(keep): continue
    if path.startswith('Véhicules et accessoires') and 'Accessoires' not in path and 'Équipement' not in path and 'Remorques' not in path: continue
    if ban.search(path): continue
    leaf=path.split(' > ')[-1].lower()
    leaf=re.sub(r"\(.*?\)","",leaf).strip()
    for part in re.split(r" et |, ", leaf):
        part=part.strip()
        if not part or len(part)<4: continue
        s=' '.join(sing(w) for w in part.split())
        if s in seen or s in done: continue
        if re.match(r'(accessoire|pièce|kit|recharge|nourriture|aliment|friandise|complément|vermifuge|produit|traitement)',s) or re.search(r'nourriture|aliment|friandise|vermifuge|complément|médic|hygiénique',s): continue
        seen.add(s); seeds.append(s)
open('seeds3.txt','w').write('\n'.join(seeds)+'\n')
print(len(seeds)); print(seeds[:40]); print(seeds[-20:])
