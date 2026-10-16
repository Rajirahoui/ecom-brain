"""Pages ajoutées le 16/10 : fiche doudou personnalisé, liste Conseils, résultats de recherche, mot de passe.

Les corps et la logique sont rendus ici ; site.py les habille (en-tête, pied, CSS) via page().
"""
import json

import gen_pages as g

IMG = g.IMG

# ------------------------------------------------------------------ doudous plats (tête + carré)
TETES = {
    "Lapin": '<ellipse cx="86" cy="34" rx="11" ry="30" fill="{F}"></ellipse><ellipse cx="114" cy="34" rx="11" ry="30" fill="{F}"></ellipse><ellipse cx="86" cy="36" rx="5" ry="21" fill="#F6CFC6"></ellipse><ellipse cx="114" cy="36" rx="5" ry="21" fill="#F6CFC6"></ellipse><circle cx="100" cy="74" r="30" fill="{F}"></circle><circle cx="89" cy="72" r="3.5" fill="#273444"></circle><circle cx="111" cy="72" r="3.5" fill="#273444"></circle><path d="M96 82 L104 82 L100 86 Z" fill="#E88F8A"></path>',
    "Lion": '<circle cx="100" cy="70" r="40" fill="#D9A66B"></circle><circle cx="100" cy="72" r="28" fill="{F}"></circle><circle cx="90" cy="68" r="3.5" fill="#273444"></circle><circle cx="110" cy="68" r="3.5" fill="#273444"></circle><ellipse cx="100" cy="80" rx="6" ry="4" fill="#273444"></ellipse>',
    "Panda": '<circle cx="76" cy="48" r="12" fill="#273444"></circle><circle cx="124" cy="48" r="12" fill="#273444"></circle><circle cx="100" cy="74" r="32" fill="#ffffff"></circle><ellipse cx="88" cy="72" rx="8" ry="10" fill="#273444"></ellipse><ellipse cx="112" cy="72" rx="8" ry="10" fill="#273444"></ellipse><circle cx="88" cy="71" r="2.5" fill="#ffffff"></circle><circle cx="112" cy="71" r="2.5" fill="#ffffff"></circle><ellipse cx="100" cy="86" rx="5" ry="3.5" fill="#273444"></ellipse>',
    "Oie": '<path d="M92 104 Q86 60 96 30 Q100 18 110 22 Q118 26 112 40 Q104 62 110 104 Z" fill="{F}"></path><path d="M110 24 L128 28 L112 34 Z" fill="#F2A541"></path><circle cx="106" cy="30" r="3" fill="#273444"></circle>',
}


def doudou_plat(tete, fill="{F}", largeur="62%", prenom=None):
    """Doudou plat : carré de tissu posé en losange, coins noués, tête d'animal au sommet."""
    corps = ('<path d="M100 92 L176 150 L100 206 L24 150 Z" fill="{F}" stroke="rgba(39,52,68,.22)" stroke-width="2"></path>'
             '<circle cx="24" cy="150" r="9" fill="{F}" stroke="rgba(39,52,68,.22)" stroke-width="2"></circle><circle cx="176" cy="150" r="9" fill="{F}" stroke="rgba(39,52,68,.22)" stroke-width="2"></circle><circle cx="100" cy="206" r="9" fill="{F}" stroke="rgba(39,52,68,.22)" stroke-width="2"></circle>'
             '<path d="M44 150 L100 108 L156 150 L100 192 Z" fill="none" stroke="rgba(39,52,68,.12)" stroke-width="2" stroke-dasharray="5 5"></path>')
    texte = ""
    if prenom:
        texte = f'<text x="100" y="160" text-anchor="middle" font-size="22" style="font-family: {{{{perso.police}}}}; text-transform: {{{{perso.casse}}}}" fill="{{{{perso.fil}}}}">{prenom}</text>'
    return (f'<svg width="{largeur}" viewBox="0 0 200 220" aria-hidden="true">'
            + corps.replace("{F}", fill) + TETES[tete].replace("{F}", fill) + texte + "</svg>")


def illus_tout(var="p"):
    """Illustrations des cartes produit : ourson, lapin, nuage (v2) et les quatre doudous plats personnalisés."""
    f = "{{%s.fill}}" % var
    s = g.illus(var)
    for tete in TETES:
        s += f'<sc-if value="{{{{{var}.isFlat{tete}}}}}" hint-placeholder-val="{{{{ false }}}}">{doudou_plat(tete, f)}</sc-if>'
    return s


