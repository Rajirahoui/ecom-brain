#!/usr/bin/env python3
"""voice-lint: deterministic scan for mechanical AI-writing tells in creative copy (FR + EN).

Mechanical layer of the two-layer check described in the copy-qa-voice skill
(lint, then judge). Sign inventory generalized from Wikipedia "Signs of AI
writing" (EN) and adapted to French marketing copy.

Scope: creative deliverables only (scripts, hooks, headlines, overlay and
static copy, primary text, native ad copy, spoken lines in AI prompts).
Never run it on briefs, context docs or prompts.

The linter cannot be argued with; a judgment pass decides which flags are
real: customer verbatims are exempt, the brand's own corpus outranks the
list, one hit is noise and clustering is signal.

Usage:
    python3 voice-lint.py DRAFT_FILE [--lang fr|en|both]
    cat draft.txt | python3 voice-lint.py - [--lang both]

Exit code 0 = clean at the mechanical layer, 1 = flags found, 2 = usage.
"""
import re
import sys

# ---------------------------------------------------------------- EN words
FLAGGED_WORDS_EN = {
    "pivotal", "crucial", "testament", "vital", "paramount", "indelible",
    "vibrant", "meticulous", "meticulously", "intricate", "intricacies",
    "seamless", "seamlessly", "robust", "holistic", "tapestry", "interplay",
    "nuanced", "multifaceted",
    "elevate", "elevates", "elevating", "unlock", "unlocks", "unlocking",
    "empower", "empowers", "empowering", "transformative", "revolutionize",
    "revolutionary", "streamline", "supercharge", "harness", "unleash",
    "renowned", "unparalleled", "groundbreaking", "boasts", "boasting",
    "nestled", "enduring", "effortlessly", "curated", "bespoke",
    "delve", "delves", "foster", "fosters", "fostering", "garner",
    "garnered", "bolster", "bolstered", "underscore", "underscores",
    "underscoring", "showcase", "showcases", "showcasing", "synergy",
    "landscape", "realm", "game-changer", "game-changing",
}

# ---------------------------------------------------------------- FR words
FLAGGED_WORDS_FR = {
    # inflation d'importance
    "incontournable", "incontournables", "indispensable", "essentiel",
    "primordial", "crucial", "cruciale", "véritable", "véritablement",
    # mots texture / brochure
    "sublime", "sublimer", "sublimez", "sublimera", "exceptionnel",
    "exceptionnelle", "inégalé", "inégalée", "unique", "authentique",
    "harmonieux", "harmonieuse", "subtil", "subtile", "raffiné", "raffinée",
    "luxueux", "luxueuse", "délicatement", "minutieusement", "savamment",
    "soigneusement", "parfaitement", "incroyable", "incroyablement",
    # verbes de transformation
    "révolutionnaire", "révolutionner", "révolutionne", "transformer",
    "transformez", "booster", "boostez", "optimiser", "optimisez",
    "plongez", "découvrez", "laissez-vous", "offrez-vous", "libérez",
    "révélez", "réinventez", "réinvente",
    # tics de marketing IA
    "allié", "alliée", "game-changer", "must-have", "pépite",
}

