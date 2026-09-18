from pathlib import Path
import base64, html, json

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent
ASSETS = ROOT / "Niches/arbre-a-chat/assets/sections"

def data_img(name):
    p = ASSETS / name
    mime = "image/webp" if p.suffix.lower() == ".webp" else "image/png"
    return f"data:{mime};base64," + base64.b64encode(p.read_bytes()).decode()

CSS = r'''*{box-sizing:border-box}body{margin:0;background:#d8d3ca;color:#2B1F14;font-family:"Figtree",Arial,sans-serif}.page{width:794px;height:1123px;background:#FDFBF7;position:relative;padding:46px 66px;overflow:hidden;margin:20px auto;page-break-after:always}header{font-family:"Young Serif",Georgia,serif;font-size:24px;letter-spacing:2px;display:flex;justify-content:space-between;align-items:center;border-bottom:1px solid #D8C8B0;padding-bottom:19px;margin-bottom:36px}header span{font-family:"Figtree",Arial,sans-serif;font-size:11px;letter-spacing:1.6px}footer{position:absolute;bottom:31px;left:66px;right:66px;display:flex;justify-content:space-between;border-top:1px solid #D8C8B0;padding-top:16px;font-size:11px;letter-spacing:1.4px}.eyebrow{font-size:13px;letter-spacing:2px;font-weight:700;color:var(--accent)}h1,h2{font-family:"Young Serif",Georgia,serif;font-weight:400;letter-spacing:-1.7px;line-height:1.06;margin:20px 0 20px}h1{font-size:70px}h2{font-size:57px}.subtitle{font-size:25px;line-height:1.35}.cover-photo{position:absolute;left:66px;top:430px;width:662px;height:520px;object-fit:cover;border-radius:170px 170px 12px 12px}.cover-bottom{position:absolute;left:66px;top:978px;font-size:20px}.hero{width:100%;height:390px;object-fit:cover;border-radius:18px;margin:18px 0 26px}.split{display:grid;grid-template-columns:1.08fr .92fr;gap:24px;align-items:start;margin-top:20px}.split .hero{height:470px;margin:0}.bodycopy{font-size:23px;line-height:1.42;margin:8px 0}.card{background:#EDE4D3;padding:20px 23px;border-radius:14px;margin-top:18px}.card b,.avoid b{font-size:16px}.card p,.avoid p{font-size:19px;line-height:1.35;margin:7px 0}.avoid{border-left:3px solid var(--accent);padding:2px 0 2px 18px;margin-top:20px}.avoid b{color:var(--accent)}.checks{margin-top:25px}.checks p{font-size:22px;line-height:1.35;margin:15px 0;padding:0 0 15px;border-bottom:1px solid #D8C8B0}.num{font-family:"Young Serif",Georgia,serif;color:var(--accent);font-size:42px;line-height:1}.dayline{display:flex;align-items:center;justify-content:space-between}.progress{display:flex;gap:6px}.progress i{height:5px;width:30px;background:#E2D7C3;border-radius:3px}.progress .on{background:var(--accent)}.memo{margin-top:30px}.memo p{display:flex;gap:18px;align-items:flex-start;font-size:22px;line-height:1.35;padding:17px 0;border-bottom:1px solid #D8C8B0}.memo span{font-family:Georgia,serif;color:var(--accent);font-size:29px}.troubles{margin-top:22px}.troubles>div{padding:19px 0;border-bottom:1px solid #D8C8B0}.troubles b{font-family:"Young Serif",Georgia,serif;font-weight:400;font-size:25px}.troubles p{font-size:19px;line-height:1.35;margin:7px 0}.end{background:#2B1F14;color:#FDFBF7}.end header,.end footer{border-color:#796550}.end .eyebrow{color:#E2AE8D}.end h2{font-size:64px;line-height:1.12}.end .subtitle{font-size:22px}.contact{display:block;color:#FDFBF7;font-size:29px;text-decoration:none;margin:28px 0 12px}.site{color:#E7C8B2;font-size:19px}.sources{margin-top:48px;border-top:1px solid #796550;padding-top:24px}.sources b{font-size:12px;letter-spacing:1.8px;color:#E2AE8D}.sources a{display:block;color:#EDE4D3;font-size:16px;line-height:1.3;margin:13px 0}.sources p{font-size:14px;color:#C9B99F;line-height:1.4;margin-top:20px}.signature{font-family:Georgia,serif;font-size:22px;color:#E7C8B2;margin-top:31px}@page{size:794px 1123px;margin:0}@media print{body{background:none}.page{margin:0}}'''

