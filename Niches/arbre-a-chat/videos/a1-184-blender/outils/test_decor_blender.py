"""Lancer : Blender -b -P outils/test_decor_blender.py"""
import bpy, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from mathutils import Vector
import decor
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
a1 = decor.construire_a1(sc, Vector((0, 0, 0)))
assert len(a1["niveaux"]) == 8 and len(a1["poteaux"]) == 7 and len(a1["pompons"]) == 4
assert abs(max(a1["niveaux"]) - 1.84) < 0.01
haut = max((o.matrix_world @ Vector(c)).z for o in sc.objects if o.type == "MESH" for c in o.bound_box)
assert abs(haut - 1.84) < 0.02, haut
ca = decor.construire_canape(sc, Vector((1.2, 0.4, 0)))
assert 0.2 < ca["accoudoir_g"].z < 0.45, ca["accoudoir_g"]   # zone griffée à hauteur de patte d'un chat assis
print("TEST_DECOR_OK")
