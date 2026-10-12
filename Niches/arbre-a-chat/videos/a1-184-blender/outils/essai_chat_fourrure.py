"""Test Blender : une image du chat à fourrure dans le salon, pour juger le saut de qualité.

Lancer : Blender -b -P outils/essai_chat_fourrure.py -- <dossier projet> <sortie.png> [échantillons]
"""
import bpy, math, sys, os
from mathutils import Vector

argv = sys.argv[sys.argv.index("--") + 1:]
PROJET, SORTIE = argv[0], argv[1]
ECH = int(argv[2]) if len(argv) > 2 else 64

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene

# ---------- rendu ----------
sc.render.engine = "CYCLES"
sc.cycles.device = "GPU"
prefs = bpy.context.preferences.addons["cycles"].preferences
prefs.compute_device_type = "METAL"
prefs.get_devices()
for d in prefs.devices:
    d.use = True
sc.cycles.samples = ECH
sc.cycles.use_denoising = True
sc.render.resolution_x, sc.render.resolution_y = 1080, 1920
sc.render.film_transparent = False
sc.view_settings.view_transform = "AgX"
sc.view_settings.look = "AgX - Medium High Contrast"

# ---------- monde : HDRI ----------
monde = bpy.data.worlds.new("Monde"); sc.world = monde; monde.use_nodes = True
nt = monde.node_tree; nt.nodes.clear()
env = nt.nodes.new("ShaderNodeTexEnvironment")
env.image = bpy.data.images.load(os.path.join(PROJET, "assets", "brown_photostudio_03_2k.hdr"))
fond = nt.nodes.new("ShaderNodeBackground"); fond.inputs["Strength"].default_value = 0.9
sortie = nt.nodes.new("ShaderNodeOutputWorld")
nt.links.new(env.outputs["Color"], fond.inputs["Color"]); nt.links.new(fond.outputs["Background"], sortie.inputs["Surface"])

# ---------- matières ----------
def matiere(nom, couleur, rugosite=0.6, sheen=0.0, bosse=None):
    m = bpy.data.materials.new(nom); m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*couleur, 1)
    b.inputs["Roughness"].default_value = rugosite
    if sheen:
        b.inputs["Sheen Weight"].default_value = sheen
    if bosse:
        n = m.node_tree.nodes
        tex = n.new("ShaderNodeTexWave") if bosse == "corde" else n.new("ShaderNodeTexNoise")
        if bosse == "corde":
            tex.wave_type = "BANDS"; tex.bands_direction = "Z"; tex.inputs["Scale"].default_value = 60
        else:
            tex.inputs["Scale"].default_value = 400
        bp = n.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = 0.35
        m.node_tree.links.new(tex.outputs[0 if bosse == "corde" else "Fac"], bp.inputs["Height"])
        m.node_tree.links.new(bp.outputs["Normal"], b.inputs["Normal"])
    return m

def lin(h):
    h = h.lstrip("#"); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c)

M_PELUCHE = matiere("Peluche", lin("efe3cc"), 0.95, 0.8, "bruit")
M_SISAL = matiere("Sisal", lin("c9ab7a"), 0.9, 0, "corde")
M_MUR = matiere("Mur", lin("f3e7d6"), 0.95)
M_TERRA = matiere("Terra", lin("cf7f58"), 0.9)
M_BOIS = matiere("Parquet", lin("c4935f"), 0.45)
M_TISSU = matiere("Canape", lin("e3c497"), 0.9, 1.0, "bruit")

def cube(nom, loc, taille, m, biseau=0.0):
    bpy.ops.mesh.primitive_cube_add(location=loc)
    o = bpy.context.object; o.name = nom; o.scale = [s / 2 for s in taille]
    bpy.ops.object.transform_apply(scale=True)
    if biseau:
        md = o.modifiers.new("biseau", "BEVEL"); md.width = biseau; md.segments = 4
    o.data.materials.append(m); bpy.ops.object.shade_smooth(); return o

def cyl(nom, loc, r, h, m, verts=40):
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=h, location=loc, vertices=verts)
    o = bpy.context.object; o.name = nom; o.data.materials.append(m); bpy.ops.object.shade_smooth(); return o

