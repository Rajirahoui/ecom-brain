#!/usr/bin/env python3
"""Génère le planning de blocus (méthode Senterre) : JSON, .ics, note Markdown."""
import os, re, json, datetime as dt

ROOT = "/Users/redle/Desktop/Ecom Brain/06_ETUDES"
OUT_JSON = os.path.join(os.path.dirname(__file__), "planning.json")
OUT_ICS = os.path.join(ROOT, "_pages", "planning-blocus.ics")
OUT_MD = os.path.join(ROOT, "03_Planning janvier.md")
D = dt.date
WPP = 500  # mots par page

SUBJ = {
    "marketing": dict(label="Marketing", hours=13, color="#e8590c"),
    "neerlandais": dict(label="Néerlandais", hours=12, color="#f08c00"),
    "distribution-et-e-commerce": dict(label="Distribution", hours=11, color="#2b8a3e"),
    "droit": dict(label="Droit", hours=9, color="#862e9c"),
    "actualite-economique": dict(label="Actualité économique", hours=7, color="#0b7285"),
    "experience-client": dict(label="Expérience client", hours=7, color="#c2255c"),
    "logiciel-d-edition": dict(label="Logiciel d'édition", hours=5, color="#5c940d"),
    "francais": dict(label="Français", hours=4, color="#364fc7"),
    "mathematiques": dict(label="Mathématiques", hours=9, color="#1971c2"),
    "statistiques": dict(label="Statistiques", hours=9, color="#0c8599"),
    "anglais": dict(label="Anglais", hours=0, color="#e03131"),
}
TASKS = {
    "TASK_rd1": dict(label="Recherche documentaire (travail)", color="#495057",
        lines=["Remets ton travail « marché du déodorant » aux normes de la consigne du 2 décembre.",
               "Garde les 5 meilleures sources sur la dizaine trouvée. Pour chacune : fiabilité, crédibilité de l'auteur, validité, objectivité, exactitude, actualité, pertinence. Une phrase de justification par critère, pas « ça vient de Statbel ».",
               "Bibliographie APA 7 : ordre alphabétique (nom ou organisme), aucune numérotation, interligne identique partout, retrait à partir de la 2e ligne, l'IA citée."]),
    "TASK_rd2": dict(label="Recherche documentaire (travail)", color="#495057",
        lines=["Bibliographie seule sur sa page (saut de page). Les annexes viennent APRÈS la bibliographie.",
               "Annexes : capture d'écran de la première page de chaque source, déclaration d'utilisation de l'IA, tes prompts.",
               "Exporte en PDF et vérifie que la mise en page tient dans le fichier que la prof recevra. Dépose sur la plateforme."]),
    "TASK_dg": dict(label="Dynamique de groupe (rapport réflexif)", color="#495057",
        lines=["Relis le rapport réflexif « Moi dans le groupe » (06_ETUDES/dynamique-de-groupe/travaux).",
               "Vérifie la mention IA au début et à la fin, puis dépose-le sur la plateforme du cours (limite : lundi 21 décembre à minuit)."]),
    "TASK_buffer": dict(label="Rattrapage", color="#495057",
        lines=["Rattrape ce qui n'a pas été fait dans la semaine (cases non cochées).",
               "Puis tes points faibles : une feuille blanche par matière, 10 minutes chacune, et tu corriges."]),
}

def fm_title(txt, fallback):
    m = re.search(r"^title:\s*(.+)$", txt, re.M)
    t = m.group(1).strip().strip('"\'') if m else fallback
    t = re.sub(r"\s*\|.*$", "", t)
    return t

