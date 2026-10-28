"""La règle de Raji pour valider un site de niche (2026-10-27).

Une même annonce, en France, format Shopping : début il y a au moins 90 jours,
dernière diffusion il y a 7 jours au plus, au moins 20 000 affichages (impressions) garantis,
c'est-à-dire sur la borne basse de la fourchette de Transparency.
"""

from __future__ import annotations

from datetime import date

JOURS_MIN = 90
JOURS_ACTIF = 7
AFFICHAGES_MIN = 20000  # Raji, 2026-10-27 : « minimum 20000 »


def _age(iso: str, aujourdhui: date) -> int:
    return (aujourdhui - date.fromisoformat(iso)).days


def _entier(valeur) -> int | None:
    return None if valeur in (None, "") else int(valeur)


def annonce_valide(debut: str | None, fin: str | None, aff_min, aff_max, aujourdhui: date) -> bool:
    if not debut or not fin or aff_min is None or aff_min < AFFICHAGES_MIN:
        return False
    return _age(debut, aujourdhui) >= JOURS_MIN and _age(fin, aujourdhui) <= JOURS_ACTIF


def ligne_base(ligne: dict, aujourdhui: date, pays: str = "FR") -> dict | None:
    """Une ligne de la base publique Transparency -> la preuve, ou None si la règle ne passe pas."""
    if ligne.get("ad_format_type") == "TEXT":
        return None  # annonce texte qui a débordé sur l'onglet Shopping : elle ne prouve pas une vente sur Google Shopping
    for region in ligne.get("region_stats") or []:
        if region.get("region_code") != pays:
            continue
        surfaces = (region.get("surface_serving_stats") or {}).get("surface_serving_stats") or []
        shopping = next((s for s in surfaces if s.get("surface") == "SHOPPING"), None)
        if not shopping:
            return None
        aff_min = _entier(shopping.get("times_shown_lower_bound"))
        aff_max = _entier(shopping.get("times_shown_upper_bound"))  # absent dans la tranche haute « plus de 10 000 000 »
        debut, fin = region.get("first_shown"), region.get("last_shown")
        if not annonce_valide(debut, fin, aff_min, aff_max, aujourdhui):
            return None
        return {"annonceur": ligne["advertiser_id"], "nom": ligne.get("advertiser_disclosed_name"),
                "localisation": ligne.get("advertiser_location"), "lien": ligne["creative_page_url"] + "?region=FR",
                "debut": debut, "fin": fin, "aff_min": aff_min, "aff_max": aff_max}
    return None
