#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Pilote ChatGPT en img2img par CDP, sans playwright.

  python3 _Scripts/chatgpt_img2img.py <ref_mise_en_scene> <ref_produit> <sortie.png>
      [--extra "<consigne en plus>"] [--port 9444] [--verrous verrous.txt] [--md5]
  (ancienne forme gardee : un 4e positionnel = --extra)

Ni playwright-core ni le playwright Python ne sont installes sur ce poste : on
parle CDP en stdlib, avec le client websocket de cdp_headless.py. Le navigateur
n'est PAS lance ici, on se connecte a celui qui tourne deja sur le port 9222,
profil dedie, session ChatGPT ouverte :

  nohup "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" \\
    --remote-debugging-port=9222 --user-data-dir="$HOME/.chrome-debug-claude" \\
    --no-first-run --no-default-browser-check "https://chatgpt.com/" &

Profil dedie obligatoire : Chrome 136 et plus refuse le port de debug sur le
profil par defaut, et piloter le profil de Raji ferait recuperer les images
qu'il genere de son cote.

Regle de la recette carrousel : UN PRODUIT = UN CHAT. Ouvrir un fil neuf entre
deux couleurs, sinon la couleur precedente contamine le contexte.

Selecteurs releves le 2026-08-30, a recapturer s'ils bougent :
  composer            #prompt-textarea, sinon div.ProseMirror[contenteditable]
  champ de fichiers   #upload-photos, sinon input[type=file][accept^="image"]
  generation en cours [data-testid="stop-button"]
