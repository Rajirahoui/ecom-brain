#!/usr/bin/env python3
"""skool_tokens.py — rafraichit les tokens Mux de La Meute.

Les tokens de raw/skool-la-meute/_tokens.json meurent ~24 h apres signature.
Un run qui depasse la fenetre echoue leçon par leçon en `ERROR: [generic] ...m3u8`.

Trois commandes :
  check              etat des tokens des leçons encore a faire (expire quand ?)
  prepare            ecrit le JS a coller dans la console du navigateur (session Skool)
  merge <fichier>    fusionne la sortie du JS dans _tokens.json

Cycle complet :
  1. python3 _Scripts/skool_tokens.py check          # faut-il rafraichir ?
  2. python3 _Scripts/skool_tokens.py prepare        # -> /tmp/skool_harvest.js
  3. coller le JS dans la console sur www.skool.com/la-meute/classroom (connecte)
     puis copier le JSON rendu dans un fichier
  4. python3 _Scripts/skool_tokens.py merge /tmp/sortie.json
  5. bash _Scripts/skool_run_all.sh

Le JS tape la data route Next `/_next/data/<buildId>/la-meute/classroom/<course>.json?md=<lessonId>`,
qui porte `playbackId` + `playbackToken` pour la seule leçon demandee — d'ou une requete
par leçon, par lots de 5.
"""

import base64
import importlib.util
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

BRAIN = Path(__file__).resolve().parent.parent
SRC = BRAIN / "raw" / "skool-la-meute"
INVENTAIRE = SRC / "_inventaire.json"
TOKENS = SRC / "_tokens.json"
JS_OUT = Path("/tmp/skool_harvest.js")


def _pipeline():
    """On reutilise les regles du pipeline (exclusions, slug, deja_fait) au lieu de les recopier."""
    spec = importlib.util.spec_from_file_location("sp", BRAIN / "_Scripts" / "skool_pipeline.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def a_faire():
    m = _pipeline()
    inv = json.loads(INVENTAIRE.read_text())
    retenues = [l for l in inv["lecons"] if l["retenu"] and not m.est_exclu(l["cours"])]
    return retenues, [l for l in retenues if not m.deja_fait(l)]


def expiration(token):
    p = token.split(".")[1]
    p += "=" * (-len(p) % 4)
    return json.loads(base64.urlsafe_b64decode(p))["exp"]


def cmd_check():
    toks = json.loads(TOKENS.read_text())["tokens"]
    retenues, reste = a_faire()
    maintenant = datetime.now().timestamp()
    vivants, morts, absents = [], [], []
    for l in reste:
        t = toks.get(l["lessonId"])
        if not t:
            absents.append(l)
        elif expiration(t["token"]) > maintenant:
            vivants.append(l)
        else:
            morts.append(l)
    h = lambda L: sum(int(x["duree_s"]) for x in L) / 3600
    print(f"retenues {len(retenues)} · faites {len(retenues) - len(reste)} · reste {len(reste)} ({h(reste):.1f} h)")
    print(f"  token valide : {len(vivants):3} ({h(vivants):.1f} h)")
    print(f"  token expire : {len(morts):3} ({h(morts):.1f} h)")
    print(f"  sans token   : {len(absents):3} ({h(absents):.1f} h)")
    if vivants:
        fins = [expiration(toks[l["lessonId"]]["token"]) for l in vivants]
        print(f"  premiere expiration : {datetime.fromtimestamp(min(fins)):%d/%m %H:%M}"
              f" · derniere : {datetime.fromtimestamp(max(fins)):%d/%m %H:%M}")
        marge = (min(fins) - maintenant) / 3600
        if marge < h(vivants):
            print(f"  ATTENTION : {marge:.1f} h de fenetre pour {h(vivants):.1f} h a traiter — rafraichir d'abord")
    return 0 if not (morts or absents) else 1


JS = """// skool_tokens.py prepare — coller dans la console de www.skool.com/la-meute/classroom (connecte)
// Rend un JSON : le copier dans un fichier, puis : python3 _Scripts/skool_tokens.py merge <fichier>
(async () => {
  const L = %s;
  const b = window.__NEXT_DATA__.buildId;
  const out = {}, err = [];
  for (let i = 0; i < L.length; i += 5) {
    await Promise.all(L.slice(i, i + 5).map(async ([lid, cs, pid]) => {
      try {
        const u = `/_next/data/${b}/la-meute/classroom/${cs}.json?group=la-meute&course=${cs}&md=${lid}`;
        const r = await fetch(u, { credentials: 'include' });
        if (!r.ok) return err.push([lid, 'HTTP ' + r.status]);
        const t = await r.text();
        const mi = t.match(/"playbackId":"([^"]+)"/), mt = t.match(/"playbackToken":"([^"]+)"/);
        if (!mi || !mt) return err.push([lid, 'aucun token']);
        out[lid] = { playbackId: mi[1], token: mt[1], concorde: mi[1] === pid };
      } catch (e) { err.push([lid, String(e).slice(0, 80)]); }
    }));
    console.log(`${Math.min(i + 5, L.length)}/${L.length}`);
  }
  const res = { demandes: L.length, recoltes: Object.keys(out).length,
                discordants: Object.values(out).filter(v => !v.concorde).length, erreurs: err, tokens: out };
  console.log(JSON.stringify(res));
  copy && copy(JSON.stringify(res));   // Chrome : dans le presse-papier
  return res;
})();
"""


def cmd_prepare():
    _, reste = a_faire()
    if not reste:
        print("rien a rafraichir : toutes les leçons retenues sont transcrites")
        return 0
    mini = [[l["lessonId"], l["coursSlug"], l["playbackId"]] for l in reste]
    JS_OUT.write_text(JS % json.dumps(mini, separators=(",", ":")))
    print(f"{len(mini)} leçons · JS ecrit dans {JS_OUT}")
    print("ouvrir www.skool.com/la-meute/classroom connecte, coller le JS dans la console,")
    print("copier le JSON rendu dans un fichier, puis : skool_tokens.py merge <fichier>")
    return 0


def cmd_merge(chemin):
    frais = json.loads(Path(chemin).read_text())
    tok_frais = frais.get("tokens", frais)
    if frais.get("erreurs"):
        print(f"  {len(frais['erreurs'])} erreurs cote navigateur : {frais['erreurs'][:3]}")
    if frais.get("discordants"):
        print(f"  ATTENTION {frais['discordants']} playbackId ne concordent pas avec l'inventaire")
    d = json.loads(TOKENS.read_text())
    for lid, v in tok_frais.items():
        d["tokens"][lid] = {"playbackId": v["playbackId"], "token": v["token"]}
    d["generatedAt"] = datetime.now(timezone.utc).isoformat()
    TOKENS.write_text(json.dumps(d, ensure_ascii=False, indent=1))
    fins = [expiration(v["token"]) for v in tok_frais.values()]
    print(f"{len(tok_frais)} tokens fusionnes · valides jusqu'a {datetime.fromtimestamp(min(fins)):%d/%m %H:%M}")
    return 0


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "check"
    if cmd == "check":
        sys.exit(cmd_check())
    elif cmd == "prepare":
        sys.exit(cmd_prepare())
    elif cmd == "merge":
        if len(sys.argv) < 3:
            sys.exit("usage : skool_tokens.py merge <fichier.json>")
        sys.exit(cmd_merge(sys.argv[2]))
    else:
        sys.exit(__doc__)