def units_for(folder):
    path = os.path.join(ROOT, folder)
    files = sorted(f for f in os.listdir(path) if re.match(r"\d\d-.*\.md$", f))
    out = []
    for f in files:
        txt = open(os.path.join(path, f), encoding="utf-8").read()
        nn = f[:2]
        title = fm_title(txt, f[3:-3].replace("-", " "))
        m = re.search(r"^## Le cours\s*$", txt, re.M)
        if not m:
            body = re.sub(r"^---.*?---", "", txt, flags=re.S)
            out.append(dict(ch=nn, chtitle=title, sec=None, words=len(body.split())))
            continue
        body = txt[m.end():]
        stop = re.search(r"^## (Fiche|À retenir|Questions du prof|Doutes|Sources)", body, re.M)
        body = body[: stop.start()] if stop else body
        parts = re.split(r"^#{2,3} ", body, flags=re.M)
        pre, secs = parts[0], parts[1:]
        if not secs:
            out.append(dict(ch=nn, chtitle=title, sec=None, words=len(body.split())))
            continue
        cur = None
        carry = len(pre.split())
        for s in secs:
            head = re.sub(r"[*_`]", "", s.split("\n", 1)[0].strip())
            w = len(s.split()) + carry
            carry = 0
            if cur is not None and cur["words"] < 150:
                cur["words"] += w
                continue
            cur = dict(ch=nn, chtitle=title, sec=head, words=w)
            out.append(cur)
    for u in out:
        u["pages"] = max(0.5, round(u["words"] / WPP * 2) / 2)
    return out

UNITS = {k: units_for(k) for k in SUBJ if k != "mathematiques"}

# ---------- jours ----------
START, END = D(2026, 12, 2), D(2027, 1, 3)
days = [START + dt.timedelta(i) for i in range((END - START).days + 1)]
OFF = {D(2026, 12, 25), D(2027, 1, 1)}
HALF = {D(2026, 12, 24), D(2026, 12, 31)}
def kind(d):
    if d in OFF: return "off"
    if d >= D(2027, 1, 2): return "jan"
    if d.weekday() == 6: return "sunday"
    if d in HALF: return "half"
    if d <= D(2026, 12, 18) and d.weekday() < 5: return "school"
    return "full"

slots = []  # (date, 'A'/'B', hours)
for d in days:
    k = kind(d)
    if k == "school": slots += [(d, "A", 1), (d, "B", 1)]
    elif k == "full": slots += [(d, "A", 3), (d, "B", 3)]
    elif k == "half": slots += [(d, "A", 3)]

PRE = {
    (D(2026, 12, 3), "A"): "experience-client",
    (D(2026, 12, 5), "A"): "experience-client",
    (D(2026, 12, 7), "A"): "experience-client",
    (D(2026, 12, 5), "B"): "statistiques",
    (D(2026, 12, 22), "A"): "statistiques",
    (D(2026, 12, 30), "A"): "statistiques",
    (D(2026, 12, 12), "A"): "mathematiques",
    (D(2026, 12, 21), "A"): "mathematiques",
    (D(2026, 12, 29), "A"): "mathematiques",
    (D(2026, 12, 26), "B"): "logiciel-d-edition",
    (D(2026, 12, 10), "B"): "logiciel-d-edition",
    (D(2026, 12, 17), "A"): "logiciel-d-edition",
    (D(2026, 12, 9), "B"): "TASK_rd1",
    (D(2026, 12, 15), "B"): "TASK_rd2",
    (D(2026, 12, 16), "B"): "TASK_dg",
    (D(2026, 12, 31), "A"): "TASK_buffer",
}
assign = {}
remaining = {k: v["hours"] for k, v in SUBJ.items() if v["hours"]}
for (d, s, h) in slots:
    if (d, s) in PRE:
        assign[(d, s)] = PRE[(d, s)]
        if PRE[(d, s)] in remaining: remaining[PRE[(d, s)]] -= h
greedy_pool = [k for k in remaining if k not in ("mathematiques", "statistiques")]
for (d, s, h) in slots:
    if (d, s) in assign: continue
    other = assign.get((d, "B" if s == "A" else "A"))
    prev = {assign.get((d - dt.timedelta(1), x)) for x in "AB"}
    cands = [k for k in greedy_pool if remaining[k] > 0.01 and k != other]
    if not cands:
        cands = [k for k in greedy_pool if k != other]
    pref = [k for k in cands if k not in prev] or cands
    best = max(pref, key=lambda k: (remaining[k] / SUBJ[k]["hours"], remaining[k]))
    assign[(d, s)] = best
    remaining[best] -= h

# ---------- répartition des tranches ----------
def sessions_of(subj):
    return [(d, s, h) for (d, s, h) in slots if assign[(d, s)] == subj]