# ------------------------------------------------------------- EN patterns
PATTERNS_EN = [
    ("negative parallelism", re.compile(
        r"(\b(it|this|that|these|those|they)('?s|'?re| is| are| was| were)?"
        r"\s*n[o']t\s+(just|only|merely|simply)\b"
        r"|\bnot\s+only\b.{3,80}\bbut(\s+also)?\b"
        r"|\bmore\s+than\s+just\s+a?\b"
        r"|\bno\s+\w+[,.]\s*no\s+\w+[,.]\s*just\b"
        r"|\bisn'?t\s+(just|only|merely)\b|\baren'?t\s+(just|only|merely)\b)", re.I),
     "the 'not just X, it's Y' frame — signature AI construction"),
    ("reframe check", re.compile(r"\b(that'?s|it'?s|this\s+is)\s+not\s+\w+[^.]{0,40}\.\s*(that'?s|it'?s)\b", re.I),
     "'That's not X. That's Y.' — allowed once as a real false-culprit argument, banned as a rhythmic tic (conflict C11)"),
    ("inflated significance", re.compile(
        r"\b(stands?\s+as|serves?\s+as|is\s+a\s+testament|"
        r"plays?\s+a\s+(vital|crucial|key|pivotal|significant)\s+(role|part)|"
        r"marks?\s+a\s+(shift|turning\s+point|new)|(ever-)?evolving\s+landscape|"
        r"represents?\s+a\s+breakthrough|setting\s+the\s+stage|a\s+whole\s+new\s+(way|level))\b", re.I),
     "importance-inflation instead of a plain claim"),
    ("participle tail", re.compile(
        r",\s+(highlighting|underscoring|emphasizing|ensuring|reflecting|symbolizing|"
        r"showcasing|demonstrating|solidifying|cementing|reinforcing|elevating|"
        r"fostering|contributing|signaling|cultivating|embodying)\b", re.I),
     "sentence trailing into an unattributed '-ing' synthesis"),
    ("vague attribution", re.compile(
        r"\b(experts?\s+(say|agree|argue|recommend)|studies\s+show|research\s+(shows|suggests)|"
        r"industry\s+(reports?|insiders)|many\s+(believe|agree)|customers\s+rave|"
        r"scientists\s+(say|agree)|doctors\s+agree)\b", re.I),
     "weasel attribution with no named source — also a compliance risk"),
    ("puffery register", re.compile(
        r"\b(commitment\s+to\s+(excellence|quality)|rich\s+heritage|in\s+the\s+heart\s+of|"
        r"diverse\s+array|wide\s+(range|variety)\s+of|premium\s+(experience|feel|quality)|"
        r"expertly[- ]crafted|thoughtfully\s+designed|crafted\s+with\s+(care|precision)|"
        r"attention\s+to\s+detail)\b", re.I),
     "brochure register no human says out loud"),
    ("signposted transition", re.compile(
        r"\b(but\s+here'?s\s+the\s+(thing|kicker|catch|best\s+part)|here'?s\s+why[:.]|"
        r"that'?s\s+where\s+\w+(\s+\w+)?\s+comes?\s+in|look\s+no\s+further|the\s+best\s+part\??|"
        r"say\s+goodbye\s+to|say\s+hello\s+to|the\s+secret\s+to|the\s+result\??|"
        r"gone\s+are\s+the\s+days)(?!\w)", re.I),
     "formulaic bridge — real speech cuts, it doesn't signpost"),
    ("pristine CTA", re.compile(
        r"\b(don'?t\s+wait|order\s+yours?\s+today|experience\s+the\s+difference|"
        r"what\s+are\s+you\s+waiting\s+for|treat\s+yourself|you\s+deserve|join\s+(the\s+)?thousands|"
        r"elevate\s+your)\b", re.I),
     "command-close ad-speak CTA — close like a friend instead"),
    ("manufactured-intimacy opener", re.compile(
        r"\b(can\s+i\s+be\s+(real|honest|straight)|let\s+me\s+be\s+(real|honest|straight)|"
        r"real\s+talk|keeping\s+it\s+(real|100))\b", re.I),
     "performed vulnerability — open on the confession itself"),
    ("rhetorical self-question", re.compile(
        r"(\b(sound\s+familiar|crazy,?\s+right|guess\s+what)\s*\?|\b(honestly|seriously|the\s+truth)\s*\?)", re.I),
     "a question nobody is asking — allowed only as a deliberate opening question hook"),
    ("throat-clearing", re.compile(
        r"\b(in\s+today'?s\s+(fast-paced|busy|modern|digital)|when\s+it\s+comes\s+to|"
        r"in\s+a\s+world\s+(where|of)|let'?s\s+face\s+it|picture\s+this[:.])", re.I),
     "opener spent on nothing"),
    ("audience enumeration", re.compile(r"\bwhether\s+you'?re\s+(a\s+)?\w+([\s\w]*)\s+or\s+(a\s+)?\w+", re.I),
     "'whether you're X or Y' — names everyone, lands with no one"),
]