"""
import argparse
import base64
import hashlib
import json
import os
import sys
import time
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from cdp_headless import WS  # noqa: E402

PORT = 9444 if os.environ.get("CORTEX_RELAIS_SORTIE") else 9222  # le relais ne touche jamais le Chrome 9222 de Raji

# Le 2026-09-25, ChatGPT a change son interface en pleine serie : le composer a
# perdu l'id `prompt-textarea` et le champ de fichiers l'id `upload-photos`, les
# nouveaux etant des identifiants generes (`_r_lr_`). On vise donc la classe et
# l'attribut `accept`, qui eux decrivent la fonction et pas la version de l'UI.
SEL_COMPOSER = ("document.querySelector('#prompt-textarea') "
                "|| document.querySelector('div.ProseMirror[contenteditable=\"true\"]')")
SEL_FICHIERS = ("document.querySelector('#upload-photos') "
                "|| [...document.querySelectorAll('input[type=file]')]"
                ".find(e => (e.accept || '').startsWith('image'))")
# Rythme reel constate : 3 a 12 minutes par image. 420 s coupait les rendus lents.
ATTENTE_MAX = 900

CONSIGNE = """Use ONLY the two images I just attached.
Image 1 = staging reference: reproduce its composition, camera angle, lighting, mood and background exactly.
Image 2 = the product: keep it EXACTLY identical, shape, proportions, material, finish. Do not redesign it.
{verrous}
Replace the product of image 1 by the product of image 2.
Remove any brand name, logo, watermark or text coming from either image.
No women in frame. A man may appear only as a model, never presented as a customer or reviewer.
Photorealistic, 4K, square 1:1.
{extra}"""


def consigne(extra="", verrous=""):
    """Texte envoye a ChatGPT. `verrous` (palette, matiere, typo propres a la niche) passe avant `extra`."""
    return CONSIGNE.format(verrous=verrous.strip(), extra=extra)


def onglet_chatgpt(port=PORT):
    try:
        tabs = json.load(urllib.request.urlopen(f"http://127.0.0.1:{port}/json/list", timeout=8))
    except Exception as exc:
        raise SystemExit(
            f"pas de Chrome en debug sur {port} ({exc}). Le lancer avec le profil dedie, "
            "voir l'en-tete de ce fichier.") from exc
    for t in tabs:
        if t["type"] == "page" and "chatgpt.com" in t.get("url", ""):
            return t
    raise SystemExit("aucun onglet chatgpt.com : ouvrir https://chatgpt.com/ dans le Chrome de debug")


class Chat:
    def __init__(self, port=PORT):
        self.port = port
        self.ws = WS(onglet_chatgpt(port)["webSocketDebuggerUrl"])
        self.id = 0
        # NI DOM.enable NI Runtime.enable : les commandes qu'on utilise marchent
        # sans (verifie le 2026-09-25), et les activer fait pousser par Chrome le
        # flot d'evenements de ChatGPT, qui saturait la connexion pendant les
        # minutes d'attente d'une generation.

    def cmd(self, method, **params):
        self.id += 1
        self.ws.send(json.dumps({"id": self.id, "method": method, "params": params}))
        while True:
            msg = json.loads(self.ws.recv())
            if msg.get("id") == self.id:
                if "error" in msg:
                    raise RuntimeError(f"{method} : {msg['error']}")
                return msg.get("result", {})

    def js(self, expr):
        r = self.cmd("Runtime.evaluate", expression=expr,
                     returnByValue=True, awaitPromise=True)
        return r.get("result", {}).get("value")

    def connecte(self):
        """Vrai si la session est ouverte : le composer n'existe que connecte."""
        return bool(self.js(f"!!({SEL_COMPOSER})"))

    def fil_neuf(self):
        """Repart d'un fil vide, et ne rend la main que quand il l'est vraiment.

        Un fil neuf par image, et pas seulement par produit : le 2026-09-12, une
        generation qu'on croyait perdue est arrivee tres en retard, dans le fil
        ouvert, et le script l'a prise pour la reponse a la requete SUIVANTE. Le
        visuel enregistre n'avait alors rien a voir avec ce qui etait demande.
        Dans un fil vide, tout rendu present est forcement le notre.

        Le 2026-09-27, `Page.navigate` vers la racine est parfois restee sur le
        fil precedent (l'application reecrit l'URL). On verifie donc l'URL
        obtenue, et a defaut on clique le lien « Nouveau chat ».
        """
        self.cmd("Page.enable")
        for essai in range(3):
            self.cmd("Page.navigate", url="https://chatgpt.com/")
            for _ in range(15):
                time.sleep(2)
                url = self.js("location.href") or ""
                if "/c/" not in url and self.connecte() and not self.compte_rendus():
                    return self.vider_composer()
            if essai == 0:
                continue
            # Repli : le bouton de l'interface, qui lui vide toujours le composer.
            self.js("""(() => {
              const b = [...document.querySelectorAll('a, button')].find(
                e => /nouveau chat|new chat/i.test(e.textContent || '')
                     || e.getAttribute('data-testid') === 'create-new-chat-button');
              if (b) b.click();
              return !!b;
            })()""")
            time.sleep(4)
            if not self.compte_rendus() and self.connecte():
                return self.vider_composer()
        raise SystemExit("le fil neuf ne se vide pas : page bloquee ou session perdue")

    def vider_composer(self):
        """Retire le brouillon que ChatGPT restaure dans un fil neuf : texte ET pieces jointes.

        Le 2026-10-21, apres une coupure avant envoi, le fil neuf a rouvert le brouillon de
        l'essai precedent avec ses images ; le nouvel essai a ajoute les siennes par-dessus (4 au
        lieu de 3, dont un televersement reste « en attente ») et le bouton d'envoi est reste grise.
        """
        for _ in range(10):
            n = self.js(f"""(() => {{
              const ed = {SEL_COMPOSER};
              const zone = ed && (ed.closest('form') || ed.parentElement.parentElement.parentElement);
              const croix = zone ? [...zone.querySelectorAll('button')].filter(b =>
                  /^(supprimer|remove)\\b/i.test(b.getAttribute('aria-label') || '')) : [];
              croix.forEach(b => b.click());
              if (ed && ed.innerText.trim()) {{ ed.focus(); document.execCommand('selectAll'); document.execCommand('delete'); }}
              return croix.length + (ed && ed.innerText.trim() ? 1 : 0);
            }})()""")
            if not n:
                return True
            time.sleep(1)
        raise SystemExit("le composer garde un brouillon (texte ou pieces jointes) : le vider a la main")

    def joindre(self, chemins):
        """Attache les fichiers au composer, et NE REND LA MAIN QUE SI c'est fait.

        Le 27/09, l'attachement a echoue en silence : la nouvelle interface pose
        trois `input[type=file]` et un seul est celui du composer. L'ancien code
        visait le premier `accept` d'images, ne voyait aucune vignette, attendait
        quatre secondes et rendait la main quand meme. Le prompt partait donc SANS
        ses references, et ChatGPT repondait en les reclamant, en texte : cote
        script, cela ressemble a une generation lente, pas a une erreur.

        On essaie donc chaque champ candidat, et on exige une vignette.
        """
        chemins = [str(Path(p).resolve()) for p in chemins]
        # 21/10 : le brouillon d'un essai precedent revient parfois quelques secondes apres le fil neuf.
        self.vider_composer()
        time.sleep(3)
        self.vider_composer()
        candidats = self.js("""(() => {
          const es = [...document.querySelectorAll('input[type=file]')];
          es.forEach((e, i) => { if (!e.id) e.id = 'ch-file-' + i; });
          return JSON.stringify(es.map(e => ({id: e.id, accept: e.accept || '', multiple: e.multiple})));
        })()""")
        candidats = json.loads(candidats or "[]")
        # 21/10 : le premier champ « image/* » n'accepte plus qu'UN fichier (multiple: false) ; avec
        # plusieurs references, on vise d'abord les champs qui acceptent plusieurs fichiers.
        cle = lambda c: (len(chemins) > 1 and not c["multiple"], "image" not in c["accept"])
        ordre = sorted(candidats, key=cle)
        if not ordre:
            raise SystemExit("aucun input[type=file] dans la page : selecteur a recapturer")
        for c in ordre:
            # Racine relue a chaque essai : un autre client CDP (ou un rendu
            # React qui remplace le document) invalide les nodeId deja servis,
            # et querySelector repond alors "Could not find node with given id".
            doc = self.cmd("DOM.getDocument")["root"]["nodeId"]
            noeud = self.cmd("DOM.querySelector", nodeId=doc,
                             selector=f"#{c['id']}")["nodeId"]
            if not noeud:
                continue
            self.cmd("DOM.setFileInputFiles", nodeId=noeud, files=chemins)
            time.sleep(3)
            if self.compte_puces() < len(chemins):
                self.vider_composer()  # champ absent du composer ou a fichier unique : on repart propre
                continue
            # Le champ a pris les fichiers. Le 21/10, avec 4 images, les vignettes ont mis plus de
            # 30 s : on attend la fin des televersements, JAMAIS un second champ (doublons, 9 pieces
            # jointes au lieu de 4, bouton d'envoi grise).
            for _ in range(90):
                if self.compte_puces() == len(chemins) and self.compte_jointes() >= len(chemins) \
                        and not self.js("!!document.querySelector('button[aria-label*=\"attente\"], button[aria-label*=\"pending\"]')"):
                    return
                time.sleep(2)
            raise SystemExit(f"{self.compte_puces()} piece(s) jointe(s) au lieu de {len(chemins)}, "
                             "ou televersement bloque : rien n'est envoye")
        raise SystemExit(
            f"les {len(chemins)} piece(s) jointe(s) ne sont jamais apparues. "
            "Champ de fichiers a recapturer.")

    def compte_puces(self):
        """Pieces jointes du composer, televersees ou non : une croix « Supprimer <fichier> » chacune."""
        return self.js(
            "[...document.querySelectorAll('form button')].filter(b => /^(supprimer|remove)\\b/i.test(b.getAttribute('aria-label') || '')).length"
        ) or 0

    def compte_jointes(self):
        """Vignettes de pieces jointes dans le composer.

        Le selecteur tient sur UNE ligne : un saut de ligne au milieu d'une
        chaine JavaScript est une erreur de syntaxe, `Runtime.evaluate` rend
        alors un `exceptionDetails` que `js()` ignore, donc None, donc zero. Le
        27/09, l'attachement marchait et le compteur disait qu'il n'avait pas eu
        lieu.

        L'interface rend chaque piece jointe en `form img` dont le `src` est une
        data-URL et l'`alt` le nom du fichier. L'input, lui, est remis a zero
        fichier des que React a consomme la selection : compter `files.length`
        rendrait toujours zero.
        """
        return self.js(
            "document.querySelectorAll('form img[src^=\"data:\"], form img[src^=\"blob:\"]').length"
        ) or 0

    def ecrire(self, texte):
        """Depose la consigne dans le composer, sur UNE seule ligne.

        `Input.insertText` s'arrete au premier saut de ligne dans ProseMirror :
        un prompt multi-ligne n'y depose que sa premiere phrase, et le reste est
        perdu en silence. On aplatit donc la consigne avant de l'ecrire, et on
        verifie la longueur posee au lieu de faire confiance a l'appel.
        """
        plat = " ".join(l.strip() for l in texte.splitlines() if l.strip())
        # ChatGPT restaure le brouillon du fil precedent : sans vidage, la consigne
        # se colle derriere et part en double.
        self.js(f"""(() => {{
          const p = {SEL_COMPOSER};
          p.focus();
          const s = window.getSelection(); const r = document.createRange();
          r.selectNodeContents(p); s.removeAllRanges(); s.addRange(r);
          document.execCommand('delete');
        }})()""")
        self.cmd("Input.insertText", text=plat)
        pose = self.js(f"({SEL_COMPOSER}).textContent.length") or 0
        if pose < len(plat) * 0.9:
            raise SystemExit(
                f"consigne tronquee : {pose} caracteres poses sur {len(plat)} attendus")
        return pose

    def envoyer(self, attendues=None):
        """Clique le bouton d'envoi, et verifie qu'un message utilisateur est parti.

        `attendues` : nombre de pieces jointes qui DOIVENT etre presentes au moment
        du clic. Le 14/10 a 8 h 38, le reseau a coupe pendant l'import : la vignette
        etait apparue (joindre avait rendu la main), puis l'import a echoue
        (« Impossible d'importer … »), la vignette a disparu, le bouton s'est active
        sur le texte seul et le prompt est parti SANS references. On recompte donc
        juste avant de cliquer, et on refuse toute erreur d'import affichee.

        La touche Entree ne declenche rien ici : le 2026-09-12, un envoi par
        `Input.dispatchKeyEvent` a laisse le fil vide, sans erreur, et le script a
        cru avoir un rendu alors qu'il relisait la vignette de la piece jointe.
        """
        avant = self.js("document.querySelectorAll('[data-message-author-role=\"user\"]').length") or 0
        # Le bouton n'apparait qu'une fois les pieces jointes MONTEES : tant que
        # l'upload tourne, il est absent ou desactive. Echouer au premier coup
        # d'oeil jetait une generation entiere (constate le 2026-09-25).
        clic = "introuvable"
        for _ in range(60):
            if attendues is not None:
                n = self.compte_jointes()
                erreur = self.js("document.body.innerText.includes(\"Impossible d'importer\")"
                                 " || /upload failed|failed to upload/i.test(document.body.innerText)")
                if erreur:
                    raise SystemExit("import d'une piece jointe en echec : rien n'est envoye")
                if n < attendues:
                    raise SystemExit(f"{n} piece(s) jointe(s) sur {attendues} au moment d'envoyer : "
                                     "rien n'est envoye")
            clic = self.js("""(() => {
              const b = document.querySelector('[data-testid="send-button"]')
                     || document.querySelector('#composer-submit-button')
                     || document.querySelector('button[aria-label*="Envoyer"], button[aria-label*="Send"]');
              if (!b) return 'introuvable';
              if (b.disabled) return 'desactive';
              b.click(); return 'clique';
            })()""")
            if clic == "clique":
                break
            time.sleep(3)
        if clic != "clique":
            raise SystemExit(f"bouton d'envoi {clic} au bout de 180 s")
        # Deux signaux, parce que le premier a disparu : l'interface du 25/09 ne
        # pose plus `data-message-author-role`, et le controle repondait « jamais
        # parti » sur une demande bel et bien envoyee, en cours de generation. Le
        # composer qui se vide, lui, ne depend d'aucune version de l'UI.
        for _ in range(30):
            time.sleep(1)
            apres = self.js("document.querySelectorAll('[data-message-author-role=\"user\"]').length") or 0
            if apres > avant:
                return apres
            reste = self.js(f"(({SEL_COMPOSER}) || {{}}).textContent?.length") or 0
            if reste < 20:
                return apres
        raise SystemExit("le message n'est jamais parti : le composer ne s'est pas vide")

    # Un rendu se reconnait a son ALT, jamais a sa taille. Il porte
    # « Image générée : … » (« Generated image » en anglais), la ou une piece
    # jointe porte son nom de fichier.
    #
    # Le filtrer sur naturalWidth >= 512 est un piege paye deux fois : tant que
    # la fenetre est en arriere-plan, le navigateur ne DECODE pas l'image, donc
    # naturalWidth vaut 0 sur un rendu bel et bien present. On croit alors que la
    # generation a echoue alors qu'elle a reussi. La taille ne se lit qu'APRES un
    # decode() force.
    JS_RENDUS = """[...document.querySelectorAll('img')].filter(i =>
        /^\\s*(image g[ée]n[ée]r[ée]e|generated image)/i.test(i.alt || ''))"""

    def compte_rendus(self):
        return self.js(f"({self.JS_RENDUS}).length") or 0

    def attendre(self, avant=0):
        """Attend qu'une image de rendu DE PLUS apparaisse.

        Guetter la disparition de [data-testid="stop-button"] ne marche pas : le
        bouton n'est pas encore la dans les premieres secondes, donc la condition
        est vraie tout de suite et on repart avec la vignette de la piece jointe.
        """
        debut = time.time()
        while time.time() - debut < ATTENTE_MAX:
            # Une connexion courte par sondage, jamais l'attente sur la connexion
            # d'envoi (voir la memoire websocket CDP). Et on la FERME : sans close, des centaines de sockets restaient
            # ouvertes et la suivante restait pendue a la poignee de main.
            sonde = Chat(self.port)
            try:
                n = sonde.compte_rendus()
            finally:
                sonde.ws.s.close()
            if n > avant:
                time.sleep(3)
                return True
            time.sleep(10)
        raise SystemExit(
            f"aucun rendu neuf au bout de {ATTENTE_MAX} s. Generation refusee, ou quota "
            "journalier atteint : il arrive comme un message texte ordinaire, pas comme "
            "une erreur.")

    def dernier_rendu(self, sortie):
        """Ecrit la derniere grande image du fil. Rend son cote en pixels.

        Le quota journalier d'images n'arrive pas comme une erreur mais comme un
        message texte : dans ce cas il n'y a tout simplement pas d'image neuve,
        et on le dit clairement plutot que d'ecrire un fichier vide.
        """
        data = self.js("""
          (async () => {
            const imgs = %s;
            if (!imgs.length) return null;
            const im = imgs[imgs.length - 1];
            // Fenetre en arriere-plan : l'image est dans le DOM mais pas decodee,
            // naturalWidth vaut 0 et le canvas sortirait vide. On force le
            // chargement avant de lire quoi que ce soit.
            im.loading = 'eager';
            im.scrollIntoView({block: 'center'});
            try { await im.decode(); } catch (e) {}
            for (let i = 0; i < 60 && !im.naturalWidth; i++) {
              await new Promise(r => setTimeout(r, 500));
            }
            if (!im.naturalWidth) return JSON.stringify({w: 0, h: 0, alt: im.alt, n: 0});
            // Le PNG (~2 Mo, ~2,5 Mo en base64) ne passe pas en un seul message :
            // le 12/10 la connexion tombait sur ce retour. On le garde dans la
            // page et on le tire par tranches.
            const b = await (await fetch(im.src)).blob();
            const r = new FileReader();
            const d = await new Promise(ok => { r.onload = () => ok(r.result); r.readAsDataURL(b); });
            window.__rendu = d.split(',')[1];
            return JSON.stringify({w: im.naturalWidth, h: im.naturalHeight,
                                   alt: (im.alt||'').slice(0, 60), n: window.__rendu.length});
          })()
        """ % self.JS_RENDUS)
        if not data:
            raise SystemExit(
                "aucune image assez grande dans le fil. Soit la generation a ete refusee, "
                "soit le quota journalier est atteint : il arrive comme un message texte "
                "ordinaire, pas comme une erreur.")
        d = json.loads(data)
        if not d.get("n"):
            raise SystemExit(
                f"rendu present ({d.get('alt')!r}) mais jamais decode : la fenetre est "
                "peut-etre reduite ou masquee. La garder visible.")
        tranches = [self.js(f"window.__rendu.slice({i}, {i + 400000})")
                    for i in range(0, d["n"], 400000)]
        Path(sortie).write_bytes(base64.b64decode("".join(tranches)))
        return d["w"], d["h"], d["alt"]