SPECIAL = {(D(2026, 12, 26), "B")}  # BELNATURA chrono
alloc = {}  # (d, s) -> list of units
def distribute(units, sess):
    total_h = sum(h for *_, h in sess)
    P = sum(u["pages"] for u in units)
    bounds, acc = [], 0
    for *_, h in sess:
        acc += h
        bounds.append(acc / total_h * P)
    res = [[] for _ in sess]
    cum = 0
    for u in units:
        mid = cum + u["pages"] / 2
        cum += u["pages"]
        i = next(i for i, b in enumerate(bounds) if mid <= b + 1e-9)
        res[i].append(u)
    return res

for subj in UNITS:
    if subj == "anglais": continue
    sess = [x for x in sessions_of(subj) if (x[0], x[1]) not in SPECIAL]
    for (d, s, h), us in zip(sess, distribute(UNITS[subj], sess)):
        alloc[(d, s)] = us

ang_days = [d for d in days if kind(d) in ("school", "full", "half", "sunday")]
for d, us in zip(ang_days, distribute(UNITS["anglais"], [(d, "E", 1) for d in ang_days])):
    alloc[(d, "E")] = us

def fmt_pages(p):
    return (f"{p:.1f}".rstrip("0").rstrip(".")).replace(".", ",")

def cut(t, n):
    t = t.strip()
    if len(t) <= n: return t
    t = t[:n].rsplit(" ", 1)[0].rstrip(" ,;:·—-(«")
    return t + "…"

def describe(units):
    """Regroupe les tranches par chapitre."""
    lines, chs = [], []
    for u in units:
        if chs and chs[-1][0] == u["ch"]:
            chs[-1][1].append(u)
        else:
            chs.append((u["ch"], [u]))
    for ch, us in chs:
        p = sum(u["pages"] for u in us)
        t = us[0]["chtitle"]
        secs = [u["sec"] for u in us if u["sec"]]
        if not secs:
            where = "en entier"
        elif len(secs) == 1:
            where = f"§ « {cut(secs[0], 60)} »"
        else:
            where = f"de « {cut(secs[0], 45)} » à « {cut(secs[-1], 45)} »"
        lines.append(f"Ch. {ch} {cut(t, 55)} : {where} (≈ {fmt_pages(p)} p.)")
    return lines

def chapters_of(units):
    seen = []
    for u in units:
        key = (u["ch"], u["chtitle"])
        if key not in seen: seen.append(key)
    return seen

MATHS = [
    ["A. Rappels (syllabus p. 4-5) puis B. Fonctions linéaires et exponentielles : synthèse ch. 01 (≈ 11 p.).",
     "Exercices du syllabus p. 7-16 SANS regarder les réponses d'abord. Tous les calculs écrits : poser X et Y, formule, remplacer, calculer, interpréter."],
    ["C. Retour sur investissement : ROI, payback, ROMI, point mort (slides ch. 3 ROI).",
     "Exercices du syllabus de la partie C, puis vérifie avec le correctif détaillé sur HELMo Learn."],
    ["D. Indicateurs de marché (offre, demande) et E. Programmation linéaire, pour ce qui a été vu en classe.",
     "Dernière heure : interro type examen chronométrée, toutes les formules restituées de mémoire."],
]
EXTRA = {
    "francais": "Puis 20 min sur Learn : parcours guidé (obligatoire, 30 %) et QCM d'entraînement.",
    "neerlandais": "Refais les Oefenen du syllabus cités dans le chapitre, page fermée, puis vérifie.",
    "statistiques": "Refais les exercices du chapitre sans regarder la correction, calculatrice en main.",
    "distribution-et-e-commerce": "Si le chapitre a un cas pratique, refais-le avant de lire la correction.",
    "marketing": "Si le chapitre a un exercice corrigé (schéma de l'offre, indicateurs), refais-le d'abord seul.",
}
END_LINE = "Fin de séance (10 min) : page fermée, réponds aux « Questions du prof » des chapitres vus, puis corrige-toi."

