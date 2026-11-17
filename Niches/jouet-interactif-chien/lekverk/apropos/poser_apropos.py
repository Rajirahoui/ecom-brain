"""Page « À propos / Notre histoire » de Tildane = même page que lekverk.no/pages/om-oss (capture du 17/11 :
raw/concurrents/lekverk-2026-11-17-om-oss/), même structure et même style, texte en français et infos de Tildane.
Passe par l'Admin API (Raji : « pas en Playwright mais via l'API »).
    python -I -X utf8 lekverk/apropos/poser_apropos.py      (depuis Niches/jouet-interactif-chien)"""
import json
import re
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
NICHE = ICI.parents[1]
sys.path.insert(0, str(NICHE))
from gql import gql  # noqa: E402

css = (NICHE.parents[1] / 'raw/concurrents/lekverk-2026-11-17-om-oss/styles.css').read_text(encoding='utf-8')
css = css[css.find('.lv-about {'):]                      # sans le padding propre à leur section
css = css.replace('lv-about', 'tdn-ap').replace('--lv-', '--tdn-ap-').replace('lv-', 'tdn-ap-')
css = re.sub(r'\n\s+', '\n', css).strip()

ARTICLE = """<article class="tdn-ap" lang="fr"><header class="tdn-ap-hero">
<h1>Notre histoire</h1>
<p>La curiosité devient découverte, avec des jouets qui laissent aux enfants la place d'explorer, de créer et d'apprendre en jouant.</p>
</header>
<ul class="tdn-ap-values">
<li class="tdn-ap-value"><strong>Explorer</strong> <span>Découvrir comment les choses fonctionnent</span></li>
<li class="tdn-ap-value"><strong>Créer</strong> <span>Donner forme à ses propres idées</span></li>
<li class="tdn-ap-value"><strong>Apprendre</strong> <span>Essayer, réfléchir et trouver de nouvelles solutions</span></li>
</ul>
<section class="tdn-ap-section"><span class="tdn-ap-label">Bienvenue chez Tildane</span>
<h2>Apprendre commence par la curiosité</h2>
<p>Bienvenue chez <strong>Tildane</strong>, là où le jeu et l'apprentissage se rencontrent. Nous choisissons des jouets tournés vers les STIM et la pédagogie : construire, créer, dessiner, et explorer les sciences, la technologie et les mathématiques.</p>
<p>Nous croyons qu'il faut laisser les enfants essayer par eux-mêmes. Quand ils posent une question, testent une idée et recommencent, ils découvrent en chemin. Nous voulons faire plus de place à ces moments-là, au quotidien.</p>
</section>
<hr class="tdn-ap-divider">
<section class="tdn-ap-section"><span class="tdn-ap-label">Jeu &amp; apprentissage</span>
<h2>Petites découvertes. Grandes possibilités.</h2>
<p>Une tour qui tombe. Un motif qui se répète. Un dessin qui s'allume enfin. Le jeu offre mille occasions d'observer, de comparer et de trouver des solutions.</p>
<p>Chez Tildane, nous voulons proposer des jouets qui invitent l'enfant à participer et à imaginer. Chaque jouet ouvre la porte à d'autres découvertes, et donne à la curiosité de nouveaux points de départ.</p>
<aside class="tdn-ap-note">
<p><strong>Que veut dire STIM ?</strong> STIM signifie sciences, technologie, ingénierie et mathématiques. Chez Tildane, on explore ces domaines par le jeu et par des activités concrètes.</p>
</aside>
</section>
<hr class="tdn-ap-divider">
<section class="tdn-ap-section"><span class="tdn-ap-label">Les enfants &amp; les familles</span>
<h2>De la place pour explorer ensemble</h2>
<p>La curiosité des enfants est le point de départ de Tildane. Nous voulons proposer des jouets qui laissent place à leurs propres découvertes, que l'enfant joue seul, avec ses frères et sœurs, avec des amis ou avec un adulte.</p>
<p>Pas besoin d'avoir toutes les réponses pour jouer avec eux. Parfois, le meilleur moment de jeu commence par une simple question : « Et si on essayait ça ? »</p>
<p>Notre ambition : vous aider à trouver plus facilement des jouets qui donnent à la fois le plaisir de créer et l'envie d'apprendre.</p>
</section>
<p class="tdn-ap-signature">— L'équipe Tildane</p>
<section class="tdn-ap-contact">
<h2>Envie de nous dire bonjour ?</h2>
<p>Nous serons ravis de vous lire, que vous ayez une question ou une petite découverte à partager : <a href="mailto:contact@tildane.com">contact@tildane.com</a>.</p>
</section>
<footer class="tdn-ap-footer"><strong>Tildane</strong>
<div>Nom commercial exploité par Reda Tahraoui</div>
<address>Rue des Eburons<br>4000 Liège, Belgique</address></footer></article>"""

corps = '<style>\n' + css + '\n</style>\n' + ARTICLE
page = [p for p in gql('{ pages(first:50){ nodes{ id handle title templateSuffix body } } }')['pages']['nodes'] if p['handle'] == 'notre-histoire'][0]
(ICI / 'page-avant.json').write_text(json.dumps(page, ensure_ascii=False, indent=1), encoding='utf-8')
(ICI / 'page-apres.html').write_text(corps, encoding='utf-8')
r = gql('mutation($id:ID!,$p:PageUpdateInput!){ pageUpdate(id:$id, page:$p){ page{ handle title templateSuffix } userErrors{ field message } } }',
        {'id': page['id'], 'p': {'title': 'À propos', 'body': corps, 'templateSuffix': ''}})
print(r)
