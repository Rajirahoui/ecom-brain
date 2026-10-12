"""Chat modélisé par squelette + modificateur Skin, fourrure, rendu test d'une image.

Lancer : Blender -b -P outils/chat_skin.py -- <dossier projet> <sortie.png> [échantillons] [assis|couche|griffer|coupable|cligne]
HDRI : assets/brown_photostudio_03_2k.hdr, Poly Haven CC0 (polyhaven.com/a/brown_photostudio_03), non versionné.
"""
import bpy, math, sys, os
from mathutils import Vector
sys.path.insert(0, os.path.dirname(__file__))
import chat
from commun import lin, mat

argv = sys.argv[sys.argv.index("--") + 1:]
PROJET, SORTIE = argv[0], argv[1]
ECH = int(argv[2]) if len(argv) > 2 else 32

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = "CYCLES"; sc.cycles.device = "GPU"
pr = bpy.context.preferences.addons["cycles"].preferences; pr.compute_device_type = "METAL"; pr.get_devices()
for d in pr.devices: d.use = True
sc.cycles.samples = ECH; sc.cycles.use_denoising = True
sc.render.resolution_x, sc.render.resolution_y = 1080, 1920
sc.view_settings.view_transform = "AgX"; sc.view_settings.look = "AgX - Medium High Contrast"

# ---------- monde ----------
w = bpy.data.worlds.new("Monde"); sc.world = w; w.use_nodes = True; nt = w.node_tree; nt.nodes.clear()
env = nt.nodes.new("ShaderNodeTexEnvironment"); env.image = bpy.data.images.load(os.path.join(PROJET, "assets", "brown_photostudio_03_2k.hdr"))
bg = nt.nodes.new("ShaderNodeBackground"); bg.inputs["Strength"].default_value = 0.85
o = nt.nodes.new("ShaderNodeOutputWorld"); nt.links.new(env.outputs[0], bg.inputs[0]); nt.links.new(bg.outputs[0], o.inputs[0])

ch = chat.construire_chat(sc)
POSE = argv[3] if len(argv) > 3 else "assis"
chat.assis(ch, 1)
if POSE == "couche": chat.couche(ch, 1)
if POSE == "griffer": chat.griffer(ch, 1, 9, Vector((0, 0.24, 0.3))); sc.frame_set(5)
if POSE == "coupable": chat.tete_vers(ch, 1, 25, -12); chat.oreilles(ch, 1, True)
if POSE == "cligne": chat.cligner(ch, 1); sc.frame_set(4)
if POSE == "micligne": chat.cligner(ch, 1); sc.frame_set(3)
if POSE in ("assis", "couche", "coupable"): sc.frame_set(1)
bpy.context.view_layer.update()
face = (ch["yeux"][0].matrix_world.translation + ch["yeux"][1].matrix_world.translation) / 2

# ---------- salon sobre pour le test ----------
def boite(nom, loc, t, m):
    bpy.ops.mesh.primitive_cube_add(location=loc); x = bpy.context.object; x.scale = [v / 2 for v in t]; x.data.materials.append(m); return x
boite("Sol", (0, 0, -0.01), (8, 8, 0.02), mat("Parquet", lin("c4935f"), 0.45))
boite("Mur", (0, -1.4, 1.5), (8, 0.04, 3), mat("Mur", lin("f3e7d6"), 0.95))
boite("Soubassement", (0, -1.37, 0.45), (8, 0.02, 0.9), mat("Terra", lin("cf7f58"), 0.9))
bpy.ops.mesh.primitive_cylinder_add(radius=0.045, depth=1.0, location=(-0.45, -0.6, 0.5)); x = bpy.context.object; x.data.materials.append(mat("Sisal", lin("c9ab7a"), 0.9))

bpy.ops.object.light_add(type="SUN", rotation=(math.radians(55), 0, math.radians(-120))); s_ = bpy.context.object.data; s_.energy = 3.0; s_.color = (1.0, 0.8, 0.58); s_.angle = math.radians(6)
bpy.ops.object.light_add(type="AREA", location=(1.0, 1.4, 1.0), rotation=(math.radians(60), 0, math.radians(140))); a_ = bpy.context.object.data; a_.energy = 50; a_.size = 1.5

bpy.ops.object.camera_add(location=(0.22, 0.95, 0.52)); cam = bpy.context.object; sc.camera = cam
cible = Vector((0.0, 0.02, 0.27)); cam.rotation_euler = (cible - cam.location).to_track_quat("-Z", "Y").to_euler()
cam.data.lens = 60; cam.data.dof.use_dof = True; cam.data.dof.focus_distance = (face - cam.location).length; cam.data.dof.aperture_fstop = 2.8

sc.render.filepath = SORTIE
bpy.ops.render.render(write_still=True)
print("RENDU_OK", SORTIE, flush=True)