PERSO_PRODS = [
    ("Plume, doudou lapin brodé", "Lapin", "Crème", "#F4EEE4", "#F1E9DE", "Elle écoute tout avec ses grandes oreilles, surtout les berceuses."),
    ("Sacha, doudou lion brodé", "Lion", "Crème", "#F7EEDF", "#F2DDB8", "Il rugit tout bas pour ne réveiller personne."),
    ("Bambou, doudou panda brodé", "Panda", "Bleu ciel", "#E2EEF7", "#ffffff", "Il fait la sieste n\\u2019importe où, surtout dans les bras."),
    ("Georgette, doudou oie brodée", "Oie", "Crème", "#EEF2EA", "#ffffff", "Elle se dandine du berceau au parc, sans jamais se perdre."),
]


def perso_js_items():
    """Lignes à ajouter au tableau PRODS des collections."""
    out = []
    for nom, tete, coul, bg, fill, trait in PERSO_PRODS:
        flags = ", ".join(f"isFlat{t}: {'true' if t == tete else 'false'}" for t in TETES)
        out.append(f"      {{ name: '{nom}', trait: '{trait}', type: 'perso', animal: '{'Ourson' if tete == 'Ours' else tete}', color: '{coul}', bg: '{bg}', fill: '{fill}', isBear: false, isBunny: false, isCloud: false, {flags}, href: 'PersoV2.dc.html' }}")
    return ",\n".join(out)


