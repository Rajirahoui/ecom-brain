"""Page de revue avant campagne (22/11) : les 8 créas + 16 hooks, dernière version (voix Lucie, musique -34 dB).
Vidéos = versions -tel (720x1280, ~1,8 Mb/s). Aucune lecture automatique : Raji appuie sur play.
Sortie : index.html + posters/*.jpg ; manifeste.txt = (as|chemin) pour la publication en artefact."""
import subprocess
from pathlib import Path
R = Path(__file__).parent; V = R.parent
HOOKS = {
 1: {2: "Et c'est bye bye la tablette !", 3: "C'est le cadeau de Noël rêvé !"},
 2: {2: "Votre enfant réclame la tablette dès qu'il rentre ? Regardez ça.", 3: "N'achetez pas ça… sauf si vous voulez vingt minutes de calme."},
 3: {1: "Je l'ai achetée pour Noël… et c'est moi qui ne la lâche plus !", 2: "Regarde ce qui se passe quand j'allume la lumière…"},
 4: {2: "J'ai enfin trouvé de quoi leur faire lâcher l'écran.", 3: "C'est le cadeau qu'ils vont adorer à Noël !"},
 5: {1: "J'avais juste besoin de dix minutes de calme au resto.", 3: "On a dit adieu à la tablette au resto et en voiture."},
 6: {2: "Les parents commencent à remplacer les écrans par ça.", 3: "Regarde ce que ça donne quand on l'allume."},
 7: {1: "Franchement, c'est pas trop cool, ça ?", 3: "C'est le cadeau de Noël que je garde pour moi !"},
 8: {1: "Je n'aurais jamais cru que mes enfants oublieraient l'iPad.", 2: "Ils attendent le soir avec impatience pour allumer leur ardoise."},
}
NOTE = {3: "Début (0-4 s) refait le 20/11 avec la femme de la créa 4.",
        7: "Accroche et 2e phrase refaites le 21/11 : « C'est magique pour les petits artistes ! Et pour les grands aussi ! »"}
def duree(p):
    return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',str(p)]).decode().strip())
def poster(src, nom):
    out = R / 'posters' / f'{nom}.jpg'
    subprocess.run(['ffmpeg','-y','-v','error','-ss','1','-i',str(src),'-frames:v','1','-vf','scale=360:-2','-q:v','4',str(out)], check=True)
    return out
cartes, manif = [], []
for n in range(1, 9):
    c = f'B00{n}'
    items = [(f'c{n}-complete', 'Version complète', V/f'{c}-ardoise/_travail/voix-lucie/apercu-{c}-voix-textes-musique-tel.mp4', NOTE.get(n, 'Accroche d’origine.'))]
    for k, t in HOOKS[n].items():
        items.append((f'c{n}-hook{k}', f'Hook {k}', V/f'{c}-ardoise/_travail/accroches-lucie/{c}-accroche-{k}-musique-tel.mp4', f'« {t} »'))
    figs = []
    for nom, titre, src, txt in items:
        assert src.exists(), src
        p = poster(src, nom); d = duree(src)
        manif += [f'v/{nom}.mp4|{src}', f'posters/{nom}.jpg|{p}']
        figs.append(f'<figure><div class="cadre"><span class="code">C{n} · {titre.split()[0] if titre.startswith("Hook") else "complète"}{" "+titre.split()[1] if titre.startswith("Hook") else ""}</span>'
                    f'<video src="v/{nom}.mp4" poster="posters/{nom}.jpg" controls playsinline preload="none"></video></div>'
                    f'<figcaption><b>{titre}</b> <span class="d">{d:.0f} s</span><p>{txt}</p></figcaption></figure>')
    cartes.append(f'<section id="crea-{n}"><h2>Créa {n} <small>{c}</small></h2><div class="ligne">{"".join(figs)}</div></section>')
nav = ''.join(f'<a href="#crea-{n}">Créa {n}</a>' for n in range(1, 9))
html = (R/'gabarit.html').read_text(encoding='utf-8').replace('{{NAV}}', nav).replace('{{CREAS}}', ''.join(cartes))
(R/'index.html').write_text(html, encoding='utf-8')
(R/'manifeste.txt').write_text('\n'.join(manif), encoding='utf-8')
print('ok', len(manif)//2, 'vidéos')