# ------------------------------------------------------------- FR patterns
PATTERNS_FR = [
    ("parallélisme négatif", re.compile(
        r"(\bce\s+n'?est\s+pas\s+(seulement|juste|qu'?un|uniquement|simplement)\b"
        r"|\bnon\s+seulement\b.{3,80}\bmais\s+(aussi|également)\b"
        r"|\bplus\s+qu'?un(e)?\s+simple\b"
        r"|\bpas\s+(de\s+)?\w+[,.]\s*pas\s+(de\s+)?\w+[,.]\s*(juste|seulement|simplement)\b)", re.I),
     "le cadre « ce n'est pas seulement X, c'est Y » / « pas X, pas Y, juste Z » — construction signature IA"),
    ("recadrage à vérifier", re.compile(r"\bce\s+n'?(est|était)\s+pas\s+[^.,:]{1,40}[.,:]\s*c'?(est|était)\b", re.I),
     "« Ce n'est pas X. C'est Y. » : autorisé une fois comme argument de faux coupable, banni comme tic de chute (conflit C11)"),
    ("inflation d'importance", re.compile(
        r"\b(joue\s+un\s+rôle\s+(clé|essentiel|crucial|majeur)|véritable\s+révolution|"
        r"marque\s+un\s+tournant|change\s+la\s+donne|à\s+l'?ère\s+de|un\s+tout\s+nouveau\s+niveau|"
        r"s'?impose\s+comme|se\s+positionne\s+comme)\b", re.I),
     "inflation d'importance au lieu d'une affirmation simple"),
    ("attribution vague", re.compile(
        r"\b(les\s+experts\s+(s'?accordent|recommandent|affirment|disent)|selon\s+les\s+experts|"
        r"des\s+études\s+(montrent|prouvent|démontrent)|la\s+science\s+(montre|prouve)|"
        r"les\s+(médecins|dermatologues)\s+(recommandent|s'?accordent)|nos\s+clients\s+adorent)\b", re.I),
     "attribution sans source nommée — aussi un risque de conformité"),
    ("registre brochure", re.compile(
        r"\b(savoir-faire\s+(unique|d'?exception)|au\s+cœur\s+de|une\s+large\s+gamme|"
        r"une\s+gamme\s+complète|conçu\s+avec\s+soin|pensé\s+pour\s+vous|qualité\s+premium|"
        r"expérience\s+(unique|inoubliable|premium)|alliance\s+parfaite|le\s+meilleur\s+de\s+la\s+nature)\b", re.I),
     "registre brochure que personne ne dit à voix haute"),
    ("transition balisée", re.compile(
        r"\b(mais\s+voici\s+le\s+(truc|hic|secret)|le\s+meilleur\s+dans\s+tout\s+ça\s*\?|"
        r"c'?est\s+là\s+qu'?\w+(\s+\w+)?\s+entre\s+en\s+(jeu|scène)|dites\s+adieu\s+(à|au|aux)|"
        r"dites\s+bonjour\s+(à|au|aux)|le\s+résultat\s*\?|fini\s+le(s)?\s+\w+|place\s+(à|au|aux))(?!\w)", re.I),
     "pont formulaïque — la vraie parole coupe, elle ne balise pas"),
    ("CTA vendeur", re.compile(
        r"\b(n'?attendez\s+plus|commandez\s+dès\s+maintenant|ne\s+tardez\s+pas|"
        r"faites-vous\s+plaisir|vous\s+le\s+méritez|offrez-vous|rejoignez\s+les\s+milliers|"
        r"qu'?attendez-vous)\b", re.I),
     "CTA d'injonction publicitaire — conclure comme un ami"),
    ("intimité fabriquée", re.compile(
        r"\b(soyons\s+honnêtes|je\s+vais\s+être\s+(honnête|franc|franche)|parlons\s+vrai|"
        r"entre\s+nous\s*,|je\s+vais\s+vous\s+dire\s+la\s+vérité)\b", re.I),
     "vulnérabilité jouée — ouvrir directement sur la confession"),
    ("question rhétorique", re.compile(
        r"(\b(ça\s+vous\s+parle|ça\s+te\s+parle|fou,?\s+non|vous\s+savez\s+quoi|tu\s+sais\s+quoi)\s*\?"
        r"|\b(honnêtement|franchement|la\s+vérité)\s*\?)", re.I),
     "question que personne ne pose — seulement comme hook-question d'ouverture"),
    ("raclement de gorge", re.compile(
        r"\b(dans\s+un\s+monde\s+où|à\s+l'?heure\s+où|de\s+nos\s+jours|aujourd'?hui\s+plus\s+que\s+jamais|"
        r"quand\s+il\s+s'?agit\s+de|on\s+le\s+sait\s+tous|imaginez\s*:)", re.I),
     "ouverture qui ne dit rien — la première ligne est la plus chère"),
    ("énumération d'audience", re.compile(r"\bque\s+(vous\s+soyez|tu\s+sois)\s+[\w\s'-]+\s+ou\s+", re.I),
     "« que vous soyez X ou Y » — nomme tout le monde, ne touche personne"),
]


