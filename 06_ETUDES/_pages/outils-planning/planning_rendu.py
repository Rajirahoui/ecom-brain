#!/usr/bin/env python3
"""Rend planning.json en note Markdown (vault) et en page HTML (artifact)."""
import json, os, datetime as dt, html

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = "/Users/redle/Desktop/Ecom Brain/06_ETUDES"
data = json.load(open(os.path.join(HERE, "planning.json"), encoding="utf-8"))
JOURS = ["lun", "mar", "mer", "jeu", "ven", "sam", "dim"]
MOIS = ["", "janv.", "févr.", "mars", "avr.", "mai", "juin", "juil.", "août", "sept.", "oct.", "nov.", "déc."]
def dlabel(iso):
    d = dt.date.fromisoformat(iso)
    return f"{JOURS[d.weekday()]} {d.day} {MOIS[d.month]}"
KIND = {"school": "jour d'école : séances le soir", "full": "journée complète", "half": "demi-journée",
        "sunday": "examen blanc, après-midi libre", "off": "congé", "jan": "mémorisation intense"}
def fp(p):
    return (f"{p:.1f}".rstrip("0").rstrip(".")).replace(".", ",")

RULES = [
    "**Tout vu une fois le 31 décembre.** Dès le samedi 2 janvier : mémorisation intense, examen par examen.",
    "**Chaque jour une mission chiffrée** : tant de pages de telle matière, rappel libre, exercice.",
    "**Entrelacer** : une matière le matin, une autre l'après-midi. Jamais une semaine sur un seul cours.",
    "**S'autotester** : feuille blanche le matin sur la veille, rappel libre à voix haute le soir, examen blanc chaque dimanche.",
    "**Espacer** : le jour même, le lendemain (J+1), une semaine plus tard (J+7), un mois plus tard (J+30).",
    "**Anglais tous les jours, 1 h minimum**, 2 h quand l'examen approche. Maths et stats : trois demi-journées chacune.",
    "**Logiciel d'édition au programme** : un des cours les plus ratés aux délibés.",
    "**Souffler** : le dimanche après-midi, le 25 décembre et le 1er janvier. Lever à heure fixe, téléphone hors de la chambre.",
]
HYP = [
    "Les dates d'examen ne sont pas connues : le planning suppose une session qui commence le lundi 4 janvier. Dès que l'horaire HELMo arrive, les 2 et 3 janvier et la suite se recalent à rebours de chaque examen.",
    "L'horaire des cours n'est pas connu : les jours d'école (jusqu'au vendredi 18 décembre), les séances commencent à 17 h 30.",
    "Une page = 500 mots de ta synthèse du vault, environ une page A4. Les maths se travaillent dans le syllabus.",
    "La date de défense d'expérience client (entre le 8 et le 17 décembre) n'est pas connue : la préparation est placée avant le 8.",
]

# ---------------- Markdown ----------------
md = []
md += ["---", "type: planning", "title: Planning de révision — blocus et examens de janvier 2027", "cerveau: ETUDES",
       f"updated: {data['generated']}", "tags: [etudes, revisions, planning, blocus]", "---", "",
       "# Planning de révision — blocus et examens de janvier 2027", "",
       "> Hub : [[06_ETUDES/00_Cerveau ETUDES]] · Méthode : [[06_ETUDES/01_Methode]] · Historique et examens : [[06_ETUDES/02_Journal revisions]]",
       "> Page jour par jour, avec cases à cocher : https://claude.ai/artifact/8FcPvgoMBbrjQ6DoETGRb2 (source : `06_ETUDES/_pages/planning-janvier.html`).",
       "> Agenda : `06_ETUDES/_pages/planning-blocus.ics`, à importer dans le calendrier (un événement par séance, avec le détail).",
       "> Refait le 2026-12-02 selon la consigne de Mme Senterre (cours de recherche d'information du 2 décembre, `raw/cours/recherche-d-information/2026-12-02-consigne-planning-blocus-partie-2.md`). Généré par `06_ETUDES/_pages/outils-planning/planning_blocus.py` puis `planning_rendu.py` : on change le script, pas ce fichier à la main.",
       "", "---", "", "## 1. Ce que la prof demande", ""]
md += [f"{i}. {r}" for i, r in enumerate(RULES, 1)]
md += ["", "> [!warning] Hypothèses à remplacer"] + [f"> - {h}" for h in HYP]
md += ["", "---", "", "## 2. Les cours : pages, découverte, récupération", "",
       "| Matière | Contenu | Pages | Découverte | Récupération prévue | 1re séance |", "|---|---|---|---|---|---|"]
for c in data["courses"]:
    md.append(f"| {c['label']} | {c['chapters']} | {fp(c['pages'])} | {c['sessions']} séances, {c['hours']} h | ≈ {fp(c['recup'])} h (J+1, J+7, examen blanc, J+30) | {dlabel(c['first'])} |")
md += ["", "---", "", "## 3. Les journées types", "",
       "| Jour d'école (2 → 18 déc.) | Journée complète (week-end, blocus) | Dimanche |", "|---|---|---|",
       "| 17:30 autotest feuille blanche (la veille) | 09:00 autotest feuille blanche (la veille) | 09:00 autotest |",
       "| 17:45 matière A (1 h) | 09:20 matière A (3 h, avec pauses) | 09:15 examen blanc de la semaine + correction |",
       "| 19:00 matière B (1 h) | 14:00 matière B (3 h) | 12:00 anglais (1 h) |",
       "| 20:30 anglais (1 h) | 17:30 anglais (1 h) | après-midi libre |",
       "| 21:30 rappel libre à voix haute + J+7 | 18:30 rappel libre à voix haute + J+7 | |",
       "", "---", "", "## 4. Échéances", ""]
for day in data["days"]:
    for dl in day["deadlines"]:
        md.append(f"- **{dlabel(day['date'])}** : {dl}")
md += ["", "---", "", "## 5. Jour par jour", ""]
for day in data["days"]:
    md.append(f"### {dlabel(day['date'])} · {KIND[day['kind']]}")
    for dl in day["deadlines"]:
        md.append(f"> [!important] {dl}")
    if not day["events"]:
        md.append("Congé. Seulement le vocab si tu en as envie.")
    for ev in day["events"]:
        md.append(f"- **{ev['start']}–{ev['end']} · {ev['title']}**")
        for l in ev["lines"]:
            md.append(f"  - {l}")
    md.append("")
open(os.path.join(ROOT, "03_Planning janvier.md"), "w", encoding="utf-8").write("\n".join(md))

# ---------------- HTML ----------------
tpl = open(os.path.join(HERE, "gabarit.html"), encoding="utf-8").read()
payload = dict(days=data["days"], courses=data["courses"], subjects=data["subjects"],
               rules=RULES, hyp=HYP, kind=KIND)
js = json.dumps(payload, ensure_ascii=False).replace("</", "<\\/")
open(os.path.join(ROOT, "_pages", "planning-janvier.html"), "w", encoding="utf-8").write(tpl.replace("/*DATA*/null", js))
print("ok", len(md), "lignes md")
