"""Option « +7 feutres » = UN seul supplément de 4 € par commande, pas 4 € par ardoise (Raji, 24/11).

Bug constaté le 24/11 : cocher l'option passait TOUTES les ardoises du palier en variante « 14 feutres (+7 en plus) »
(id2 x n) : +4 € pour 1 ardoise, +8 € pour 2, +12 € pour 3, et 7 feutres de plus PAR ardoise.
Correction : la fiche ajoute toujours n x 7 feutres (un seul AddToCart Meta), puis tdnp-panier.js passe UNE ardoise
en 14 feutres par le fetch de l'iframe (fetchSansSuivi, aucun 2e AddToCart). Prix affichés : palier + 4 € une fois.
Remises vérifiées le 24/11 sur un panier mixte (cart.js) : 1x14 = 43,90 · 1x7+1x14 = 63,90 · 2x7+1x14 = 83,90.

python theme.py dupliquer            copie du MAIN -> imprime l'id (à écrire dans theme_id.txt)
python theme.py ecrire <theme_id>    remplacements ciblés sur la copie (refuse le MAIN), relecture MD5
Sauvegarde des fichiers d'origine : avant/ ; fichiers envoyés : build/."""
import hashlib, sys, time
from pathlib import Path
ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[1]))
sys.path.insert(0, str(ICI.parent))
from gql import gql
from theme_io import lire, gid

SECTION, PANIER = 'sections/tdn-produit.liquid', 'assets/tdnp-panier.js'

MAJ_AVANT = """    function maj() {
      var unite = ajout && ajout.checked ? prix2 : prix;
      var compare = ajout && ajout.checked ? barre2 : barre1;
      if (!(compare > unite)) compare = unite;
      id.value = ajout && ajout.checked ? id2 : id1;
      racine.querySelectorAll('.tdn-palier').forEach(function (l) {
        var r = l.querySelector('input'), n = +r.value || 1, remise = +r.dataset.remise || 0, fixe = Math.round((+r.dataset.remiseFixe || 0) * 100);
        var plein = compare * n, net = Math.round(unite * n * (1 - remise / 100)) - fixe;
"""
MAJ_APRES = """    /* 24/11 (Raji) : « +7 feutres » = UN seul supplément de (prix2 - prix) par commande, quel que soit le palier.
       Avant : toutes les ardoises du palier passaient en 14 feutres (+4 € x n). Le formulaire envoie toujours
       n x 7 feutres ; tdnp-panier.js passe ensuite UNE ardoise en 14 feutres (data-tdn-plus du formulaire). */
    function maj() {
      var coche = !!(ajout && ajout.checked);
      var compare = barre1 > prix ? barre1 : prix;
      var plus = coche ? prix2 - prix : 0, plusBarre = coche ? (barre2 > prix2 ? barre2 : prix2) - compare : 0;
      id.value = id1;
      if (id.form) { id.form.dataset.tdnBase = id1; id.form.dataset.tdnPlus = coche ? id2 : ''; }
      racine.querySelectorAll('.tdn-palier').forEach(function (l) {
        var r = l.querySelector('input'), n = +r.value || 1, remise = +r.dataset.remise || 0, fixe = Math.round((+r.dataset.remiseFixe || 0) * 100);
        var plein = compare * n + plusBarre, net = Math.round(prix * n * (1 - remise / 100)) - fixe + plus;
"""
TETE_AVANT = """      var aff = compare > unite ? unite : unite - f1, bar = compare > unite ? compare : unite;
"""
TETE_APRES = """      var aff = (compare > prix ? prix : prix - f1) + plus, bar = compare + plusBarre;
"""

AJOUT_AVANT = """        return finaliser(r.j.sections).then(function (s) { appliquerSections(s); });
      })
      .catch(function () { var za = $('#tdnp-panier-contenu'); if (za) za.classList.remove('tdnp-attente'); f.submit(); })"""
AJOUT_APRES = """        var plus = f.dataset && f.dataset.tdnPlus;
        return (plus ? unePlus(f.dataset.tdnBase, plus, r.j.sections) : Promise.resolve(r.j.sections))
          .then(finaliser).then(function (s) { appliquerSections(s); });
      })
      .catch(function () { var za = $('#tdnp-panier-contenu'); if (za) za.classList.remove('tdnp-attente'); f.submit(); })"""
