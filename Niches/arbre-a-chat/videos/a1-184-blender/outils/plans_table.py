"""Table unique du film : temps, textes, voix. Lue par Blender et par le montage."""
FPS = 30
ACCROCHES = {"A": "Votre canapé ne mérite pas ça.",
             "B": "Il a encore choisi le canapé ?",
             "C": "Le canapé ou le sisal ?"}
PLANS = [
    {"id": "s1", "debut": 0, "fin": 1, "texte": None, "son": "gratte_tissu"},
    {"id": "s2", "debut": 1, "fin": 2, "texte": None, "son": None},
    {"id": "s3", "debut": 2, "fin": 3, "texte": None, "son": "souffle"},
    {"id": "s4", "debut": 3, "fin": 6, "texte": "184 cm · 8 niveaux", "son": "pop"},
    {"id": "s5", "debut": 6, "fin": 8.5, "texte": "7 poteaux sisal. Ses griffes ont leur place.", "son": "gratte_sisal"},
    {"id": "s6", "debut": 8.5, "fin": 11, "texte": "Il choisit son étage.", "son": "ronron"},
    {"id": "s7", "debut": 11, "fin": 13, "texte": "Il n'y monte pas ? Retour sous 14 jours.", "son": "pop"},
    {"id": "s8", "debut": 13, "fin": 15, "texte": "Chateliers · arbre à chat A1", "son": "plink"},
]
VOIX = [
    {"id": "v1", "debut": 3.1, "fin": 5.9, "texte": "Cent quatre-vingt-quatre centimètres, huit niveaux."},
    {"id": "v2", "debut": 6.1, "fin": 8.4, "texte": "Sept poteaux en sisal, pour ses griffes."},
    {"id": "v3", "debut": 10.6, "fin": 13.0, "texte": "Il n'y monte pas ? Retour sous quatorze jours."},
]

def images(plan):
    """Première et dernière image du plan, numérotées à partir de 1."""
    return round(plan["debut"] * FPS) + 1, round(plan["fin"] * FPS)
