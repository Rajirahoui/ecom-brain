"""Lancer : Blender -b -P outils/test_chat_blender.py"""
import bpy, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from mathutils import Vector
import chat
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
ch = chat.construire_chat(sc)
assert ch["armature"].type == "ARMATURE" and len(ch["armature"].data.bones) >= 12
def z_min():
    dg = bpy.context.evaluated_depsgraph_get(); ev = ch["corps"].evaluated_get(dg); m = ev.to_mesh()
    z = min((ch["corps"].matrix_world @ v.co).z for v in m.vertices); ev.to_mesh_clear(); return z
for nom, f in [("assis", 1), ("couche", 10)]:
    getattr(chat, nom)(ch, f); sc.frame_set(f)
    assert z_min() > -0.006, f"{nom} traverse le sol : {z_min():.3f}"
chat.griffer(ch, 20, 40, Vector((0, 0.2, 0.3))); sc.frame_set(30)
assert z_min() > -0.006, f"griffer traverse le sol : {z_min():.3f}"
chat.cligner(ch, 50); sc.frame_set(52)
print("TEST_CHAT_OK")