def session_lines(d, s):
    subj = assign[(d, s)]
    if subj in TASKS:
        return TASKS[subj]["lines"]
    if subj == "mathematiques":
        i = [x[0] for x in sessions_of("mathematiques")].index(d)
        return MATHS[i]
    if (d, s) in SPECIAL:
        return ["Examen blanc : refais l'exercice de synthèse BELNATURA depuis le texte brut, chrono 2 h.",
                "Puis compare avec le corrigé (style classique) : styles, colonnes, tabulations, tableau, publipostage. Note chaque écart.",
                "C'est le format de l'examen : reproduire le même document, le plus vite possible."]
    us = alloc.get((d, s), [])
    lines = describe(us) if us else ["Reprends le dernier chapitre vu : Fiche, puis À retenir par cœur, page fermée."]
    if subj == "experience-client":
        if d < D(2026, 12, 8):
            lines = ["Prépa défense : ta propre interview + les concepts (vidéo à déposer 48 h avant la défense)."] + lines
        else:
            lines = ["Prépa QCM : pour chaque question d'un guide d'entretien, trouve le concept qu'elle explore."] + lines
    if subj == "actualite-economique" and d == sessions_of(subj)[-1][0]:
        lines.append("Exercice type examen : dossier SHEIN (acteurs, rôles, catégories, flux réels et monétaires) + calcul d'évolution d'une population.")
    if subj in EXTRA: lines.append(EXTRA[subj])
    lines.append(END_LINE)
    return lines

def short_title(d, s):
    subj = assign[(d, s)]
    if subj in TASKS: return TASKS[subj]["label"]
    lab = SUBJ[subj]["label"]
    if subj == "mathematiques":
        i = [x[0] for x in sessions_of("mathematiques")].index(d)
        return f"{lab} ({i+1}/3)"
    if subj == "statistiques":
        i = [x[0] for x in sessions_of("statistiques")].index(d)
        return f"{lab} ({i+1}/3)"
    if (d, s) in SPECIAL: return f"{lab} : examen blanc BELNATURA"
    us = alloc.get((d, s), [])
    p = sum(u["pages"] for u in us)
    return f"{lab} : {fmt_pages(p)} p." if us else lab

def studied_on(d):
    """Chapitres vus ce jour-là (séances A, B et anglais)."""
    res = []
    for s in ("A", "B", "E"):
        if (d, s) not in assign and s != "E": continue
        subj = "anglais" if s == "E" else assign[(d, s)]
        if subj in TASKS: continue
        if subj == "mathematiques":
            res.append(("mathematiques", "maths", "ce que tu as fait en maths")); continue
        if (d, s) in SPECIAL: continue
        for ch, t in chapters_of(alloc.get((d, s), [])):
            res.append((subj, ch, t))
    return res

def label_list(items):
    return [f"{SUBJ[s]['label']} ch. {ch} {cut(t, 55)}" if ch != "maths" else "Mathématiques : les formules et la méthode de la séance" for s, ch, t in items]

# ---------- événements ----------
TIMES = {
    "school": dict(auto=("17:30", "17:45"), A=("17:45", "18:45"), B=("19:00", "20:00"), E=("20:30", "21:30"), R=("21:30", "21:45")),
    "full": dict(auto=("09:00", "09:20"), A=("09:20", "12:30"), B=("14:00", "17:00"), E=("17:30", "18:30"), R=("18:30", "18:45")),
    "half": dict(auto=("09:00", "09:20"), A=("09:20", "12:30"), E=("14:00", "15:00"), R=("15:00", "15:15")),
    "sunday": dict(auto=("09:00", "09:15"), X=("09:15", "11:45"), E=("12:00", "13:00")),
}
DEADLINES = {
    D(2026, 12, 3): ["Expérience client : demande la date de défense de ton groupe (entre le 8 et le 17 déc.). Vidéo à déposer 48 h avant."],
    D(2026, 12, 18): ["REMISE : travail de recherche documentaire (plateforme)", "Actualité économique : présentation ce jour-là ? À vérifier"],
    D(2026, 12, 21): ["REMISE : rapport réflexif de dynamique de groupe (minuit)"],
    D(2027, 1, 4): ["Début supposé de la session d'examens : à remplacer par l'horaire réel"],
}

def prev_study_day(d):
    x = d - dt.timedelta(1)
    while x >= START and not studied_on(x): x -= dt.timedelta(1)
    return x if x >= START else None