# ------------------------------------------------------------------ fiche personnalisée
PERSO = f"""<div class="wrap" style="padding-top: 20px; font-size: 14px; opacity: .75"><a href="AccueilV2.dc.html">Accueil</a> / <a href="CollectionPersoV2.dc.html" data-url="/collections/doudou-personnalise">Doudou personnalisé</a> / {{{{perso.court}}}}</div>
<section class="wrap pdp" style="padding-top: 24px; padding-bottom: 72px">
<div class="gal" style="display: flex; flex-direction: column; gap: 14px; position: sticky; top: 100px">
<div class="card stage" style="position: relative; aspect-ratio: 1 / 1; background: {{{{perso.bg}}}}; display: flex; align-items: center; justify-content: center">
<svg class="cloud" style="position: absolute; top: 22px; right: 22px; opacity: .9" width="96" height="38" viewBox="0 0 180 70" aria-hidden="true"><path d="M30 66h118a22 22 0 0 0 2-43.9A34 34 0 0 0 86 10a26 26 0 0 0-46 14A21 21 0 0 0 30 66z" fill="#ffffff"></path></svg>
<sc-if value="{{{{isLapin}}}}" hint-placeholder-val="{{{{ true }}}}">{doudou_plat("Lapin", "{{perso.fill}}", "70%", "{{perso.apercu}}")}</sc-if>
<sc-if value="{{{{isLion}}}}" hint-placeholder-val="{{{{ false }}}}">{doudou_plat("Lion", "{{perso.fill}}", "70%", "{{perso.apercu}}")}</sc-if>
<sc-if value="{{{{isPanda}}}}" hint-placeholder-val="{{{{ false }}}}">{doudou_plat("Panda", "{{perso.fill}}", "70%", "{{perso.apercu}}")}</sc-if>
<sc-if value="{{{{isOie}}}}" hint-placeholder-val="{{{{ false }}}}">{doudou_plat("Oie", "{{perso.fill}}", "70%", "{{perso.apercu}}")}</sc-if>
<span style="position: absolute; bottom: 16px; left: 16px; background: #ffffff; font-size: 13px; font-weight: 800; padding: 6px 12px; border-radius: 999px">Aperçu de la broderie</span>
</div>
<p style="margin: 0; font-size: 13px; opacity: .7">Aperçu indicatif : la broderie réelle suit le modèle du fabricant.</p>
</div>

<div style="display: flex; flex-direction: column; gap: 20px">
<span style="align-self: flex-start; background: #EAF3FA; color: #3D6A8E; font-weight: 800; font-size: 13px; padding: 6px 14px; border-radius: 999px">Dès la naissance · Norme CE et EN 71</span>
<h1 class="serif title" style="font-size: 44px; line-height: 1.08; margin: 0; font-weight: 600">{{{{perso.titre}}}}</h1>
<p style="margin: 0; font-size: 18px">Un doudou plat tout doux, brodé au prénom de bébé. Le cadeau qui n'appartient qu'à lui.</p>
<div style="display: flex; align-items: baseline; gap: 10px; flex-wrap: wrap"><span class="serif" style="font-size: 32px; font-weight: 600">29,90 €</span><span style="font-size: 14px; font-weight: 700; opacity: .75">TTC · Livraison offerte</span></div>
<div style="display: flex; gap: 14px; align-items: center; background: #EAF3FA; border-radius: 20px; padding: 14px 18px"><span style="display: flex; flex-direction: column; line-height: 1.4"><strong class="serif" style="font-size: 18px; font-weight: 600">Qui est {{{{perso.prenomDoudou}}}} ?</strong><span style="font-size: 15px">{{{{perso.trait}}}}</span></span></div>

<div style="display: flex; flex-direction: column; gap: 10px"><strong style="font-size: 15px">1. L'animal</strong>
<div class="chiprow"><sc-for list="{{{{animaux}}}}" as="a" hint-placeholder-count="4"><button class="chip" aria-pressed="{{{{a.on}}}}" onClick="{{{{a.pick}}}}">{{{{a.label}}}}</button></sc-for></div></div>

<div style="display: flex; flex-direction: column; gap: 10px"><strong style="font-size: 15px">2. Le coloris : {{{{perso.coloris}}}}</strong>
<div style="display: flex; gap: 12px; flex-wrap: wrap"><sc-for list="{{{{coloris}}}}" as="c" hint-placeholder-count="4"><button aria-label="Coloris {{{{c.label}}}}" aria-pressed="{{{{c.on}}}}" onClick="{{{{c.pick}}}}" class="opt" style="width: 44px; height: 44px; border-radius: 50%; background: {{{{c.fill}}}}; border: 3px solid #ffffff; box-shadow: 0 0 0 2px {{{{c.ring}}}}; cursor: pointer"></button></sc-for></div></div>

<div class="field"><label for="prenom">3. Son prénom</label>
<input id="prenom" maxlength="12" autocomplete="off" placeholder="Par exemple : Léa" value="{{{{nom}}}}" onInput="{{{{setNom}}}}">
<span style="font-weight: 600; font-size: 13px; opacity: .75">Jusqu'à [nombre de lettres, à confirmer avec le fabricant]. Nous brodons exactement ce que vous écrivez : vérifiez l'orthographe.</span></div>

<div style="display: flex; flex-direction: column; gap: 10px"><strong style="font-size: 15px">4. L'écriture</strong>
<div class="chiprow"><sc-for list="{{{{polices}}}}" as="p" hint-placeholder-count="3"><button class="chip" aria-pressed="{{{{p.on}}}}" onClick="{{{{p.pick}}}}" style="font-family: {{{{p.css}}}}; text-transform: {{{{p.casse}}}}">{{{{p.label}}}}</button></sc-for></div></div>

<div style="display: flex; flex-direction: column; gap: 10px"><strong style="font-size: 15px">5. La couleur du fil : {{{{perso.filNom}}}}</strong>
<div style="display: flex; gap: 12px"><sc-for list="{{{{fils}}}}" as="f" hint-placeholder-count="4"><button aria-label="Fil {{{{f.label}}}}" aria-pressed="{{{{f.on}}}}" onClick="{{{{f.pick}}}}" class="opt" style="width: 40px; height: 40px; border-radius: 50%; background: {{{{f.c}}}}; border: 3px solid #ffffff; box-shadow: 0 0 0 2px {{{{f.ring}}}}; cursor: pointer"></button></sc-for></div></div>

<div style="background: #FFF7E8; border: 2px solid #F2C14E; border-radius: 18px; padding: 14px 18px; font-size: 14px; line-height: 1.5"><strong>Brodé pour votre enfant :</strong> ce doudou ne peut être ni repris ni échangé, c'est un article personnalisé (Code de la consommation, art. L221-28). Un défaut de fabrication reste pris en charge.</div>

<button class="btn" onClick="{{{{ajouter}}}}" aria-disabled="{{{{bloque}}}}" style="background: {{{{btnBg}}}}; color: #ffffff; cursor: {{{{btnCurseur}}}}">{{{{btnTexte}}}}</button>

<div style="display: flex; flex-direction: column; gap: 10px; font-size: 15px; font-weight: 700">
<span>Brodé puis livré : [délai constaté, broderie + acheminement]</span>
<span>Livraison offerte · Paiement sécurisé</span>
</div>

<div style="display: flex; flex-direction: column; gap: 10px">
<sc-for list="{{{{acc}}}}" as="a" hint-placeholder-count="4">
<div style="background: #ffffff; border: 1px solid #E3DDD2; border-radius: 18px; padding: 2px 20px">
<button onClick="{{{{a.toggle}}}}" aria-expanded="{{{{a.open}}}}" style="width: 100%; min-height: 56px; display: flex; justify-content: space-between; align-items: center; background: transparent; border: 0; font-family: inherit; font-size: 16px; font-weight: 800; color: #273444; cursor: pointer; padding: 0; text-align: left">{{{{a.title}}}}<span style="font-size: 22px; color: #3D6A8E">{{{{a.sign}}}}</span></button>
<div class="acc-body" style="grid-template-rows: {{{{a.rows}}}}"><div style="overflow: hidden"><p style="margin: 0 0 16px; font-size: 15px">{{{{a.body}}}}</p></div></div>
</div>
</sc-for>
</div>
</div>
</section>"""