def check_line(line, lang):
    flags = []
    low = line.lower()
    words = re.findall(r"[a-zàâäçéèêëîïôöùûüÿœ'-]+", low)
    vocab = set()
    if lang in ("en", "both"):
        vocab |= FLAGGED_WORDS_EN
    if lang in ("fr", "both"):
        vocab |= FLAGGED_WORDS_FR
    hits = sorted({w for w in words if w in vocab})
    if hits:
        flags.append(("vocabulaire IA / AI vocabulary", ", ".join(hits),
                      "mot signalé — juger la densité, pas un mot isolé"))
    pats = []
    if lang in ("en", "both"):
        pats += PATTERNS_EN
    if lang in ("fr", "both"):
        pats += PATTERNS_FR
    for name, rx, note in pats:
        m = rx.search(line)
        if m:
            flags.append((name, m.group(0).strip(), note))
    if "—" in line:
        flags.append(("tiret cadratin / em dash", "—",
                      "banni en copy publicitaire : point, virgule ou parenthèse"))
    trip = re.search(r"\b([\w'-]+),\s+([\w'-]+),?\s+(and|et)\s+([\w'-]+)\b", line)
    if trip:
        items = (trip.group(1), trip.group(2), trip.group(4))
        if all(len(g) <= 13 for g in items) and len({g.lower() for g in items}) == 3:
            flags.append(("triplet équilibré / balanced triplet", trip.group(0),
                          "règle de trois trop lisse — répéter un mot ou casser l'équilibre si la liste est réelle"))
    if ("“" in line or "‘" in line or "«" in line) and ('"' in line):
        flags.append(("guillemets mélangés", "styles mixtes", "en choisir un"))
    return flags


def main(argv):
    args = [a for a in argv[1:] if not a.startswith("--lang")]
    lang = "both"
    for a in argv[1:]:
        if a.startswith("--lang"):
            lang = a.split("=", 1)[1] if "=" in a else "both"
    if "--lang" in argv:
        i = argv.index("--lang")
        if i + 1 < len(argv):
            lang = argv[i + 1]
            if lang in args:
                args.remove(lang)
    if len(args) != 1 or lang not in ("fr", "en", "both"):
        print(__doc__.strip().splitlines()[0])
        print("usage: voice-lint.py DRAFT_FILE [--lang fr|en|both]  (or '-' for stdin)")
        return 2
    text = sys.stdin.read() if args[0] == "-" else open(args[0], encoding="utf-8").read()
    total, report = 0, []
    lines = text.splitlines()
    for i, line in enumerate(lines, 1):
        if not line.strip():
            continue
        for name, evidence, note in check_line(line, lang):
            total += 1
            report.append(f'  L{i} [{name}] "{evidence}" — {note}')
    n_lines = max(1, sum(1 for l in lines if l.strip()))
    print(f"voice-lint ({lang}): {total} signal(s) sur {n_lines} lignes non vides (densité {total / n_lines:.2f})")
    for r in report:
        print(r)
    if total == 0:
        print("  propre au niveau mécanique — la passe de jugement reste obligatoire")
    return 1 if total else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
