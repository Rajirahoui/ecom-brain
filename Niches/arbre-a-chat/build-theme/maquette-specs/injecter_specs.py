# -*- coding: utf-8 -*-
"""Pose le bloc Caracteristiques final dans une vraie page du store, pour maquette."""
import re, sys

IC = {
 "dim":  '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M2 8h20v8H2z"/><path d="M6 8v3M10 8v3M14 8v3M18 8v3"/></svg>',
 "mat":  '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"><path d="M4 6h16M4 12h16M4 18h16"/></svg>',
 "chats":'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"><circle cx="8" cy="8" r="2.2"/><circle cx="16" cy="8" r="2.2"/><circle cx="5.5" cy="13.5" r="1.8"/><circle cx="18.5" cy="13.5" r="1.8"/><path d="M12 12.5c-2.6 0-4.5 2-4.5 4.2 0 1.6 1.3 2.3 2.6 1.9 1.3-.4 2.5-.4 3.8 0 1.3.4 2.6-.3 2.6-1.9 0-2.2-1.9-4.2-4.5-4.2z"/></svg>',
 "profil":'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M12 20s-7-4.3-7-9.2A4.1 4.1 0 0 1 12 8a4.1 4.1 0 0 1 7 2.8C19 15.7 12 20 12 20z"/></svg>',
 "entretien":'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M14.5 4.5a4 4 0 0 0-5.3 5.3L4 15v5h5l5.2-5.2a4 4 0 0 0 5.3-5.3l-2.8 2.8-2.2-2.2z"/></svg>',
 "montage":'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3l8 4.6v8.8L12 21l-8-4.6V7.6z"/><circle cx="12" cy="12" r="2.6"/></svg>',
}

CSS = """
<style id="ch-specs-css">
.ch-specs{padding-top:14px}
.ch-specs-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px}
.ch-spec{background:#FDFBF7;border:1px solid #EDE3D3;border-radius:11px;padding:12px 13px}
.ch-spec--full{grid-column:1/-1}
.ch-spec-lab{display:flex;align-items:center;gap:7px;font-size:10.5px;letter-spacing:.07em;text-transform:uppercase;color:#8A7860;font-weight:600;margin-bottom:5px}
.ch-spec-lab svg{width:15px;height:15px;flex-shrink:0;color:#A08A6C}
.ch-spec-val{font-size:14.5px;line-height:1.4;color:#2B1F14;display:block}
.ch-specs-note{font-size:11.5px;color:#8A7860;font-style:italic;margin:12px 0 0;line-height:1.45}
@media(max-width:749px){
  .ch-specs-grid{display:block}
  .ch-spec{background:none;border:none;border-radius:0;padding:11px 0;border-bottom:1px solid #F0E7D9;display:grid;grid-template-columns:20px 1fr;column-gap:9px;row-gap:2px}
  .ch-spec:last-child{border-bottom:none}
  .ch-spec-lab{grid-column:1/-1;display:grid;grid-template-columns:20px 1fr;column-gap:9px;align-items:center;text-transform:none;letter-spacing:0;font-size:13px;font-weight:400;margin-bottom:0}
  .ch-spec-val{grid-column:1/-1;margin-left:29px;font-weight:500}
}
</style>
"""

def bloc(lignes, note, taille_titre="16px", taille_chev="20px", pad="18px 2px"):
    cartes = []
    for i, (ic, lab, val) in enumerate(lignes):
        full = " ch-spec--full" if (len(lignes) % 2 == 1 and i == len(lignes) - 1) else ""
        cartes.append(
            f'<div class="ch-spec{full}"><span class="ch-spec-lab">{IC[ic]}{lab}</span>'
            f'<span class="ch-spec-val">{val}</span></div>')
    chev = (f'<svg width="{taille_chev}" height="{taille_chev}" viewBox="0 0 24 24" fill="none" '
            'stroke="#2B1F14" stroke-width="2" stroke-linecap="round" style="flex-shrink: 0;">'
            '<path d="M6 9l6 6 6-6"></path></svg>')
    return (f'<details class="ch-det" open style="border-bottom: 1px solid #E2D7C3; padding: {pad}; display: block;">'
            f'<summary><div style="display: flex; justify-content: space-between; align-items: center; gap: 14px;">'
            f'<span style="font-size: {taille_titre}; font-weight: 700;">Caractéristiques</span>{chev}</div></summary>'
            f'<div class="ch-specs"><div class="ch-specs-grid">{"".join(cartes)}</div>'
            f'<p class="ch-specs-note">{note}</p></div></details>')

FICHES = {
 "ch184.html": ([
   ("dim","Dimensions &amp; poids","53 × 43 × 184 cm, 10 kg une fois monté"),
   ("mat","Matière","Panneau de particules, revêtement peluche, poteaux sisal 100 % naturel"),
   ("chats","Nombre de chats","4 à 5 grands chats annoncés"),
   ("profil","Pour quel chat","Grimpeur, ou plusieurs chats qui se partagent la hauteur"),
   ("entretien","Entretien","Nettoyage localisé, les housses ne se retirent pas"),
   ("montage","Montage","Visserie et notice fournies"),
  ], "Cotes et matières annoncées par le fabricant, relevées sur sa fiche technique le 28/08. Le nombre de chats est son annonce, pas une mesure. Le profil de chat est notre conseil."),
 "ch170.html": ([
   ("dim","Hauteur","170 cm annoncés"),
   ("entretien","Entretien","Tapis lavable annoncé par le fabricant"),
   ("montage","Montage","À faire soi-même, visserie fournie"),
  ], "Le fabricant ne publie pas l'empreinte au sol ni le poids. Données relevées sur sa fiche technique le 30/08."),
}

def poser(src, dst):
    h = open(src, encoding="utf-8", errors="replace").read()
    h = h.replace("<head>", '<head><base href="https://chateliers.com/">' + CSS, 1)
    lignes, note = FICHES[src]
    dets = list(re.finditer(r'<details class="ch-det".*?</details>', h, flags=re.S))
    garde, remplace = [], []
    for m in dets:
        t = m.group(0)
        if "Dimensions annonc" in t:
            remplace.append(m)
        elif "entretien</span>" in t or "Mati&egrave;res" in t or "Matières" in t:
            garde.append(m)
    print(f"  {src}: {len(dets)} accordeons, {len(remplace)} Dimensions, {len(garde)} Matieres")
    out, pos = [], 0
    for m in sorted(remplace + garde, key=lambda x: x.start()):
        out.append(h[pos:m.start()])
        if m in remplace:
            petit = 'font-size: 15px' in m.group(0)
            out.append(bloc(lignes, note,
                            taille_titre="15px" if petit else "16px",
                            taille_chev="18" if petit else "20",
                            pad="18px 4px" if petit else "18px 2px"))
        pos = m.end()
    out.append(h[pos:])
    open(dst, "w", encoding="utf-8").write("".join(out))
    print(f"  -> {dst}")

for s in ("ch184.html", "ch170.html"):
    poser(s, s.replace("ch", "finale-"))
