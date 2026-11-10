"""Tests de maillage_blog.py : python3 test_maillage.py"""
from maillage_blog import repointer, grappe, ajouter_lien

S = 'style="color:#F7888A;font-weight:bold;text-decoration:underline"'


def lien(href, txt):
    return f'<a href="{href}" title="x" {S}>{txt}</a>'


def test_ancre_exacte_vers_accueil():
    b = f'<p>Choisir un {lien("/collections/tous-nos-sacs", "sac de transport pour chat")} solide.</p>'
    nb, home, fix = repointer(b)
    assert 'href="/"' in nb and 'tous-nos-sacs' not in nb
    assert (home, fix) == (1, 0)
    assert 'title="x"' in nb and S in nb


def test_ancre_absolue_et_majuscule():
    b = f'<p>{lien("https://le-sac-chat.com/collections/sac-de-transport-pour-chat", "Sac de transport pour <strong>chat</strong>")}</p>'
    nb, home, fix = repointer(b)
    assert 'href="/"' in nb and (home, fix) == (1, 0)


def test_ancre_catalogue_inchangee():
    b = f'<p>{lien("/collections/tous-nos-sacs", "tous nos sacs de transport pour chat")}</p>'
    assert repointer(b) == (b, 0, 0)


def test_adresse_redirigee_corrigee():
    b = f'<p>{lien("/collections/sac-de-transport-pour-chat", "nos sacs de transport")}</p>'
    nb, home, fix = repointer(b)
    assert 'href="/collections/tous-nos-sacs"' in nb and (home, fix) == (0, 1)


def test_grappe():
    assert grappe('sac-de-transport-pour-deux-chats-bonne-idee', '') == 'sac-de-transport-pour-2-chats'
    assert grappe('sac-a-dos-pour-maine-coon', '') == 'sac-de-transport-pour-chat-xxl'
    assert grappe('sac-de-transport-avion-pour-chat-guide', '') == 'sac-de-transport-avion-pour-chat'
    assert grappe('sac-de-transport-pour-chat-10-kg', '') == 'sac-de-transport-pour-chat-10-kg'
    assert grappe('comment-choisir-un-sac-de-transport-pour-chaton-le-guide-complet', '') == 'sac-de-transport-pour-chaton'
    assert grappe('otite-chat-sac-de-transport', 'Otite du chat') is None


C = 'sac-de-transport-avion-pour-chat'
E = ['sac de transport avion', 'sac de cabine']


def test_ajout_simple():
    b = '<h2>Le sac de cabine idéal</h2><p>Un bon sac de cabine passe sous le siège.</p>'
    nb, act = ajouter_lien(b, C, E)
    assert act == 'ajoute'
    assert '<h2>Le sac de cabine idéal</h2>' in nb
    assert f'<a href="/collections/{C}"' in nb and '>sac de cabine</a> passe' in nb


def test_deja_lie():
    b = f'<p>{lien("/collections/" + C, "ici")} et un sac de cabine.</p>'
    assert ajouter_lien(b, C, E) == (b, 'deja')


def test_plein_avec_lien_generique_retire():
    b = (f'<p>{lien("/products/a", "a")} {lien("/products/b", "b")} '
         f'{lien("/collections/tous-nos-sacs", "nos sacs")}. Un sac de cabine.</p>')
    nb, act = ajouter_lien(b, C, E)
    assert act == 'ajoute'
    assert 'tous-nos-sacs' not in nb and 'nos sacs' in nb
    assert nb.count('<a ') == 3


def test_plein_sans_lien_retirable():
    b = (f'<p>{lien("/products/a", "a")} {lien("/products/b", "b")} '
         f'{lien("/", "sac de transport pour chat")}. Un sac de cabine.</p>')
    assert ajouter_lien(b, C, E) == (b, 'plein')


def test_expression_seulement_en_titre():
    b = '<h2>Un sac de cabine</h2><p>Rien ici.</p>'
    assert ajouter_lien(b, C, E) == (b, 'introuvable')


def test_expression_dans_un_lien_existant_ignoree():
    b = f'<p>{lien("/products/a", "sac de cabine")} puis un sac de cabine.</p>'
    nb, act = ajouter_lien(b, C, E)
    assert act == 'ajoute' and nb.count('sac de cabine</a>') == 2


def test_expression_coupee_par_balise_ignoree():
    b = '<p>Un <strong>sac</strong> de cabine.</p><li>Le sac de transport avion léger.</li>'
    nb, act = ajouter_lien(b, C, E)
    assert act == 'ajoute' and '>sac de transport avion</a> léger' in nb


if __name__ == '__main__':
    import sys
    fails = 0
    for name, f in list(globals().items()):
        if name.startswith('test_'):
            try:
                f(); print('ok  ', name)
            except Exception as e:
                fails += 1; print('FAIL', name, repr(e))
    sys.exit(1 if fails else 0)
