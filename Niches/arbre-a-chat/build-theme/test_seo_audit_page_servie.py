#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Une page servie vide ne doit jamais passer pour conforme.

Constat du 2026-11-04 : sous throttle Shopify, `get()` rend ("", 429), parse
rend des zeros partout, et `check_hn_motscles` saute la page parce que son H1
est vide. L'audit imprime alors « 0 echec(s) » sur du vide. Un controle qui
valide une page qu'il n'a pas lue est pire qu'absent.
"""
import seo_audit


def page(**kw):
    base = {"url": seo_audit.BASE + "/collections/x", "status": 200,
            "title": "Arbre a chat : la collection", "h1_texte": "Nos arbres a chat"}
    base.update(kw)
    return base


def test_page_servie():
    fails = []
    seo_audit.check_page_servie([page()], fails)
    assert fails == [], fails

    fails = []
    seo_audit.check_page_servie([page(status=429, title="", h1_texte="")], fails)
    assert len(fails) == 1 and "429" in fails[0], fails

    fails = []
    seo_audit.check_page_servie([page(title="")], fails)
    assert len(fails) == 1 and "title" in fails[0], fails

    fails = []
    seo_audit.check_page_servie([page(status=200, title="t", h1_texte="")], fails)
    assert fails == [], fails          # un H1 vide releve de check_h1, pas d'ici


if __name__ == "__main__":
    test_page_servie()
    print("test_seo_audit_page_servie : 4/4")