out_days = []
eid = 0
for d in days:
    k = kind(d)
    evs = []
    def add(start, end, title, subj, lines):
        global eid
        eid += 1
        evs.append(dict(id=f"e{eid}", start=start, end=end, title=title, subj=subj, lines=lines))
    if k in TIMES:
        T = TIMES[k]
        pv = prev_study_day(d)
        if pv:
            add(*T["auto"], "Autotest feuille blanche", "auto",
                [f"Sans rien regarder, écris tout ce que tu as retenu de la veille ({pv.strftime('%d/%m')}) :"] + label_list(studied_on(pv)) +
                ["Puis vérifie dans tes synthèses et note ce qui manquait dans les points faibles."])
        if k == "sunday":
            mon = d - dt.timedelta(6)
            week = []
            x = max(mon, START)
            while x < d:
                for it in studied_on(x):
                    if it[0] != "anglais" and it not in week: week.append(it)
                x += dt.timedelta(1)
            add(*T["X"], "Examen blanc de la semaine", "exam",
                ["Page fermée, 2 h : mélange les « Questions du prof » et les « À retenir par cœur » de ces chapitres :"] + label_list(week) +
                ["Puis 30 min de correction. Les erreurs vont dans les points faibles.", "Après-midi libre : tu souffles."])
        for s in ("A", "B"):
            if s in T and (d, s) in assign:
                subj = assign[(d, s)]
                add(*T[s], short_title(d, s), subj if subj in SUBJ else "task", session_lines(d, s))
        us = alloc.get((d, "E"), [])
        ang = describe(us) if us else ["Reprends le dernier chapitre vu : questions et phrases en situation."]
        ang = ang + ["Puis 15 min : phrases du syllabus de grammaire sur le même point (correctifs sur la plateforme). Attention au -s de la 3e personne."]
        if d >= D(2026, 12, 26):
            ang.append("Oral (30 %) : pose des questions sur des habitudes d'achat au présent et au passé, puis présente les réussites d'une entreprise au present perfect, à voix haute.")
        add(*T["E"], "Anglais (1 h, tous les jours)", "anglais", ang)
        if "R" in T:
            today = label_list(studied_on(d))
            j7 = d - dt.timedelta(7)
            rep = label_list(studied_on(j7)) if j7 >= START else []
            lines = ["À voix haute, sans notes : raconte ce que tu as vu aujourd'hui comme si tu l'expliquais à tes parents :"] + today
            if rep: lines += [f"Rappel J+7 (vu le {j7.strftime('%d/%m')}) :"] + rep
            lines.append("Puis vérifie et corrige-toi.")
            add(*T["R"], "Rappel libre + correction", "auto", lines)
    elif k == "jan":
        if d == D(2027, 1, 2):
            add("09:00", "12:30", "Examen blanc général", "exam",
                ["Toutes les matières mélangées, page fermée, 3 h : Questions du prof et À retenir par cœur.", "Corrige-toi l'après-midi en commençant par les erreurs."])
            items = []
            for x in [D(2026, 12, 2), D(2026, 12, 3), D(2026, 12, 4)]:
                items += [i for i in studied_on(x) if i not in items]
            add("14:00", "17:00", "Rappel J+30 + points faibles", "auto",
                ["Rappel J+30 de ce que tu as vu du 2 au 4 décembre :"] + label_list(items) + ["Puis tes points faibles, matière par matière."])
        else:
            add("09:00", "12:30", "Mémorisation intense : matière du 1er examen", "exam",
                ["Matière de ton premier examen (à recaler sur l'horaire HELMo) : À retenir par cœur, autotest, exercices type examen."])
            add("14:00", "17:00", "Mémorisation intense : matière du 1er examen (suite)", "exam",
                ["Examen blanc de cette matière, chrono, puis correction."])
        add("17:30", "19:30", "Anglais (2 h, l'examen approche)", "anglais",
            ["Écrit (70 %) : une tâche type final task en situation (recommandations, comparatifs, passé, present perfect, modaux).",
             "Oral (30 %) : conversation à deux sur les habitudes d'achat + réussites d'une entreprise, à voix haute."])
    out_days.append(dict(date=d.isoformat(), kind=k, events=evs, deadlines=DEADLINES.get(d, [])))