def parse_args(argv):
    ap = argparse.ArgumentParser(description="ChatGPT img2img par CDP")
    ap.add_argument("ref_scene")
    ap.add_argument("ref_produit")
    ap.add_argument("sortie")
    ap.add_argument("extra_pos", nargs="?", default=None, help="ancienne forme : consigne en plus")
    ap.add_argument("--extra", default=None)
    ap.add_argument("--port", type=int, default=PORT)
    ap.add_argument("--verrous", default=None, help="fichier texte ajoute a la consigne")
    ap.add_argument("--md5", action="store_true")
    a = ap.parse_args(argv)
    a.extra = a.extra if a.extra is not None else (a.extra_pos or "")
    return a


def main():
    a = parse_args(sys.argv[1:])
    ref_scene, ref_produit, sortie, extra = a.ref_scene, a.ref_produit, a.sortie, a.extra
    verrous = Path(a.verrous).read_text(encoding="utf-8") if a.verrous else ""
    for p in (ref_scene, ref_produit):
        if not Path(p).exists():
            raise SystemExit(f"reference absente : {p}")
    chat = Chat(a.port)
    if not chat.connecte():
        raise SystemExit("session ChatGPT fermee sur le profil de debug : se connecter a la main")
    chat.fil_neuf()
    # Un fil neuf n'a aucun rendu. Le compter ici lisait parfois encore la page
    # du fil precedent (navigation pas finie) : avant valait 1, le rendu neuf
    # faisait 1 aussi, et l'attente tournait 30 min sur une image deja faite.
    avant = 0
    chat.joindre([ref_scene, ref_produit])
    chat.ecrire(consigne(extra, verrous))
    chat.envoyer()
    chat.attendre(avant)
    # Connexion neuve pour telecharger : le 12/10, la longue attente avait
    # use la premiere, et le toDataURL est mort en ConnectionResetError avec
    # l'image deja generee dans le fil.
    chat = Chat(a.port)
    w, h, alt = chat.dernier_rendu(sortie)
    print(f"{sortie}  {w}x{h}  alt={alt!r}")
    if a.md5:
        print(hashlib.md5(Path(sortie).read_bytes()).hexdigest())


if __name__ == "__main__":
    main()