PERSO_OV = """<div class="sticky-m" style="background: #FBF8F2; border-top: 1px solid #E3DDD2; padding: 12px 16px; gap: 12px; align-items: center; box-shadow: 0 -10px 30px rgba(39,52,68,.08)">
<div style="display: flex; flex-direction: column; line-height: 1.2"><strong style="font-size: 14px">{{perso.court}}</strong><span style="font-weight: 800">29,90 €</span></div>
<button class="btn" onClick="{{ajouter}}" aria-disabled="{{bloque}}" style="flex: 1; min-height: 52px; background: {{btnBg}}; color: #ffffff">{{btnCourt}}</button>
</div>
<sc-if value="{{toastOn}}" hint-placeholder-val="{{ false }}"><div class="toast" role="status">{{toastText}}</div></sc-if>"""

PERSO_JS = """  constructor(props) { super(props); this.state = { a: 0, c: 0, nom: '', p: 0, f: 0, open: 'preuve', cart: 0, toast: '' }; }
  componentWillUnmount() { clearTimeout(this._t); }
  renderVals() {
    const s = this.state;
    const A = [
      { label: 'Lapin', court: 'Plume, doudou lapin brodé', doudou: 'Plume', titre: 'Plume, doudou lapin brodé au prénom', trait: 'Elle écoute tout avec ses grandes oreilles, surtout les berceuses.', coloris: [['Crème', '#F1E9DE', '#F4EEE4'], ['Rose poudré', '#F3D2CF', '#FBEDEB'], ['Bleu ciel', '#D5E6F3', '#EAF3FA'], ['Sauge', '#D3DDCB', '#EEF2EA']] },
      { label: 'Lion', court: 'Sacha, doudou lion brodé', doudou: 'Sacha', titre: 'Sacha, doudou lion brodé au prénom', trait: 'Il rugit tout bas pour ne réveiller personne.', coloris: [['Crème', '#F2DDB8', '#F7EEDF'], ['Moutarde', '#EBC77A', '#F8EFD9'], ['Sauge', '#D3DDCB', '#EEF2EA']] },
      { label: 'Panda', court: 'Bambou, doudou panda brodé', doudou: 'Bambou', titre: 'Bambou, doudou panda brodé au prénom', trait: 'Il fait la sieste n\\u2019importe où, surtout dans les bras.', coloris: [['Bleu ciel', '#D5E6F3', '#E2EEF7'], ['Rose poudré', '#F3D2CF', '#FBEDEB'], ['Crème', '#F1E9DE', '#F4EEE4']] },
      { label: 'Oie', court: 'Georgette, doudou oie brodée', doudou: 'Georgette', titre: 'Georgette, doudou oie brodée au prénom', trait: 'Elle se dandine du berceau au parc, sans jamais se perdre.', coloris: [['Blanc', '#FFFFFF', '#EEF2EA'], ['Bleu ciel', '#D5E6F3', '#E2EEF7'], ['Rose poudré', '#F3D2CF', '#FBEDEB'], ['Terracotta', '#E2B39B', '#F8EAE2']] }
    ];
    const P = [ { label: 'Douce', css: '\\'Fraunces\\', Georgia, serif', casse: 'none' }, { label: 'Ronde', css: '\\'Nunito\\', sans-serif', casse: 'none' }, { label: 'Capitales', css: '\\'Nunito\\', sans-serif', casse: 'uppercase' } ];
    const F = [ ['Bleu nuit', '#273444'], ['Bleu Calinuage', '#3D6A8E'], ['Rose', '#D98C8C'], ['Crème', '#CDB898'] ];
    const a = A[s.a]; const c = a.coloris[Math.min(s.c, a.coloris.length - 1)];
    const nom = s.nom.trim();
    const ACC = [
      { id: 'preuve', title: 'Sa preuve de sécurité', body: 'Norme CE et EN 71, certificat du fabricant [référence]. Testé pour tous les âges, dès la naissance.' },
      { id: 'matiere', title: 'Matière et dimensions', body: '[Composition et dimensions données par le fabricant, recopiées telles quelles.]' },
      { id: 'entretien', title: 'Entretien', body: '[Consignes de lavage du fabricant.]' },
      { id: 'fabricant', title: 'Fabricant et responsable dans l\\u2019UE', body: 'Fabricant : [nom, adresse postale, e-mail du fabricant]. Responsable dans l\\u2019UE : Calinuage, [adresse postale], [e-mail]. Référence du modèle : [référence].' },
      { id: 'livraison', title: 'Broderie, livraison et retours', body: 'Délai : [broderie + acheminement, constatés sur commande test]. Article personnalisé : ni repris ni échangé (art. L221-28) ; un défaut de fabrication reste pris en charge.' }
    ];
    return {
      cartCount: s.cart, hasCart: s.cart > 0, bumpClass: '', openCart: () => {},
      isLapin: s.a === 0, isLion: s.a === 1, isPanda: s.a === 2, isOie: s.a === 3,
      perso: { court: a.court, titre: a.titre, prenomDoudou: a.doudou, trait: a.trait, coloris: c[0], fill: c[1], bg: (c[0].indexOf('Bleu') === 0 ? '#F4EEE4' : '#EAF3FA'), apercu: nom || 'Son prénom', police: P[s.p].css, casse: P[s.p].casse, fil: F[s.f][1], filNom: F[s.f][0] },
      animaux: A.map((x, i) => ({ label: x.label, on: s.a === i, pick: () => this.setState({ a: i, c: 0 }) })),
      coloris: a.coloris.map((x, i) => ({ label: x[0], fill: x[1], on: s.c === i, ring: s.c === i ? '#273444' : 'transparent', pick: () => this.setState({ c: i }) })),
      polices: P.map((x, i) => ({ ...x, on: s.p === i, pick: () => this.setState({ p: i }) })),
      fils: F.map((x, i) => ({ label: x[0], c: x[1], on: s.f === i, ring: s.f === i ? '#273444' : 'transparent', pick: () => this.setState({ f: i }) })),
      nom: s.nom, setNom: (e) => this.setState({ nom: e.target.value }),
      bloque: !nom, btnBg: nom ? '#3D6A8E' : '#9AAFC2', btnCurseur: nom ? 'pointer' : 'not-allowed',
      btnTexte: nom ? 'Ajouter au panier · 29,90 €' : 'Écrivez son prénom pour continuer', btnCourt: nom ? 'Ajouter au panier' : 'Écrivez son prénom',
      ajouter: () => { if (!nom) return; this.setState({ cart: s.cart + 1, toast: a.doudou + ' brodé au prénom ' + nom + ', ajouté au panier' }); clearTimeout(this._t); this._t = setTimeout(() => this.setState({ toast: '' }), 2600); },
      toastOn: !!s.toast, toastText: s.toast,
      acc: ACC.map((x) => ({ ...x, open: s.open === x.id, sign: s.open === x.id ? '\\u2212' : '+', rows: s.open === x.id ? '1fr' : '0fr', toggle: () => this.setState({ open: s.open === x.id ? '' : x.id }) }))
    };
  }"""

