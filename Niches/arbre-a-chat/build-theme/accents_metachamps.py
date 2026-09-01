# -*- coding: utf-8 -*-
"""Restauration d'accents sur les metachamps fiche.* : on n'ajoute que des signes
diacritiques, aucun mot n'est ajoute, retire ni deplace."""
REMPL = {
"Il domine la piece : 170 cm annonces par le fabricant*":
  "Il domine la pièce : 170 cm annoncés par le fabricant*",
"Fini les griffes sur le canape : poteaux habilles de sisal":
  "Fini les griffes sur le canapé : poteaux habillés de sisal",
"Chacun son etage : perchoirs et espaces de repos etages":
  "Chacun son étage : perchoirs et espaces de repos étagés",
"Rien a acheter en plus pour le monter : visserie fournie":
  "Rien à acheter en plus pour le monter : visserie fournie",
"Fini les griffes sur le canape : sept poteaux gaines de sisal, plus un griffoir au pied":
  "Fini les griffes sur le canapé : sept poteaux gainés de sisal, plus un griffoir au pied",
"Deux chats, deux cachettes : deux niches fermees, deux perchoirs et un hamac":
  "Deux chats, deux cachettes : deux niches fermées, deux perchoirs et un hamac",
"Il ne se derobe pas sous le saut : 10 kg une fois monte*":
  "Il ne se dérobe pas sous le saut : 10 kg une fois monté*",
"Fini les griffes sur le canape : poteaux a gratter en sisal":
  "Fini les griffes sur le canapé : poteaux à gratter en sisal",
"Il a sa cachette : niche fermee et perchoir":
  "Il a sa cachette : niche fermée et perchoir",
"Il s'ajuste a votre piece : cinq niveaux, hauteur reglable":
  "Il s'ajuste à votre pièce : cinq niveaux, hauteur réglable",
"Rien a percer : il se demonte comme il se pose":
  "Rien à percer : il se démonte comme il se pose",
"Deux chats, deux cachettes : double niche fermee":
  "Deux chats, deux cachettes : double niche fermée",
"Chacun son etage : plusieurs niveaux et un perchoir superieur":
  "Chacun son étage : plusieurs niveaux et un perchoir supérieur",
"Un premier arbre, pour un chaton : nid ferme et cadre d'escalade":
  "Un premier arbre, pour un chaton : nid fermé et cadre d'escalade",
"Fini les griffes sur le canape : surface a gratter integree":
  "Fini les griffes sur le canapé : surface à gratter intégrée",
"Il ne prend pas la place d'un meuble : pense pour un petit espace":
  "Il ne prend pas la place d'un meuble : pensé pour un petit espace",
"Le sisal s'use ? Il se remplace : deux poteaux de rechange aux cotes de l'arbre*":
  "Le sisal s'use ? Il se remplace : deux poteaux de rechange aux côtés de l'arbre*",
"La housse part en machine : housse de plateforme lavable a 30 degres*":
  "La housse part en machine : housse de plateforme lavable à 30 degrés*",
"Du bois, pas du carton : Le Massif, hauteur reglable de 144 a 180 cm*":
  "Du bois, pas du carton : Le Massif, hauteur réglable de 144 à 180 cm*",
"Fini les griffes sur le canape : le sisal est la pour ca":
  "Fini les griffes sur le canapé : le sisal est là pour ça",
"Fini le papier peint griffe : le sisal prend les griffes a sa place":
  "Fini le papier peint griffé : le sisal prend les griffes à sa place",
"Pose sur SA zone : a la hauteur ou le chat griffe debout":
  "Posé sur SA zone : à la hauteur où le chat griffe debout",
"Chaque motif reste vendu separement sur la boutique.":
  "Chaque motif reste vendu séparément sur la boutique.",
"Pose la ou il griffe deja : un poteau a mettre a cote du canape":
  "Posé là où il griffe déjà : un poteau à mettre à côté du canapé",
"La place qu'ils choisissent d'eux-memes : un hamac a hauteur de fenetre":
  "La place qu'ils choisissent d'eux-mêmes : un hamac à hauteur de fenêtre",
"Seul ou en bout de parcours : il se pose aussi sur un mur deja equipe":
  "Seul ou en bout de parcours : il se pose aussi sur un mur déjà équipé",
"Le parcours et le hamac restent vendus separement sur la boutique.":
  "Le parcours et le hamac restent vendus séparément sur la boutique.",
"Il ignore son arbre neuf ? Vous le guidez dessus : a saupoudrer sur la surface":
  "Il ignore son arbre neuf ? Vous le guidez dessus : à saupoudrer sur la surface",
"Rien d'ajoute : herbe a chat sechee, sans additif annonce":
  "Rien d'ajouté : herbe à chat séchée, sans additif annoncé",
"On vous le dit franchement : tous les chats n'y reagissent pas, c'est connu":
  "On vous le dit franchement : tous les chats n'y réagissent pas, c'est connu",
"Il s'occupe seul : le jouet emet un son quand le chat le mord":
  "Il s'occupe seul : le jouet émet un son quand le chat le mord",
"Garni d'herbe a chat : de quoi l'attirer sur un objet a lui":
  "Garni d'herbe à chat : de quoi l'attirer sur un objet à lui",
"Offert avec un arbre : commande seul, il est facture a son vrai prix":
  "Offert avec un arbre : commandé seul, il est facturé à son vrai prix",
"Les deux motifs sur la meme zone : la feuille et la souris posees ensemble":
  "Les deux motifs sur la même zone : la feuille et la souris posées ensemble",
"Fini le papier peint griffe : sisal naturel, fixation murale":
  "Fini le papier peint griffé : sisal naturel, fixation murale",
"Une composition, pas un empilement : deux formes pensees pour aller ensemble":
  "Une composition, pas un empilement : deux formes pensées pour aller ensemble",
"Le trajet, la griffade et la sieste sur le meme mur : le parcours et le hamac":
  "Le trajet, la griffade et la sieste sur le même mur : le parcours et le hamac",
"Il tourne en rond ? Vous lui donnez un trajet : un pont, une echelle, un lit mural":
  "Il tourne en rond ? Vous lui donnez un trajet : un pont, une échelle, un lit mural",
"Il a sa cachette en hauteur : une maison fermee":
  "Il a sa cachette en hauteur : une maison fermée",
"Rien a acheter en plus : un seul colis, visserie comprise":
  "Rien à acheter en plus : un seul colis, visserie comprise",
"Du vrai bois, pas du carton : maisonnette et echelle en pin massif":
  "Du vrai bois, pas du carton : maisonnette et échelle en pin massif",
"Il monte, vous ne perdez pas un centimetre au sol : tout est mural":
  "Il monte, vous ne perdez pas un centimètre au sol : tout est mural",
"Fini les griffes sur le canape : un poteau habille de sisal dans le parcours":
  "Fini les griffes sur le canapé : un poteau habillé de sisal dans le parcours",
"Expedie depuis la France : un seul colis, monte par vos soins":
  "Expédié depuis la France : un seul colis, monté par vos soins",
"Vous couvrez la zone qu'il a choisie : deux planches, cote a cote ou superposees":
  "Vous couvrez la zone qu'il a choisie : deux planches, côte à côte ou superposées",
"Fini le papier peint griffe : sisal en fixation murale":
  "Fini le papier peint griffé : sisal en fixation murale",
"Deux plutot qu'une : le lot couvre une plus grande hauteur de griffade":
  "Deux plutôt qu'une : le lot couvre une plus grande hauteur de griffade",
"L'arbre reste, la piece change : deux vis, cinq minutes":
  "L'arbre reste, la pièce change : deux vis, cinq minutes",
"Pas un meuble jetable : la piece d'usure se vend a l'unite":
  "Pas un meuble jetable : la pièce d'usure se vend à l'unité",
"Vous prenez d'avance : disponible a l'unite, par 2 ou par 4":
  "Vous prenez d'avance : disponible à l'unité, par 2 ou par 4",
}
# lignes deliberement laissees telles quelles : aucun accent ne leur manque
INCHANGEES = {
"Il monte haut sans manger le salon : 184 cm pour 53 sur 43 au sol*",
"Il passe partout : deux configurations de montage selon la place",
"Il monte, votre sol ne bouge pas : il se cale entre le sol et le plafond",
"Un point de griffade de plus au salon : l'arbre et un griffoir vertical sisal*",
"Un objet au mur : une forme feuille, pas un accessoire d'animalerie",
"Il se compose : la souris se combine aux autres motifs de la collection",
"Il ne bascule pas quand le chat tire : base large de 30 sur 42",
"Fini les griffes sur le tissu : corde de sisal naturel",
"Il s'occupe seul : jouets suspendus",
"Rien au sol : il se fixe au mur",
"Du vrai bois : le parcours est en pin massif",
"Rien au sol : tout se fixe au mur",
"Il monte, votre sol ne bouge pas : tout se fixe au mur",
"Un canapé neuf ? 249 € minimum : le sisal encaisse à sa place",
}