BOOKS = [
  {
    "slug":"arbres-muraux", "name":"CHATELIERS — Votre mur, son parcours", "footer":"VOTRE MUR, SON PARCOURS", "accent":"#A8512C",
    "cover":"ch-m1-trajet.webp", "eyebrow":"INSTALLER SANS IMPROVISER", "title":"Votre mur,<br>son parcours", "sub":"Le guide court pour créer un trajet<br>sûr, lisible et agréable.", "cover_note":"Un bon parcours se prépare avant le premier trou.",
    "intro_title":"Avant<br>de percer.", "intro_img":"ch-m1-avant-de-percer.webp",
    "intro_checks":["Lisez la notice du modèle et identifiez la nature du mur.","Utilisez uniquement des fixations adaptées au support et à la charge.","En cas de doute sur le mur ou le montage, faites intervenir un professionnel."],
    "steps":[
      ("Dessinez<br>le trajet.","ch-m1-trajet.webp","Partez d’un accès bas et prévoyez une montée puis une descente faciles. Le chat doit voir où poser ses quatre pattes.","Mesurez les écarts avec le produit réel avant de marquer le mur.","Créer un cul-de-sac en hauteur."),
      ("Posez à blanc,<br>puis marquez.","ch-m2-elements.webp","Présentez chaque élément au mur, dans l’ordre du trajet. Vérifiez l’alignement, les distances et l’espace autour.","Une photo du montage à blanc aide à garder le bon ordre.","Percer avant d’avoir validé tout le parcours."),
      ("Fixez selon<br>la notice.","ch-m3-fixation.webp","Respectez tous les points de fixation, le sens de montage et les limites indiquées. Serrez régulièrement, sans forcer.","Contrôlez chaque élément avant de passer au suivant.","Remplacer une fixation au hasard."),
      ("Testez sans<br>le chat.","ch-m3-ou-le-poser.webp","Vérifiez la stabilité de chaque module et l’absence de jeu. Gardez la zone inaccessible au chat tant que le parcours n’est pas terminé.","Refaites un contrôle complet après le montage.","Laisser le chat tester pendant l’installation."),
      ("Rendez les appuis<br>lisibles.","ch-m3-matieres.webp","Gardez les surfaces propres, sèches et dégagées. Aucun câble, objet fragile ou meuble instable ne doit gêner la trajectoire.","La première plateforme doit être simple à atteindre.","Ajouter des tissus qui peuvent glisser."),
      ("Laissez-le<br>choisir.","ch-m1-matieres.webp","Montrez l’accès avec un jeu ou une petite récompense, puis reculez. Une exploration volontaire est plus durable.","Récompensez un premier pas, même s’il ne va pas au sommet.","Le porter ou le retenir sur une plateforme.")],
    "troubles":[("Il saute une plateforme.","Réduisez l’écart ou changez l’angle selon la notice du produit."),("Un élément bouge.","Bloquez l’accès et reprenez la fixation avant toute nouvelle utilisation."),("Deux chats se croisent mal.","Ajoutez une autre voie de sortie ou séparez les zones de repos."), ("Il hésite soudainement.","Vérifiez le parcours; si le changement persiste, parlez-en au vétérinaire.")],
    "sources":[("International Cat Care · Adapter la maison","https://icatcare.org/resources/cat-carer-guide-changes-to-the-home-environment.pdf"),("FelineVMA · Encourager sans punir","https://catvets.com/resource/training-techniques-for-addressing-undesirable-behaviors/")],
    "signature":"Une installation sûre laisse le chat décider."
  },
  {
    "slug":"griffoirs", "name":"CHATELIERS — Du canapé au sisal", "footer":"DU CANAPÉ AU SISAL", "accent":"#A8512C",
    "cover":"ch-g1-ou-le-poser.webp", "eyebrow":"PLACER · OBSERVER · AJUSTER", "title":"Du canapé<br>au sisal", "sub":"Le guide court pour orienter ses griffes<br>vers le bon support.", "cover_note":"Le bon griffoir commence au bon endroit.",
    "intro_title":"Avant<br>de le placer.", "intro_img":"ch-g1-cotes.webp",
    "intro_checks":["Choisissez un support stable qui permet un étirement confortable.","Observez s’il griffe debout, à plat ou sur un angle.","Placez le griffoir près de la zone déjà utilisée."],
    "steps":[
      ("Partez de<br>son habitude.","ch-g3-ou-ca-se-pose.webp","Posez le griffoir à côté du meuble ou du passage qu’il marque déjà. L’emplacement compte autant que la matière.","Près du couchage, il peut aussi servir au réveil.","Le cacher dans un coin peu fréquenté."),
      ("Choisissez<br>le bon angle.","ch-g5-deux-planches.webp","S’il s’étire vers le haut, proposez du vertical. S’il griffe le tapis, essayez un support horizontal ou incliné.","Deux orientations permettent de comparer sans deviner.","Insister avec un format qu’il ignore."),
      ("Vérifiez<br>la stabilité.","ch-g1-base.webp","Le support ne doit pas basculer, glisser ou vibrer. Fixez-le ou stabilisez-le selon la notice du produit.","Un appui fiable encourage le chat à revenir.","Laisser un griffoir mobile près d’un escalier."),
      ("Rendez-le<br>intéressant.","ch-g3-objet.webp","Jouez quelques secondes autour du support ou récompensez un usage spontané. Laissez toujours le chat repartir.","Une récompense immédiate suffit.","Prendre ses pattes pour griffer à sa place."),
      ("Protégez<br>la transition.","ch-g4-boucle.webp","Gardez le nouveau griffoir près de l’ancienne cible. Protégez temporairement le meuble sans effrayer le chat.","Déplacez le support par petites étapes une fois adopté.","Punir : griffer est un besoin normal."),
      ("Entretenez<br>son repère.","ch-g5-matiere.webp","Retirez les éléments détachés et contrôlez régulièrement la fixation. Remplacez le support quand il devient instable ou dangereux.","Un griffoir usé peut rester attractif tant qu’il reste sûr.","Le jeter dès les premières marques d’usage."),
    ],
    "troubles":[("Il retourne au canapé.","Rapprochez encore le griffoir et testez une autre orientation."),("Il le renifle sans griffer.","Laissez du temps et récompensez les contacts volontaires."),("Le support bouge.","Stabilisez-le avant de le proposer de nouveau."),("Plusieurs chats l’utilisent.","Répartissez plusieurs griffoirs dans les zones de vie.")],
    "sources":[("Cats Protection · Comprendre le griffage","https://www.cats.org.uk/help-and-advice/cat-behaviour/scratching"),("FelineVMA · Encourager sans punir","https://catvets.com/resource/training-techniques-for-addressing-undesirable-behaviors/")],
    "signature":"Ses griffes parlent. L’emplacement répond."
  },
  {
    "slug":"accessoires", "name":"CHATELIERS — Jouer juste", "footer":"JOUER JUSTE", "accent":"#A8512C",
    "cover":"ch-b1-reaction.webp", "eyebrow":"PEU · SOUVENT · À SON RYTHME", "title":"Jouer<br>juste", "sub":"Le guide court pour proposer ses accessoires<br>avec plaisir et prudence.", "cover_note":"Quelques minutes bien choisies valent mieux qu’un long jeu forcé.",
    "intro_title":"Avant<br>le premier jeu.", "intro_img":"ch-b1-sachet.webp",
    "intro_checks":["Lisez l’étiquette et vérifiez que l’accessoire est intact.","Rangez ficelles, rubans et petites pièces hors de portée après le jeu.","Adaptez la séance à l’âge, la mobilité et l’envie du chat."],
    "steps":[
      ("Présentez-le<br>sans insister.","ch-b1-premier-jour.webp","Posez l’accessoire à proximité et laissez votre chat renifler. Certains réagissent tout de suite, d’autres plus tard ou pas du tout.","L’indifférence à l’herbe à chat peut être normale.","Frotter le produit sur son museau."),
      ("Faites bouger<br>comme une proie.","ch-b1-reaction.webp","Alternez petits déplacements, pauses et cachettes. Laissez-le attraper l’objet pour terminer la séquence.","Arrêtez quand il détourne le regard ou s’éloigne.","Agiter sans pause jusqu’à l’excitation."),
      ("Gardez les fils<br>sous surveillance.","ch-bs-deux-points.webp","Les jouets avec cordon ou ruban s’utilisent avec vous. Rangez-les dès que la séance se termine.","Inspectez les coutures et attaches avant chaque usage.","Laisser un jouet à ficelle en libre-service."),
      ("Dosez<br>la nouveauté.","ch-b1-sachet.webp","Proposez une petite quantité d’herbe à chat en suivant l’étiquette. Attendez sa réaction avant d’en ajouter.","Aérez et rangez le sachet fermé après usage.","Multiplier les odeurs nouvelles en même temps."),
      ("Faites tourner<br>les jouets.","ch-bc-contenu.webp","Gardez quelques accessoires disponibles et changez-les régulièrement. Un objet rangé quelques jours peut redevenir intéressant.","Conservez un favori comme repère familier.","Tout laisser au sol en permanence."),
      ("Contrôlez<br>l’usure.","ch-bd-usure.webp","Retirez l’accessoire si une pièce se détache, si un bord devient coupant ou si le rembourrage apparaît.","Nettoyez seulement selon les indications du produit.","Réparer avec une colle ou un ruban accessible au chat."),
    ],
    "troubles":[("Il ne réagit pas.","Essayez plus tard ou choisissez une autre forme de jeu; ne forcez pas."),("Il s’excite trop.","Immobilisez le jouet, créez une pause puis terminez calmement."),("Il mâchouille longtemps.","Surveillez l’objet et retirez-le dès qu’il s’abîme."),("Il joue moins soudainement.","Si le changement persiste ou s’accompagne d’autres signes, consultez le vétérinaire.")],
    "sources":[("Cats Protection · Le jeu chez le chat","https://www.cats.org.uk/help-and-advice/cat-behaviour/cats-and-play"),("VCA · Sécurité des jouets","https://vcahospitals.com/pediatric/kitten/prep-supplies/dos-and-donts-of-kitten-toys")],
    "signature":"Le meilleur jeu finit avec un chat encore serein."
  },
  {
    "slug":"pieces-de-rechange", "name":"CHATELIERS — L’arbre dure", "footer":"L’ARBRE DURE", "accent":"#A8512C",
    "cover":"ch-p1-usure.webp", "eyebrow":"IDENTIFIER · REMPLACER · CONTRÔLER", "title":"L’arbre<br>dure", "sub":"Le guide court pour remplacer une pièce<br>et retrouver un appui sûr.", "cover_note":"Une pièce adaptée prolonge l’usage en toute simplicité.",
    "intro_title":"Avant<br>de démonter.", "intro_img":"ch-p1-compatibilite.webp",
    "intro_checks":["Bloquez l’accès du chat à l’arbre pendant l’intervention.","Vérifiez le modèle, les dimensions et la compatibilité annoncée.","Photographiez l’assemblage et suivez la notice du produit."],
    "steps":[
      ("Repérez<br>la vraie usure.","ch-p1-usure.webp","Contrôlez le sisal, les poteaux, les vis et les plateaux. Une pièce qui bouge, se fend ou expose un élément dur doit être traitée.","Notez l’emplacement exact de la pièce avant de commander.","Continuer l’usage si la stabilité est touchée."),
      ("Confirmez<br>la compatibilité.","ch-p1-compatibilite.webp","Comparez le modèle, le diamètre, la longueur et le type de fixation indiqués. En cas de doute, envoyez une photo au service client.","Gardez la référence de commande à portée de main.","Choisir uniquement selon la couleur."),
      ("Préparez<br>le remplacement.","ch-p1-contenu.webp","Dégagez l’espace, rassemblez les outils prévus par la notice et triez les pièces dans l’ordre du démontage.","Travaillez sur un sol stable, sans le chat dans la zone.","Mélanger les anciennes et nouvelles fixations."),
      ("Remplacez<br>sans forcer.","ch-p1-contenu-jute.webp","Montez la pièce dans le bon sens et engagez chaque fixation progressivement. Arrêtez si les filetages ou les perçages ne coïncident pas.","Reprenez l’alignement avant de serrer complètement.","Modifier ou percer une pièce non prévue pour cela."),
      ("Testez<br>à vide.","ch-p1-contenu-brun.webp","Contrôlez l’aplomb, tous les serrages et la stabilité générale. L’arbre ne doit ni pivoter ni osciller.","Refaites un contrôle après les premières utilisations.","Faire monter le chat pour tester la solidité."),
      ("Gardez un œil<br>sur l’ensemble.","ch-p1-contenu-vert.webp","Intégrez un contrôle rapide au nettoyage : base, poteaux, plateaux et fixations. Agissez avant qu’une petite usure devienne un problème.","Conservez la notice et la référence de la pièce.","Attendre une rupture visible pour intervenir."),
    ],
    "troubles":[("La pièce ne s’aligne pas.","Ne forcez pas; vérifiez le sens et la référence commandée."),("L’arbre reste instable.","Bloquez l’accès et reprenez l’ensemble des serrages ou contactez le service client."),("Une fixation est abîmée.","Remplacez-la par la référence adaptée indiquée pour le modèle."),("Vous ne connaissez pas le modèle.","Envoyez une photo complète, une photo de la pièce et vos dimensions.")],
    "sources":[("International Cat Care · Adapter la maison","https://icatcare.org/resources/cat-carer-guide-changes-to-the-home-environment.pdf")],
    "signature":"Entretenir tôt, c’est garder son repère familier."
  }
]