# ------------------------------------------------------------------ liste Conseils
ARTICLES = [
    ("Bien choisir", "Comment choisir le premier doudou de bébé", IMG["a0"], "Doudou plat lapin sur une couverture tricotée", "/blogs/conseils/choisir-premier-doudou"),
    ("Sommeil", "Le doudou et l\\u2019endormissement, ce qui aide vraiment", IMG["a1"], "Ourson en peluche sur un oreiller bleu ciel", "/blogs/conseils/doudou-endormissement"),
    ("Entretien", "Laver un doudou sans l\\u2019abîmer", IMG["double"], "Deux doudous identiques", "/blogs/conseils/laver-un-doudou"),
    ("Cadeau", "Cadeau de naissance pour une filleule : nos idées tout douces", IMG["coffret"], "Coffret naissance ouvert", "/blogs/conseils/cadeau-naissance-filleule"),
    ("Cadeau", "Un cadeau de naissance original, qui sert vraiment", IMG["a2"], "Ourson devant une petite tente de jeu", "/blogs/conseils/cadeau-naissance-original"),
    ("Bien choisir", "Doudou plat ou peluche : lequel pour bébé ?", IMG["hero"], "Ourson dans un berceau blanc", "/blogs/conseils/doudou-plat-ou-peluche"),
]