# ---------- salon ----------
cube("Sol", (0, 0, -0.01), (8, 8, 0.02), M_BOIS)
cube("Mur", (0, -1.6, 1.5), (8, 0.04, 3), M_MUR)
cube("Soubassement", (0, -1.57, 0.45), (8, 0.02, 0.9), M_TERRA)
cube("Canape", (1.25, -1.1, 0.25), (1.8, 0.8, 0.45), M_TISSU, 0.12)
cube("Dossier", (1.25, -1.42, 0.65), (1.8, 0.22, 0.6), M_TISSU, 0.1)

# arbre simplifié (le test juge la fourrure, pas l'arbre)
cube("Socle", (-0.55, -0.9, 0.03), (0.6, 0.46, 0.06), M_PELUCHE, 0.02)
cyl("Poteau1", (-0.4, -0.95, 0.45), 0.045, 0.85, M_SISAL)
cyl("Poteau2", (-0.75, -0.85, 0.3), 0.045, 0.55, M_SISAL)
cube("Palier", (-0.55, -0.9, 0.9), (0.42, 0.34, 0.05), M_PELUCHE, 0.02)

# ---------- le chat : métaballes fusionnées puis fourrure ----------
bpy.ops.object.metaball_add(type="BALL", location=(0, 0, 0))
mb = bpy.context.object; mb.name = "ChatMeta"; mball = mb.data; mball.resolution = 0.012; mball.render_resolution = 0.008
mball.elements.clear() if hasattr(mball.elements, "clear") else None
def boule(co, r, sx=1, sy=1, sz=1, t="ELLIPSOID"):
    e = mball.elements.new(type=t); e.co = co; e.radius = r
    if t == "ELLIPSOID": e.size_x, e.size_y, e.size_z = sx, sy, sz
    return e
# corps assis, de face vers +Y (la caméra)
boule((0, 0, 0.13), 0.12, 1.0, 0.9, 1.25)          # tronc
boule((0, -0.05, 0.07), 0.11, 1.15, 1.1, 0.8)      # hanches
boule((0, 0.05, 0.2), 0.08, 1.0, 0.9, 1.0)         # poitrail
boule((0, 0.04, 0.33), 0.085, 1.05, 0.95, 0.95)    # tête
boule((0, 0.105, 0.31), 0.04, 1.3, 0.8, 0.8)       # museau
for s in (-1, 1):
    boule((s * 0.045, 0.08, 0.04), 0.03, 0.8, 1.0, 1.6)   # pattes avant
    boule((s * 0.05, 0.1, 0.012), 0.028, 1.0, 1.4, 0.6)    # pieds
# queue enroulée au sol
for i in range(9):
    a = i / 8 * 2.2
    boule((math.sin(a) * 0.14, -0.06 - math.cos(a) * 0.05 + 0.05, 0.02 + i * 0.002), 0.022, 1, 1, 1, "BALL")
bpy.context.view_layer.update()
bpy.ops.object.convert(target="MESH")
chat = bpy.context.object; chat.name = "Chat"
bpy.ops.object.shade_smooth()

# peau sous la fourrure, et fourrure : poils mélanine avec rayures sur la position
peau = matiere("Peau", lin("6e4a30"), 0.8)
chat.data.materials.append(peau)
fur = bpy.data.materials.new("Fourrure"); fur.use_nodes = True
n = fur.node_tree.nodes; n.clear()
hb = n.new("ShaderNodeBsdfHairPrincipled"); hb.parametrization = "MELANIN"
hb.inputs["Roughness"].default_value = 0.35; hb.inputs["Radial Roughness"].default_value = 0.6
coord = n.new("ShaderNodeTexCoord")
onde = n.new("ShaderNodeTexWave"); onde.wave_type = "BANDS"; onde.bands_direction = "Z"; onde.inputs["Scale"].default_value = 9; onde.inputs["Distortion"].default_value = 6
rampe = n.new("ShaderNodeValToRGB")
rampe.color_ramp.elements[0].position = 0.45; rampe.color_ramp.elements[0].color = (0.62, 0.62, 0.62, 1)
rampe.color_ramp.elements[1].position = 0.75; rampe.color_ramp.elements[1].color = (0.92, 0.92, 0.92, 1)
# ventre et museau plus clairs : on éclaircit selon Y (face avant)
sep = n.new("ShaderNodeSeparateXYZ"); clair = n.new("ShaderNodeMapRange")
clair.inputs["From Min"].default_value = 0.06; clair.inputs["From Max"].default_value = 0.12
clair.inputs["To Min"].default_value = 0.0; clair.inputs["To Max"].default_value = 1.0
melange = n.new("ShaderNodeMix"); melange.data_type = "FLOAT"
melange.inputs["B"].default_value = 0.12
out = n.new("ShaderNodeOutputMaterial")
L = fur.node_tree.links
L.new(coord.outputs["Object"], onde.inputs["Vector"]); L.new(onde.outputs["Fac"], rampe.inputs["Fac"])
L.new(coord.outputs["Object"], sep.inputs[0]); L.new(sep.outputs["Y"], clair.inputs["Value"])
L.new(clair.outputs[0], melange.inputs["Factor"]); L.new(rampe.outputs["Color"], melange.inputs["A"])
L.new(melange.outputs["Result"], hb.inputs["Melanin"])
hb.inputs["Melanin Redness"].default_value = 0.85
L.new(hb.outputs[0], out.inputs["Surface"])
chat.data.materials.append(fur)

