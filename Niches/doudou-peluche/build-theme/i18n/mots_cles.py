"""Titres, méta et handles imposés par la carte des mots-clés (design du 08/12, Ubersuggest).
(handle FR, clé translatableContent, langue) → valeur. Prioritaire sur la mémoire de traduction."""

_C = {
    "cadeau-naissance": {
        "de": ("Geschenk zur Geburt", "geschenk-zur-geburt", "Geschenk zur Geburt: Kuscheltier und Schnuffeltuch | Calinuage",
               "Geschenk zur Geburt für Junge oder Mädchen: Kuscheltier, Schnuffeltuch aus Musselin oder mit Namen bestickt. Kostenloser Versand."),
        "nl": ("Kraamcadeau", "kraamcadeau", "Kraamcadeau voor jongen of meisje | Calinuage",
               "Kraamcadeau voor een jongetje of meisje: zachte knuffel, hydrofiel knuffeldoekje of geborduurd met naam. Gratis verzending."),
        "en": ("Newborn gifts", "newborn-gifts", "Newborn Gifts: Plush Toys and Baby Comforters | Calinuage",
               "Newborn gifts for a boy or girl: soft plush toys, muslin baby comforters or one embroidered with a name. Free shipping."),
    },
    "doudou-plat": {
        "de": ("Schnuffeltuch für Babys", "schnuffeltuch", "Schnuffeltuch für Babys aus Musselin | Calinuage",
               "Schnuffeltuch für Babys aus weichem Baumwollmusselin: Hase, Bär, Blumen. Ab Geburt, waschbar. Kostenloser Versand."),
        "nl": ("Knuffeldoekje", "knuffeldoekje", "Knuffeldoekje van hydrofiel katoen | Calinuage",
               "Hydrofiel knuffeldoekje van zacht katoen: konijn, beer, bloemen. Vanaf de geboorte, wasbaar. Gratis verzending."),
        "en": ("Baby comforters", "baby-comforter", "Muslin Baby Comforters | Calinuage",
               "Soft cotton muslin baby comforters: rabbit, bear, flowers. From birth, machine washable. Free shipping."),
    },
    "doudou-personnalise": {
        "de": ("Schnuffeltuch personalisiert", "schnuffeltuch-personalisiert", "Personalisiertes Geschenk zur Geburt: Schnuffeltuch mit Namen | Calinuage",
               "Personalisiertes Geschenk zur Geburt: Schnuffeltuch mit dem Namen des Babys bestickt. Ein Geschenk, das bleibt. Kostenloser Versand."),
        "nl": ("Gepersonaliseerd kraamcadeau", "gepersonaliseerd-kraamcadeau", "Gepersonaliseerd kraamcadeau met naam | Calinuage",
               "Gepersonaliseerd kraamcadeau: knuffeldoekje geborduurd met de naam van de baby. Een cadeau dat blijft. Gratis verzending."),
        "en": ("Personalised baby comforter", "personalised-baby-comforter", "Personalised Baby Comforter with Name | Calinuage",
               "Personalised baby comforter embroidered with the baby's name. A newborn gift that stays. Free shipping."),
    },
    "peluche": {
        "de": ("Kuscheltiere", "kuscheltiere", "Kuscheltiere für Babys und Kinder | Calinuage",
               "Kuscheltiere zum Liebhaben: Hase, Bär, Hochlandrind, Katze. Weich und sorgfältig ausgewählt. Kostenloser Versand."),
        "nl": ("Knuffels", "knuffels", "Knuffels voor baby's en kinderen | Calinuage",
               "Zachte knuffels om lief te hebben: konijn, beer, Schotse hooglander, kat. Zorgvuldig gekozen. Gratis verzending."),
        "en": ("Plush toys", "plush-toys", "Plush Toys for Babies and Kids | Calinuage",
               "Soft plush toys to love: rabbit, bear, highland cow, cat. Each one chosen with care. Free shipping."),
    },
}

SURCHARGES = {}
for _h, _langues in _C.items():
    for _l, (_titre, _handle, _meta_t, _meta_d) in _langues.items():
        SURCHARGES[(_h, "title", _l)] = _titre
        SURCHARGES[(_h, "handle", _l)] = _handle
        SURCHARGES[(_h, "meta_title", _l)] = _meta_t
        SURCHARGES[(_h, "meta_description", _l)] = _meta_d

# Indications aux traducteurs (non imposées mot pour mot) : les fiches citées dans la carte des mots-clés.
INDICATIONS = {
    "de": ["Doudou plat lapin → Schnuffeltuch Hase", "gaze de coton → Baumwollmusselin (musselin schnuffeltuch)"],
    "nl": ["Doudou plat lapin → Knuffeldoekje konijn", "gaze de coton → hydrofiel (hydrofiel knuffeldoekje)"],
    "en": ["Peluche lapin → Rabbit plush toy", "Peluche vache highland → Highland cow plush toy",
           "Peluche (nouveau-né) → newborn plush toy", "Doudou plat lapin → Rabbit baby comforter"],
}