BLOG = g.titre_page("Conseils de parents", "Nos conseils tout doux",
                    "Bien choisir, endormir, laver, offrir : des réponses simples, écrites pour les parents.") + """
<section class="wrap" style="padding-top: 28px; padding-bottom: 12px">
<nav class="chiprow" aria-label="Thèmes"><sc-for list="{{themes}}" as="t" hint-placeholder-count="5"><button class="chip" aria-pressed="{{t.on}}" onClick="{{t.pick}}">{{t.label}}</button></sc-for></nav>
</section>
<section class="wrap" style="padding-top: 20px; padding-bottom: 88px">
<div class="g3">
<sc-for list="{{articles}}" as="g" hint-placeholder-count="6">
<a href="GuideV2.dc.html" data-url="{{g.url}}" class="card lift reveal" style="background: #ffffff; border: 1px solid #E3DDD2; display: flex; flex-direction: column">
<div style="aspect-ratio: 16 / 10; overflow: hidden"><img class="photo" src="{{g.img}}" alt="{{g.alt}}" loading="lazy" width="400" height="250"></div>
<div style="padding: 20px 22px; display: flex; flex-direction: column; gap: 8px"><span style="font-size: 13px; font-weight: 800; color: #3D6A8E">{{g.tag}}</span><strong class="serif" style="font-size: 21px; font-weight: 600; line-height: 1.25">{{g.title}}</strong><span style="font-size: 13px; opacity: .7">[Date] · [Temps de lecture] min</span></div>
</a>
</sc-for>
</div>
</section>"""

BLOG_JS = "  constructor(props) { super(props); this.state = { th: 'Tous' }; }\n  renderVals() {\n    const s = this.state;\n    const ART = " + json.dumps([{"tag": t, "title": ti, "img": im, "alt": al, "url": u} for t, ti, im, al, u in ARTICLES], ensure_ascii=False).replace("\\\\u2019", "\\u2019") + """;
    const TH = ['Tous', 'Bien choisir', 'Sommeil', 'Entretien', 'Cadeau'];
    return {
      themes: TH.map((t) => ({ label: t, on: s.th === t, pick: () => this.setState({ th: t }) })),
      articles: ART.filter((a) => s.th === 'Tous' || a.tag === s.th)
    };
  }"""