def make_book(cfg):
    pages=[]
    total=10
    def page(label, body, cls=""):
        n=len(pages)+1
        pages.append(f'<section class="page {cls}" style="--accent:{cfg["accent"]}" data-document-role="page" data-label="{html.escape(label)}"><header>CHATELIERS<span>LE GUIDE DU SALON</span></header>{body}<footer><span>{cfg["footer"]}</span><span>{n:02d} / {total:02d}</span></footer></section>')
    page(cfg["name"], f'<div class="eyebrow">{cfg["eyebrow"]}</div><h1>{cfg["title"]}</h1><p class="subtitle">{cfg["sub"]}</p><img class="cover-photo" src="{data_img(cfg["cover"])}"><div class="cover-bottom">{cfg["cover_note"]}</div>', "cover")
    checks=''.join(f'<p>□ {x}</p>' for x in cfg["intro_checks"])
    page("Avant de commencer", f'<div class="eyebrow">ON COMMENCE ICI</div><h2>{cfg["intro_title"]}</h2><div class="split"><img class="hero" src="{data_img(cfg["intro_img"])}"><div class="checks">{checks}</div></div>')
    for i,(title,img,body,repere,avoid) in enumerate(cfg["steps"],1):
        dots=''.join(f'<i class="{"on" if j<=i else ""}"></i>' for j in range(1,7))
        page(f"Étape {i} — {title.replace('<br>',' ')}", f'<div class="dayline"><span class="eyebrow">ÉTAPE {i:02d}</span><div class="progress">{dots}</div></div><h2>{title}</h2><img class="hero" src="{data_img(img)}"><p class="bodycopy">{body}</p><div class="card"><b>Le repère utile</b><p>{repere}</p></div><div class="avoid"><b>À éviter</b><p>{avoid}</p></div>')
    trouble=''.join(f'<div><b>{a}</b><p>{b}</p></div>' for a,b in cfg["troubles"])
    page("Le dépannage express", f'<div class="eyebrow">LE DÉPANNAGE EXPRESS</div><h2>Un doute ?<br>Vérifiez ceci.</h2><div class="troubles">{trouble}</div>')
    links=''.join(f'<a href="{u}">{t} ↗</a>' for t,u in cfg["sources"])
    page("Besoin d’un coup de patte ?", f'<div class="eyebrow">ON RESTE À VOS CÔTÉS</div><h2>Un doute ?<br>Écrivez-nous.</h2><p class="subtitle">Joignez le modèle, votre numéro de commande<br>et une photo claire de la situation.</p><a class="contact" href="mailto:contact@chateliers.com">contact@chateliers.com</a><a class="site" href="https://chateliers.com/pages/contact">Contacter CHATELIERS →</a><div class="sources"><b>POUR ALLER PLUS LOIN</b>{links}<p>Conseils généraux. La notice et les indications du produit restent la référence pour le montage, l’usage et l’entretien.</p></div><div class="signature">{cfg["signature"]}</div>', "end")
    assert len(pages)==total
    doc='<!doctype html><html lang="fr"><head><meta charset="UTF-8"><title>'+html.escape(cfg["name"])+f'</title><link href="https://fonts.googleapis.com/css2?family=Figtree:wght@400;600;700&family=Young+Serif&display=swap" rel="stylesheet"><style>{CSS}</style></head><body>'+''.join(pages)+'</body></html>'
    dest=OUT/f'chateliers-{cfg["slug"]}.html'
    dest.write_text(doc)
    return {"collection":cfg["slug"],"path":str(dest),"pages":len(pages),"bytes":len(doc.encode())}

results=[make_book(b) for b in BOOKS]
(OUT/"manifest.json").write_text(json.dumps(results,ensure_ascii=False,indent=2))
print(json.dumps(results,ensure_ascii=False))