ps = chat.modifiers.new("Fourrure", "PARTICLE_SYSTEM").particle_system.settings
ps.type = "HAIR"; ps.count = 6000; ps.hair_length = 0.018; ps.material = 2
ps.child_type = "INTERPOLATED"; ps.rendered_child_count = 30; ps.child_percent = 6
ps.root_radius = 0.0012; ps.tip_radius = 0.0; ps.radius_scale = 0.18
ps.roughness_1 = 0.004; ps.roughness_endpoint = 0.004; ps.clump_factor = 0.15
ps.use_advanced_hair = False
ps.display_step = 3; ps.render_step = 4; ps.hair_step = 4
ps.factor_random = 0.002
ps.child_length = 1.0

# yeux, nez, oreilles (sans poils)
iris = matiere("Iris", lin("c99a2e"), 0.05)
pup = matiere("Pupille", (0.01, 0.01, 0.01), 0.05)
nez = matiere("Nez", lin("d98c86"), 0.4)
oreille = matiere("Oreille", lin("8a5d3b"), 0.7, 0.6)
for s in (-1, 1):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.024, location=(s * 0.036, 0.112, 0.345)); o = bpy.context.object; o.data.materials.append(iris); bpy.ops.object.shade_smooth()
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.016, location=(s * 0.036, 0.128, 0.345)); o = bpy.context.object; o.scale = (0.55, 0.5, 1); o.data.materials.append(pup); bpy.ops.object.shade_smooth()
    bpy.ops.mesh.primitive_cone_add(radius1=0.035, depth=0.07, location=(s * 0.055, 0.03, 0.41), rotation=(0.2, -s * 0.35, 0)); o = bpy.context.object; o.data.materials.append(oreille); bpy.ops.object.shade_smooth()
bpy.ops.mesh.primitive_uv_sphere_add(radius=0.011, location=(0, 0.142, 0.315)); o = bpy.context.object; o.scale = (1.2, 0.8, 0.8); o.data.materials.append(nez); bpy.ops.object.shade_smooth()

chat.location = (0.05, -0.35, 0.0)
for o in bpy.data.objects:
    if o.name.startswith(("Sphere", "Cone")):
        o.location += Vector((0.05, -0.35, 0.0))

# ---------- lumière : soleil doré par la fenêtre ----------
bpy.ops.object.light_add(type="SUN", location=(-3, 2, 3), rotation=(math.radians(55), 0, math.radians(-120)))
soleil = bpy.context.object.data; soleil.energy = 3.2; soleil.color = (1.0, 0.78, 0.55); soleil.angle = math.radians(6)
bpy.ops.object.light_add(type="AREA", location=(1.2, 1.4, 1.2), rotation=(math.radians(60), 0, math.radians(140)))
d = bpy.context.object.data; d.energy = 60; d.size = 1.5; d.color = (1.0, 0.92, 0.85)

# ---------- caméra : gros plan avec flou de profondeur ----------
bpy.ops.object.camera_add(location=(0.32, 0.75, 0.42))
cam = bpy.context.object; sc.camera = cam
cible = Vector((0.05, -0.27, 0.3))
cam.rotation_euler = (cible - cam.location).to_track_quat("-Z", "Y").to_euler()
cam.data.lens = 50
cam.data.dof.use_dof = True; cam.data.dof.focus_distance = (cible - cam.location).length; cam.data.dof.aperture_fstop = 2.2

sc.render.filepath = SORTIE
bpy.ops.render.render(write_still=True)
print("RENDU", SORTIE)