# ------------------------------------------------------------------ résultats de recherche
RECH = """<section class="wrap" style="padding-top: 40px; padding-bottom: 16px; display: flex; flex-direction: column; gap: 18px">
<form role="search" action="#" style="display: flex; align-items: center; gap: 10px; background: #ffffff; border: 2px solid #E3DDD2; border-radius: 999px; padding: 0 18px; min-height: 56px; max-width: 640px"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#3D6A8E" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="7"></circle><path d="M20 20l-3.5-3.5"></path></svg><input type="search" name="q" aria-label="Rechercher" value="{{q}}" onInput="{{setQ}}" style="border: 0; outline: 0; font-family: inherit; font-size: 17px; flex: 1; background: transparent; color: #273444"></form>
<h1 class="serif h1 h1s" style="font-weight: 600">{{titre}}</h1>
<div class="chiprow" role="tablist"><sc-for list="{{onglets}}" as="o" hint-placeholder-count="2"><button class="chip" role="tab" aria-selected="{{o.on}}" aria-pressed="{{o.on}}" onClick="{{o.pick}}">{{o.label}}</button></sc-for></div>
</section>
<section class="wrap" style="padding-top: 12px; padding-bottom: 88px">
<sc-if value="{{montreProduits}}" hint-placeholder-val="{{ true }}"><div class="g4">
<sc-for list="{{produits}}" as="p" hint-placeholder-count="4">
<a href="{{p.href}}" style="display: flex; flex-direction: column; gap: 10px">
<span class="card lift" style="aspect-ratio: 4 / 5; background: {{p.bg}}; display: flex; align-items: center; justify-content: center">ILLUS</span>
<span style="display: flex; flex-direction: column"><strong style="font-size: 16px">{{p.name}}</strong><span style="font-weight: 800">{{p.prix}}</span></span>
</a>
</sc-for>
</div></sc-if>
<sc-if value="{{montreArticles}}" hint-placeholder-val="{{ false }}"><div style="display: flex; flex-direction: column; gap: 12px; max-width: 760px">
<sc-for list="{{articles}}" as="g" hint-placeholder-count="2"><a href="GuideV2.dc.html" data-url="{{g.url}}" class="card" style="background: #ffffff; border: 1px solid #E3DDD2; padding: 18px 22px; display: flex; flex-direction: column; gap: 4px"><span style="font-size: 13px; font-weight: 800; color: #3D6A8E">{{g.tag}}</span><strong class="serif" style="font-size: 20px; font-weight: 600">{{g.title}}</strong></a></sc-for>
</div></sc-if>
<sc-if value="{{vide}}" hint-placeholder-val="{{ false }}">
<div class="card" style="background: #ffffff; border: 1px solid #E3DDD2; padding: 40px; display: flex; flex-direction: column; gap: 16px; align-items: center; text-align: center">
<svg width="110" viewBox="0 0 180 120" aria-hidden="true"><path d="M30 104h118a24 24 0 0 0 2-47.9A38 38 0 0 0 82 40a30 30 0 0 0-52 16A24 24 0 0 0 30 104z" fill="#EAF3FA"></path><circle cx="74" cy="78" r="5" fill="#273444"></circle><circle cx="106" cy="78" r="5" fill="#273444"></circle></svg>
<strong class="serif" style="font-size: 26px; font-weight: 600">{{videTitre}}</strong>
<span>Essayez un autre mot, ou l'une de ces pistes :</span>
<div class="chiprow" style="justify-content: center"><sc-for list="{{pistes}}" as="x" hint-placeholder-count="4"><button class="chip" onClick="{{x.pick}}">{{x.label}}</button></sc-for></div>
<a class="btn" href="CollectionV2.dc.html" style="background: #3D6A8E; color: #ffffff">Voir tous les doudous</a>
</div>
</sc-if>
</section>"""

RECH_JS = """  constructor(props) { super(props); this.state = { q: 'lapin', tab: 0 }; }
  renderVals() {
    const s = this.state;
    PRODS_ICI
    const ART = ARTICLES_ICI;
    const norm = (x) => x.toLowerCase().normalize('NFD').replace(/[\\u0300-\\u036f]/g, '');
    const q = norm(s.q.trim());
    const prods = q ? PRODS.filter((p) => norm(p.name + ' ' + p.animal + ' ' + (p.type === 'perso' ? 'personnalise prenom brode' : '') + ' ' + (p.type === 'plat' ? 'doudou plat' : 'peluche')).includes(q)) : [];
    const arts = q ? ART.filter((a) => norm(a.title + ' ' + a.tag).includes(q)) : [];
    const vide = prods.length + arts.length === 0;
    const PISTES = ['Doudou lapin', 'Ours', 'Personnalisé', 'Coffret'];
    return {
      cartCount: 0, hasCart: false, bumpClass: '', openCart: () => {},
      q: s.q, setQ: (e) => this.setState({ q: e.target.value }),
      titre: s.q.trim() ? 'Résultats pour « ' + s.q.trim() + ' »' : 'Que cherchez-vous ?',
      onglets: [{ label: 'Doudous (' + prods.length + ')', on: s.tab === 0, pick: () => this.setState({ tab: 0 }) }, { label: 'Conseils (' + arts.length + ')', on: s.tab === 1, pick: () => this.setState({ tab: 1 }) }],
      produits: prods.map((p) => ({ ...p, prix: p.type === 'perso' ? '29,90 €' : '[PRIX] €', href: p.href || 'FicheV2.dc.html' })),
      articles: arts,
      montreProduits: !vide && s.tab === 0, montreArticles: !vide && s.tab === 1,
      vide, videTitre: 'Aucun résultat pour « ' + s.q.trim() + ' »',
      pistes: PISTES.map((x) => ({ label: x, pick: () => this.setState({ q: x, tab: 0 }) }))
    };
  }"""