FONCTION_AVANT = """  /* Ajout au panier : on reste sur la page"""
FONCTION_APRES = """  /* 24/11 (Raji) : l'option « +7 feutres » vaut UNE fois par ajout, pas une fois par ardoise. La fiche ajoute
     n x 7 feutres (un seul AddToCart Meta), puis on passe ici UNE de ces ardoises en 14 feutres, par le fetch
     de l'iframe (fetchSansSuivi) : Shopify ne voit pas la requête, donc pas de 2e AddToCart. */
  function unePlus(base, plus, sections) {
    var b = location.origin + RACINE;
    return fetchSansSuivi()(b + 'cart.js', { headers: { Accept: 'application/json' } })
      .then(function (r) { return r.json(); })
      .then(function (cart) {
        var qBase = 0, qPlus = 0;
        cart.items.forEach(function (i) {
          if (String(i.variant_id) === String(base)) qBase += i.quantity;
          if (String(i.variant_id) === String(plus)) qPlus += i.quantity;
        });
        if (qBase < 1) return sections;
        var maj = {}; maj[base] = qBase - 1; maj[plus] = qPlus + 1;
        return fetchSansSuivi()(b + 'cart/update.js', {
          method: 'POST', credentials: 'same-origin',
          headers: { 'Content-Type': 'application/json', Accept: 'application/json', 'X-Requested-With': 'XMLHttpRequest' },
          body: JSON.stringify({ updates: maj, sections: sectionsDemandees(), sections_url: location.pathname })
        }).then(function (r) { return r.json().then(function (j) { return r.ok && j.sections ? j.sections : sections; }); });
      })
      .catch(function () { return sections; });
  }

  /* Ajout au panier : on reste sur la page"""

REGLES = {SECTION: [(MAJ_AVANT, MAJ_APRES), (TETE_AVANT, TETE_APRES)],
          PANIER: [(AJOUT_AVANT, AJOUT_APRES), (FONCTION_AVANT, FONCTION_APRES)]}


def main_id():
    return [t for t in gql('{ themes(first:30){ nodes{ id name role } } }')['themes']['nodes'] if t['role'] == 'MAIN'][0]


if sys.argv[1] == 'dupliquer':
    m = main_id(); print('MAIN :', m)
    r = gql('mutation($id:ID!,$n:String){ themeDuplicate(id:$id, name:$n){ newTheme{ id name role } userErrors{ field message } } }',
            {'id': m['id'], 'n': 'Tildane - +7 feutres une fois (24/11)'})['themeDuplicate']
    assert not r['userErrors'], r['userErrors']; nt = r['newTheme']; print('COPIE :', nt)
    for _ in range(60):
        t = gql('query($id:ID!){ theme(id:$id){ processing role } }', {'id': nt['id']})['theme']
        if not t['processing']: break
        time.sleep(5)
    print('prête :', t)
    (ICI / 'theme_id.txt').write_text(nt['id'].split('/')[-1], encoding='utf-8')
elif sys.argv[1] == 'ecrire':
    t = sys.argv[2]
    th = gql('query($id:ID!){ theme(id:$id){ name role } }', {'id': gid(t)})['theme']
    assert th['role'] != 'MAIN', f"refus : {th['name']} est publié"
    print('thème :', th)
    avant = lire(t, list(REGLES))
    fichiers, VUS = [], {}
    for f, regles in REGLES.items():
        c = avant[f]
        (ICI / 'avant' / f).parent.mkdir(parents=True, exist_ok=True)
        (ICI / 'avant' / f).write_text(c, encoding='utf-8')
        for a, n in regles:
            k = c.count(a); assert k == 1, f'{f} : {k} occurrence(s) de {a[:70]!r}'
            c = c.replace(a, n); VUS.setdefault(f, []).append((a, n))
        (ICI / 'build' / f).parent.mkdir(parents=True, exist_ok=True)
        (ICI / 'build' / f).write_text(c, encoding='utf-8')
        fichiers.append({'filename': f, 'body': {'type': 'TEXT', 'value': c}})
    r = gql('mutation($id:ID!,$f:[OnlineStoreThemeFilesUpsertFileInput!]!){ themeFilesUpsert(themeId:$id, files:$f){ upsertedThemeFiles{ filename } userErrors{ filename message } } }',
            {'id': gid(t), 'f': fichiers})['themeFilesUpsert']
    assert not r['userErrors'], r['userErrors']; print('écrits :', [x['filename'] for x in r['upsertedThemeFiles']])
    time.sleep(3)
    d = gql('query($id:ID!,$f:[String!]){ theme(id:$id){ files(filenames:$f, first:10){ nodes{ filename checksumMd5 body{ ... on OnlineStoreThemeFileBodyText{ content } } } } } }',
            {'id': gid(t), 'f': list(REGLES)})['theme']['files']['nodes']
    envoye = {x['filename']: x['body']['value'] for x in fichiers}
    for n in d:
        c = n['body']['content']; f = n['filename']
        md5 = hashlib.md5(envoye[f].encode('utf-8')).hexdigest() == n['checksumMd5']
        nouveaux = all(b in c for _, b in VUS[f]); anciens = any(a in c and a not in b for a, b in VUS[f])
        print(f, '| MD5 identique :', md5, '| nouveaux textes présents :', nouveaux, '| anciens absents :', not anciens)