# ---------- tableau des cours ----------
courses = []
for subj, meta in SUBJ.items():
    if subj == "anglais":
        sess = [(d, "E", 1) for d in ang_days]
    else:
        sess = sessions_of(subj)
    h = sum(x[2] for x in sess)
    if subj == "mathematiques":
        pages, chs = 11, "A à E (syllabus Q1)"
    else:
        pages = sum(u["pages"] for u in UNITS[subj])
        chs = f"{len({u['ch'] for u in UNITS[subj]})} chapitres"
    rec_moments = len(sess) * 3 + 1
    courses.append(dict(subj=subj, label=meta["label"], color=meta["color"], chapters=chs,
                        pages=pages, sessions=len(sess), hours=h,
                        recup=round(rec_moments * 10 / 60 * 2) / 2,
                        first=sess[0][0].isoformat() if sess else None))
courses.sort(key=lambda c: -c["hours"])

data = dict(generated=dt.date.today().isoformat(), days=out_days, courses=courses,
            subjects={k: dict(label=v["label"], color=v["color"]) for k, v in SUBJ.items()})
json.dump(data, open(OUT_JSON, "w", encoding="utf-8"), ensure_ascii=False, indent=0)

# ---------- .ics ----------
def esc(t):
    return t.replace("\\", "\\\\").replace(";", "\\;").replace(",", "\\,").replace("\n", "\\n")
def fold(line):
    b = line.encode("utf-8")
    if len(b) <= 75: return line
    parts, cur = [], b""
    for ch in line:
        cb = ch.encode("utf-8")
        if len(cur) + len(cb) > (75 if not parts else 74):
            parts.append(cur.decode("utf-8")); cur = b""
        cur += cb
    parts.append(cur.decode("utf-8"))
    return "\r\n ".join(parts)
stamp = dt.datetime.utcnow().strftime("%Y%m%dT%H%M%SZ")
L = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//Ecom Brain//Planning blocus//FR", "CALSCALE:GREGORIAN",
     "METHOD:PUBLISH", "X-WR-CALNAME:Blocus (révisions)", "X-WR-TIMEZONE:Europe/Brussels",
     "BEGIN:VTIMEZONE", "TZID:Europe/Brussels",
     "BEGIN:DAYLIGHT", "TZOFFSETFROM:+0100", "TZOFFSETTO:+0200", "TZNAME:CEST", "DTSTART:19700329T020000", "RRULE:FREQ=YEARLY;BYMONTH=3;BYDAY=-1SU", "END:DAYLIGHT",
     "BEGIN:STANDARD", "TZOFFSETFROM:+0200", "TZOFFSETTO:+0100", "TZNAME:CET", "DTSTART:19701025T030000", "RRULE:FREQ=YEARLY;BYMONTH=10;BYDAY=-1SU", "END:STANDARD",
     "END:VTIMEZONE"]
for day in out_days:
    ds = day["date"].replace("-", "")
    for ev in day["events"]:
        L += ["BEGIN:VEVENT", f"UID:blocus-{ds}-{ev['id']}@ecom-brain", f"DTSTAMP:{stamp}",
              f"DTSTART;TZID=Europe/Brussels:{ds}T{ev['start'].replace(':', '')}00",
              f"DTEND;TZID=Europe/Brussels:{ds}T{ev['end'].replace(':', '')}00",
              fold("SUMMARY:" + esc(ev["title"])), fold("DESCRIPTION:" + esc("\n".join(ev["lines"]))), "END:VEVENT"]
    for i, dl in enumerate(day["deadlines"]):
        d0 = dt.date.fromisoformat(day["date"])
        L += ["BEGIN:VEVENT", f"UID:blocus-{ds}-dl{i}@ecom-brain", f"DTSTAMP:{stamp}",
              f"DTSTART;VALUE=DATE:{ds}", f"DTEND;VALUE=DATE:{(d0 + dt.timedelta(1)).strftime('%Y%m%d')}",
              fold("SUMMARY:" + esc(dl)), "END:VEVENT"]
L.append("END:VCALENDAR")
open(OUT_ICS, "w", encoding="utf-8", newline="").write("\r\n".join(L) + "\r\n")

# ---------- résumé console ----------
print("Heures par matière :")
for c in courses:
    print(f"  {c['label']:<22} {c['sessions']:>2} séances {c['hours']:>3} h  {fmt_pages(c['pages']):>5} p.  1re : {c['first']}")
print("Événements :", sum(len(d['events']) for d in out_days), " échéances :", sum(len(d['deadlines']) for d in out_days))
for d in days:
    a = assign.get((d, "A")); b = assign.get((d, "B"))
    print(d.strftime("%a %d/%m"), kind(d), a, b)