# ------------------------------------------------------------------ mot de passe
MDP = """<section style="background: #EAF3FA; position: relative; overflow: hidden; min-height: 100vh; display: flex; align-items: center">
<svg class="cloud" style="position: absolute; top: 40px; left: 6%; opacity: .9" width="170" height="66" viewBox="0 0 180 70" aria-hidden="true"><path d="M30 66h118a22 22 0 0 0 2-43.9A34 34 0 0 0 86 10a26 26 0 0 0-46 14A21 21 0 0 0 30 66z" fill="#ffffff"></path></svg>
<div class="wrap hero" style="position: relative; padding-top: 56px; padding-bottom: 56px">
<div style="display: flex; flex-direction: column; gap: 18px">
<span style="display: flex; align-items: center; gap: 10px"><svg width="44" height="30" viewBox="0 0 44 30" aria-hidden="true"><path d="M11 28h22a9 9 0 0 0 1.5-17.9A11 11 0 0 0 13.6 8.4 8 8 0 0 0 11 28z" fill="#CFE3F2" stroke="#3D6A8E" stroke-width="2"></path></svg><span class="serif" style="font-size: 30px; font-weight: 600">Calinuage</span></span>
<h1 class="serif h1" style="font-weight: 600">Calinuage ouvre bientôt.</h1>
<p style="margin: 0; font-size: 19px; max-width: 520px">Des doudous tout doux, testés dès la naissance, avec leur preuve de sécurité écrite sur chaque fiche. Laissez votre e-mail : nous vous écrivons le jour de l'ouverture.</p>
<sc-if value="{{inscrit}}" hint-placeholder-val="{{ false }}"><div style="background: #ffffff; border-radius: 20px; padding: 18px 22px; font-weight: 800">Merci, à très vite.</div></sc-if>
<sc-if value="{{pasInscrit}}" hint-placeholder-val="{{ true }}">
<form action="#" style="display: flex; gap: 10px; flex-wrap: wrap; max-width: 520px">
<label for="mail" style="position: absolute; left: -9999px">Votre e-mail</label>
<input id="mail" type="email" autocomplete="email" placeholder="Votre e-mail" style="flex: 1 1 240px; font-family: inherit; font-size: 16px; padding: 0 18px; min-height: 54px; border-radius: 999px; border: 2px solid #ffffff; background: #ffffff">
<button class="btn" type="button" onClick="{{inscrire}}" style="background: #3D6A8E; color: #ffffff">Me prévenir</button>
</form>
<span style="font-size: 13px; opacity: .7">Un seul e-mail à l'ouverture. Désinscription en un clic.</span>
</sc-if>
<button onClick="{{voirMdp}}" style="align-self: flex-start; background: none; border: 0; font-family: inherit; font-size: 14px; font-weight: 800; color: #3D6A8E; text-decoration: underline; cursor: pointer; padding: 0">Vous êtes la boutique ? Entrer avec le mot de passe</button>
<sc-if value="{{mdpOuvert}}" hint-placeholder-val="{{ false }}"><form action="#" style="display: flex; gap: 10px; max-width: 420px"><label for="mdp" style="position: absolute; left: -9999px">Mot de passe</label><input id="mdp" type="password" placeholder="Mot de passe" style="flex: 1; font-family: inherit; font-size: 16px; padding: 0 18px; min-height: 48px; border-radius: 999px; border: 2px solid #E3DDD2"><button class="btn" type="button" style="background: #273444; color: #ffffff; min-height: 48px">Entrer</button></form></sc-if>
</div>
CASTELET_ICI
</div>
</section>"""

MDP_JS = """  constructor(props) { super(props); this.state = { ok: false, mdp: false }; }
  renderVals() {
    const s = this.state;
    return { inscrit: s.ok, pasInscrit: !s.ok, inscrire: () => this.setState({ ok: true }), mdpOuvert: s.mdp, voirMdp: () => this.setState({ mdp: !s.mdp }), img: { hero: '""" + IMG["hero"] + """' } };
  }"""
