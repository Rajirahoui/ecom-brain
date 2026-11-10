# Range par race tous les mots « sac » tirés (graines générales + graines de race).
# Usage : python3 trier_races.py sortie.csv
import csv, glob, json, os, re, sys, unicodedata
HERE = os.path.dirname(os.path.abspath(__file__))
def norm(s):
    s = unicodedata.normalize('NFKD', s.lower()).encode('ascii', 'ignore').decode()
    return re.sub(r'\s+', ' ', re.sub(r"[’'\-]", ' ', s)).strip()
RACES = [
    ('Maine coon', r'\bmaine? ?coon|\bmain coon|mainecoon'), ('Ragdoll', r'\bragdoll'), ('Sphynx', r'\bsphynx|sphinx'), ('Persan', r'\bpersan'),
    ('British shorthair', r'\bbritish'), ('Chartreux', r'\bchartreux'), ('Siamois', r'\bsiamois'), ('Bengal', r'\bbengal'), ('Scottish fold', r'\bscottish'),
    ('Norvégien', r'\bnorvegien'), ('Sibérien', r'\bsiberien'), ('Sacré de Birmanie', r'\bbirman|\bbirmanie'), ('Savannah', r'\bsavannah'), ('Angora', r'\bangora'),
    ('Munchkin', r'\bmunchkin'), ('Abyssin', r'\babyssin'), ('Européen', r'\beuropeen'), ('Bleu russe', r'\bbleu russe'), ('Exotic shorthair', r'\bexotic'),
    ('Devon / Cornish rex', r'\b(devon|cornish|selkirk) rex'), ('Ragamuffin', r'\bragamuffin'), ('Oriental', r'\boriental'),
]
# Un mot de transport = le sac sert à porter le chat. Sans lui, c'est une marque de sac, un vêtement ou le pays (Birmanie).
TRANSPORT = r'\b(transport|transporter|dos|hublot|bulle|voyage|cabine|avion|ventral|bandouliere|porte)\b'
rows = {}
for f in glob.glob(os.path.join(HERE, '..', '*.json')) + glob.glob(os.path.join(HERE, '*.json')) + glob.glob(os.path.join(HERE, '..', 'tout', '*.json')):
    for k in json.load(open(f)):
        rows.setdefault(k['phrase'], k)
out = []
for p, k in rows.items():
    n = norm(p)
    if not re.search(r'\b(sac|sacs|sacoche)\b', n):
        continue
    race = next((nom for nom, pat in RACES if re.search(pat, n)), None)
    if race:
        if re.search(TRANSPORT, n) and not re.search(r'\b(regle|jeu)\b', n):
            ok = 'oui'
        elif re.search(r'\b(croquette|croquettes|course|regle|jeu|accessoires|ceintures|chaussettes|cardi|birmanie|shan|than|banned)\b', n):
            ok = 'non (croquettes, vêtement, jeu ou pays)'
        else:
            ok = 'à vérifier (sac de transport, marque de sac ou sac de croquettes ?)'
        out.append((race, k, ok))
ordre = {nom: i for i, (nom, _) in enumerate(RACES)}
out.sort(key=lambda t: (t[2] != 'oui', ordre[t[0]], -t[1]['volume'], t[1]['phrase']))
with open(sys.argv[1], 'w', newline='', encoding='utf-8-sig') as fh:
    w = csv.writer(fh, delimiter=';')
    w.writerow(['race', 'mot_cle', 'volume_mois', 'cpc_usd', 'kd', 'sac pour porter le chat ?'])
    for race, k, ok in out:
        w.writerow([race, k['phrase'], k['volume'], '' if k.get('cpc') is None else str(k['cpc']).replace('.', ','), k.get('kd') if k.get('kd') is not None else '', ok])
for race, k, ok in out:
    if ok == 'oui':
        print(f"{race} | {k['phrase']} | {k['volume']} | KD {k.get('kd')}")
print('total', len(out), 'dont pertinents', sum(1 for t in out if t[2] == 'oui'))
