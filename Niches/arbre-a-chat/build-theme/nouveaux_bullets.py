# -*- coding: utf-8 -*-
"""Bullets reecrits pour tenir sur une ligne, mobile 328 px a 16 px comprise.
Format : (gras, suite). La suite commence par ' : ' ou ', ' quand elle existe."""

CANAPE = ("Un canapé neuf ? 249 € minimum", "")

# --- les six maquettes, un seul jeu qui sert desktop ET mobile
MAQUETTES = {
 "a2": [("170 cm, il voit tout de là-haut*", ""),
        ("Le sisal prend les griffes", ", pas le canapé"),
        ("Chacun son étage", " : niche, panier, hamac"),
        ("Il tient debout seul", " : rien à percer"),
        CANAPE],
 "a1": [("184 cm de haut, 53 × 43 au sol*", ""),
        ("Sept poteaux gainés de sisal", ""),
        ("Deux chats, deux niches fermées", ""),
        ("10 kg une fois monté*", ""),
        CANAPE],
 "a3": [("Calé entre le sol et le plafond", ""),
        ("Rien à percer, rien à visser", ""),
        ("Le tronc est gainé de sisal", ""),
        ("Cinq niveaux et un hamac", ""),
        CANAPE],
 "a4": [("Niche de 34 × 27 × 30 cm*", ""),
        ("Deux configurations de montage", ""),
        ("Le sisal prend les griffes", ", pas le canapé"),
        ("71,8 cm, base 38 × 27 cm*", ""),
        CANAPE],
 "a5": [("Deux niches fermées", " : chacun la sienne"),
        ("Un perchoir à rebord tout en haut", ""),
        ("Le sisal prend les griffes", ", pas le canapé"),
        ("Une corde suspendue pour jouer seul", ""),
        CANAPE],
 "a6": [("Du feutre et du bois", ""),
        ("Un nid fermé pour un chaton", ""),
        ("La paroi de feutre se gratte", ""),
        ("Des modules qui s'empilent", ""),
        CANAPE],
}

# --- la fiche du Massif, en dur dans ch-fiche.liquid
MASSIF = [
 ("Fini les griffes sur le canapé", ""),
 ("Plus rien à cacher", " : il reste au salon"),
 ("Il saute, rien ne bouge*", ""),
 ("Le sisal s'use ?", " Rechange à 14,90 €"),
 CANAPE,
]

# --- les benefices en base, rendus sur les fiches generiques
BASE = {
 "arbre-a-chat-170-cm-multi-niveaux": [
   "Il domine la pièce : 170 cm annoncés*", "Fini les griffes sur le canapé",
   "Chacun son étage : perchoirs étagés", "Visserie fournie, rien à acheter",
   "Un canapé neuf ? 249 € minimum"],
 "arbre-a-chat-184-cm-7-poteaux-sisal-2-condos-hamac": [
   "184 cm de haut, 53 × 43 au sol*", "Sept poteaux gainés de sisal",
   "Deux chats, deux niches fermées", "10 kg une fois monté*",
   "Un canapé neuf ? 249 € minimum"],
 "arbre-a-chat-compact-2-configurations": [
   "Il passe partout : deux configurations", "Fini les griffes sur le canapé",
   "Il a sa cachette : niche fermée", "Un canapé neuf ? 249 € minimum"],
 "arbre-a-chat-du-sol-au-plafond-5-niveaux": [
   "Calé entre le sol et le plafond", "Cinq niveaux, hauteur réglable",
   "Fini les griffes sur le canapé", "Rien à percer, il se démonte",
   "Un canapé neuf ? 249 € minimum"],
 "arbre-a-chat-multi-niveaux-double-niche": [
   "Deux chats : double niche fermée", "Fini les griffes sur le canapé",
   "Chacun son étage, perchoir en haut", "Un canapé neuf ? 249 € minimum"],
 "arbre-a-chat-nid-ferme-entree-de-gamme": [
   "Un premier arbre, pour un chaton", "Une surface à gratter intégrée",
   "Pensé pour un petit espace", "Un canapé neuf ? 249 € minimum"],
 "bundle-durabilite": [
   "Le sisal s'use ? Deux poteaux fournis*", "Housse de plateforme lavable*",
   "Du bois : le Massif, 144 à 180 cm*", "Un canapé neuf ? 249 € minimum"],
 "bundle-salon": [
   "L'arbre et un griffoir vertical*", "Du bois : le Massif, 144 à 180 cm*",
   "Fini les griffes sur le canapé", "Un canapé neuf ? 249 € minimum"],
 "griffoir-mural-sisal-forme-feuille": [
   "Fini le papier peint griffé", "Posé là où il griffe debout",
   "Une forme feuille, pas un accessoire", "Un canapé neuf ? 249 € minimum"],
 "griffoir-mural-sisal-forme-souris": [
   "Fini le papier peint griffé", "Posé là où il griffe debout",
   "Il se compose avec les autres motifs", "Un canapé neuf ? 249 € minimum"],
 "griffoir-vertical-42-cm-base-stable": [
   "Posé là où il griffe déjà", "Base large : il ne bascule pas",
   "Fini les griffes sur le tissu", "Il s'occupe seul : jouets suspendus",
   "Un canapé neuf ? 249 € minimum"],
 "hamac-mural": [
   "Un hamac à hauteur de fenêtre", "Rien au sol : il se fixe au mur",
   "Il se pose sur un mur déjà équipé"],
 "herbe-a-chat-sechee": [
   "À saupoudrer sur son arbre neuf", "Herbe séchée, sans additif annoncé*",
   "Tous les chats n'y réagissent pas"],
 "jouet-a-macher-a-lherbe-a-chat": [
   "Il émet un son quand le chat mord", "Garni d'herbe à chat",
   "Offert avec un arbre"],
 "composition-feuille-souris": [
   "La feuille et la souris ensemble", "Fini le papier peint griffé",
   "Deux formes pensées pour aller ensemble", "Un canapé neuf ? 249 € minimum"],
 "mur-complet-parcours-hamac": [
   "Le parcours et le hamac, même mur", "Du vrai bois : le parcours est en pin",
   "Rien au sol : tout se fixe au mur", "Un canapé neuf ? 249 € minimum"],
 "parcours-mural-3-elements": [
   "Un pont, une échelle, un lit mural", "Il monte, votre sol ne bouge pas",
   "Sa cachette en hauteur, fermée", "Un seul colis, visserie comprise"],
 "parcours-mural-5-elements": [
   "Du vrai bois : maisonnette en pin", "Tout est mural, zéro cm au sol",
   "Un poteau de sisal dans le parcours", "Expédié de France*, un seul colis",
   "Un canapé neuf ? 249 € minimum"],
 "planche-murale-sisal-lot-de-2": [
   "Deux planches, côte à côte ou empilées", "Fini le papier peint griffé",
   "Le lot couvre plus de hauteur", "Un canapé neuf ? 249 € minimum"],
 "poteau-sisal-de-rechange": [
   "L'arbre reste, la pièce change", "La pièce d'usure se vend à l'unité",
   "À l'unité, par 2 ou par 4", "Un canapé neuf ? 249 € minimum"],
 "le-massif": [],
}
